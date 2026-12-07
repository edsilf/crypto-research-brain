#!/bin/bash
# shorts-futures LOCK procedure. Refuse while any PREREG §0b still says MISSING.
# Synthetic self-test only until CODE LOCK. Appendix A (Block A counts, no P&L) runs after the CODE LOCK.
# Usage: from the set folder, bash prereg/lock_sf.sh
set -euo pipefail
cd "$(dirname "$0")/.."
LOG=../PREREG-LOG.md
NOW() { date "+%Y-%m-%d %H:%M MST"; }
mkdir -p logs

for f in prereg/PREREG-SHORT-ALLOWED.md prereg/PREREG-FUNDING-CARRY.md prereg/PREREG-HEDGE.md; do
  if grep -q "MISSING" <(sed -n '/## 0b/,/## 1\./p' "$f"); then
    echo "REFUSED: $f sec 0b still has MISSING cells"
    exit 1
  fi
done

chmod 444 prereg/PREREG-SHORT-ALLOWED.md prereg/PREREG-FUNDING-CARRY.md prereg/PREREG-HEDGE.md
PSA=$(sha256sum prereg/PREREG-SHORT-ALLOWED.md | cut -d' ' -f1)
PSF=$(sha256sum prereg/PREREG-FUNDING-CARRY.md | cut -d' ' -f1)
PSH=$(sha256sum prereg/PREREG-HEDGE.md | cut -d' ' -f1)

echo "| $(NOW) | shorts-futures PREREG SHORT-ALLOWED (20 variants, Holm m = 20, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) | 2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md | $PSA | logged BEFORE any strategy code of this set touches real prices for an outcome run. Needs two distinct CLEARED rows (Overseer 3, Lead Brain) after the CODE LOCK, event starting 'short-allowed clearance'. |" >> "$LOG"
echo "| $(NOW) | shorts-futures PREREG FUNDING-CARRY (12 variants, Holm m = 12, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) | 2026-12-05-shorts-futures-set/prereg/PREREG-FUNDING-CARRY.md | $PSF | logged BEFORE any strategy code of this set touches real prices for an outcome run. Needs two distinct CLEARED rows (Overseer 3, Lead Brain) after the CODE LOCK, event starting 'funding-carry clearance'. |" >> "$LOG"
echo "| $(NOW) | shorts-futures PREREG HEDGE (8 variants, Holm m = 8, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) | 2026-12-05-shorts-futures-set/prereg/PREREG-HEDGE.md | $PSH | logged BEFORE any strategy code of this set touches real prices for an outcome run. Needs two distinct CLEARED rows (Overseer 3, Lead Brain) after the CODE LOCK, event starting 'hedge clearance'. |" >> "$LOG"
echo "PREREG rows logged: SA $PSA  FC $PSF  HG $PSH"

nice -n 19 python3 code/selftest_sf.py | tee logs/selftest-lock.log
python3 -c "import json,sys; r=json.load(open('selftest/selftest-results.json')); print('selftest', r['passed'], '/', r['total']); sys.exit(0 if r['passed']==r['total'] else 1)" || { echo "self-test failed: no CODE LOCK"; exit 1; }

find code -type f -name '*.py' ! -path '*/__pycache__/*' | sort > logs/code-file-list.txt
echo selftest/selftest-results.json >> logs/code-file-list.txt
# shellcheck disable=SC2046
chmod 444 $(cat logs/code-file-list.txt)
sha256sum $(cat logs/code-file-list.txt) > prereg/CODE-HASHES.sha256
chmod 444 prereg/CODE-HASHES.sha256
CH=$(sha256sum prereg/CODE-HASHES.sha256 | cut -d' ' -f1)
ST=$(sha256sum selftest/selftest-results.json | cut -d' ' -f1)
MAN=$(sha256sum data/MANIFEST.sha256 | cut -d' ' -f1)
NFILES=$(wc -l < logs/code-file-list.txt)
PASS=$(python3 -c "import json;r=json.load(open('selftest/selftest-results.json'));print(f\"{r['passed']} / {r['total']}\")")

echo "| $(NOW) | shorts-futures CODE LOCK ($NFILES files chmod 444) after synthetic self-test $PASS PASS | 2026-12-05-shorts-futures-set/prereg/CODE-HASHES.sha256 | $CH | selftest-results.json sha $ST. PREREG shas SHORT-ALLOWED $PSA, FUNDING-CARRY $PSF, HEDGE $PSH. data/MANIFEST.sha256 sha $MAN. Driver refuses until two DISTINCT rows below per study: event starting 'short-allowed clearance' / 'funding-carry clearance' / 'hedge clearance', CLEARED, that study's PREREG sha prefix (8 hex), same review sha prefix (>= 8 hex); one naming Overseer 3 only, one naming Lead Brain only. BACKTEST ONLY. OKX is data-only; no OKX fee row. |" >> "$LOG"
echo "CODE LOCK logged: $CH"

nice -n 19 python3 code/count_sf.py > logs/counts.log 2>&1
chmod 444 APPENDIX-A-counts.json
CA=$(sha256sum APPENDIX-A-counts.json | cut -d' ' -f1)
echo "| $(NOW) | shorts-futures APPENDIX A: Block A counts only (no return/P&L/stop outcome), power flags at POWER_N = 67 | 2026-12-05-shorts-futures-set/APPENDIX-A-counts.json | $CA | counts after the PREREG and CODE LOCK rows; a count never changes a rule. |" >> "$LOG"
echo "APPENDIX A logged: $CA"

{
  echo "PSA=$PSA"
  echo "PSF=$PSF"
  echo "PSH=$PSH"
  echo "CH=$CH"
  echo "ST=$ST"
  echo "MAN=$MAN"
  echo "CA=$CA"
  echo "NFILES=$NFILES"
  echo "PASS=$PASS"
  echo "WHEN=$(NOW)"
} > logs/lock-shas.txt

echo "=== driver refuse check (no clearance rows) ===" | tee logs/driver-refuse.log
ok=1
for S in SA FC HG; do
  set +e
  out=$(python3 code/run_sf.py "$S" train --review deadbeef 2>&1)
  rc=$?
  set -e
  echo "--- $S rc=$rc ---" | tee -a logs/driver-refuse.log
  echo "$out" | tee -a logs/driver-refuse.log
  if [ "$rc" -eq 0 ] || ! echo "$out" | grep -q REFUSED; then
    echo "UNEXPECTED: $S did not refuse" | tee -a logs/driver-refuse.log
    ok=0
  fi
done
if [ "$ok" -ne 1 ]; then echo "driver refuse check failed"; exit 1; fi
echo "driver refuses for SA, FC and HG (no clearance rows)"
echo done
