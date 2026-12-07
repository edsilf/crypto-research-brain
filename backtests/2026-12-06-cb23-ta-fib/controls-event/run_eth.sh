#!/bin/bash
export PYTHONDONTWRITEBYTECODE=1
cd <brain-root>/backtests/2026-12-06-cb23-ta-fib/code || exit 1
for kind in R3E R3bE R4E; do nice -n 19 python3 cb23_controls.py run $kind eth --workers 2 > ../controls-event/run_${kind}_eth.log 2>&1; done
nice -n 19 python3 cb23_controls.py summary > ../controls-event/summary.log 2>&1
echo finished > ../controls-event/DONE
