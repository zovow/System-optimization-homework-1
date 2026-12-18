#!/usr/bin/env python3
"""Store a single linux/amd64 Docker layer without inner gzip before XZ compression."""
import gzip
import hashlib
import io
import json
import sys
import tarfile


def add(archive, path, data):
    info = tarfile.TarInfo(path)
    info.size = len(data)
    info.mode = 0o644
    archive.addfile(info, io.BytesIO(data))


def repack(source, target):
    with tarfile.open(source) as original:
        manifest, = json.load(original.extractfile("manifest.json"))
        raw = original.extractfile(manifest["Config"]).read()
        config = json.loads(raw)
        if (config["os"], config["architecture"]) != ("linux", "amd64"):
            raise ValueError("Expected a linux/amd64 image")
        layer, = manifest["Layers"]
        with original.extractfile(layer) as stream:
            fs = gzip.decompress(stream.read()) if stream.peek(2)[:2] == b"\x1f\x8b" else stream.read()
    digest = hashlib.sha256(fs).hexdigest()
    if config["rootfs"]["diff_ids"] != ["sha256:" + digest]:
        raise ValueError("Layer digest mismatch or unsupported compression")
    config_name = hashlib.sha256(raw).hexdigest() + ".json"
    meta = [{"Config": config_name, "RepoTags": manifest["RepoTags"],
             "Layers": [digest + "/layer.tar"]}]
    with tarfile.open(target, mode="w") as out:
        add(out, config_name, raw)
        add(out, digest + "/layer.tar", fs)
        add(out, "manifest.json", json.dumps(meta).encode())


if __name__ == "__main__":
    repack(*sys.argv[1:])
