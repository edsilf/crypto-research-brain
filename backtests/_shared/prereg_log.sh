#!/usr/bin/env bash
# usage: prereg_log.sh <file> "<test name>" "<note>"   -> chmod a-w, sha256, append row to PREREG-LOG.md
set -e
B=$(cd "$(dirname "$0")/.." && pwd); L=$B/PREREG-LOG.md
[ -f $L ] || printf '# PREREG-LOG (immutable pre-registrations; changes only via dated amendment files)\n\n| logged (America/Denver) | test | path | sha256 | note |\n|---|---|---|---|---|\n' > $L
f=$(readlink -f "$1"); chmod a-w "$f"; h=$(sha256sum "$f" | cut -d' ' -f1)
echo "| $(date '+%Y-%m-%d %H:%M %Z') | $2 | ${f#<brain-root>/} | $h | $3 |" >> $L
echo $h
