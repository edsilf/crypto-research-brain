# M-0093 Stablecoin supply growth

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **tested**

## CFO's note

This rule trades Bitcoin when stablecoin supply is growing, on the idea that more “dry powder” on-chain may support risk-taking. The set-aside check failed after fees and had only 28 trades, too few to judge well. After typical exchange costs the later stretch was clearly negative, and this version was shelved as a money-making arm. A later filter-only idea on the same theme is M-0104, which also has not been measured. This hasn't worked in the small sample we have.

| Field | Detail |
|---|---|
| Also known as | b07-stablecoin-supply; USDC_BTC; F2 |
| What it is | Batch 07: trade Bitcoin from stablecoin-supply growth (primary USDC_BTC). |
| Where the idea came from | Stablecoin-supply expansion as a risk-on flag. |
| Suggested by | Dec 3 Batch 07 |
| Pre-registered / locked | Batch 07 common plan; later F2 shelved as a money arm; a single-filter F2 withdrawn amendment exists |
| Run dates | Dec 3, 2026 (holdout spent; recosted once, not re-run) |
| PREREG file(s) | backtests/2026-12-03-b07-_batch/ (COMMON plan); backtests/preregs/2026-12-04-stablecoin-supply-btc-filter-prereg.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** insufficient sample (n=28)
- **In plain words:** Failed the pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. Holdout n=28, gross −53.33 bps, net Kraken PF −218.29 bps (t −1.73), Holm p=1.0. Verdict: FAIL (insufficient sample). F2 (this primary) is SHELVED as a money arm. A later BTC stablecoin-supply filter prereg is listed as not enough data (M-0108).
- **On disk now (backtests/2026-12-03-b07-stablecoin-supply):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; backtests/2026-12-03-b07-stablecoin-supply/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-03-b07-_batch/B07-SUMMARY.md</summary>

**B07-SUMMARY.md › Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)**

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | b07-stablecoin-supply | USDC_BTC | 28 | -53.33 | -123.33 (−0.98) | -67.33 (14; t −0.53) | -218.29 (−1.73) | 1.0 | FAIL (insufficient sample). F2 (this primary) is SHELVED as a money arm. |

**B07-SUMMARY.md › (I) Tests ran on the draft spec, not the frozen file**

- Item 1: frozen = one BTC-only filter on total stablecoin supply with extra lag and a stop; tested = 9-variant family, primary USDC_BTC, no stop.


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0093.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-stablecoin-supply/exports/trades_all_variants.csv` (read only).

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

| variant | trades | before fees | team cost row (study PF row, 160.0 to 165.0 bps round trip) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| total_BTC / fit | 81 | +3.083% | +1.434% | +3.043% | +1.483% | +1.283% | +1.083% | +0.683% |
| total_BTC / holdout | 33 | +1.540% | -0.109% | +1.500% | -0.060% | -0.260% | -0.460% | -0.860% |
| total_ETH / fit | 81 | +4.165% | +2.539% | +4.125% | +2.565% | +2.365% | +2.165% | +1.765% |
| total_ETH / holdout | 33 | +2.689% | +1.063% | +2.649% | +1.089% | +0.889% | +0.689% | +0.289% |
| total_SOL / fit | 53 | +3.057% | +1.457% | +3.017% | +1.457% | +1.257% | +1.057% | +0.657% |
| total_SOL / holdout | 20 | +1.344% | -0.256% | +1.304% | -0.256% | -0.456% | -0.656% | -1.056% |
| USDT_BTC / fit | 86 | +3.589% | +1.939% | +3.549% | +1.989% | +1.789% | +1.589% | +1.189% |
| USDT_BTC / holdout | 26 | +2.288% | +0.638% | +2.248% | +0.688% | +0.488% | +0.288% | -0.112% |
| USDT_ETH / fit | 86 | +3.469% | +1.843% | +3.429% | +1.869% | +1.669% | +1.469% | +1.069% |
| USDT_ETH / holdout | 26 | +2.501% | +0.875% | +2.461% | +0.901% | +0.701% | +0.501% | +0.101% |
| USDT_SOL / fit | 47 | -0.241% | -1.841% | -0.281% | -1.841% | -2.041% | -2.241% | -2.641% |
| USDT_SOL / holdout | 17 | +0.593% | -1.007% | +0.553% | -1.007% | -1.207% | -1.407% | -1.807% |
| USDC_BTC / fit | 80 | +3.299% | +1.649% | +3.259% | +1.699% | +1.499% | +1.299% | +0.899% |
| USDC_BTC / holdout | 28 | -0.533% | -2.183% | -0.573% | -2.133% | -2.333% | -2.533% | -2.933% |
| USDC_ETH / fit | 80 | +4.601% | +2.975% | +4.561% | +3.001% | +2.801% | +2.601% | +2.201% |
| USDC_ETH / holdout | 28 | -0.101% | -1.727% | -0.141% | -1.701% | -1.901% | -2.101% | -2.501% |
| USDC_SOL / fit | 58 | +2.632% | +1.032% | +2.592% | +1.032% | +0.832% | +0.632% | +0.232% |
| USDC_SOL / holdout | 19 | -0.502% | -2.102% | -0.542% | -2.102% | -2.302% | -2.502% | -2.902% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0093.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-stablecoin-supply/exports/trades_all_variants.csv` (read only). Rule: REGIME-RULE view 1, coin label on the entry day (UTC). The Dec 5 regime report pooled all variants into one row (`findings/market-regimes/tables/by_regime.csv`); this file splits them.

