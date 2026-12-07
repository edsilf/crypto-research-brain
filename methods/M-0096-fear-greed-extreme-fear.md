# M-0096 Fear & Greed extreme fear

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **tested**

## CFO's note

This rule buys when a Fear & Greed-style index is in extreme fear, tested as a Solana entry in this book. The idea is that times of panic might be better buying moments than times of euphoria. The set-aside check failed and had only 5 trades, far too few to tell, with a large loss after fees in that tiny sample. This hasn't been established as an edge. A later idea that only tweaks order spreads with the same index is M-0117 and has not been run as a trade book.

| Field | Detail |
|---|---|
| Also known as | b07-fear-greed; SOL_H7; fng-spread-context |
| What it is | Batch 07: buy on extreme Fear & Greed (primary SOL_H7). A later FNG spread-context prereg is descriptive only. |
| Where the idea came from | CNN Fear & Greed style extreme-fear entries. |
| Suggested by | Dec 3 Batch 07 |
| Pre-registered / locked | Batch 07 plan; fng-spread-context prereg frozen as descriptive / alternative |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-b07-_batch/; backtests/preregs/2026-12-04-fng-spread-context-prereg.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** insufficient sample (n=5)
- **In plain words:** FAIL (insufficient sample). Holdout n=5, gross −730.89 bps, net Kraken PF −890.89 bps (t −3.02), Holm p=1.0. The later Fear & Greed spread-context idea was SHRINK / descriptive log only and can only raise the cost estimate (what-works.md).
- **On disk now (backtests/2026-12-03-b07-fear-greed):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; backtests/2026-12-03-b07-fear-greed/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-03-b07-_batch/B07-SUMMARY.md</summary>

