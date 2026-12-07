#!/bin/bash
# Scores live NFP (2026-12-04) and CPI (2026-12-10) at 11:05 MST (after t+4h31m). Writes live_log.md only.
# Replaces the bot routine "Score live NFP and CPI macro events" (check-in-only mode, 2026-12-03 23:59 MST).
cd <brain-root>/backtests/2026-12-03-macro-fomc-cpi-nfp
LOG=live_macro_loop.log; ALERTS=<brain-root>/ALERTS.md
LAST_ITER=live_macro_loop.last_iter
done_nfp=""; done_cpi=""
while true; do
  now=$(date +%s)
  if [ -f "$LAST_ITER" ]; then
    prev=$(cat "$LAST_ITER")
    gap=$((now-prev))
    if [ "$gap" -gt 120 ]; then
      echo "=== $(date '+%F %T %Z') in-loop gap ${gap}s (>2x 60s) since previous iteration" >> $LOG
      echo "- $(date '+%F %T %Z') [Crypto Backtester] live_macro_loop gap ${gap}s (>2x 60s interval), see backtests/2026-12-03-macro-fomc-cpi-nfp/live_macro_loop.log" >> $ALERTS
    fi
  fi
  echo "$now" > "$LAST_ITER"
  d=$(date +%F); hm=$(date +%H%M)
  if [ "$d" = 2026-12-04 ] && [ "$hm" -ge 1105 ] && [ -z "$done_nfp" ]; then
    echo "=== $(date '+%F %T %Z') NFP" >> $LOG; python3 live_event_check.py NFP >> $LOG 2>&1; rc=$?; echo "exit $rc" >> $LOG; done_nfp=1
    [ $rc -ne 0 ] && echo "- $(date '+%F %T %Z') [Crypto Backtester] live NFP scoring failed (exit $rc), see backtests/2026-12-03-macro-fomc-cpi-nfp/$LOG" >> $ALERTS
  fi
  if [ "$d" = 2026-12-10 ] && [ "$hm" -ge 1105 ] && [ -z "$done_cpi" ]; then
    echo "=== $(date '+%F %T %Z') CPI" >> $LOG; python3 live_event_check.py CPI >> $LOG 2>&1; rc=$?; echo "exit $rc" >> $LOG; done_cpi=1
    [ $rc -ne 0 ] && echo "- $(date '+%F %T %Z') [Crypto Backtester] live CPI scoring failed (exit $rc), see backtests/2026-12-03-macro-fomc-cpi-nfp/$LOG" >> $ALERTS
  fi
  [[ "$d" > 2026-12-10 ]] && exit 0
  sleep 60
done
