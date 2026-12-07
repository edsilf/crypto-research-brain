#!/usr/bin/env bash
# restore-all.sh (Lead Technician 2026-12-05). Idempotent rebuild after a box replacement.
#   restore-all.sh --check   report what is missing, change nothing, exit 1 if anything is missing
#   restore-all.sh           repair what is missing (never starts a second instance), log, exit 0
# Does not trade, does not edit other scripts, does NOT start coinmetrics-vintage-puller (disabled, rule R3).
export TZ=America/Denver LC_ALL=C.UTF-8
C=<brain-root>
LOGF=$C/ops/restore/restore.log
PL=<workspace>/backup-pulse-logger
FL=$C/backtests/paper-fleet
COL=$C/backtests/2026-12-03-b07-_batch/forward
MAC=$C/backtests/2026-12-03-macro-fomc-cpi-nfp
KIT=<brain-root>-restore-kit
PHI=$C/.venv-phi; BTV=$C/backtests/.venv
MODE="${1:-run}"
T_START=$(date +%s)
mkdir -p "$C/ops/restore"
log() { echo "$(date '+%F %T %Z') $*" >> "$LOGF"; [ "$MODE" = "--check" ] && echo "$*"; return 0; }
MISSING=(); ACTED=()
miss() { MISSING+=("$1"); }

# 2026-12-06 (CR-9 fix): lock renamed restore.run.lock; the old restore.lock fd had leaked into the fleet/collectors/macro loops and blocked every repair run. Launches now close fd 7.
# serialize runs (check mode is read-only and skips the lock)
if [ "$MODE" != "--check" ]; then exec 7>"$C/ops/restore/restore.run.lock"; flock -n 7 || { echo "another restore-all.sh is running"; exit 0; }; fi

running() { pgrep -f -- "$1" >/dev/null 2>&1; }
pl_up() { [ -f $PL/supervisor.pid ] && kill -0 "$(cat $PL/supervisor.pid)" 2>/dev/null && [ -f $PL/logger.pid ] && kill -0 "$(cat $PL/logger.pid)" 2>/dev/null; }
cron_ok() { pgrep -x cron >/dev/null && crontab -l 2>/dev/null | grep -qF 'run-daily-pull.sh' && crontab -l 2>/dev/null | grep -qF 'box-watchdog/watchdog.sh'; }
venv_ok() { # dir modules...
  local d=$1; shift; [ -x "$d/bin/python" ] && "$d/bin/python" -c "import $*" >/dev/null 2>&1; }
phi_ok() { venv_ok $PHI numpy,pandas,scipy,matplotlib,requests,PIL,dateutil && "$PHI/bin/python" -m pip --version >/dev/null 2>&1; }
btv_ok() { venv_ok $BTV numpy,pandas,scipy,pyarrow && "$BTV/bin/python" -m pip --version >/dev/null 2>&1; }
# kit = second copy of the restore scripts (crypto-restore-kit). In sync when restore-all.sh, freezes, cr9 scripts and watchdog.sh match live.
kit_pairs() { echo "$C/ops/restore/restore-all.sh $KIT/restore-all.sh"
  for f in $C/ops/restore/pip-freeze-*.txt; do echo "$f $KIT/$(basename $f)"; done
  for f in ensure-collector.sh coverage_watch.py coverage.py freshness.py README.md; do echo "$C/ops/cr9/$f $KIT/deps/cr9/$f"; done
  echo "$C/ops/box-watchdog/watchdog.sh $KIT/deps/watchdog.sh"; }
kit_ok() { local a b; while read -r a b; do cmp -s "$a" "$b" || return 1; done < <(kit_pairs); }
sync_kit() { local a b; mkdir -p $KIT/deps/cr9; while read -r a b; do cmp -s "$a" "$b" || { [ -f "$b" ] && cp -a "$b" "$b.bak-$(date +%Y%m%d-%H%M%S)"; cp -a "$a" "$b"; }; done < <(kit_pairs); }
sys_ok() { python3 -c "import numpy, requests" >/dev/null 2>&1; }

assess() {
  MISSING=()
  cron_ok || miss "cron daemon or crontab lines (daily pull / watchdog)"
  venv_ok $PL/venv websockets,sortedcontainers || miss "backup-pulse-logger/venv (websockets, sortedcontainers)"
  venv_ok $FL/venv numpy,requests || miss "paper-fleet/venv (requirements.txt + numpy)"
  sys_ok || miss "system python3 numpy/requests"
  pl_up || miss "pulse logger (supervisor/logger)"
  running '[b]ash (\./)?fleet_loop\.sh' || miss "fleet_loop.sh"
  running '[b]ash (\./)?collectors_loop\.sh' || miss "collectors_loop.sh"
  running '[b]ash (\./)?live_macro_loop\.sh' || miss "live_macro_loop.sh"
  phi_ok || miss ".venv-phi (numpy pandas scipy matplotlib requests; pip must work)"
  btv_ok || miss "backtests/.venv (numpy pandas scipy pyarrow; system-site-packages)"
  kit_ok || miss "crypto-restore-kit copy differs from live restore-all.sh/freezes/cr9/watchdog.sh"
  # Lead Technician 2026-12-06 (CR-9): collector layer = pulse logger supervisor+logger fresh, spread_logger, depth_logger
  [ -x "$C/ops/cr9/ensure-collector.sh" ] || miss "ops/cr9/ensure-collector.sh missing"
  "$C/ops/cr9/ensure-collector.sh" --check >/dev/null 2>&1 || miss "CR-9 collector layer (ops/cr9/ensure-collector.sh --check)"
  grep -qF 'ensure-collector.sh' "$C/ops/box-watchdog/watchdog.sh" 2>/dev/null || miss "watchdog.sh hook for ensure-collector"
}

