#!/usr/bin/env bash
# Build the tools image first, then export only the runtime for the experiment.
set -euo pipefail
project=$(cd "$(dirname "$0")/.." && pwd)
payload=${BOLT_PAYLOAD:-${BOLT_BUILD_ROOT:-$project/build}/payload}
stage=$(mktemp -d "${TMPDIR:-/tmp}/bolt-image.XXXXXXXX")
tag=bolt-cold-align:20261130-local
output="$project/artifacts/bolt-cold-align_20261130-local.docker.tar.xz"
trap 'rm -rf "$stage"' EXIT
mkdir -p "$stage"/{payload,scripts,patch,workloads/{prebuilt,sources}} "$project/artifacts"
cp -R "$payload"/{baseline,patched} "$stage/payload/"
cp "$project/0001-compact-cold-function-alignment.patch" "$stage/patch/"
cp "$project/scripts/"{experiment,build_apps,unpack_sources}.py "$stage/scripts/"
cp "$project/upstream.lock.json" "$stage/"
cp "$project/docker/Dockerfile" "$stage/Dockerfile"
cp "$project/workloads/sources/"{*.zip,*.tar.gz,sources.lock.json} "$stage/workloads/sources/"
cp "$project/workloads/prebuilt/"{bzip2,sqlite3,build.json} "$stage/workloads/prebuilt/"
docker build --platform=linux/amd64 --pull=false -t bolt-cold-align:20261130-build "$stage"
docker build --platform=linux/amd64 --pull=false -t "$tag" "$project/docker/runtime"
docker save "$tag" > "$stage/runtime.tar"
python3 "$project/docker/repack.py" "$stage/runtime.tar" "$stage/image-docker.tar"
xz -T1 -6 --lzma2=dict=64MiB -c "$stage/image-docker.tar" > "$stage/image.tar.xz"
xz -t "$stage/image.tar.xz"
mv "$stage/image.tar.xz" "$output"
printf 'Saved %s to %s\n' "$tag" "$output"
