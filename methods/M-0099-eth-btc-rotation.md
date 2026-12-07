# M-0099 ETH/BTC rotation

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **tested**

## CFO's note

This rule rotates between Ethereum and Bitcoin using a moving-average style comparison of the two. The idea is to hold whichever of the two has been stronger. The set-aside check failed after fees, with only 28 switches over 161 weeks, too few to judge well, and the weekly excess return after costs was slightly negative. This hasn't been established as an edge.

| Field | Detail |
|---|---|
| Also known as | b07-ethbtc-rotation; ETH_20_100 |
| What it is | Batch 07: rotate between ETH and BTC on a moving-average style rule (primary ETH_20_100). |
| Where the idea came from | ETH/BTC relative-strength rotation. |
| Suggested by | Dec 3 Batch 07 |
| Pre-registered / locked | Batch 07 plan |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-b07-_batch/ |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** insufficient sample (28 switches)
- **In plain words:** FAIL (insufficient sample). Holdout 28 switches / 161 weeks, net Kraken PF −19.21 bps/wk excess (t −0.78), Holm p=1.0.
- **On disk now (backtests/2026-12-03-b07-ethbtc-rotation):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; backtests/2026-12-03-b07-ethbtc-rotation/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-03-b07-_batch/B07-SUMMARY.md</summary>

**B07-SUMMARY.md › Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)**

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 10 | b07-ethbtc-rotation | ETH_20_100 | 28 switches / 161 wks | 7.68 /wk excess | -3.81 (−0.16) | 5.38 (14; t 0.23) | -19.21 (−0.78) | 1.0 | FAIL (insufficient sample) |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0099.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the weekly export keeps the strategy return after the PF cost only, with no before-fee strategy return and no turnover column, so a fee-only venue row cannot be rebuilt from it without a new run. Source checked: `backtests/2026-12-03-b07-ethbtc-rotation/exports/weeks_all_variants.csv`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0099.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Weekly rotation book: each row is one week. Source: `backtests/2026-12-03-b07-ethbtc-rotation/exports/weeks_all_variants.csv` (read only). Rule: REGIME-RULE view 1, BTC's label for the week (the rule's convention for weekly ETH/BTC books).

Before fees: not measured. The export keeps the strategy's weekly return after the PF cost and the excess before and after cost, but not the strategy's own before-fee return (the Dec 5 regime report left this study out for that reason). After-cost figures only:

