#!/usr/bin/env bash
# Generic idempotent restore-all.sh template (v1.1).
#   restore_all.sh --check   read-only status check; exits 1 if anything is missing
#   restore_all.sh           repairs missing cron/services safely (never starts duplicates)
# Never kills or signals running heavy backtest jobs.
# Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

set -euo pipefail

BRAIN_DIR="${BRAIN_DIR:-.}"
HEALTH_DIR="${BRAIN_HEALTH_DIR:-$BRAIN_DIR/box-health}"
LOCK_FILE="$HEALTH_DIR/restore.run.lock"
MODE="${1:-run}"

mkdir -p "$HEALTH_DIR"

if [ "$MODE" != "--check" ]; then
  exec 7>"$LOCK_FILE"
  if ! flock -n 7; then
    echo "another restore_all.sh is running"
    exit 0
  fi
fi

MISSING=0
if ! pgrep -x cron >/dev/null 2>&1; then
  echo "MISSING: cron daemon"
  MISSING=1
  if [ "$MODE" != "--check" ] && command -v service >/dev/null 2>&1; then
    # Close fd 7 so spawned daemon never inherits our lock!
    service cron start 7>&- || true
  fi
fi

if [ -f "$HEALTH_DIR/crontab.saved" ]; then
  if [ "$MODE" = "--check" ]; then
    python3 -B "$BRAIN_DIR/ops/reliability/auto_restore.py" --state-dir "$HEALTH_DIR" --dry-run
  else
    python3 -B "$BRAIN_DIR/ops/reliability/auto_restore.py" --state-dir "$HEALTH_DIR" 7>&-
  fi
fi

if [ "$MODE" = "--check" ] && [ "$MISSING" -ne 0 ]; then
  exit 1
fi
exit 0
