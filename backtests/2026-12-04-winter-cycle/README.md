# 2026-12-04 winter-cycle (BACKTEST ONLY, NOT RUN, NOT LOCKED)
D. Winter's own FFT cycle rules (WINTER-CYCLE, 6 variants) and Winter cycle-length exits on the phi-design entries (CX, 7 variants). Spec: PREREG.md.
- Status 2026-12-04 22:50 MST: DRAFT. Lock blocked: references/SOURCES.md has no entry naming WINTER-CYCLE / CX (Brain Architect owns SOURCES.md). Self-test 120/120 on synthetic data (selftest/selftest-results.json; notes in selftest/selftest-notes.md).
- Data: the LOCKED round-2 ten-year Coinbase snapshot (backtests/round2-2026-12/data-snapshot-10y, from raw/history10y), read in place; Kraken spread proxy from its aux/. No Binance data. Binance.US fee row read at run time from BINANCEUS-FEES.md (sensitivity only).
- Lock: prereg/lock_wc.sh (after the SOURCES entry exists and PREREG sec 0b is filled). Run (after two CLEARED rows): nice -n 19 python3 code/run_wc.py train --review <hex8+>, then holdout once, then final.
- Rerun self-test: nice -n 19 python3 code/selftest_wc.py <part>; merge.
