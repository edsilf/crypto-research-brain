# M-0084 Hour-of-day directional entry

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **tested**

## CFO's note

This rule takes a directional trade at selected hours of the day. The idea is that some hours might systematically favor buying or selling. The set-aside check did not pass: 337 trades, a 3.6% win rate, and a return of about −90%, which was worse than buy-and-hold at about −40% in that comparison, with a similarly deep drawdown. A small paper book was slightly behind after three closed trades, too few for a new verdict. This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | time-of-day; timing_hour21 |
| What it is | A pre-registered directional entry at selected hours of the day. |
| Where the idea came from | Hour-of-day timing as an entry rule. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | Dec 3, 2026 |
| Run dates | Dec 3, 2026; paper fleet still open as of Dec 4, 11:12 PM MST |
| PREREG file(s) | backtests/2026-12-03-time-of-day/README.md; paper: backtests/paper-fleet/preregistration/timing_hour21.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** The pre-registered holdout did not pass. 337 trades; win rate 3.6%; return −90.37%; buy-and-hold −40.13%; drawdown −90.47%; Sharpe −32.44; t=−31.19. Paper fleet CEX as of Dec 4, 11:12 PM MST: open 0, closed 3, return −2.42%, equity $975.77 (too few paper trades for a new verdict).
- **On disk now (backtests/2026-12-03-time-of-day):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-time-of-day/results.md; results.json
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-time-of-day/results.md</summary>

# Results (v1, spec-locked): time-of-day / weekday direction, BTC-USD and ETH-USD

Run 2026-12-04 05:55 UTC. Pre-registration: `test_plan.md` + `test_plan-amendment-20261203-2215.md` + `test_plan-amendment-20261203-2225.md` + `test_plan-amendment-20261203-2252.md` (Amendment 3: Overseer 2 fixes; gross-t headline already pre-registered) + `test_plan-amendment-20261203-2259.md` (Amendment 4: Overseer 1 and Overseer 3; hashes in `../PREREG-LOG.md`). Legacy v0 (70/30, 10+5 bps) = `results_v0_legacy.md`. **Entry verdict: REJECT (status rejected-for-money). No paper promotion. Overseer 1 and Overseer 3: nothing here is a usable edge. The FAIL against the bar stands.**

## Hypothesis and source
After costs, a pre-declared UTC hour, New York hour, the Vojtko 21-23 UTC rule or a weekday has a directional edge. Source: `raw/research/2026-12-03-timing-time-of-day-sessions.md`, locked spec `raw/research/2026-12-03-timing-backtest-specs.md` Test 1, Overseer 1/3 reviews of Batch 01.

