#!/bin/bash
# shorts-futures FC AMENDMENT re-lock (FC-1 Binance data admitted as data only, 00:58 MST rule change; FC-2 FUNDING-CARRY widened).
# Refuses while either amendment's sec 0b says MISSING, or if an amendment differs from its frozen draft (prereg/drafts/) outside sec 0b.
# Then: chmod 444 + three AMENDMENT rows (FC-3 = per-trade/regime output + DSR log max), synthetic self-test, CODE LOCK v2, Appendix FC-W (Block A counts only), driver refusal check.
# Usage: from the set folder, bash prereg/lock_fc_amend.sh      BACKTEST ONLY.
set -euo pipefail
cd "$(dirname "$0")/.."
LOG=../PREREG-LOG.md
NOW() { date "+%Y-%m-%d %H:%M MST"; }
A1=prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md
A2=prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md
A3=prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md
SRC=../../references/SOURCES.md
SRC_PREFIX_SHA=9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825   # sha of the first 304 lines (Brain Architect 01:27 MST sec 9 entry, lines 294-304)
mkdir -p logs
prog() { echo "$(date '+%Y-%m-%d %H:%M:%S MST') $*" >> logs/progress.log; }

# SOURCES.md is add-only and keeps growing: check that the cited entry (first 304 lines) is byte-for-byte unchanged, log the current full sha
GOT_PREFIX=$(head -n 304 "$SRC" | sha256sum | cut -d' ' -f1)
[ "$GOT_PREFIX" = "$SRC_PREFIX_SHA" ] || { echo "REFUSED: SOURCES.md first 304 lines changed ($GOT_PREFIX != $SRC_PREFIX_SHA); the cited entry is not the one the amendments cite"; exit 1; }
SRC_NOW=$(sha256sum "$SRC" | cut -d' ' -f1); SRC_LINES=$(wc -l < "$SRC")

for f in "$A1" "$A2" "$A3"; do
  if grep -q "MISSING" <(sed -n '/^## 0b/,/^## 1\./p' "$f"); then
    echo "REFUSED: $f sec 0b still has MISSING cells (SOURCES.md entry needed first; SOURCES.md is Brain Architect's)"
    exit 1
  fi
  d="prereg/drafts/$(basename "$f")"
  [ -f "$d" ] || { echo "REFUSED: frozen draft $d missing"; exit 1; }
  strip() { awk '/^## 0b/{s=1} /^## 1\./{s=0} !s' "$1"; }
  if ! diff -q <(strip "$f") <(strip "$d") > /dev/null; then
    echo "REFUSED: $f differs from its frozen draft outside sec 0b:"; diff <(strip "$d") <(strip "$f") | head -40
    exit 1
  fi
  # current draft file sha must be in the latest "frozen" block of AMENDMENT-DRAFT-SHAS.txt
  H=$(sha256sum "$d" | cut -d' ' -f1)
  LAST=$(awk '/^frozen /{b=""} {b=b $0 ORS} END{printf "%s",b}' prereg/AMENDMENT-DRAFT-SHAS.txt)
  echo "$LAST" | grep -q "^${H}  drafts/$(basename "$f")$" || { echo "REFUSED: $d sha $H is not in the latest freeze block of prereg/AMENDMENT-DRAFT-SHAS.txt"; exit 1; }
done
[ -f data-binance/MANIFEST-binance.sha256 ] || { echo "REFUSED: data-binance/MANIFEST-binance.sha256 missing (run code/coverage_bn.py after the fetch)"; exit 1; }
[ -f data-binance/universe/TOP25-monthly.csv ] || { echo "REFUSED: data-binance/universe/TOP25-monthly.csv missing"; exit 1; }
# Manifest paths are relative to the set folder (coverage_bn.py uses SET_DIR), not to data-binance/
sha256sum -c --quiet data-binance/MANIFEST-binance.sha256 || { echo "REFUSED: data-binance manifest check failed"; exit 1; }

