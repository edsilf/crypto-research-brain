# M-0094 Coinbase premium

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **tested**

## CFO's note

This rule trades the Coinbase versus global Bitcoin premium — when Coinbase’s price sits above or below prices elsewhere — as a possible sign of US demand. The set-aside draft run had only 17 trades, too few to tell, and did not pass after fees or at a minimum return floor. A gross (before-fee) figure was positive in that tiny sample, but that is not a passing result. Overseers rejected it for trading, and the comparison used a global venue that is not an allowed trading venue here. This hasn't been established as an edge.

| Field | Detail |
|---|---|
| Also known as | b07-coinbase-premium; A_W7 |
| What it is | Batch 07: trade the Coinbase vs global BTC premium (primary A_W7 vs OKX global BTC-USDT). |
| Where the idea came from | Coinbase premium as a US-demand flag. |
| Suggested by | Dec 3 Batch 07 |
| Pre-registered / locked | Batch 07 plan |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-b07-_batch/ |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** insufficient sample (n=17)
- **In plain words:** CONTEXT ONLY (OKX global is not an allowed venue). FAIL / insufficient sample of the draft-spec run. Holdout n=17, gross +220.91 bps, net Kraken PF +55.95 bps (t 0.24), Holm p=1.0. Failed the pre-registered holdout at Kraken Pro cost and at the 0.70% floor; all three overseers rejected it for trading and the holdout is used up.
- **On disk now (backtests/2026-12-03-b07-coinbase-premium):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; backtests/2026-12-03-b07-coinbase-premium/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-03-b07-_batch/B07-SUMMARY.md</summary>

**B07-SUMMARY.md › Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)**

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 2 | b07-coinbase-premium — Coinbase vs OKX global BTC-USDT | A_W7 | 17 | 220.91 | 150.91 (0.63) | 206.91 (14; t 0.87) | 55.95 (0.24) | 1.0 | CONTEXT ONLY (OKX global is not an allowed venue). FAIL / insufficient sample of the draft-spec run. |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0094.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-coinbase-premium/exports/trades_all_variants.csv` (read only).

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

| variant | trades | before fees | team cost row (study PF row, 165.0 to 165.0 bps round trip) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A_W7 / fit | 39 | +7.288% | +5.638% | +7.248% | +5.688% | +5.488% | +5.288% | +4.888% |
| A_W7 / holdout | 17 | +2.209% | +0.560% | +2.169% | +0.609% | +0.409% | +0.209% | -0.191% |
| B_W7 / fit | 6 | -8.381% | -10.031% | -8.421% | -9.981% | -10.181% | -10.381% | -10.781% |
| B_W7 / holdout | 7 | -6.969% | -8.618% | -7.009% | -8.569% | -8.769% | -8.969% | -9.369% |
| A_W14 / fit | 29 | +9.303% | +7.653% | +9.263% | +7.703% | +7.503% | +7.303% | +6.903% |
| A_W14 / holdout | 11 | -0.492% | -2.141% | -0.532% | -2.092% | -2.292% | -2.492% | -2.892% |
| B_W14 / fit | 4 | -10.861% | -12.510% | -10.901% | -12.461% | -12.661% | -12.861% | -13.261% |
| B_W14 / holdout | 5 | -6.978% | -8.627% | -7.018% | -8.578% | -8.778% | -8.978% | -9.378% |
| A_W30 / fit | 24 | +13.293% | +11.643% | +13.253% | +11.693% | +11.493% | +11.293% | +10.893% |
| A_W30 / holdout | 10 | -2.008% | -3.658% | -2.048% | -3.608% | -3.808% | -4.008% | -4.408% |
| B_W30 / fit | 2 | -15.652% | -17.302% | -15.692% | -17.252% | -17.452% | -17.652% | -18.052% |
| B_W30 / holdout | 3 | -9.301% | -10.950% | -9.341% | -10.901% | -11.101% | -11.301% | -11.701% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0094.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-coinbase-premium/exports/trades_all_variants.csv` (read only). Rule: REGIME-RULE view 1, coin label on the entry day (UTC). The Dec 5 regime report pooled all variants into one row (`findings/market-regimes/tables/by_regime.csv`); this file splits them.

