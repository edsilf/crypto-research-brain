#!/usr/bin/env bash
# One-time reversible test of restore-all.sh repair path (Lead Technician 2026-12-06). Nothing is deleted: venvs are mv'd aside.
export TZ=America/Denver
C=<brain-root>; PL=<workspace>/backup-pulse-logger; FL=$C/backtests/paper-fleet
OUT=$C/ops/restore/test-repair-20261206.out
exec > >(tee -a "$OUT") 2>&1
cnt() { pgrep -fc -- "$1" || true; }
counts() { echo "counts: cron=$(pgrep -xc cron) fleet_loop=$(cnt '[b]ash (\./)?fleet_loop\.sh') collectors_loop=$(cnt '[b]ash (\./)?collectors_loop\.sh') live_macro_loop=$(cnt '[b]ash (\./)?live_macro_loop\.sh') pulse_supervisor=$(cnt '[s]upervisor\.sh') logger_py=$(cnt '[l]ogger\.py')"; }
echo "=== TEST START $(date '+%F %T %Z')"
echo "--- pids before"; pgrep -af '[f]leet_loop|[c]ollectors_loop|[l]ive_macro_loop|[s]upervisor\.sh|[l]ogger\.py|^[0-9]+ /usr/sbin/cron'; counts
crontab -l > $C/ops/box-watchdog/state/crontab.pre-test-20261206.txt; echo "crontab saved: $(wc -l < $C/ops/box-watchdog/state/crontab.pre-test-20261206.txt) lines"
ALERTS_BEFORE=$(wc -l < $C/ALERTS.md); INC_BEFORE=$(wc -l < $C/ops/INCIDENTS.csv)
# stop
$PL/ctl.sh stop
for n in fleet_loop collectors_loop live_macro_loop; do
  for p in $(pgrep -f "[b]ash (\./)?$n\.sh"); do pkill -P $p 2>/dev/null; kill $p; echo "killed $n $p"; done
done
sleep 2
mv $PL/venv $PL/venv.pre-test-20261206 && mv $FL/venv $FL/venv.pre-test-20261206 && echo "venvs moved aside"
crontab -l | grep -vF 'box-watchdog/watchdog.sh' | crontab - ; echo "watchdog line removed; crontab now:"; crontab -l | grep -c watchdog.sh
echo "--- state after simulated replacement"; counts; ls -d $PL/venv $FL/venv 2>&1 | head -2
echo "--- check (expect rc 1)"; $C/ops/restore/restore-all.sh --check; echo "check rc=$?"
echo "--- REPAIR run $(date '+%T')"; t0=$(date +%s); $C/ops/restore/restore-all.sh; echo "repair rc=$? took $(( $(date +%s)-t0 ))s"
sleep 3
echo "--- verify"; counts
ls -d $PL/venv/bin/python $FL/venv/bin/python; $PL/venv/bin/python -c "import websockets,sortedcontainers;print('pulse venv ok')"; $FL/venv/bin/python -c "import numpy,requests;print('fleet venv ok')"
echo "crontab diff vs pre-test (empty = identical):"; diff <(crontab -l) $C/ops/box-watchdog/state/crontab.pre-test-20261206.txt && echo IDENTICAL
echo "incidents rows added: $(( $(wc -l < $C/ops/INCIDENTS.csv)-INC_BEFORE ))"; tail -n +$((INC_BEFORE+1)) $C/ops/INCIDENTS.csv
echo "ALERTS lines added:"; tail -n +$((ALERTS_BEFORE+1)) $C/ALERTS.md
echo "--- final check"; $C/ops/restore/restore-all.sh --check; echo "final check rc=$?"
echo "=== TEST END $(date '+%F %T %Z')"
