# M-0086 Funding-rate windows

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **tested**

## CFO's note

This rule enters during selected funding-rate windows, an earlier timing idea that is different from the later “collect funding while hedged” set. The idea is that the moments around funding payments might be a better or worse time to be in a trade. The set-aside check did not pass: 119 trades, a 37.8% win rate, and a return of about −57%, which was worse than buy-and-hold at about −40% in that comparison. This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | 2026-12-03-funding-rate-windows |
| What it is | Enter during selected funding-rate windows (Dec 3 study, different from the later FUNDING-CARRY set). |
| Where the idea came from | Funding-rate timing as an entry window. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | Dec 3, 2026 |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | raw/research/2026-12-03-timing-funding-rate-windows.md; folder README |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** The pre-registered holdout did not pass. 119 trades; win rate 37.8%; return −56.62%; buy-and-hold −40.13%; drawdown −57.75%; Sharpe −3.15; t=−3.09.
- **On disk now (backtests/2026-12-03-funding-rate-windows):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-funding-rate-windows/results.md; results.json
- **Charts:** not in files
- **Related methods / re-tests:** [M-0079](M-0079-funding-carry.md) Funding carry (queued)

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-funding-rate-windows/results.md</summary>

# Results (v1): extreme funding -> next-24h spot return (spec Test 3) + RohOnChain (a) funding fade

Run 2026-12-04 05:27 UTC. Pre-registration: `test_plan.md` + `test_plan-amendment-20261203-2215.md` + `test_plan-amendment-20261203-2225.md` + `test_plan-amendment-20261203-2252.md` (Amendment 3) + `test_plan-amendment-20261203-2259.md` (Amendment 4: Overseer 1 and Overseer 3; hashes in `../PREREG-LOG.md`). Legacy v0 = `results_v0_legacy.md`. **Entry verdict: REJECT (status rejected-for-money). Info-only (the Owner has no perps); no paper promotion. Overseer 1 and Overseer 3. The FAIL against the bar stands.**


## Headline (Amendment 3)
Entry verdict: **REJECT** (status `rejected-for-money`). S_BA14 (Binance.US Advanced 14 bps RT) net mean and t are shown beside the pass/fail rows so the FAIL is visible at the adopted Advanced default, not only at the 70 bps floor. S_BA14 is sensitivity only and never decides pass/fail.

Kraken Futures history is about 365 days. After the locked 180-day lookback, **fit n=0**. The 2026 Kraken trades are the only post-warmup sample, not a holdout in the train/test sense (the table still uses the segment label “holdout 2026” for continuity with the locked window dates). This test is info-only. Any later retest uses post-2026-08 data only, with the 70 bps floor and the 2x hurdle, and a holdout that has not already been viewed. The 2026 window, including 2026-09+, has been seen in legacy v0, in the placeholder-cost v1 run, and in the reported Amendment-2 run. Placeholder outputs were moved to `_archive/2026-12-03-not-results/`. Cell-level tables and the stored equity curve are under `exports/`; trade-level series were not recomputed and are noted for the next rerun.

Test 3 locked rule, 24h long after extreme-negative funding, holdout 2026:

| dataset | asset | holdout n | holdout gross bps | BUS net bps | BUS t | S_BA14 net bps (sensitivity) | S_BA14 t (sensitivity) | KT1 net bps | KT1 t | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | 119 | 2.9 | -67.1 | -3.09 | -11.1 | -0.51 | -162.1 | -7.46 | REJECT |
| hyperliquid | ETH | 114 | 7.1 | -62.9 | -2.21 | -6.9 | -0.24 | -155.5 | -5.46 | REJECT |
| kraken | BTC | 106 | -2.1 | -72.1 | -3.07 | -16.1 | -0.68 | -167.0 | -7.12 | REJECT |
| kraken | ETH | 120 | 4.9 | -65.1 | -2.31 | -9.1 | -0.32 | -157.7 | -5.59 | REJECT |

## Hypothesis and source
After extreme-negative perp funding the next-24h spot return is positive after costs (Memon et al. F6; spec Test 3), and a 24h fade after extreme funding works (RohOnChain (a), batch 05). Source note `raw/research/2026-12-03-timing-funding-rate-windows.md`; spec `raw/research/2026-12-03-timing-backtest-specs.md`.

