# M-0097 15-minute reversal after taker flow

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **tested**

## CFO's note

This rule buys the next 15-minute bar after a down or heavy-sell candle, on the idea that a burst of selling might be overdone and snap back. The main Solana version had a very large number of trades (about 13,724 in the later stretch) and lost money after fees, ending at a total loss on the official cost row. This hasn't worked so far, and the large sample makes that loss hard to dismiss as bad luck from a handful of trades.

| Field | Detail |
|---|---|
| Also known as | b07-15m-reversal; U_SOL; U/T arms |
| What it is | Batch 07: long the next 15-minute bar after a down / taker-sell candle. |
| Where the idea came from | Short-horizon reversal after selling pressure. |
| Suggested by | Dec 3 Batch 07 |
| Pre-registered / locked | Batch 07 plan |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-b07-_batch/ |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** U arms are large-n; T arms are smaller and used shortened windows
- **In plain words:** FAIL. Primary U_SOL holdout n=13,724, net Kraken PF −159.84 bps (t −482.75), Holm p=1.0. Fit and holdout total % both −100.00 at PF. Net ≤ 0 at PF, 2x and 14/18 bps on all arms (not at 4 bps for T_ETH / T_SOL, which are not primaries). Maker-limit variant not measured.
- **On disk now (backtests/2026-12-03-b07-15m-reversal):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; backtests/2026-12-03-b07-15m-reversal/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-03-b07-_batch/B07-SUMMARY.md</summary>

**B07-SUMMARY.md › Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)**

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 6 | b07-15m-reversal | U_SOL (no-filter arm) | 13724 | 0.16 | -69.84 (−210.93) | -17.84 (18; t −53.87) | -159.84 (−482.75) | 1.0 | FAIL. Net ≤ 0 at PF, 2x and 14/18 on all arms; not at 4 bps for T_ETH / T_SOL. |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0097.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-15m-reversal/exports/trades_all_variants.csv` (read only).

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

| variant | trades | before fees | team cost row (study PF row, 160.0 to 165.0 bps round trip) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| U_BTC / fit | 32257 | +0.002% | -1.648% | -0.038% | -1.598% | -1.798% | -1.998% | -2.398% |
| U_BTC / holdout | 13916 | -0.001% | -1.651% | -0.041% | -1.601% | -1.801% | -2.001% | -2.401% |
| T_BTC / fit | 35 | -0.008% | -1.658% | -0.048% | -1.608% | -1.808% | -2.008% | -2.408% |
| T_BTC / holdout | 28 | -0.073% | -1.723% | -0.113% | -1.673% | -1.873% | -2.073% | -2.473% |
| U_ETH / fit | 32093 | -0.001% | -1.627% | -0.041% | -1.601% | -1.801% | -2.001% | -2.401% |
| U_ETH / holdout | 13969 | +0.001% | -1.625% | -0.039% | -1.599% | -1.799% | -1.999% | -2.399% |
| T_ETH / fit | 179 | +0.031% | -1.595% | -0.009% | -1.569% | -1.769% | -1.969% | -2.369% |
| T_ETH / holdout | 76 | +0.057% | -1.569% | +0.017% | -1.543% | -1.743% | -1.943% | -2.343% |
| U_SOL / fit | 31489 | +0.005% | -1.595% | -0.035% | -1.595% | -1.795% | -1.995% | -2.395% |
| U_SOL / holdout | 13724 | +0.002% | -1.598% | -0.038% | -1.598% | -1.798% | -1.998% | -2.398% |
| T_SOL / fit | 236 | -0.010% | -1.610% | -0.050% | -1.610% | -1.810% | -2.010% | -2.410% |
| T_SOL / holdout | 113 | +0.044% | -1.556% | +0.004% | -1.556% | -1.756% | -1.956% | -2.356% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (15-minute data from 2023-01-01)

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0097.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-15m-reversal/exports/trades_all_variants.csv` (read only). Rule: REGIME-RULE view 1, coin label on the entry day (UTC). The Dec 5 regime report pooled all variants into one row (`findings/market-regimes/tables/by_regime.csv`); this file splits them.

