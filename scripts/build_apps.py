#!/usr/bin/env python3
"""Build the pinned SQLite and bzip2 applications for BOLT on Linux/x86-64."""
import argparse
import json
import subprocess
import time
from pathlib import Path

from unpack_sources import sha, unpack


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    source = args.sources.resolve()
    output = args.out.resolve()
    output.mkdir(parents=True, exist_ok=True)
    lock = unpack(source)
    flags = ["-O2", "-g", "-fno-reorder-blocks-and-partition", "-Wl,--emit-relocs"]
    sqlite = source / "sqlite-amalgamation-3540100"
    bzip = source / "bzip2-1.0.8"
    bzip_units = ["bzip2", "blocksort", "huffman", "crctable", "randtable", "compress",
                  "decompress", "bzlib"]
    commands = {
        "sqlite3": ["gcc", *flags, sqlite / "shell.c", sqlite / "sqlite3.c",
                    "-lpthread", "-ldl", "-lm", "-o", output / "sqlite3"],
        "bzip2": ["gcc", *flags, "-D_FILE_OFFSET_BITS=64",
                  *(bzip / (name + ".c") for name in bzip_units), "-o", output / "bzip2"],
    }
    manifest = {
        "compiler": subprocess.check_output(["gcc", "--version"], text=True).splitlines()[0],
        "flags": flags, "source_lock": lock, "if_conversion_disabled": False, "applications": {},
    }
    for name, argv in commands.items():
        argv = [str(x) for x in argv]
        started = time.monotonic()
        with (output / (name + ".compile.log")).open("wb") as log:
            subprocess.run(argv, stdout=log, stderr=subprocess.STDOUT, check=True)
        manifest["applications"][name] = {
            "command": argv, "sha256": sha(output / name), "build_seconds": time.monotonic()-started,
        }
    for i in (1, 2, 3):
        reference = (bzip / f"sample{i}.ref").read_bytes()
        packed = (bzip / f"sample{i}.bz2").read_bytes()
        for options, input_bytes, expected in [([f"-{i}", "-c"], reference, packed),
                                              (["-dc"], packed, reference)]:
            actual = subprocess.run([output / "bzip2", *options], input=input_bytes,
                                    stdout=subprocess.PIPE, check=True).stdout
            if actual != expected:
                raise RuntimeError(f"Upstream bzip2 test vector {i} failed: {options}")
    manifest["bzip2_upstream_vectors"] = "3 compression and 3 decompression checks passed"
    (output / "build.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
