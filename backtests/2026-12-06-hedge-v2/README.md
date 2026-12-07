# HEDGE v2 study folder (backtests/2026-12-06-hedge-v2/)
BACKTEST ONLY. NOT EXECUTABLE BY the Owner, research only. Nothing here trades, moves funds, posts or opens an account.
Status 2026-12-06 17:45 MST: prereg R1 (817eafc6135d) and R2 venue wording (8bea19f937fb) filed; code written and self-tested 40/40 (selftest/selftest-result.json); CODE-HASHES.sha256 sha256 083478a375fa4298524fd4d3a668e1f59c333bdab8e1136825d0e4524c72aab4 (34 files, chmod 444). A CODE LOCK row is filed on backtests/PREREG-LOG.md. No keys, nothing run on real prices, no results.md, no train or holdout.

- PREREG-HEDGE-V2-R1.md / PREREG-HEDGE-V2-R2-VENUE.md: fixes for O3 HV1-HV4 and conditions 1-7 (base text: shorts-futures set prereg/hedge-v2/PREREG-HEDGE-V2.md, prefix 95379f7bbae11314). Both 444.
- code/: copies (not moved) of the shorts-futures set modules the regime and data loaders need (sf_*.py, sa_*.py, synth_sf.py, dsr_log_scan.py, r2/, fm/, lb/) plus new hv2_engine.py, hv2_pipeline.py, hv2_guard.py, hv2_run.py, hv2_report.py, selftest_hv2.py. Note sf_params.N_TRIALS_CUM (371) is a copied constant that HEDGE v2 never uses: hv2_pipeline.dsr_n() reads the log at launch (floor 3474).
- data -> ../2026-12-05-shorts-futures-set/data and raw -> .../raw (read-only symlinks; the driver re-verifies data/MANIFEST.sha256). data-meta/venues.json = venue fee file.
- run.sh selftest | train <review prefix> | holdout <review prefix>; every mode first runs ops/pretrain_clean.py.
- CODE-HASHES.sha256 is written (34 python files under code/, chmod 444). hv2_run.py still refuses train/holdout until two distinct CLEARED keys follow the CODE LOCK row.
- After the one holdout: python3 code/hv2_report.py writes results.md.

## Flags recorded at the CODE LOCK (also in the lock row's note column)
- R1 header says written 17:27-17:50 and R2 says 17:30-17:35; the filing rows are 17:28 and 17:29 MST. The files are hashed and were not edited.
- A no-gap stop loses 0.5013% of equity (the sizing N = 0.5% x E / (s + perp RT) ignores that the closing notional grows by (1 + s)); margin opening and rollover fees take that to about 0.512%. Self-test S3 asserts the 0.5013% figure and reports the margin-fee excess. The report carries two counters, losses above 0.5% and above 0.55%.
- The 2% daily book stop counts the unhedged spot sleeve, as the base text reads literally, so it can close and block hedges on a crash day. Overseer 3 should confirm this reading at the post-lock review.
- The DSR scanner reads 6465 from a later log row at lock time (CB-23 widening extension prereg, 17:26 MST). Launch N is raise-only from a floor of 3474, so it will start at least at 6465.

## pretrain_clean
HEDGE-V2 does not import anything from backtests/_harness, so run.sh does not pass `--include-harness`. A dry run of `python3 ops/pretrain_clean.py 2026-12-06-hedge-v2 --dry-run` still exits 0 after the 17:42 MST update of that script (sha256 40a384d597bae611bfdbc1589bad2af0646d571178df338a49d4f20526bc82e8). This study never cited the earlier sha 78294689.
