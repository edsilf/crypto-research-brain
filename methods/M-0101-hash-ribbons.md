# M-0101 Hash ribbons (miner stress)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **tested**

## CFO's note

This rule uses Bitcoin “hash ribbons,” a miner-stress signal based on how quickly miners are adding computing power. The idea is that miner capitulation and recovery have historically marked better times to buy. The set-aside check failed and had only 8 trades, far too few to tell, with a large loss after fees in that tiny sample. This hasn't been established as an edge.

| Field | Detail |
|---|---|
| Also known as | b07-hash-ribbons; ribbon_H90 |
| What it is | Batch 07: Bitcoin hash-ribbon / miner-stress signal (primary ribbon_H90). |
| Where the idea came from | Hash ribbon miner-capitulation claim. |
| Suggested by | Dec 3 Batch 07 |
| Pre-registered / locked | Batch 07 plan |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-b07-_batch/ |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** insufficient sample (n=8)
- **In plain words:** FAIL (insufficient sample). Holdout n=8, gross −437.10 bps, net Kraken PF −602.05 bps (t −0.70), Holm p=1.0.
- **On disk now (backtests/2026-12-03-b07-hash-ribbons):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; backtests/2026-12-03-b07-hash-ribbons/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-03-b07-_batch/B07-SUMMARY.md</summary>

**B07-SUMMARY.md › Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)**

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 12 | b07-hash-ribbons | ribbon_H90 | 8 | -437.10 | -507.10 (−0.59) | -451.10 (14; t −0.52) | -602.05 (−0.70) | 1.0 | FAIL (insufficient sample) |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0101.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-hash-ribbons/exports/trades_all_variants.csv` (read only).

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

| variant | trades | before fees | team cost row (study PF row, 165.0 to 165.0 bps round trip) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ribbon_H90 / fit | 9 | +32.453% | +30.803% | +32.413% | +30.853% | +30.653% | +30.453% | +30.053% |
| ribbon_H90 / holdout | 8 | -4.371% | -6.021% | -4.411% | -5.971% | -6.171% | -6.371% | -6.771% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0101.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-hash-ribbons/exports/trades_all_variants.csv` (read only). Rule: REGIME-RULE view 1, coin label on the entry day (UTC). The Dec 5 regime report pooled all variants into one row (`findings/market-regimes/tables/by_regime.csv`); this file splits them.

