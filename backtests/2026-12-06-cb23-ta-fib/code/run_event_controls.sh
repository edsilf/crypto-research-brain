#!/bin/bash
# CB-23 extension controls on synthetic data (seeds 1..200), BTC cost then ETH cost. nice -n 19, 2 workers. Needs tests/CONTROLS-EVENT-FROZEN.json (written by `cb23_controls.py calibrate`).
export PYTHONDONTWRITEBYTECODE=1
cd <brain-root>/backtests/2026-12-06-cb23-ta-fib/code || exit 1
for coin in btc eth; do for kind in R3E R3bE R4E; do nice -n 19 python3 cb23_controls.py run $kind $coin --workers 2 > ../controls-event/run_${kind}_${coin}.log 2>&1; done; done
nice -n 19 python3 cb23_controls.py summary > ../controls-event/summary.log 2>&1
echo finished > ../controls-event/DONE
