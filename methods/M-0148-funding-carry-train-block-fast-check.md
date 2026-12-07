# M-0148 Funding-carry train-block fast-check (cross-check, not official)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Shorting, futures and bets** · Status: **descriptive only**

## CFO's note

This is a quick practice copy of the funding-rate study, run only on the training years so we could see early whether it was working. Funding-rate trading means holding a position that collects the small fee one side of a futures market pays the other. In this quick check every version had too few independent trades to judge, and plain buy-and-hold was far ahead over the same years. It only counts as a cross-check against the official run, and the short-selling parts aren't something the Owner can trade.

| Field | Detail |
|---|---|
| Also known as | FC-FASTCHECK; 2026-12-06-fc-fastcheck; FC cross-check |
| What it is | CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT. Every short-side figure is NOT EXECUTABLE BY the Owner. A key-less train-block-only copy of the locked shorts-futures FUNDING-CARRY run. It is not a one-file change: code/fc_pipeline.py was changed twice and code/fc_wide.py also differs (see the copy README for both official and copy sha256 values). Same seeds, n_trials 371, costs and gates. The key-less path is never used for holdout. Gate labels do not count. The official FC result remains 2026-12-05-shorts-futures-set (M-0079). |
| Where the idea came from | Lead Brain, Dec 6, 2026: leave the official locked FC train untouched and run a faster descriptive cross-check in its own folder, train only, labelled not official. |
| Suggested by | Lead Brain (CFO) for the Owner, Dec 6, 2026 |
| Pre-registered / locked | not a new PREREG; copy CODE-HASHES sha 2a04d2d2 after the second runtime fix; locked official CODE-HASHES remain d0a2d135; O3 review 1caaadb2 (ACCEPT AS CROSS-CHECK ONLY, conditions C1-C6) |
| Run dates | cross-check FC train finished 2026-12-06 16:54:37 MST (wrapper exit 16:54:55 MST); wall time of the successful 16:09 MST restart was 45 min 50 s; holdout not run and is refused |
| PREREG file(s) | backtests/2026-12-06-fc-fastcheck/README.md; backtests/2026-12-06-fc-fastcheck/prereg/PREREG-FUNDING-CARRY.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT. All 21 variants N_eff(cluster) < 100. Short-side figures: NOT EXECUTABLE BY the Owner.
- **In plain words:** CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT. Every short-side figure is NOT EXECUTABLE BY the Owner. Train-block results are in results-crosscheck-train.md. All 21 variants read INSUFFICIENT SAMPLE (N_eff(cluster) < 100); TOP25-BN returns and Sharpe are to be read with N_eff (cluster) 1, 2 or 3 beside them (FC-SIGN|TOP25-BN 797 trades, +7.64%, Sharpe 1.57, N_eff 1; FC-BE30|TOP25-BN 237 trades, +21.57%, Sharpe 5.30, N_eff 2; FC-BE15|TOP25-BN 190 trades, +19.38%, Sharpe 5.07, N_eff 3). report/compare_to_official.py will run once the official 2026-12-05-shorts-futures-set/results/FC/results-train.json exists (not run now; that file does not exist yet). Any difference voids this copy as a cross-check, and the official file governs. Holdout not measured.
- **On disk now (backtests/2026-12-06-fc-fastcheck):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-06-fc-fastcheck/results-crosscheck-train.md; backtests/2026-12-06-fc-fastcheck/results-crosscheck-train.json; backtests/2026-12-06-fc-fastcheck/results-crosscheck-whatif.md; backtests/2026-12-06-fc-fastcheck/README.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0079](M-0079-funding-carry.md) Funding carry (queued)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0148.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0148.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` |  |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md` |  |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` |  |
| ~2026-12-05 00:29 | Code lock / hashes | `backtests/2026-12-06-fc-fastcheck/MANIFEST.sha256.copy` |  |
| ~2026-12-05 00:29 | Study folder (grouped) | `backtests/2026-12-06-fc-fastcheck/data/` | 1957 files (code, logs, data, results csv, charts) |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-06-fc-fastcheck/prereg/PREREG-FUNDING-CARRY.md` | listed in the catalog (prereg_path) |
| ~2026-12-05 13:07 | Code lock / hashes | `backtests/2026-12-06-fc-fastcheck/MANIFEST-binance.sha256.copy` |  |
| ~2026-12-05 13:07 | Study folder (grouped) | `backtests/2026-12-06-fc-fastcheck/data-binance/` | 59949 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:49 | Code lock / hashes | `backtests/2026-12-06-fc-fastcheck/prereg/CODE-HASHES.locked-d0a2d135.sha256` |  |
| ~2026-12-06 15:14 | Study folder (grouped) | `backtests/2026-12-06-fc-fastcheck/code/` | 50 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:14 | Study file | `backtests/2026-12-06-fc-fastcheck/report/guardcheck.py` |  |
| ~2026-12-06 15:15 | Study file | `backtests/2026-12-06-fc-fastcheck/report/compare_to_official.py` |  |
| ~2026-12-06 15:15 | Study file | `backtests/2026-12-06-fc-fastcheck/report/make_crosscheck_report.py` |  |
| ~2026-12-06 15:15 | Study file | `backtests/2026-12-06-fc-fastcheck/report/make_report_locked_copy.py` |  |
| ~2026-12-06 16:08 | Code lock / hashes | `backtests/2026-12-06-fc-fastcheck/prereg/CODE-HASHES.sha256` |  |
| ~2026-12-06 16:11 | Study file | `backtests/2026-12-06-fc-fastcheck/report/whatif_train.py` |  |
| ~2026-12-06 16:54 | Results | `backtests/2026-12-06-fc-fastcheck/results-crosscheck-train.json` | listed in the catalog (results_path) |
| ~2026-12-06 16:54 | Study folder (grouped) | `backtests/2026-12-06-fc-fastcheck/results/` | 47 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:58 | Results | `backtests/2026-12-06-fc-fastcheck/results-crosscheck-whatif.json` |  |
| ~2026-12-06 16:59 | Results | `backtests/2026-12-06-fc-fastcheck/results-crosscheck-whatif.md` | listed in the catalog (results_path) |
| 2026-12-06 17:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L368` | fc-fastcheck O3 REVIEW, NOT a key (copy CODE-HASHES 2a04d2d2 vs locked d0a2d135; verdict ACCEPT AS CROSS-CHECK ONLY, not evidence; REJECT for paper and live, NOT EXECUTAB (sha 1caaadb2025a) |
| ~2026-12-06 17:25 | Study folder (grouped) | `backtests/2026-12-06-fc-fastcheck/logs/` | 20 files (code, logs, data, results csv, charts) |
| ~2026-12-06 17:26 | README | `backtests/2026-12-06-fc-fastcheck/README.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); spec file |
| ~2026-12-06 17:26 | Results | `backtests/2026-12-06-fc-fastcheck/results-crosscheck-train.md` | listed in the catalog (results_path) |
| 2026-12-06 17:28 | PREREG-LOG row | `backtests/PREREG-LOG.md#L382` | fc-fastcheck copy, report only: key-less train-block cross-check on Lead Brain's instruction, not a run under the official keys (copy CODE-HASHES 2a04d2d2b695c6d31772be709b9f (sha 2a04d2d2b695) |

Trail size: 25 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Code lock / hashes ×4; PREREG / plan ×1; PREREG-LOG row ×2; README ×1; Results ×4; Study file ×5; Study folder (grouped) ×5.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
