#!/bin/bash
# Lock holdout + final-report outputs and append a PREREG-LOG "round 2 COMPLETION" row.
# Do not run analysis or re-run the driver. Idempotent chmod 444. Refuse if holdout/final files are missing.
set -euo pipefail
BASE=<brain-root>/backtests/round2-2026-12
LOG=<brain-root>/backtests/PREREG-LOG.md
cd "$BASE"
need=(
  results-train.json
  results-train-report.json
  results-train-report.md
  results-holdout.LOCK
  results-holdout.json
  results.json
  results.md
  charts/equity-train.png
  charts/equity-holdout.png
)
missing=()
for f in "${need[@]}"; do
  [ -f "$f" ] || missing+=("$f")
done
if [ ${#missing[@]} -ne 0 ]; then
  echo "REFUSED: missing ${missing[*]}. Nothing was chmod'd or logged." >&2
  exit 1
fi
chmod 444 "${need[@]}"
{
  echo -n "| $(date '+%Y-%m-%d %H:%M %Z') | round 2 COMPLETION: chmod 444 + sha256 of all result files (train, train-report, holdout, final results, charts). BACKTEST ONLY: no paper, no live, no orders, no funds. | backtests/round2-2026-12/ |"
  sha256sum "${need[@]}" | awk '{printf " %s %s;", $2, $1}'
  echo
} >> "$LOG"
sha256sum "${need[@]}"
echo "appended COMPLETION row to $LOG"
