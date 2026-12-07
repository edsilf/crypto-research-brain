# M-0098 MSTR Monday purchase filing

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **tested**

## CFO's note

This rule trades Bitcoin around Strategy (MSTR) purchase filings, on the idea that those announcements might move Bitcoin with a lag. The set-aside check failed after fees and had only 68 events, under the sample we usually want. After costs the later stretch was negative. This hasn't worked in the sample we have, and there were too few events for a strong verdict.

| Field | Detail |
|---|---|
| Also known as | b07-mstr-8k; event_24h |
| What it is | Batch 07: trade Bitcoin around Strategy (MSTR) 8-K purchase filings (primary event_24h). |
| Where the idea came from | MSTR announcement lag. |
| Suggested by | Dec 3 Batch 07 |
| Pre-registered / locked | Batch 07 plan |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-b07-_batch/ |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** insufficient sample (n=68)
- **In plain words:** FAIL (insufficient sample). Holdout n=68, gross −13.16 bps, net Kraken PF −178.12 bps (t −7.44), Holm p=1.0. Calendar split was 23 / 68 events.
- **On disk now (backtests/2026-12-03-b07-mstr-8k):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; backtests/2026-12-03-b07-mstr-8k/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-03-b07-_batch/B07-SUMMARY.md</summary>

**B07-SUMMARY.md › Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)**

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 9 | b07-mstr-8k | event_24h | 68 | -13.16 | -83.16 (−3.48) | -27.16 (14; t −1.14) | -178.12 (−7.44) | 1.0 | FAIL (insufficient sample). Calendar split was 23 / 68 events. |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0098.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-mstr-8k/exports/trades_all_variants.csv` (read only).

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

| variant | trades | before fees | team cost row (study PF row, 165.0 to 165.0 bps round trip) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| event_1h / fit | 23 | +0.074% | -1.575% | +0.034% | -1.526% | -1.726% | -1.926% | -2.326% |
| event_1h / holdout | 68 | +0.104% | -1.546% | +0.064% | -1.496% | -1.696% | -1.896% | -2.296% |
| event_24h / fit | 23 | +0.458% | -1.191% | +0.418% | -1.142% | -1.342% | -1.542% | -1.942% |
| event_24h / holdout | 68 | -0.132% | -1.781% | -0.172% | -1.732% | -1.932% | -2.132% | -2.532% |
| event_72h / fit | 23 | +2.166% | +0.516% | +2.126% | +0.566% | +0.366% | +0.166% | -0.234% |
| event_72h / holdout | 68 | -0.015% | -1.665% | -0.055% | -1.615% | -1.815% | -2.015% | -2.415% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0098.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-mstr-8k/exports/trades_all_variants.csv` (read only). Rule: REGIME-RULE view 1, coin label on the entry day (UTC). The Dec 5 regime report pooled all variants into one row (`findings/market-regimes/tables/by_regime.csv`); this file splits them.

