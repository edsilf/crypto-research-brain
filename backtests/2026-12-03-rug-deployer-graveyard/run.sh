#!/usr/bin/env bash
# One-command rerun. Fetches/parses MELT if missing, runs the pre-registered graveyard backtest, appends to ../LEDGER.md
set -e
cd "$(dirname "$0")"; B=$(cd .. && pwd)
bash $B/_shared/fetch_melt.sh
$B/.venv/bin/python run_graveyard.py
$B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)"
