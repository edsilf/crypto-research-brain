#!/bin/sh
set -e
python3 <brain-root>/ops/pretrain_clean.py 2026-12-06-cb23-ta-fib
PYTHONDONTWRITEBYTECODE=1 python3 <brain-root>/backtests/2026-12-06-cb23-ta-fib/tests/selftest_cb23.py
