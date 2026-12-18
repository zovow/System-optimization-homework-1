#!/usr/bin/env bash
# Build stock and patched BOLT with the same native x86-64 Linux toolchain.
set -euo pipefail
if [[ $# -gt 1 || ( $# -eq 1 && $1 != --check ) ]]; then
    echo "Usage: $0 [--check]" >&2
    exit 2
fi
project=$(cd "$(dirname "$0")/.." && pwd)
work=$(mkdir -p "${BOLT_BUILD_ROOT:-$project/build}" && cd "${BOLT_BUILD_ROOT:-$project/build}" && pwd)
read_lock() { python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]])' "$project/upstream.lock.json" "$1"; }
pin=$(read_lock commit)
archive="$work/$pin.tar.gz"
if [[ ! -f "$archive" ]]; then
    curl -fL --retry 3 "$(read_lock archive)" -o "$archive.partial"
    mv "$archive.partial" "$archive"
fi
python3 -B - "$project/scripts" "$archive" "$(read_lock archive_sha256)" <<'PYHASH'
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from unpack_sources import sha
if sha(Path(sys.argv[2])) != sys.argv[3]:
    sys.exit("LLVM source archive checksum mismatch: " + sys.argv[2])
PYHASH
# Extract only the directories used by this configuration. Fresh extraction
# keeps interruptions and previous patch applications out of subsequent builds.
stage=$(mktemp -d "$work/extract.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT
prefix="llvm-project-$pin"
if [[ ${1:-} == --check ]]; then
    tar -xzf "$archive" -C "$stage" "$prefix/bolt/lib/Core/BinaryEmitter.cpp"
else
    tar -xzf "$archive" -C "$stage" "$prefix"/{bolt,cmake,llvm,libc,third-party}
fi
source_dir="$stage/$prefix"
patch="$project/0001-compact-cold-function-alignment.patch"
git -C "$source_dir" init -q
git -C "$source_dir" apply --check "$patch"
apply_and_compare() {
    git -C "$source_dir" apply "$patch"
    for file in bolt/lib/Core/BinaryEmitter.cpp bolt/test/X86/compact-cold-function-alignment.s; do
        cmp "$source_dir/$file" "$project/$file"
    done
    echo "Patched BOLT source and regression test match the repository."
}
if [[ ${1:-} == --check ]]; then
    apply_and_compare
    exit 0
fi
cmake -G Ninja -S "$source_dir/llvm" -B "$stage/obj" -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_FLAGS_RELEASE="-O1 -DNDEBUG" -DCMAKE_CXX_FLAGS_RELEASE="-O1 -DNDEBUG" \
    -DLLVM_TARGETS_TO_BUILD=X86 -DLLVM_ENABLE_PROJECTS=bolt -DBOLT_ENABLE_RUNTIME=ON \
    -DLLVM_ENABLE_ASSERTIONS=ON -DLLVM_INCLUDE_TESTS=OFF -DLLVM_INCLUDE_BENCHMARKS=OFF \
    -DLLVM_INCLUDE_EXAMPLES=OFF -DLLVM_INCLUDE_DOCS=OFF -DLLVM_ENABLE_ZLIB=OFF \
    -DLLVM_ENABLE_ZSTD=OFF -DLLVM_ENABLE_LIBXML2=OFF -DLLVM_ENABLE_CURL=OFF \
    -DLLVM_ENABLE_HTTPLIB=OFF -DLLVM_PARALLEL_LINK_JOBS=1 -DLLVM_FORCE_VC_REVISION="$pin" \
    -DLLVM_FORCE_VC_REPOSITORY=https://github.com/llvm/llvm-project
build_tools() { cmake --build "$stage/obj" -j "${JOBS:-4}" --target llvm-bolt merge-fdata; }
build_tools
mkdir -p "$work/payload"/{baseline,patched}/{bin,lib}
install -m 755 "$stage/obj/bin/"{llvm-bolt,merge-fdata} "$work/payload/baseline/bin/"
install -m 644 "$stage/obj/lib/"{libbolt_rt_instr.a,libbolt_rt_hugify.a} "$work/payload/baseline/lib/"
install -m 644 "$source_dir/bolt/LICENSE.TXT" "$work/payload/baseline/"
apply_and_compare
build_tools
install -m 755 "$stage/obj/bin/"{llvm-bolt,merge-fdata} "$work/payload/patched/bin/"
install -m 644 "$stage/obj/lib/"{libbolt_rt_instr.a,libbolt_rt_hugify.a} "$work/payload/patched/lib/"
install -m 644 "$source_dir/bolt/LICENSE.TXT" "$work/payload/patched/"
