#!/usr/bin/env bash
cd "$(dirname "$0")"; ../.venv/bin/python run_jitter_sim.py && cat ledger_row.txt >> ../LEDGER.md
