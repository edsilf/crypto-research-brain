# M-0151 Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **queued**

## CFO's note

This isn't a new strategy. It takes strategies we've already tested and tries the same rules with different timing, such as checking weekly instead of daily, or buying at the next open instead of the close. Each version will be reported as one line saying whether the timing change made the original better or worse per $1,000 after fees.

| Field | Detail |
|---|---|
| Also known as | T-variants; M-xxxx-T1; M-xxxx-T2; timing variants; PREREG-TV |
| What it is | For each finished buy/sell parent that the Researcher's trimmed list covers, test the one default timing cell (Researcher label kept exactly, for example M-0012-T4) against the parent, per $1,000 after fees. 26 timing cells (Holm m 23; three DATA-UNAVAILABLE and left out of Holm: M-0024-T1, M-0082-T1, M-0085-T2) plus 4 TA paper cells (DMA-D, RSI-D, MACD-D, DON-W; Holm m 4, queued only if the Owner wants them). Short-side cells labelled NOT EXECUTABLE BY the Owner. |
| Where the idea came from | the Owner's rule b (2026-12-06, via Brain Architect 4:15 PM): timing variants for buy/sell strategies only; cell list and defaults from references/2026-12-06-variants-o3-fixes-da2a346d.md |
| Suggested by | the Owner via Brain Architect and Lead Brain (timing-variants rule); Crypto Researcher trimmed list 2026-12-06 |
| Pre-registered / locked | Dec 6, 2026 (timing-variant preregs logged 18:44 MST; not code-locked, no keys) |
| Run dates | not run |
| PREREG file(s) | backtests/2026-12-06-timing-variants/prereg/PREREG-TV-COMMON.md; backtests/2026-12-06-timing-variants/prereg/PREREG-TV-S1S2.md; backtests/2026-12-06-timing-variants/prereg/PREREG-TV-WINTER.md; backtests/2026-12-06-timing-variants/prereg/PREREG-TV-FIB.md; backtests/2026-12-06-timing-variants/prereg/PREREG-TV-PULSE.md; backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md; backtests/2026-12-06-timing-variants/prereg/PREREG-TV-OTHER.md; backtests/2026-12-06-timing-variants/prereg/PREREG-TV-TAPAPER.md; backtests/2026-12-06-timing-variants/prereg/SHA256SUMS.txt; backtests/2026-12-06-timing-variants/prereg/DEFINITIONS-T1-T2.md; backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md |

## Results at a glance

