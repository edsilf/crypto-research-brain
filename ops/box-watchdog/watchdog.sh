#!/usr/bin/env bash
# Box-health watchdog (Technician, 2026-12-04). Run from cron every 2 min. Read-only except its own
# state/log files and appends to ALERTS.md. Never kills, restarts, trades, or messages anyone.
export TZ=America/Denver LC_ALL=C.UTF-8
D=<brain-root>/ops/box-watchdog
[ -f "$D/DISABLED" ] && exit 0
mkdir -p "$D/state"
exec 9>"$D/state/watchdog.lock"
flock -n 9 || exit 0
# --- Lead Technician 2026-12-06: CR-9 collector keep-alive + minute-coverage watch. Detached (setsid -f), fd 9 closed so
# nothing inherits the watchdog lock; never blocks the heartbeat. Disabled together with the watchdog (DISABLED file).
CR9=<brain-root>/ops/cr9
[ -x "$CR9/ensure-collector.sh" ] && setsid -f "$CR9/ensure-collector.sh" >/dev/null 2>&1 9>&- </dev/null
[ -f "$CR9/coverage_watch.py" ] && setsid -f nice -n 19 /usr/bin/python3 "$CR9/coverage_watch.py" >> "$CR9/state/cov.err" 2>&1 9>&- </dev/null
exec /usr/bin/python3 "$D/watchdog.py" "$@"