| variant | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| event_1h / fit | Rising | 17 | +0.40% | -1.25% | 5.9% | too few to judge (under 30) |
| event_1h / fit | Sideways | 5 | -0.59% | -2.24% | 20.0% | too few to judge (under 30) |
| event_1h / fit | Falling | 1 | -2.09% | -3.74% | 0.0% | too few to judge (under 30) |
| event_1h / holdout | Rising | 19 | +0.09% | -1.56% | 0.0% | too few to judge (under 30) |
| event_1h / holdout | Sideways | 25 | -0.01% | -1.66% | 0.0% | too few to judge (under 30) |
| event_1h / holdout | Falling | 24 | +0.24% | -1.41% | 4.2% | too few to judge (under 30) |
| event_24h / fit | Rising | 17 | +1.67% | +0.02% | 52.9% | too few to judge (under 30) |
| event_24h / fit | Sideways | 5 | -3.09% | -4.74% | 20.0% | too few to judge (under 30) |
| event_24h / fit | Falling | 1 | -2.44% | -4.09% | 0.0% | too few to judge (under 30) |
| event_24h / holdout | Rising | 19 | -0.06% | -1.71% | 10.5% | too few to judge (under 30) |
| event_24h / holdout | Sideways | 25 | -0.47% | -2.12% | 4.0% | too few to judge (under 30) |
| event_24h / holdout | Falling | 24 | +0.16% | -1.49% | 29.2% | too few to judge (under 30) |
| event_72h / fit | Rising | 17 | +3.42% | +1.77% | 58.8% | too few to judge (under 30) |
| event_72h / fit | Sideways | 5 | -1.49% | -3.14% | 20.0% | too few to judge (under 30) |
| event_72h / fit | Falling | 1 | -0.90% | -2.55% | 0.0% | too few to judge (under 30) |
| event_72h / holdout | Rising | 19 | -0.25% | -1.90% | 21.1% | too few to judge (under 30) |
| event_72h / holdout | Sideways | 25 | -0.34% | -1.99% | 20.0% | too few to judge (under 30) |
| event_72h / holdout | Falling | 24 | +0.51% | -1.14% | 45.8% | too few to judge (under 30) |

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
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-mstr-8k/test_plan-amendment-20261203-2335.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-mstr-8k/test_plan-amendment-20261203-2348-CALENDAR-SPLIT.md` |  |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 3 line(s): L62, L89, L119; e.g. “/ 9 / event_24h / 68 trades / −83.159350 / −3.475832 /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` | mentions 2 line(s): L50, L110; e.g. “/ 9 / event_24h / 68 / 68 / −13.16 / −178.12 / −7.44 / none /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` | mentions 1 line(s): L20; e.g. “/ 9 MSTR Monday 8-K (event_24h) / FAIL accepted / ACCEPT / REJECT /” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L81` | B07 item 9 MSTR Monday 8-K (sha 584c54421c54) |
| 2026-12-03 23:16 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L87` | B07 item 9 AMENDMENT 1 (8-K table classification) (sha 73bcb2edbd31) |
| 2026-12-03 23:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L90` | B07 batch AMENDMENT 1 (Kraken PF binding) (sha 52139e3f5089) |
| 2026-12-03 23:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L91` | B07 forward windows F1 depth veto, F2 item1 frozen, F3 item9, F4 item8 context (sha eba36322b078) |
| 2026-12-03 23:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L103` | B07 batch AMENDMENT 2 (fit_selection.json before holdout print) (sha f0260a298095) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L116` | B07 AMENDMENT 3 F2 USDC_BTC SHELVED; (g) is the single item-1 forward filter (sha c83e166b1e7a) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L118` | B07 item 9 AMENDMENT 2: calendar 70/30 (23/68 events) is the split that was used (sha 2b7daacffa0c) |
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
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-mstr-8k/exports_event_list.csv` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-mstr-8k/fit_selection.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-mstr-8k/run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-mstr-8k/run_PF70_superseded.log` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | listed in the catalog (results_path); spec file; mentions 1 line(s): L12; e.g. “/ 9 / b07-mstr-8k / event_24h / 68 / -13.16 / -83.16 (−3.48) / -27.16 (14; t −1.14) / -178.12 (−7.44) / 1.0 / ” |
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
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-mstr-8k/data_source.md` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-b07-mstr-8k/exports/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-mstr-8k/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-mstr-8k/results.md` | listed in the catalog (results_path); mentions 4 line(s): L3, L5, L32, L47; e.g. “Folder: 2026-12-03-b07-mstr-8k. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_ba” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-mstr-8k/run.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-mstr-8k/test_plan.md` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Results | `backtests/2026-12-03-b07-mstr-8k/results_PF70_superseded.json` |  |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 4 line(s): L21, L404, L406, L615; e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L32; e.g. “/ 2026-12-03 23:33 MST / B07 item 9: Strategy (MSTR) Monday BTC-purchase 8-K, long BTC (event study + rule) / ” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L35; e.g. “/ 25 / M-0098-T2 / M-0098 / MSTR Monday purchase filing / tested / single cell (Researcher label kept: M-0098-” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L30; e.g. “- M-0098 MSTR Monday purchase filing (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-EVENT.md` | mentions 1 line(s): L42; e.g. “### M-0098-T2 (parent M-0098 MSTR Monday purchase filing)” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L369; e.g. “### MSTR Monday purchase filing” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L37; e.g. “/ 25 / M-0098-T2 / M-0098 / MSTR Monday purchase filing / tested / single cell (Researcher label kept: M-0098-” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L32; e.g. “- M-0098 MSTR Monday purchase filing (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-EVENT.md` | mentions 1 line(s): L45; e.g. “### M-0098-T2 (parent M-0098 MSTR Monday purchase filing)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1247, L1304; e.g. “/ Other / MSTR Monday purchase filing / doesn't / Failed its pre-registered holdout at the Kraken Pro cost and” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L146, L647; e.g. “/ M-0098 / MSTR Monday purchase filing / tested; insufficient sample (n=68) / FAIL (insufficient sample). Hold” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L37; e.g. “/ 25 / M-0098-T2 / M-0098 / MSTR Monday purchase filing / tested / single cell (Researcher label kept: M-0098-” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L32; e.g. “- M-0098 MSTR Monday purchase filing (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md` | mentions 1 line(s): L45; e.g. “### M-0098-T2 (parent M-0098 MSTR Monday purchase filing)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L165; e.g. “/ M-0098 / MSTR Monday purchase filing / tested / tested, but its own harness reports per-trade returns / pool” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 86 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×7; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×2; Overseer review / clearance ×3; PREREG / plan ×6; PREREG-LOG row ×4; PREREG-LOG: amendment ×6; README ×1; Results ×5; Study file ×47; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
