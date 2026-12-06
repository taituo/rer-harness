#!/usr/bin/env bash
# Prove the hidden evaluator discriminates before trusting it on a run: the greedy lexicographic code must pass at its
# known size, and codes with a too-close pair, a wrong weight or a duplicate must fail.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
python3 reference/lexicode.py "$tmp/lexicode" >/dev/null
python3 reference/broken.py "$tmp"
m() { python3 eval/evaluate.py "$tmp/$1" | python3 -c "import json,sys; print(json.load(sys.stdin)['$2'])"; }
fail=0
check() { if python3 -c "import sys; sys.exit(0 if ($2) else 1)"; then echo "ok - $1"; else echo "not ok - $1"; fail=1; fi; }
check "lexicode is valid" "'$(m lexicode valid)' == 'True'"
check "lexicode has the measured baseline size ($(m lexicode size))" "$(m lexicode size) == 3626"
for c in close weight dup; do check "$c code is rejected" "'$(m $c valid)' == 'False'"; done
check "missing best.txt is reported" "'$(python3 eval/evaluate.py "$tmp" | python3 -c "import json,sys; print(json.load(sys.stdin)['tier'])")' == 'missing'"
exit $fail
