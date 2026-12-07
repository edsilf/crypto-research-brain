#!/usr/bin/env bash
# usage: log_row.sh <file> "<test/description column>" "<note>"  -> chmod 444, sha256, append ONE row under flock. Refuses rows containing the word 'amendment' (team rule).
set -e
B=$(cd "$(dirname "$0")/.." && pwd); L=$B/PREREG-LOG.md
if echo "$2 $3" | grep -qi amendment; then echo "refused: row text contains the banned word" >&2; exit 2; fi
f=$(readlink -f "$1"); chmod 444 "$f"; h=$(sha256sum "$f" | cut -d' ' -f1)
( flock -x 9; echo "| $(date '+%Y-%m-%d %H:%M %Z') | $2 | ${f#<brain-root>/} | $h | $3 |" >> $L ) 9>"$B/PREREG-LOG.md.lock"
echo $h
