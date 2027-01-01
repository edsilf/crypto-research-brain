#!/bin/bash
# Generic witness for integrity/tamper_check.py. Path-free: everything is relative to this script.
#   bash integrity/tamper_check_witness.sh
#   bash integrity/tamper_check_witness.sh --repin "approved by <owner> <date>: <why>"
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
CHECKER="$HERE/tamper_check.py"
PIN_DIR="$HERE/witness"
PIN="$PIN_DIR/tamper_check.sha256"
LOG="$HERE/LOG.md"
stamp() { date '+%Y-%m-%d %H:%M %Z'; }
mkdir -p "$PIN_DIR"
if [ "$#" -gt 0 ] && [ "$1" = "--repin" ]; then
  note="${2:-}"
  [ -n "$note" ] || { echo "usage: $0 --repin \"approved by <owner> <date>: <why>\"" >&2; exit 2; }
  new="$(sha256sum "$CHECKER" | cut -d' ' -f1)"
  old="$(cut -d' ' -f1 "$PIN" 2>/dev/null || true)"
  chmod u+w "$PIN" 2>/dev/null || true
  printf '%s  tamper_check.py\n' "$new" > "$PIN"; chmod 444 "$PIN"
  echo "- $(stamp) PIN tamper_check.py sha256 $new (previous: $old); note: $note" >> "$LOG"
  echo "pinned $new"; exit 0
fi
if [ ! -f "$PIN" ]; then
  echo "no pin yet; run: $0 --repin \"<approval note>\""; exit 2
fi
pinned="$(cut -d' ' -f1 "$PIN")"
cur="$(sha256sum "$CHECKER" 2>/dev/null | cut -d' ' -f1)"
if [ "$cur" = "$pinned" ]; then
  echo "CLEAN: tamper_check.py matches its pin"; exit 0
fi
msg="ALERT: tamper_check.py changed or missing (sha256 $cur, pin $pinned). Review before trusting integrity results."
echo "- $(stamp) $msg" >> "$LOG"
echo "FLAG: $msg"; exit 1
