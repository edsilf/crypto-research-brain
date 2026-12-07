# M-0030 Phi / Fibonacci levels (Dec 3 pre-registered test)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This is an earlier pre-registered test of entering at phi or Fibonacci price levels. The idea is that prices often stall or bounce at those special ratios. The set-aside check did not pass: 143 trades, a 28% win rate, and a return of about −5.7%, while buy-and-hold was about +240% over the same comparison. This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | phi-crypto-test; Dec 3 phi/fib |
| What it is | Earlier pre-registered holdout of phi / Fibonacci level entries, filed in the Dec 3 research and ledger. |
| Where the idea came from | Phi and Fibonacci price-level claims. |
| Suggested by | Research backlog / Dec 3 program |
| Pre-registered / locked | Dec 3, 2026 (see PREREG-LOG and the research note) |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | raw/research/2026-12-03-phi-crypto-test.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** The pre-registered holdout did not pass. 143 trades; win rate 28.0%; return −5.74%; buy-and-hold +239.58%; Sharpe −0.28; t=−0.72.
- **On disk now (raw/research/batch-04-phi-test):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** raw/research/2026-12-03-phi-crypto-test.md; dashboard/what-works.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0035](M-0035-61-8-retracement-bounce-4-hour.md) 61.8% retracement bounce, 4-hour (tested); [M-0038](M-0038-fibonacci-kraken-alt-swings.md) Fibonacci Kraken alt swings (tested)

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-phi-crypto-test.md (research note; first 40 lines)</summary>

# Phi / Fibonacci crypto test (BTC, ETH, SOL): pre-registration, method, and results

- Date: 2026-12-03
- Topic: Do Fibonacci/phi price levels or phi time ratios beat placebo levels on BTC-USD, ETH-USD, SOL-USD?
- Status: draft-for-overseer-review
- Author: Crypto Researcher (batch 04)
- Code, data, and outputs: `batch-04-phi-test/` (next to this file)

## 0. Corrections and v2 pointer (added after Overseer review)

v1 numbers in sections 2–3 below are unchanged and frozen in `batch-04-phi-test/v1/`. Read them with these corrections:

- **Runtime** of the reported v1 run was about **31 s** on this box, not "~5 min".
- The first (buggy) run **had already finished**; it was not killed mid-run. Its daily T3 holdout raw p was 0.019 (Holm 0.152). See section 4.
- **"All Holm p = 1.00"** means: raw holdout p-values were 0.17–0.88, and Holm caps each of them at 1. That is a cap, not a measured p of 1.
- **Headline cost:** the 1h 0.618 rule's **gross** mean was about **−0.012%** per trade (628 trades, long+short). The −0.71% net figure is almost entirely the assumed 0.70% Kraken-based cost. The Owner's venue is Binance.US. See v2 for a Binance.US cost case and long-only as primary.
- **Daily holdout is underpowered** (17 long+short trades, 63 touches). A daily test here cannot reject a modest effect (v1 1d T1 null 95th percentile was about +13 pp; T4 placebo 95th percentile about +3.5% gross). Say "no evidence on daily," not "no edge on daily."
- **T3 (time ratios):** the v1 log-uniform null is not density-matched. Overseer 2 showed that a density-matched null (targets drawn from the observed ratios) is not uniformly harsher: on 1h holdout it gave raw p ≈ 0.055, driven by ratios near 1.0 (equal-length legs), not by phi. Phi-only targets {0.618, 1.618} gave p ≈ 0.24. v2 replaces the T3 null with a neighbour-matched test.
- **Clipping** affected only three 2017 train daily bars: BTC 2017-04-15 (low 0.06 vs body about 1,173–1,179, a bad print), ETH 2017-06-21 (low 0.10 vs body about 325–351, the documented GDAX flash crash), and ETH 2017-04-15 (high 74.98 vs body 47.19–48.94), which is a large wick and is the borderline case. No hourly bars were clipped. All three dates are in the train period (holdout starts in 2023).
- **SOL hourly placeholders:** the Coinbase 1h file contains 413 flat zero-volume bars (382 of them before the first SOL daily bar on 2021-06-17, printed at 40.5). Harmless for zigzag but they should not be in the file. Dropped in the v2 amendment, not in frozen v1/v2 mains.
- **Partial last daily bar:** 2026-12-04 UTC, flagged here; dropped in the v2 amendment.
- Pre-registration files and hashes: see section 7 and `<brain-root>/backtests/PREREG-LOG.md`.
- **v2 results (canonical X, long-only primary, Binance.US costs, block-bootstrap CIs, neighbour-matched T3, all grid X, Kraken 720-day replication) start at section 8.** The conclusion did not change. Phi/Fib remains closed for trading.


