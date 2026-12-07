#!/bin/bash
# weekly-dow CODE LOCK procedure (PREREG sec 12). Synthetic only up to the CODE LOCK row; then Appendix A counts (Block A fillable counts, no price read).
set -euo pipefail
cd "$(dirname "$0")/.."
LOG=../PREREG-LOG.md; NOW() { date "+%Y-%m-%d %H:%M MST"; }
PS=$(sha256sum PREREG.md | cut -d' ' -f1); grep -q "weekly-dow PREREG.*$PS" $LOG || { echo "REFUSED: PREREG row missing"; exit 1; }
grep -q "PREREG_SHA = \"$PS\"" code/run_wd.py || { echo "REFUSED: run_wd.py PREREG_SHA mismatch"; exit 1; }
python3 -c "import json,sys; r=json.load(open('selftest/selftest-results.json')); sys.exit(0 if not r['failed'] and r['n']>0 else 1)" || { echo "self-test failed: no CODE LOCK"; exit 1; }
rm -rf code/__pycache__; test ! -e code/__pycache__
CODEF="code/wd_common.py code/wd_pipeline.py code/wd_guardlib.py code/run_wd.py code/final_wd.py code/count_wd.py code/selftest_wd.py"
sha256sum -c logs/selftest-final-run-code-shas.txt >/dev/null || { echo "REFUSED: code changed since the self-test run"; exit 1; }
DATAF="data/MANIFEST.tsv data/1h/BTC.parquet data/1h/ETH.parquet data/1h/SOL.parquet data/1d/BTC.parquet data/1d/ETH.parquet data/1d/SOL.parquet data/aux/kraken_touch_spread_2026-12-03.csv"
FILES="$CODEF selftest/selftest-results.json $DATAF"
chmod 444 $FILES; sha256sum $FILES > prereg/CODE-HASHES.sha256; chmod 444 prereg/CODE-HASHES.sha256; sha256sum -c prereg/CODE-HASHES.sha256 >/dev/null
CH=$(sha256sum prereg/CODE-HASHES.sha256 | cut -d' ' -f1); ST=$(sha256sum selftest/selftest-results.json | cut -d' ' -f1)
RES=$(python3 -c "import json;r=json.load(open('selftest/selftest-results.json'));print(r['passed'],'/',r['n'])")
echo "| $(NOW) | weekly-dow CODE LOCK (15 files chmod 444: 7 code files + selftest-results.json + data MANIFEST and its 7 data files incl. the Kraken spread CSV) after synthetic self-test $RES PASS | 2026-12-05-weekly-dow/prereg/CODE-HASHES.sha256 | $CH | selftest-results.json $ST. PREREG sha $PS. data/MANIFEST.tsv sha $(sha256sum data/MANIFEST.tsv | cut -d' ' -f1). Holm m = 7; DSR N_CUM 359 (340 winter-2 -> 352 gross-six PREREG row, + 7; raise-only via --cum-trials). No __pycache__ in code/. Driver refuses until two DISTINCT rows below: description containing 'weekly-dow clearance' and CLEARED, PREREG prefix ${PS:0:12} and the same review sha prefix (>= 8 hex) in description or note; one naming Overseer 3 only, one naming Lead Brain only. No strategy outcome on real prices exists. NOT CLEARED. BACKTEST ONLY. |" >> $LOG
nice -n 19 python3 -B code/count_wd.py > logs/counts.log 2>&1 && chmod 444 APPENDIX-A-counts.json && \
echo "| $(NOW) | weekly-dow APPENDIX A: Block A fillable-buy counts and Block B calendar counts only (no price read, no return, P&L or statistic), power flags (pooled Block A fillable >= 100 and Block B scheduled >= 100) | 2026-12-05-weekly-dow/APPENDIX-A-counts.json | $(sha256sum APPENDIX-A-counts.json | cut -d' ' -f1) | made with the locked code (CODE-HASHES ${CH:0:8}) after the PREREG row; a count never changes a rule. NOT CLEARED. |" >> $LOG
echo done
