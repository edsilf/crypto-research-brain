#!/bin/bash
# Detached data chain for AMENDMENT FC-2 (pre-lock): wait for the um1d/spotlist fetch, build the point-in-time universe, fetch member
# files (um-1h, funding, spot-1h), coverage + MANIFEST, then Block A COUNTS ONLY (count_fcw --prelock). No returns, no funding statistic.
set -uo pipefail
cd "$(dirname "$0")/.."
L=logs/pipeline-fcw.log
say() { echo "$(date '+%Y-%m-%d %H:%M:%S MST') $*" >> "$L"; }
WAITPID=${1:-}
if [ -n "$WAITPID" ]; then say "waiting for fetch pid $WAITPID"; while kill -0 "$WAITPID" 2>/dev/null; do sleep 30; done; fi
grep -q "== stage spotlist" logs/fetch-binance-1.log || { say "STOP: spotlist stage never started; see logs/fetch-binance-1.log"; exit 1; }
say "fetch 1 finished; tail: $(tail -1 logs/fetch-binance-1.log)"
nice -n 19 python3 code/universe_bn.py > logs/universe-bn.log 2>&1 || { say "STOP: universe_bn failed"; exit 1; }
say "universe built: $(wc -l < data-binance/universe/MEMBERS.txt) member symbols"
nice -n 19 python3 code/fetch_binance.py members > logs/fetch-binance-2.log 2>&1 || { say "STOP: members fetch failed"; exit 1; }
say "members fetch finished; tail: $(tail -1 logs/fetch-binance-2.log)"
nice -n 19 python3 code/coverage_bn.py > logs/coverage-bn.log 2>&1 || { say "STOP: coverage_bn failed"; exit 1; }
say "coverage + MANIFEST written: $(sha256sum data-binance/MANIFEST-binance.sha256 | cut -d' ' -f1)"
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 19 python3 code/count_fcw.py --prelock > logs/counts-fcw-prelock.log 2>&1 || { say "STOP: count_fcw --prelock failed"; exit 1; }
say "prelock counts written: $(sha256sum APPENDIX-FC-W-counts-prelock.json | cut -d' ' -f1)"
say "DONE"
