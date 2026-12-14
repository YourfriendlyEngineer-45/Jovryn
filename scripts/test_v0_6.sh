#!/bin/bash
set -e
TARGET=${1:-aarch64}
mkdir -p out
echo "== lexer =="
./out/lexer_${TARGET} | tee out/lexer.out
grep -q "lexer ok" out/lexer.out
grep -q "NUMBER" out/lexer.out
grep -q "IDENT" out/lexer.out
echo "lexer ok"
echo "== parser =="
./out/parser_${TARGET} | tee out/parser.out
grep -q "FN" out/parser.out
grep -q "LET" out/parser.out
grep -q "CALL" out/parser.out
grep -q "RETURN" out/parser.out
grep -q "parser ok" out/parser.out
echo "parser ok"
echo "== jovc v0.6 =="
./out/jovc_v06_${TARGET} | tee out/jovc.out
grep -q "jovc ok" out/jovc.out
cat out/ir.txt
grep -q "FN" out/ir.txt
grep -q "LET" out/ir.txt
grep -q "CALL" out/ir.txt
grep -q "RETURN" out/ir.txt
echo "jovc ok"
echo "all v0.6 tests pass"
