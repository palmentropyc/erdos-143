#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$SCRIPT_DIR"
mkdir -p logs

echo "Running primary verification (verify_all.py)..."
python3 verify_all.py > logs/verify_all.log 2>&1
cat logs/verify_all.log

echo ""
echo "Running independent verification (verify_independent.py)..."
python3 verify_independent.py > logs/verify_independent.log 2>&1
cat logs/verify_independent.log

echo ""
echo "Checking zero assert statements in Python scripts..."
if grep -rnE '^\s*assert\b' verify_all.py verify_independent.py; then
    echo "ERROR: found assert statement in verification scripts" >&2
    exit 1
fi
echo "OK: zero assert statements."
