#!/bin/bash
# waits for train PID 854293; then train report; then holdout ONCE (driver refuses if LOCK exists); then final report.
cd <brain-root>/backtests/round2-2026-12/code
PY=<brain-root>/backtests/.venv/bin/python
while kill -0 854293 2>/dev/null; do sleep 30; done
sleep 5
grep -q "exit_code=0" ../run-logs/train.log && [ -f ../results-train.json ] || { echo "CHAIN STOP: train did not exit 0 or no results-train.json"; exit 1; }
echo "train report start $(date '+%F %T %Z')"; $PY report_round2_v4.py train > ../run-logs/report-train.log 2>&1; echo "train report exit=$?"
[ -e ../results-holdout.LOCK ] || [ -e ../results-holdout.json ] && { echo "CHAIN STOP: holdout already started"; exit 1; }
date '+%F %T %Z' > ../run-logs/holdout.start; echo "holdout start $(cat ../run-logs/holdout.start)"
S=$(date +%s); T0=$(awk '{print $14+$15}' /proc/self/stat)
$PY run_round2_v4.py holdout > ../run-logs/holdout.log 2>&1; rc=$?
echo "exit_code=$rc elapsed_s=$(( $(date +%s) - S ))" >> ../run-logs/holdout.log
[ $rc -eq 0 ] || { echo "CHAIN STOP: holdout exit $rc"; exit 1; }
echo "final report start $(date '+%F %T %Z')"; $PY report_round2_v4.py final > ../run-logs/report-final.log 2>&1; echo "final report exit=$?"
echo "chain done $(date '+%F %T %Z')"
