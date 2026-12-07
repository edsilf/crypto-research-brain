#!/usr/bin/env bash
# ONE-COMMAND RERUN (fresh data): bash run.sh   -- edit START/END to roll the window (UTC days, inclusive)
set -e
cd "$(dirname "$0")"; B=$(cd .. && pwd)
export START=${START:-2026-11-19}; export END=${END:-2026-12-02}
for P in XBTUSD ETHUSD; do $B/.venv/bin/python fetch_kraken_trades.py $P $START $END; done
$B/.venv/bin/python run_veto.py
$B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)"