## Data, venue, costs
- Funding A: Kraken Futures `GET https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD|PF_ETHUSD` (8770 hourly rows from 2025-12-03 09:00 UTC; endpoint serves ~365 days only). Funding B: Hyperliquid `POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":"BTC"|"ETH"}` (30678 hourly rows from 2023-05-12). Spot: Coinbase Exchange `GET /products/{BTC-USD,ETH-USD}/candles?granularity=3600`, 2023-05-01..2026-12-03. Deviation: spec prefers Binance USD-M funding / Binance.US spot; no Binance data used.
- **venue**: Coinbase spot prices (proxy), funding from Kraken Futures / Hyperliquid; pass/fail cost rows (COST AMENDMENT 2): BUS = max(Binance.US taker 0.04% RT + measured p90 spread + 2 x p90 slippage ($10k, live Kraken book), 0.70% RT) and KT1 = max(Kraken Pro T1 taker 1.60% RT + the same measurement, 0.70% RT); the result must also pass at 2x; sensitivity rows (Binance.US Advanced 0.14%, Kraken maker/mixed, Coinbase Advanced Intro, Buy/Convert null) are reported separately and never decide pass/fail. **cost_model** measured 2026-12-03T22:18:27.479971-07:00; Coinbase Advanced Intro 0.50%/0.90% verified 2026-12-03 (snapshots `2026-12-03-2222MST-coinbase_fees.txt` sha256 10362695…3b91 and `2026-12-03-2258MST-coinbase-advanced-vip.html`); Buy/Convert remains not measured. Official Binance.US and Kraken Pro T1 fee pages were also snapped 22:58 MST (see `references/snapshots/2026-12-03-2258MST-fee-verification-note.md`). The 70 bps floor and 2x hurdle are unchanged. Shorts: same round-trip cost plus actual hourly funding received; no borrow.

| asset | row | pass/fail RT bps = max(fee + measured spread + 2 x slippage, 70) |
|---|---|---|
| BTC | BUS | 70.000 |
| BTC | KT1 | 164.956 |
| ETH | BUS | 70.000 |
| ETH | KT1 | 162.596 |

Method: percentile = mid-rank of the funding rate at T within the preceding L days of rates (strictly prior). Entry open of the bar T+2h, exit after the hold at that bar's open; non-overlapping blocks (first event kept). Net = gross - round-trip cost (+ funding for shorts). t = mean net / SE; CI = week-block bootstrap (1,000). Placebo = random entries from segment hours (2,000 draws). Fit = through 2025-12-31, holdout = 2026-01-01.., also 2026-09-01...

## Dataset B Hyperliquid funding (2023-05..2026-12)

