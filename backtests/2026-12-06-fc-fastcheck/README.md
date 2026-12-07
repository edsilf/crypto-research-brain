# CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT

Every figure in this file is labelled **CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT**. Every short-side figure in this file (funding-carry is a perp short plus a spot hedge) is also labelled **NOT EXECUTABLE BY the Owner**. This copy is not the official FC result. No gate verdicts count.

Folder: backtests/2026-12-06-fc-fastcheck/ (created 2026-12-06 15:13 MST on Lead Brain's instruction for the Owner: FC train results sooner, official run untouched).

## Files that differ from the official locked set (CODE-HASHES d0a2d135)

The copy is not a one-file change. `code/fc_pipeline.py` was changed twice. `code/fc_wide.py` also differs. Full sha256 values:

| file | official (locked d0a2d135 list) | this copy |
|---|---|---|
| code/fc_pipeline.py | 0d1196b8ff43a3bf41ca0c6ef9b59b63b61b4f306bc557b30aec03f9cb72b3f6 | first change (running-sum `mtm_daily`, also the drafted fix at 2026-12-05-shorts-futures-set/report/fc-runtime-fix/fc_pipeline_fixed.py): 6c1fa26d7853d5eb391501c2c195c5892553e9fd7b47d5ae1b5b64976909236d; second change (current file: running-sum plus `mtm_daily_rows`): 52e02575c7c0f7d4970be1fec2538caf8625722666a6cfba723931b0021f7e41 |
| code/fc_wide.py | 4c6e66a68ac01778c0e7f5e62154486b2f01e540d4bac82fa87302cb7d400650 | 818c249e8efd0cd1cf8544aaf71e6af23251973339a24b1718ce2431f28a2d34 (member_days cache and a call to `mtm_daily_rows`) |
| code/run_fc_crosscheck.py | not in the official set | 01740c8b2bb11b55d14a1556a4afc5ceaa057adb1680fb12b8d47989308de7a2 (added wrapper) |

Two files are on the official hash list and are not on this copy's list: `selftest/selftest-results.json` (official sha256 eb077673badd6554c59ae2d19ac26a743c7323a7ec4a8205267d09e87dbacaed) and `prereg/lock_fc_amend.sh` (official sha256 dfd6a3e35c6e14441e8b1b220c76263288fc4235410fe2331fac0a1c33942220). Every other file on the official 49-file list is byte-identical in this copy (checked against prereg/CODE-HASHES.locked-d0a2d135.sha256). This copy's own list is prereg/CODE-HASHES.sha256, sha256 2a04d2d2b695c6d31772be709b9feebd967aed88442fdee94cdfc144711a6d74.

The two runtime changes in `fc_pipeline.py` and `fc_wide.py` were written as equivalent (same terms, same order). Synthetic checks: 120/120 cases `np.array_equal` for the running-sum walk (report/fc-runtime-fix; locked 149.43 s vs fixed 1.57 s); 600/600 `mtm_daily_rows` and 1856/1856 `member_days` cache (report/equiv2). Those synthetic counts are not an FC result. CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT.

## What this is
- A key-less, train-block-only copy of the locked shorts-futures FUNDING-CARRY run, made so results could be seen sooner while the official locked run (CODE-HASHES d0a2d135, keys untouched) kept going.
- Same seeds (SEED0 26261205), B_CTRL 1000, n_trials 371, costs, variants (21), gates, Holm m 21.
- Data: read-only symlinks `data -> locked set data`, `data-binance -> locked set data-binance`. Manifests verified before the run: data/MANIFEST.sha256 b6c3b733, data-binance/MANIFEST-binance.sha256 fac89034, plus the driver's file-by-file verification and the round-2 snapshot manifest.

## The key-less path is never used for holdout
The wrapper flag `--crosscheck-no-keys` replaces the PREREG-LOG key check with file, data and manifest verification, forces train only, and stamps outputs "CROSS-CHECK, NOT OFFICIAL". **The key-less copy path is never used for holdout**, and it is not used for any result that goes to findings. The driver REFUSES any stage except train (logs/driver-refuse-holdout.log). Running a holdout here would show Block B outcomes before the official holdout. The official clearance keys (O3 review eed0a9f8482a1d42 and Lead Brain's 14:03 row) belong to the locked folder and are not used here.

## Compare to the official train (not run yet)
`report/compare_to_official.py` will run once the official file `2026-12-05-shorts-futures-set/results/FC/results-train.json` exists. It is not run now; that file does not exist yet. Any difference from the official train file voids this copy as a cross-check, and the official file governs.

## Other files
- prereg/CODE-HASHES.sha256 (this copy's list) and prereg/CODE-HASHES.locked-d0a2d135.sha256 (the locked list, for reference)
- logs/run_crosscheck.sh (detached, nice 19, 2 workers), logs/progress.log, logs/run-FC-train-crosscheck.log
- logs/guardcheck-before.txt / guardcheck-after.txt: locked guard lib vs the live PREREG-LOG; SA and FC must read two valid keys
- results-crosscheck-train.json / .md (every figure: CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT; short-side figures: NOT EXECUTABLE BY the Owner); report/make_crosscheck_report.py; report/compare_to_official.py (see above; do not run until the official train file exists)
- ops/pretrain_clean.py was run on this folder first (logs/pretrain_clean.txt).

## Second runtime fix (applied to this copy only)
The 15:15 MST train run was stopped at 16:08–16:10 MST (process group 1275511 only; official locked PIDs were not signalled) after py-spy showed TOP25-BN controls spending 41-62% of samples in `member_days`/`month_start` and 32-49% in five separate `mtm_daily` walks. The second change is the current `fc_pipeline.py` and `fc_wide.py` hashes in the table above. Official PIDs were not signalled.
