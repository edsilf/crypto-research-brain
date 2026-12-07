#!/usr/bin/env bash
# Idempotent catch-up for the 06:00 America/Denver daily pull (Technician 2026-12-04).
# Runs scripts/daily-pulls/run-daily-pull.sh when it is past 06:00 MST and today's .complete marker is missing
# (cron slot skipped because the box was paused/replaced). That script is flock-guarded and the pull is
# date-idempotent, so a rerun is safe. Limits: >= 30 min between attempts, max 3 attempts per day.
# Never messages anyone. Does not trade. Env overrides exist for tests only.
export TZ=America/Denver LC_ALL=C.UTF-8
RAW="${DAILY_RAW:-<brain-root>/raw/research/daily}"
PULL="${PULL_CMD:-<brain-root>/scripts/daily-pulls/run-daily-pull.sh}"
ST="${CATCHUP_STATE:-<brain-root>/ops/box-watchdog/state/catchup}"
LOG="${CATCHUP_LOG:-<brain-root>/ops/box-watchdog/state/catchup.log}"
HHMM="${NOW_HHMM:-$(date +%H%M)}"
DAY="${NOW_DAY:-$(date +%F)}"
mkdir -p "$ST"
[ "$((10#$HHMM))" -lt 600 ] && { echo "before 06:00, nothing to catch up"; exit 0; }
[ -f "$RAW/$DAY/.complete" ] && { echo "$DAY already complete"; exit 0; }
exec 8>"$ST/lock"; flock -n 8 || { echo "another catch-up is running"; exit 0; }
n=0; last=0
[ -f "$ST/$DAY.attempts" ] && read -r n last < "$ST/$DAY.attempts"
now=$(date +%s)
[ "${n:-0}" -ge 3 ] && { echo "max attempts reached for $DAY"; exit 0; }
[ $((now-${last:-0})) -lt 1800 ] && { echo "last attempt < 30 min ago"; exit 0; }
echo "$((n+1)) $now" > "$ST/$DAY.attempts"
echo "$(date '+%F %T %Z') catch-up attempt $((n+1)) for $DAY: running $PULL" >> "$LOG"
nohup "$PULL" >> "$LOG" 2>&1 &
echo "started catch-up pull (attempt $((n+1)))"
