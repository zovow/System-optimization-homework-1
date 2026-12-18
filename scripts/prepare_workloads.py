#!/usr/bin/env python3
"""Fetch the two pinned source archives, verify them and build the workloads."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from unpack_sources import sha


def main():
    scripts = Path(__file__).resolve().parent
    workloads = scripts.parent / "workloads"
    source = workloads / "sources"
    lock = json.loads((source / "sources.lock.json").read_text())
    for item in lock["sources"]:
        archive = source / item["filename"]
        if archive.exists():
            continue  # build_apps.py verifies cached files before extracting them.
        with tempfile.TemporaryDirectory(dir=source) as temp:
            part = Path(temp) / archive.name
            subprocess.run(["curl", "-fL", "--retry", "3", "-o", str(part), item["url"]],
                           check=True)
            if part.stat().st_size != item["bytes"] or sha(part) != item["sha256"]:
                raise RuntimeError(f"Unexpected source archive: {archive.name}")
            part.replace(archive)
    subprocess.run([sys.executable, str(scripts / "build_apps.py"), "--sources", str(source),
                    "--out", str(workloads / "prebuilt")], check=True)


if __name__ == "__main__":
    main()
