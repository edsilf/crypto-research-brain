#!/usr/bin/env bash
# Rerun: START=2026-11-19 END=2026-12-02 bash run.sh   (re-pulls universe+candles only if data/ is empty; delete data/*.csv.gz to refresh)
set -e; cd "$(dirname "$0")"; B=$(cd .. && pwd)
$B/.venv/bin/python fetch_candles.py ${START:-2026-11-19} ${END:-2026-12-02}
$B/.venv/bin/python run_pump.py
$B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)"
