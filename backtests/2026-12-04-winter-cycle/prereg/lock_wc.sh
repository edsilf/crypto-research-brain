#!/bin/bash
# winter-cycle LOCK procedure. DO NOT RUN until references/SOURCES.md has an entry/update naming WINTER-CYCLE and the CX variants AND the two
# MISSING cells in PREREG.md sec 0b quote it (the only edit allowed before the lock). Synthetic only: nothing here reads a real price.
set -euo pipefail
cd "$(dirname "$0")/.."
LOG=../PREREG-LOG.md; NOW() { date "+%Y-%m-%d %H:%M MST"; }
grep -q "MISSING" <(sed -n '/## 0b/,/## 1\./p' PREREG.md) && { echo "REFUSED: PREREG sec 0b still has MISSING cells"; exit 1; }
chmod 444 PREREG.md; PS=$(sha256sum PREREG.md | cut -d' ' -f1)
grep -q "@@PREREG_SHA@@" code/run_wc.py && sed -i "s/@@PREREG_SHA@@/$PS/" code/run_wc.py
echo "| $(NOW) | winter-cycle PREREG (WINTER-CYCLE 6 + CX 7, Holm m = 13, TAU = ln(100), DSR n_trials 264; BACKTEST ONLY) | 2026-12-04-winter-cycle/PREREG.md | $PS | logged BEFORE any strategy code of this set touches real prices. Needs two distinct CLEARED rows (Overseer 3, Lead Brain) after the CODE LOCK. |" >> $LOG
for p in units lookahead cheat planted null nonphi surrogate fpr cx guard structural; do nice -n 19 python3 code/selftest_wc.py $p > logs/selftest-lock-$p.log 2>&1; done
nice -n 19 python3 code/selftest_wc.py merge | tee logs/selftest-lock-merge.log
python3 -c "import json,sys; r=json.load(open('selftest/selftest-results.json')); sys.exit(0 if not r['failed'] else 1)" || { echo "self-test failed: no CODE LOCK"; exit 1; }
FILES="code/wc_common.py code/wc_spectral.py code/wc_signals.py code/wc_pipeline.py code/wc_surrogate.py code/wc_synthetic.py code/make_null_tables.py code/null_tables.json code/phi_common.py code/phi_signals.py code/run_wc.py code/final_wc.py code/count_wc.py code/selftest_wc.py selftest/selftest-results.json"
chmod 444 $FILES; (cd . && sha256sum $FILES) > prereg/CODE-HASHES.sha256; chmod 444 prereg/CODE-HASHES.sha256
CH=$(sha256sum prereg/CODE-HASHES.sha256 | cut -d' ' -f1); ST=$(sha256sum selftest/selftest-results.json | cut -d' ' -f1)
echo "| $(NOW) | winter-cycle CODE LOCK (15 files chmod 444) after synthetic self-test $(python3 -c "import json;r=json.load(open('selftest/selftest-results.json'));print(r['passed'],'/',r['n'])") PASS | 2026-12-04-winter-cycle/prereg/CODE-HASHES.sha256 | $CH | selftest-results.json sha $ST. PREREG sha $PS. Driver refuses until two DISTINCT rows below: event starting 'winter-cycle clearance', CLEARED, PREREG sha prefix ${PS:0:12}, same review sha prefix (>= 8 hex); one naming Overseer 3 only, one naming Lead Brain only. BACKTEST ONLY. |" >> $LOG
nice -n 19 python3 code/count_wc.py > logs/counts.log 2>&1 && chmod 444 APPENDIX-A-counts.json && \
echo "| $(NOW) | winter-cycle APPENDIX A: Block A counts only (no return/P&L/stop outcome), power flags at 240 | 2026-12-04-winter-cycle/APPENDIX-A-counts.json | $(sha256sum APPENDIX-A-counts.json | cut -d' ' -f1) | counts after the PREREG row; a count never changes a rule. |" >> $LOG
echo done
