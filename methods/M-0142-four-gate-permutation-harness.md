# M-0142 Four-gate permutation harness (CB-5)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **queued**

## CFO's note

This is a shared testing harness, not a trading rule. It runs four quality gates on a candidate rule — including in-sample checks, a walk-forward check, and shuffled-data comparisons — plus the team’s usual statistical guards. The idea is to catch rules that only look good by chance before they are treated as promising. It has been checked on synthetic data only, not yet on real prices: in those controls, a random-sign rule almost never passed all four gates, a moving-average grid on meaningless series passed none, and a planted real drift often did pass. It hasn't been used to score a live market strategy yet.

| Field | Detail |
|---|---|
| Also known as | Masters / neurotrader888 permutation stack; MCPT harness; _harness |
| What it is | Shared module that runs four gates on a rule: in-sample excellence, in-sample bar-permutation test, walk-forward, walk-forward permutation test, plus pooled permutation p, Holm, DSR, PBO, timing controls and a two-key guard. |
| Where the idea came from | x_insider4 article (credited to Timothy Masters, 2020, and neurotrader888/mcpt); strategies/validation-gates-and-risk-limits.md |
| Suggested by | the Owner via Lead Brain (validation-gates and trend-following source notes); CB-5 resume 2026-12-06 |
| Pre-registered / locked | Dec 6, 2026 (PREREG logged 15:2x MST) |
| Run dates | not run |
| PREREG file(s) | backtests/2026-12-06-cb5-trend-harness/prereg/PREREG-HX-COMMON.md |

## Results at a glance

