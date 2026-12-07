#!/usr/bin/env bash
# Fallback scheduler used only when cron cannot be installed or started.
# Sleeps until the next 06:00 America/Denver, then runs the daily pull.
# Idempotent: the pull itself refuses to run twice on the same Denver date.
# Does not message anyone.
set -euo pipefail
export TZ=America/Denver
export LC_ALL=C.UTF-8

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$DIR/logs"
PIDFILE="$DIR/scheduler-loop.pid"
mkdir -p "$LOG_DIR"
log="$LOG_DIR/scheduler-loop.log"

ts() { date '+%Y-%m-%d %H:%M:%S %Z'; }

echo $$ > "$PIDFILE"
echo "$(ts) scheduler-loop: started pid=$$" >>"$log"

seconds_until_next_6am() {
  # DST-safe: ask date(1) for today's and tomorrow's 06:00 in TZ=America/Denver.
  local now today6 tomorrow6
  now="$(date +%s)"
  today6="$(date -d 'today 06:00:00' +%s)"
  if [ "$now" -lt "$today6" ]; then
    echo $((today6 - now))
  else
    tomorrow6="$(date -d 'tomorrow 06:00:00' +%s)"
    echo $((tomorrow6 - now))
  fi
}

while true; do
  wait_s="$(seconds_until_next_6am)"
  # Cap an individual sleep so a clock jump or DST change cannot overshoot by a full day
  # without being rechecked, but do not wake so often that it becomes a busy loop.
  if [ "$wait_s" -gt 3600 ]; then
    chunk=3600
  elif [ "$wait_s" -lt 1 ]; then
    chunk=1
  else
    chunk="$wait_s"
  fi
  echo "$(ts) scheduler-loop: sleeping ${chunk}s (next 06:00 in ${wait_s}s)" >>"$log"
  sleep "$chunk" || true
  now_s="$(date +%s)"
  target="$(date -d 'today 06:00:00' +%s)"
  # Run when we are at or just past 06:00, but only in a short window so a
  # restart at 18:00 does not fire immediately. The pull is also date-idempotent.
  hour="$(date +%H)"
  minute="$(date +%M)"
  if [ "$hour" = "06" ] && [ "$minute" -lt 15 ]; then
    echo "$(ts) scheduler-loop: firing daily pull" >>"$log"
    "$DIR/run-daily-pull.sh" >>"$log" 2>&1 || echo "$(ts) scheduler-loop: pull wrapper exited $?" >>"$log"
    # After a fire, sleep past the 15-minute window so we cannot double-fire.
    sleep 900 || true
  fi
done
