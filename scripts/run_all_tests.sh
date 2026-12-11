#!/bin/bash

set -o pipefail

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PROJECT_DIR"

EVIDENCE_DIR="docs/quality/test-evidence"
mkdir -p "$EVIDENCE_DIR"

TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
LOG_FILE="$EVIDENCE_DIR/full-test-run-$TIMESTAMP.txt"

echo "===================================="
echo "       PHISHGUARD TEST RUN"
echo "===================================="
echo "Date: $(date)"
echo "Evidence: $LOG_FILE"
echo ""

source venv/bin/activate

python manage.py test --verbosity 2 2>&1 | tee "$LOG_FILE"

TEST_STATUS=${PIPESTATUS[0]}

echo ""
echo "===================================="

if [ "$TEST_STATUS" -eq 0 ]; then
    echo "RESULT: ALL DISCOVERED TESTS PASSED"
else
    echo "RESULT: TESTS FAILED"
fi

echo "Exit code: $TEST_STATUS"
echo "Evidence saved: $LOG_FILE"
echo "===================================="

exit "$TEST_STATUS"