| variant | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| A_W7 / fit | Rising | 24 | +11.51% | +9.86% | 37.5% | too few to judge (under 30) |
| A_W7 / fit | Sideways | 12 | +2.84% | +1.19% | 33.3% | too few to judge (under 30) |
| A_W7 / fit | Falling | 3 | -8.68% | -10.33% | 0.0% | too few to judge (under 30) |
| A_W7 / holdout | Rising | 4 | +7.15% | +5.50% | 50.0% | too few to judge (under 30) |
| A_W7 / holdout | Sideways | 13 | +0.69% | -0.96% | 15.4% | too few to judge (under 30) |
| A_W7 / holdout | Falling | 0 | - | - | - | no trades |
| B_W7 / fit | Rising | 0 | - | - | - | no trades |
| B_W7 / fit | Sideways | 1 | -23.29% | -24.94% | 0.0% | too few to judge (under 30) |
| B_W7 / fit | Falling | 5 | -5.40% | -7.05% | 20.0% | too few to judge (under 30) |
| B_W7 / holdout | Rising | 1 | -21.22% | -22.87% | 0.0% | too few to judge (under 30) |
| B_W7 / holdout | Sideways | 2 | -4.33% | -5.98% | 50.0% | too few to judge (under 30) |
| B_W7 / holdout | Falling | 4 | -4.72% | -6.37% | 50.0% | too few to judge (under 30) |
| A_W14 / fit | Rising | 17 | +13.41% | +11.76% | 29.4% | too few to judge (under 30) |
| A_W14 / fit | Sideways | 10 | +5.40% | +3.75% | 30.0% | too few to judge (under 30) |
| A_W14 / fit | Falling | 2 | -6.06% | -7.71% | 0.0% | too few to judge (under 30) |
| A_W14 / holdout | Rising | 2 | +0.91% | -0.74% | 50.0% | too few to judge (under 30) |
| A_W14 / holdout | Sideways | 9 | -0.80% | -2.45% | 11.1% | too few to judge (under 30) |
| A_W14 / holdout | Falling | 0 | - | - | - | no trades |
| B_W14 / fit | Rising | 0 | - | - | - | no trades |
| B_W14 / fit | Sideways | 0 | - | - | - | no trades |
| B_W14 / fit | Falling | 4 | -10.86% | -12.51% | 0.0% | too few to judge (under 30) |
| B_W14 / holdout | Rising | 0 | - | - | - | no trades |
| B_W14 / holdout | Sideways | 3 | -7.72% | -9.37% | 33.3% | too few to judge (under 30) |
| B_W14 / holdout | Falling | 2 | -5.87% | -7.52% | 50.0% | too few to judge (under 30) |
| A_W30 / fit | Rising | 12 | +23.63% | +21.98% | 41.7% | too few to judge (under 30) |
| A_W30 / fit | Sideways | 10 | +4.76% | +3.11% | 30.0% | too few to judge (under 30) |
| A_W30 / fit | Falling | 2 | -6.06% | -7.71% | 0.0% | too few to judge (under 30) |
| A_W30 / holdout | Rising | 1 | -0.87% | -2.52% | 0.0% | too few to judge (under 30) |
| A_W30 / holdout | Sideways | 9 | -2.13% | -3.78% | 11.1% | too few to judge (under 30) |
| A_W30 / holdout | Falling | 0 | - | - | - | no trades |
| B_W30 / fit | Rising | 0 | - | - | - | no trades |
| B_W30 / fit | Sideways | 0 | - | - | - | no trades |
| B_W30 / fit | Falling | 2 | -15.65% | -17.30% | 0.0% | too few to judge (under 30) |
| B_W30 / holdout | Rising | 0 | - | - | - | no trades |
| B_W30 / holdout | Sideways | 2 | +0.80% | -0.85% | 50.0% | too few to judge (under 30) |
| B_W30 / holdout | Falling | 1 | -29.50% | -31.15% | 0.0% | too few to judge (under 30) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 2 line(s): L27, L62; e.g. “/ 2 / Coinbase premium regime filter / claim / yes (Coinbase + Binance zips) / rule may rarely fire /” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 3 line(s): L45, L82, L125; e.g. “/ 2 / Coinbase premium / SHRINK Rule A (filter/veto); REJECT Variant B / SHRINK Rule A (long filter); REJECT V” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2342-FIT-SELECTION-ORDER.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F1-LOGGER-AND-BINANCEUS.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` |  |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 3 line(s): L45, L82, L125; e.g. “/ 2 / Coinbase premium / SHRINK Rule A (filter/veto); REJECT Variant B / SHRINK Rule A (long filter); REJECT V” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 2 line(s): L79, L103; e.g. “- **Item 2 (Coinbase premium):** signal at close D, position from open D+1 (`np.r_[False, …[:-1]]`). OKX 1Dutc” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 2 line(s): L15, L42; e.g. “/ 2 / Coinbase premium / SHRINK (Rule A: regime tag/veto only). Variant B REJECT / vendor table says daily sig” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` | mentions 1 line(s): L106; e.g. “2. **Coinbase premium (A_W7, OKX ref) — FAIL.** n=17, gross +220.91, t=0.24 at PF and 0.87 at 14 bps. OKX subs” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L39; e.g. “### 2. Coinbase premium regime: SHRINK (Variant A as a long filter; Variant B REJECT as written)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` | mentions 1 line(s): L16; e.g. “/ 2 Coinbase premium (A_W7) / FAIL accepted, but wrong reference venue (OKX global) / SHRINK (context only) / ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 2 line(s): L65, L185; e.g. “## 2. Coinbase premium regime filter: REJECT (entry rule); descriptive context only” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L77` | B07 item 2 Coinbase premium (OKX ref) (sha c48367f9ae4f) |
| 2026-12-03 23:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L90` | B07 batch AMENDMENT 1 (Kraken PF binding) (sha 52139e3f5089) |
| 2026-12-03 23:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L91` | B07 forward windows F1 depth veto, F2 item1 frozen, F3 item9, F4 item8 context (sha eba36322b078) |
| 2026-12-03 23:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L103` | B07 batch AMENDMENT 2 (fit_selection.json before holdout print) (sha f0260a298095) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L116` | B07 AMENDMENT 3 F2 USDC_BTC SHELVED; (g) is the single item-1 forward filter (sha c83e166b1e7a) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L119` | B07 AMENDMENT 4 F1: Binance.US depth descriptive only (not a veto yet); logger 72h stop removed; gap checks (sha 908a07b2ec61) |
| 2026-12-04 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv.bak-20261204-notes` |  |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-midday-window-review.md` | mentions 1 line(s): L83; e.g. “- The new hypothetical-$ board (money_data.py, `data.json` money, page text "Hypothetical $ per strategy"): $1” |
| 2026-12-04 12:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L152` | SIDECAR: depth10_log.csv # disclosure lines moved to depth10_log.notes.md (sha 88dcaa3e157d) |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-b07-_batch/archived-spec/README.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07port.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.dryrun.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py` |  |
| ~2026-12-04 23:14 | Study folder (grouped) | `backtests/2026-12-03-b07-coinbase-premium/exports/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-coinbase-premium/fit_selection.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-coinbase-premium/results.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-coinbase-premium/results.md` | listed in the catalog (results_path); mentions 2 line(s): L1, L3; e.g. “# B07 item 2: Coinbase premium regime filter (Coinbase vs OKX BTC-USDT; long-only BTC)” |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-coinbase-premium/results_PF70_superseded.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-coinbase-premium/run.log` |  |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 2 line(s): L27, L62; e.g. “/ 2 / Coinbase premium regime filter / claim / yes (Coinbase + Binance zips) / rule may rarely fire /” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | listed in the catalog (results_path); spec file; mentions 1 line(s): L7; e.g. “/ 2 / b07-coinbase-premium — Coinbase vs OKX global BTC-USDT / A_W7 / 17 / 220.91 / 150.91 (0.63) / 206.91 (14” |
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
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-coinbase-premium/data_source.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-coinbase-premium/run.py` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-07-sweep-data/cryptoquant-coinbase-premium.md` | mentions 23 line(s): L3, L5, L7, L9, L13, L15 (+17 more); e.g. “The [Coinbase Premium Index](https://cryptoquant.com/asset/btc/chart/market-data/coinbase-premium-index) is th” |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | mentions 1 line(s): L7; e.g. “/ 2 / Coinbase premium / SHRINK Rule A; REJECT Variant B / SHRINK Rule A; REJECT Variant B / REJECT as entry (” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study file | `backtests/2026-12-03-b07-coinbase-premium/run_PF70_superseded.log` |  |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-03-b07-coinbase-premium/test_plan.md` | mentions 1 line(s): L1; e.g. “# B07 item 2: Coinbase premium regime filter (pre-registration)” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 1 line(s): L4; e.g. “/ Coinbase premium / — / — / +18.73 / +17.08 / — / — / +7.08 / +5.43 / -3.26 / -4.91 /” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 3 line(s): L6, L56, L139; e.g. “/ Coinbase premium / Dec 3 screens / 61 / +13.05% / +11.40% / +12.95% / 36% / n/a (unsized screen) / 13% / /” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 7 line(s): L48, L56, L109, L150, L200, L283 (+1 more); e.g. “- Coinbase premium: +11.4% per trade (61 trades)” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/tables/findings_section.md` | mentions 1 line(s): L10; e.g. “- **Rising stretches, after fees:** Coinbase premium +11.4% per trade (61 trades), Pulse volume-spike daily +4” |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 8 line(s): L21, L81, L83, L84, L132, L312 (+2 more); e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | mentions 4 line(s): L143, L144, L145, L146; e.g. “/ M-0094-T1 / Coinbase premium, 30-day z-score / offshore BTC-USDT price (Coinbase premium; not in the Coinbas” |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L28; e.g. “/ 2026-12-03 23:33 MST / B07 item 2: Coinbase premium regime filter (Coinbase vs OKX BTC-USDT; long-only BTC) ” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L47; e.g. “- M-0094 Coinbase premium (tested): T1 to T4 dropped (data lack)” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L333; e.g. “### Coinbase premium” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L49; e.g. “- M-0094 Coinbase premium (tested): T1 to T4 dropped (data lack)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 4 line(s): L408, L1043, L1243, L1304; e.g. “- **Synopsis:** A pre-registered batch of popular screens (Batch 07) all failed at the Kraken cost and at a 0.” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L142, L643; e.g. “/ M-0094 / Coinbase premium / tested; insufficient sample (n=17) / CONTEXT ONLY (OKX global is not an allowed ” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L49; e.g. “- M-0094 Coinbase premium (tested): T1 to T4 dropped (data lack)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L161; e.g. “/ M-0094 / Coinbase premium / tested / tested, but its own harness reports per-trade returns / pooled statisti” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 86 items. FINDINGS.md conclusion IDs mentioning this method: C-15.

By type: Amendment / addendum ×5; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×2; Overseer review / clearance ×8; PREREG / plan ×3; PREREG-LOG row ×4; PREREG-LOG: amendment ×4; README ×1; Research note ×3; Results ×5; Study file ×46; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
