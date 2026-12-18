#!/usr/bin/env python3
"""Profile, rewrite and compare cold entry alignment on SQLite and bzip2."""
import argparse
import bz2
import csv
import hashlib
import json
import os
import platform
import random
import re
import signal
import statistics
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path


COMMON = [
    "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort",
    "--split-functions", "--split-all-cold", "--split-eh", "--icf=none",
    "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg",
    "--bolt-info=0", "--use-gnu-stack", "--dyno-stats",
]
ENABLE = "--compact-cold-function-alignment"
SEED = 20261130


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def timeout_handler(signum, frame):
    raise TimeoutError("workload exceeded 120 seconds")


def timed_run(argv, fin, fout, ferr, env):
    # Popen.wait(timeout=...) polls on older Python/Unix releases. A blocking
    # wait preserves exit-time resolution; SIGALRM still bounds a stuck child.
    def run():
        with subprocess.Popen(argv, stdin=fin, stdout=fout, stderr=ferr, env=env) as child:
            try:
                return child.wait()
            except BaseException:
                child.kill()
                child.wait()
                raise

    signal.setitimer(signal.ITIMER_REAL, 120)
    try:
        start = time.perf_counter_ns()
        status = run()
        return time.perf_counter_ns() - start, status
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def sha(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            result.update(chunk)
    return result.hexdigest()


def report(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n")


def sqlite_workload(size, seed, mode):
    lines = [f"""
.bail on
.mode list
PRAGMA threads=0;
PRAGMA temp_store=MEMORY;
PRAGMA journal_mode=OFF;
PRAGMA synchronous=OFF;
BEGIN;
CREATE TABLE t(id INTEGER PRIMARY KEY,grp INTEGER,score INTEGER,flag INTEGER,label TEXT);
WITH RECURSIVE g(x) AS (VALUES(1) UNION ALL SELECT x+1 FROM g WHERE x<{size})
INSERT INTO t SELECT x,(x*{seed})%257,(x*48271+{seed})%1000003,
CASE WHEN x%13=0 THEN NULL ELSE x%2 END,printf('item-%06d-%03d',x,(x*{seed})%997) FROM g;
COMMIT;
CREATE INDEX t_group ON t(grp,score);""".lstrip()]
    for i in range(24):
        if mode in ("train", "aggregate"):
            lines.append(f"""SELECT grp,count(*),sum(CASE WHEN score>{20000+i*1019}
THEN score ELSE -score END),min(label) FROM t WHERE id%{3+i%5}<>0
GROUP BY grp HAVING count(*)>{i%11} ORDER BY grp;""")
        if mode in ("train", "join"):
            lines.append(f"""SELECT count(*),sum(a.score-b.score),sum(coalesce(a.flag,7))
FROM t a JOIN t b ON b.id=a.id+{1+i%17}
WHERE a.grp BETWEEN {i*7%200} AND {i*7%200+40};""")
    return "\n".join(lines + ["PRAGMA integrity_check;", "SELECT count(*),sum(score) FROM t;", ""])


def sections(binary, env):
    data = subprocess.check_output(["readelf", "-SW", binary], env=env, text=True)
    matches = re.findall(
        r"\[\s*(\d+)\]\s+(\.text(?:\.cold)?)\s+\S+\s+(\w+)\s+(\w+)\s+(\w+)",
        data,
    )
    symbols = subprocess.check_output(["readelf", "-sW", binary], env=env, text=True)
    entries = {}
    for line in symbols.splitlines():
        parts = line.split()
        if len(parts) >= 8 and parts[0].endswith(":") and parts[3] == "FUNC":
            entries.setdefault(parts[6], set()).add((int(parts[1], 16), parts[7]))
    result = {}
    with binary.open("rb") as stream:
        for index, name, address, offset, size in matches:
            stream.seek(int(offset, 16))
            contents = stream.read(int(size, 16))
            symbols = sorted(entries.get(index, ()))
            addrs = sorted({entry[0] for entry in symbols})
            result[name] = {
                "bytes": len(contents), "sha256": hashlib.sha256(contents).hexdigest(),
                "function_entry_symbols": len(addrs),
                "entry_symbols_64b_aligned": sum(x % 64 == 0 for x in addrs),
                "entry_layout_sha256": hashlib.sha256(
                    ",".join(str(x - int(address, 16)) for x in addrs).encode()
                ).hexdigest(),
                "named_entry_layout_sha256": hashlib.sha256(
                    json.dumps([(a - int(address, 16), n) for a, n in symbols]).encode()
                ).hexdigest(),
            }
            require(len(contents) == int(size, 16), f"Incomplete {name} in {binary}")
    require(".text" in result and result[".text"]["function_entry_symbols"] > 0,
            f"No identifiable hot function entries in {binary}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("bolt", "baseline", "merge-fdata", "apps", "sources", "out"):
        parser.add_argument("--" + name, type=lambda v: Path(v).resolve(), required=True)
    parser.add_argument("--cpu", type=int)
    parser.add_argument("--trials", type=int, default=21)
    parser.add_argument("--prepare-only", action="store_true")
    args = parser.parse_args()
    if args.trials < 1:
        parser.error("--trials must be positive")
    cpus = sorted(os.sched_getaffinity(0))
    cpu = cpus[min(2, len(cpus) - 1)] if args.cpu is None else args.cpu
    if cpu not in cpus:
        parser.error(f"CPU {cpu} is outside allowed set {cpus}")
    os.sched_setaffinity(0, {cpu})
    signal.signal(signal.SIGALRM, timeout_handler)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    if any(out.iterdir()):
        parser.error("Use a fresh output directory to preserve prior observations.")
    inputs = out / "inputs"
    inputs.mkdir()
    env = dict(os.environ, LC_ALL="C", TZ="UTC")

    def command(argv, log):
        with (out / "commands.jsonl").open("a") as commands:
            commands.write(json.dumps({"log": log, "argv": list(map(str, argv))}) + "\n")
        with (out / (log + ".log")).open("wb") as record:
            subprocess.run(argv, env=env, stdout=record, stderr=subprocess.STDOUT,
                           check=True, timeout=300)

    for mode, size, seed in [("train", 30000, 104729), ("aggregate", 160000, 130363),
                             ("join", 190000, 155921)]:
        (inputs / (mode + ".sql")).write_text(sqlite_workload(size, seed, mode))
    sqlite = args.sources / "sqlite-amalgamation-3540100"
    bzip = args.sources / "bzip2-1.0.8"
    train = (sqlite / "sqlite3.h").read_bytes() + (bzip / "README").read_bytes() + (bzip / "manual.xml").read_bytes()
    test = (sqlite / "sqlite3.c").read_bytes()
    for label, contents in [("train", train), ("test", test)]:
        (inputs / (label + ".txt")).write_bytes(contents)
        (inputs / (label + ".bz2")).write_bytes(bz2.compress(contents, compresslevel=9))
    (inputs / "invalid.sql").write_text(".bail on\nCREATE TABLE t(x UNIQUE);\nINSERT INTO t VALUES(1),(1);\n")
    (inputs / "truncated.bz2").write_bytes((inputs / "test.bz2").read_bytes()[:4096])
    report(out / "inputs.json", {p.name: {"bytes": p.stat().st_size, "sha256": sha(p)}
                                for p in sorted(inputs.iterdir())})
    app_build = json.loads((args.apps / "build.json").read_text())
    for app in ("sqlite3", "bzip2"):
        require(sha(args.apps / app) == app_build["applications"][app]["sha256"],
                f"{app} hash differs from build.json")
    report(out / "environment.json", {
        "started_utc": datetime.now(timezone.utc).isoformat(), "platform": platform.platform(),
        "proc_cpuinfo": Path("/proc/cpuinfo").read_text(), "cpu": cpu,
        "profile": "BOLT software instrumentation", "order_seed": SEED, "trials": args.trials,
        "tool": {str(p): {"sha256": sha(p), "version": subprocess.check_output([p, "--version"], text=True)}
                 for p in (args.bolt, args.baseline)},
        "shared_bolt_args": COMMON, "app_build": app_build,
        "merge_fdata_sha256": sha(args.merge_fdata), "python_version": platform.python_version(),
        "timer": "monotonic perf_counter_ns; blocking waitpid; SIGALRM timeout; includes spawn and output",
    })
    cases = {
        "sqlite-aggregate": ("sqlite3", ["-batch", ":memory:"], "aggregate.sql", 0),
        "sqlite-join": ("sqlite3", ["-batch", ":memory:"], "join.sql", 0),
        "bzip2-compress": ("bzip2", ["-9c"], "test.txt", 0),
        "bzip2-decompress": ("bzip2", ["-dc"], "test.bz2", 0),
        "sqlite-constraint": ("sqlite3", ["-batch", ":memory:"], "invalid.sql", 1),
        "bzip2-truncated": ("bzip2", ["-dc"], "truncated.bz2", 2),
    }
    training = {
        "sqlite3": [("sqlite3", ["-batch", ":memory:"], "train.sql", 0)],
        "bzip2": [("bzip2", ["-9c"], "train.txt", 0), ("bzip2", ["-dc"], "train.bz2", 0)],
    }

    def execute(binary, case):
        _, argv, source, expected_exit = case
        stdout, stderr = out / "current.stdout", out / "current.stderr"
        with (inputs / source).open("rb") as fin, stdout.open("wb") as fout, stderr.open("wb") as ferr:
            duration, status = timed_run([binary, *argv], fin, fout, ferr, env)
        if status != expected_exit:
            raise RuntimeError(f"{binary} {source}: expected status {expected_exit}, got "
                               f"{status}: {stderr.read_text(errors='replace')[-1000:]}")
        return duration, {"exit": status, "stdout_sha256": sha(stdout),
                          "stderr_sha256": sha(stderr), "stdout_bytes": stdout.stat().st_size,
                          "stderr_bytes": stderr.stat().st_size}

    expected = {}
    for name, case in cases.items():
        _, expected[name] = execute(args.apps / case[0], case)
        stdout = out / "current.stdout"
        if name.startswith("sqlite-") and case[3] == 0:
            require(b"\nok\n" in stdout.read_bytes(), "SQLite integrity_check failed")
        if name == "sqlite-constraint":
            require(b"UNIQUE constraint failed" in (out / "current.stderr").read_bytes(),
                    "Expected SQLite constraint diagnostic")
        if name == "bzip2-truncated":
            require(b"ends unexpectedly" in (out / "current.stderr").read_bytes(),
                    "Expected bzip2 early end-of-stream diagnostic")
        if name == "bzip2-compress":
            require(bz2.decompress(stdout.read_bytes()) == test, "bzip2 roundtrip failed")
        if name == "bzip2-decompress":
            require(stdout.read_bytes() == test, "bzip2 decompressed content mismatch")

    variants = {
        "stock": (args.baseline, []), "disabled": (args.bolt, []),
        "uniform16": (args.baseline, ["--align-functions-max-bytes=16"]),
        "uniform0": (args.baseline, ["--align-functions-max-bytes=0"]),
        "cold": (args.bolt, [ENABLE]),
    }
    binaries = {}
    layout = {}
    guards = {}
    for app, workloads in training.items():
        original = args.apps / app
        profiles = []
        for i, case in enumerate(workloads):
            instrumented = out / f"{app}.instrumented-{i}"
            profile = out / f"{app}.train-{i}.fdata"
            command([args.bolt, original, "-o", instrumented, "--instrument",
                     f"--instrumentation-file={profile}", "--instrumentation-file-append-pid=0",
                     "--no-threads"], f"{app}.instrument-{i}")
            execute(instrumented, case)
            require(profile.stat().st_size > 0, f"Empty training profile: {profile}")
            profiles.append(profile)
        merged = out / (app + ".fdata")
        with merged.open("wb") as output, (out / (app + ".merge.log")).open("wb") as error:
            subprocess.run([args.merge_fdata, *profiles], stdout=output, stderr=error,
                           check=True, timeout=120, env=env)
        layout[app] = {"profile_sha256": sha(merged), "original_sha256": sha(original)}
        for name, (tool, extra) in variants.items():
            binary = out / "binaries" / name / app
            binary.parent.mkdir(parents=True, exist_ok=True)
            command([tool, original, "-o", binary, "--data", merged, *COMMON, *extra],
                    f"{app}.{name}")
            binaries[app, name] = binary
            layout[app][name] = {"file_bytes": binary.stat().st_size, "sha256": sha(binary),
                                 "sections": sections(binary, env)}
        require(layout[app]["stock"]["sha256"] == layout[app]["disabled"]["sha256"],
                f"{app}: disabled option differs from upstream")
        guards[app] = {"flag_off_matches_stock": True}
        stock = layout[app]["stock"]["sections"]
        cold = layout[app]["cold"]["sections"]
        for result in (stock, cold):
            require(".text.cold" in result and result[".text.cold"]["bytes"] > 0,
                    f"{app}: benchmark did not generate a cold section")
        guards[app]["hot_bytes_same"] = stock[".text"]["bytes"] == cold[".text"]["bytes"]
        guards[app]["hot_named_entry_layout_same"] = (
            stock[".text"]["named_entry_layout_sha256"] == cold[".text"]["named_entry_layout_sha256"]
        )
        guards[app]["cold_bytes_saved"] = stock[".text.cold"]["bytes"] - cold[".text.cold"]["bytes"]
        for label, extra in [("no_profile", []), ("no_relocs", ["--relocs=0", "--data", merged])]:
            hashes = []
            for suffix, state in [("off", []), ("on", [ENABLE])]:
                binary = out / f"{app}.{label}.{suffix}"
                command([args.bolt, original, "-o", binary, "--no-threads", "--bolt-info=0",
                         "--lite=0", *extra, *state], binary.name)
                hashes.append(sha(binary))
            require(hashes[0] == hashes[1], f"{app}: {label} guard differs: {hashes}")
            guards[app][label + "_matches_off"] = True
        compact_at_zero = out / f"{app}.uniform0-with-cold"
        command([args.bolt, original, "-o", compact_at_zero, "--data", merged, *COMMON,
                 "--align-functions-max-bytes=0", ENABLE], compact_at_zero.name)
        require(sha(compact_at_zero) == layout[app]["uniform0"]["sha256"],
                f"{app}: zero optional alignment budget guard failed")
        guards[app]["zero_optional_budget_matches_uniform0"] = True
        print(app, {v: {s: m["bytes"] for s, m in layout[app][v]["sections"].items()}
                    for v in variants}, flush=True)
    report(out / "layout.json", layout)
    report(out / "guards.json", guards)
    for name, case in cases.items():
        for variant in variants:
            _, observed = execute(binaries[case[0], variant], case)
            if observed != expected[name]:
                raise RuntimeError(f"Output differs for {name} / {variant}: {observed}")
    report(out / "correctness.json", {"comparisons_passed": len(cases) * len(variants),
                                     "reference": expected, "variants": list(variants)})
    print("All correctness checks passed", flush=True)
    if not args.prepare_only:
        rng = random.Random(SEED)
        summary = {}
        timed = ("stock", "uniform16", "uniform0", "cold")
        with (out / "timings.csv").open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["case", "trial", "order", "variant", "ns", "stdout_sha256", "stderr_sha256"])
            for name, case in cases.items():
                if case[3] != 0:
                    continue
                for variant in timed:
                    execute(binaries[case[0], variant], case)
                elapsed = {v: [] for v in timed}
                for trial in range(1, args.trials + 1):
                    order = list(timed)
                    rng.shuffle(order)
                    for i, variant in enumerate(order, 1):
                        ns, observed = execute(binaries[case[0], variant], case)
                        require(observed == expected[name], f"{name}/{variant}: timed output differs")
                        elapsed[variant].append(ns)
                        writer.writerow([name, trial, i, variant, ns, observed["stdout_sha256"],
                                         observed["stderr_sha256"]])
                    stream.flush()
                summary[name] = {"samples_per_variant": args.trials,
                                 "median_ns": {v: statistics.median(s) for v, s in elapsed.items()},
                                 "stock_over_cold": {}}
                ratios = [x/y for x, y in zip(elapsed["stock"], elapsed["cold"])]
                boot = random.Random(42)
                estimates = sorted(statistics.median(boot.choices(ratios, k=len(ratios)))
                                   for _ in range(10000))
                summary[name]["stock_over_cold"] = {
                    "median": statistics.median(ratios), "bootstrap_95ci": [estimates[249], estimates[9749]],
                }
                print(name, summary[name], flush=True)
        report(out / "summary.json", summary)
    (out / "current.stdout").unlink()
    (out / "current.stderr").unlink()


if __name__ == "__main__":
    main()
