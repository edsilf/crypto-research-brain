#!/bin/bash
# Hourly paper-fleet runner at minute :12. Execs run_fleet.py fresh each hour (no restart after code changes). Paper only.
# Single instance: this script holds state/loop.lock for the life of the loop; run_fleet.py holds state/run.lock for one pass.
# A hard 15-minute cap with SIGKILL follow-up prevents a stuck pass from blocking later hours. Do not start a second loop.
cd <brain-root>/backtests/paper-fleet
mkdir -p state logs
# Technician 2026-12-04b: append-only incident log (best-effort; never fails the loop)
INC_LOG="${INCIDENT_LOG_PY:-<brain-root>/ops/incident_log.py}"
log_incident() { # typ start_epoch end_epoch cause notes
  [ -f "$INC_LOG" ] || return 0
  /usr/bin/python3 "$INC_LOG" --start-epoch "$2" --end-epoch "$3" --type "$1" --detected-by fleet_loop     --affected "backtests/paper-fleet/fleet_loop.sh; run_fleet.py; logs/fleet_loop.log"     --cause "$4" --fix "alert only; the loop does not kill or alter a run" --notes "$5" >/dev/null 2>&1 || true
}
exec 9>state/loop.lock
if ! flock -n 9; then
  echo "fleet_loop already holds state/loop.lock; exiting without starting a second instance"
  exit 0
fi
while true; do
  now=$(date +%s); next=$(date -d "$(date +%Y-%m-%d\ %H):12:00" +%s)
  [ "$next" -le "$now" ] && next=$((next+3600))
  # close fd 9 on the sleep child so a killed loop cannot leave an orphan holding loop.lock
  sleep $((next-now)) 9>&-
  now2=$(date +%s)
  LAST=state/last_run_end
  if [ -f "$LAST" ]; then
    prev=$(cat "$LAST")
    gap=$((now2-prev))
    # scheduled interval is 3600s; alert when the gap since the last run end is > 2x that
    if [ "$gap" -gt 7200 ]; then
      echo "=== $(date '+%F %T %Z') in-loop gap ${gap}s (>2x 3600s) since last run end" >> logs/fleet_loop.log
      echo "- $(date '+%F %T %Z') [Crypto Backtester] paper fleet gap ${gap}s (>2x 3600s interval), see backtests/paper-fleet/logs/fleet_loop.log" >> <brain-root>/ALERTS.md
      log_incident data_gap "$prev" "$now2" "paper fleet gap ${gap}s (>2x 3600s interval) since last run end" "ALERTS.md also written"
    fi
  fi
  echo "=== $(date '+%F %T %Z') start" >> logs/fleet_loop.log
  run_t0=$(date +%s)   # Technician 2026-12-04: wall-clock run duration (alert-only; never kills or alters a run)
  /usr/bin/timeout --kill-after=30s 15m ./venv/bin/python run_fleet.py >> logs/fleet_loop.log 2>&1
  rc=$?
  date +%s > "$LAST"
  # Technician 2026-12-04: ALERT-ONLY slow-run check on WALL time. timeout(1) uses the monotonic clock, so a host VM
  # pause can make a run last hours without the 15m cap firing. Alert if wall time > 900s, or > 10x the median of
  # the last runs (and > 300s). Appends to state/run_durations.log + ALERTS.md only.
  run_dur=$(( $(date +%s) - run_t0 ))
  med=$(tail -n 20 state/run_durations.log 2>/dev/null | awk '{print $2}' | sort -n | awk '{a[NR]=$1} END{if(NR>=3) print a[int((NR+1)/2)]; else print 0}')
  echo "$run_t0 $run_dur" >> state/run_durations.log
  if [ "$run_dur" -gt 900 ] || { [ "${med:-0}" -gt 0 ] && [ "$run_dur" -gt $((med*10)) ] && [ "$run_dur" -gt 300 ]; }; then
    echo "- $(date '+%F %T %Z') [Technician fleet_loop] paper fleet run wall time ${run_dur}s (median ${med}s; alert at >900s or >10x median); started $(date -d @$run_t0 '+%F %T %Z'). Likely a box/VM pause or stall, see backtests/paper-fleet/logs/fleet_loop.log" >> <brain-root>/ALERTS.md
    log_incident slow_fleet_run "$run_t0" "$(date +%s)" "paper fleet run wall time ${run_dur}s (median ${med}s; alert at >900s or >10x median)" "ALERTS.md also written; timeout(1) uses the monotonic clock so a VM pause can exceed the 15m cap"
  fi
  echo "=== $(date '+%F %T %Z') exit $rc" >> logs/fleet_loop.log
  if [ $rc -ne 0 ]; then
    echo "- $(date '+%F %T %Z') [Crypto Backtester] paper fleet run failed (exit $rc), see backtests/paper-fleet/logs/fleet_loop.log" >> <brain-root>/ALERTS.md
    log_incident script_error "$run_t0" "$(date +%s)" "paper fleet run failed (exit $rc)" "ALERTS.md also written"
  fi
done
