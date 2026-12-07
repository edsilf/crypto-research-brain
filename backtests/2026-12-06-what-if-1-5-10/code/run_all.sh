#!/bin/sh
# Re-runs every runner (separate processes: several locked folders define a module named `engine`).
cd "$(dirname "$0")/.." || exit 1
python3 -B code/w2_schedules.py && python3 -B code/run_dca_family.py && python3 -B code/run_calendar_extras.py && python3 -B code/run_active.py run && python3 -B code/run_r2.py run \
&& python3 -B code/run_w2_trading.py run && python3 -B code/run_wc_trading.py run && python3 -B code/run_pulse_set.py run && python3 -B code/run_fourmood.py run
echo ALLDONE rc=$?