chmod 444 "$A1" "$A2" "$A3"
S1=$(sha256sum "$A1" | cut -d' ' -f1)
S2=$(sha256sum "$A2" | cut -d' ' -f1)
S3=$(sha256sum "$A3" | cut -d' ' -f1)
PSF=$(sha256sum prereg/PREREG-FUNDING-CARRY.md | cut -d' ' -f1)
PSA=$(sha256sum prereg/PREREG-SHORT-ALLOWED.md | cut -d' ' -f1)
PSH=$(sha256sum prereg/PREREG-HEDGE.md | cut -d' ' -f1)
echo "| $(NOW) | shorts-futures FC AMENDMENT FC-1 (Binance funding/kline data admitted as DATA ONLY under the 00:58 MST rule change; separate data-binance/ MANIFEST; BACKTEST ONLY) | 2026-12-05-shorts-futures-set/$A1 | $S1 | amends FUNDING-CARRY PREREG ${PSF}. FC CLEARED rows must quote the PREREG, FC-1, FC-2 and FC-3 8-hex prefixes and come after the CODE LOCK row below. Sec 0b cites references/SOURCES.md lines 294-304 (first 304 lines sha ${SRC_PREFIX_SHA}; full file now ${SRC_LINES} lines, sha ${SRC_NOW}). Binance terms: The Owner selected the card option 'Yes, use it as data only' (00:58 MST); typed words t312u 00:58:22 MST. |" >> "$LOG"
echo "| $(NOW) | shorts-futures FC AMENDMENT FC-2 (FUNDING-CARRY widened: Binance Vision history from 2020-01, BitMEX not measured; point-in-time monthly top-25 USDT perps by 30-day quote volume; +9 variants, FC Holm m = 21; DSR n_trials 323 set-wide; N_eff reported; entry rules unchanged) | 2026-12-05-shorts-futures-set/$A2 | $S2 | amends FUNDING-CARRY PREREG ${PSF}; pre-lock Block A counts disclosed in APPENDIX-FC-W-counts-prelock.json (counts only). |" >> "$LOG"
echo "| $(NOW) | shorts-futures FC AMENDMENT FC-3 (set-wide DESCRIPTIVE per-trade output + Rising/Sideways/Falling market-conditions split per findings/market-regimes/REGIME-RULE.md, the Owner’s standing rule 12:54 MST; DSR trial count = log max at lock, raise-only; no gate, verdict or rule changes; BACKTEST ONLY) | 2026-12-05-shorts-futures-set/$A3 | $S3 | amends the three PREREGs' output only (SA ${PSA:0:8}, FC ${PSF:0:8}, HG ${PSH:0:8}). Filed before CODE LOCK v2. FC CLEARED rows must quote its 8-hex prefix. |" >> "$LOG"
echo "AMENDMENT rows logged: FC-1 $S1  FC-2 $S2  FC-3 $S3"
prog "amendments locked (chmod 444, PREREG-LOG rows): FC-1 $S1 FC-2 $S2 FC-3 $S3"

find code -type f -name '*.py' ! -path '*/__pycache__/*' -exec chmod u+w {} +
[ -f selftest/selftest-results.json ] && chmod u+w selftest/selftest-results.json
# AMENDMENT FC-3 sec 3: DSR trial count = max(323, largest cumulative figure on PREREG-LOG), read now, applied before the self-test and the code hashes
DSR_OUT=$(python3 code/dsr_log_scan.py --apply) || { echo "REFUSED: DSR log scan failed"; exit 1; }
echo "$DSR_OUT" | tee logs/dsr-scan-v2.txt
prog "DSR scan: $(head -c 120 logs/dsr-scan-v2.txt)"
NTRIALS=$(echo "$DSR_OUT" | sed -n 's/^N=\([0-9]*\) .*/\1/p')
[ -n "$NTRIALS" ] && [ "$NTRIALS" -ge 323 ] || { echo "REFUSED: bad DSR N"; exit 1; }
nice -n 19 python3 code/selftest_sf.py | tee logs/selftest-lock-v2.log
python3 -c "import json,sys; r=json.load(open('selftest/selftest-results.json')); print('selftest', r['passed'], '/', r['total']); sys.exit(0 if r['passed']==r['total'] else 1)" || { echo "self-test failed: no CODE LOCK v2"; exit 1; }

