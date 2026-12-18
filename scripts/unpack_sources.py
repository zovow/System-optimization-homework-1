#!/usr/bin/env python3
"""Verify and unpack the two pinned upstream source archives."""
import hashlib
import json
import sys
import tarfile
import zipfile
from pathlib import Path


def sha(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def check_member(root, name):
    destination = (root / name).resolve()
    if destination == root or root not in destination.parents or Path(name).is_absolute():
        raise ValueError("Unexpected member path: " + name)


def unpack(root):
    root = root.resolve()
    lock = json.loads((root / "sources.lock.json").read_text())
    for item in lock["sources"]:
        archive = root / item["filename"]
        if archive.stat().st_size != item["bytes"] or sha(archive) != item["sha256"]:
            raise RuntimeError("Source archive checksum mismatch: " + str(archive))
        if archive.suffix == ".zip":
            with zipfile.ZipFile(archive) as contents:
                for name in contents.namelist():
                    check_member(root, name)
                contents.extractall(root)
        else:
            with tarfile.open(archive) as contents:
                for member in contents.getmembers():
                    check_member(root, member.name)
                    if not (member.isfile() or member.isdir()):
                        raise ValueError("Unexpected tar member type: " + member.name)
                contents.extractall(root)
    return lock


if __name__ == "__main__":
    unpack(Path(sys.argv[1]))
