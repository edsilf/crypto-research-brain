#!/usr/bin/env bash
# Rerun: START=2026-11-19 END=2026-12-02 bash run.sh   (uses the Kraken cache of the veto folder; fetches missing days first)
set -e; cd "$(dirname "$0")"; B=$(cd .. && pwd); V=$B/2026-12-03-pulse-veto-baseline
for P in ETHUSD XBTUSD; do $B/.venv/bin/python $V/fetch_kraken_trades.py $P ${START:-2026-11-19} ${END:-2026-12-02}; done
$B/.venv/bin/python run_majors.py
$B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)"
