# M-0121 Results by market condition (rising / sideways / falling and calendar eras)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Market moods / regime switching** · Status: **descriptive only**

## CFO's note

This is not a trading strategy. It is a descriptive re-cut of already finished tests, labelling each trade by whether that coin had been rising, sideways, or falling over the prior 90 days, and by calendar era, then showing results before and after fees. The Owner asked whether strategies lost because crypto crashed, or whether they would have looked different in a steady rise or a sideways market. In this cut, fees explained more of the losses than crashes: many books were slightly ahead before fees in every mood and behind after typical exchange costs, though crash years still hurt even before fees. It is a hindsight label for reading old tests, not a trading rule of its own.

| Field | Detail |
|---|---|
| Also known as | market-regimes; regime breakdown; gross vs net by regime; what works in a rising or sideways market |
| What it is | Descriptive re-cut of every finished backtest with trade-level data: each trade labeled by its coin's trailing 90-day change (Rising >+15%, Sideways ±15%, Falling <-15%) and by calendar era, reported before fees, after Kraken costs, at ~0.10% round trip and at zero fees. No re-runs; not a signal. |
| Where the idea came from | the Owner's question (Dec 5, 2026, 12:44 PM MST): did the strategies lose because crypto crashed, and what would have worked in a steadily rising or sideways market? |
| Suggested by | the Owner (t333u), via Lead Brain |
| Pre-registered / locked | Rule written 2026-12-05 12:47 PM MST before results (findings/market-regimes/REGIME-RULE.md) |
| Run dates | Dec 5, 2026, about 12:50 PM MST |
| PREREG file(s) | findings/market-regimes/REGIME-RULE.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** descriptive only; cells under 30 trades marked too few to judge
- **In plain words:** Fees explain more of the losses than crashes. Sized books were slightly positive before fees in every mood (about +516 / +122 / +173 account-% summed for rising / sideways / falling) against about 5,590% in Kraken costs. 44 of 100 strategy-mood cells were positive before fees and negative after; 10 positive after Kraken fees; 45 at ~0.10%. Crash eras still hurt before fees (2022: 1 of 19 positive; 2025-26: 5 of 29). Rising leaders after fees: Coinbase premium +11.4%/trade (61), Pulse VS-1d +4.1% (47), SOL DEX +3.2% (37), xs-momentum +3.1% (288), stablecoin supply +1.9% (490), mostly matching market drift. Sideways: Winter PHI-FULL +2.7% (31), Pulse VS-1d +2.0% (38), V5 +0.15% (122).
- **On disk now (findings/market-regimes):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** findings/market-regimes/REPORT.md; findings/market-regimes/tables/by_regime.csv; findings/market-regimes/tables/by_era.csv
- **Charts:** findings/market-regimes/charts/
- **Related methods / re-tests:** [M-0001](M-0001-monthly-on-the-1st.md) Monthly on the 1st (tested); [M-0002](M-0002-1st-and-15th.md) 1st and 15th (tested); [M-0003](M-0003-lump-sum-buy-and-hold.md) Lump-sum buy-and-hold (tested); [M-0004](M-0004-popular-timing-every-other-friday-1-am-mt.md) Popular timing, every other Friday 1 AM MST (tested); [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested); [M-0012](M-0012-cross-section-momentum-weekly.md) Cross-section momentum, weekly (tested); [M-0082](M-0082-four-mood-regime-switching.md) Four-mood regime switching (tested); [M-0022](M-0022-turns-at-phi-spaced-times.md) Turns at phi-spaced times (tested); [M-0043](M-0043-volume-spike-while-price-holds.md) Volume spike while price holds (tested); [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested); [M-0093](M-0093-stablecoin-supply-growth.md) Stablecoin supply growth (tested); [M-0094](M-0094-coinbase-premium.md) Coinbase premium (tested)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0121.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0121.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Chart | `findings/market-regimes/charts/2026-12-04-four-mood-regimes.png` |  |
| 2026-12-04 | Chart | `findings/market-regimes/charts/2026-12-04-phi-designs-regimes.png` |  |
| 2026-12-04 | Chart | `findings/market-regimes/charts/2026-12-04-pulse-set-regimes.png` |  |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 2 line(s): L5, L27; e.g. “- the Owner's standing rule, 2026-12-05 12:54 MST, in RULES.md "## Market-conditions split on every finished test": ” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 2 line(s): L5, L27; e.g. “- the Owner's standing rule, 2026-12-05 12:54 MST, in RULES.md "## Market-conditions split on every finished test": ” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-winter-2/prereg/AMENDMENT-1-2026-12-05-REGIME-SPLIT.md` | mentions 2 line(s): L6, L15; e.g. “the Owner's standing rule, Dec 5 2026 12:54 MST, in RULES.md ("## Market-conditions split on every finished test", R” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 2 line(s): L5, L27; e.g. “- the Owner's standing rule, 2026-12-05 12:54 MST, in RULES.md "## Market-conditions split on every finished test": ” |
| 2026-12-05 | Chart | `findings/market-regimes/charts/2026-12-05-gross-six-eras.png` |  |
| 2026-12-05 | Chart | `findings/market-regimes/charts/2026-12-05-gross-six-regimes.png` |  |
| 2026-12-05 | Chart | `findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png` |  |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-gross-six-review.md` | mentions 2 line(s): L55, L67; e.g. “Checked in code: gs_stats.edge_bar prints met / not met and a note "information only; not a gate (descriptive ” |
| 2026-12-05 10:58 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L117` | 2026-12-05 10:58 MST — Pacing hold removed (the Owner) |
| ~2026-12-05 12:46 | Study file | `findings/market-regimes/REGIME-RULE.md` | listed in the catalog (prereg_path); spec file |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/01_regime_timeline_btc.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/02_bars_d-winter.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/03_bars_dec.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/04_bars_four-mood.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/05_bars_golden-ratio.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/06_bars_pulse.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/07_bars_s1-s2.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/08_heatmap_net_by_mood.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/09_heatmap_gross_by_mood.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/10_heatmap_gross_by_era.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/11_fee_drag_all_strategies.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/12_fees_vs_market_by_family.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/13_equity_best_rising.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/14_equity_best_sideways.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/15_equity_best_falling.png` |  |
| ~2026-12-05 12:50 | Chart | `findings/market-regimes/charts/16_buyhold_and_dca_by_mood.png` |  |
| ~2026-12-05 12:50 | Study file | `findings/market-regimes/tables/by_era.csv` | listed in the catalog (results_path) |
| ~2026-12-05 12:50 | Study file | `findings/market-regimes/tables/by_regime.csv` | listed in the catalog (results_path) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | listed in the catalog (results_path); spec file; mentions 2 line(s): L1, L95; e.g. “# How results change with market conditions — rising, sideways and falling markets” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/tables/findings_section.md` | mentions 7 line(s): L1, L15, L17, L19, L21, L25 (+1 more); e.g. “## How results change with market conditions” |
| 2026-12-05 12:57 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L260` | winter-2 AMENDMENT 1 (descriptive only: per-trade output file every run + market-conditions split Rising / Sideways / Falling per findings/market-regimes/REGIME-RULE.md,  (sha 1bfccdebf069) |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-four-mood/results-regimes.md` | mentions 3 line(s): L5, L180, L186; e.g. “Rule: `findings/market-regimes/REGIME-RULE.md` (View 1: trailing 90-day mood of the coin itself). Rule file sh” |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-phi-designs/results-regimes.md` | mentions 3 line(s): L5, L92, L98; e.g. “Rule: `findings/market-regimes/REGIME-RULE.md` (View 1: trailing 90-day mood of the coin itself). Rule file sh” |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-pulse-set/results-regimes.md` | mentions 3 line(s): L5, L90, L96; e.g. “Rule: `findings/market-regimes/REGIME-RULE.md` (View 1: trailing 90-day mood of the coin itself). Rule file sh” |
| ~2026-12-05 12:58 | Study folder (grouped) | `findings/market-regimes/code/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:58 | Study folder (grouped) | `findings/market-regimes/tables/` | 13 files (code, logs, data, results csv, charts) |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L261` | four-mood REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades onl (sha dea7fc4b1f25) |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L262` | phi-designs REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades o (sha 229e4980bf19) |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L263` | pulse-set REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades onl (sha cacea922b5e7) |
| ~2026-12-05 13:07 | Results | `backtests/2026-12-04-winter-cycle/results.md` | mentions 2 line(s): L164, L168; e.g. “Added after the holdout and after the locked final step, from saved trade files only, following findings/marke” |
| 2026-12-05 13:07 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L264` | winter-cycle RUN COMPLETE (train 11:07-12:09 MST, holdout once 12:09-13:04 MST, final 13:04 MST; review sha prefix ca42c21b50634dad; CODE LOCK dd1b06a8; Amendment 1 a5963 (sha b42898233afb) |
| ~2026-12-05 13:07 | Chart | `findings/market-regimes/charts/winter-cycle-mood-split-train-holdout.png` |  |
| ~2026-12-05 13:12 | Review packet for Overseer 3 | `backtests/2026-12-05-winter-2/REVIEW-PACKET-for-O3.md` | mentions 1 line(s): L51; e.g. “Every run writes results/<variant>/per-trade-<block>.csv (entry/exit time, coin, variant, gross, net Kraken, B” |
| ~2026-12-05 13:22 | PREREG / plan | `backtests/2026-12-05-gross-six/PREREG.md` | mentions 5 line(s): L11, L12, L14, L137, L140; e.g. “findings/market-regimes/REPORT.md"); line 330 is the companion WEEKLY-DOW entry whose best days are run-time i” |
| ~2026-12-05 13:27 | PREREG / plan | `backtests/2026-12-05-weekly-dow/PREREG.md` | mentions 2 line(s): L7, L82; e.g. “- the Owner's standing rule of Dec 5 12:54 PM MST (RULES.md "Market-conditions split on every finished test"; findin” |
| ~2026-12-05 13:29 | Review packet for Overseer 3 | `backtests/2026-12-05-weekly-dow/REVIEW-PACKET-for-O3.md` | mentions 1 line(s): L24; e.g. “- the Owner's 12:54 MST rule is in the prereg (sec 9): per-buy file per block (entry/exit time, coin, gross, net), R” |
| ~2026-12-05 13:37 | Review packet for Overseer 3 | `backtests/2026-12-05-gross-six/REVIEW-PACKET-for-O3.md` | mentions 3 line(s): L15, L16, L54; e.g. “/ findings/market-regimes/REPORT.md (names the six) / bc2b1c361fcb10619a676437fb93245ba3ed46b8731f079d7dd17e53” |
| ~2026-12-05 13:40 | Results | `backtests/2026-12-05-weekly-dow/results/results-core.md` | mentions 1 line(s): L589; e.g. “Chart: <brain-root>/findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png” |
| ~2026-12-05 13:40 | Results | `backtests/2026-12-05-weekly-dow/results/results.md` | mentions 1 line(s): L677; e.g. “Chart: <brain-root>/findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png” |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L289` | shorts-futures FC AMENDMENT FC-3 (set-wide DESCRIPTIVE per-trade output + Rising/Sideways/Falling market-conditions split per findings/market-regimes/REGIME-RULE.md, the Owner' (sha cd9ed33adb0c) |
| 2026-12-05 13:47 | PREREG-LOG row | `backtests/PREREG-LOG.md#L282` | weekly-dow RESULTS logged (train, holdout once, final done under both keys; --cum-trials 371 on train and holdout; verdict FAIL on all 7 weekdays; best weekly W-Sun, best (sha c90d5c2e779f) |
| ~2026-12-05 13:49 | Study file | `backtests/2026-12-05-shorts-futures-set/selftest/regime_out/regime-split-train.md` | mentions 1 line(s): L3; e.g. “Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means” |
| ~2026-12-05 13:54 | Results | `backtests/2026-12-05-gross-six/results.md` | mentions 3 line(s): L1012, L1030, L1031; e.g. “Charts: <brain-root>/findings/market-regimes/charts/2026-12-05-gross-six-regimes.png, <workspace>/b” |
| ~2026-12-05 13:56 | Amendment / addendum | `backtests/2026-12-05-gross-six/report/ADDENDUM-C-LABELS.md` | mentions 1 line(s): L459; e.g. “- charts: <brain-root>/backtests/2026-12-05-gross-six/report/charts/equity_A_KRK_TAKER.png, /works” |
| ~2026-12-05 14:20 | Chart | `findings/market-regimes/charts/winter-2_regime_split.png` |  |
| ~2026-12-05 14:22 | Results | `backtests/2026-12-05-winter-2/results.md` | mentions 1 line(s): L120; e.g. “Rule: findings/market-regimes/REGIME-RULE.md View 1 (own coin, close(D-1)/close(D-91) - 1, +-15%). Train + hol” |
| 2026-12-05 14:22 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L300` | winter-2 RUN COMPLETE (train 13:34-13:53 MST, holdout once 13:56-14:16 MST, final 14:20 MST; guard passed with --review 23af8ccf; DSR N = 359 train, 371 holdout and final (sha 3909ff208d1a) |
| ~2026-12-05 14:25 | Study file | `backtests/2026-12-05-shorts-futures-set/results/SA/regime-split-train.md` | mentions 1 line(s): L3; e.g. “Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means” |
| ~2026-12-05 14:25 | Chart | `findings/market-regimes/charts/shorts-futures-SA_regime_split_train.png` |  |
| ~2026-12-05 14:28 | Study file | `backtests/2026-12-05-shorts-futures-set/results/SA/regime-split-holdout.md` | mentions 1 line(s): L3; e.g. “Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means” |
| ~2026-12-05 14:28 | Study folder (grouped) | `findings/market-regimes/charts/` | 26 files (code, logs, data, results csv, charts) |
| ~2026-12-05 14:28 | Chart | `findings/market-regimes/charts/shorts-futures-SA_regime_split_holdout.png` |  |
| ~2026-12-05 14:30 | Results | `backtests/2026-12-05-shorts-futures-set/results/SA/results.md` | mentions 4 line(s): L122, L227, L233, L338; e.g. “Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means” |
| 2026-12-06 | Study file | `backtests/2026-12-06-cb5-trend-harness/prereg/REPORT-SPEC-CB5-2026-12-06.md` | mentions 1 line(s): L9; e.g. “0 harness validation (v3 controls at the rule cost and the sensitivity cost, labels); 1 train family picks (be” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path); mentions 1 line(s): L221; e.g. “**Our catalog.** New as a filter. We do have weekly *recurring-buy* tests (M-0123) and a weekly Fib bounce (M-” |
| ~2026-12-06 15:03 | Study file | `backtests/2026-12-05-shorts-futures-set/logs/sa-run-complete-row.txt` | mentions 1 line(s): L1; e.g. “/ 2026-12-06 15:03 MST / shorts-futures SA RUN COMPLETE (short-allowed; train 14:22:30-14:25:02 MST, holdout o” |
| 2026-12-06 15:03 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L302` | shorts-futures SA RUN COMPLETE (short-allowed; train 14:22:30-14:25:02 MST, holdout once 14:25:03-14:28:40 MST on 2026-12-05, after the 14:03 MST second key; driver run_s (sha ea3e154b9867) |
| ~2026-12-06 15:21 | PREREG / plan | `backtests/2026-12-06-cb5-trend-harness/prereg/PREREG-HX-COMMON.md` | mentions 2 line(s): L8, L63; e.g. “- Binding rules reused unchanged: 70/30; no lookahead; COST-RULE-2026-12-03-2326 Kraken-primary (sha 1660d5a2a” |
| ~2026-12-06 16:19 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-COMMON.md` | mentions 2 line(s): L10, L56; e.g. “- Binding rules reused: 70/30 (round-2 split file sha256 b61b8e29536e47d9a8055c244edf290a11ddde5811368a58e49ad” |
| ~2026-12-06 16:54 | Study file | `backtests/2026-12-06-fc-fastcheck/results/FC/regime-split-train.md` | mentions 1 line(s): L5; e.g. “Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means” |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-COMMON.md` | mentions 1 line(s): L32; e.g. “A variant is called an edge only with 100+ trades and t > 3 on the holdout, Holm-adjusted p <= 0.05, DSR >= 0.” |
| ~2026-12-06 17:26 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-WIDENING.md` | mentions 1 line(s): L62; e.g. “- Market-conditions split: Rising / Sideways / Falling per findings/market-regimes/REGIME-RULE.md View 1 (sha2” |
| ~2026-12-06 17:26 | Results | `backtests/2026-12-06-fc-fastcheck/results-crosscheck-train.md` | mentions 1 line(s): L83; e.g. “Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means” |
| ~2026-12-06 17:26 | Results | `backtests/2026-12-06-pulse-taker-flow/results.md` | mentions 1 line(s): L242; e.g. “Per findings/market-regimes/REGIME-RULE.md view 1 (trailing 90-day move of the coin's own Coinbase daily close” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-COMMON.md` | mentions 1 line(s): L37; e.g. “A variant is an edge only with 100+ trades and t > 3 on the holdout, Holm-adjusted p <= 0.05, DSR >= 0.95, con” |
| ~2026-12-06 18:31 | Study file | `DATA-INDEX.md` | mentions 1 line(s): L81; e.g. “- Purpose and fees: `dashboard/what-works.md`, `findings/market-regimes/REPORT.md`, `findings/market-regimes/R” |
| ~2026-12-06 18:31 | Study file | `RULES.md` | mentions 1 line(s): L172; e.g. “Every finished backtest gets a split into Rising / Sideways / Falling stretches (rule: findings/market-regimes” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L331; e.g. “- **Gross-positive six vs recurring controls** — the Owner (via Brain Architect). Gist: V3, S1, S2, Winter PHI-FULL, phi-nest, ” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-COMMON.md` | mentions 1 line(s): L41; e.g. “A variant is an edge only with 100+ trades and t > 3 on the holdout, Holm-adjusted p <= 0.05, DSR >= 0.95, con” |
| ~2026-12-06 18:42 | Study file | `EXPORT-README.md` | mentions 1 line(s): L114; e.g. “Market-conditions split (`FINDINGS.md`, Dec 5, 2026, about 12:55 PM MST; also `findings/market-regimes/REPORT.” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 12 line(s): L38, L105, L142, L160, L1034, L1048 (+6 more); e.g. “- [How results change with market conditions](#how-results-change-with-market-conditions)” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 16 line(s): L16, L46, L47, L48, L49, L50 (+10 more); e.g. “From `FINDINGS.md` (Big picture, Overall ranking, Controls, and “How results change with market conditions,” D” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-COMMON.md` | mentions 1 line(s): L41; e.g. “A variant is an edge only with 100+ trades and t > 3 on the holdout, Holm-adjusted p <= 0.05, DSR >= 0.95, con” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L188; e.g. “/ M-0121 / Results by market condition (rising / sideways / falling and calendar eras) / descriptive only / de” |
| ~2026-12-06 18:48 | Results | `backtests/2026-12-06-sa-blocks-backfill/results.md` | mentions 3 line(s): L16, L17, L32; e.g. “- Regime: the team's REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`, Dec 5 12:47 MST), labels ta” |

Trail size: 88 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×5; Chart ×26; Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Idea / reference note ×1; Overseer review / clearance ×1; PREREG / plan ×9; PREREG-LOG row ×4; PREREG-LOG: amendment ×2; PREREG-LOG: run complete ×3; Results ×13; Review packet for Overseer 3 ×3; SOURCES.md line ×1; Study file ×15; Study folder (grouped) ×3.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
