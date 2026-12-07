# M-0092 Quiet-vol 4h breakout

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **tested**

## CFO's note

This rule looks for a 4-hour breakout after a stretch of unusually quiet volatility. The idea is that a tight, quiet range often precedes a larger move, and the break of that range might be tradable. The set-aside check did not pass: only 18 trades, a 27.8% win rate, and a return of about −21%, a bit worse than buy-and-hold at about −18% in that comparison. There were too few trades to tell much, and it still did not pass.

| Field | Detail |
|---|---|
| Also known as | quiet-vol-breakout |
| What it is | A 4-hour breakout after a quiet-volatility stretch. |
| Where the idea came from | Quiet-then-breakout timing. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | Dec 3, 2026 |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-quiet-vol-breakout/README.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** underpowered (n=18)
- **In plain words:** The pre-registered holdout did not pass. 18 trades; win rate 27.8%; return −21.16%; buy-and-hold −17.57%; drawdown −21.85%; Sharpe −1.24; t=−2.09.
- **On disk now (backtests/2026-12-03-quiet-vol-breakout):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-quiet-vol-breakout/results.md; results.json
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-quiet-vol-breakout/results.md</summary>

# Results (v1): quiet-volatility 4h breakouts, BTC-USD and ETH-USD (RohOnChain question c)

Run 2026-12-04 05:28 UTC. Pre-registration `test_plan.md` + `test_plan-amendment-20261203-2225.md` + `test_plan-amendment-20261203-2252.md` (Amendment 3 is the quiet-vol-specific cost restatement and Overseer 2 fixes; Amendment 2 was a byte-identical copy of the time-of-day amendment and is left unedited) + `test_plan-amendment-20261203-2259.md` (Amendment 4: Overseer 1 and Overseer 3; hashes in `../PREREG-LOG.md`). This folder has no `results_v0_legacy.*`; the copied v0-legacy disclosure is retracted by Amendment 3. **Entry verdict: REJECT (status rejected-for-money; insufficient sample, unproven). No paper promotion. Overseer 1 and Overseer 3.**


## Headline (Amendment 3)
Entry verdict: **REJECT** (status `rejected-for-money`). The correct label is **insufficient sample (unproven)**: holdout n is below 100 (BTC 18, ETH 22); BTC holdout net is also negative at the 70 bps pass/fail cost and at the 14 bps sensitivity. ETH holdout gross was positive, so a small positive gross is not excluded; the result is under-powered, not a disproof. Development / IS stats are now also in `results.json` (copied from already-published figures; no new holdout evaluation).

The holdout was viewed twice. `debug_placeholder_cost/results_run2.*` (mtime 22:27:19 MST) used the measured cost model and was misfiled as a placeholder run; the final `results.json` is 22:28:23 MST and differs mainly in the Holm-over-4 block. That intermediate is now at `_archive/2026-12-03-not-results/quiet-vol-breakout/real-cost-intermediate-2026-12-03-2227MST/`. Any later retest needs a fresh preregistration, at least 100 trades, and forward data only; this holdout is burned.

S_BA14 (Binance.US Advanced 14 bps RT) net mean and t are shown beside the pass/fail rows so the FAIL is visible at the adopted Advanced default, not only at the 70 bps floor. S_BA14 is sensitivity only and never decides pass/fail. Coinbase Advanced Intro 0.50%/0.90% is verified (snapshots `2026-12-03-2222MST-coinbase_fees.txt` sha256 10362695…3b91 and `2026-12-03-2258MST-coinbase-advanced-vip.html`). Official Binance.US and Kraken Pro T1 fee pages were snapped 22:58 MST. The 70 bps floor is unchanged. Cell-level tables and the stored equity curve are under `exports/`; trade-level series were not recomputed and are noted for the next rerun. No paper promotion.

Long-only quiet breakouts, chosen L (BTC L=20, ETH L=10):

| asset | L | segment | n | gross bps | BUS net bps | BUS t | S_BA14 net bps (sensitivity) | S_BA14 t (sensitivity) | KT1 net bps | KT1 t | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC | 20 | development (first 70%) | 33 | 147.3 | 77.3 | 0.86 | 133.3 | 1.49 | -17.7 | -0.20 | (tuning sample) |
| BTC | 20 | holdout (last 30%) | 18 | -58.0 | -128.0 | -2.09 | -72.0 | -1.17 | -223.0 | -3.63 | REJECT (insufficient sample, unproven) |
| ETH | 10 | development (first 70%) | 46 | 71.2 | 1.2 | 0.02 | 57.2 | 0.72 | -91.4 | -1.15 | (tuning sample) |
| ETH | 10 | holdout (last 30%) | 22 | 53.6 | -16.4 | -0.25 | 39.6 | 0.60 | -109.0 | -1.67 | REJECT (insufficient sample, unproven) |

