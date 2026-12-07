#!/usr/bin/env bash
set -e; cd "$(dirname "$0")"; B=$(cd .. && pwd)
bash $B/_shared/fetch_melt.sh
bash ../2026-12-03-rug-deployer-graveyard/run.sh >/dev/null 2>&1 || true   # ensures label.csv present (graveyard run.sh also reruns its own test)
$B/.venv/bin/python run_clean.py
$B/.venv/bin/python $B/_shared/ledger_append.py "$(pwd)"
