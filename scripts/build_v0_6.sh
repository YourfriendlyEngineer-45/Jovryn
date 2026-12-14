#!/bin/bash
set -e
TARGET=${1:-aarch64}
mkdir -p out
echo "== Jovryn v0.6 build $TARGET =="
python3 -m src.compiler jov/lexer.jov -o "out/lexer_${TARGET}" --target "$TARGET"
echo "built out/lexer_${TARGET}"
python3 -m src.compiler jov/parser.jov -o "out/parser_${TARGET}" --target "$TARGET"
echo "built out/parser_${TARGET}"
python3 -m src.compiler jov/jovc.jov -o "out/jovc_v06_${TARGET}" --target "$TARGET"
echo "built out/jovc_v06_${TARGET}"
ls -l out/
