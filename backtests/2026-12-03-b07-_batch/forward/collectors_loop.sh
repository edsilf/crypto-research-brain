#!/bin/bash
# Runs batch-07 forward collectors (box loop instead of bot routines, per usage rules 2026-12-03 23:51 MST).
# item1: daily 08:15 America/Denver. item9: Mondays 07:30 America/Denver (after 09:00 ET).
cd <brain-root>/backtests/2026-12-03-b07-_batch/forward
PY=<brain-root>/backtests/paper-fleet/venv/bin/python
LOG=collectors_loop.log
last1=""; last9=""
LAST_ITER=<brain-root>/backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter
ALERTS=<brain-root>/ALERTS.md
while true; do
  now=$(date +%s)
  if [ -f "$LAST_ITER" ]; then
    prev=$(cat "$LAST_ITER")
    gap=$((now-prev))
    # loop sleeps 60s; alert when the gap since the last iteration is > 2x that interval
    if [ "$gap" -gt 120 ]; then
      echo "=== $(date '+%F %T %Z') in-loop gap ${gap}s (>2x 60s) since previous iteration" >> $LOG
      echo "- $(date '+%F %T %Z') [Crypto Backtester] collectors_loop gap ${gap}s (>2x 60s interval), see backtests/2026-12-03-b07-_batch/forward/collectors_loop.log" >> $ALERTS
    fi
  fi
  echo "$now" > "$LAST_ITER"
  d=$(date +%F); hm=$(date +%H%M); dow=$(date +%u)
  if [ "$hm" -ge 0815 ] && [ "$last1" != "$d" ]; then
    echo "=== $(date '+%F %T %Z') item1" >> $LOG; timeout 15m $PY collect_item1_daily.py >> $LOG 2>&1; rc=$?; echo "exit $rc" >> $LOG; last1=$d; [ $rc -ne 0 ] && [ $rc -ne 2 ] && echo "- $(date '+%F %T %Z') [Crypto Backtester] item1 collector failed (exit $rc), see backtests/2026-12-03-b07-_batch/forward/collectors_loop.log" >> <brain-root>/ALERTS.md
  fi
  if [ "$dow" = 1 ] && [ "$hm" -ge 0730 ] && [ "$last9" != "$d" ]; then
    echo "=== $(date '+%F %T %Z') item9" >> $LOG; timeout 15m $PY collect_item9_monday.py >> $LOG 2>&1; rc=$?; echo "exit $rc" >> $LOG; last9=$d; [ $rc -ne 0 ] && [ $rc -ne 2 ] && echo "- $(date '+%F %T %Z') [Crypto Backtester] item9 collector failed (exit $rc), see backtests/2026-12-03-b07-_batch/forward/collectors_loop.log" >> <brain-root>/ALERTS.md
  fi
  sleep 60
done
