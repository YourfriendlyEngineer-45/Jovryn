#!/bin/bash
# selfhost.sh - first selfhost step: Python compiles jov/*.jov -> Jovryn binary -> runs without Python
set -e
TARGET=${1:-aarch64}
mkdir -p out/selfhost
echo "== selfhost $TARGET =="
for f in jov/*.jov; do
  name=$(basename "$f" .jov)
  python3 -m src.compiler "$f" -o "out/selfhost/${name}_${TARGET}" --target "$TARGET"
  echo "built out/selfhost/${name}_${TARGET}"
  echo "--- run ${name} ---"
  "out/selfhost/${name}_${TARGET}" || echo "exit $?"
done
echo "== selfhost done: Jovryn code ran as binary, no Python at runtime =="
