# M-0152 CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Classic chart strategies** · Status: **queued**

## CFO's note

This runs the same seven chart strategies from the Owner's study batch on 20 coins and on 4-hour charts as well as daily ones, because Bitcoin and Ethereum alone don't give enough trades to judge them. It's kept separate from the original test, so it adds evidence without replacing or reshaping the original results.

| Field | Detail |
|---|---|
| Also known as | CB-23 widening; PREREG-CB23-WIDENING; 27-coin 4h widening; cb23w |
| What it is | The same seven rules as the CB-23 primaries (trendline break, regression channel, weekly-trend filter, Dow-style BTC confirmation applied as a BTC-X pair, volume-confirmed reversal, two Fibonacci retracements), run on the 20 eligible coins of the 27-coin round-2 universe at daily bars and at 4h bars (bar-count identity mapping). A separate extension file, never a replacement for a primary and never used to change a primary's verdict. |
| Where the idea came from | Overseer 3 design decision on CB-23 (2026-12-06): widening only as a separate reviewed extension counted in DSR; references/2026-12-06-ta-strategies-code-ready-rules.md and references/2026-12-06-method-variants-block2.md |
| Suggested by | Overseer 3 design decision, drafted by the Crypto Backtester 2026-12-06 |
| Pre-registered / locked | Dec 6, 2026 (CB-23 widening extension prereg logged 17:26 MST; not code-locked, no keys) |
| Run dates | not run |
| PREREG file(s) | backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-WIDENING.md; backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-3-o3-conditions-C-o1-to-C-o5.md; backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-4-binance-us-venue-row.md; backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-5-correct-note4-jurisdiction-group.md; backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-COMMON.md |

## Results at a glance

- **Status:** queued (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** Block A counts at or above 100 pooled in all 14 rule-by-bar legs; daily WT and VR only just (119, 111); holdout counts not measured
- **In plain words:** Queued, not run (prereg only; needs Overseer 3 review, hx_event.py, a cb23w code lock and two keys, and starts only after the CB-23 primaries are filed). Split 2024-01-01 UTC. Block A trade counts (counts only, no returns), pooled over 20 coins: daily TL 418, CH 964, WT 119, VR 111, FR-L0382 226, FR-GP 239, DOW-X 230; 4h TL 2,678, CH 5,740, WT 986, VR 919, FR-L0382 1,370, FR-GP 1,313, DOW-X 1,614. Without BTC and ETH the daily WT (79) and VR (75) fall under 100. 88 configs, Holm m 14, DSR N 6,465. Nothing measured on outcomes.
- **On disk now (backtests/2026-12-06-cb23-ta-fib/widening-feasibility):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** not in files (no results.md; nothing run on real prices)
- **Charts:** not in files
- **Related methods / re-tests:** [M-0125](M-0125-dow-theory-confirmation.md) Dow Theory confirmation (crypto analog) (queued); [M-0128](M-0128-trendline-bounce-and-break.md) Trendline bounce and break (queued); [M-0131](M-0131-trend-channels.md) Trend channels (queued); [M-0136](M-0136-reversal-days-and-selling-climaxes.md) Reversal days and selling climaxes (queued); [M-0139](M-0139-multi-timeframe-and-degrees-of-trend.md) Multi-timeframe and degrees of trend (queued); [M-0149](M-0149-fr-l0382-fibonacci-0-382-retracement-with-trend.md) FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock) (queued); [M-0150](M-0150-fr-gp-golden-pocket-0-618-0-65-after-a-6-impulse.md) FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist) (queued)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0152.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): queued: no locked result or finished code yet

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0152.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-ta-strategies-code-ready-rules.md` | listed in the catalog (research_path) |
| ~2026-12-06 16:19 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-COMMON.md` | listed in the catalog (prereg_path) |
| ~2026-12-06 16:22 | Review packet for Overseer 3 | `backtests/2026-12-06-cb23-ta-fib/REVIEW-PACKET-for-O3.md` | listed in the catalog (research_path); spec file |
| ~2026-12-06 17:17 | Study file | `backtests/2026-12-06-cb23-ta-fib/widening-feasibility/explore_split.py` |  |
| ~2026-12-06 17:17 | Study file | `backtests/2026-12-06-cb23-ta-fib/widening-feasibility/explore_universe.py` |  |
| ~2026-12-06 17:20 | Study file | `backtests/2026-12-06-cb23-ta-fib/widening-feasibility/WIDENING-counts.json` |  |
| ~2026-12-06 17:20 | Study file | `backtests/2026-12-06-cb23-ta-fib/widening-feasibility/widening_counts.py` |  |
| ~2026-12-06 17:23 | Study file | `backtests/2026-12-06-cb23-ta-fib/widening-feasibility/WIDENING-counts-split2024.json` | listed in the catalog (research_path) |
| ~2026-12-06 17:23 | Study file | `backtests/2026-12-06-cb23-ta-fib/widening-feasibility/widening_counts_v2_split2024.py` |  |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L370` | CB-23 widening feasibility script 1 of 4 (explore_universe.py, written 17:17 MST: per coin first and last bar dates, bar counts and placeholder counts from the manifest-p (sha ff69e566152a) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L371` | CB-23 widening feasibility script 2 of 4 (explore_split.py, written 17:17 MST: pooled 27-coin daily bar-count fractions before four candidate cut dates and the pooled-70% (sha defc354fc9c3) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L372` | CB-23 widening feasibility script 3 of 4 (widening_counts.py v1, last edited 17:20 MST: Block A trade COUNTS only for the 7 registered primaries on 27 coins at 1d and 4h, (sha 9a06efb4f546) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L373` | CB-23 widening feasibility output 4 of 4 (WIDENING-counts.json v1, counts only, cut 2025-04-05, superseded by the 2024-01-01 split per O3 C-o5; kept on record, not used) (sha e65ca50cac21) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L374` | CB-23 widening feasibility script v2 (widening_counts_v2_split2024.py: same counts-only logic as v1 row, split fixed at the 2024-01-01 UTC cut per O3 C-o5; coin eligibili (sha 792a9d7fe974) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L375` | CB-23 widening feasibility output v2 (WIDENING-counts-split2024.json: Block A trade counts for 7 rules on 27 listed coins at 1d and 4h, 20 eligible coins, split 2024-01-0 (sha e3ed3c73391c) |
| ~2026-12-06 17:24 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-3-o3-conditions-C-o1-to-C-o5.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 17:26 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-WIDENING.md` | listed in the catalog (prereg_path); spec file |
| 2026-12-06 17:26 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L377` | CB-23 widening extension prereg (WIDENING EXTENSION, separate from primaries; job name cb23w; 27 listed Coinbase coins from round 2 PREREG 2041b0eb, 20 eligible by a 300- (sha 6c4a2a92ea3e) |
| ~2026-12-06 17:29 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-4-binance-us-venue-row.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 17:29 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-5-correct-note4-jurisdiction-group.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (research_path) |

Trail size: 22 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Idea / reference note ×2; PREREG / plan ×2; PREREG-LOG row ×6; PREREG-LOG: PREREG ×1; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Study file ×9.

## Gaps

- No results file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