## Hypothesis and source
Breakouts that occur after the quietest 10% of volatility continue after costs and beat breakouts when volatility is not quiet. Source: RohOnChain pre-registered questions, `references/2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md`, batch 05.

## Data, venue, costs
Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{BTC-USD,ETH-USD}/candles?granularity=3600`, 2018-01-01..2026-12-03, resampled to 4h bars at 00/04/08/12/16/20 UTC (a bar needs 4 hourly bars); analysis from 2019-01-01 (17364 bars). No Binance data. Deviation: spec venue Binance.US not used for prices.
**venue**: Coinbase prices (proxy). **cost_model** measured 2026-12-03T22:18:27.479971-07:00. Pass/fail cost (COST AMENDMENT 2) = max(taker fee both legs + measured p90 spread + 2 x p90 slippage at $10k [Kraken book], 0.70% RT): BUS (Binance.US 0.04% RT fee) and KT1 (Kraken T1 1.60% RT fee); 2x hurdle on top; sensitivity rows never decide pass/fail.

| asset | row | fee RT bps | measured spread + 2 x slippage bps | pass/fail RT bps (after 70 floor) | 2x hurdle bps |
|---|---|---|---|---|---|
| BTC | BUS | 4.0 | 4.956 | 70.00 | 140.00 |
| BTC | KT1 | 160.0 | 4.956 | 164.96 | 329.91 |
| ETH | BUS | 4.0 | 2.596 | 70.00 | 140.00 |
| ETH | KT1 | 160.0 | 2.596 | 162.60 | 325.19 |

Rule: quiet = std of the last 20 4h log returns ranked (mid-rank) within the previous 2,190 bars' values (>= 500 prior values), rank <= 10%. Breakout at close of bar t: close above the max high (long) / below the min low (short) of the previous L bars. Entry at open of t+1; exit after 12 bars or at the open after an opposite raw breakout; one position at a time. L in {10,20,40} chosen on the first 70% by max net t (BUS, long-only, quiet, >= 30 trades); last 30% run once. Control = same rule on non-quiet bars. Placebo = random long entries over all holdout bars (same count, 12-bar hold, 5,000 draws). Sharpe = daily closed-trade equity x sqrt(365).

## BTC-USD
Development: 2019-01-01 to 2024-07-18 19:12 UTC; holdout 2024-07-18 19:12 UTC to 2026-12-04.

Tuning (BUS, long-only, quiet, development): L=10: n=48, net mean -1.3 bps, t -0.02; L=20: n=33, net mean 77.3 bps, t 0.86; L=40: n=19, net mean 120.0 bps, t not measured. **Chosen L = 20.**

| mode | group | row | segment | n | gross bps | net bps | net t | week-block CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| long-only (primary) | quiet | BUS | development | 33 | 147.3 | 77.3 | 0.86 | -85.3 to 263.2 | 51.5% | 23.8% | -18.3% | 0.37 |
| long-only (primary) | quiet | BUS | holdout | 18 | -58.0 | -128.0 | -2.09 | -241.5 to 6.1 | 27.8% | -21.2% | -21.9% | -1.24 |
| long-only (primary) | quiet | KT1 | development | 33 | 147.3 | -17.7 | -0.20 | -180.2 to 168.2 | 39.4% | -9.5% | -29.2% | -0.08 |
| long-only (primary) | quiet | KT1 | holdout | 18 | -58.0 | -223.0 | -3.63 | -336.4 to -88.9 | 11.1% | -33.8% | -33.8% | -1.83 |
| long-only (primary) | notquiet | BUS | development | 265 | 48.9 | -21.1 | -0.68 | -82.5 to 37.2 | 43.8% | -59.3% | -78.2% | -0.29 |
| long-only (primary) | notquiet | BUS | holdout | 111 | -15.6 | -85.6 | -2.77 | -139.0 to -29.1 | 36.0% | -63.7% | -68.6% | -1.75 |
| long-only (primary) | notquiet | KT1 | development | 265 | 48.9 | -116.1 | -3.72 | -177.5 to -57.7 | 34.3% | -96.8% | -96.9% | -1.55 |
| long-only (primary) | notquiet | KT1 | holdout | 111 | -15.6 | -180.5 | -5.85 | -233.9 to -124.1 | 23.4% | -87.5% | -87.5% | -3.38 |
| long+short (secondary) | quiet | BUS | development | 58 | 72.7 | 2.7 | 0.04 | -125.2 to 133.6 | 37.9% | -5.3% | -28.9% | 0.02 |
| long+short (secondary) | quiet | BUS | holdout | 31 | 18.5 | -51.5 | -1.02 | -142.8 to 57.6 | 38.7% | -15.8% | -24.4% | -0.66 |
| long+short (secondary) | quiet | KT1 | development | 58 | 72.7 | -92.3 | -1.39 | -220.2 to 38.7 | 29.3% | -45.6% | -52.4% | -0.58 |
| long+short (secondary) | quiet | KT1 | holdout | 31 | 18.5 | -146.4 | -2.89 | -237.8 to -37.3 | 22.6% | -37.5% | -40.4% | -1.69 |
| long+short (secondary) | notquiet | BUS | development | 458 | 16.3 | -53.7 | -2.13 | -106.7 to -1.8 | 41.9% | -95.7% | -96.2% | -0.90 |
| long+short (secondary) | notquiet | BUS | holdout | 206 | -11.8 | -81.8 | -3.55 | -128.2 to -37.4 | 35.9% | -83.6% | -85.0% | -2.26 |
| long+short (secondary) | notquiet | KT1 | development | 458 | 16.3 | -148.7 | -5.90 | -201.6 to -96.8 | 32.1% | -99.9% | -99.9% | -2.44 |
| long+short (secondary) | notquiet | KT1 | holdout | 206 | -11.8 | -176.8 | -7.67 | -223.1 to -132.3 | 24.8% | -97.7% | -97.7% | -4.51 |

Quiet minus not-quiet control, holdout, mean net bps per trade (week-block bootstrap 95% CI):
| mode | row | n quiet | n control | difference bps | 95% CI |
|---|---|---|---|---|---|
| long | BUS | 18 | 111 | -42.4 | -159.7 to 82.6 |
| long | KT1 | 18 | 111 | -42.4 | -156.6 to 76.9 |
| ls | BUS | 31 | 206 | 30.4 | -63.7 to 133.4 |
| ls | KT1 | 31 | 206 | 30.4 | -62.6 to 128.8 |

Buy-and-hold over the holdout (no cost): -16.99%. Holdout placebo p (random long entries): 0.782.


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0092.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Built from the study's own per-segment summary rows (trade count and mean gross bps per trade), not from a per-trade file (none was kept); a mean minus a flat fee is exact for every trade that pays the fee. Source: `backtests/2026-12-03-quiet-vol-breakout/exports/BTC_USD.csv` and `ETH_USD.csv`, rows mode = long-only (primary), row = KT1 (read only). The long+short secondary rows are NOT EXECUTABLE BY the Owner and are left out.

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

| cell (long-only primary) | trades | before fees | team KT1 row (Kraken 160 bps + measured spread, 70 bps floor) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC quiet / development | 33 | +1.473% | -0.177% | +1.433% | -0.127% | -0.327% | -0.527% | -0.927% |
| BTC quiet / holdout | 18 | -0.580% | -2.230% | -0.620% | -2.180% | -2.380% | -2.580% | -2.980% |
| BTC notquiet / development | 265 | +0.489% | -1.161% | +0.449% | -1.111% | -1.311% | -1.511% | -1.911% |
| BTC notquiet / holdout | 111 | -0.156% | -1.805% | -0.196% | -1.756% | -1.956% | -2.156% | -2.556% |
| ETH quiet / development | 46 | +0.712% | -0.914% | +0.672% | -0.888% | -1.088% | -1.288% | -1.688% |
| ETH quiet / holdout | 22 | +0.536% | -1.090% | +0.496% | -1.064% | -1.264% | -1.464% | -1.864% |
| ETH notquiet / development | 378 | +0.615% | -1.011% | +0.575% | -0.985% | -1.185% | -1.385% | -1.785% |
| ETH notquiet / holdout | 157 | -0.359% | -1.984% | -0.399% | -1.959% | -2.159% | -2.359% | -2.759% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (study data starts 2019-01-01)

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0092.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the quiet-vol breakout study kept per-segment summary rows and a holdout-period equity curve only (`exports/equity_curve.csv` starts 2024-07-18), with no per-trade dates (Dec 5 regime REPORT).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-quiet-vol-breakout/test_plan-amendment-20261203-2225.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-quiet-vol-breakout/test_plan-amendment-20261203-2252.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-quiet-vol-breakout/test_plan-amendment-20261203-2259.md` | mentions 2 line(s): L1, L8; e.g. “# AMENDMENT 4 (2026-12-03 22:59 MST) to test_plan.md: Overseer 1 and Overseer 3 fixes (quiet-vol 4h breakout)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-timing-batch-verdict.md` | mentions 1 line(s): L158; e.g. “## 4) Quiet-vol 4h breakout — REJECT” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-timing-backtests-review.md` | mentions 2 line(s): L9, L39; e.g. “- <brain-root>/backtests/2026-12-03-quiet-vol-breakout/ (results.md, results.json, test_plan.md, a” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-timing-backtests-review.md` | mentions 3 line(s): L5, L16, L125; e.g. “- Scope: `<brain-root>/backtests/2026-12-03-{time-of-day, macro-fomc-cpi-nfp, funding-rate-windows” |
| 2026-12-03 22:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L34` | quiet-volatility 4h breakout (RohOnChain c) (sha 5f91007d5cb8) |
| 2026-12-03 22:21 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L46` | quiet-volatility 4h breakout (RohOnChain c) AMENDMENT 2 (sha e0edf0411035) |
| 2026-12-03 22:53 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L69` | quiet-volatility 4h breakout (RohOnChain c) AMENDMENT 3 (sha 3aebf69f599a) |
| 2026-12-03 23:00 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L74` | quiet-volatility 4h breakout (RohOnChain c) AMENDMENT 4 (sha 4f8ce6497dae) |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-quiet-vol-breakout/README.md` | listed in the catalog (prereg_path); mentions 1 line(s): L5; e.g. “- Amendment 4: `test_plan-amendment-20261203-2259.md` (hashes in `../PREREG-LOG.md`). Label: insufficient samp” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-quiet-vol-breakout/fetch_data.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-quiet-vol-breakout/run_backtest.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-quiet-vol-breakout/bt_common.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-quiet-vol-breakout/bt_stats.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-quiet-vol-breakout/cost_model.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-quiet-vol-breakout/data/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-quiet-vol-breakout/exports/` | 13 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-quiet-vol-breakout/results.json` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-quiet-vol-breakout/results.md` | listed in the catalog (results_path); mentions 1 line(s): L9; e.g. “The holdout was viewed twice. `debug_placeholder_cost/results_run2.*` (mtime 22:27:19 MST) used the measured c” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-quiet-vol-breakout/run.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-quiet-vol-breakout/run_legacy_helpers.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-quiet-vol-breakout/test_plan.md` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 2 line(s): L271, L557; e.g. “### M-0092 Quiet-vol 4h breakout” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 16:19 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-COMMON.md` | mentions 1 line(s): L77; e.g. “/ M-0092 quiet-vol 4h breakout / yes / breakout idea; different rule /” |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 3 line(s): L18, L19, L26; e.g. “/ 2026-12-04 05:28 UTC / Quiet-vol 4h breakout long-only L=20 (BTC; BUS/KT1) / 2026-12-03-quiet-vol-breakout /” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L32; e.g. “/ 22 / M-0092-T7 / M-0092 / Quiet-vol 4h breakout / tested / single cell (Researcher label kept: M-0092-T7); T” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L27; e.g. “- M-0092 Quiet-vol 4h breakout (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-EVENT.md` | mentions 2 line(s): L24, L25; e.g. “### M-0092-T7 (parent M-0092 Quiet-vol 4h breakout)” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L87, L94; e.g. “### Quiet-vol 4h breakout” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L34; e.g. “/ 22 / M-0092-T7 / M-0092 / Quiet-vol 4h breakout / tested / single cell (Researcher label kept: M-0092-T7); T” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L29; e.g. “- M-0092 Quiet-vol 4h breakout (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-EVENT.md` | mentions 2 line(s): L27, L28; e.g. “### M-0092-T7 (parent M-0092 Quiet-vol 4h breakout)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1215, L1304; e.g. “/ Timing / Quiet-vol 4h breakout / doesn't / The pre-registered holdout did not pass. 18 trades; win rate 27.8” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L135, L641; e.g. “/ M-0092 / Quiet-vol 4h breakout / tested; underpowered (n=18) / The pre-registered holdout did not pass. 18 t” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L34; e.g. “/ 22 / M-0092-T7 / M-0092 / Quiet-vol 4h breakout / tested / single cell (Researcher label kept: M-0092-T7); T” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L29; e.g. “- M-0092 Quiet-vol 4h breakout (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md` | mentions 2 line(s): L27, L28; e.g. “### M-0092-T7 (parent M-0092 Quiet-vol 4h breakout)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L159; e.g. “/ M-0092 / Quiet-vol 4h breakout / tested / tested, but its own harness reports per-trade returns / pooled sta” |
| ~2026-12-06 18:48 | Results | `backtests/2026-12-06-sa-blocks-backfill/results.md` | mentions 1 line(s): L32; e.g. “`backtests/lookback-2026/ten-year/dca/outputs/*_ten_year_pf_daily.csv`; `backtests/lookback-2026/ten-year/outp” |

Trail size: 43 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×3; Overseer review / clearance ×3; PREREG / plan ×5; PREREG-LOG row ×1; PREREG-LOG: amendment ×3; README ×1; Results ×4; Study file ×16; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
