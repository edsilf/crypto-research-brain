#!/usr/bin/env bash
# Rerun: bash run.sh [target_devs] [time_cap_s]  (resumes data/trace.jsonl; Solana public RPC, no key)
set -e; cd "$(dirname "$0")"; B=$(cd .. && pwd); bash $B/_shared/fetch_melt.sh
$B/.venv/bin/python fetch_trace.py ${1:-400} ${2:-2400}
$B/.venv/bin/python run_throwaway.py
$B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)"
