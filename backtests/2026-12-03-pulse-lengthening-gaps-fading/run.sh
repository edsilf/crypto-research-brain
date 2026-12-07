#!/usr/bin/env bash
# ONE-COMMAND RERUN: bash run.sh  (fetches Kraken days + MELT if missing; START/END env vars roll the Kraken window)
set -e
cd "$(dirname "$0")"; B=$(cd .. && pwd); V=$B/2026-12-03-pulse-veto-baseline
export START=${START:-2026-11-19}; export END=${END:-2026-12-02}
(cd $V && for P in XBTUSD ETHUSD; do $B/.venv/bin/python fetch_kraken_trades.py $P $START $END; done)
bash $B/_shared/fetch_melt.sh
$B/.venv/bin/python run_fading.py
$B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)"
$B/.venv/bin/python run_legC.py
$B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)" results_legC.json
