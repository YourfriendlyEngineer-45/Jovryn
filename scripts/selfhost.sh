#!/bin/bash
set -e
TARGET=${1:-aarch64}
mkdir -p out
echo "== selfhost v0.5 $TARGET =="
cat jov/compiler.jov jov/compiler_elf_*.jov > out/_jovc_combined.jov
python3 -m src.compiler out/_jovc_combined.jov -o "out/jovc_${TARGET}" --target "$TARGET"
./out/jovc_${TARGET}
chmod +x out/hello_selfhosted
./out/hello_selfhosted
