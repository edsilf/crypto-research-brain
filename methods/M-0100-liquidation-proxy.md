# M-0100 Liquidation proxy (SOL)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **tested**

## CFO's note

This rule trades a Solana “liquidation proxy” over the next 24 hours — a stand-in for forced selling or buying when leveraged traders are squeezed. The idea is that a liquidation cascade might have a follow-through or a rebound. The set-aside check failed after fees, with only 72 trades, too few to judge well, and it was also disallowed as a primary buy rule because it had no stop. This hasn't worked in the sample we have.

| Field | Detail |
|---|---|
| Also known as | b07-liquidation-proxy; SOL_liq_proxy_24h |
| What it is | Batch 07: trade a Solana liquidation proxy over 24 hours. |
| Where the idea came from | Liquidation-cascade proxy. |
| Suggested by | Dec 3 Batch 07 |
| Pre-registered / locked | Batch 07 plan |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-b07-_batch/ |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** insufficient sample (n=72)
- **In plain words:** FAIL (insufficient sample) and DISALLOWED as a buy/primary (no stop). Holdout n=72, gross −35.37 bps, net Kraken PF −195.37 bps (t −4.29), Holm p=1.0.
- **On disk now (backtests/2026-12-03-b07-liquidation-proxy):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; backtests/2026-12-03-b07-liquidation-proxy/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-03-b07-_batch/B07-SUMMARY.md</summary>

**B07-SUMMARY.md › Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)**

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 11 | b07-liquidation-proxy | SOL_liq_proxy_24h | 72 | -35.37 | -105.37 (−2.31) | -53.37 (18; t −1.17) | -195.37 (−4.29) | 1.0 | FAIL (insufficient sample) and DISALLOWED as a buy/primary (no stop). |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0100.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-liquidation-proxy/exports/trades_all_variants.csv` (read only).

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

| variant | trades | before fees | team cost row (study PF row, 160.0 to 165.0 bps round trip) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC_liq_proxy_24h / fit | 270 | -0.045% | -1.694% | -0.085% | -1.645% | -1.845% | -2.045% | -2.445% |
| BTC_liq_proxy_24h / holdout | 118 | -0.186% | -1.835% | -0.226% | -1.786% | -1.986% | -2.186% | -2.586% |
| ETH_liq_proxy_24h / fit | 251 | -0.172% | -1.798% | -0.212% | -1.772% | -1.972% | -2.172% | -2.572% |
| ETH_liq_proxy_24h / holdout | 126 | -0.450% | -2.076% | -0.490% | -2.050% | -2.250% | -2.450% | -2.850% |
| SOL_liq_proxy_24h / fit | 116 | +0.226% | -1.374% | +0.186% | -1.374% | -1.574% | -1.774% | -2.174% |
| SOL_liq_proxy_24h / holdout | 72 | -0.354% | -1.954% | -0.394% | -1.954% | -2.154% | -2.354% | -2.754% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0100.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-liquidation-proxy/exports/trades_all_variants.csv` (read only). Rule: REGIME-RULE view 1, coin label on the entry day (UTC). The Dec 5 regime report pooled all variants into one row (`findings/market-regimes/tables/by_regime.csv`); this file splits them.