assess
if [ "$MODE" = "--check" ]; then
  if [ ${#MISSING[@]} -eq 0 ]; then echo "OK: nothing missing"; exit 0; fi
  for m in "${MISSING[@]}"; do echo "MISSING: $m"; done; exit 1
fi
[ ${#MISSING[@]} -eq 0 ] && { log "run: nothing missing"; exit 0; }
log "run: missing -> ${MISSING[*]}"

# (1) cron + crontab lines + watchdog line + catch-up pull
cron_ok || { log "step1: ensure-scheduler.sh"; "$C/scripts/daily-pulls/ensure-scheduler.sh" >> "$LOGF" 2>&1 7>&-; ACTED+=("cron/scheduler"); }

# (2) venvs and system python
if ! venv_ok $PL/venv websockets,sortedcontainers; then
  [ -x $PL/venv/bin/python ] || python3 -m venv $PL/venv >> "$LOGF" 2>&1
  $PL/venv/bin/pip install -q websockets sortedcontainers >> "$LOGF" 2>&1; ACTED+=("pulse venv")
fi
if ! venv_ok $FL/venv numpy,requests; then
  [ -x $FL/venv/bin/python ] || python3 -m venv $FL/venv >> "$LOGF" 2>&1
  $FL/venv/bin/pip install -q -r $FL/requirements.txt numpy >> "$LOGF" 2>&1; ACTED+=("fleet venv")
fi
aside() { [ -d "$1" ] && mv "$1" "$1.broken-$(date +%Y%m%d-%H%M%S)"; }   # never delete: damaged venv is renamed
if ! phi_ok; then
  log "repair: .venv-phi"; aside $PHI; python3 -m venv $PHI >> "$LOGF" 2>&1
  $PHI/bin/pip install -q -r $C/ops/restore/pip-freeze-venv-phi.txt >> "$LOGF" 2>&1; ACTED+=(".venv-phi")
fi
if ! btv_ok; then
  log "repair: backtests/.venv"; aside $BTV; python3 -m venv --system-site-packages $BTV >> "$LOGF" 2>&1
  $BTV/bin/pip install -q -r $C/ops/restore/pip-freeze-backtests-venv.txt >> "$LOGF" 2>&1; ACTED+=("backtests/.venv")
fi
if ! sys_ok; then
  pip3 install -q --user --break-system-packages numpy requests >> "$LOGF" 2>&1 \
   || sudo DEBIAN_FRONTEND=noninteractive apt-get install -y python3-numpy python3-requests >> "$LOGF" 2>&1
  ACTED+=("system python")
fi

# (3) start what is not running (re-checked right before each start)
start() { # name pgrep-pattern dir script log
  running "$2" && return 0
  log "start $1"
  ( cd "$3" && exec setsid -f nohup ./$4 >> "$5" 2>&1 7>&- < /dev/null ); sleep 2; ACTED+=("$1")
}
pl_up || { log "start pulse logger"; "$PL/ctl.sh" start >> "$LOGF" 2>&1 7>&-; ACTED+=("pulse logger"); }
start fleet_loop '[b]ash (\./)?fleet_loop\.sh' $FL fleet_loop.sh $FL/logs/fleet_loop.nohup.log
start collectors_loop '[b]ash (\./)?collectors_loop\.sh' $COL collectors_loop.sh $COL/collectors_loop.nohup.log
start live_macro_loop '[b]ash (\./)?live_macro_loop\.sh' $MAC live_macro_loop.sh $MAC/live_macro_loop.nohup.log
# (3b) Lead Technician 2026-12-06 (CR-9): collector layer (pulse supervisor/logger freshness, spread_logger, depth_logger). Idempotent, flock-guarded.
if ! "$C/ops/cr9/ensure-collector.sh" --check >/dev/null 2>&1; then log "step3b: ensure-collector.sh"; "$C/ops/cr9/ensure-collector.sh" >> "$LOGF" 2>&1 7>&-; ACTED+=("cr9 collector layer"); fi
# (3c) keep the second copy (crypto-restore-kit) identical to live (previous copies saved as .bak-<stamp>)
kit_ok || { log "step3c: sync kit"; sync_kit; ACTED+=("kit sync"); }
# (4) coinmetrics-vintage-puller intentionally not started (R3).

# (5) one incident + one ALERTS line if anything was acted on
if [ ${#ACTED[@]} -gt 0 ]; then
  what="${ACTED[*]}"
  # incident window: last watchdog heartbeat (or this script's start) to now. incident_log.py requires a start and end.
  HB=$C/ops/box-watchdog/heartbeat.log; ST=$T_START; [ -f "$HB" ] && ST=$(stat -c %Y "$HB")
  [ "$ST" -gt "$T_START" ] && ST=$T_START
  python3 $C/ops/incident_log.py --start-epoch "$ST" --end-epoch "$(date +%s)" --type box_restore --detected-by restore-all.sh \
    --affected "$what" --cause "processes/cron/venvs missing (box replacement or crash)" \
    --fix "restore-all.sh restarted/recreated: $what" --notes "see ops/restore/restore.log" >> "$LOGF" 2>&1
  echo "- $(date '+%F %H:%M') MST [Lead Technician restore-all.sh] restored: $what (see ops/restore/restore.log). Quote/data gaps while down are NOT backfilled." >> $C/ALERTS.md
fi
assess; [ ${#MISSING[@]} -gt 0 ] && log "still missing after restore: ${MISSING[*]}"
log "run done; acted: ${ACTED[*]:-none}"
exit 0
