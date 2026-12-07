#!/usr/bin/env bash
# usage: bash run.sh selftest | train | holdout        (train and holdout are refused by code/guard.py until both keys exist after the CODE LOCK row)
set -e; cd "$(dirname "$0")"; B=$(cd .. && pwd)
python3 $B/../ops/pretrain_clean.py 2026-12-06-pulse-taker-flow
export PYTHONDONTWRITEBYTECODE=1
$B/.venv/bin/python code/taker_flow.py "${1:?selftest|train|holdout}"
if [ "$1" = holdout ]; then $B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)" results.json || true; fi
