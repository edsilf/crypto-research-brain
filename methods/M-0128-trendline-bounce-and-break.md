# M-0128 Trendline bounce and break

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Classic chart strategies** · Status: **queued**

## CFO's note

This method draws a line under a series of rising lows, or over a series of falling highs, and watches what happens when the price comes back to that line or closes through it. Two touches are treated as a draft line; a third touch is the usual confirmation. The idea is that those lines mark where buyers or sellers have repeatedly stepped in. It hasn't been tested yet as a drawn-line rule in our catalog; a different trend-following system we did test (M-0011) lost money after fees. A public bitcoin test by someone else reported a strong recent window and a weaker full-period window and looked sensitive to settings; that is not our test.

| Field | Detail |
|---|---|
| Also known as | trendline break; trendline bounce; third-touch trendline |
| What it is | A line under rising lows or over falling highs. Two points are tentative; a third touch is the usual confirmation. Later dips to the line, or a close through it, are the usual decision points. |
| Where the idea came from | StockCharts ChartSchool, Investopedia trendline pages, and Binance Academy trend-line lesson. |
| Suggested by | the Owner study assignment, researched by Lead Brain from free public sources, 2026-12-06 |
| Pre-registered / locked | Dec 6, 2026 (CB-23 PREREG logged 16:1x MST; not code-locked) |
| Run dates | not run |
| PREREG file(s) | backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-TL.md; backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-COMMON.md |

## Results at a glance

