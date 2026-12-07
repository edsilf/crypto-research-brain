#!/usr/bin/env bash
# ensure-collector.sh (Lead Technician 2026-12-06). Idempotent keep-alive for the CR-9 quote collection and its
# sibling forward loggers. Runs from box-watchdog/watchdog.sh every 2 min (cron) and from restore-all.sh.
#   ensure-collector.sh --check   report only, change nothing, exit 1 if anything is wrong
#   ensure-collector.sh           repair: rebuild venv if broken, (re)start supervisor, kill a HUNG logger child so the
#                                 supervisor restarts it, start the two REST loggers if down.
# Layers: (1) backup-pulse-logger/supervisor.sh restarts logger.py on exit with 5..300 s backoff (existing);
#         (2) THIS script revives a dead supervisor (box replacement, OOM, kill), repairs the venv, and kills a logger
#             that is alive but not writing (status.json older than STALE_S even after a re-check).
# Never trades, never touches other bots' processes, never edits logger/supervisor code. ALERTS.md line + incident row
# only when it had to act.
export TZ=America/Denver LC_ALL=C.UTF-8 PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin
C=<brain-root>; D=$C/ops/cr9; PL=${CR9_PL:-<workspace>/backup-pulse-logger}   # CR9_* env overrides are for tests only
ALERTS=${CR9_ALERTS:-$C/ALERTS.md}
SHD=$C/backtests/_shared; FWD=$C/backtests/2026-12-03-b07-_batch/forward
MODE="${1:-run}"; STALE_S=${CR9_STALE_S:-240}
mkdir -p "$D/state"
LOGF=$D/ensure.log
say() { echo "$(date '+%F %T %Z') $*" >> "$LOGF"; [ "$MODE" = "--check" ] && echo "$*"; return 0; }
if [ "$MODE" != "--check" ]; then exec 8>"$D/state/ensure.lock"; flock -n 8 || exit 0; fi

BAD=(); ACTED=()
age_of() { local f=$1; [ -f "$f" ] && echo $(( $(date +%s) - $(stat -c %Y "$f") )) || echo 999999; }
alive_pid() { # pidfile, cmdline-substring
  local p; p=$(cat "$1" 2>/dev/null) || return 1; [ -n "$p" ] && kill -0 "$p" 2>/dev/null || return 1
  tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | grep -q -- "$2"; }
venv_ok() { [ -x $PL/venv/bin/python ] && $PL/venv/bin/python -c "import websockets, sortedcontainers" >/dev/null 2>&1; }
status_age() { python3 - <<'PY'
import json,datetime as dt
try:
    import os
    u=json.load(open(os.environ.get('CR9_PL','<workspace>/backup-pulse-logger')+'/status.json'))['updated']
    t=dt.datetime.fromisoformat(u.replace('Z','+00:00')).timestamp()
    print(int(dt.datetime.now(dt.timezone.utc).timestamp()-t))
except Exception: print(999999)
PY
}
rest_ok() { # name dir script  -> 0 if running (flock-held pidfile)
  alive_pid "$2/$1.pid" "$3"; }
rest_end_ok() { python3 -c "import datetime as d,sys;sys.exit(0 if d.datetime.now(d.timezone.utc)<d.datetime(2027,2,12,6,24,58,tzinfo=d.timezone.utc) else 1)"; }