- **Status:** queued (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** synthetic controls met
- **In plain words:** Built (not a trading rule; no results file). Checked on synthetic data only. 200-trial controls (v2 file set): random-sign rule passed all four gates in 1 of 200 (0.5%), EMA grid on null series 0 of 200, planted drift 170 of 200 (85.0%). Self-test 44 of 44. A first control run was discarded for a control-code bug (NOTE row). Not yet run on real prices.
- **On disk now (backtests/2026-12-06-cb5-trend-harness):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/_harness):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/STATUS-CB5-2026-12-06.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested); [M-0143](M-0143-ema-fast-slow-cross-daily.md) EMA fast/slow cross, daily (incl. EMA 20/50) (queued); [M-0144](M-0144-donchian-breakout-daily.md) Donchian breakout, daily (queued); [M-0145](M-0145-time-series-momentum-with-volatility-targeting.md) Time-series momentum with volatility targeting (TSMOM) (queued)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0142.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): queued: no locked result or finished code yet (a permutation harness, not a trading rule)

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0142.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-cb5-trend-harness/backups-20261206-1730/` | 1 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-cb5-trend-harness/backups-20261206-1836/` | 4 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study file | `backtests/2026-12-06-cb5-trend-harness/prereg/CONDITIONS-HX-COMMON-2026-12-06-O3.md` |  |
| 2026-12-06 | Study file | `backtests/2026-12-06-cb5-trend-harness/prereg/NOTE-CB5-BH-EXITCOST-2026-12-06.md` |  |
| 2026-12-06 | Study file | `backtests/2026-12-06-cb5-trend-harness/prereg/REPORT-SPEC-CB5-2026-12-06.md` |  |
| 2026-12-06 | Study file | `backtests/STATUS-CB5-2026-12-06.md` | listed in the catalog (results_path); spec file; mentions 4 line(s): L1, L2, L6, L7; e.g. “# CB-5 status: four-gate harness, EMA 20/50 and Donchian, TSMOM vol-target, exchange-netflow overlay (Crypto B” |
| ~2026-12-06 15:05 | Study file | `backtests/_harness/r2_stats_copy.py` |  |
| ~2026-12-06 15:07 | Study file | `backtests/_harness/hx_core.py` |  |
| ~2026-12-06 15:07 | Study file | `backtests/_harness/hx_synth.py` |  |
| ~2026-12-06 15:08 | Study file | `backtests/_harness/hx_guard.py` |  |
| ~2026-12-06 15:20 | README | `backtests/_harness/README.md` |  |
| ~2026-12-06 15:20 | Study file | `backtests/_harness/hx_pool.py` |  |
| ~2026-12-06 15:21 | PREREG / plan | `backtests/2026-12-06-cb5-trend-harness/prereg/PREREG-HX-COMMON.md` | listed in the catalog (prereg_path) |
| ~2026-12-06 15:21 | Study file | `backtests/2026-12-06-cb5-trend-harness/prereg/log_row.py` |  |
| 2026-12-06 15:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L317` | cb5 HARNESS FILE HASHES (backtests/_harness: hx_core, hx_gates, hx_guard, hx_pool, hx_synth, r2_stats_copy, selftest, README, tests/CONTROLS-FROZEN.json, calibration log, (sha 5eed63b3beba) |
| 2026-12-06 15:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L318` | cb5 PREREG HX-COMMON (four-gate harness and common rules for EMA cross, Donchian, TSMOM with vol targeting; 74 configs; 70/30 split 2024-01-01 UTC; Kraken-primary cost an (sha 233eae65f750) |
| ~2026-12-06 15:22 | PREREG / plan | `backtests/2026-12-06-cb5-trend-harness/prereg/PREREG-EMA-DONCHIAN.md` |  |
| ~2026-12-06 15:22 | PREREG / plan | `backtests/2026-12-06-cb5-trend-harness/prereg/PREREG-TSMOM.md` |  |
| ~2026-12-06 15:23 | Study file | `backtests/2026-12-06-cb5-trend-harness/prereg/NOTE-HX-COMMON-harness-v2.md` |  |
| 2026-12-06 15:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L321` | cb5 NOTE to HX-COMMON: harness file set v2 replaces v1 after the first 200-trial control run showed overflow warnings and an implausible random-sign result (RANDSIGN grid (sha fcc59a829d28) |
| ~2026-12-06 15:23 | Code lock / hashes | `backtests/_harness/CODE-HASHES.sha256` |  |
| ~2026-12-06 15:23 | Study file | `backtests/_harness/hx_gates.py` |  |
| ~2026-12-06 15:23 | Self-test | `backtests/_harness/selftest.py` |  |
| ~2026-12-06 15:24 | Appendix A (counts) | `backtests/2026-12-06-cb5-trend-harness/APPENDIX-A-counts.json` |  |
| 2026-12-06 15:24 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L322` | cb5 APPENDIX A: Block A trade counts only for the 74 configs over 27 coins (no price outcome, return, win or statistic; Block B not counted); power flags at Block A n < 1 (sha bc84f11c8d84) |
| ~2026-12-06 15:27 | README | `backtests/2026-12-06-cb5-trend-harness/README.md` |  |
| 2026-12-06 15:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L323` | cb5 HARNESS CONTROLS RUN (v2 file set, synthetic data only, seeds 1..200, B2 1000, B4 200): random-sign grid 1 of 200 passed all four gates (0.5 percent, Wilson 95 interv (sha 9acfa037383a) |
| 2026-12-06 15:27 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L324` | cb5 PREREG EMA-DONCHIAN (EMA fast/slow cross 50 configs incl. the article's EMA 20/50 cell, Donchian close-based stop-and-reverse 14 configs; daily bars; long/flat and lo (sha 6a56be513db1) |
| 2026-12-06 15:27 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L325` | cb5 PREREG TSMOM (time-series momentum with 40 percent volatility targeting, 1x cap, 10 configs: lookback 30/60/90/180/365 x long/flat or long/short; daily bars; common r (sha 0989f985c96f) |
| 2026-12-06 15:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L326` | CB-5 STATUS memo: which of harness, EMA 20/50 and Donchian, TSMOM vol-target, exchange-netflow overlay are done, superseded or open (no result, rule or earlier file edite (sha f99f97ed16d6) |
| ~2026-12-06 15:27 | Study folder (grouped) | `backtests/_harness/tests/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:28 | Review packet for Overseer 3 | `backtests/2026-12-06-cb5-trend-harness/REVIEW-PACKET-for-O3.md` |  |
| 2026-12-06 15:28 | PREREG-LOG row | `backtests/PREREG-LOG.md#L329` | cb5 REVIEW PACKET for Overseer 3 (shas, design, harness controls 1 of 200 / 0 of 200 / 170 of 200, 13 disclosed points, what is blocked) (sha c0572ac362ff) |
| 2026-12-06 16:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L331` | cb23 PREREG CB23-COMMON (five chart-strategy sets TL CH WT DOW VR plus two Fibonacci variants FR-L0382 and FR-GP; BTC and ETH daily, Coinbase snapshot; 70/30 split 2024-0 (sha d9710fe8afda) |
| ~2026-12-06 16:22 | Study file | `backtests/2026-12-06-cb5-trend-harness/prereg/NOTE-HX-COMMON-2-btc-cost-example.md` |  |
| 2026-12-06 16:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L345` | cb5 NOTE 2 to HX-COMMON: the BTC cost example in the text (4.248 bps) is one snapshot; the rule and code use the max over snapshots, 5.6828 bps, round trip 1.656828 perce (sha 51513e06d8f5) |
| 2026-12-06 17:21 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L363` | cb5 O3 PREREG REVIEW, NOT a key (HX-COMMON 233eae65f750, EMA-DONCHIAN 6a56be513db1, TSMOM 0989f985c96f; harness v2 d981747bfed07c23; status CLEARED-WITH-CONDITIONS, BACKT (sha 79e41e2f1a2c) |
| 2026-12-06 17:26 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L377` | CB-23 widening extension prereg (WIDENING EXTENSION, separate from primaries; job name cb23w; 27 listed Coinbase coins from round 2 PREREG 2041b0eb, 20 eligible by a 300- (sha 6c4a2a92ea3e) |
| 2026-12-06 17:28 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L380` | cb5 PREREG CONDITIONS FILE (dated conditions to HX-COMMON 233eae65f750, EMA-DONCHIAN 6a56be513db1, TSMOM 0989f985c96f, NOTE harness-v2 fcc59a829d28, NOTE 2 51513e06d8f5;  (sha 383794ef22ce) |
| 2026-12-06 18:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L392` | cb5 REPORT SPEC (results.md layout; dated line: Binance.US venue row labelled status per owner, ranked by fee among jurisdiction-usable venues, the Owner 2026-12-06 5:26 (sha 29159d5d0eb9) |
| 2026-12-06 18:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L393` | cb5 v3 SYNTHETIC CONTROLS RESULT (no real price read; rule cost BTC 1.656828 percent round trip, B2 = B4 = 2000, Holm m = 15 pass condition, seeds 1..200; R3 0 of 200, R3 (sha e8fb74de2e05) |
| ~2026-12-06 18:37 | Study folder (grouped) | `backtests/2026-12-06-cb5-trend-harness/code/` | 12 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:38 | Study folder (grouped) | `backtests/2026-12-06-cb5-trend-harness/controls-v3/` | 10 files (code, logs, data, results csv, charts) |
| 2026-12-06 18:39 | PREREG-LOG row | `backtests/PREREG-LOG.md#L399` | cb5 NOTE buy-and-hold exit cost (dated note: hx_pool.buy_and_hold_pooled in harness v2 charges the entry only, though its docstring says one entry and one exit; harness v (sha 63bdf893b3f7) |

Trail size: 44 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Appendix A (counts) ×1; Code lock / hashes ×1; PREREG / plan ×3; PREREG-LOG row ×9; PREREG-LOG: Appendix A ×1; PREREG-LOG: PREREG ×7; README ×2; Review packet for Overseer 3 ×1; Self-test ×1; Study file ×13; Study folder (grouped) ×5.

## Gaps

- No results file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