| variant | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| total_BTC / fit | Rising | 53 | +3.34% | +1.69% | 49.1% |  |
| total_BTC / fit | Sideways | 20 | +3.11% | +1.47% | 40.0% | too few to judge (under 30) |
| total_BTC / fit | Falling | 8 | +1.29% | -0.36% | 50.0% | too few to judge (under 30) |
| total_BTC / holdout | Rising | 14 | -0.18% | -1.83% | 21.4% | too few to judge (under 30) |
| total_BTC / holdout | Sideways | 16 | +2.25% | +0.60% | 37.5% | too few to judge (under 30) |
| total_BTC / holdout | Falling | 3 | +5.80% | +4.15% | 66.7% | too few to judge (under 30) |
| total_ETH / fit | Rising | 54 | +4.29% | +2.66% | 48.1% |  |
| total_ETH / fit | Sideways | 19 | +2.62% | +1.00% | 57.9% | too few to judge (under 30) |
| total_ETH / fit | Falling | 8 | +7.01% | +5.38% | 62.5% | too few to judge (under 30) |
| total_ETH / holdout | Rising | 18 | +1.69% | +0.06% | 27.8% | too few to judge (under 30) |
| total_ETH / holdout | Sideways | 8 | +4.40% | +2.78% | 62.5% | too few to judge (under 30) |
| total_ETH / holdout | Falling | 7 | +3.31% | +1.68% | 57.1% | too few to judge (under 30) |
| total_SOL / fit | Rising | 30 | +5.49% | +3.89% | 50.0% |  |
| total_SOL / fit | Sideways | 16 | -0.94% | -2.54% | 31.2% | too few to judge (under 30) |
| total_SOL / fit | Falling | 6 | +2.54% | +0.94% | 33.3% | too few to judge (under 30) |
| total_SOL / fit | Unlabeled | 1 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |
| total_SOL / holdout | Rising | 10 | +0.51% | -1.09% | 30.0% | too few to judge (under 30) |
| total_SOL / holdout | Sideways | 6 | +1.54% | -0.06% | 83.3% | too few to judge (under 30) |
| total_SOL / holdout | Falling | 4 | +3.14% | +1.54% | 50.0% | too few to judge (under 30) |
| USDT_BTC / fit | Rising | 50 | +4.24% | +2.59% | 50.0% |  |
| USDT_BTC / fit | Sideways | 23 | +2.54% | +0.89% | 30.4% | too few to judge (under 30) |
| USDT_BTC / fit | Falling | 13 | +2.92% | +1.27% | 53.8% | too few to judge (under 30) |
| USDT_BTC / holdout | Rising | 9 | +3.22% | +1.58% | 33.3% | too few to judge (under 30) |
| USDT_BTC / holdout | Sideways | 13 | +2.30% | +0.65% | 53.8% | too few to judge (under 30) |
| USDT_BTC / holdout | Falling | 4 | +0.14% | -1.51% | 0.0% | too few to judge (under 30) |
| USDT_ETH / fit | Rising | 57 | +3.08% | +1.46% | 49.1% |  |
| USDT_ETH / fit | Sideways | 15 | +1.51% | -0.11% | 40.0% | too few to judge (under 30) |
| USDT_ETH / fit | Falling | 14 | +7.14% | +5.51% | 64.3% | too few to judge (under 30) |
| USDT_ETH / holdout | Rising | 14 | +1.48% | -0.15% | 35.7% | too few to judge (under 30) |
| USDT_ETH / holdout | Sideways | 5 | +1.48% | -0.14% | 40.0% | too few to judge (under 30) |
| USDT_ETH / holdout | Falling | 7 | +5.27% | +3.65% | 28.6% | too few to judge (under 30) |
| USDT_SOL / fit | Rising | 22 | +5.48% | +3.88% | 40.9% | too few to judge (under 30) |
| USDT_SOL / fit | Sideways | 17 | -1.88% | -3.48% | 29.4% | too few to judge (under 30) |
| USDT_SOL / fit | Falling | 7 | -11.84% | -13.44% | 28.6% | too few to judge (under 30) |
| USDT_SOL / fit | Unlabeled | 1 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |
| USDT_SOL / holdout | Rising | 8 | -2.20% | -3.80% | 12.5% | too few to judge (under 30) |
| USDT_SOL / holdout | Sideways | 5 | +3.38% | +1.78% | 60.0% | too few to judge (under 30) |
| USDT_SOL / holdout | Falling | 4 | +2.69% | +1.09% | 25.0% | too few to judge (under 30) |
| USDC_BTC / fit | Rising | 40 | +4.34% | +2.69% | 40.0% |  |
| USDC_BTC / fit | Sideways | 25 | +1.32% | -0.32% | 40.0% | too few to judge (under 30) |
| USDC_BTC / fit | Falling | 15 | +3.82% | +2.17% | 60.0% | too few to judge (under 30) |
| USDC_BTC / holdout | Rising | 12 | -1.42% | -3.07% | 0.0% | too few to judge (under 30) |
| USDC_BTC / holdout | Sideways | 10 | +0.59% | -1.06% | 20.0% | too few to judge (under 30) |
| USDC_BTC / holdout | Falling | 6 | -0.63% | -2.28% | 16.7% | too few to judge (under 30) |
| USDC_ETH / fit | Rising | 44 | +6.88% | +5.25% | 56.8% |  |
| USDC_ETH / fit | Sideways | 24 | +2.61% | +0.99% | 41.7% | too few to judge (under 30) |
| USDC_ETH / fit | Falling | 12 | +0.23% | -1.40% | 58.3% | too few to judge (under 30) |
| USDC_ETH / holdout | Rising | 16 | -0.14% | -1.77% | 37.5% | too few to judge (under 30) |
| USDC_ETH / holdout | Sideways | 2 | +10.49% | +8.87% | 50.0% | too few to judge (under 30) |
| USDC_ETH / holdout | Falling | 10 | -2.16% | -3.78% | 40.0% | too few to judge (under 30) |
| USDC_SOL / fit | Rising | 31 | +5.16% | +3.56% | 45.2% |  |
| USDC_SOL / fit | Sideways | 12 | -3.64% | -5.24% | 33.3% | too few to judge (under 30) |
| USDC_SOL / fit | Falling | 15 | +2.43% | +0.83% | 46.7% | too few to judge (under 30) |
| USDC_SOL / holdout | Rising | 8 | -1.57% | -3.17% | 37.5% | too few to judge (under 30) |
| USDC_SOL / holdout | Sideways | 4 | +5.13% | +3.53% | 50.0% | too few to judge (under 30) |
| USDC_SOL / holdout | Falling | 7 | -2.50% | -4.10% | 14.3% | too few to judge (under 30) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 2 line(s): L26, L52; e.g. “/ 1 / Stablecoin supply growth regime / measured (indirect) / yes (DefiLlama + Coinbase) / few independent reg” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 3 line(s): L44, L81, L111; e.g. “/ 1 / Stablecoin supply growth regime / SHRINK (filter/veto) / SHRINK / SHRINK (one frozen BTC-only explorator” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2342-FIT-SELECTION-ORDER.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F1-LOGGER-AND-BINANCEUS.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` | mentions 2 line(s): L1, L5; e.g. “# Batch 07 Amendment 3: F2 (USDC_BTC) is SHELVED” |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/stablecoin-supply-btc-filter-prereg-amendment-20261203-2348-SINGLE-FILTER-F2-WITHDRAWN.md` | mentions 6 line(s): L19, L21, L27, L30, L31, L32; e.g. “- **(g) is the single permitted item-1 forward filter.** The Backtester's F2 (USDC_BTC, `test_plan-FORWARD-WIN” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 3 line(s): L44, L81, L111; e.g. “/ 1 / Stablecoin supply growth regime / SHRINK (filter/veto) / SHRINK / SHRINK (one frozen BTC-only explorator” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 3 line(s): L56, L89, L99; e.g. “/ 1 / USDC_BTC / 28 trades / −123.329313 / −0.976957 /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 1 line(s): L33; e.g. “## Item 1. Stablecoin supply growth regime: SHRINK (backtest candidate, regime tag / veto only)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` | mentions 3 line(s): L44, L95, L105; e.g. “/ 1 / USDC_BTC / 28 / 28 / −53.33 / −218.29 / −1.73 / none /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 2 line(s): L23, L121; e.g. “### 1. Stablecoin supply growth regime: SHRINK” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` | mentions 3 line(s): L15, L59, L76; e.g. “/ 1 stablecoin supply (USDC_BTC) / FAIL accepted / ACCEPT as evidence / REJECT /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L40; e.g. “## 1. Stablecoin supply growth regime: SHRINK” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L76` | B07 item 1 stablecoin supply regime (sha 8bfc36cfab27) |
| 2026-12-03 23:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L90` | B07 batch AMENDMENT 1 (Kraken PF binding) (sha 52139e3f5089) |
| 2026-12-03 23:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L91` | B07 forward windows F1 depth veto, F2 item1 frozen, F3 item9, F4 item8 context (sha eba36322b078) |
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L101` | filter spec (g) item 1 frozen BTC-only total-supply filter L1/L2 m=2 (sha b2cc59e6f444) |
| 2026-12-03 23:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L103` | B07 batch AMENDMENT 2 (fit_selection.json before holdout print) (sha f0260a298095) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L114` | DATED AMENDMENT (g): Amendment to (g) BTC stablecoin-supply filter: single item-1 filter, F2 withdrawn, current Kraken-primary numbers, record-only (sha c8bd413558d9) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L116` | B07 AMENDMENT 3 F2 USDC_BTC SHELVED; (g) is the single item-1 forward filter (sha c83e166b1e7a) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L119` | B07 AMENDMENT 4 F1: Binance.US depth descriptive only (not a veto yet); logger 72h stop removed; gap checks (sha 908a07b2ec61) |
| 2026-12-03 23:53 | PREREG-LOG row | `backtests/PREREG-LOG.md#L121` | item 1 trial log: 9 historical variants + F2 (shelved) + L1/L2; Holm for (g) stays m=2 (sha be3a05124ab3) |
| 2026-12-04 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv.bak-20261204-notes` |  |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 2 line(s): L21, L24; e.g. “/ stablecoin-supply-btc-filter (differs from the Backtester's F2, which is the USDC_BTC variant) / top-tercile” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-stablecoin-supply-btc-filter-prereg.md` | listed in the catalog (prereg_path); mentions 4 line(s): L18, L20, L26, L31; e.g. “/ Backtester's historical test (9 variants: total/USDT/USDC supply x BTC/ETH/SOL; entry top tercile of trailin” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` | mentions 6 line(s): L28, L85, L106, L108, L134, L140; e.g. “- (g): results already existed before 23:36 (b07-stablecoin-supply results.md final at 23:33 MST, 9 variants, ” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 6 line(s): L6, L62, L64, L66, L117, L129; e.g. “independence: verdicts on these preregs formed before reading any other overseer's ruling on them. Prior batch” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-morning-window-review.md` | mentions 1 line(s): L32; e.g. “- (g) numbers re-checked against `b07-stablecoin-supply/results.md`: USDC_BTC holdout n 28, gross -53.33, net ” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` | mentions 2 line(s): L51, L55; e.g. “### Q3. Single permitted item-1 forward filter: (g). F2 (USDC_BTC) is shelved, not run as a parallel arm.” |
| 2026-12-04 12:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L152` | SIDECAR: depth10_log.csv # disclosure lines moved to depth10_log.notes.md (sha 88dcaa3e157d) |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-b07-_batch/archived-spec/README.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07port.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.dryrun.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-stablecoin-supply/item1_trial_log.md` | mentions 2 line(s): L6, L7; e.g. “1. Nine historical variants already scored on the spent batch-07 holdout (total_BTC, total_ETH, total_SOL, USD” |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-stablecoin-supply/results.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-stablecoin-supply/run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-stablecoin-supply/run_PF70_superseded.log` |  |
| ~2026-12-04 23:14 | PREREG / plan | `backtests/2026-12-03-b07-stablecoin-supply/test_plan.md` | mentions 1 line(s): L1; e.g. “# B07 item 1: stablecoin supply growth regime (pre-registration)” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 2 line(s): L26, L52; e.g. “/ 1 / Stablecoin supply growth regime / measured (indirect) / yes (DefiLlama + Coinbase) / few independent reg” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | listed in the catalog (results_path); spec file; mentions 3 line(s): L6, L25, L55; e.g. “/ 1 / b07-stablecoin-supply / USDC_BTC / 28 / -53.33 / -123.33 (−0.98) / -67.33 (14; t −0.53) / -218.29 (−1.73” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/SHA256SUMS.txt` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/b07lib.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/batch_holm.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/batch_holm.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_edgar.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_kraken_trades.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_other.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_prices.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.dryrun.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.pid` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md` |  |
| ~2026-12-04 23:15 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py.pre-amendment-4` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-_batch/test_plan-COMMON.md` | spec file |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-_batch/test_plan-FORWARD-WINDOWS.md` | mentions 1 line(s): L9; e.g. “- Frozen rule = item 1 primary as selected on fit (USDC_BTC: USDC supply 7d change, top tercile of trailing 36” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-stablecoin-supply/data_source.md` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-b07-stablecoin-supply/exports/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-stablecoin-supply/fit_selection.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-stablecoin-supply/results.md` | listed in the catalog (results_path); mentions 5 line(s): L1, L3, L5, L37, L53; e.g. “# B07 item 1: stablecoin supply growth regime (long-only, daily)” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-stablecoin-supply/results_PF70_superseded.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-stablecoin-supply/run.py` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | mentions 1 line(s): L6; e.g. “/ 1 / Stablecoin supply growth regime / SHRINK (filter/veto) / SHRINK / SHRINK (one frozen BTC-only explorator” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 1 line(s): L28; e.g. “/ Stablecoin supply growth / — / — / +4.15 / +2.52 / +7.64 / +6.01 / -6.60 / -8.22 / +3.34 / +1.71 / +0.03 / -” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 3 line(s): L10, L55, L99; e.g. “/ Stablecoin supply growth / Dec 3 screens / 490 / +3.57% / +1.95% / +3.47% / 43% / n/a (unsized screen) / 46%” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 7 line(s): L52, L63, L86, L133, L154, L199 (+1 more); e.g. “- Stablecoin supply growth: +1.9% (490)” |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 5 line(s): L21, L78, L294, L296, L569; e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L27; e.g. “/ 2026-12-03 23:33 MST / B07 item 1: stablecoin supply growth regime (long-only, daily) / 2026-12-03-b07-stabl” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L46; e.g. “- M-0093 Stablecoin supply growth (tested): T1 to T5 dropped (data lack)” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 3 line(s): L324, L426, L459; e.g. “### Stablecoin supply growth” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L48; e.g. “- M-0093 Stablecoin supply growth (tested): T1 to T5 dropped (data lack)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1242, L1304; e.g. “/ Other / Stablecoin supply growth / doesn't / Failed its pre-registered holdout at the Kraken Pro cost and at” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L141, L642; e.g. “/ M-0093 / Stablecoin supply growth / tested; insufficient sample (n=28) / Failed the pre-registered holdout a” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L48; e.g. “- M-0093 Stablecoin supply growth (tested): T1 to T5 dropped (data lack)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L160; e.g. “/ M-0093 / Stablecoin supply growth / tested / tested, but its own harness reports per-trade returns / pooled ” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 94 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×6; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×2; Overseer review / clearance ×11; PREREG / plan ×5; PREREG-LOG row ×6; PREREG-LOG: amendment ×5; README ×1; Research note ×2; Results ×5; Study file ×46; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
