#!/usr/bin/env bash
# HEDGE v2 runner. usage: bash run.sh selftest | train | holdout        (train / holdout are refused by code/hv2_run.py until the CODE LOCK row and both keys exist)
# BACKTEST ONLY. NOT EXECUTABLE BY the Owner, research only. Never places an order.
set -e; cd "$(dirname "$0")"; B=$(cd .. && pwd)
python3 $B/../ops/pretrain_clean.py 2026-12-06-hedge-v2
export PYTHONDONTWRITEBYTECODE=1
case "${1:?selftest|train|holdout}" in
  selftest) mkdir -p selftest; nice -n 19 python3 code/selftest_hv2.py --out selftest | tee selftest/selftest-output.txt ;;
  train)    nice -n 19 python3 code/hv2_run.py train --review "${2:?review sha prefix}" ;;
  holdout)  nice -n 19 python3 code/hv2_run.py holdout --review "${2:?review sha prefix}" ;;
  *) echo "usage: run.sh selftest|train|holdout <review prefix>"; exit 2 ;;
esac