### BTC
Split for RohOnChain (a): first 70% of the funding span = 2023-05-12 to 2025-11-08; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 1795 | 0.4 | -69.6 | -51.57 | -72.4 to -66.7 | 6.2% | -100.00% | -100.00% | -7.82 |
| 1h (supplement) | BUS | holdout 2026 | 986 | 0.1 | -69.9 | -37.73 | -72.1 to -68.0 | 7.7% | -99.90% | -99.90% | -10.70 |
| 1h (supplement) | BUS | 2026-09+ | 189 | -1.6 | -71.6 | -14.86 | -76.3 to -65.9 | 7.4% | -74.39% | -74.39% | -9.56 |
| 1h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 1795 | 0.4 | -164.6 | -121.93 | -167.4 to -161.7 | 1.1% | -100.00% | -100.00% | -8.21 |
| 1h (supplement) | KT1 | holdout 2026 | 986 | 0.1 | -164.9 | -88.99 | -167.1 to -162.9 | 0.8% | -100.00% | -100.00% | -11.33 |
| 1h (supplement) | KT1 | 2026-09+ | 189 | -1.6 | -166.5 | -34.57 | -171.3 to -160.9 | 1.6% | -95.84% | -95.84% | -10.12 |
| 4h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 637 | 3.5 | -66.5 | -14.60 | -74.6 to -57.6 | 19.0% | -98.63% | -98.63% | -6.38 |
| 4h (supplement) | BUS | holdout 2026 | 360 | 2.7 | -67.3 | -11.00 | -76.7 to -59.7 | 19.2% | -91.43% | -91.47% | -9.10 |
| 4h (supplement) | BUS | 2026-09+ | 73 | -8.9 | -78.9 | -4.10 | -99.6 to -61.6 | 19.2% | -44.45% | -44.45% | -9.30 |
| 4h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 637 | 3.5 | -161.4 | -35.46 | -169.6 to -152.5 | 5.7% | -100.00% | -100.00% | -8.32 |
| 4h (supplement) | KT1 | holdout 2026 | 360 | 2.7 | -162.3 | -26.51 | -171.6 to -154.6 | 6.4% | -99.73% | -99.73% | -11.99 |
| 4h (supplement) | KT1 | 2026-09+ | 73 | -8.9 | -173.8 | -9.03 | -194.6 to -156.5 | 8.2% | -72.48% | -72.48% | -11.39 |
| 8h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 409 | 9.9 | -60.1 | -7.84 | -72.5 to -47.9 | 24.7% | -91.90% | -91.90% | -4.40 |
| 8h (supplement) | BUS | holdout 2026 | 228 | 6.9 | -63.1 | -7.07 | -78.0 to -50.7 | 23.2% | -76.87% | -76.90% | -6.55 |
| 8h (supplement) | BUS | 2026-09+ | 49 | -13.9 | -83.9 | -4.08 | -124.6 to -52.4 | 20.4% | -34.16% | -34.16% | -8.45 |
| 8h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 409 | 9.9 | -155.0 | -20.23 | -167.5 to -142.9 | 11.7% | -99.84% | -99.84% | -7.67 |
| 8h (supplement) | KT1 | holdout 2026 | 228 | 6.9 | -158.1 | -17.70 | -172.9 to -145.6 | 8.8% | -97.41% | -97.41% | -11.12 |
| 8h (supplement) | KT1 | 2026-09+ | 49 | -13.9 | -178.9 | -8.69 | -219.6 to -147.3 | 6.1% | -58.91% | -58.91% | -11.62 |
| 24h (primary) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 201 | 31.1 | -38.9 | -2.04 | -66.2 to -8.9 | 45.8% | -57.53% | -57.94% | -1.25 |
| 24h (primary) | BUS | holdout 2026 | 119 | 2.9 | -67.1 | -3.09 | -109.0 to -32.3 | 37.8% | -56.62% | -57.75% | -3.15 |
| 24h (primary) | BUS | 2026-09+ | 30 | -75.6 | -145.6 | -3.18 | -259.4 to -57.8 | 33.3% | -36.21% | -36.88% | -5.73 |
| 24h (primary) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 201 | 31.1 | -133.8 | -7.01 | -161.2 to -103.9 | 26.9% | -93.82% | -93.82% | -3.96 |
| 24h (primary) | KT1 | holdout 2026 | 119 | 2.9 | -162.1 | -7.46 | -204.0 to -127.3 | 19.3% | -86.18% | -86.18% | -6.83 |
| 24h (primary) | KT1 | 2026-09+ | 30 | -75.6 | -240.6 | -5.25 | -354.3 to -152.7 | 6.7% | -52.30% | -52.30% | -8.20 |

24h holdout placebo p (random entries): 0.244. Overlapping-hours robustness (excess bps vs other hours, NW t): fit 33.5 bps, t 1.78, 1795 extreme hours; holdout 23.1 bps, t 1.03, 982 extreme hours.



