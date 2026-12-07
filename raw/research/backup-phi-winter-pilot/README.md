# backup-phi-winter-pilot
Pilot test of D. Winter / FractalWave harmonic-coherence rule on Coinbase BTC/ETH/SOL daily. Write-up: ../2026-12-03-backup-phi-winter-harmonic-pilot-test.md
- PREREG.md: frozen design + Deviation 1
- pilot.py -> results.json, run.log, trades_*.csv (main rule)
- phi_v2.py -> results_phi_v2.json, run_phi_v2.log (phi-ratio filter, non-adjacent interpolated peaks)
- Data: ../batch-04-phi-test/data/*_1d.csv (Coinbase Exchange public candles, downloaded by batch 04; read-only)
Rerun: python3 pilot.py && python3 phi_v2.py (numpy, pandas)

## Revision 2026-12-03
- verify_v1_2026-12-03.log: my own re-check of the v1 numbers.
- AMENDMENT-2026-12-03-v1-prereg-record.md: v1 prereg timeline and corrections. PREREG.md is unedited; it was hashed retroactively.
- PREREG_v2_2026-12-03.md: frozen, never run, superseded.
- PREREG_v3_2026-12-03.md, plus AMENDMENT-2026-12-03-v3-a1.md and -a2.md.
- v3.py -> v3_out/results_TRAIN.json, v3_out/results_FINAL.json, surrogates_partial.json. Logs: v3_out_train.log, v3_out_final.log.
- prereg_hashes.log: every hash and its timestamp.
- Rerun: python3 v3.py TRAIN; python3 v3.py FINAL (about 8 min).

## Descriptive add-on (2026-12-03 ~22:51 MST; not a test)
- v3_desc.py: re-derives the v3 holdout trades by exec'ing v3.py's function code unchanged. It checks that the 8 FINAL cells reproduce exactly, then reports worst trades, max loss, B sizes at 0.5% risk, and the long-short version of A.
- v3_desc_out/results_DESC.json and trades_DESC.csv: hashes are in prereg_hashes.log.
- v3_pre_desc_copy_2026-12-03.py: a copy of v3.py taken before this work (same hash, f8709d8a…). v3.py itself is unchanged.
