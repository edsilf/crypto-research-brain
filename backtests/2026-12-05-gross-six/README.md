# 2026-12-05-gross-six: GROSS-SIX vs CONTROLS (BACKTEST ONLY, descriptive)
Status 2026-12-05 13:40 MST: PREREG locked (08e2ba0e...), CODE LOCK (CODE-HASHES f36112d6...), self-test 51/51 PASS on synthetic data. NOT CLEARED.
No real-price outcome has been run.
- PREREG.md: the design. REVIEW-PACKET-for-O3.md: shas, sources, open points.
- code/: run_gs.py (guarded driver), final_gs.py, gs_*.py adapters, byte-identical copies of the locked winter-cycle / four-mood modules, selftest_gs.py.
- prereg/: CODE-HASHES.sha256, COPIED-FILE-SHAS.txt, lock_gs.sh.
- selftest/selftest-results.json; logs/.
Run after both clearance rows: `nice -n 19 python3 code/run_gs.py train --review <hex8+>`, then `holdout`, then `final [--weekly-dow-best PATH]`.
Data: Coinbase Exchange public candles via the round-2 ten-year snapshot (and the four-mood copy for FM-CALM). Fees: Kraken cost rule + BINANCEUS-FEES.md.