## 1. Pre-registration (written 2026-12-03 21:43 MST, BEFORE any test statistic was computed)

Data was downloaded first (row counts only were checked). No level, bounce, ratio, or trade statistic had been computed when this section was written. The design below is frozen; any deviation is listed in section 4.

**Data.** Coinbase Exchange public candles API (`api.exchange.coinbase.com/products/<pair>/candles`, no key, 300 candles per request, paginated).
- Daily (1d): BTC-USD from 2015-07-20, ETH-USD from 2016-05-18, SOL-USD from 2021-06-17, through the last stored bar (see the table; the final daily bar is the partial UTC day 2026-12-04 and is flagged, then dropped in the v2 amendment).
- Hourly (1h): BTC-USD and ETH-USD from 2019-01-01, SOL-USD from 2021-06-01, all to 2026-12-04 04:00 UTC.

**Split.** For each asset and timeframe, the first 70% of bars are the train set and the last 30% are the holdout. A swing or trade belongs to the period in which its confirmation bar falls. The holdout is evaluated once, with the parameters frozen on train.

**Swing detection (causal zigzag).** A swing high B is confirmed when the low falls X% below the running high. A swing low is confirmed when the high rises X% above the running low. The leg is A to B, where A is the prior confirmed pivot. Levels only become usable after the confirmation bar, so there is no lookahead.
- Grid of X values: 1d {10, 15, 20, 25, 30}%; 1h {3, 5, 8}%.
- **X is chosen on train only.** It is the value that maximises the pooled (3 assets) Fib-minus-placebo bounce-rate difference in train. This deliberately gives Fibonacci its best in-sample chance; the holdout then checks whether the edge survives.

