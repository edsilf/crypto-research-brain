# M-0095 Cross-sectional momentum (Batch 07, long only)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **tested**

## CFO's note

This is an earlier long-only version of weekly cross-section momentum: hold the recent winners among a set of coins. The idea is the same as other “winners keep winning” rules. Both official versions failed after fees over 104 weeks (hundreds of entries, with weekly excess returns negative after costs), and overseers rejected it for trading. A later related book is M-0012, which also lost money after fees. This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | b07-xs-momentum; J1K1; J2K2 |
| What it is | Batch 07 long-only cross-sectional momentum (co-primaries J1K1 and J2K2). Related to, but not the same book as, later lookback S2. |
| Where the idea came from | Cross-section momentum. |
| Suggested by | Dec 3 Batch 07 |
| Pre-registered / locked | Batch 07 plan |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-b07-_batch/ |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** Both co-primaries failed. J1K1: 314 entries / 104 weeks, net Kraken PF −52.87 bps/wk excess (t −0.80). J2K2: 332 entries / 104 weeks, −79.60 (t −1.62). Holm p=1.0. All three overseers rejected it for trading; holdout used up.
- **On disk now (backtests/2026-12-03-b07-xs-momentum):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; backtests/2026-12-03-b07-xs-momentum/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-03-b07-_batch/B07-SUMMARY.md</summary>

**B07-SUMMARY.md › Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)**

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 3 | b07-xs-momentum J1K1 | co-primary | 314 entries / 104 wks | 56.27 /wk excess | 8.52 (0.13) | 43.99 (18 whole-book; t 0.67) | -52.87 (−0.80) | 1.0 | FAIL |
| 3 | b07-xs-momentum J2K2 | co-primary | 332 entries / 104 wks | -27.40 /wk excess | -50.24 (−1.03) | -33.28 (18 whole-book; t −0.68) | -79.60 (−1.62) | 1.0 | FAIL |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0095.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Weekly long-only top-quintile book: each row is one week of the portfolio (not one trade). Source: `backtests/2026-12-03-b07-xs-momentum/exports/weeks_J1K1.csv` and `weeks_J2K2.csv` (read only).

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

Weekly cost here depends on turnover, so each venue's weekly cost is the week's PF cost scaled by (2 x venue taker) / 1.60% (the study's PF round trip; PF2x row = 320 bps in the study's results.md). This scaling is an assumption stated here, not a figure from the study.

| co-primary / segment | weeks | before fees, mean per week | team PF row (160 bps round trip per unit of turnover) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| J1K1 / fit | 242 | +1.721% | +0.473% | +1.689% | +0.473% | +0.317% | +0.162% | -0.150% |
| J1K1 / holdout | 104 | -0.238% | -1.446% | -0.268% | -1.446% | -1.597% | -1.748% | -2.050% |
| J2K2 / fit | 242 | +1.490% | +0.863% | +1.474% | +0.863% | +0.785% | +0.706% | +0.550% |
| J2K2 / holdout | 104 | -1.074% | -1.713% | -1.090% | -1.713% | -1.793% | -1.873% | -2.032% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0095.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Weekly long-only top-quintile book: each row is one week of the portfolio (not one trade). Source: `backtests/2026-12-03-b07-xs-momentum/exports/weeks_J1K1.csv` and `weeks_J2K2.csv` (read only). Rule: REGIME-RULE view 1; weekly multi-coin books use BTC's label for the week.

