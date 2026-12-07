#!/bin/bash
# Detached chain for the lowfee-scalping run (BACKTEST ONLY). Launched ONCE; nobody re-launches it. Logs: run-logs/.
cd "$(dirname "$0")/.." || exit 1
RV=76fc9567
L=run-logs/chain.log
echo "chain start $(date '+%F %T %Z') pid $$" >> $L
if [ -e run-logs/CHAIN.STARTED ]; then echo "CHAIN STOP: already started (run-logs/CHAIN.STARTED exists), not re-launching" >> $L; exit 9; fi
date '+%F %T %Z' > run-logs/CHAIN.STARTED
nice -n 19 taskset -c 6,7 python3 code/run_lowfee.py train --review $RV > run-logs/train.log 2>&1
RC=$?; echo "train exit $RC $(date '+%F %T %Z')" >> $L
if [ $RC -ne 0 ]; then echo "CHAIN STOP: train exit $RC (holdout NOT run)" >> $L; exit $RC; fi
nice -n 19 taskset -c 6,7 python3 code/run_lowfee.py holdout --review $RV > run-logs/holdout.log 2>&1
RC=$?; echo "holdout exit $RC $(date '+%F %T %Z')" >> $L
if [ $RC -ne 0 ]; then echo "CHAIN STOP: holdout exit $RC" >> $L; exit $RC; fi
nice -n 19 taskset -c 6,7 python3 code/report_lowfee.py > run-logs/report.log 2>&1
RC=$?; echo "report exit $RC $(date '+%F %T %Z')" >> $L
if [ $RC -ne 0 ]; then echo "CHAIN STOP: report exit $RC (results are final; summary missing)" >> $L; exit $RC; fi
chmod 444 results-train.json results-train.md results-holdout.json results-holdout.md results-summary.md 2>> $L
echo "chain done $(date '+%F %T %Z')" >> $L