**Test 1: levels bounce.** For each confirmed leg and each retracement ratio r, the level is L = B - r(B - A) for an up leg, mirrored for a down leg. Only levels that were not already crossed between B and the confirmation bar are eligible. Scanning forward from the bar after confirmation, the first touch is when price trades through L. The scan stops if price first makes a new extreme beyond B (trend resumed, no touch) or after 400 bars.


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0030.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: no per-trade export was kept for the Dec 3 phi-levels test (summary statistics only), so the same trade log cannot be re-priced per venue.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0030.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the Dec 3 pre-registered phi-levels test is written up in `raw/research/2026-12-03-phi-crypto-test.md` with summary statistics only; no per-trade export was kept (Dec 5 regime REPORT, 'no trade exports').

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-round-number-levels/AMENDMENT-2026-12-03-v2-align-spec-A.md` | mentions 1 line(s): L7; e.g. “- Path: `<brain-root>/raw/research/batch-04-phi-test/backtest-specs.md`” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-04-phi-golden-ratio.md` | mentions 4 line(s): L25, L26, L28, L82; e.g. “/ `2026-12-03-phi-round-numbers-self-fulfilling.md` / The real effect behind "levels work": orders cluster at ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-crypto-test.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 13 line(s): L7, L11, L96, L142, L148, L161 (+7 more); e.g. “- Code, data, and outputs: `batch-04-phi-test/` (next to this file)” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-fibonacci-retracements.md` | mentions 1 line(s): L28; e.g. “- Batch-04's own test on Coinbase BTC/ETH/SOL is in `2026-12-03-phi-crypto-test.md`.” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-fibonacci-time-cycles.md` | mentions 1 line(s): L24; e.g. “Use objective swings and compute duration ratio = duration(leg i+1) / duration(leg i). Compare the hit rate wi” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md` | mentions 1 line(s): L11; e.g. “This is measured in FX (Osler: 1-minute quotes 1996–1998, and dealer orders Aug 1999–Apr 2000). The effect is ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-04-phi-golden-ratio-verdict.md` | mentions 1 line(s): L5; e.g. “- Input: `raw/research/2026-12-03-batch-04-phi-golden-ratio.md`, the five `2026-12-03-phi-*.md` notes, `2026-1” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-04-phi-golden-ratio-review.md` | mentions 3 line(s): L8, L9, L53; e.g. “- 2026-12-03-phi-crypto-test.md (pre-registration, results, deviations)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-04-phi-golden-ratio-review.md` | mentions 1 line(s): L5; e.g. “- Batch: `raw/research/2026-12-03-batch-04-phi-golden-ratio.md` (index), `2026-12-03-phi-*.md` (5 notes), `202” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-ref-x_insider4-four-validation-gates.md` | mentions 1 line(s): L68; e.g. “- **Data.** Coinbase Exchange public candles (no key), the hourly files already built for the phi test (`raw/r” |
| 2026-12-03 22:06 | PREREG-LOG row | `backtests/PREREG-LOG.md#L10` | batch-04 phi/Fib crypto test v2 (Overseer cleanup) (sha c24b25b27c93) |
| 2026-12-03 22:06 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L11` | batch-04 phi/Fib v2 amendment: drop SOL placeholder bars and partial daily bar (sha ec4319fadcf5) |
| 2026-12-03 22:06 | PREREG-LOG row | `backtests/PREREG-LOG.md#L12` | batch-04 Backtester specs (round-number S/R and Winter FFT); not run in this batch (sha 32945505a4cd) |
| 2026-12-03 22:06 | PREREG-LOG row | `backtests/PREREG-LOG.md#L9` | batch-04 phi/Fib crypto test v1 (Coinbase BTC/ETH/SOL) (sha 00670a2e6559) |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 1 line(s): L30; e.g. “/ **Winter phi pilot** (raw/research/batch-04-phi-test v1/v2/v3, Coinbase 1d and 4h) / BTC 2023-07-07, ETH 202” |
| ~2026-12-04 23:14 | Overseer review / clearance | `backtests/2026-12-03-fib-kraken-alt-swings/researcher_code_review.md` | mentions 1 line(s): L1; e.g. “# Review of the Researcher's Coinbase Fib test (`batch-04-phi-test/phi_test.py`)” |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/round_number_osler.md` | mentions 1 line(s): L35; e.g. “"source": "Researcher's locked Spec A (raw/research/batch-04-phi-test/backtest-specs.md, sha256 32945505...) f” |
| ~2026-12-04 23:14 | Research note | `raw/research/batch-04-phi-test/backtest-specs.md` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/batch-04-phi-test/chart_holdout_1d.png` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/batch-04-phi-test/results.json` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-fib-kraken-alt-swings/test_plan.md` | mentions 1 line(s): L4; e.g. “Does a Fibonacci retracement edge appear on official Kraken public OHLC for BTC, ETH, and SOL (USD books), and” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-round-number-levels/results.md` | mentions 1 line(s): L4; e.g. “Researcher locked spec: `batch-04-phi-test/backtest-specs.md` sha256 `32945505a4cd4d8437f337a5c6750ccd3f86bcc4” |
| ~2026-12-04 23:15 | README | `raw/history/README.md` | mentions 1 line(s): L158; e.g. “- Coinbase BTC/ETH/SOL daily and hourly already fetched for other research (`raw/research/batch-04-phi-test/da” |
| ~2026-12-04 23:15 | Study folder (grouped) | `raw/research/batch-04-phi-test/archive/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-04-phi-test/chart_holdout_1h.png` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-04-phi-test/checksums.md5` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `raw/research/batch-04-phi-test/data-kraken/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `raw/research/batch-04-phi-test/data/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-04-phi-test/fetch.log` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-04-phi-test/fetch.py` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-04-phi-test/phi_test.py` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-04-phi-test/results_per_asset.csv` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-04-phi-test/results_summary.csv` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-04-phi-test/run.log` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `raw/research/batch-04-phi-test/superseded_run1_buggy_UNVIEWED/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `raw/research/batch-04-phi-test/v1/` | 15 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `raw/research/batch-04-phi-test/v2/` | 15 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Research note | `raw/research/batch-04-phi-test/v2/prereg-v2.md` | mentions 1 line(s): L16; e.g. “- Primary: the same Coinbase Exchange public daily and hourly candles used in v1 (`batch-04-phi-test/data/`), ” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 2 line(s): L71, L332; e.g. “Team files used for definitions (read only, not external sources): T1 `backtests/round2-2026-12/PREREG-round2-” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L231; e.g. “### M-0030 Phi / Fibonacci levels (Dec 3 pre-registered test)” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | listed in the catalog (results_path); mentions 2 line(s): L271, L278; e.g. “### Phi / Fibonacci levels” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1236; e.g. “/ Phi / Phi / Fibonacci levels / doesn't / The pre-registered holdout did not pass. 143 trades; win rate 28.0%” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L70, L588; e.g. “/ M-0030 / Phi / Fibonacci levels (Dec 3 pre-registered test) / tested / The pre-registered holdout did not pa” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L106; e.g. “/ M-0030 / Phi / Fibonacci levels (Dec 3 pre-registered test) / tested / tested, but its own harness reports p” |

Trail size: 46 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×1; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×4; Overseer review / clearance ×5; PREREG / plan ×1; PREREG-LOG row ×3; PREREG-LOG: amendment ×1; README ×1; Research note ×17; Results ×2; Study file ×3; Study folder (grouped) ×6.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
