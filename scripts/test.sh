#!/bin/bash
# test.sh - test all binaries, no manual steps
set -e
TARGET=${1:-aarch64}
echo "== test $TARGET =="
for f in out/*_${TARGET}; do
  echo "--- $f ---"
  "$f" || echo "exit $?"
done
echo "== expected =="
echo "hello: 42 + hello jovryn"
echo "lexer_test: 4 + tokens"
echo "gc_test: gc done"
echo "raw_test: raw ok"
echo "print_int_test: 0 1 42 999 12345 -7 each on new line"
