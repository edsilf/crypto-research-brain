# M-0046 Coinbase taker buy/sell imbalance

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **queued**

## CFO's note

This idea would use Coinbase’s public trade feed to see whether recent trades are more “buy” or “sell” tagged, on Bitcoin, Ethereum, and Solana only. The idea is that a real buy/sell imbalance is a clearer pulse than candle volume. It hasn't been tested yet: the needed trade-feed file was not locked in before the pulse-set run, so this slot was left unmeasured. A later test would need a new plan and review. Most other coins have no taker data by design.

| Field | Detail |
|---|---|
| Also known as | PULSE-TAKER; TK-4h; TK-1d; TKS1000 |
| What it is | Pulse-set design: Coinbase public trade-feed buy/sell tags (sampled last-1,000-trade imbalance, BTC/ETH/SOL only). |
| Where the idea came from | Queued pulse design approved Dec 4, 2026. |
| Suggested by | the Owner, Dec 4, 2026, 9:30–9:33 PM MST |
| Pre-registered / locked | Same pulse-set lock as M-0043; C4 binds at launch |
| Run dates | Train and holdout ran Dec 5, 2026 but TK was NOT MEASURED (taker data absent) |
| PREREG file(s) | backtests/2026-12-04-pulse-set/PREREG.md |

## Results at a glance

- **Status:** queued (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not measured
- **In plain words:** NOT MEASURED in either block of the pulse-set run (p=1, Holm slot kept, m stays 8): no complete data/taker/MANIFEST.tsv was hashed in PREREG-LOG before the train launch. A later TK-only run needs a new amendment and new clearance; so the method is queued. 24 of 27 coins have no taker data by design.
- **On disk now (backtests/2026-12-04-pulse-set):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-pulse-set/results.md (C4 section)
- **Charts:** not in files
- **Related methods / re-tests:** [M-0040](M-0040-volume-and-range-burst-4-hour.md) Volume-and-range burst, 4-hour (tested); [M-0041](M-0041-volume-and-range-burst-daily.md) Volume-and-range burst, daily (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-04-pulse-set/results.md</summary>

**results.md › TRAIN block (tuning window; SCREEN) › Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)**

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TK-4h | not measured | not measured | not measured | not measured | not measured | not measured | not measured | p=1 (slot kept) | p=1 | p=1 | 1 | not measured | not measured | not measured | not measured | NOT MEASURED (taker data absent: no complete MANIFEST.tsv logged before train; C4) |
| TK-1d | not measured | not measured | not measured | not measured | not measured | not measured | not measured | p=1 (slot kept) | p=1 | p=1 | 1 | not measured | not measured | not measured | not measured | NOT MEASURED (taker data absent: no complete MANIFEST.tsv logged before train; C4) |

**results.md › TRAIN block (tuning window; SCREEN) › Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)**

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| TK-4h | not measured | | | | | | | |
| TK-1d | not measured | | | | | | | |

**results.md › TRAIN block (tuning window; SCREEN) › Secondaries, bootstrap, skips (C7)**

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| TK-4h | not measured | not measured | not measured | not measured | not measured | not measured |
| TK-1d | not measured | not measured | not measured | not measured | not measured | not measured |

**results.md › TRAIN block (tuning window; SCREEN) › Verdict lines (as built by the locked code)**

- TK-4h [SCREEN (best possible: candidate, viewed window, forward confirmation required)] NOT MEASURED. n 0, mean net/trade None, cluster t None (None clusters), Holm8 1.0, DSR219 None; BTC/ETH/SOL: n None, mean None, t None (None clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar); BTC/ETH/SOL only
- TK-1d [SCREEN (best possible: candidate, viewed window, forward confirmation required)] NOT MEASURED. n 0, mean net/trade None, cluster t None (None clusters), Holm8 1.0, DSR219 None; BTC/ETH/SOL: n None, mean None, t None (None clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar); BTC/ETH/SOL only

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)**

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TK-4h | not measured | not measured | not measured | not measured | not measured | not measured | not measured | p=1 (slot kept) | p=1 | p=1 | 1 | not measured | not measured | not measured | not measured | NOT MEASURED (taker data absent: no complete MANIFEST.tsv logged before train; C4) |
| TK-1d | not measured | not measured | not measured | not measured | not measured | not measured | not measured | p=1 (slot kept) | p=1 | p=1 | 1 | not measured | not measured | not measured | not measured | NOT MEASURED (taker data absent: no complete MANIFEST.tsv logged before train; C4) |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)**

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| TK-4h | not measured | | | | | | | |
| TK-1d | not measured | | | | | | | |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Secondaries, bootstrap, skips (C7)**

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| TK-4h | not measured | not measured | not measured | not measured | not measured | not measured |
| TK-1d | not measured | not measured | not measured | not measured | not measured | not measured |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Verdict lines (as built by the locked code)**

