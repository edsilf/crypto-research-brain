#!/bin/bash
# winter-2 CODE LOCK procedure (PREREG sec 12). Synthetic only up to the CODE LOCK row; then Appendix A counts (Block A, counts only).
set -euo pipefail
cd "$(dirname "$0")/.."
LOG=../PREREG-LOG.md; NOW() { date "+%Y-%m-%d %H:%M MST"; }
PS=$(sha256sum PREREG.md | cut -d' ' -f1); grep -q "$PS" $LOG || { echo "REFUSED: PREREG row missing"; exit 1; }
grep -q "PREREG_SHA = \"$PS\"" code/run_w2.py || { echo "REFUSED: run_w2.py PREREG_SHA mismatch"; exit 1; }
python3 -c "import json,sys; r=json.load(open('selftest/selftest-results.json')); sys.exit(0 if not r['failed'] and r['n']>0 else 1)" || { echo "self-test failed: no CODE LOCK"; exit 1; }
rm -rf code/__pycache__; test ! -e code/__pycache__
FILES="code/w2_regime.py code/wc_common.py code/wc_spectral.py code/phi_common.py code/phi_signals.py code/wc_synthetic.py code/null_tables.json code/make_null_tables_w2.py code/null_tables_w2.json code/w2_signals.py code/w2_dca.py code/w2_pipeline.py code/w2_guardlib.py code/run_w2.py code/final_w2.py code/count_w2.py code/selftest_w2.py selftest/selftest-results.json"
chmod 444 $FILES; sha256sum $FILES > prereg/CODE-HASHES.sha256; chmod 444 prereg/CODE-HASHES.sha256; sha256sum -c prereg/CODE-HASHES.sha256 >/dev/null
CH=$(sha256sum prereg/CODE-HASHES.sha256 | cut -d' ' -f1); ST=$(sha256sum selftest/selftest-results.json | cut -d' ' -f1)
RES=$(python3 -c "import json;r=json.load(open('selftest/selftest-results.json'));print(r['passed'],'/',r['n'])")
echo "| $(NOW) | winter-2 CODE LOCK (18 files chmod 444: 6 byte-identical winter-cycle copies + 11 new code files incl. w2_regime.py (Amendment 1) + selftest-results.json) after synthetic self-test $RES PASS | 2026-12-05-winter-2/prereg/CODE-HASHES.sha256 | $CH | selftest-results.json $ST. PREREG sha $PS. Amendment 1 (regime split, descriptive) sha $(sha256sum prereg/AMENDMENT-1-2026-12-05-REGIME-SPLIT.md | cut -d" " -f1). Holm m = 10; DSR N_CUM 340 (highest cumulative on the log at lock 330 + 10; raise-only via --cum-trials). No __pycache__ in code/. Driver refuses until two DISTINCT rows below: description containing 'winter-2 clearance' and CLEARED, PREREG prefix ${PS:0:12} and the same review sha prefix (>= 8 hex) in description or note; one naming Overseer 3 only, one naming Lead Brain only. No strategy outcome on real prices exists. NOT CLEARED. BACKTEST ONLY. |" >> $LOG
nice -n 19 python3 code/count_w2.py > logs/counts.log 2>&1 && chmod 444 APPENDIX-A-counts.json && \
echo "| $(NOW) | winter-2 APPENDIX A: Block A counts only (no return, P&L, stop outcome or g), power flags (trading 240; DCA 100 Block A pairs + 100 Block B calendar pairs) | 2026-12-05-winter-2/APPENDIX-A-counts.json | $(sha256sum APPENDIX-A-counts.json | cut -d' ' -f1) | made with the locked code (CODE-HASHES ${CH:0:8}) after the PREREG row; a count never changes a rule. |" >> $LOG
echo done