| variant | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| ribbon_H90 / fit | Rising | 3 | +51.98% | +50.33% | 66.7% | too few to judge (under 30) |
| ribbon_H90 / fit | Sideways | 4 | +24.20% | +22.55% | 75.0% | too few to judge (under 30) |
| ribbon_H90 / fit | Falling | 2 | +19.67% | +18.02% | 50.0% | too few to judge (under 30) |
| ribbon_H90 / holdout | Rising | 2 | -11.86% | -13.51% | 0.0% | too few to judge (under 30) |
| ribbon_H90 / holdout | Sideways | 5 | +2.93% | +1.28% | 40.0% | too few to judge (under 30) |
| ribbon_H90 / holdout | Falling | 1 | -25.89% | -27.54% | 0.0% | too few to judge (under 30) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 3 line(s): L37, L162, L164; e.g. “/ 12 / Hash ribbons / claim/descriptive / yes (mempool.space) / single-digit n /” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 3 line(s): L55, L92, L253; e.g. “/ 12 / Hash ribbons / Regime tag at most / REJECT / REJECT as a rule /” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2342-FIT-SELECTION-ORDER.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F1-LOGGER-AND-BINANCEUS.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` |  |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 3 line(s): L55, L92, L253; e.g. “/ 12 / Hash ribbons / Regime tag at most / REJECT / REJECT as a rule /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 3 line(s): L65, L84, L131; e.g. “/ 12 / ribbon_H90 / 8 trades / −507.098236 / −0.585905 /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 1 line(s): L109; e.g. “- 12 Hash ribbons: hype ("most powerful buy signal ever"), single-digit n, 90-day hold with no stop; regime ta” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` | mentions 2 line(s): L53, L113; e.g. “/ 12 / ribbon_H90 / 8 / 8 / −437.10 / −602.05 / −0.70 / none /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L109; e.g. “/ 12 / Hash ribbons / REJECT / Single-digit to low-tens events by the Researcher's own count, hype flags high,” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` | mentions 1 line(s): L23; e.g. “/ 12 hash ribbons (ribbon_H90) / FAIL accepted, n = 8 / ACCEPT (no information) / REJECT /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L200; e.g. “/ 12 Hash ribbons / REJECT as a rule / The sweep says single-digit n; the cited page itself says it failed in ” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L84` | B07 item 12 hash ribbons (sha bdcf8d8a8e79) |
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
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-hash-ribbons/data_source.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-hash-ribbons/run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-hash-ribbons/run.py` |  |
| ~2026-12-04 23:14 | PREREG / plan | `backtests/2026-12-03-b07-hash-ribbons/test_plan.md` | mentions 1 line(s): L1; e.g. “# B07 item 12: Hash Ribbons recovery buy (pre-registration; descriptive)” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 3 line(s): L37, L162, L164; e.g. “/ 12 / Hash ribbons / claim/descriptive / yes (mempool.space) / single-digit n /” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | listed in the catalog (results_path); spec file; mentions 1 line(s): L15; e.g. “/ 12 / b07-hash-ribbons / ribbon_H90 / 8 / -437.10 / -507.10 (−0.59) / -451.10 (14; t −0.52) / -602.05 (−0.70)” |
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
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-b07-hash-ribbons/exports/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-hash-ribbons/fit_selection.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-hash-ribbons/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-hash-ribbons/results.md` | listed in the catalog (results_path); mentions 5 line(s): L1, L3, L5, L31, L45; e.g. “# B07 item 12: Hash Ribbons recovery buy, 90-day hold (descriptive)” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-hash-ribbons/results_PF70_superseded.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-hash-ribbons/run_PF70_superseded.log` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | mentions 1 line(s): L17; e.g. “/ 12 / Hash ribbons / Regime tag at most / REJECT / REJECT as a rule / Single-digit n; 90-day hold had no stop” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 3 line(s): L40, L85, L132; e.g. “/ Hash ribbons / Dec 3 screens / 5 / +26.45% / +24.80% / +26.34% / 40% / n/a (unsized screen) / 6% / too few t” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 4 line(s): L184, L229, L276, L292; e.g. “/ Hash ribbons / Dec 3 screens / 5 / +26.45% / +24.80% / +26.34% / 40% / n/a (unsized screen) / 6% / too few t” |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 8 line(s): L21, L114, L115, L116, L132, L468 (+2 more); e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L35; e.g. “/ 2026-12-03 23:33 MST / B07 item 12: Hash Ribbons recovery buy, 90-day hold (descriptive) / 2026-12-03-b07-ha” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L50; e.g. “- M-0101 Hash ribbons (miner stress) (tested): T1 to T4 dropped (data lack)” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L396; e.g. “### Hash ribbons (miner stress)” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L667; e.g. “- **Fear and Greed, MSTR, reversal, ETH/BTC, liquidations, hash ribbons, SOL volume** — [CoinQuant extreme fea” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L52; e.g. “- M-0101 Hash ribbons (miner stress) (tested): T1 to T4 dropped (data lack)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L408, L1250, L1304; e.g. “- **Synopsis:** A pre-registered batch of popular screens (Batch 07) all failed at the Kraken cost and at a 0.” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L149, L650; e.g. “/ M-0101 / Hash ribbons (miner stress) / tested; insufficient sample (n=8) / FAIL (insufficient sample). Holdo” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L52; e.g. “- M-0101 Hash ribbons (miner stress) (tested): T1 to T4 dropped (data lack)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L168; e.g. “/ M-0101 / Hash ribbons (miner stress) / tested / tested, but its own harness reports per-trade returns / pool” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 83 items. FINDINGS.md conclusion IDs mentioning this method: C-15.

By type: Amendment / addendum ×5; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×2; Overseer review / clearance ×7; PREREG / plan ×3; PREREG-LOG row ×4; PREREG-LOG: amendment ×4; README ×1; Research note ×2; Results ×5; SOURCES.md line ×1; Study file ×44; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