## Data, venue and costs
- Prices: Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{BTC-USD,ETH-USD}/candles?granularity=3600`, 2019-01-01 to 2026-12-03 (69456 hourly bars per asset, missing 0). Deviation from spec: spec names Binance.US prices; no Binance data is used.
- **venue**: Coinbase hourly prices (proxy); fee rows BUS (Binance.US taker 0.02%/leg, official page verified 2026-12-03 22:58 MST) and KT1 (Kraken Pro T1 taker 0.80%/leg, official page verified 2026-12-03 22:58 MST). Coinbase Advanced Intro 0.50% maker / 0.90% taker is verified (snapshots `2026-12-03-2222MST-coinbase_fees.txt` sha256 10362695…3b91 and `2026-12-03-2258MST-coinbase-advanced-vip.html`); that rate is sensitivity only. Buy/Convert remains not measured.
- **cost_model** (`cost_model.json`, measured 2026-12-03T22:18:27.479971-07:00): 20 snapshots 5s apart of public L2 books (Kraken GET /0/public/Depth count=500; Coinbase Exchange GET /products/<p>/book?level=2 (top 50 levels/side)); spread = (best ask - best bid)/mid (full, bps); slippage per side = (VWAP of walking the book for the notional - best touch)/mid (bps); notional $1,000 and $10,000

**Pass/fail cost (COST AMENDMENT 2, `COST-RULE-2026-12-03-2220.md`)** = max(taker fee both legs + measured full spread + size-aware slippage, 0.70% RT); result must also pass at 2x. Sensitivity rows (never pass/fail): Binance.US Advanced 0.14% RT, Kraken T1 maker/mixed, Coinbase Advanced Intro 1.80% RT + spread; Binance.US Buy/Convert = null (not measured).

| asset | row | fee RT bps | measured spread + 2 x slippage (p90, $10k, Kraken book) | fee + measured | pass/fail RT bps (after 70 bps floor) | 2x hurdle RT bps |
|---|---|---|---|---|---|---|
| BTC-USD | BUS | 4.0 | 4.956 | 8.96 | 70.00 | 140.00 |
| BTC-USD | KT1 | 160.0 | 4.956 | 164.96 | 164.96 | 329.91 |
| ETH-USD | BUS | 4.0 | 2.596 | 6.60 | 70.00 | 140.00 |
| ETH-USD | KT1 | 160.0 | 2.596 | 162.60 | 162.60 | 325.19 |

Hourly spread profile: not measured. The spread logger (`_shared/spread_logger.py`) has been running since 2026-12-03 22:10 MST and at Amendment 4 record time (23:04 MST) had 11 snapshots through 23:01 MST — too short for an hourly profile, and no event-minute prints exist yet. Those incomplete off-peak figures are recorded in `results.json` under `spread_logger` as documentation only and are not used for pass/fail; none of them may loosen the 70 bps floor. Per spec the test is incomplete on spread, so it can end FAIL or BLOCKED, not PASS. A finished hourly-spread log is a prerequisite for any future time-of-day rerun even to be eligible.

## Method
Fixed-clock cells, no parameters: A 24 UTC hours (1h, open to next open), B Vojtko 21:00-23:00 UTC (2h, one round trip per day), C 24 NY hours (DST-aware), D 7 weekdays (exploratory), X weekday-conditioned Vojtko (exploratory). Fit = 2019-01-01..2025-12-31; holdout = 2026-01-01..2026-12-03; windows 2023-07-01..2025-12-31 (sign check) and 2026-09-01.. (post-publication). Net = gross - round-trip cost (bps). t = mean net / SE of trade returns (trades are non-overlapping). Adjusted p: Bonferroni and Benjamini-Hochberg (5%) across the 24 cells of family A and of family C, separately, on the holdout. Placebo: random entries, same count and hold, from holdout bars (2,000 draws), permutation p on the mean.

## Primary-cell rule (Amendment 3)
Amendment 1 selected a family-A primary by highest fit net t on the BUS row. Under the flat 70 bps cost floor that rule reduces to picking the least-negative net t among cells that all fail, and the ranking flipped: the placeholder-cost (~4.3 bps) run selected `A_utc21`; the floor selected `A_utc14`. That switch is a ranking artifact, not a new edge. This file reports all 56 pre-declared cells with equal status. The gate table / DSR / equity curve use the cell with the highest **fit gross t** (cost-independent), which is `A_utc21` for both assets — an illustration, not a promoted rule. The pre-declared Vojtko 21–23 UTC rule (family B) and the retired-rule cell `A_utc14` are reported beside it. S_BA14 (Binance.US Advanced 14 bps RT) net mean and t appear in the headline rows; they are sensitivity only and never decide pass/fail.

G1 (max gross t, within-day label shuffle) and the walk-forward yearly selector (argmax of gross t) already use the same gross-t criterion as the `A_utc21` headline. G2 is the cost gate on the selected path's chained net mean, not a net-t selector. `A_utc14` came from the retired net-t selector under the 70 bps floor.

ETH `A_utc21` primary metrics (copied into `results.json` from already-published figures; no new holdout evaluation): fit n=2557, gross +5.70 bps, BUS net −64.30 bps, t −36.79; holdout n=337, gross +2.86 bps, BUS net −67.14 bps, t −19.19, S_BA14 net −11.14 bps, t −3.19; KT1 holdout net −159.74 bps, t −45.65. Family-A win rate was not in the published cell table and is noted for the next rerun.

Any later retest that could produce a PASS must use a holdout that has not already been viewed. The 2026 window has been seen in legacy v0, in the placeholder-cost v1 run, in a real-cost intermediate (`results_run3_premove`, 22:28:12 MST, now under `_archive/2026-12-03-not-results/`), in the reported Amendment-2 run, and in the Amendment-3 rewrite. Placeholder and intermediate outputs were moved out of this folder in Amendment 4. Cell-level tables and the stored equity curve are exported under `exports/`; trade-level series were not already saved and were not recomputed (that would re-view the holdout) and are noted for the next rerun. No paper promotion.

## BTC-USD
Round-trip cost used: BUS 70.000 bps, KT1 164.956 bps.

### BTC-USD family A: UTC hour cells (1h), cost row BUS
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_utc00 | 2557 | -68.69 | -46.43 | 337 | 1.95 | -68.05 | -33.36 | -12.05 | -5.91 | 0.000 | no | -71.51 | 0.178 | FAIL |
| A_utc01 | 2557 | -70.42 | -50.56 | 337 | -4.01 | -74.01 | -24.74 | -18.01 | -6.02 | 0.000 | no | -70.78 | 0.904 | FAIL |
| A_utc02 | 2557 | -70.93 | -49.85 | 337 | -2.79 | -72.79 | -27.70 | -16.79 | -6.39 | 0.000 | no | -68.00 | 0.808 | FAIL |
| A_utc03 | 2557 | -71.45 | -63.76 | 337 | 0.66 | -69.34 | -27.86 | -13.34 | -5.36 | 0.000 | no | -69.15 | 0.318 | FAIL |
| A_utc04 | 2557 | -71.20 | -59.41 | 337 | 0.73 | -69.27 | -37.69 | -13.27 | -7.22 | 0.000 | no | -69.72 | 0.324 | FAIL |
| A_utc05 | 2557 | -69.26 | -67.76 | 337 | -3.17 | -73.17 | -31.47 | -17.17 | -7.39 | 0.000 | no | -69.27 | 0.852 | FAIL |
| A_utc06 | 2557 | -69.09 | -61.09 | 337 | -1.80 | -71.80 | -28.47 | -15.80 | -6.27 | 0.000 | no | -68.65 | 0.701 | FAIL |
| A_utc07 | 2557 | -69.30 | -60.78 | 337 | 0.38 | -69.62 | -36.57 | -13.62 | -7.15 | 0.000 | no | -71.21 | 0.366 | FAIL |
| A_utc08 | 2557 | -69.16 | -52.28 | 337 | 3.30 | -66.70 | -24.45 | -10.70 | -3.92 | 0.000 | no | -66.88 | 0.077 | FAIL |
| A_utc09 | 2557 | -69.68 | -60.03 | 337 | -0.40 | -70.40 | -27.46 | -14.40 | -5.62 | 0.000 | no | -68.64 | 0.495 | FAIL |
| A_utc10 | 2557 | -69.06 | -49.59 | 337 | -3.07 | -73.07 | -40.32 | -17.07 | -9.42 | 0.000 | no | -69.48 | 0.829 | FAIL |
| A_utc11 | 2557 | -69.06 | -61.30 | 337 | 2.81 | -67.19 | -33.31 | -11.19 | -5.55 | 0.000 | no | -68.89 | 0.116 | FAIL |
| A_utc12 | 2557 | -68.65 | -45.19 | 337 | -0.85 | -70.85 | -28.25 | -14.85 | -5.92 | 0.000 | no | -70.17 | 0.578 | FAIL |
| A_utc13 | 2557 | -67.47 | -46.63 | 337 | -3.39 | -73.39 | -19.66 | -17.39 | -4.66 | 0.000 | no | -71.06 | 0.856 | FAIL |
| A_utc14 | 2557 | -71.12 | -40.21 | 337 | -0.06 | -70.06 | -18.58 | -14.06 | -3.73 | 0.000 | no | -70.05 | 0.436 | FAIL |
| A_utc15 | 2557 | -67.62 | -43.09 | 337 | 3.11 | -66.89 | -16.03 | -10.89 | -2.61 | 0.000 | no | -70.84 | 0.086 | FAIL |
| A_utc16 | 2557 | -69.92 | -46.16 | 337 | -2.38 | -72.38 | -28.43 | -16.38 | -6.43 | 0.000 | no | -71.09 | 0.772 | FAIL |
| A_utc17 | 2557 | -69.22 | -51.70 | 337 | -3.07 | -73.07 | -27.12 | -17.07 | -6.34 | 0.000 | no | -66.20 | 0.838 | FAIL |
| A_utc18 | 2557 | -69.28 | -51.56 | 337 | -4.64 | -74.64 | -30.12 | -18.64 | -7.52 | 0.000 | no | -68.66 | 0.952 | FAIL |
| A_utc19 | 2557 | -69.82 | -52.32 | 337 | 3.54 | -66.46 | -29.43 | -10.46 | -4.63 | 0.000 | no | -72.35 | 0.059 | FAIL |
| A_utc20 | 2557 | -68.24 | -46.61 | 337 | 3.16 | -66.84 | -28.12 | -10.84 | -4.56 | 0.000 | no | -69.35 | 0.073 | FAIL |
| A_utc21 | 2557 | -64.85 | -45.77 | 337 | 0.88 | -69.12 | -31.19 | -13.12 | -5.92 | 0.000 | no | -66.76 | 0.310 | FAIL |
| A_utc22 | 2557 | -65.97 | -51.07 | 337 | -2.04 | -72.04 | -29.27 | -16.04 | -6.52 | 0.000 | no | -64.40 | 0.725 | FAIL |
| A_utc23 | 2557 | -72.50 | -50.61 | 336 | -0.61 | -70.61 | -33.32 | -14.61 | -6.89 | 0.000 | no | -72.38 | 0.519 | FAIL |

### BTC-USD family A: UTC hour cells (1h), cost row KT1
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_utc00 | 2557 | -163.65 | -110.61 | 337 | 1.95 | -163.01 | -79.92 | -12.05 | -5.91 | 0.000 | no | -166.46 | 0.178 | FAIL |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0084.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: hour-cell tables only (`backtests/2026-12-03-time-of-day/exports/`), which already carry BUS and KT1 cost rows per cell; no per-trade log to re-price per venue.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (study data starts 2019-01-01, so a 10-year window is not available)

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0084.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the time-of-day study kept hour-cell tables only (`backtests/2026-12-03-time-of-day/exports/`), with no per-trade dates to label (Dec 5 regime REPORT).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 1 line(s): L21; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 1 line(s): L20; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-funding-rate-windows/test_plan-amendment-20261203-2215.md` | mentions 2 line(s): L10, L15; e.g. “Venue tags as in the time-of-day amendment.” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-funding-rate-windows/test_plan-amendment-20261203-2225.md` | mentions 1 line(s): L15; e.g. “**Disclosure on earlier runs.** Before this amendment the v1 scripts for time-of-day, funding and macro were e” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-macro-fomc-cpi-nfp/test_plan-amendment-20261203-2215.md` | mentions 2 line(s): L12, L17; e.g. “Venue tags as in the time-of-day amendment.” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-macro-fomc-cpi-nfp/test_plan-amendment-20261203-2225.md` | mentions 1 line(s): L17; e.g. “**Disclosure on earlier runs.** Before this amendment the v1 scripts for time-of-day, funding and macro were e” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-quiet-vol-breakout/test_plan-amendment-20261203-2225.md` | mentions 1 line(s): L10; e.g. “**Disclosure on earlier runs.** Before this amendment the v1 scripts for time-of-day, funding and macro were e” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-quiet-vol-breakout/test_plan-amendment-20261203-2252.md` | mentions 1 line(s): L2; e.g. “Logged before the results.md / results.json edits that apply it. Amendment 2 in this folder (`test_plan-amendm” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-time-of-day/test_plan-amendment-20261203-2215.md` | mentions 2 line(s): L1, L21; e.g. “# AMENDMENT 1 (2026-12-03 22:15 MST) to test_plan.md: time-of-day / weekday direction (Researcher spec Test 1)” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-time-of-day/test_plan-amendment-20261203-2225.md` | mentions 1 line(s): L10; e.g. “**Disclosure on earlier runs.** Before this amendment the v1 scripts for time-of-day, funding and macro were e” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-time-of-day/test_plan-amendment-20261203-2252.md` | mentions 1 line(s): L1; e.g. “# AMENDMENT 3 (2026-12-03 22:52 MST) to test_plan.md: Overseer 2 review fixes (time-of-day)” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-time-of-day/test_plan-amendment-20261203-2259.md` | mentions 2 line(s): L1, L17; e.g. “# AMENDMENT 4 (2026-12-03 22:59 MST) to test_plan.md: Overseer 1 and Overseer 3 fixes (time-of-day)” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-01-trading-timings.md` | mentions 2 line(s): L18, L38; e.g. “/ 1 / Time-of-day / sessions / weekend-Monday / CME gap / SHRINK. Activity calendar only. Directional hour/wee” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 1 line(s): L20; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-hawkes-intensity.md` | mentions 1 line(s): L38; e.g. “1. **Majors first (same day).** Pull BTC-USD and ETH-USD trades from Coinbase Exchange and Kraken public trade” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-time-of-day-sessions.md` | mentions 3 line(s): L1, L14, L80; e.g. “# Timing idea 1: Time-of-day effects, trading sessions, weekend/Monday effects, CME gap” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-M2-ssrn4478184.txt` | mentions 1 line(s): L1279; e.g. “Wang, J.-N., Liu, H.-C., & Hsu, Y.-T. (2020). Time-of-day periodicities of” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-timing-batch-verdict.md` | mentions 12 line(s): L19, L20, L21, L29, L31, L33 (+6 more); e.g. “/ time-of-day `test_plan.md` / `3dcb00651fbdb86739661aa46e49f2f9dcae80d0c39b02d6d60f57b0fe8439d9` /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-01-trading-timings-verdict.md` | mentions 5 line(s): L17, L53, L54, L55, L62; e.g. “/ 1 / Time-of-day / sessions / weekend-Monday / CME gap / Activity (volume, volatility): measured, peer-review” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L7; e.g. “- 2026-12-03-timing-time-of-day-sessions.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-timing-backtests-review.md` | mentions 14 line(s): L6, L25, L26, L34, L65, L67 (+8 more); e.g. “- <brain-root>/backtests/2026-12-03-time-of-day/ (results.md, results.json, test_plan.md, amendmen” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-01-trading-timings-review.md` | mentions 3 line(s): L6, L14, L58; e.g. “- **Files reviewed:** `2026-12-03-batch-01-trading-timings.md` (index), `-timing-time-of-day-sessions.md`, `-t” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-03-pulse-theories-review.md` | mentions 1 line(s): L124; e.g. “- Descriptive research diagnostic on majors (time-of-day-aware baseline, n and decay time) to calibrate what "” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-timing-backtests-review.md` | mentions 13 line(s): L5, L13, L25, L33, L49, L57 (+7 more); e.g. “- Scope: `<brain-root>/backtests/2026-12-03-{time-of-day, macro-fomc-cpi-nfp, funding-rate-windows” |
| 2026-12-03 22:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L28` | time-of-day / weekday direction (original plan) (sha 3dcb00651fbd) |
| 2026-12-03 22:10 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L29` | time-of-day / weekday direction amendment 1 (sha 9afb33d48c0f) |
| 2026-12-03 22:21 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L43` | time-of-day (Researcher Test 1) AMENDMENT 2 (sha e0edf0411035) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L51` | paper-fleet timing_hour21/v1 (sha b7b0423ce41c) |
| 2026-12-03 22:53 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L66` | time-of-day (Researcher Test 1) AMENDMENT 3 (sha f0d557f73b54) |
| 2026-12-03 23:00 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L71` | time-of-day (Researcher Test 1) AMENDMENT 4 (sha e1862f35d45f) |
| 2026-12-04 | Study file | `backtests/COST-RULE-2026-12-04-0808-CEX-HASH-RESTORE-AND-LATE-EXITS.md` | mentions 1 line(s): L35; e.g. “/ timing_hour21@v1 / 993e913159847f0f9847b4892d2da94f843baf361274372c7e9bc39941a16d0f /” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-token-unlock-filter-prereg.md` | mentions 1 line(s): L16; e.g. “- Not registered anywhere else: the timing backtest batch (time-of-day, funding, macro, quiet-vol) did not inc” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | mentions 2 line(s): L45, L122; e.g. “- Cumulative disclosure for DSR (section 7.3): n_trials = 9 for the round and n_trials = 76 cumulative, built ” |
| 2026-12-04 | Research note | `raw/research/2026-12-04-dca-timing-popularity.md` | mentions 1 line(s): L119; e.g. “- **Time-of-day anecdotes** in the 7 September 2024 r/Bitcoin thread, all unsourced or short-window: "9:30–10:” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-morning-window-review.md` | mentions 1 line(s): L65; e.g. “- Defect A (stops not enforced): the fleet runs that ended 09:56 UTC and 15:00 UTC log "BLOCKED: code rules ha” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 3 line(s): L34, L53, L54; e.g. “/ time-of-day / holdout 2026-01-01..12-03, viewed in 5+ runs / path overlap /” |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-quiet-vol-breakout/README.md` | mentions 1 line(s): L3; e.g. “- Pre-registration (read-only, hashed): `test_plan.md`, `test_plan-amendment-20261203-2225.md` (byte-identical” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-time-of-day/fetch_data.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-time-of-day/results_v0_legacy.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-time-of-day/run_legacy_v0.py` |  |
| ~2026-12-04 23:14 | PREREG / plan | `backtests/2026-12-03-time-of-day/test_plan.md` | mentions 2 line(s): L1, L2; e.g. “# Test plan: time-of-day / weekday effects (BTC-USD, ETH-USD, Coinbase hourly)” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 1 line(s): L21; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-_batch/test_plan-COMMON.md` | mentions 1 line(s): L45; e.g. “Per folder: code, data_source.md, results.md, results.json (Lead Brain dashboard schema copied from 2026-12-03-tim” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-quiet-vol-breakout/results.md` | mentions 1 line(s): L3; e.g. “Run 2026-12-04 05:28 UTC. Pre-registration `test_plan.md` + `test_plan-amendment-20261203-2225.md` + `test_pla” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-quiet-vol-breakout/test_plan.md` | mentions 2 line(s): L8, L29; e.g. “Coinbase Exchange hourly candles (cached copy of `2026-12-03-time-of-day/data`, 2018-01-01..2026-12-03; analys” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-time-of-day/bt_common.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-time-of-day/bt_stats.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-time-of-day/cost_model.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-time-of-day/data/` | 3 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-time-of-day/exports/` | 22 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-time-of-day/results.json` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-time-of-day/results.md` | listed in the catalog (results_path); mentions 3 line(s): L1, L6, L22; e.g. “# Results (v1, spec-locked): time-of-day / weekday direction, BTC-USD and ETH-USD” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-time-of-day/results_v0_legacy.md` | mentions 2 line(s): L1, L6; e.g. “# Results: time-of-day / weekday effects (Coinbase hourly BTC-USD, ETH-USD)” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-time-of-day/run.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-time-of-day/run_amend3.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-time-of-day/run_backtest.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-time-of-day/tables_v0_legacy/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/timing_hour21.md` | listed in the catalog (prereg_path); spec file; mentions 2 line(s): L1, L18; e.g. “# Pre-registration: timing_hour21 v1 (experimental, segment cex)” |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-07-sweep-data/smu-rr-dissertation-full.md` | mentions 4 line(s): L168, L1261, L1286, L3015; e.g. “A.5 Daily Observation Time and Time-of-Day Robustness .” |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-verdict-wording-corrections.md` | mentions 1 line(s): L53; e.g. “- **Research or engineering "do not use" (not a venue/token prefer-or-avoid list):** stale blog/landing-page c” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | mentions 1 line(s): L301; e.g. “- Time-of-day: hour-cell tables only” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | mentions 1 line(s): L467; e.g. “**Next block starts at M-0084** (the next tested method after M-0082 in catalog order, Hour-of-day directional” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 3 line(s): L139, L149, L151; e.g. “### Hour-of-day pool HR-* (how published sources run time-of-day and weekday rules)” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 3 line(s): L10, L11, L26; e.g. “/ 2026-12-04 05:28 UTC / Time-of-day direction v1 (BTC-USD; primary A_utc14; BUS/KT1) / 2026-12-03-time-of-day” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L29; e.g. “/ 19 / M-0084-T3 / M-0084 / Hour-of-day directional entry / tested / single cell (Researcher label kept: M-008” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L24; e.g. “- M-0084 Hour-of-day directional entry (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-EVENT.md` | mentions 4 line(s): L6, L7, L13, L15; e.g. “### M-0084-T3 (parent M-0084 Hour-of-day directional entry)” |
| ~2026-12-06 18:31 | README | `backtests/2026-12-03-time-of-day/README.md` | listed in the catalog (prereg_path); mentions 1 line(s): L1; e.g. “# Time-of-day / weekday direction (Researcher spec Test 1), BTC-USD and ETH-USD” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 14 line(s): L15, L17, L24, L33, L474, L514 (+8 more); e.g. “- Source: raw/research/2026-12-03-timing-time-of-day-sessions.md” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | mentions 1 line(s): L50; e.g. “/ timing_hour21 / experimental / BTC/ETH/SOL long 21:00→23:00 UTC (rejected for money; paper test) /” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L31; e.g. “/ 19 / M-0084-T3 / M-0084 / Hour-of-day directional entry / tested / single cell (Researcher label kept: M-008” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L26; e.g. “- M-0084 Hour-of-day directional entry (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-EVENT.md` | mentions 4 line(s): L8, L9, L16, L18; e.g. “### M-0084-T3 (parent M-0084 Hour-of-day directional entry)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L408, L1206, L1207, L1208, L1304; e.g. “- **Synopsis:** A pre-registered batch of popular screens (Batch 07) all failed at the Kraken cost and at a 0.” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 3 line(s): L130, L131, L633; e.g. “/ M-0084 / Hour-of-day directional entry / tested / The pre-registered holdout did not pass. 337 trades; win r” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L31; e.g. “/ 19 / M-0084-T3 / M-0084 / Hour-of-day directional entry / tested / single cell (Researcher label kept: M-008” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L26; e.g. “- M-0084 Hour-of-day directional entry (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md` | mentions 4 line(s): L8, L9, L16, L18; e.g. “### M-0084-T3 (parent M-0084 Hour-of-day directional entry)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L151; e.g. “/ M-0084 / Hour-of-day directional entry / tested / tested, but its own harness reports per-trade returns / po” |

Trail size: 92 items. FINDINGS.md conclusion IDs mentioning this method: C-15.

By type: Amendment / addendum ×10; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×4; Overseer review / clearance ×10; PREREG / plan ×8; PREREG-LOG row ×2; PREREG-LOG: amendment ×4; README ×3; Research note ×7; Results ×6; Study file ×33; Study folder (grouped) ×3.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
