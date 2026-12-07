# M-0016 S1, fee cap

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Active trading rules** · Status: **tested**

## CFO's note

This is the trend-and-momentum rule with trade size capped so the fee is at most 0.1% of the account. The idea is that smaller, fee-capped trades might lose less to costs. In our ten-year test it still lost a great deal after fees (about −$840), and the later check period was essentially the same. The fee cap reduced the damage a little compared with the uncapped rule, but this hasn't worked so far either.

| Field | Detail |
|---|---|
| Also known as | V4 |
| What it is | S1 with trade size capped so the fee is at most 0.1% of the account. |
| Where the idea came from | Fee-aware variant of S1. |
| Suggested by | Team lookback / fee-aware variants |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This hasn't worked so far. Ten-year net −$840.20; holdout −$840.13 (FAIL; Holm p = 1.0).
- **On disk now (backtests/lookback-2026):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/ten-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/five-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/fee-aware):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/benchmarks):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/results.md; also five-year/results.md, lookback-2026/results.md, fee-aware/results.md; backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md
- **Charts:** findings/active-trading/charts/
- **Related methods / re-tests:** [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/results.md</summary>

**results.md › Net after fees (pf = Kraken taker, MAIN) — USD**

| strategy | ten-year continuous (2017-01-01→) trades / net / end equity | 2022–2027 fresh $1,000 trades / net | 2026 fresh $1,000 trades / net | maker ten-year (sensitivity) | gross ten-year |
|---|---|---|---|---:|---:|
| V4_S1_fee_cap_0.1pct | 2242 / -840.20 / 159.80 | 1867 / -840.78 | 1916 / -840.05 | -840.06 | 1,005.29 |

**results.md › Holdout and gate (fresh $1,000 per block, pf; Holm over 8 strategies per block)**

| strategy | block | trades | net USD | t | raw p | Holm p | pf2x net | verdict | contamination |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| V4_S1_fee_cap_0.1pct | block_B | 1876 | -840.13 | -19.29 | 1.0000 | 1.0000 | -841.61 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| V4_S1_fee_cap_0.1pct | block_A | 2242 | -840.20 | -15.17 | 1.0000 | 1.0000 | -840.12 | FAIL | includes seen 2022-2023 |
| V4_S1_fee_cap_0.1pct | pre2022_unseen | 2242 | -840.20 | -15.17 | 1.0000 | 1.0000 | -840.12 | FAIL | least-contaminated (2017-2021 not seen before) |

**results.md › Each calendar year (fresh $1,000, pf net USD / trades)**

| strategy | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V4_S1_fee_cap_0.1pct | -508.50 / 897 | -598.79 / 1145 | -757.89 / 1393 | -810.14 / 1837 | -840.33 / 1969 | -840.78 / 1867 | -841.14 / 1745 | -840.52 / 1874 | -840.63 / 1917 | -840.05 / 1916 |


</details>

<details><summary>Rows for this method in backtests/lookback-2026/five-year/results.md</summary>

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block B: 30% holdout, CONTAMINATED by selection (gate family)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| V4_S1_fee_cap_0.1pct | 1974 | 38.3% | -841.16 | -21.57 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block A: first 70%, less-contaminated in-sample block (Holm over its own 8 p-values)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| V4_S1_fee_cap_0.1pct | 1867 | 39.6% | -840.78 | -16.89 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

**results.md › 2026-only slice (fresh $1,000 at 2026-01-01 through the latest day)**

| strategy / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V4_S1_fee_cap_0.1pct / pf taker (MAIN) | 1916 | 36.2% | 43.37 | -840.05 | 159.95 | -84.01 | -15.60 | -23.84 | 1.0000 |
| V4_S1_fee_cap_0.1pct / maker 0.80% RT (SENSITIVITY only) | 2390 | 40.3% | 35.97 | -694.57 | 304.92 | -69.86 | -9.62 | -13.58 | 1.0000 |
| V4_S1_fee_cap_0.1pct / gross | 2392 | 41.4% | 36.42 | 36.42 | 1,035.21 | -11.03 | 0.34 | 0.51 | 0.3037 |

**results.md › Per-year table (each year a fresh $1,000 book; net after Kraken taker fees = pf)**

| strategy | year | trades | win rate | pf net $ | pf end equity $ | pf max DD % | pf Sharpe | maker net $ (SENSITIVITY) | gross $ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| V4_S1_fee_cap_0.1pct | 2022 | 1867 | 39.6% | -840.78 | 159.22 | -84.19 | -11.80 | -648.05 | 28.95 |
| V4_S1_fee_cap_0.1pct | 2023 | 1748 | 33.3% | -841.01 | 158.99 | -84.10 | -14.83 | -736.95 | -115.12 |
| V4_S1_fee_cap_0.1pct | 2024 | 1874 | 38.7% | -840.52 | 159.48 | -84.07 | -13.00 | -712.20 | 39.75 |
| V4_S1_fee_cap_0.1pct | 2025 | 1917 | 39.2% | -840.63 | 159.37 | -84.26 | -11.43 | -673.36 | 74.78 |
| V4_S1_fee_cap_0.1pct | 2026 (to date) | 1916 | 36.2% | -840.05 | 159.95 | -84.01 | -15.60 | -694.57 | 36.42 |

**results.md › Blocks (fresh $1,000)**

| strategy / block / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| V4_S1_fee_cap_0.1pct / A / pf taker (MAIN) | 1867 | 39.6% | 47.91 | -840.78 | 159.22 | -84.19 | -5.64 | -16.89 | 1.0000 |
| V4_S1_fee_cap_0.1pct / A / maker 0.80% RT (SENSITIVITY only) | 3446 | 39.6% | 24.22 | -840.56 | 159.44 | -84.49 | -4.92 | -14.03 | 1.0000 |
| V4_S1_fee_cap_0.1pct / A / pf 2x hurdle | 924 | 31.3% | 32.06 | -840.18 | 159.82 | -84.02 | -5.65 | -23.84 | 1.0000 |
| V4_S1_fee_cap_0.1pct / B contaminated / pf taker (MAIN) | 1974 | 38.3% | 100.00 | -841.16 | 158.84 | -84.20 | -9.93 | -21.57 | 1.0000 |
| V4_S1_fee_cap_0.1pct / B contaminated / maker 0.80% RT (SENSITIVITY only) | 3673 | 40.7% | 117.07 | -824.51 | 175.20 | -82.64 | -8.47 | -15.45 | 1.0000 |
| V4_S1_fee_cap_0.1pct / B contaminated / pf 2x hurdle | 977 | 21.7% | 78.26 | -841.24 | 158.76 | -84.12 | -9.65 | -30.02 | 1.0000 |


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
| V4_S1_fee_cap_0.1pct, M-0016 | $985.12 / $1,072.80 / $983.67 / $1,180.22 | $159.67 / $159.36 / $158.94 / $159.86 | $965.04 / $1,050.62 / $963.66 / $1,155.32 | $181.64 / $185.50 / $183.06 / $184.19 | $81.20 / $74.59 / $82.98 / $59.69 | -$19.23* / -$36.32* / -$17.09* / -$64.82* | -$220.10* / -$258.15* / -$217.25* / -$313.82* | $633.60 / $684.61 / $633.41 / $744.45 | $583.38 / $629.15 / $583.37 / $682.20 | $482.95 / $518.24 / $483.29 / $557.70 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md`.

- What-if $1,000 (1y/2.5y/5y/10y): rule $159.67/$159.36/$158.94/$159.86; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0016.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1; each trade gets its own coin's label on its entry day (UTC). Train and holdout pooled (ten-year file). Source: `backtests/lookback-2026/ten-year/outputs/V4_S1_fee_cap_0.1pct_pf_trades.csv` (locked, read only). The same per-trade figures were first published in `findings/market-regimes/tables/by_regime.csv` (Dec 5); win rate here is after the Kraken cost row.

| book | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| V4_S1_fee_cap_0.1pct | Rising | 968 | +0.34% | -1.30% | 45.9% |  |
| V4_S1_fee_cap_0.1pct | Sideways | 320 | +0.17% | -1.47% | 40.6% |  |
| V4_S1_fee_cap_0.1pct | Falling | 842 | +0.24% | -1.40% | 42.2% |  |
| V4_S1_fee_cap_0.1pct | Unlabeled | 112 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path) |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/benchmarks/PLAN-2026-12-04-1230-BH-FEE-V4.md` | mentions 4 line(s): L1, L5, L18, L19; e.g. “# Plan: buy-and-hold benchmarks, official-fee sensitivity, and V4 diagnosis” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/dca/PLAN-2026-12-04-1232-DCA.md` | mentions 1 line(s): L4; e.g. “Source: The Owner via Lead Brain (agent-relayed). Builds on B&H plan benchmarks/PLAN-2026-12-04-1230-BH-FEE-V4.md (sha 3” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/fee-aware/PLAN-2026-12-04-1205-fee-aware.md` | mentions 2 line(s): L24, L30; e.g. “Any cost-keyed filter or cap below (V2, V4, V6) always reads the per-coin `pf` RT cost (not the row's), so eve” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/five-year/AMENDMENT-2026-12-04-1200-FIVE-YEAR-WINDOW.md` | mentions 1 line(s): L18; e.g. “S1 combined (registered trend_momentum v1 long+short); S2 J1K1 long with the lookback 2xATR14 stop; fee-aware ” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/AMENDMENT-2026-12-04-1332-TEN-YEAR-STRATEGIES-BH.md` | mentions 1 line(s): L4; e.g. “Builds on, does not edit: PLAN-2026-12-04-1140-lookback.md (3022c7f2…4c9), AMENDMENT-2026-12-04-1145-WINDOW-DE” |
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
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/fee-aware/results.md` | listed in the catalog (results_path); mentions 4 line(s): L389, L441, L443, L444; e.g. “<!-- BEGIN BH-FEE-V4 -->” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fee-aware/run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fetch_data.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/DATA-SOURCES.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/coin-first-dates.csv` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/fetch5.out` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/make_report5.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/five-year/results.md` | listed in the catalog (results_path); mentions 5 line(s): L313, L385, L387, L391, L392; e.g. “<!-- BEGIN BH-FEE-V4 -->” |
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
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/five-year/charts/V4_S1_fee_cap_0.1pct.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/five-year/data/` | 56 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/fetch5.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/five-year/outputs/` | 16 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/five-year/results.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/run5.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/run5.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/outputs/` | 14 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/results.md` | listed in the catalog (results_path); mentions 3 line(s): L285, L329, L330; e.g. “<!-- BEGIN BH-FEE-V4 -->” |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/bh10.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/build_view.py` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/V4_S1_fee_cap_0.1pct.png` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/make_report10.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/ten-year/outputs/` | 62 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/run10.py` |  |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/V4_S1_fee_cap_0.1pct.png` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/benchmarks/outputs/` | 28 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/state/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/ten-year/charts/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/terms/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 2 line(s): L42, L46; e.g. “/ V4 S1 fee cap (M-0016) / $159.67 / $501.81 / $159.36 / $634.90 / $158.94 / $933.32 / $159.86 / $59,554.13 / ” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 6 line(s): L74, L552, L650, L662, L1185, L1186; e.g. “Among active trading rules, none made money over the ten years after fees. Least bad: the biweekly version of ” |

Trail size: 76 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Chart ×3; FINDINGS.md section ×1; Idea / reference note ×3; PREREG / plan ×4; PREREG-LOG row ×5; PREREG-LOG: amendment ×3; Results ×10; Study file ×30; Study folder (grouped) ×14.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