- **Status:** queued (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not measured
- **In plain words:** Prereg filed 2026-12-06 18:44 MST, not code-locked, not run, no keys. 26 timing cells (Holm m 23; DATA-UNAVAILABLE: M-0024-T1, M-0082-T1, M-0085-T2) plus 4 TA paper cells (m 4, queued only if the Owner wants them). DSR N_CUM = max(6465, log max at launch) + own configs, raise-only. Nothing measured.
- **On disk now (backtests/2026-12-06-timing-variants):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** not in files (no results.md; nothing run on real prices)
- **Charts:** not in files
- **Related methods / re-tests:** [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested); [M-0012](M-0012-cross-section-momentum-weekly.md) Cross-section momentum, weekly (tested); [M-0017](M-0017-s2-ranked-every-other-sunday.md) S2, ranked every other Sunday (tested); [M-0035](M-0035-61-8-retracement-bounce-4-hour.md) 61.8% retracement bounce, 4-hour (tested); [M-0040](M-0040-volume-and-range-burst-4-hour.md) Volume-and-range burst, 4-hour (tested)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0151.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): queued: no locked result or finished code yet

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0151.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-timing-variants/code-bak-20261206-1745/` | 2 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/` | 11 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/` | 15 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/` | 15 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 66 line(s): L1, L5, L7, L9, L95, L96 (+60 more); e.g. “# Timing variants for the tested methods in blocks 1 to 3: source-backed timing versions of the same rules” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path); mentions 55 line(s): L105, L109, L110, L111, L113, L114 (+49 more); e.g. “**All 22 CLAIM/SIM T-labels** (nothing measured to build on; this is O3's 22, including M-0086-T2 whose tag is” |
| ~2026-12-06 17:22 | Study folder (grouped) | `backtests/2026-12-06-timing-variants/data-source/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-06 17:43 | Study folder (grouped) | `backtests/2026-12-06-timing-variants/code/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CB23-INTERACTION-NOTES.md` | spec file |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/DEFINITIONS-T1-T2.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | spec file |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/FORMAT-COMPARISON-LINES.md` | spec file |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-COMMON.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-FIB.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-OTHER.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-PULSE.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-S1S2.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-TAPAPER.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-WINTER.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:42 | README | `backtests/2026-12-06-timing-variants/prereg/README.md` | spec file |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/SHA256SUMS.txt` | listed in the catalog (prereg_path); spec file |
| 2026-12-06 18:44 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L402` | timing-variants PREREG TV-COMMON (26 Researcher cells, one per parent, labels kept exactly; Holm m 23; three DATA-UNAVAILABLE left out of Holm: M-0024-T1, M-0082-T1, M-00 (sha b5881ab638da) |
| 2026-12-06 18:44 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L403` | timing-variants PREREG TV-S1S2 (M-0011-T1, M-0012-T4, M-0013-T1, M-0015-T1, M-0017-T1; Researcher labels kept; M-0011-T1 and M-0015-T1 short legs and M-0013-T1 short-only (sha d89a3a137d42) |
| 2026-12-06 18:44 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L404` | timing-variants PREREG TV-WINTER (M-0020-T1, M-0024-T1, M-0025-T1, M-0120-T2; Researcher labels kept; M-0024-T1 DATA-UNAVAILABLE, 15-minute bars, left out of Holm m; comm (sha 079edfb56f7c) |
| 2026-12-06 18:44 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L405` | timing-variants PREREG TV-FIB (M-0035-T1, M-0036-T1, M-0039-T1; Researcher labels kept; common rules in PREREG-TV-COMMON b5881ab638da; BACKTEST ONLY, NOT RUN, no CODE LOC (sha f7a2c0664245) |
| 2026-12-06 18:44 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L406` | timing-variants PREREG TV-PULSE (M-0040-T2, M-0041-T3, M-0044-T1, M-0045-T3; Researcher labels kept; common rules in PREREG-TV-COMMON b5881ab638da; BACKTEST ONLY, NOT RUN (sha 7bd9c740dbf0) |
| 2026-12-06 18:44 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L407` | timing-variants PREREG TV-EVENT (M-0084-T3, M-0085-T2, M-0089-T2, M-0092-T7, M-0095-T1, M-0096-T2, M-0098-T2, M-0099-T1; Researcher labels kept; M-0085-T2 DATA-UNAVAILABL (sha 844cd507878e) |
| 2026-12-06 18:44 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L408` | timing-variants PREREG TV-OTHER (M-0078-T3, M-0082-T1; Researcher labels kept; M-0078-T3 labelled NOT EXECUTABLE BY the Owner; M-0082-T1 DATA-UNAVAILABLE, 15-minute bars, left  (sha 9ec355337655) |
| 2026-12-06 18:44 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L409` | timing-variants PREREG TV-TAPAPER (DMA-D, RSI-D, MACD-D, DON-W; no finished parent; Holm m 4 if run, queued only if the Owner wants them; common rules in PREREG-TV-COMMON b5881 (sha ec0aa53e4849) |
| 2026-12-06 18:44 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L410` | timing-variants PREREG SHA256SUMS (hashes of the 14 package markdown files: COMMON and the seven family files, plus DEFINITIONS-T1-T2, CELL-TO-PARENT-MAP, ELIGIBLE-PARENT (sha cbfcb095f266) |

Trail size: 32 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Idea / reference note ×2; PREREG / plan ×8; PREREG-LOG: PREREG ×9; README ×1; Study file ×6; Study folder (grouped) ×6.

## Gaps

- No results file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
