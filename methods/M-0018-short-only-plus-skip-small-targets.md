# M-0018 Short-only plus skip small targets

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Active trading rules** · Status: **tested**

## CFO's note

This combines two tweaks to the trend-and-momentum rule: only the short side, and skipping trades whose target is small compared with the fee. The idea is that both tweaks together might cut costs and bad trades. In our ten-year test it still lost heavily after fees (about −$936), and the later check period was similar (about −$932). The combined tweaks have not turned this rule around so far.

| Field | Detail |
|---|---|
| Also known as | V6 |
| What it is | Combines V1 (short-only) and V2 (skip small targets). |
| Where the idea came from | Fee-aware variant; short-only choice already saw later data. |
| Suggested by | Team lookback / fee-aware variants |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This hasn't worked so far. Ten-year net −$936.45; holdout −$932.08 (FAIL; Holm p = 1.0).
- **On disk now (backtests/lookback-2026):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/ten-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/five-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/fee-aware):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/benchmarks):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/results.md; also five-year/results.md, lookback-2026/results.md, fee-aware/results.md; backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md
- **Charts:** findings/active-trading/charts/
- **Related methods / re-tests:** [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested); [M-0013](M-0013-s1-short-only.md) S1 short-only (tested); [M-0014](M-0014-s1-skip-small-targets.md) S1, skip small targets (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/results.md</summary>

**results.md › Net after fees (pf = Kraken taker, MAIN) — USD**

| strategy | ten-year continuous (2017-01-01→) trades / net / end equity | 2022–2027 fresh $1,000 trades / net | 2026 fresh $1,000 trades / net | maker ten-year (sensitivity) | gross ten-year |
|---|---|---|---|---:|---:|
| V6_S1_short_only_min_move_3x | 1289 / -936.45 / 63.55 | 1378 / -935.99 | 286 / -420.01 | -936.22 | -234.78 |

**results.md › Holdout and gate (fresh $1,000 per block, pf; Holm over 8 strategies per block)**

| strategy | block | trades | net USD | t | raw p | Holm p | pf2x net | verdict | contamination |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| V6_S1_short_only_min_move_3x | block_B | 1331 | -932.08 | -12.18 | 1.0000 | 1.0000 | -936.17 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| V6_S1_short_only_min_move_3x | block_A | 1288 | -935.97 | -12.66 | 1.0000 | 1.0000 | -936.21 | FAIL | includes seen 2022-2023 |
| V6_S1_short_only_min_move_3x | pre2022_unseen | 1282 | -934.07 | -12.54 | 1.0000 | 1.0000 | -935.56 | FAIL | least-contaminated (2017-2021 not seen before) |

**results.md › Each calendar year (fresh $1,000, pf net USD / trades)**

| strategy | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V6_S1_short_only_min_move_3x | -315.13 / 159 | -382.09 / 283 | -397.83 / 189 | -443.18 / 313 | -729.81 / 646 | -597.04 / 573 | -474.88 / 231 | -670.66 / 521 | -672.28 / 587 | -420.01 / 286 |


</details>

<details><summary>Rows for this method in backtests/lookback-2026/five-year/results.md</summary>

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block B: 30% holdout, CONTAMINATED by selection (gate family)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| V6_S1_short_only_min_move_3x | 557 | 40.4% | -661.90 | -7.63 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block A: first 70%, less-contaminated in-sample block (Holm over its own 8 p-values)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| V6_S1_short_only_min_move_3x | 1364 | 39.4% | -935.84 | -12.25 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

**results.md › 2026-only slice (fresh $1,000 at 2026-01-01 through the latest day)**

| strategy / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V6_S1_short_only_min_move_3x / pf taker (MAIN) | 286 | 42.7% | 60.98 | -420.01 | 579.99 | -42.00 | -4.06 | -5.34 | 1.0000 |
| V6_S1_short_only_min_move_3x / maker 0.80% RT (SENSITIVITY only) | 287 | 44.3% | 55.99 | -227.08 | 770.08 | -28.72 | -1.85 | -2.47 | 0.9929 |
| V6_S1_short_only_min_move_3x / gross | 287 | 44.6% | 54.83 | 54.83 | 1,052.11 | -16.56 | 0.42 | 0.66 | 0.2554 |

**results.md › Per-year table (each year a fresh $1,000 book; net after Kraken taker fees = pf)**

| strategy | year | trades | win rate | pf net $ | pf end equity $ | pf max DD % | pf Sharpe | maker net $ (SENSITIVITY) | gross $ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| V6_S1_short_only_min_move_3x | 2022 | 573 | 42.6% | -597.04 | 402.96 | -62.01 | -3.74 | -293.55 | 262.43 |
| V6_S1_short_only_min_move_3x | 2023 | 234 | 31.2% | -482.17 | 515.89 | -48.41 | -5.23 | -343.68 | -160.86 |
| V6_S1_short_only_min_move_3x | 2024 | 521 | 38.4% | -670.66 | 329.34 | -67.35 | -5.59 | -460.80 | -66.60 |
| V6_S1_short_only_min_move_3x | 2025 | 587 | 39.5% | -672.28 | 327.72 | -68.54 | -4.99 | -424.98 | 97.02 |
| V6_S1_short_only_min_move_3x | 2026 (to date) | 286 | 42.7% | -420.01 | 579.99 | -42.00 | -4.06 | -227.08 | 54.83 |

**results.md › Blocks (fresh $1,000)**

| strategy / block / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V6_S1_short_only_min_move_3x / A / pf taker (MAIN) | 1364 | 39.4% | 152.32 | -935.84 | 64.16 | -93.91 | -4.29 | -12.25 | 1.0000 |
| V6_S1_short_only_min_move_3x / A / maker 0.80% RT (SENSITIVITY only) | 1651 | 40.9% | 132.98 | -810.19 | 190.81 | -83.16 | -2.21 | -6.60 | 1.0000 |
| V6_S1_short_only_min_move_3x / A / pf 2x hurdle | 705 | 37.4% | 160.24 | -936.64 | 63.36 | -93.82 | -5.37 | -16.97 | 1.0000 |
| V6_S1_short_only_min_move_3x / B contaminated / pf taker (MAIN) | 557 | 40.4% | 75.90 | -661.90 | 338.10 | -67.01 | -4.82 | -7.63 | 1.0000 |
| V6_S1_short_only_min_move_3x / B contaminated / maker 0.80% RT (SENSITIVITY only) | 563 | 41.9% | 73.02 | -415.63 | 582.22 | -45.29 | -2.21 | -3.70 | 0.9999 |
| V6_S1_short_only_min_move_3x / B contaminated / pf 2x hurdle | 543 | 37.6% | 45.72 | -896.27 | 103.73 | -89.72 | -9.26 | -16.19 | 1.0000 |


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
| V6_S1_short_only_min_move_3x, M-0018 [NOT EXECUTABLE BY the Owner] | $1,094.12 / $977.07 / $1,098.56 / $882.20 | $586.51 / $94.53 / $63.95 / $63.68 | $1,081.81 / $955.82 / $1,073.43 / $862.23 | $601.70 / $126.88 / $93.22 / $83.45 | $540.15 / $20.61 / -$32.44* / -$16.39* | $478.60 / -$85.67* / -$158.11* / -$116.24* | $355.49 / -$298.22* / -$409.45* / -$315.92* | $878.69 / $605.11 / $658.73 / $532.75 | $847.91 / $551.98 / $595.89 / $482.82 | $786.36 / $445.70 / $470.22 / $382.98 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md`.

- What-if $1,000 (1y/2.5y/5y/10y): rule $586.51/$94.53/$63.95/$63.68; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 [NOT EXECUTABLE BY the Owner]

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0018.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. NOT EXECUTABLE BY the Owner (short side).

Rule: REGIME-RULE view 1; each trade gets its own coin's label on its entry day (UTC). Train and holdout pooled (ten-year file). Source: `backtests/lookback-2026/ten-year/outputs/V6_S1_short_only_min_move_3x_pf_trades.csv` (locked, read only). The same per-trade figures were first published in `findings/market-regimes/tables/by_regime.csv` (Dec 5); win rate here is after the Kraken cost row.

| book | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| V6_S1_short_only_min_move_3x | Rising | 659 | -0.35% | -1.99% | 39.0% |  |
| V6_S1_short_only_min_move_3x | Sideways | 162 | -0.59% | -2.24% | 35.8% |  |
| V6_S1_short_only_min_move_3x | Falling | 315 | -0.41% | -2.05% | 36.5% |  |
| V6_S1_short_only_min_move_3x | Unlabeled | 153 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path) |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/benchmarks/PLAN-2026-12-04-1230-BH-FEE-V4.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/fee-aware/PLAN-2026-12-04-1205-fee-aware.md` | mentions 3 line(s): L9, L24, L32; e.g. “- any short-only choice (V1, V6) is HOLDOUT-INFORMED; its holdout result is NOT clean evidence;” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/five-year/AMENDMENT-2026-12-04-1200-FIVE-YEAR-WINDOW.md` | mentions 1 line(s): L18; e.g. “S1 combined (registered trend_momentum v1 long+short); S2 J1K1 long with the lookback 2xATR14 stop; fee-aware ” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/AMENDMENT-2026-12-04-1332-TEN-YEAR-STRATEGIES-BH.md` | mentions 3 line(s): L1, L8, L16; e.g. “# Amendment 5: ten-year window for S1, S2, V1–V6 and buy-and-hold. Hindsight lookback, NOT a gate pass.” |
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
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/fee-aware/results.md` | listed in the catalog (results_path); mentions 2 line(s): L6, L21; e.g. “- **DISCLOSURE:** Motivation (S1 short-side gross +$476, t 2.36) was seen on the full window including the hol” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fee-aware/run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fetch_data.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/DATA-SOURCES.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/coin-first-dates.csv` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/fetch5.out` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/make_report5.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/five-year/results.md` | listed in the catalog (results_path) |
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
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/five-year/charts/V6_S1_short_only_min_move_3x.png` |  |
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
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/V6_S1_short_only_min_move_3x.png` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/make_report10.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/ten-year/outputs/` | 62 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.md` | listed in the catalog (results_path); mentions 2 line(s): L6, L52; e.g. “**Disclosure.** S1, S2 and V1-V6 were chosen after seeing 2025-12..2026-12 and were run on 2022-01-01..2026-12” |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/run10.py` |  |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/V6_S1_short_only_min_move_3x.png` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/benchmarks/outputs/` | 28 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/state/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/ten-year/charts/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/terms/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 2 line(s): L44, L46; e.g. “/ V6 short-only + skip small targets (M-0018) [NOT EXECUTABLE BY the Owner] / $586.51 / $501.81 / $94.53 / $634.90 /” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 9 line(s): L74, L554, L644, L650, L662, L1111 (+3 more); e.g. “Among active trading rules, none made money over the ten years after fees. Least bad: the biweekly version of ” |

Trail size: 75 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Chart ×3; FINDINGS.md section ×1; Idea / reference note ×3; PREREG / plan ×3; PREREG-LOG row ×5; PREREG-LOG: amendment ×3; Results ×10; Study file ×30; Study folder (grouped) ×14.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
