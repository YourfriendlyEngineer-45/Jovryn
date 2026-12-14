#!/bin/bash
# build.sh - build all, one command. Usage: bash scripts/build.sh [aarch64|x86_64]
set -e
TARGET=${1:-aarch64}
mkdir -p out
echo "== Jovryn v0.4 build target=$TARGET =="
for f in examples/*.jov; do
  name=$(basename "$f" .jov)
  python3 -m src.compiler "$f" -o "out/${name}_${TARGET}" --target "$TARGET"
  echo "built out/${name}_${TARGET}"
done
echo "== done =="
ls -l out/