- TK-4h [INFORMATION-ONLY / SCREEN (Block B fully seen)] NOT MEASURED. n 0, mean net/trade None, cluster t None (None clusters), Holm8 1.0, DSR219 None; BTC/ETH/SOL: n None, mean None, t None (None clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar); BTC/ETH/SOL only
- TK-1d [INFORMATION-ONLY / SCREEN (Block B fully seen)] NOT MEASURED. n 0, mean net/trade None, cluster t None (None clusters), Holm8 1.0, DSR219 None; BTC/ETH/SOL: n None, mean None, t None (None clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar); BTC/ETH/SOL only

**results.md › Descriptive slices (Kraken pf row only; no bus_tt; not verdict rows)**

| variant | slice | n | win rate | total return | max drawdown | Sharpe ann |
|---|---|---|---|---|---|---|
| TK-4h | all | not measured | | | | |
| TK-1d | all | not measured | | | | |


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 3 methods, so its rows are keyed by strategy cell, not by method ID.

Venues ranked by fee (as written in that file):

| Rank among jurisdiction-usable venues | Venue | Taker fee used | Maker fee (not used) | Tier | Fee source and date | the Owner's jurisdiction |
|---|---|---:|---:|---|---|---|
| 1 | Binance.US Advanced (status per owner) | 0.020% | 0.000% | all VIP levels below $500M; other pairs | binance.us/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 2 | Kraken Pro (pass/fail venue) | 0.800% | 0.400% | Tier 1 ($0+ spot) | kraken.com/pro/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 3 | Coinbase Advanced | 0.900% | 0.500% | Intro ($0+) | coinbase.com/advanced-fees saved page of 2026-12-04 23:28 MST (not readable today) | yes (from the team fees study; no jurisdiction list found) |
| 4 | Fidelity Crypto | 1.000% | 1.000% | single rate, 1% buy and sell | team catalog entry 2026-12-04 (page returned HTTP 400 today) | yes (official list) |
| 5 | Gemini ActiveTrader | 1.200% | 0.600% | lowest tier (>= $0) | gemini.com ActiveTrader schedule, fetched 2026-12-06 16:27 MST | yes (official list) |
| not ranked: the Owner's jurisdiction not confirmed | OKX US | 0.350% | 0.200% | Regular tier | team catalog entry 2026-12-04 (page has no figures in HTML) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Bitstamp USA | 0.400% | 0.300% | base tier (schedule valid from 2026-12-01) | team catalog entry 2026-12-04 (browser check today) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Crypto.com Exchange | 0.500% | 0.250% | base tier | team ranking file 2026-12-05 (page has no figures in HTML) | app confirmed; Exchange product NOT CONFIRMED |

