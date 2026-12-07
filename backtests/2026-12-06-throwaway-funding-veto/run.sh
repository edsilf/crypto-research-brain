#!/usr/bin/env bash
# usage: bash run.sh selftest | counts | run     (run = join labels, ONE run; refused by code/guard.py until both keys follow the CODE LOCK row)
set -e; cd "$(dirname "$0")"; B=$(cd .. && pwd)
python3 $B/../ops/pretrain_clean.py 2026-12-06-throwaway-funding-veto
export PYTHONDONTWRITEBYTECODE=1
$B/.venv/bin/python code/run_throwaway_v2.py "${1:?selftest|counts|run}"
if [ "$1" = run ]; then $B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)" results.json || true; fi