| variant | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| U_BTC / fit | Rising | 16409 | -0.00% | -1.65% | 0.0% |  |
| U_BTC / fit | Sideways | 14375 | +0.00% | -1.65% | 0.0% |  |
| U_BTC / fit | Falling | 1473 | +0.01% | -1.64% | 0.1% |  |
| U_BTC / holdout | Rising | 2726 | -0.00% | -1.65% | 0.0% |  |
| U_BTC / holdout | Sideways | 4846 | -0.01% | -1.66% | 0.0% |  |
| U_BTC / holdout | Falling | 6344 | +0.00% | -1.65% | 0.1% |  |
| T_BTC / fit | Rising | 35 | -0.01% | -1.66% | 0.0% |  |
| T_BTC / fit | Sideways | 0 | - | - | - | no trades |
| T_BTC / fit | Falling | 0 | - | - | - | no trades |
| T_BTC / holdout | Rising | 28 | -0.07% | -1.72% | 0.0% | too few to judge (under 30) |
| T_BTC / holdout | Sideways | 0 | - | - | - | no trades |
| T_BTC / holdout | Falling | 0 | - | - | - | no trades |
| U_ETH / fit | Rising | 16048 | -0.00% | -1.63% | 0.1% |  |
| U_ETH / fit | Sideways | 10271 | +0.01% | -1.62% | 0.2% |  |
| U_ETH / fit | Falling | 5774 | -0.00% | -1.63% | 0.1% |  |
| U_ETH / holdout | Rising | 3186 | -0.01% | -1.64% | 0.0% |  |
| U_ETH / holdout | Sideways | 2365 | -0.00% | -1.63% | 0.1% |  |
| U_ETH / holdout | Falling | 8418 | +0.01% | -1.62% | 0.3% |  |
| T_ETH / fit | Rising | 131 | +0.03% | -1.60% | 0.0% |  |
| T_ETH / fit | Sideways | 48 | +0.04% | -1.59% | 0.0% |  |
| T_ETH / fit | Falling | 0 | - | - | - | no trades |
| T_ETH / holdout | Rising | 0 | - | - | - | no trades |
| T_ETH / holdout | Sideways | 76 | +0.06% | -1.57% | 0.0% |  |
| T_ETH / holdout | Falling | 0 | - | - | - | no trades |
| U_SOL / fit | Rising | 16398 | -0.00% | -1.60% | 0.6% |  |
| U_SOL / fit | Sideways | 8988 | +0.01% | -1.59% | 0.5% |  |
| U_SOL / fit | Falling | 6103 | +0.01% | -1.59% | 0.8% |  |
| U_SOL / holdout | Rising | 2999 | -0.01% | -1.61% | 0.2% |  |
| U_SOL / holdout | Sideways | 3557 | -0.00% | -1.60% | 0.1% |  |
| U_SOL / holdout | Falling | 7168 | +0.01% | -1.59% | 0.5% |  |
| T_SOL / fit | Rising | 124 | -0.01% | -1.61% | 0.0% |  |
| T_SOL / fit | Sideways | 112 | -0.01% | -1.61% | 0.0% |  |
| T_SOL / fit | Falling | 0 | - | - | - | no trades |
| T_SOL / holdout | Rising | 0 | - | - | - | no trades |
| T_SOL / holdout | Sideways | 113 | +0.04% | -1.56% | 0.0% |  |
| T_SOL / holdout | Falling | 0 | - | - | - | no trades |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` |  |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 1 line(s): L179; e.g. “### 6. 15-minute reversal after taker flow (negative control only)” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2342-FIT-SELECTION-ORDER.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F1-LOGGER-AND-BINANCEUS.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` |  |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 1 line(s): L179; e.g. “### 6. 15-minute reversal after taker flow (negative control only)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 3 line(s): L61, L89, L115; e.g. “/ 6 / U_SOL / 13,724 trades / −69.836142 / −210.925190 /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` | mentions 3 line(s): L49, L67, L109; e.g. “/ 6 / U_SOL / 13,724 / 13,724 / +0.16 / −159.84 / −482.75 / none /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L81; e.g. “### 6. 15-minute reversal after taker flow: REJECT” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` | mentions 2 line(s): L19, L88; e.g. “/ 6 15m reversal (U_SOL) / FAIL accepted; cost-control result / ACCEPT / REJECT /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L131; e.g. “## 6. 15-minute reversal after taker flow: REJECT (negative control only)” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L80` | B07 item 6 15m reversal (known negative) (sha 1ca0143fac98) |
| 2026-12-03 23:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L90` | B07 batch AMENDMENT 1 (Kraken PF binding) (sha 52139e3f5089) |
| 2026-12-03 23:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L91` | B07 forward windows F1 depth veto, F2 item1 frozen, F3 item9, F4 item8 context (sha eba36322b078) |
| 2026-12-03 23:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L103` | B07 batch AMENDMENT 2 (fit_selection.json before holdout print) (sha f0260a298095) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L116` | B07 AMENDMENT 3 F2 USDC_BTC SHELVED; (g) is the single item-1 forward filter (sha c83e166b1e7a) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L119` | B07 AMENDMENT 4 F1: Binance.US depth descriptive only (not a veto yet); logger 72h stop removed; gap checks (sha 908a07b2ec61) |
| 2026-12-04 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv.bak-20261204-notes` |  |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-morning-window-review.md` | mentions 1 line(s): L44; e.g. “5. Item 6: T_ETH +1.71 bps (n 76) and T_SOL +0.42 bps (n 113) at S_BA4 disclosed; U_SOL is the no-taker-filter” |
| 2026-12-04 12:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L152` | SIDECAR: depth10_log.csv # disclosure lines moved to depth10_log.notes.md (sha 88dcaa3e157d) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-15m-reversal/fit_selection.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-15m-reversal/run.py` |  |
| ~2026-12-04 23:14 | PREREG / plan | `backtests/2026-12-03-b07-15m-reversal/test_plan.md` |  |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-b07-_batch/archived-spec/README.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07port.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.dryrun.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-15m-reversal/data_source.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-15m-reversal/recompute_armU_10000.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-15m-reversal/recompute_armU_10000.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-15m-reversal/recompute_armU_10000.py` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-15m-reversal/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-15m-reversal/results.md` | listed in the catalog (results_path); mentions 8 line(s): L3, L5, L35, L54, L58, L65 (+2 more); e.g. “Folder: 2026-12-03-b07-15m-reversal. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b0” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-15m-reversal/run.log` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | listed in the catalog (results_path); spec file; mentions 4 line(s): L11, L18, L44, L46; e.g. “/ 6 / b07-15m-reversal / U_SOL (no-filter arm) / 13724 / 0.16 / -69.84 (−210.93) / -17.84 (18; t −53.87) / -15” |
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
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-_batch/test_plan-FORWARD-WINDOWS.md` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-15m-reversal/exports/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 4 line(s): L21, L383, L385, L607; e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L31; e.g. “/ 2026-12-03 23:33 MST / B07 item 6: 15-minute reversal after down/taker-sell candles (long next bar) / 2026-1” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L48; e.g. “- M-0097 15-minute reversal after taker flow (tested): T1 to T3 dropped (data lack)” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L360; e.g. “### 15-minute reversal after taker flow” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L50; e.g. “- M-0097 15-minute reversal after taker flow (tested): T1 to T3 dropped (data lack)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L408, L1246, L1304; e.g. “- **Synopsis:** A pre-registered batch of popular screens (Batch 07) all failed at the Kraken cost and at a 0.” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L145, L646; e.g. “/ M-0097 / 15-minute reversal after taker flow / tested; U arms are large-n; T arms are smaller and used short” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L50; e.g. “- M-0097 15-minute reversal after taker flow (tested): T1 to T3 dropped (data lack)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L164; e.g. “/ M-0097 / 15-minute reversal after taker flow / tested / tested, but its own harness reports per-trade return” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 80 items. FINDINGS.md conclusion IDs mentioning this method: C-15.

By type: Amendment / addendum ×5; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×2; Overseer review / clearance ×6; PREREG / plan ×3; PREREG-LOG row ×4; PREREG-LOG: amendment ×4; README ×1; Research note ×1; Results ×4; Study file ×45; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