- **Status:** queued (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** UNDERPOWERED at Block A (76 trades < 100)
- **In plain words:** Queued, not run (CB-23 preregs only; needs the event-harness extension, a code lock and two keys). Primary TL-BREAK: close above a 2-point falling line (fractal k 5, log scale), stop under the last swing low, exit on a close under the swing-low line or 60 days; 1,479 grid configs incl. 3-touch and bounce arms. Block A trade count (counts only, no returns): 76 pooled (40 BTC, 36 ETH); under the 100-trade bar, so the registered test is expected to read INSUFFICIENT SAMPLE. Earlier note: Not run as a drawn-trendline rule. M-0011 (trend-and-momentum) is a different system and has not worked so far after fees. A public Godric bitcoin test of a falling-trendline breakout reported a strong recent window and a weaker full-period window, and looked sensitive to the swing setting; that is not our test.
- **On disk now (backtests/2026-12-06-cb23-ta-fib):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** references/2026-12-06-technical-analysis-strategies.md; references/SOURCES.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested); [M-0092](M-0092-quiet-vol-4h-breakout.md) Quiet-vol 4h breakout (tested); [M-0131](M-0131-trend-channels.md) Trend channels (queued); [M-0141](M-0141-logarithmic-scale-trendlines.md) Logarithmic-scale trendlines (descriptive only)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0128.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): queued: no locked result or finished code yet

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0128.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-06 | Idea / reference note | `references/2026-12-06-ta-strategies-code-ready-rules.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (results_path); listed in the catalog (research_path); spec file; mentions 10 line(s): L22, L23, L83, L89, L125, L223 (+4 more); e.g. “/ Trendline bounce and break / A line under rising lows (or over falling highs); dips to the line, or a close ” |
| ~2026-12-06 16:19 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-COMMON.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 16:19 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CH.md` |  |
| ~2026-12-06 16:19 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-TL.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-06 16:20 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-DOW.md` |  |
| ~2026-12-06 16:20 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-FIB.md` |  |
| ~2026-12-06 16:20 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-VR.md` |  |
| ~2026-12-06 16:20 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-WT.md` |  |
| ~2026-12-06 16:21 | Appendix A (counts) | `backtests/2026-12-06-cb23-ta-fib/APPENDIX-A-counts.json` | listed in the catalog (research_path) |
| ~2026-12-06 16:21 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/log_row.py` |  |
| 2026-12-06 16:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L331` | cb23 PREREG CB23-COMMON (five chart-strategy sets TL CH WT DOW VR plus two Fibonacci variants FR-L0382 and FR-GP; BTC and ETH daily, Coinbase snapshot; 70/30 split 2024-0 (sha d9710fe8afda) |
| 2026-12-06 16:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L332` | cb23 PREREG TL (A1 M-0128 trendline break and bounce; primary 2-point falling line k 5 log, structure stop, low-line exit; grid 1479; common rules PREREG-CB23-COMMON d971 (sha df5f67866b5c) |
| 2026-12-06 16:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L333` | cb23 PREREG CH (A2 M-0131 regression channel break and bounce; primary N 20 k 2.0 log break, middle-line exit; grid 272; CH-PAR not registered; common rules PREREG-CB23-C (sha 9d2ddd5c7615) |
| 2026-12-06 16:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L334` | cb23 PREREG WT (A3 M-0139 weekly-trend filter on the TL and CH primaries; primary 20-week SMA state on TL; grid 90; M-0011 base not registered; common rules PREREG-CB23-C (sha 8fbf342be921) |
| 2026-12-06 16:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L335` | cb23 PREREG DOW (A4 M-0125 BTC and ETH Dow-style confirmation; primary closing fractal k 5, retrace 2 bars, no window, no stop, daily; grid 576; common rules PREREG-CB23- (sha 81e41bdef7a9) |
| 2026-12-06 16:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L336` | cb23 PREREG VR (A5 M-0136 volume-confirmed reversal days, Coinbase volume; primary 20-day low, top-third close, volume 2x, hold 5, signal-low stop; grid 481; common rules (sha fc01231742e3) |
| 2026-12-06 16:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L337` | cb23 PREREG FIB (FR-L0382 ByStock 0.382 and FR-GP golden pocket 0.618-0.65 on BTC and ETH daily, random-entry controls, differences from M-0035 to M-0037 tabled; grid 5;  (sha af5d85676aab) |
| 2026-12-06 16:21 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L338` | cb23 APPENDIX A: Block A trade counts only for the 2903 configs on BTC and ETH daily (no price outcome, return, win or statistic; Block B not read); power flags n under 1 (sha ee9e9679dce9) |
| ~2026-12-06 16:22 | Review packet for Overseer 3 | `backtests/2026-12-06-cb23-ta-fib/REVIEW-PACKET-for-O3.md` | listed in the catalog (research_path); spec file |
| ~2026-12-06 16:22 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-1-eth-start-date.md` |  |
| 2026-12-06 16:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L344` | cb23 NOTE 1 to CB23-COMMON and DOW: ETH daily series starts 2016-05-23 after its 3-day gap (text said 2016-05-21); no rule, grid, gate, window or split change (sha 71163e6c97d5) |
| 2026-12-06 16:22 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L347` | cb23 REVIEW PACKET for Overseer 3 (shas of 7 PREREG files, NOTE 1 and Appendix A; design; counts: six of seven primaries under 100 Block A trades, CH 190; 13 disclosed po (sha af39cee0cc87) |
| ~2026-12-06 16:26 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-2-fees-and-venue-table.md` |  |
| 2026-12-06 16:26 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L351` | cb23 NOTE 2 to the CB-23 results specs (all seven PREREG files): before-fee beside after-fee on every net figure, and a five-venue cost table on the same trade log (publi (sha 4713a8a56f46) |
| ~2026-12-06 16:28 | Review packet for Overseer 3 | `backtests/2026-12-06-cb23-ta-fib/REVIEW-PACKET-SUPPLEMENT-1.md` |  |
| 2026-12-06 16:28 | PREREG-LOG row | `backtests/PREREG-LOG.md#L353` | cb23 REVIEW PACKET supplement 1 for Overseer 3 (NOTE 2 before and after fees plus venue table; catalog entries queued incl. new M-0149 and M-0150; pycache removed, run wr (sha e31d69290087) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L370` | CB-23 widening feasibility script 1 of 4 (explore_universe.py, written 17:17 MST: per coin first and last bar dates, bar counts and placeholder counts from the manifest-p (sha ff69e566152a) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L371` | CB-23 widening feasibility script 2 of 4 (explore_split.py, written 17:17 MST: pooled 27-coin daily bar-count fractions before four candidate cut dates and the pooled-70% (sha defc354fc9c3) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L372` | CB-23 widening feasibility script 3 of 4 (widening_counts.py v1, last edited 17:20 MST: Block A trade COUNTS only for the 7 registered primaries on 27 coins at 1d and 4h, (sha 9a06efb4f546) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L373` | CB-23 widening feasibility output 4 of 4 (WIDENING-counts.json v1, counts only, cut 2025-04-05, superseded by the 2024-01-01 split per O3 C-o5; kept on record, not used) (sha e65ca50cac21) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L374` | CB-23 widening feasibility script v2 (widening_counts_v2_split2024.py: same counts-only logic as v1 row, split fixed at the 2024-01-01 UTC cut per O3 C-o5; coin eligibili (sha 792a9d7fe974) |
| 2026-12-06 17:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L375` | CB-23 widening feasibility output v2 (WIDENING-counts-split2024.json: Block A trade counts for 7 rules on 27 listed coins at 1d and 4h, 20 eligible coins, split 2024-01-0 (sha e3ed3c73391c) |
| ~2026-12-06 17:24 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-3-o3-conditions-C-o1-to-C-o5.md` |  |
| 2026-12-06 17:25 | PREREG-LOG row | `backtests/PREREG-LOG.md#L376` | cb23 NOTE 3 to CB23-COMMON and the six rule files: Overseer 3 conditions C-o1 to C-o5 (2.5 y what-if window Jun 6 2024; Binance.US full descriptive venue row; hx_event co (sha b05cd4eb5cdc) |
| ~2026-12-06 17:26 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-WIDENING.md` |  |
| 2026-12-06 17:26 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L377` | CB-23 widening extension prereg (WIDENING EXTENSION, separate from primaries; job name cb23w; 27 listed Coinbase coins from round 2 PREREG 2041b0eb, 20 eligible by a 300- (sha 6c4a2a92ea3e) |
| ~2026-12-06 17:29 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-4-binance-us-venue-row.md` |  |
| ~2026-12-06 17:29 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-5-correct-note4-jurisdiction-group.md` |  |
| 2026-12-06 17:29 | PREREG-LOG row | `backtests/PREREG-LOG.md#L384` | cb23 NOTE 4 to NOTE 3 C-o2 and the widening extension: The Owner's 5:26 PM MST venue update; Binance.US gets a full fee and net row labelled status per owner, ranke (sha c1eece115e69) |
| 2026-12-06 17:29 | PREREG-LOG row | `backtests/PREREG-LOG.md#L385` | cb23 NOTE 5: wording correction to cb23 NOTE 4 point 2 (jurisdiction group membership follows the NOTE 2 status column as filed: Kraken Pro, Gemini, OKX US and Binance.US firs (sha 3e89a519316b) |
| ~2026-12-06 17:51 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-6-event-extension-implementation.md` |  |
| ~2026-12-06 17:52 | Study file | `backtests/2026-12-06-cb23-ta-fib/DATA-SOURCE.md` |  |
| ~2026-12-06 17:52 | Study folder (grouped) | `backtests/2026-12-06-cb23-ta-fib/code/` | 20 files (code, logs, data, results csv, charts) |
| 2026-12-06 17:52 | PREREG-LOG row | `backtests/PREREG-LOG.md#L390` | cb23 NOTE 6 to CB23-COMMON: implementation notes for the event extension and the primaries driver (hx_event placed in the study code folder, B2 = B4 = 2000 with Holm m =  (sha c49dcbafcc1a) |
| ~2026-12-06 17:58 | Study folder (grouped) | `backtests/2026-12-06-cb23-ta-fib/tests/` | 6 files (code, logs, data, results csv, charts) |
| 2026-12-06 17:58 | PREREG-LOG row | `backtests/PREREG-LOG.md#L391` | cb23 extension controls: planted AR(1) drift strength frozen at s_mu 0.018 (calibrated on synthetic seeds 100001 to 100020, ladder 0.006 0.008 0.011 0.014 0.018, bar 18 o (sha cf348db100f0) |
| ~2026-12-06 18:39 | Study file | `backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-6-jurisdiction-venue-list.md` |  |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (results_path); listed in the catalog (research_path); mentions 5 line(s): L371, L372, L380, L452, L654; e.g. “### Trendline bounce and break (M-0128)” |
| 2026-12-06 18:40 | PREREG-LOG row | `backtests/PREREG-LOG.md#L401` | cb23 NOTE 6-jurisdiction-venue-list (supersedes NOTE 5 grouping only): Lead Brain one jurisdiction venue list (Dec 6, 2026 6:35 PM); confirmed Kraken Pro, Coinbase Advanced, Gemini, Fi (sha a330637a5a5d) |
| ~2026-12-06 18:46 | Study folder (grouped) | `backtests/2026-12-06-cb23-ta-fib/controls-event/` | 19 files (code, logs, data, results csv, charts) |

Trail size: 52 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Appendix A (counts) ×1; Idea / reference note ×3; PREREG / plan ×8; PREREG-LOG row ×14; PREREG-LOG: Appendix A ×2; PREREG-LOG: PREREG ×9; Review packet for Overseer 3 ×2; SOURCES.md line ×1; Study file ×9; Study folder (grouped) ×3.

## Gaps

- No results file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
