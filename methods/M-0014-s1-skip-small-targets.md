# M-0014 S1, skip small targets

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Active trading rules** · Status: **tested**

## CFO's note

This is the trend-and-momentum rule, but it skips trades whose profit target is smaller than three times the fee. The idea is to avoid trades that fees would eat even if the price move works. In our ten-year test it still lost heavily after fees (about −$937), and the later check period was about the same. Skipping the smallest targets has not turned this rule around so far.

| Field | Detail |
|---|---|
| Also known as | V2 |
| What it is | S1, skipping trades where the target is smaller than 3× the fee. |
| Where the idea came from | Fee-aware variant of S1. |
| Suggested by | Team lookback / fee-aware variants |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This hasn't worked so far. Ten-year net −$936.52; holdout −$936.10 (FAIL; Holm p = 1.0).
- **On disk now (backtests/lookback-2026):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/ten-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/five-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/fee-aware):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/benchmarks):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/results.md; also five-year/results.md, lookback-2026/results.md, fee-aware/results.md; backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md
- **Charts:** findings/active-trading/charts/
- **Related methods / re-tests:** [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested); [M-0018](M-0018-short-only-plus-skip-small-targets.md) Short-only plus skip small targets (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/results.md</summary>

**results.md › Net after fees (pf = Kraken taker, MAIN) — USD**

| strategy | ten-year continuous (2017-01-01→) trades / net / end equity | 2022–2027 fresh $1,000 trades / net | 2026 fresh $1,000 trades / net | maker ten-year (sensitivity) | gross ten-year |
|---|---|---|---|---:|---:|
| V2_S1_min_move_3x | 1357 / -936.52 / 63.48 | 1462 / -936.47 | 621 / -695.94 | -936.06 | -288.07 |

**results.md › Holdout and gate (fresh $1,000 per block, pf; Holm over 8 strategies per block)**

| strategy | block | trades | net USD | t | raw p | Holm p | pf2x net | verdict | contamination |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| V2_S1_min_move_3x | block_B | 1301 | -936.10 | -12.59 | 1.0000 | 1.0000 | -936.65 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| V2_S1_min_move_3x | block_A | 1357 | -936.52 | -12.32 | 1.0000 | 1.0000 | -936.14 | FAIL | includes seen 2022-2023 |
| V2_S1_min_move_3x | pre2022_unseen | 1357 | -936.52 | -12.32 | 1.0000 | 1.0000 | -936.14 | FAIL | least-contaminated (2017-2021 not seen before) |

**results.md › Each calendar year (fresh $1,000, pf net USD / trades)**

| strategy | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V2_S1_min_move_3x | -416.71 / 347 | -599.70 / 436 | -576.79 / 367 | -701.50 / 659 | -934.62 / 1304 | -812.58 / 978 | -736.46 / 643 | -909.64 / 1131 | -845.66 / 1038 | -695.94 / 621 |


</details>

<details><summary>Rows for this method in backtests/lookback-2026/five-year/results.md</summary>

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block B: 30% holdout, CONTAMINATED by selection (gate family)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| V2_S1_min_move_3x | 1073 | 41.3% | -860.37 | -9.86 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block A: first 70%, less-contaminated in-sample block (Holm over its own 8 p-values)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| V2_S1_min_move_3x | 1460 | 40.4% | -936.36 | -11.78 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

**results.md › 2026-only slice (fresh $1,000 at 2026-01-01 through the latest day)**

| strategy / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V2_S1_min_move_3x / pf taker (MAIN) | 621 | 41.2% | 120.68 | -695.94 | 304.06 | -69.80 | -6.59 | -7.84 | 1.0000 |
| V2_S1_min_move_3x / maker 0.80% RT (SENSITIVITY only) | 627 | 41.6% | 87.77 | -454.70 | 545.30 | -46.68 | -3.28 | -3.92 | 1.0000 |
| V2_S1_min_move_3x / gross | 632 | 41.5% | 23.93 | 23.93 | 1,023.18 | -24.00 | 0.22 | 0.29 | 0.3845 |

**results.md › Per-year table (each year a fresh $1,000 book; net after Kraken taker fees = pf)**

| strategy | year | trades | win rate | pf net $ | pf end equity $ | pf max DD % | pf Sharpe | maker net $ (SENSITIVITY) | gross $ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| V2_S1_min_move_3x | 2022 | 978 | 41.5% | -812.58 | 187.42 | -82.33 | -6.14 | -569.38 | 202.71 |
| V2_S1_min_move_3x | 2023 | 647 | 38.8% | -739.08 | 259.94 | -74.89 | -6.43 | -524.30 | -94.62 |
| V2_S1_min_move_3x | 2024 | 1131 | 38.6% | -909.64 | 90.29 | -90.97 | -8.97 | -760.85 | -209.27 |
| V2_S1_min_move_3x | 2025 | 1038 | 41.3% | -845.66 | 154.34 | -85.05 | -6.55 | -598.48 | 186.93 |
| V2_S1_min_move_3x | 2026 (to date) | 621 | 41.2% | -695.94 | 304.06 | -69.80 | -6.59 | -454.70 | 23.93 |

**results.md › Blocks (fresh $1,000)**

| strategy / block / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V2_S1_min_move_3x / A / pf taker (MAIN) | 1460 | 40.4% | 242.07 | -936.36 | 63.64 | -93.96 | -4.38 | -11.78 | 1.0000 |
| V2_S1_min_move_3x / A / maker 0.80% RT (SENSITIVITY only) | 2561 | 40.4% | 154.62 | -936.11 | 63.89 | -94.25 | -3.44 | -8.85 | 1.0000 |
| V2_S1_min_move_3x / A / pf 2x hurdle | 771 | 42.2% | 200.80 | -936.05 | 63.95 | -93.66 | -5.28 | -15.97 | 1.0000 |
| V2_S1_min_move_3x / B contaminated / pf taker (MAIN) | 1073 | 41.3% | 226.66 | -860.37 | 139.63 | -86.38 | -6.26 | -9.86 | 1.0000 |
| V2_S1_min_move_3x / B contaminated / maker 0.80% RT (SENSITIVITY only) | 1087 | 41.8% | 214.47 | -621.05 | 378.95 | -64.58 | -2.88 | -4.75 | 1.0000 |
| V2_S1_min_move_3x / B contaminated / pf 2x hurdle | 733 | 41.7% | 176.69 | -935.91 | 64.09 | -93.65 | -9.68 | -16.68 | 1.0000 |


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 8 methods, so its rows are keyed by strategy cell, not by method ID.

Venues ranked by fee (as written in that file):

| Rank among jurisdiction-usable venues | Venue | Taker fee used | Maker fee (not used) | Tier | Fee source and date | the Owner's jurisdiction |
|---|---|---:|---:|---|---|---|
| 1 | Binance.US Advanced (status per owner) | 0.020% | 0.000% | all VIP levels below $500M; other pairs | binance.us/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 2 | Kraken Pro (pass/fail venue) | 0.800% | 0.400% | Tier 1 ($0+ spot) | kraken.com/pro/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 3 | Coinbase Advanced | 0.900% | 0.500% | Intro ($0+) | coinbase.com/advanced-fees saved page of 2026-12-04 23:28 MST (not readable today) | yes (from the team fees study; no jurisdiction list found) |
| 4 | Fidelity Crypto | 1.000% | 1.000% | single rate, 1% buy and sell | team catalog entry 2026-12-04 (page returned HTTP 400 today) | yes (official list) |
| 5 | Gemini ActiveTrader | 1.200% | 0.600% | lowest tier (>= $0) | gemini.com ActiveTrader schedule, fetched 2026-12-06 16:27 MST | yes (official list) |
| not ranked: the Owner's jurisdiction not confirmed | OKX US | 0.350% | 0.200% | Regular tier | team catalog entry 2026-12-04 (page has no figures in HTML) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Bitstamp USA | 0.400% | 0.300% | base tier (schedule valid from 2026-12-01) | team catalog entry 2026-12-04 (browser check today) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Crypto.com Exchange | 0.500% | 0.250% | base tier | team ranking file 2026-12-05 (page has no figures in HTML) | app confirmed; Exchange product NOT CONFIRMED |

Values are what a starting $1,000 would be worth, 1 year / 2.5 years / 5 years / 10 years, before fees and after fees on each venue:

| Strategy / asset | Before fees | After fees (Kraken-primary: 0.80% + measured spread) | Binance.US Advanced (0.020%) (status per owner) | Kraken Pro (0.800%) | Coinbase Advanced (0.900%) | Fidelity Crypto (1.000%) | Gemini ActiveTrader (1.200%) | OKX US (0.350%) [jurisdiction not confirmed] | Bitstamp USA (0.400%) [jurisdiction not confirmed] | Crypto.com Exchange (0.500%) [jurisdiction not confirmed] |
|---|---|---|---|---|---|---|---|---|---|---|
| V2_S1_min_move_3x, M-0014 | $1,113.98 / $1,041.42 / $1,112.02 / $1,000.10 | $295.43 / $63.80 / $63.81 / $63.46 | $1,094.16 / $1,017.86 / $1,086.54 / $977.21 | $320.97 / $99.11 / $92.60 / $84.46 | $221.84 / -$18.67* / -$34.83* / -$29.99* | $122.72 / -$136.46* / -$162.26* / -$144.45* | -$75.54* / -$372.04* / -$417.11* / -$373.36* | $767.04 / $629.16 / $666.03 / $599.51 | $717.48 / $570.27 / $602.31 / $542.28 | $618.35 / $452.48 / $474.88 / $427.82 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md`.

- What-if $1,000 (1y/2.5y/5y/10y): rule $295.43/$63.80/$63.81/$63.46; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0014.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1; each trade gets its own coin's label on its entry day (UTC). Train and holdout pooled (ten-year file). Source: `backtests/lookback-2026/ten-year/outputs/V2_S1_min_move_3x_pf_trades.csv` (locked, read only). The same per-trade figures were first published in `findings/market-regimes/tables/by_regime.csv` (Dec 5); win rate here is after the Kraken cost row.

| book | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| V2_S1_min_move_3x | Rising | 681 | -0.15% | -1.79% | 40.2% |  |
| V2_S1_min_move_3x | Sideways | 179 | -0.97% | -2.60% | 31.8% |  |
| V2_S1_min_move_3x | Falling | 371 | -0.10% | -1.75% | 40.2% |  |
| V2_S1_min_move_3x | Unlabeled | 126 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L100` | veto spec (f) Binance.US depth10 veto, item 17: V1/V2 x BTC/ETH/SOL m=6 (sha 82dfa5e6330a) |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path) |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/benchmarks/PLAN-2026-12-04-1230-BH-FEE-V4.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/fee-aware/PLAN-2026-12-04-1205-fee-aware.md` | mentions 4 line(s): L10, L24, L28, L32; e.g. “- V2-V5 are fee-reduction ideas chosen after seeing that fees, not signals, dominate the loss. They are also c” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/five-year/AMENDMENT-2026-12-04-1200-FIVE-YEAR-WINDOW.md` | mentions 1 line(s): L18; e.g. “S1 combined (registered trend_momentum v1 long+short); S2 J1K1 long with the lookback 2xATR14 stop; fee-aware ” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/AMENDMENT-2026-12-04-1332-TEN-YEAR-STRATEGIES-BH.md` |  |
| 2026-12-04 11:40 | PREREG-LOG row | `backtests/PREREG-LOG.md#L140` | LOOKBACK PLAN (descriptive, not a gate test): FULL-YEAR LOOKBACK 2026, S1 trend_momentum v1 (long/short) + S2 B07 item 3 xs-momentum J1K1 (long, lookback-only 2-ATR stop  (sha 3022c7f2b916) |
| 2026-12-04 11:41 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L141` | LOOKBACK PLAN AMENDMENT 1: run window starts 2025-12-01 (Dec 2025 shown as its own line); headline year 2026-01-01..2027-01-01 unchanged; continuous equity from Dec 1 + h (sha 4aecc922171d) |
| 2026-12-04 11:53 | PREREG-LOG row | `backtests/PREREG-LOG.md#L142` | LOOKBACK FEE-AWARE PLAN (hindsight, NOT a gate pass): 6 frozen variants (S1 short-only; S1 min-move 3x cost; S1 target/time x2; S1 fee cap 0.1% equity; S2 biweekly; short (sha 1ae3c6fcffa7) |
| 2026-12-04 11:57 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L143` | LOOKBACK AMENDMENT 2: FIVE-YEAR WINDOW 2022-01-01..latest (cap 2027-01-01); discloses S1/S2/fee-aware variants were chosen after seeing 2025-12..2026-12, which now sits i (sha 7a811e3355b6) |
| 2026-12-04 12:26 | PREREG-LOG row | `backtests/PREREG-LOG.md#L144` | LOOKBACK PLAN: B&H benchmarks (BTC, ETH, SOL, 1/3 basket no rebalance), official Kraken Pro Tier 1 fee sensitivity (maker 0.40% / taker 0.80% both legs + measured spread; (sha 39696b4a7342) |
| 2026-12-04 13:27 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L168` | LOOKBACK AMENDMENT 5: ten-year window for S1, S2, V1–V6 and buy-and-hold; FIXED split 2024-01-01 17:00 UTC; Holm over 8 on block B / block A / pre2022_unseen; suspension  (sha 3ea453ed1018) |
| 2026-12-04 22:29 | PREREG-LOG row | `backtests/PREREG-LOG.md#L215` | Binance.US fee source (COST row only, no Binance/Binance.US price data): official page https://www.binance.us/fees checked 2026-12-04 22:25:55 MST (HTTP Date Sat, 05 Dec  (sha f996d59c7273) |
| 2026-12-04 22:48 | PREREG-LOG row | `backtests/PREREG-LOG.md#L221` | BINANCEUS-FEES.md updated (sole copy): added machine line BUS_BASE_TAKER_PCT: 0.02% (base-tier Advanced (Spot) taker per side, percent; official page check 2026-12-04 22: (sha f4f003b198eb) |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/DATA-SOURCES.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/LEAD-BRAIN-NOTIFY.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/benchmarks/append_benchmark_sections.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/fee-aware/results.md` | listed in the catalog (results_path); mentions 2 line(s): L6, L328; e.g. “- **DISCLOSURE:** Motivation (S1 short-side gross +$476, t 2.36) was seen on the full window including the hol” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fee-aware/run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fetch_data.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/DATA-SOURCES.md` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/five-year/charts/V2_S1_min_move_3x.png` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/coin-first-dates.csv` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/fetch5.out` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/make_report5.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/five-year/results.md` | listed in the catalog (results_path); mentions 1 line(s): L111; e.g. “### V6_S1_short_only_min_move_3x: V1+V2 (holdout-informed)” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/lookback.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/lookback_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/make_report.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/results.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/run.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/bh_results10.json` |  |
| ~2026-12-04 23:14 | Study folder (grouped) | `backtests/lookback-2026/ten-year/data/` | 55 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/run10.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/update.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/UPDATE-LOG.jsonl` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/benchmarks/add_bh_to_charts.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/benchmarks/bh.py` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/benchmarks/bh_results.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/benchmarks/run_bh.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/charts/` | 3 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/data/` | 57 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/fee-aware/charts/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/fee-aware/make_report_fa.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/fee-aware/outputs/` | 12 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/fee-aware/results.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/fee-aware/run_fa.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/five-year/charts/` | 9 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/five-year/data/` | 56 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/fetch5.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/five-year/outputs/` | 16 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/five-year/results.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/run5.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/run5.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/outputs/` | 14 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/results.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/bh10.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/build_view.py` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/V2_S1_min_move_3x.png` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/make_report10.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/ten-year/outputs/` | 62 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/run10.py` |  |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/V2_S1_min_move_3x.png` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/benchmarks/outputs/` | 28 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/state/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/ten-year/charts/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/terms/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path) |
| 2026-12-06 15:15 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L316` | shorts-futures HEDGE-V2 prereg draft filed (not locked, not run; answers Overseer 3 H1-H5; liquidation at 40% margin level with a 2% fee, conversion fees if a deficiency  (sha 95379f7bbae1) |
| 2026-12-06 17:21 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L362` | shorts-futures HEDGE-V2 O3 PREREG REVIEW, NOT a key (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY; NOT EXECUTABLE BY the Owner / research only; PREREG 95379f7bbae11314, pa (sha 79e41e2f1a2c) |
| 2026-12-06 17:28 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L381` | hedge-v2 PREREG R1 filed (fixes for Overseer 3 HV1-HV4 and conditions 1-7; BACKTEST RUN ONLY; NOT EXECUTABLE BY the Owner, research only; base prereg 95379f7bbae11314, review p (sha 817eafc6135d) |
| 2026-12-06 17:29 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L383` | hedge-v2 PREREG R2 filed (venue wording: Binance.US full fee and net row labelled status per owner, ranked by fee with the jurisdiction venues; Kraken stays the pa (sha 8bea19f937fb) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 2 line(s): L40, L46; e.g. “/ V2 S1 skip small targets (M-0014) / $295.43 / $501.81 / $63.80 / $634.90 / $63.81 / $933.32 / $63.46 / $59,5” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 7 line(s): L74, L550, L554, L650, L662, L1185 (+1 more); e.g. “Among active trading rules, none made money over the ten years after fees. Least bad: the biweekly version of ” |

Trail size: 80 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Chart ×3; FINDINGS.md section ×1; Idea / reference note ×3; PREREG / plan ×3; PREREG-LOG row ×6; PREREG-LOG: PREREG ×3; PREREG-LOG: amendment ×3; PREREG-LOG: clearance ×1; Results ×10; Study file ×30; Study folder (grouped) ×14.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
