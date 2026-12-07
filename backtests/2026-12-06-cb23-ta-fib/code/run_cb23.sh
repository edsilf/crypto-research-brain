#!/bin/bash
# CB-23 run wrapper (CB-5 wrapper pattern + NOTE 3 / Lead Technician 2026-12-06 17:43): pretrain_clean with --include-harness, remove _harness/__pycache__, REFUSE if any .pyc remains, then the driver.
# usage: run_cb23.sh train --review <hex16+> | run_cb23.sh holdout --review <hex16+> --train-sha <sha256>
set -u
STUDY=2026-12-06-cb23-ta-fib; BT=<brain-root>/backtests
export PYTHONDONTWRITEBYTECODE=1
python3 <brain-root>/ops/pretrain_clean.py "$STUDY" --include-harness || { echo "REFUSED: pretrain_clean failed"; exit 2; }
rm -rf "$BT/_harness/__pycache__"
if find "$BT/$STUDY/code" "$BT/_harness" \( -name '__pycache__' -o -name '*.pyc' \) | grep -q .; then echo "REFUSED: .pyc remains"; find "$BT/$STUDY/code" "$BT/_harness" \( -name '__pycache__' -o -name '*.pyc' \); exit 3; fi
cd "$BT/$STUDY/code" && exec nice -n 19 python3 run_cb23.py "$@"
