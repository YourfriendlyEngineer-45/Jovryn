#!/bin/bash
# split_check.sh - enforce small files rule: any .py >6KB fails
set -e
echo "== split check: all .py must be <6KB for phone copy =="
fail=0
for f in $(find src jov \( -name '*.py' -o -name '*.jov' \)); do
  sz=$(wc -c < "$f")
  if [ "$sz" -gt 6144 ]; then echo "TOO LARGE: $f $sz bytes"; fail=1; else echo "ok $f $sz"; fi
done
if [ "$fail" -eq 1 ]; then echo "SPLIT NEEDED"; exit 1; else echo "all small, phone-copy ok"; fi