| variant | regime | weeks | before fees, mean per week | after team cost, mean per week | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| J1K1 / fit | Rising | 114 | +4.96% | +3.74% | 51.8% |  |
| J1K1 / fit | Sideways | 78 | -0.70% | -1.95% | 34.6% |  |
| J1K1 / fit | Falling | 50 | -1.90% | -3.19% | 38.0% |  |
| J1K1 / holdout | Rising | 30 | +2.65% | +1.51% | 43.3% |  |
| J1K1 / holdout | Sideways | 44 | -3.02% | -4.30% | 43.2% |  |
| J1K1 / holdout | Falling | 30 | +0.96% | -0.21% | 40.0% |  |
| J2K2 / fit | Rising | 114 | +4.38% | +3.78% | 57.0% |  |
| J2K2 / fit | Sideways | 78 | -1.16% | -1.80% | 39.7% |  |
| J2K2 / fit | Falling | 50 | -0.97% | -1.64% | 46.0% |  |
| J2K2 / holdout | Rising | 30 | +0.33% | -0.28% | 43.3% |  |
| J2K2 / holdout | Sideways | 44 | -2.10% | -2.72% | 38.6% |  |
| J2K2 / holdout | Falling | 30 | -0.97% | -1.66% | 36.7% |  |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 3 line(s): L28, L72, L74; e.g. “/ 3 / Cross-sectional momentum, long-only weekly / measured (negative net of costs at 0.40 pp/week) / yes / co” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 4 line(s): L46, L83, L141, L143; e.g. “/ 3 / Long-only cross-sectional momentum / REJECT for trading / SHRINK (low prior; expected to fail the floor)” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2342-FIT-SELECTION-ORDER.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F1-LOGGER-AND-BINANCEUS.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` |  |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 4 line(s): L46, L83, L141, L143; e.g. “/ 3 / Long-only cross-sectional momentum / REJECT for trading / SHRINK (low prior; expected to fail the floor)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 1 line(s): L107; e.g. “### 3. Long-only cross-sectional momentum — REJECT (FAIL)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 2 line(s): L16, L54; e.g. “/ 3 / Long-only cross-sectional momentum / REJECT for trading / paper is perps, long-short, net = zero; gross ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` | mentions 1 line(s): L107; e.g. “3. **Cross-sectional momentum — FAIL (both co-primaries).** The only other n-bar in the batch besides item 6. ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L54; e.g. “### 3. Long-only cross-sectional momentum (weekly): SHRINK (low prior, expected to fail cost floor)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 3 line(s): L88, L90, L271; e.g. “## 3. Long-only cross-sectional momentum: REJECT” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L78` | B07 item 3 XS momentum J/K (1,1),(2,2) (sha 4102b9985eb0) |
| 2026-12-03 23:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L90` | B07 batch AMENDMENT 1 (Kraken PF binding) (sha 52139e3f5089) |
| 2026-12-03 23:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L91` | B07 forward windows F1 depth veto, F2 item1 frozen, F3 item9, F4 item8 context (sha eba36322b078) |
| 2026-12-03 23:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L103` | B07 batch AMENDMENT 2 (fit_selection.json before holdout print) (sha f0260a298095) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L116` | B07 AMENDMENT 3 F2 USDC_BTC SHELVED; (g) is the single item-1 forward filter (sha c83e166b1e7a) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L119` | B07 AMENDMENT 4 F1: Binance.US depth descriptive only (not a veto yet); logger 72h stop removed; gap checks (sha 908a07b2ec61) |
| 2026-12-04 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv.bak-20261204-notes` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | mentions 1 line(s): L28; e.g. “S2. B07 item 3 cross-sectional momentum J1K1 (2026-12-03-b07-xs-momentum/test_plan.md).” |
| 2026-12-04 12:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L152` | SIDECAR: depth10_log.csv # disclosure lines moved to depth10_log.notes.md (sha 88dcaa3e157d) |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-b07-_batch/archived-spec/README.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07port.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.dryrun.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-xs-momentum/recompute_plan_counts.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-xs-momentum/results.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-xs-momentum/run.log` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/batch-07-sweep-data/ssrn-7404139-csmom.md` | mentions 4 line(s): L24, L38, L40, L60; e.g. “# Cross-Sectional Momentum in Cryptocurrency: A Net-of-Costs Replication on Tradable Binance Perpetuals (2020-” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 3 line(s): L28, L72, L74; e.g. “/ 3 / Cross-sectional momentum, long-only weekly / measured (negative net of costs at 0.40 pp/week) / yes / co” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | listed in the catalog (results_path); spec file; mentions 3 line(s): L8, L9, L49; e.g. “/ 3 / b07-xs-momentum J1K1 / co-primary / 314 entries / 104 wks / 56.27 /wk excess / 8.52 (0.13) / 43.99 (18 w” |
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
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-xs-momentum/data_source.md` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-b07-xs-momentum/exports/` | 16 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-xs-momentum/fit_selection.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-xs-momentum/recompute_plan_counts.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-xs-momentum/recompute_plan_counts.log` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-xs-momentum/results.md` | listed in the catalog (results_path); mentions 1 line(s): L1; e.g. “# B07 item 3: cross-sectional momentum, long-only top quintile, weekly, Coinbase USD top-20 by 30d quote volum” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-xs-momentum/run.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-xs-momentum/test_plan.md` | mentions 1 line(s): L1; e.g. “# B07 item 3: cross-sectional momentum, long-only weekly (pre-registration)” |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | mentions 1 line(s): L8; e.g. “/ 3 / Long-only cross-sectional momentum / REJECT for trading / SHRINK (expected to fail the floor) / REJECT /” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| ~2026-12-05 13:22 | PREREG / plan | `backtests/2026-12-05-gross-six/PREREG.md` | mentions 1 line(s): L59; e.g. “/ S2 / S2_J1K1_stop2ATR: weekly cross-sectional momentum J1K1, long, ranked Sundays 00:00 UTC, top fifth (ceil” |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | mentions 1 line(s): L80; e.g. “/ 53 / https://run.unl.pt/server/api/core/bitstreams/4cabf56c-a1c0-4f54-8cbb-b4288b630610/content / A Practica” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 6 line(s): L21, L85, L132, L328, L338, L588; e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | mentions 1 line(s): L34; e.g. “/ B1#53 / https://run.unl.pt/server/api/core/bitstreams/4cabf56c-a1c0-4f54-8cbb-b4288b630610/content / A Pract” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L29; e.g. “/ 2026-12-03 23:33 MST / B07 item 3: cross-sectional momentum, long-only top quintile, weekly, Coinbase USD to” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L33; e.g. “/ 23 / M-0095-T1 / M-0095 / Cross-sectional momentum (Batch 07, long only) / tested / T1 slot, single cell; T2” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L28; e.g. “- M-0095 Cross-sectional momentum (Batch 07, long only) (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-EVENT.md` | mentions 2 line(s): L30, L33; e.g. “### M-0095-T1 (parent M-0095 Cross-sectional momentum (Batch 07, long only))” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L342; e.g. “### Cross-sectional momentum (long only)” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L35; e.g. “/ 23 / M-0095-T1 / M-0095 / Cross-sectional momentum (Batch 07, long only) / tested / T1 slot, single cell; T2” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L30; e.g. “- M-0095 Cross-sectional momentum (Batch 07, long only) (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-EVENT.md` | mentions 2 line(s): L33, L36; e.g. “### M-0095-T1 (parent M-0095 Cross-sectional momentum (Batch 07, long only))” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1244, L1304; e.g. “/ Other / Cross-sectional momentum (long only) / doesn't / Failed its pre-registered holdout at the Kraken Pro” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L143, L644; e.g. “/ M-0095 / Cross-sectional momentum (Batch 07, long only) / tested / Both co-primaries failed. J1K1: 314 entri” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L35; e.g. “/ 23 / M-0095-T1 / M-0095 / Cross-sectional momentum (Batch 07, long only) / tested / T1 slot, single cell; T2” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L30; e.g. “- M-0095 Cross-sectional momentum (Batch 07, long only) (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md` | mentions 2 line(s): L33, L36; e.g. “### M-0095-T1 (parent M-0095 Cross-sectional momentum (Batch 07, long only))” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L162; e.g. “/ M-0095 / Cross-sectional momentum (Batch 07, long only) / tested / tested, but its own harness reports per-t” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 92 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×5; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×4; Overseer review / clearance ×6; PREREG / plan ×8; PREREG-LOG row ×4; PREREG-LOG: amendment ×4; README ×1; Research note ×3; Results ×4; Study file ×48; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
