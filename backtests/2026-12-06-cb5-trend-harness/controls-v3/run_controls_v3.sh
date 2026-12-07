#!/bin/bash
# runs the v3 synthetic controls: rule cost first, then the sensitivity cost, sequentially, 2 workers, nice 19. Synthetic data only.
cd <brain-root>/backtests/2026-12-06-cb5-trend-harness/code
export PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 cb5_controls_v3.py --cost rule --workers 2 > ../controls-v3/controls-v3-rule.log 2>&1; echo "rule exit $?" >> ../controls-v3/controls-v3-rule.log
nice -n 19 python3 cb5_controls_v3.py --cost sens --workers 2 > ../controls-v3/controls-v3-sens.log 2>&1; echo "sens exit $?" >> ../controls-v3/controls-v3-sens.log
