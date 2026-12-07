#!/bin/bash
# Daily lookback updater (box loop, not a routine). PAPER/BACKTEST ONLY. Runs update.py once a day at/after 07:00 America/Denver
# (the box clock zone), after the previous MST day is complete. Stops after the 2027-01-01 07:00 run (window complete) or after 2027-01-03.
# Single instance: flock on state/loop.lock; pid in state/lookback_loop.pid. Do not start a second copy.
cd <brain-root>/backtests/lookback-2026 || exit 1
mkdir -p state
ALERTS=<brain-root>/ALERTS.md; LOG=state/lookback_loop.log; PY=<brain-root>/backtests/.venv/bin/python
exec 9>state/loop.lock
if ! flock -n 9; then echo "lookback_loop already running (state/loop.lock held); exiting"; exit 0; fi
echo $$ > state/lookback_loop.pid
trap 'rm -f state/lookback_loop.pid' EXIT
echo "=== $(date '+%F %T %Z') loop start pid $$" >> $LOG
while true; do
  now=$(date +%s); today=$(date +%F); hm=$(date +%H%M)
  # in-loop gap detection: iteration interval is 300 s; alert when the gap since the previous iteration is > 2x (600 s)
  if [ -f state/last_iter ]; then
    prev=$(cat state/last_iter); gap=$((now-prev))
    if [ "$gap" -gt 600 ]; then
      echo "=== $(date '+%F %T %Z') in-loop gap ${gap}s (>2x 300s)" >> $LOG
      echo "- $(date '+%F %T %Z') [Crypto Backtester] lookback_loop gap ${gap}s (>2x 300s interval; box pause or stall), see backtests/lookback-2026/state/lookback_loop.log" >> $ALERTS
    fi
  fi
  echo "$now" > state/last_iter
  last=$(cat state/last_run_date 2>/dev/null)
  if [ "$hm" -ge 0700 ] && [ "$last" != "$today" ]; then
    if [ -n "$last" ]; then
      miss=$(( ( $(date -d "$today" +%s) - $(date -d "$last" +%s) ) / 86400 - 1 ))
      [ "$miss" -ge 1 ] && echo "- $(date '+%F %T %Z') [Crypto Backtester] lookback_loop missed ${miss} daily run(s) before ${today} (last run ${last}); catch-up run appends all missing candles" >> $ALERTS
    fi
    echo "=== $(date '+%F %T %Z') update.py start" >> $LOG
    /usr/bin/timeout --kill-after=30s 90m $PY update.py >> $LOG 2>&1 9>&-
    rc=$?
    echo "$today" > state/last_run_date
    echo "=== $(date '+%F %T %Z') update.py exit $rc" >> $LOG
    [ "$rc" -ne 0 ] && echo "- $(date '+%F %T %Z') [Crypto Backtester] lookback update.py exited $rc, see backtests/lookback-2026/state/lookback_loop.log and UPDATE-LOG.jsonl" >> $ALERTS
    if tail -n 1 UPDATE-LOG.jsonl 2>/dev/null | grep -q '"final": true'; then
      echo "=== $(date '+%F %T %Z') window complete (final run done); loop exiting" >> $LOG; exit 0
    fi
  fi
  if [ "$(date +%Y%m%d)" -ge 20270103 ]; then echo "=== $(date '+%F %T %Z') past 2027-01-02; loop exiting" >> $LOG; exit 0; fi
  sleep 300 9>&-
done
