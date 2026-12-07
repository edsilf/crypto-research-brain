# 2026-12-05 winter-2 (BACKTEST ONLY; LOCKED; NOT CLEARED; NOT RUN on real prices for outcomes)
The Owner's five Winter follow-up ideas (A cycle-phase DCA, B Fibonacci-gap DCA, C FractalWave-length windows, D cross-coin harmonic ranking, E phi-damped compression), 10 variants, Holm m = 10. Spec: PREREG.md (c854a44b...) + prereg/AMENDMENT-1-2026-12-05-REGIME-SPLIT.md (descriptive regime split, 1bfccdeb...).
- CODE LOCK 13:11 MST: prereg/CODE-HASHES.sha256 67f5dcf0... (18 files, 444). Self-test 82/82 (selftest/selftest-results.json c9a611be...). Appendix A: APPENDIX-A-counts.json 393d9f13...
- Data: locked round-2 ten-year Coinbase snapshot (MANIFEST-10y 4fdab7a7...) read in place; Kraken spread proxy in its aux/; Binance.US fee file read at run time (sensitivity only). No Binance price data.
- Run (only after two CLEARED rows 'winter-2 clearance' quoting PREREG prefix c854a44bad08 and the same review prefix, Overseer 3 and Lead Brain, after the CODE LOCK row):
  nice -n 19 python3 code/run_w2.py train --review <hex8+> [--cum-trials N>=340]; then holdout (once); then final.
- Rerun self-test: nice -n 19 python3 code/selftest_w2.py  (all parts + merge; synthetic only).
- Review packet: REVIEW-PACKET-for-O3.md.