The per-venue value rows for this set are in `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md` (rows are keyed by strategy cell, none carries this method's ID or alias).

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): queued; the sampled Coinbase taker data was fetched only for the locked bars and not extended to 2026-12-06 (the TK variants of M-0057 share this limit)

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-04-pulse-set/results-regimes.md`, section "Market conditions split, descriptive only, not gated; no verdict change" (descriptive only; quoted as written). Set-wide: this study folder serves several methods.


Set: `2026-12-04-pulse-set`. Written 2026-12-05 12:58 PM MST. Report-layer only: this file reads saved per-trade outputs. No strategy was re-run and the holdout was not re-run. Verdicts in `results.md` are unchanged.

Rule: `findings/market-regimes/REGIME-RULE.md` (View 1: trailing 90-day mood of the coin itself). Rule file sha256 `eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225`.

- Price source: `raw/history10y/1d/<COIN>.parquet` (Coinbase daily closes; placeholder bars dropped).
- For coin C on UTC day D: R = close(D-1) / close(D-91) - 1 (closes up to the day before D).
- Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%.
- A trade gets the label of its own coin on its entry day (UTC date of the entry timestamp).
- Gross = return on the trade's own position size, before costs. Net = after the Kraken primary cost the backtest itself charged.
- Per-trade mean = average of those position-size returns. Regime total = those trades compounded on account equity (trade P&L / equity at entry), as if only those trades happened. Overlaps are ignored, so totals are a rough guide; means are the cleaner comparison.
- Win rate gross = share of trades with gross return > 0. Win rate net = share with net return > 0 (after Kraken costs).
- Cells with fewer than 30 trades are marked "too few to judge". Numbers in those cells are still the measured values, not estimates.
- Percentages in the tables are shown to 4 decimal places; full-precision values are in the stats CSV. Counts are exact integers.

Measured trades in the per-trade CSV: 2854.

## Not measured

- PULSE-TAKER (TK-4h, TK-1d) is not measured: no taker trade files were written in this run (no data/taker/MANIFEST.tsv; TK was already marked NOT MEASURED in results.md).

## Main table (top-line variants)

### Train (Block A)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| VS-4h | Rising | 146 | 67/146 (0.458904) | 62/146 (0.424658) | 0.7926% | -0.8451% | 2.9234% | -13.2854% |  |
| VS-4h | Sideways | 155 | 75/155 (0.483871) | 68/155 (0.438710) | 0.8772% | -0.7665% | 18.0856% | -10.0836% |  |
| VS-4h | Falling | 202 | 81/202 (0.400990) | 74/202 (0.366337) | -0.9802% | -2.6024% | -8.4273% | -34.4897% |  |
| VS-1d | Rising | 16 | 9/16 (0.562500) | 9/16 (0.562500) | 6.8310% | 5.1497% | 2.2082% | 1.3794% | too few to judge |
| VS-1d | Sideways | 23 | 16/23 (0.695652) | 16/23 (0.695652) | 8.5914% | 6.8972% | 9.2005% | 7.3305% | too few to judge |
| VS-1d | Falling | 19 | 9/19 (0.473684) | 9/19 (0.473684) | -0.5237% | -2.1637% | 0.7812% | -0.0727% | too few to judge |
| QL-4h | Rising | 36 | 20/36 (0.555556) | 20/36 (0.555556) | 2.0168% | 0.3678% | 6.1886% | 0.3787% |  |
| QL-4h | Sideways | 29 | 14/29 (0.482759) | 14/29 (0.482759) | 0.7935% | -0.8470% | 2.5282% | -3.1820% | too few to judge |
| QL-4h | Falling | 30 | 12/30 (0.400000) | 12/30 (0.400000) | -0.6249% | -2.2517% | -0.0561% | -5.9363% |  |
| QL-1d | Rising | 5 | 1/5 (0.200000) | 1/5 (0.200000) | -11.1496% | -12.7056% | -1.2499% | -1.5293% | too few to judge |
| QL-1d | Sideways | 5 | 2/5 (0.400000) | 2/5 (0.400000) | 1.0657% | -0.5629% | -0.0094% | -0.3616% | too few to judge |
| QL-1d | Falling | 1 | 1/1 (1.000000) | 1/1 (1.000000) | 21.9922% | 20.1298% | 0.7500% | 0.6865% | too few to judge |
| DV-4h | Rising | 106 | 41/106 (0.386792) | 39/106 (0.367925) | 0.2293% | -1.4055% | -1.9351% | -16.0308% |  |
| DV-4h | Sideways | 125 | 56/125 (0.448000) | 50/125 (0.400000) | 0.8974% | -0.7543% | 3.3301% | -19.5983% |  |
| DV-4h | Falling | 210 | 93/210 (0.442857) | 86/210 (0.409524) | 0.4170% | -1.2254% | 5.4214% | -26.2908% |  |
| DV-1d | Rising | 23 | 9/23 (0.391304) | 8/23 (0.347826) | -2.6029% | -4.2139% | -2.0187% | -3.1571% | too few to judge |
| DV-1d | Sideways | 36 | 11/36 (0.305556) | 10/36 (0.277778) | -2.7398% | -4.3688% | -5.5007% | -7.6464% |  |
| DV-1d | Falling | 82 | 38/82 (0.463415) | 33/82 (0.402439) | 1.0818% | -0.5746% | 0.6375% | -3.9611% |  |

_(first 45 of 95 lines; the rest is in the source file.)_

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-pulse-set/AMENDMENT-1-2026-12-04-SOURCES-GUARD.md` | mentions 1 line(s): L6; e.g. “- Entry cited: references/SOURCES.md, section "4. Pulse", entry "The four newer pulse ideas (PULSE-VOLSPIKE, P” |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-pulse-set/AMENDMENT-2-2026-12-04-BINANCEUS-COST-ROW.md` |  |
| 2026-12-04 | Study file | `backtests/2026-12-04-pulse-set/report/regime-stats-2026-12-04-pulse-set.csv` |  |
| 2026-12-04 | Study file | `backtests/2026-12-04-pulse-set/report/trades-2026-12-04-pulse-set.csv` |  |
| 2026-12-04 21:30 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L62` | 2026-12-04 21:30 MST — the Owner approves four extra D. Winter phi designs (backtest only) |
| 2026-12-04 21:33 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L71` | 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking |
| 2026-12-04 21:46 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L193` | pulse-set PREREG (PULSE-VOLSPIKE, PULSE-QUIETLOUD, PULSE-DIVERGE on 27 coins point-in-time; PULSE-TAKER on BTC/ETH/SOL with SAMPLED Coinbase taker imbalance TKS1000; each (sha 06e49df5ac8c) |
| 2026-12-04 22:20 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L212` | pulse-set AMENDMENT 1: SOURCES.md citation (references/SOURCES.md section 4 entry "The four newer pulse ideas", sha 0c9a283c2c87aa3753aa7852b0544ab36afdadc7af1462d8ca2693 (sha 12240907d880) |
| 2026-12-04 22:21 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L213` | pulse-set CODE LOCK (engine pulse_engine.py + pulse_signals.py, guarded driver run_pulse.py, selftest.py, selftest_fpr.py, count_signals.py, taker data code; round-2 engi (sha 934da8480393) |
| 2026-12-04 22:21 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L214` | pulse-set APPENDIX A: raw signal COUNTS only (post-declustering, eligible, ATR present; no return, no exit, no P&L computed) and power flags (<240 UNDERPOWERED-BY-COUNT,  (sha 3961a17de2c2) |
| 2026-12-04 22:30 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L217` | pulse-set AMENDMENT 2: add bus_tt and bus_tt_2x as sensitivity/descriptive cost rows only (Binance.US base taker 0.02%/side + the same measured Kraken spread/slippage pro (sha 2401ee97b129) |
| ~2026-12-04 23:15 | Appendix A (counts) | `backtests/2026-12-04-pulse-set/APPENDIX-A-signal-counts.json` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-04-pulse-set/PREREG.md` | listed in the catalog (prereg_path); mentions 10 line(s): L1, L13, L37, L39, L41, L45 (+4 more); e.g. “# PRE-REGISTRATION: PULSE SET (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/data/` | 224 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/2026-12-04-pulse-set/prereg/CODE-HASHES-v1.sha256` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-dv4h-diagnostic.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-fpr-TK-4h.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-notes.md` | mentions 1 line(s): L4; e.g. “2. "null does NOT pass G5 [TK-4h]" FAILED on seed 11 (C1 0.0498, C2 0.0498, C3 0.0299, mean -0.002500689109961” |
| ~2026-12-04 23:15 | Chart | `findings/pulse/charts/` | 2 chart files in this folder; none is named for TK- (charts are per study) |
| ~2026-12-04 23:16 | Appendix A (counts) | `backtests/2026-12-04-pulse-set/APPENDIX-A-signal-counts.tsv` | mentions 2 line(s): L8, L9; e.g. “TK-4h None None NOT MEASURED (taker data absent)” |
| ~2026-12-04 23:16 | README | `backtests/2026-12-04-pulse-set/README.md` | mentions 2 line(s): L1, L4; e.g. “# Pulse set (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE): BACKTEST ONLY, NOT RUN” |
| ~2026-12-04 23:16 | Self-test | `backtests/2026-12-04-pulse-set/selftest-results-v1.json` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/taker-probe/` | 4 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-pulse-set-review.md` | mentions 3 line(s): L30, L33, L53; e.g. “3. **DV planted size.** The enlargement (16 h x 0.003 -> 24 h x 0.0045 per hour) happened once, between the 40” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-pulse-set-v2-clearance.md` | mentions 2 line(s): L34, L44; e.g. “- TK-4h null: mean pf -0.0025006891099611976, C1 0.0498, C2 0.0498, C3 0.0299.” |
| ~2026-12-05 11:06 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/logs/` | 10 files (code, logs, data, results csv, charts) |
| ~2026-12-05 11:32 | Self-test | `backtests/2026-12-04-pulse-set/selftest-results.json` |  |
| ~2026-12-05 11:36 | Code lock / hashes | `backtests/2026-12-04-pulse-set/prereg/CODE-HASHES.sha256` |  |
| 2026-12-05 11:37 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L247` | pulse-set CODE LOCK v2 (Amendment 2 PulseCost wrapper in pulse_engine.py, run_pulse.py, selftest.py; 34 files hashed and chmod 444, including fee file and Amendment 2) af (sha 6af7c1f704de) |
| 2026-12-05 11:42 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L250` | pulse-set clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding (C4: taker data counts as measure (sha 1f9c413a12c7) |
| 2026-12-05 11:44 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L251` | pulse-set clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding (C4: taker data counts as measure (sha 1f9c413a12c7) |
| ~2026-12-05 11:53 | Study file | `backtests/2026-12-04-pulse-set/report/make_report.py` |  |
| ~2026-12-05 11:59 | Results | `backtests/2026-12-04-pulse-set/results-train.json` |  |
| ~2026-12-05 12:03 | Holdout lock | `backtests/2026-12-04-pulse-set/results-holdout.LOCK` |  |
| ~2026-12-05 12:03 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/run-logs/` | 3 files (code, logs, data, results csv, charts) |
| 2026-12-05 12:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L255` | pulse-set report-layer script (formatting + report-layer DSR at 314 and 330; applies O3 C1, C2, C3, C5, C7; no new signal, cost, control or gate) (sha 6bc4237c1d92) |
| 2026-12-05 12:05 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L256` | pulse-set TRAIN RUN COMPLETE (run_pulse.py train through the guard; both CLEARED rows: Overseer 3 11:41, Lead Brain 11:44; TK NOT MEASURED, no MANIFEST.tsv; ran 11:43-~12:03  (sha 24726cc7208f) |
| ~2026-12-05 12:22 | Results | `backtests/2026-12-04-pulse-set/results-holdout.json` |  |
| ~2026-12-05 12:22 | Results | `backtests/2026-12-04-pulse-set/results-slices.json` |  |
| ~2026-12-05 12:22 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/results/` | 36 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:27 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/code/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:27 | Results | `backtests/2026-12-04-pulse-set/results.md` | listed in the catalog (results_path); mentions 25 line(s): L1, L12, L22, L44, L58, L59 (+19 more); e.g. “# Pulse set results (PULSE-VOLSPIKE, PULSE-QUIETLOUD, PULSE-DIVERGE, PULSE-TAKER; 4h and 1d)” |
| 2026-12-05 12:30 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L259` | pulse-set RUN COMPLETE (train then ONE holdout through the guard; report-layer DSR at 314 and 330; TK NOT MEASURED, no MANIFEST.tsv; backtest only): 0 of 8 variants pass  (sha 87d8978af593) |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-pulse-set/results-regimes.md` | mentions 1 line(s): L21; e.g. “- PULSE-TAKER (TK-4h, TK-1d) is not measured: no taker trade files were written in this run (no data/taker/MAN” |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L263` | pulse-set REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades onl (sha cacea922b5e7) |
| ~2026-12-05 12:59 | Code lock / hashes | `findings/market-regimes/tables/set-regimes-manifest.txt` | mentions 1 line(s): L21; e.g. “note: TK-4h and TK-1d not measured; 141 unlabeled” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md` | mentions 1 line(s): L24; e.g. “VS = volume spike while price holds (M-0043), QL = quiet then loud (M-0044), DV = volume divergence (M-0045). ” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L150; e.g. “### The four newer pulse ideas (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L368, L569, L765, L782, L1267; e.g. “- **Synopsis:** Unlike whale labels, the pulse ideas can be backtested properly on free data. The Owner approved bac” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L596; e.g. “/ M-0046 / Coinbase taker buy/sell imbalance / queued / queued; the sampled Coinbase taker data was fetched on” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L114; e.g. “/ M-0046 / Coinbase taker buy/sell imbalance / queued / queued; the sampled Coinbase taker data was fetched on” |

Trail size: 51 items. FINDINGS.md conclusion IDs mentioning this method: C-10.

By type: Amendment / addendum ×2; Appendix A (counts) ×2; Chart ×1; Code lock / hashes ×3; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Holdout lock ×1; Overseer review / clearance ×2; PREREG / plan ×1; PREREG-LOG row ×2; PREREG-LOG: Appendix A ×1; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×3; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×2; README ×1; Results ×6; SOURCES.md line ×1; Self-test ×5; Study file ×5; Study folder (grouped) ×6.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