| variant / segment | regime | weeks | strategy after PF cost, mean per week | BTC benchmark, mean per week | excess after cost, mean per week | note |
|---|---|---:|---:|---:|---:|---|
| ETH_50_200 / fit | Rising | 174 | +4.339% | +4.177% | +0.162% |  |
| ETH_50_200 / fit | Sideways | 93 | -0.435% | +0.336% | -0.771% |  |
| ETH_50_200 / fit | Falling | 97 | -0.194% | +0.094% | -0.288% |  |
| ETH_50_200 / holdout | Rising | 61 | +1.690% | +1.665% | +0.025% |  |
| ETH_50_200 / holdout | Sideways | 64 | -0.857% | -1.225% | +0.368% |  |
| ETH_50_200 / holdout | Falling | 32 | +0.771% | +0.978% | -0.207% |  |
| ETH_20_100 / fit | Rising | 174 | +5.238% | +4.027% | +1.211% |  |
| ETH_20_100 / fit | Sideways | 102 | -0.099% | +0.419% | -0.518% |  |
| ETH_20_100 / fit | Falling | 98 | -0.554% | +0.095% | -0.649% |  |
| ETH_20_100 / holdout | Rising | 65 | +1.373% | +1.774% | -0.400% |  |
| ETH_20_100 / holdout | Sideways | 64 | -1.316% | -1.225% | -0.091% |  |
| ETH_20_100 / holdout | Falling | 32 | +1.006% | +0.978% | +0.028% |  |
| SOL_50_200 / fit | Rising | 63 | +3.043% | +2.703% | +0.341% |  |
| SOL_50_200 / fit | Sideways | 76 | -0.132% | +0.668% | -0.801% |  |
| SOL_50_200 / fit | Falling | 39 | -0.452% | -1.313% | +0.861% |  |
| SOL_50_200 / holdout | Rising | 19 | -0.412% | -0.586% | +0.174% | too few to judge (under 30) |
| SOL_50_200 / holdout | Sideways | 31 | -1.235% | -1.125% | -0.110% |  |
| SOL_50_200 / holdout | Falling | 27 | +0.312% | +0.064% | +0.248% | too few to judge (under 30) |
| SOL_20_100 / fit | Rising | 73 | +2.704% | +2.748% | -0.043% |  |
| SOL_20_100 / fit | Sideways | 77 | -0.710% | +0.502% | -1.212% |  |
| SOL_20_100 / fit | Falling | 39 | -0.979% | -1.314% | +0.335% |  |
| SOL_20_100 / holdout | Rising | 19 | -0.412% | -0.587% | +0.175% | too few to judge (under 30) |
| SOL_20_100 / holdout | Sideways | 35 | -1.114% | -1.211% | +0.097% |  |
| SOL_20_100 / holdout | Falling | 27 | +0.414% | +0.064% | +0.350% | too few to judge (under 30) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 1 line(s): L35; e.g. “/ 10 / ETH/BTC rotation filter / claim / yes / few switches; hype /” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 2 line(s): L53, L90; e.g. “/ 10 / ETH/BTC rotation / Cannot reach the gate / REJECT / REJECT /” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2342-FIT-SELECTION-ORDER.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F1-LOGGER-AND-BINANCEUS.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` |  |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 2 line(s): L53, L90; e.g. “/ 10 / ETH/BTC rotation / Cannot reach the gate / REJECT / REJECT /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 3 line(s): L63, L89, L123; e.g. “/ 10 / ETH_20_100 / 161 weeks (28 switches) / −3.813063 /wk excess / −0.159299 /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 1 line(s): L107; e.g. “- 10 ETH/BTC rotation: low danger, hype content ("altseason"); few switches; cannot reach the gate.” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` | mentions 2 line(s): L51, L111; e.g. “/ 10 / ETH_20_100 / 28 switches / 161 wks / +7.68 /wk excess / −19.21 /wk excess / −0.78 / none /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L107; e.g. “/ 10 / ETH/BTC rotation / REJECT / Claim-only, promotional sources. My count with the sweep's rule on Coinbase” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` | mentions 1 line(s): L21; e.g. “/ 10 ETH/BTC rotation (ETH_20_100) / FAIL accepted / ACCEPT / REJECT /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L198; e.g. “/ 10 ETH/BTC rotation / REJECT / Claim-only, altseason hype, few switches; adds ETH/SOL exposure; no stop; wee” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L82` | B07 item 10 ETH/BTC rotation (sha af2ed7320a15) |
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
| ~2026-12-04 23:14 | Study folder (grouped) | `backtests/2026-12-03-b07-ethbtc-rotation/exports/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-ethbtc-rotation/fit_selection.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-ethbtc-rotation/results.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-ethbtc-rotation/results_PF70_superseded.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-ethbtc-rotation/run_PF70_superseded.log` |  |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 1 line(s): L35; e.g. “/ 10 / ETH/BTC rotation filter / claim / yes / few switches; hype /” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | listed in the catalog (results_path); spec file; mentions 1 line(s): L13; e.g. “/ 10 / b07-ethbtc-rotation / ETH_20_100 / 28 switches / 161 wks / 7.68 /wk excess / -3.81 (−0.16) / 5.38 (14; ” |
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
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-ethbtc-rotation/data_source.md` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-ethbtc-rotation/results.md` | listed in the catalog (results_path); mentions 3 line(s): L1, L3, L17; e.g. “# B07 item 10: ETH/BTC-style rotation, weekly (primary ETH_20_100)” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-ethbtc-rotation/run.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-ethbtc-rotation/run.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-ethbtc-rotation/test_plan.md` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | mentions 1 line(s): L15; e.g. “/ 10 / ETH/BTC rotation / Cannot reach the gate / REJECT / REJECT / Claim/hype. O2: 48 switches, 24 into ETH. ” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:46 | Study file | `findings/market-regimes/REGIME-RULE.md` | mentions 1 line(s): L10; e.g. “- A trade gets the label of its own coin on its entry day. Weekly multi-coin books (xs-momentum, ETH/BTC rotat” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | mentions 2 line(s): L16, L299; e.g. “- A trade gets the label of its own coin on its entry day. Weekly multi-coin books (xs-momentum, ETH/BTC rotat” |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 6 line(s): L21, L132, L416, L426, L428, L623; e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L33; e.g. “/ 2026-12-03 23:33 MST / B07 item 10: ETH/BTC-style rotation, weekly (primary ETH_20_100) / 2026-12-03-b07-eth” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L36; e.g. “/ 26 / M-0099-T1 / M-0099 / ETH/BTC rotation / tested / T1 slot, single cell; T2: none / block 4 / weekly Sund” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L31; e.g. “- M-0099 ETH/BTC rotation (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-EVENT.md` | mentions 1 line(s): L48; e.g. “### M-0099-T1 (parent M-0099 ETH/BTC rotation)” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L378; e.g. “### ETH/BTC rotation” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L38; e.g. “/ 26 / M-0099-T1 / M-0099 / ETH/BTC rotation / tested / T1 slot, single cell; T2: none / block 4 / weekly Sund” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L33; e.g. “- M-0099 ETH/BTC rotation (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-EVENT.md` | mentions 1 line(s): L51; e.g. “### M-0099-T1 (parent M-0099 ETH/BTC rotation)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L408, L1248, L1304; e.g. “- **Synopsis:** A pre-registered batch of popular screens (Batch 07) all failed at the Kraken cost and at a 0.” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L147, L648; e.g. “/ M-0099 / ETH/BTC rotation / tested; insufficient sample (28 switches) / FAIL (insufficient sample). Holdout ” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L38; e.g. “/ 26 / M-0099-T1 / M-0099 / ETH/BTC rotation / tested / T1 slot, single cell; T2: none / block 4 / weekly Sund” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L33; e.g. “- M-0099 ETH/BTC rotation (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md` | mentions 1 line(s): L51; e.g. “### M-0099-T1 (parent M-0099 ETH/BTC rotation)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L166; e.g. “/ M-0099 / ETH/BTC rotation / tested / tested, but its own harness reports per-trade returns / pooled statisti” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |
| ~2026-12-06 18:48 | Results | `backtests/2026-12-06-sa-blocks-backfill/results.md` | mentions 1 line(s): L13; e.g. “The audit gives no per-method ranking, so the order was: The Owner-executable first, then largest trade count. Recur” |

Trail size: 89 items. FINDINGS.md conclusion IDs mentioning this method: C-15.

By type: Amendment / addendum ×5; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×2; Overseer review / clearance ×7; PREREG / plan ×6; PREREG-LOG row ×4; PREREG-LOG: amendment ×4; README ×1; Research note ×2; Results ×6; Study file ×47; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