</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0086.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured in this pass: the study's per-segment summary rows (n, gross bps) are split across numbered export files whose coin is not named in the file name; mapping them was not done here. No per-trade log was kept.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (Kraken futures funding history is about one year)

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0086.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the funding-rate windows study kept per-segment summary rows and an equity curve only, with no per-trade dates (Dec 5 regime REPORT).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-funding-rate-windows/test_plan-amendment-20261203-2215.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-funding-rate-windows/test_plan-amendment-20261203-2225.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-funding-rate-windows/test_plan-amendment-20261203-2252.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-funding-rate-windows/test_plan-amendment-20261203-2259.md` |  |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-01-source-checks.md` | mentions 1 line(s): L58; e.g. “Cited in `timing-funding-rate-windows.md` (F6 bullet, risks), `timing-backtest-specs.md` (Test 3 spec), `batch” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-01-trading-timings.md` | mentions 2 line(s): L19, L39; e.g. “/ 2 / Funding-rate windows / REJECT as a trade (no perps on Binance.US). Research log only. / Schedule ACCEPT ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-funding-rate-windows.md` | listed in the catalog (prereg_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-timing-batch-verdict.md` | mentions 1 line(s): L124; e.g. “## 3) Funding-rate windows — REJECT” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-01-trading-timings-verdict.md` | mentions 1 line(s): L18; e.g. “/ 2 / Funding-rate windows / Schedule mechanics: strong (exchange docs, verified). Price patterns: weak. Pre-f” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L8; e.g. “- 2026-12-03-timing-funding-rate-windows.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-timing-backtests-review.md` | mentions 1 line(s): L8; e.g. “- <brain-root>/backtests/2026-12-03-funding-rate-windows/ (results.md, results.json, amendments)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-01-trading-timings-review.md` | mentions 3 line(s): L6, L15, L87; e.g. “- **Files reviewed:** `2026-12-03-batch-01-trading-timings.md` (index), `-timing-time-of-day-sessions.md`, `-t” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-timing-backtests-review.md` | mentions 1 line(s): L5; e.g. “- Scope: `<brain-root>/backtests/2026-12-03-{time-of-day, macro-fomc-cpi-nfp, funding-rate-windows” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md` | mentions 1 line(s): L65; e.g. “- **Data.** Coinbase Exchange public candles (hourly from 2019-01-01 BTC/ETH, SOL from 2021-06-01; reuse the p” |
| 2026-12-03 22:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L30` | funding extremes + RohOnChain (a) (original plan) (sha 4b652a0e02f8) |
| 2026-12-03 22:10 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L31` | funding extremes + RohOnChain (a) amendment 1 (sha d4a7730db2c8) |
| 2026-12-03 22:21 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L44` | funding extreme (Test 3 + RohOnChain a) AMENDMENT 2 (sha 723dae82e28b) |
| 2026-12-03 22:53 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L67` | funding extreme (Test 3 + RohOnChain a) AMENDMENT 3 (sha 4556612c98dd) |
| 2026-12-03 23:00 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L72` | funding extreme (Test 3 + RohOnChain a) AMENDMENT 4 (sha 7ecc8a602333) |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-funding-rate-windows/results.md` | listed in the catalog (results_path); mentions 1 line(s): L21; e.g. “After extreme-negative perp funding the next-24h spot return is positive after costs (Memon et al. F6; spec Te” |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-funding-rate-windows/results_v0_legacy.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-funding-rate-windows/results_v0_legacy.md` | mentions 1 line(s): L6; e.g. “After extreme-negative perpetual funding (bottom decile of the trailing window) the next-24h return is positiv” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-funding-rate-windows/run_legacy_v0.py` |  |
| ~2026-12-04 23:15 | README | `backtests/2026-12-03-funding-rate-windows/README.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-funding-rate-windows/bt_common.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-funding-rate-windows/bt_stats.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-funding-rate-windows/cost_model.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-funding-rate-windows/data/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-funding-rate-windows/exports/` | 24 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-funding-rate-windows/fetch_data.py` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-funding-rate-windows/results.json` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-funding-rate-windows/run.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-funding-rate-windows/run_backtest.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-funding-rate-windows/test_plan.md` | mentions 1 line(s): L2; e.g. “Written 2026-12-03 (America/Denver) BEFORE results were computed. Source note: `raw/research/2026-12-03-timing” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-FUNDING-CARRY.md` | mentions 2 line(s): L9, L20; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-HEDGE.md` | mentions 1 line(s): L9; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md` | mentions 1 line(s): L9; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-06-fc-fastcheck/prereg/PREREG-FUNDING-CARRY.md` | mentions 2 line(s): L9, L20; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | mentions 1 line(s): L300; e.g. “- Quiet-vol breakout, funding-rate windows and FOMC/CPI/NFP: equity curve only” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 3 line(s): L21, L199, L525; e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | mentions 1 line(s): L136; e.g. “/ M-0086-T1 / funding-rate windows; hold 8h / 72h / 7d / funding /” |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 5 line(s): L12, L13, L14, L15, L26; e.g. “/ 2026-12-04 05:27 UTC / Funding extreme 24h long, locked rule v1 (hyperliquid BTC; BUS/KT1) / 2026-12-03-fund” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L44; e.g. “- M-0086 Funding-rate windows (tested): T1, T3 to T6 dropped (funding data); T2 dropped (CLAIM/MEASURED mix)” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L35, L42; e.g. “### Funding-rate windows” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L46; e.g. “- M-0086 Funding-rate windows (tested): T1, T3 to T6 dropped (funding data); T2 dropped (CLAIM/MEASURED mix)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1209, L1304; e.g. “/ Timing / Funding-rate windows / doesn't / The pre-registered holdout did not pass. 119 trades; win rate 37.8” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L132, L635; e.g. “/ M-0086 / Funding-rate windows / tested / The pre-registered holdout did not pass. 119 trades; win rate 37.8%” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L46; e.g. “- M-0086 Funding-rate windows (tested): T1, T3 to T6 dropped (funding data); T2 dropped (CLAIM/MEASURED mix)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L153; e.g. “/ M-0086 / Funding-rate windows / tested / tested, but its own harness reports per-trade returns / pooled stat” |

Trail size: 50 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×4; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×3; Overseer review / clearance ×6; PREREG / plan ×5; PREREG-LOG row ×1; PREREG-LOG: amendment ×4; README ×1; Research note ×3; Results ×5; Study file ×14; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
