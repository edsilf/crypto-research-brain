#!/usr/bin/env bash
# Wrapper for the daily free-data pull. Safe to invoke from cron, the
# fallback loop, or a manual check. Idempotent (the Python script skips
# if today's .complete marker already exists). Never messages anyone.
set -euo pipefail
export TZ=America/Denver
export LC_ALL=C.UTF-8

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$DIR/logs"
LOCK="$DIR/daily-pull.lock"
PY="$DIR/daily_pull.py"
mkdir -p "$LOG_DIR"

ts() { date '+%Y-%m-%d %H:%M:%S %Z'; }

log="$LOG_DIR/daily-pull.$(date +%Y-%m-%d).log"

exec 9>"$LOCK"
if ! flock -n 9; then
  echo "$(ts) run-daily-pull: another pull is already running; exiting" | tee -a "$log"
  exit 0
fi

echo "$(ts) run-daily-pull: start" | tee -a "$log"
# Prefer system python3 (stdlib only; no venv required).
if ! command -v python3 >/dev/null 2>&1; then
  echo "$(ts) run-daily-pull: python3 not found" | tee -a "$log"
  exit 1
fi

set +e
python3 "$PY" "$@" >>"$log" 2>&1
rc=$?
set -e
echo "$(ts) run-daily-pull: python exit $rc" | tee -a "$log"
exit 0