| variant | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| BTC_liq_proxy_24h / fit | Rising | 134 | +0.03% | -1.62% | 23.9% |  |
| BTC_liq_proxy_24h / fit | Sideways | 67 | -0.41% | -2.06% | 29.9% |  |
| BTC_liq_proxy_24h / fit | Falling | 69 | +0.17% | -1.48% | 31.9% |  |
| BTC_liq_proxy_24h / holdout | Rising | 41 | +0.04% | -1.61% | 19.5% |  |
| BTC_liq_proxy_24h / holdout | Sideways | 45 | -0.61% | -2.26% | 13.3% |  |
| BTC_liq_proxy_24h / holdout | Falling | 32 | +0.13% | -1.52% | 18.8% |  |
| ETH_liq_proxy_24h / fit | Rising | 128 | +0.05% | -1.58% | 34.4% |  |
| ETH_liq_proxy_24h / fit | Sideways | 59 | +0.25% | -1.38% | 40.7% |  |
| ETH_liq_proxy_24h / fit | Falling | 64 | -1.00% | -2.63% | 35.9% |  |
| ETH_liq_proxy_24h / holdout | Rising | 46 | -0.58% | -2.21% | 28.3% |  |
| ETH_liq_proxy_24h / holdout | Sideways | 30 | -1.04% | -2.67% | 26.7% |  |
| ETH_liq_proxy_24h / holdout | Falling | 50 | +0.03% | -1.60% | 26.0% |  |
| SOL_liq_proxy_24h / fit | Rising | 44 | +1.05% | -0.55% | 43.2% |  |
| SOL_liq_proxy_24h / fit | Sideways | 28 | +0.19% | -1.41% | 32.1% | too few to judge (under 30) |
| SOL_liq_proxy_24h / fit | Falling | 41 | -0.91% | -2.51% | 41.5% |  |
| SOL_liq_proxy_24h / fit | Unlabeled | 3 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |
| SOL_liq_proxy_24h / holdout | Rising | 25 | -0.55% | -2.15% | 24.0% | too few to judge (under 30) |
| SOL_liq_proxy_24h / holdout | Sideways | 20 | -0.19% | -1.79% | 30.0% | too few to judge (under 30) |
| SOL_liq_proxy_24h / holdout | Falling | 27 | -0.29% | -1.89% | 25.9% | too few to judge (under 30) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` |  |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2342-FIT-SELECTION-ORDER.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F1-LOGGER-AND-BINANCEUS.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` |  |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 3 line(s): L64, L83, L127; e.g. “/ 11 / SOL_liq_proxy_24h / 72 trades / −105.368755 / −2.311609 /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` | mentions 2 line(s): L52, L112; e.g. “/ 11 / SOL_liq_proxy_24h / 72 / 72 / −35.37 / −195.37 / −4.29 / none /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` | mentions 1 line(s): L22; e.g. “/ 11 liquidation proxy (SOL) / FAIL accepted / ACCEPT / REJECT /” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L83` | B07 item 11 liquidation-proxy rebound (sha 1e58935d2886) |
| 2026-12-03 23:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L90` | B07 batch AMENDMENT 1 (Kraken PF binding) (sha 52139e3f5089) |
| 2026-12-03 23:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L91` | B07 forward windows F1 depth veto, F2 item1 frozen, F3 item9, F4 item8 context (sha eba36322b078) |
| 2026-12-03 23:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L103` | B07 batch AMENDMENT 2 (fit_selection.json before holdout print) (sha f0260a298095) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L116` | B07 AMENDMENT 3 F2 USDC_BTC SHELVED; (g) is the single item-1 forward filter (sha c83e166b1e7a) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L119` | B07 AMENDMENT 4 F1: Binance.US depth descriptive only (not a veto yet); logger 72h stop removed; gap checks (sha 908a07b2ec61) |
| 2026-12-04 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv.bak-20261204-notes` |  |
| 2026-12-04 12:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L152` | SIDECAR: depth10_log.csv # disclosure lines moved to depth10_log.notes.md (sha 88dcaa3e157d) |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-b07-_batch/archived-spec/README.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07port.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.dryrun.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-liquidation-proxy/data_source.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-liquidation-proxy/fit_selection.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-liquidation-proxy/results_PF70_superseded.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-liquidation-proxy/run.log` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | listed in the catalog (results_path); spec file; mentions 1 line(s): L14; e.g. “/ 11 / b07-liquidation-proxy / SOL_liq_proxy_24h / 72 / -35.37 / -105.37 (−2.31) / -53.37 (18; t −1.17) / -195” |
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
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-b07-liquidation-proxy/exports/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-liquidation-proxy/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-liquidation-proxy/results.md` | listed in the catalog (results_path); mentions 4 line(s): L3, L5, L33, L49; e.g. “Folder: 2026-12-03-b07-liquidation-proxy. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-liquidation-proxy/run.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-liquidation-proxy/run_PF70_superseded.log` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-liquidation-proxy/test_plan.md` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md` | mentions 1 line(s): L53; e.g. “- FC: each pair = long spot N + short perp N with 1x collateral; the book marks return on 2N and equal-weights” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 1 line(s): L10; e.g. “/ Liquidation proxy / — / -1.17 / -2.81 / -0.47 / -2.11 / +1.48 / -0.16 / -1.28 / -2.91 / +0.39 / -1.24 / -0.3” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 3 line(s): L23, L73, L122; e.g. “/ Liquidation proxy / Dec 3 screens / 418 / +0.04% / -1.59% / -0.06% / 29% / n/a (unsized screen) / >10× gross” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 5 line(s): L115, L167, L217, L266, L292; e.g. “/ Liquidation proxy / — / -1.17 / -2.81 / -0.47 / -2.11 / +1.48 / -0.16 / -1.28 / -2.91 / +0.39 / -1.24 / -0.3” |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 5 line(s): L21, L132, L449, L451, L632; e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L34; e.g. “/ 2026-12-03 23:33 MST / B07 item 11: rebound after liquidation-style hours (price/volume proxy, 24h hold) / 2” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L49; e.g. “- M-0100 Liquidation proxy (SOL) (tested): T1 to T5 dropped (data lack)” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L387; e.g. “### Liquidation proxy (SOL)” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L51; e.g. “- M-0100 Liquidation proxy (SOL) (tested): T1 to T5 dropped (data lack)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L408, L1249, L1304; e.g. “- **Synopsis:** A pre-registered batch of popular screens (Batch 07) all failed at the Kraken cost and at a 0.” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L148, L649; e.g. “/ M-0100 / Liquidation proxy (SOL) / tested; insufficient sample (n=72) / FAIL (insufficient sample) and DISAL” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L51; e.g. “- M-0100 Liquidation proxy (SOL) (tested): T1 to T5 dropped (data lack)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L167; e.g. “/ M-0100 / Liquidation proxy (SOL) / tested / tested, but its own harness reports per-trade returns / pooled s” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 78 items. FINDINGS.md conclusion IDs mentioning this method: C-15.

By type: Amendment / addendum ×5; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×2; Overseer review / clearance ×4; PREREG / plan ×3; PREREG-LOG row ×4; PREREG-LOG: amendment ×4; README ×1; Results ×5; Study file ×45; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
