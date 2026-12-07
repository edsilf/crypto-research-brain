# M-0034 Winter FFT phi-coherence

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **descriptive only**

## CFO's note

This was a planned test of a Winter-style FFT “phi-coherence” score — a measure of how neatly cycle peaks line up with the golden ratio. The idea is that more coherent cycles might forecast better. No results were computed under the original December 3 plan; the folder marks the test as deprioritized. Later cycle and harmonic pilots (M-0026 and M-0120) are the fuller related tests. This version itself hasn't been tested yet.

| Field | Detail |
|---|---|
| Also known as | phi-coherence-fft; Winter harmonic pilot |
| What it is | A Dec 3 pre-registered FFT phi-coherence test that was deprioritized and not run in that session. |
| Where the idea came from | D. Winter FFT / coherence idea. |
| Suggested by | Dec 3 research; later superseded in scope by WINTER-CYCLE |
| Pre-registered / locked | test_plan.md logged in PREREG-LOG at 22:07 MST, Dec 3, 2026 (sha e5301be8…) |
| Run dates | not run (DEPRIORITIZED.md: no results were computed under that plan) |
| PREREG file(s) | backtests/2026-12-03-phi-coherence-fft/test_plan.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not measured
- **In plain words:** No results were computed under the Dec 3 plan. The folder marks the test deprioritized. The Backup Researcher's separate Winter harmonic pilot (v1-v3) is catalogued as M-0120. WINTER-CYCLE is the later cycle test.
- **On disk now (backtests/2026-12-03-phi-coherence-fft):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-phi-coherence-fft/DEPRIORITIZED.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested); [M-0120](M-0120-backup-phi-winter-harmonic-pilot.md) Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) (tested)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0034.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0034.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 22:07 | PREREG-LOG row | `backtests/PREREG-LOG.md#L14` | D. Winter FFT phi-coherence (deprioritized, not run) (sha e5301be83af3) |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | mentions 3 line(s): L11, L120, L157; e.g. “- Round-1 designs reused or cited: 2026-12-03-phi-coherence-fft/test_plan.md (never run), 2026-12-03-fib-krake” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 1 line(s): L31; e.g. “/ phi-coherence-fft prereg (e5301be8) / never run (DEPRIORITIZED) / none. This one is clean /” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-fib-kraken-alt-swings/test_plan.md` | mentions 1 line(s): L65; e.g. “D. Winter FFT phi-coherence, and round-number / published-level bounce rates, are in the sibling folders regi” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-phi-coherence-fft/DEPRIORITIZED.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-phi-coherence-fft/fetch_data.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-phi-coherence-fft/run.sh` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-phi-coherence-fft/test_plan.md` | listed in the catalog (prereg_path) |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-W-winter-phi.md` | mentions 1 line(s): L5; e.g. “D. Winter's claim: when the two strongest cycles in a rolling spectrum of the price series stand in a golden-” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-phi-coherence-fft/data/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | mentions 1 line(s): L105; e.g. “/ phi-coherence-fft prereg / never run / none /” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-winter-cycle/PREREG.md` | mentions 1 line(s): L117; e.g. “/ Winter phi pilot (batch-04), phi-coherence-fft prereg / pilot viewed (BTC/ETH/SOL 2023-2026); prereg never r” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | mentions 1 line(s): L282; e.g. “### M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour)” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | mentions 1 line(s): L405; e.g. “### M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour)” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L5; e.g. “M-0011 (Trend-and-momentum, long and short), M-0012 (Cross-section momentum, weekly), M-0013 (S1 short-only), ” |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-WINTER.md` | mentions 1 line(s): L68; e.g. “### M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour)” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L28; e.g. “/ 18 / M-0120-T2 / M-0120 / Backup phi-Winter harmonic pilot (v1 daily, v2 p / tested / single cell (Researche” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L32; e.g. “- M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-WINTER.md` | mentions 1 line(s): L24; e.g. “### M-0120-T2 (parent M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L30; e.g. “/ 18 / M-0120-T2 / M-0120 / Backup phi-Winter harmonic pilot (v1 daily, v2 p / tested / single cell (Researche” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L34; e.g. “- M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-WINTER.md` | mentions 1 line(s): L27; e.g. “### M-0120-T2 (parent M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1304; e.g. “`2026-12-03-b07-15m-reversal`, `b07-_batch`, `b07-coinbase-premium`, `b07-ethbtc-rotation`, `b07-fear-greed`, ” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 3 line(s): L72, L592, L669; e.g. “/ M-0120 / Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) / tested; underpowered (n = 1” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L30; e.g. “/ 18 / M-0120-T2 / M-0120 / Backup phi-Winter harmonic pilot (v1 daily, v2 p / tested / single cell (Researche” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L34; e.g. “- M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-WINTER.md` | mentions 1 line(s): L27; e.g. “### M-0120-T2 (parent M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 2 line(s): L110, L187; e.g. “/ M-0034 / Winter FFT phi-coherence / descriptive only / descriptive-only entry: no locked rule set or code th” |

Trail size: 28 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: FINDINGS.md section ×1; Idea / reference note ×2; Overseer review / clearance ×1; PREREG / plan ×9; PREREG-LOG row ×1; Results ×1; Study file ×12; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
