#!/bin/bash
# Waits for the Coinbase pull (PID given) to end, then data bookkeeping + cost proxies (descriptive; no strategy). nice -n 19, 2 cores max.
cd "$(dirname "$0")/.." || exit 1
while kill -0 "$1" 2>/dev/null; do sleep 60; done
nice -n 19 taskset -c 6,7 python3 code/finalize_data.py > logs/finalize.log 2>&1
if grep -q "complete True" logs/finalize.log; then
  nice -n 19 taskset -c 6,7 python3 code/cost_proxies.py > logs/cost_proxies.log 2>&1 && \
  nice -n 19 taskset -c 6,7 python3 code/finalize_data.py > logs/finalize2.log 2>&1
  echo "after_fetch: complete $(date '+%F %T %Z')" >> logs/after_fetch.log
else
  echo "after_fetch: INCOMPLETE $(date '+%F %T %Z') see logs/finalize.log" >> logs/after_fetch.log
fi