assess() {
  BAD=()
  venv_ok || BAD+=("pulse venv (websockets, sortedcontainers)")
  alive_pid $PL/supervisor.pid supervisor.sh || BAD+=("pulse supervisor not running")
  alive_pid $PL/logger.pid logger.py || BAD+=("pulse logger.py not running")
  local a; a=$(status_age); [ "$a" -le "$STALE_S" ] || BAD+=("pulse status.json stale ${a}s")
  alive_pid $SHD/spread_logger.pid spread_logger.py || BAD+=("spread_logger.py not running")
  if rest_end_ok; then alive_pid $FWD/depth_logger.pid depth_logger.py || BAD+=("depth_logger.py not running"); fi
}
assess
if [ "$MODE" = "--check" ]; then
  [ ${#BAD[@]} -eq 0 ] && { echo "OK: collector layer healthy"; exit 0; }
  for b in "${BAD[@]}"; do echo "MISSING: $b"; done; exit 1
fi
[ ${#BAD[@]} -eq 0 ] && exit 0

# --- repair ---
T0=$(date +%s)
if ! venv_ok; then
  say "repair: pulse venv broken/missing -> rebuild"
  [ -x $PL/venv/bin/python ] || python3 -m venv $PL/venv >> "$LOGF" 2>&1
  if [ -f $C/ops/restore/pip-freeze-pulse-logger.txt ]; then $PL/venv/bin/pip install -q -r $C/ops/restore/pip-freeze-pulse-logger.txt >> "$LOGF" 2>&1
  else $PL/venv/bin/pip install -q websockets sortedcontainers >> "$LOGF" 2>&1; fi
  ACTED+=("pulse venv")
fi
if venv_ok && ! alive_pid $PL/supervisor.pid supervisor.sh; then
  # supervisor gone. If an orphan logger.py is alive without a supervisor, stop only that orphan (it is the collector itself).
  if alive_pid $PL/logger.pid logger.py; then kill -TERM "$(cat $PL/logger.pid)" 2>/dev/null; sleep 3; fi
  say "repair: starting pulse supervisor via ctl.sh"
  ( cd $PL && exec setsid -f ./ctl.sh start >> $D/ensure.log 2>&1 9>&- 8>&- < /dev/null ); sleep 5
  ACTED+=("pulse supervisor")
elif venv_ok && alive_pid $PL/supervisor.pid supervisor.sh && alive_pid $PL/logger.pid logger.py; then
  a=$(status_age)
  if [ "$a" -gt "$STALE_S" ]; then
    sleep ${CR9_RECHECK_S:-45}; a=$(status_age)     # a host VM pause also makes status.json stale; give the logger time to catch up first
    if [ "$a" -gt "$STALE_S" ]; then
      say "repair: logger.py alive but status.json ${a}s old after re-check -> SIGTERM logger child (supervisor restarts it)"
      kill -TERM "$(cat $PL/logger.pid)" 2>/dev/null; sleep 8
      alive_pid $PL/logger.pid logger.py && kill -KILL "$(cat $PL/logger.pid)" 2>/dev/null
      ACTED+=("hung pulse logger killed")
    fi
  fi
fi
start_rest() { # name dir script
  rest_ok "$1" "$2" "$3" && return 0
  say "repair: starting $3"
  # exec setsid -f: the subshell is replaced and returns at once (no waiting subshell holding the ensure.lock fd 8)
  ( cd "$2" && exec setsid -f nohup python3 "$3" >> "$1.out" 2>&1 9>&- 8>&- < /dev/null ); sleep 3; ACTED+=("$3"); }
start_rest spread_logger $SHD spread_logger.py
rest_end_ok && start_rest depth_logger $FWD depth_logger.py
if [ ${#ACTED[@]} -gt 0 ]; then
  what="${ACTED[*]}"
  python3 $C/ops/incident_log.py --start-epoch "$T0" --end-epoch "$(date +%s)" --type collector_restart --detected-by ensure-collector.sh \
    --affected "$what" --cause "collector layer not healthy: ${BAD[*]}" --fix "ensure-collector.sh: $what" \
    --notes "see ops/cr9/ensure.log; data gap while down is not backfilled" >> "$LOGF" 2>&1
  echo "- $(date '+%F %T %Z') [Lead Technician ensure-collector] acted: $what (was: ${BAD[*]}). See ops/cr9/ensure.log. Quote/depth rows missed while down are NOT backfilled." >> "$ALERTS"
fi
assess; [ ${#BAD[@]} -gt 0 ] && say "still not healthy after repair: ${BAD[*]}"
say "run done; acted: ${ACTED[*]:-none}"
exit 0
