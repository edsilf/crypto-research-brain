#!/bin/sh
# Re-run of the counts-only Appendix A. Lead Technician rule: pretrain_clean first; no bytecode written.
set -e
python3 <brain-root>/ops/pretrain_clean.py 2026-12-06-cb23-ta-fib
PYTHONDONTWRITEBYTECODE=1 nice -n 19 python3 <brain-root>/backtests/2026-12-06-cb23-ta-fib/code/appendix_a_counts.py
