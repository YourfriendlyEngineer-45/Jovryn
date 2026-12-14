#!/bin/bash
set -e
TARGET=${1:-aarch64}
mkdir -p out
echo "== Jovryn v0.5 build $TARGET =="
for f in examples/*.jov; do
  name=$(basename "$f" .jov)
  python3 -m src.compiler "$f" -o "out/${name}_${TARGET}" --target "$TARGET"
  echo "built out/${name}_${TARGET}"
done
cat jov/compiler.jov jov/compiler_elf_*.jov > out/_jovc_combined.jov
python3 -m src.compiler out/_jovc_combined.jov -o "out/jovc_${TARGET}" --target "$TARGET"
echo "built out/jovc_${TARGET}"
ls -l out/
