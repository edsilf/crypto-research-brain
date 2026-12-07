#!/usr/bin/env bash
set -e; cd "$(dirname "$0")"; B=$(cd .. && pwd)
bash $B/_shared/fetch_melt.sh
$B/.venv/bin/python run_fresh.py
$B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)"
