#!/bin/sh
# Reproduce every verification in the final audit.  Standard library only.
set -e
PY=${1:-python3}
R=$(date +%Y%m%d-%H%M%S); mkdir -p "out/$R"; echo "$R" > out/RUNID
for f in cpAB cpCD cpEFH cpResultE cpRev; do
  echo "--- $f"
  "$PY" "code/$f.py" > "out/$R/$f.log" 2>&1
  grep -E "\[(PASS|FAIL)\]" "out/$R/$f.log" | sed 's/^/  /'
done
echo; echo "PASS: $(grep -h '\[PASS\]' out/$R/*.log | wc -l)   FAIL: $(grep -h '\[FAIL\]' out/$R/*.log | wc -l)"
