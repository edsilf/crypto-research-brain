#!/bin/bash
# Pre-lock data chain v2 (the v1 run stopped at universe_bn on a missing sys.path entry for round-2 `stats`; fixed by sf_env.init() in
# universe_bn.py and coverage_bn.py, path wiring only). Also retries um-1d files that failed on non-ASCII symbol names (URL percent-encoding fix in
# fetch_binance.py). Members fetch is capped at 2 h (Lead Brain: lock with what is measured; the rest is 'not measured' in COVERAGE-BN and the counts).
# Counts are Block A COUNTS ONLY. Ends with 'DONE' on the last line, or ' STOP:'.
set -uo pipefail
cd "$(dirname "$0")/.."
L=logs/pipeline-fcw.log
say() { echo "$(date '+%Y-%m-%d %H:%M:%S MST') $*" >> "$L"; }
say "pipeline v2 start (pid $$)"
nice -n 19 python3 code/fetch_binance.py um1d > logs/fetch-binance-3.log 2>&1 || { say "STOP: um1d retry failed (see logs/fetch-binance-3.log)"; exit 1; }
say "um1d retry done: $(tail -3 logs/fetch-binance-3.log | tr '\n' ' ')"
nice -n 19 python3 code/universe_bn.py > logs/universe-bn.log 2>&1 || { say "STOP: universe_bn failed (see logs/universe-bn.log)"; exit 1; }
say "universe built: $(wc -l < data-binance/universe/MEMBERS.txt) member lines"
timeout 7200 nice -n 19 python3 code/fetch_binance.py members > logs/fetch-binance-2.log 2>&1; rc=$?
if [ "$rc" -eq 124 ]; then say "members fetch hit the 2 h cap; continuing with what was downloaded (rest NOT MEASURED)"
elif [ "$rc" -ne 0 ]; then say "members fetch exited rc=$rc; continuing with what was downloaded (rest NOT MEASURED)"; fi
say "members fetch end rc=$rc; tail: $(tail -1 logs/fetch-binance-2.log)"
nice -n 19 python3 code/coverage_bn.py > logs/coverage-bn.log 2>&1 || { say "STOP: coverage_bn failed (see logs/coverage-bn.log)"; exit 1; }
say "coverage + MANIFEST written: $(sha256sum data-binance/MANIFEST-binance.sha256 | cut -d' ' -f1)"
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 19 python3 code/count_fcw.py --prelock > logs/counts-fcw-prelock.log 2>&1 || { say "STOP: count_fcw --prelock failed (see logs/counts-fcw-prelock.log)"; exit 1; }
say "prelock counts written: $(sha256sum APPENDIX-FC-W-counts-prelock.json | cut -d' ' -f1)"
say "DONE"