**B07-SUMMARY.md › Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)**

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 4 | b07-fear-greed | SOL_H7 | 5 | -730.89 | -800.89 (−2.72) | -748.89 (18; t −2.54) | -890.89 (−3.02) | 1.0 | FAIL (insufficient sample) |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0096.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-fear-greed/exports/trades_all_variants.csv` (read only).

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

| variant | trades | before fees | team cost row (study PF row, 160.0 to 165.0 bps round trip) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC_H7 / fit | 24 | -3.401% | -5.050% | -3.441% | -5.001% | -5.201% | -5.401% | -5.801% |
| BTC_H7 / holdout | 9 | +0.402% | -1.247% | +0.362% | -1.198% | -1.398% | -1.598% | -1.998% |
| BTC_H30 / fit | 19 | -2.980% | -4.630% | -3.020% | -4.580% | -4.780% | -4.980% | -5.380% |
| BTC_H30 / holdout | 7 | -1.905% | -3.555% | -1.945% | -3.505% | -3.705% | -3.905% | -4.305% |
| BTC_H90 / fit | 11 | -9.562% | -11.211% | -9.602% | -11.162% | -11.362% | -11.562% | -11.962% |
| BTC_H90 / holdout | 5 | +4.397% | +2.748% | +4.357% | +2.797% | +2.597% | +2.397% | +1.997% |
| ETH_H7 / fit | 24 | -5.048% | -6.674% | -5.088% | -6.648% | -6.848% | -7.048% | -7.448% |
| ETH_H7 / holdout | 9 | -0.781% | -2.407% | -0.821% | -2.381% | -2.581% | -2.781% | -3.181% |
| ETH_H30 / fit | 19 | -7.172% | -8.798% | -7.212% | -8.772% | -8.972% | -9.172% | -9.572% |
| ETH_H30 / holdout | 7 | -9.951% | -11.577% | -9.991% | -11.551% | -11.751% | -11.951% | -12.351% |
| ETH_H90 / fit | 11 | -13.603% | -15.228% | -13.643% | -15.203% | -15.403% | -15.603% | -16.003% |
| ETH_H90 / holdout | 5 | -2.255% | -3.881% | -2.295% | -3.855% | -4.055% | -4.255% | -4.655% |
| SOL_H7 / fit | 12 | +0.715% | -0.885% | +0.675% | -0.885% | -1.085% | -1.285% | -1.685% |
| SOL_H7 / holdout | 5 | -7.309% | -8.909% | -7.349% | -8.909% | -9.109% | -9.309% | -9.709% |
| SOL_H30 / fit | 11 | -2.610% | -4.210% | -2.650% | -4.210% | -4.410% | -4.610% | -5.010% |
| SOL_H30 / holdout | 3 | -23.485% | -25.085% | -23.525% | -25.085% | -25.285% | -25.485% | -25.885% |
| SOL_H90 / fit | 6 | -15.457% | -17.057% | -15.497% | -17.057% | -17.257% | -17.457% | -17.857% |
| SOL_H90 / holdout | 3 | -13.426% | -15.026% | -13.466% | -15.026% | -15.226% | -15.426% | -15.826% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0096.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.

Source: `backtests/2026-12-03-b07-fear-greed/exports/trades_all_variants.csv` (read only). Rule: REGIME-RULE view 1, coin label on the entry day (UTC). The Dec 5 regime report pooled all variants into one row (`findings/market-regimes/tables/by_regime.csv`); this file splits them.

| variant | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| BTC_H7 / fit | Rising | 3 | -2.83% | -4.48% | 0.0% | too few to judge (under 30) |
| BTC_H7 / fit | Sideways | 8 | -11.74% | -13.39% | 25.0% | too few to judge (under 30) |
| BTC_H7 / fit | Falling | 13 | +1.60% | -0.05% | 30.8% | too few to judge (under 30) |
| BTC_H7 / holdout | Rising | 0 | - | - | - | no trades |
| BTC_H7 / holdout | Sideways | 6 | -2.54% | -4.19% | 33.3% | too few to judge (under 30) |
| BTC_H7 / holdout | Falling | 3 | +6.29% | +4.64% | 66.7% | too few to judge (under 30) |
| BTC_H30 / fit | Rising | 2 | +15.78% | +14.13% | 50.0% | too few to judge (under 30) |
| BTC_H30 / fit | Sideways | 7 | -16.24% | -17.89% | 14.3% | too few to judge (under 30) |
| BTC_H30 / fit | Falling | 10 | +2.55% | +0.90% | 60.0% | too few to judge (under 30) |
| BTC_H30 / holdout | Rising | 0 | - | - | - | no trades |
| BTC_H30 / holdout | Sideways | 4 | -7.12% | -8.77% | 0.0% | too few to judge (under 30) |
| BTC_H30 / holdout | Falling | 3 | +5.05% | +3.40% | 66.7% | too few to judge (under 30) |
| BTC_H90 / fit | Rising | 2 | -5.73% | -7.38% | 50.0% | too few to judge (under 30) |
| BTC_H90 / fit | Sideways | 5 | -12.29% | -13.94% | 20.0% | too few to judge (under 30) |
| BTC_H90 / fit | Falling | 4 | -8.07% | -9.72% | 25.0% | too few to judge (under 30) |
| BTC_H90 / holdout | Rising | 0 | - | - | - | no trades |
| BTC_H90 / holdout | Sideways | 4 | +9.13% | +7.48% | 75.0% | too few to judge (under 30) |
| BTC_H90 / holdout | Falling | 1 | -14.55% | -16.20% | 0.0% | too few to judge (under 30) |
| ETH_H7 / fit | Rising | 5 | -19.64% | -21.26% | 0.0% | too few to judge (under 30) |
| ETH_H7 / fit | Sideways | 3 | -2.48% | -4.10% | 33.3% | too few to judge (under 30) |
| ETH_H7 / fit | Falling | 16 | -0.97% | -2.60% | 50.0% | too few to judge (under 30) |
| ETH_H7 / holdout | Rising | 1 | -4.14% | -5.77% | 0.0% | too few to judge (under 30) |
| ETH_H7 / holdout | Sideways | 3 | -7.99% | -9.62% | 33.3% | too few to judge (under 30) |
| ETH_H7 / holdout | Falling | 5 | +4.22% | +2.59% | 60.0% | too few to judge (under 30) |
| ETH_H30 / fit | Rising | 5 | -6.86% | -8.49% | 20.0% | too few to judge (under 30) |
| ETH_H30 / fit | Sideways | 2 | -32.65% | -34.27% | 0.0% | too few to judge (under 30) |
| ETH_H30 / fit | Falling | 12 | -3.05% | -4.68% | 41.7% | too few to judge (under 30) |
| ETH_H30 / holdout | Rising | 1 | -17.80% | -19.43% | 0.0% | too few to judge (under 30) |
| ETH_H30 / holdout | Sideways | 1 | -21.68% | -23.30% | 0.0% | too few to judge (under 30) |
| ETH_H30 / holdout | Falling | 5 | -6.04% | -7.66% | 40.0% | too few to judge (under 30) |
| ETH_H90 / fit | Rising | 4 | +5.43% | +3.80% | 50.0% | too few to judge (under 30) |
| ETH_H90 / fit | Sideways | 2 | -36.27% | -37.90% | 0.0% | too few to judge (under 30) |
| ETH_H90 / fit | Falling | 5 | -19.76% | -21.39% | 40.0% | too few to judge (under 30) |
| ETH_H90 / holdout | Rising | 1 | -25.84% | -27.47% | 0.0% | too few to judge (under 30) |
| ETH_H90 / holdout | Sideways | 1 | +24.95% | +23.33% | 100.0% | too few to judge (under 30) |
| ETH_H90 / holdout | Falling | 3 | -3.46% | -5.09% | 33.3% | too few to judge (under 30) |
| SOL_H7 / fit | Rising | 3 | -5.54% | -7.14% | 33.3% | too few to judge (under 30) |
| SOL_H7 / fit | Sideways | 2 | -5.67% | -7.27% | 0.0% | too few to judge (under 30) |
| SOL_H7 / fit | Falling | 7 | +5.22% | +3.62% | 71.4% | too few to judge (under 30) |
| SOL_H7 / holdout | Rising | 1 | -4.70% | -6.30% | 0.0% | too few to judge (under 30) |
| SOL_H7 / holdout | Sideways | 3 | -9.51% | -11.11% | 0.0% | too few to judge (under 30) |
| SOL_H7 / holdout | Falling | 1 | -3.31% | -4.91% | 0.0% | too few to judge (under 30) |
| SOL_H30 / fit | Rising | 2 | +16.95% | +15.35% | 50.0% | too few to judge (under 30) |
| SOL_H30 / fit | Sideways | 2 | -27.33% | -28.93% | 0.0% | too few to judge (under 30) |
| SOL_H30 / fit | Falling | 7 | -1.13% | -2.73% | 57.1% | too few to judge (under 30) |
| SOL_H30 / holdout | Rising | 1 | -21.63% | -23.23% | 0.0% | too few to judge (under 30) |
| SOL_H30 / holdout | Sideways | 1 | -14.22% | -15.82% | 0.0% | too few to judge (under 30) |
| SOL_H30 / holdout | Falling | 1 | -34.60% | -36.20% | 0.0% | too few to judge (under 30) |
| SOL_H90 / fit | Rising | 1 | +21.30% | +19.70% | 100.0% | too few to judge (under 30) |
| SOL_H90 / fit | Sideways | 2 | -10.35% | -11.95% | 50.0% | too few to judge (under 30) |
| SOL_H90 / fit | Falling | 3 | -31.11% | -32.71% | 33.3% | too few to judge (under 30) |
| SOL_H90 / holdout | Rising | 1 | -31.21% | -32.81% | 0.0% | too few to judge (under 30) |
| SOL_H90 / holdout | Sideways | 1 | +24.42% | +22.82% | 100.0% | too few to judge (under 30) |
| SOL_H90 / holdout | Falling | 1 | -33.49% | -35.09% | 0.0% | too few to judge (under 30) |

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
| 2026-12-03 | Amendment / addendum | `backtests/preregs/fng-spread-context-prereg-amendment-20261203-2348-ALTERNATIVE-ME-DESCRIPTIVE.md` | mentions 3 line(s): L2, L3, L4; e.g. “id: fng-spread-context-amendment-20261203-2348-ALTERNATIVE-ME-DESCRIPTIVE” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 3 line(s): L60, L89, L111; e.g. “/ 4 / SOL_H7 / 5 trades / −800.889961 / −2.718389 /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` | mentions 2 line(s): L48, L108; e.g. “/ 4 / SOL_H7 / 5 / 5 / −730.89 / −890.89 / −3.02 / none /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` | mentions 1 line(s): L18; e.g. “/ 4 Fear & Greed (SOL_H7) / FAIL accepted, n = 5 / ACCEPT (no information, not a finding) / REJECT /” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L79` | B07 item 4 Fear & Greed extreme fear (sha 10e1af9dce00) |
| 2026-12-03 23:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L90` | B07 batch AMENDMENT 1 (Kraken PF binding) (sha 52139e3f5089) |
| 2026-12-03 23:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L91` | B07 forward windows F1 depth veto, F2 item1 frozen, F3 item9, F4 item8 context (sha eba36322b078) |
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L102` | context spec (h) item 19 Fear&Greed spread multiplier, descriptive, m=6 (Binance.US + Kraken L1) (sha c67527f2c9f2) |
| 2026-12-03 23:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L103` | B07 batch AMENDMENT 2 (fit_selection.json before holdout print) (sha f0260a298095) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L115` | DATED AMENDMENT (h): Amendment to (h) Fear & Greed spread context: alternative.me approval and attribution, descriptive not credited, fixed variation rule (sha b1a04dce03ec) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L116` | B07 AMENDMENT 3 F2 USDC_BTC SHELVED; (g) is the single item-1 forward filter (sha c83e166b1e7a) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L119` | B07 AMENDMENT 4 F1: Binance.US depth descriptive only (not a veto yet); logger 72h stop removed; gap checks (sha 908a07b2ec61) |
| 2026-12-04 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv.bak-20261204-notes` |  |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 1 line(s): L22; e.g. “/ fng-spread-context / extreme Fear & Greed state as a cost multiplier >= 1 / forward 100 days; descriptive; B” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-fng-spread-context-prereg.md` | listed in the catalog (prereg_path); mentions 3 line(s): L2, L3, L21; e.g. “id: fng-spread-context” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/fng-spread-context-prereg-amendment-20261204-0802-FREEZE.md` | mentions 3 line(s): L2, L3, L4; e.g. “id: fng-spread-context-amendment-20261204-0802-FREEZE” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` | mentions 1 line(s): L29; e.g. “- (h): b07-fear-greed results exist (23:33) for a different question (extreme-fear entries); (h) is forward an” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 1 line(s): L30; e.g. “/ (h) fng-spread-context / 2026-12-04-fng-spread-context-prereg.md / c67527f2c9f26f1077fc615249d411640234d6561” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` | mentions 1 line(s): L18; e.g. “/ (h) fng-spread-context / c67527f2c9f26f1077fc615249d411640 / match /” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 1 line(s): L25; e.g. “/ Other frozen preregs that mention Jupiter only as part of the shared DEX cost wording (444; not a fee table)” |
| 2026-12-04 08:03 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L127` | DATED FREEZE AMENDMENT (h): vol-quintile cut METHOD frozen; values PENDING (days 1-30 start 2026-12-05) (sha a5689b72125a) |
| 2026-12-04 12:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L152` | SIDECAR: depth10_log.csv # disclosure lines moved to depth10_log.notes.md (sha 88dcaa3e157d) |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-b07-_batch/archived-spec/README.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07port.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.dryrun.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-fear-greed/fit_selection.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-fear-greed/results.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-b07-fear-greed/results.md` | listed in the catalog (results_path); mentions 4 line(s): L3, L5, L37, L55; e.g. “Folder: 2026-12-03-b07-fear-greed. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-fear-greed/run.py` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | listed in the catalog (results_path); spec file; mentions 1 line(s): L10; e.g. “/ 4 / b07-fear-greed / SOL_H7 / 5 / -730.89 / -800.89 (−2.72) / -748.89 (18; t −2.54) / -890.89 (−3.02) / 1.0 ” |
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
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-fear-greed/data_source.md` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-b07-fear-greed/exports/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-fear-greed/results_PF70_superseded.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-fear-greed/run.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-fear-greed/run_PF70_superseded.log` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-fear-greed/test_plan.md` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 1 line(s): L6; e.g. “/ Fear & Greed extreme fear / — / — / -1.20 / -2.84 / — / -11.63 / -13.26 / — / -4.37 / -6.00 /” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 3 line(s): L39, L84, L130; e.g. “/ Fear & Greed extreme fear / Dec 3 screens / 33 / -5.03% / -6.65% / -5.13% / 24% / n/a (unsized screen) / gro” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 4 line(s): L111, L183, L228, L274; e.g. “/ Fear & Greed extreme fear / — / — / -1.20 / -2.84 / — / -11.63 / -13.26 / — / -4.37 / -6.00 /” |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 4 line(s): L21, L361, L363, L597; e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L30; e.g. “/ 2026-12-03 23:33 MST / B07 item 4: Fear & Greed extreme-fear entries (long-only) / 2026-12-03-b07-fear-greed” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 1 line(s): L26; e.g. “- 2026-12-04 08:03 MST: Lead Brain 8 AM MST check-in block. PatternPlus coverage of the (e) 19-token universe measu” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L34; e.g. “/ 24 / M-0096-T2 / M-0096 / Fear & Greed extreme fear / tested / single cell (Researcher label kept: M-0096-T2” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L29; e.g. “- M-0096 Fear & Greed extreme fear (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-EVENT.md` | mentions 1 line(s): L36; e.g. “### M-0096-T2 (parent M-0096 Fear & Greed extreme fear)” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L351; e.g. “### Fear & Greed extreme fear” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L36; e.g. “/ 24 / M-0096-T2 / M-0096 / Fear & Greed extreme fear / tested / single cell (Researcher label kept: M-0096-T2” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L31; e.g. “- M-0096 Fear & Greed extreme fear (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-EVENT.md` | mentions 1 line(s): L39; e.g. “### M-0096-T2 (parent M-0096 Fear & Greed extreme fear)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L408, L1245, L1304; e.g. “- **Synopsis:** A pre-registered batch of popular screens (Batch 07) all failed at the Kraken cost and at a 0.” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L144, L645; e.g. “/ M-0096 / Fear & Greed extreme fear / tested; insufficient sample (n=5) / FAIL (insufficient sample). Holdout” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L36; e.g. “/ 24 / M-0096-T2 / M-0096 / Fear & Greed extreme fear / tested / single cell (Researcher label kept: M-0096-T2” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L31; e.g. “- M-0096 Fear & Greed extreme fear (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md` | mentions 1 line(s): L39; e.g. “### M-0096-T2 (parent M-0096 Fear & Greed extreme fear)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L163; e.g. “/ M-0096 / Fear & Greed extreme fear / tested / tested, but its own harness reports per-trade returns / pooled” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 95 items. FINDINGS.md conclusion IDs mentioning this method: C-15.

By type: Amendment / addendum ×7; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×3; Overseer review / clearance ×6; PREREG / plan ×8; PREREG-LOG row ×5; PREREG-LOG: amendment ×6; README ×1; Research note ×1; Results ×5; Study file ×48; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