find code -type f -name '*.py' ! -path '*/__pycache__/*' | sort > logs/code-file-list-v2.txt
echo selftest/selftest-results.json >> logs/code-file-list-v2.txt
echo prereg/lock_fc_amend.sh >> logs/code-file-list-v2.txt
# shellcheck disable=SC2046
chmod 444 $(cat logs/code-file-list-v2.txt)
[ -f prereg/CODE-HASHES.sha256 ] && cp prereg/CODE-HASHES.sha256 logs/CODE-HASHES-v1.sha256 && chmod u+w prereg/CODE-HASHES.sha256
sha256sum $(cat logs/code-file-list-v2.txt) > prereg/CODE-HASHES.sha256
chmod 444 prereg/CODE-HASHES.sha256
CH=$(sha256sum prereg/CODE-HASHES.sha256 | cut -d' ' -f1)
ST=$(sha256sum selftest/selftest-results.json | cut -d' ' -f1)
MAN=$(sha256sum data/MANIFEST.sha256 | cut -d' ' -f1)
MANB=$(sha256sum data-binance/MANIFEST-binance.sha256 | cut -d' ' -f1)
NFILES=$(wc -l < logs/code-file-list-v2.txt)
PASS=$(python3 -c "import json;r=json.load(open('selftest/selftest-results.json'));print(f\"{r['passed']} / {r['total']}\")")
prog "self-test $PASS PASS (selftest-results sha $ST)"
echo "| $(NOW) | shorts-futures CODE LOCK v2 ($NFILES files chmod 444) after synthetic self-test $PASS PASS (FC amendments FC-1, FC-2) | 2026-12-05-shorts-futures-set/prereg/CODE-HASHES.sha256 | $CH | selftest-results.json sha $ST. FC AMENDMENT FC-1 $S1, FC-2 $S2, FC-3 $S3. DSR n_trials $NTRIALS (log max at lock, raise-only; source: $(sed -n 's/^N=[0-9]* source_row=//p' logs/dsr-scan-v2.txt | cut -c1-110)). SOURCES.md first 304 lines sha ${SRC_PREFIX_SHA}, full file at lock ${SRC_LINES} lines sha ${SRC_NOW}. data/MANIFEST.sha256 sha $MAN; data-binance/MANIFEST-binance.sha256 sha $MANB. Supersedes the v1 CODE LOCK for all three studies: CLEARED rows count only after THIS row; FC rows must also quote the FC-1, FC-2 and FC-3 prefixes. BACKTEST ONLY. |" >> "$LOG"
echo "CODE LOCK v2 logged: $CH"
prog "CODE LOCK v2 logged: CODE-HASHES $CH ($NFILES files, DSR n $NTRIALS)"

nice -n 19 python3 code/count_fcw.py > logs/counts-fcw.log 2>&1
chmod 444 APPENDIX-FC-W-counts.json
CW=$(sha256sum APPENDIX-FC-W-counts.json | cut -d' ' -f1)
echo "| $(NOW) | shorts-futures APPENDIX FC-W: Block A counts only for 21 FC variants (n, N_eff cluster/weeks, power flags at POWER_N 67 OKX / 138 BN; no return/P&L/funding-level statistic) | 2026-12-05-shorts-futures-set/APPENDIX-FC-W-counts.json | $CW | counts after the amendment rows and CODE LOCK v2; a count never changes a rule. |" >> "$LOG"
echo "APPENDIX FC-W logged: $CW"
prog "train-only counts with N_eff logged (APPENDIX-FC-W-counts.json $CW)"

{
  echo "S1=$S1"; echo "S2=$S2"; echo "S3=$S3"; echo "NTRIALS=$NTRIALS"; echo "SRC_NOW=$SRC_NOW"; echo "SRC_LINES=$SRC_LINES"; echo "CH=$CH"; echo "ST=$ST"; echo "MAN=$MAN"; echo "MANB=$MANB"; echo "CW=$CW"; echo "NFILES=$NFILES"; echo "PASS=$PASS"; echo "WHEN=$(NOW)"
} > logs/lock-shas-v2.txt

echo "=== driver refuse check v2 (no clearance rows after CODE LOCK v2) ===" | tee logs/driver-refuse-v2.log
ok=1
for S in SA FC HG; do
  set +e; out=$(python3 code/run_sf.py "$S" train --review deadbeef 2>&1); rc=$?; set -e
  echo "--- $S rc=$rc ---" | tee -a logs/driver-refuse-v2.log; echo "$out" | tee -a logs/driver-refuse-v2.log
  if [ "$rc" -eq 0 ] || ! echo "$out" | grep -q REFUSED; then echo "UNEXPECTED: $S did not refuse" | tee -a logs/driver-refuse-v2.log; ok=0; fi
done
[ "$ok" -eq 1 ] || { echo "driver refuse check failed"; exit 1; }
echo "driver refuses for SA, FC and HG"
prog "driver refuses for SA, FC, HG after CODE LOCK v2"
echo done
