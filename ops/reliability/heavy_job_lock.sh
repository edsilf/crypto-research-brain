#!/usr/bin/env bash
# Single-heavy-job slot wrapper (v1.1 template).
# Ensures only ONE heavy backtest, stress test, or transcription runs at a time,
# preventing OOM kills and system lag.
#
# Usage:  ops/reliability/heavy_job_lock.sh [--lockfile /tmp/brain-heavy-job.lock] -- <command...>
# Exits 75 immediately if another heavy job holds the slot.
#
# Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

set -euo pipefail

LOCKFILE="${BRAIN_HEAVY_LOCK:-/tmp/brain-heavy-job.lock}"
if [ "${1:-}" = "--lockfile" ]; then
  LOCKFILE="$2"
  shift 2
fi
if [ "${1:-}" = "--" ]; then
  shift
fi
if [ $# -eq 0 ]; then
  echo "Usage: heavy_job_lock.sh [--lockfile PATH] -- <command...>" >&2
  exit 2
fi

exec 9>"$LOCKFILE"
if ! flock -n 9; then
  echo "HEAVY_SLOT_BUSY: another heavy job holds $LOCKFILE" >&2
  exit 75
fi

# Run the heavy job while holding fd 9 until it finishes.
"$@"
