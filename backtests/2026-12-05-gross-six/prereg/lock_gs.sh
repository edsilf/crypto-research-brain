#!/bin/bash
# gross-six CODE LOCK procedure (PREREG sec 11-12), modeled on 2026-12-05-winter-2/prereg/lock_w2.sh. Synthetic self-test only; no real-price outcome.
set -euo pipefail
cd "$(dirname "$0")/.."
LOG=../PREREG-LOG.md; NOW() { date "+%Y-%m-%d %H:%M MST"; }
PS=$(sha256sum PREREG.md | cut -d' ' -f1); grep -q "$PS" $LOG || { echo "REFUSED: PREREG row missing"; exit 1; }
grep -q "PREREG_SHA = \"$PS\"" code/run_gs.py || { echo "REFUSED: run_gs.py PREREG_SHA mismatch"; exit 1; }
python3 -c "import json,sys; r=json.load(open('selftest/selftest-results.json')); sys.exit(0 if not r['failed'] and r['n']>0 and r['passed']==r['n'] else 1)" || { echo "self-test failed: no CODE LOCK"; exit 1; }
rm -rf code/__pycache__; test ! -e code/__pycache__
FILES="$(ls code/*.py code/*.json | tr '\n' ' ') selftest/selftest-results.json prereg/COPIED-FILE-SHAS.txt prereg/lock_gs.sh"
NF=$(echo $FILES | wc -w)
chmod 444 $FILES; sha256sum $FILES > prereg/CODE-HASHES.sha256; chmod 444 prereg/CODE-HASHES.sha256; sha256sum -c prereg/CODE-HASHES.sha256 >/dev/null
CH=$(sha256sum prereg/CODE-HASHES.sha256 | cut -d' ' -f1); ST=$(sha256sum selftest/selftest-results.json | cut -d' ' -f1)
RES=$(python3 -c "import json;r=json.load(open('selftest/selftest-results.json'));print(r['passed'],'/',r['n'])")
cp $LOG $LOG.bak-$(date +%Y%m%d-%H%M)-grosssix-lock
echo "| $(NOW) | gross-six CODE LOCK ($NF files chmod 444: 15 byte-identical copies (winter-cycle 7, four-mood 8 incl. synthetic.py as fm_synthetic.py) + 11 new code files + selftest-results.json + COPIED-FILE-SHAS.txt + lock_gs.sh) after synthetic self-test $RES PASS | 2026-12-05-gross-six/prereg/CODE-HASHES.sha256 | $CH | selftest-results.json $ST. PREREG sha $PS. Descriptive comparison, no gate, no Holm. DSR N_CUM 371 (log max at lock 359 (weekly-dow) + 12 gross-six books; PREREG floor 352; raise-only via log scan and --cum-trials). No __pycache__ in code/. Driver refuses until two DISTINCT rows below: description containing 'gross-six clearance' and CLEARED, PREREG prefix ${PS:0:12} and the same review sha prefix (>= 8 hex) in description or note; one naming Overseer 3 only, one naming Lead Brain only. WEEKLY-DOW best weekly / biweekly days are run-time inputs (hand-off JSON, PREREG sec 5); absent -> not measured. No strategy outcome on real prices exists for this study. NOT CLEARED. BACKTEST ONLY. |" >> $LOG
echo "CODE-HASHES $CH  selftest $ST  files $NF"
