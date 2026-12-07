# M-0011 Trend-and-momentum, long and short

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Active trading rules** · Status: **tested**

## CFO's note

This is an active trading rule that tries to ride short-term trends and can bet on prices going up or down. The idea is that once a move is underway, it may continue long enough to profit. In our ten-year test it lost almost the entire $1,000 after fees (about −$990 on 1,414 trades), and the later check period was about the same. In 2026 it also lost nearly the whole stake after fees, but was ahead by about $248 when fees were turned off. Buy-and-hold made much more over the same long window, so this hasn't worked so far once costs are counted.

| Field | Detail |
|---|---|
| Also known as | S1; Trend momentum (lookback family) |
| What it is | A trend-and-momentum trading rule that can go long or short, tested over the ten-year window with Kraken costs. |
| Where the idea came from | Team active-trading rule; related paper-fleet book is trend_momentum. |
| Suggested by | Team (strategies/trend-following-vol-targeting.md); later ten-year lookback |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md; paper book: backtests/paper-fleet/preregistration/trend_momentum.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This hasn't worked so far after fees. Ten-year net −$990.06 on 1,414 trades (almost wiped the $1,000). Holdout net −$988.87 (FAIL; Holm p = 1.0). In 2026 it was −$985.51 after fees, but +$248.42 with fees turned off. Buy-and-hold beat this by a wide margin over the same long window. Note: dashboard/what-works.md still lists an earlier Dec 3 paper-fleet sample of 7 trades as 'not enough data'; the later ten-year book is the finished test.
- **On disk now (backtests/lookback-2026):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/ten-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/five-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/fee-aware):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/benchmarks):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/results.md; also five-year/results.md, lookback-2026/results.md, fee-aware/results.md; backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md
- **Charts:** findings/active-trading/charts/
- **Related methods / re-tests:** [M-0013](M-0013-s1-short-only.md) S1 short-only (tested); [M-0014](M-0014-s1-skip-small-targets.md) S1, skip small targets (tested); [M-0015](M-0015-s1-wider-target-longer-hold.md) S1, wider target, longer hold (tested); [M-0016](M-0016-s1-fee-cap.md) S1, fee cap (tested); [M-0018](M-0018-short-only-plus-skip-small-targets.md) Short-only plus skip small targets (tested); [M-0082](M-0082-four-mood-regime-switching.md) Four-mood regime switching (tested); [M-0078](M-0078-shorts-allowed.md) Shorts allowed (existing rules with shorts) (tested); [M-0042](M-0042-pulse-as-a-skip-filter-on-s1.md) Pulse as a skip filter on S1 (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0011-T1:** changes more than timing — not a pure timing variant: Entry/exit channel lengths 20/10 not 48; 2N stop; 0.1% per fill
- **M-0011-T2:** changes more than timing — not a pure timing variant: Channel lengths 55/20
- **M-0011-T3:** changes more than timing — not a pure timing variant: Long only; channel 20/10; stop 2 ATR (B1#37) or none (B1#38)
- **M-0011-T4:** changes more than timing — not a pure timing variant: Channel 20/10; 2 ATR stop checked at close; fill at close, not next open
- **M-0011-T5:** changes more than timing — not a pure timing variant: Channel 20/10; fill at close
- **M-0011-T6:** changes more than timing — not a pure timing variant: EMA200 and RSI band filters; funding gate on shorts; 3x leverage
- **M-0011-T7:** changes more than timing — not a pure timing variant: Channel 20; stop 1.5 ATR; target 2R; 1% risk; 10x cap
- **M-0011-T8:** changes more than timing — not a pure timing variant: Nine lookbacks averaged; volatility sizing; long only

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/results.md</summary>

**results.md › Net after fees (pf = Kraken taker, MAIN) — USD**

| strategy | ten-year continuous (2017-01-01→) trades / net / end equity | 2022–2027 fresh $1,000 trades / net | 2026 fresh $1,000 trades / net | maker ten-year (sensitivity) | gross ten-year |
|---|---|---|---|---:|---:|
| S1_combined | 1414 / -990.06 / 9.94 | 1288 / -990.06 | 917 / -985.51 | -989.19 | 31,913.85 |

**results.md › Holdout and gate (fresh $1,000 per block, pf; Holm over 8 strategies per block)**

| strategy | block | trades | net USD | t | raw p | Holm p | pf2x net | verdict | contamination |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| S1_combined | block_B | 1052 | -988.87 | -22.58 | 1.0000 | 1.0000 | -990.10 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| S1_combined | block_A | 1414 | -990.06 | -18.24 | 1.0000 | 1.0000 | -990.32 | FAIL | includes seen 2022-2023 |
| S1_combined | pre2022_unseen | 1393 | -985.98 | -17.47 | 1.0000 | 1.0000 | -989.14 | FAIL | least-contaminated (2017-2021 not seen before) |

**results.md › Each calendar year (fresh $1,000, pf net USD / trades)**

| strategy | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1_combined | -897.07 / 849 | -928.45 / 990 | -974.65 / 967 | -971.05 / 1032 | -966.32 / 1421 | -980.23 / 1239 | -984.10 / 889 | -980.37 / 991 | -979.54 / 1157 | -985.51 / 917 |


</details>

<details><summary>Rows for this method in backtests/lookback-2026/five-year/results.md</summary>

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block B: 30% holdout, CONTAMINATED by selection (gate family)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| S1_combined | 1044 | 34.4% | -987.75 | -21.71 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block A: first 70%, less-contaminated in-sample block (Holm over its own 8 p-values)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| S1_combined | 1280 | 38.1% | -988.89 | -19.00 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

**results.md › 2026-only slice (fresh $1,000 at 2026-01-01 through the latest day)**

| strategy / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1_combined / pf taker (MAIN) | 917 | 34.4% | 188.16 | -985.51 | 14.49 | -98.56 | -15.28 | -22.28 | 1.0000 |
| S1_combined / maker 0.80% RT (SENSITIVITY only) | 1775 | 42.1% | 234.40 | -954.64 | 45.36 | -95.74 | -9.71 | -12.69 | 1.0000 |
| S1_combined / gross | 2107 | 42.2% | 248.42 | 248.42 | 1,245.20 | -27.50 | 0.79 | 1.18 | 0.1186 |

**results.md › Per-year table (each year a fresh $1,000 book; net after Kraken taker fees = pf)**

| strategy | year | trades | win rate | pf net $ | pf end equity $ | pf max DD % | pf Sharpe | maker net $ (SENSITIVITY) | gross $ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| S1_combined | 2022 | 1239 | 39.4% | -980.23 | 19.62 | -98.05 | -12.30 | -943.01 | -95.88 |
| S1_combined | 2023 | 890 | 32.2% | -984.03 | 15.97 | -98.40 | -15.80 | -970.53 | -81.02 |
| S1_combined | 2024 | 991 | 33.7% | -980.37 | 19.63 | -98.05 | -14.85 | -954.03 | 297.10 |
| S1_combined | 2025 | 1157 | 38.4% | -979.54 | 20.46 | -97.95 | -12.68 | -944.52 | 322.45 |
| S1_combined | 2026 (to date) | 917 | 34.4% | -985.51 | 14.49 | -98.56 | -15.28 | -954.64 | 248.42 |

**results.md › Blocks (fresh $1,000)**

| strategy / block / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1_combined / A / pf taker (MAIN) | 1280 | 38.1% | 94.94 | -988.89 | 11.11 | -98.89 | -6.49 | -19.00 | 1.0000 |
| S1_combined / A / maker 0.80% RT (SENSITIVITY only) | 2136 | 40.2% | 72.51 | -985.44 | 14.56 | -98.64 | -5.38 | -14.95 | 1.0000 |
| S1_combined / A / pf 2x hurdle | 631 | 26.9% | 17.71 | -990.28 | 9.72 | -99.03 | -6.83 | -22.86 | 1.0000 |
| S1_combined / B contaminated / pf taker (MAIN) | 1044 | 34.4% | 152.73 | -987.75 | 12.25 | -98.79 | -11.93 | -21.71 | 1.0000 |
| S1_combined / B contaminated / maker 0.80% RT (SENSITIVITY only) | 1995 | 40.1% | 212.95 | -982.48 | 17.52 | -98.29 | -8.86 | -15.46 | 1.0000 |
| S1_combined / B contaminated / pf 2x hurdle | 522 | 18.6% | 120.73 | -989.03 | 10.97 | -98.90 | -10.83 | -24.45 | 1.0000 |

**results.md › Per-coin (pf, continuous book): top 3 and bottom 3 by net $**

- S1_combined: top [('AAVE', 46, 10.084), ('SHIB', 25, 2.1597), ('NEAR', 1, -0.362)]; bottom [('SOL', 109, -91.5435), ('ETH', 143, -119.0844), ('BTC', 189, -193.7082)]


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
| S1_combined, M-0011 [NOT EXECUTABLE BY the Owner] | $1,009.30 / $1,116.87 / $989.11 / $1,279.97 | $13.93 / $11.58 / $9.88 / $9.84 | $985.08 / $1,090.00 / $965.37 / $1,249.03 | $40.59 / $42.20 / $39.53 / $42.36 | -$80.50* / -$92.14* / -$79.16* / -$112.34* | -$201.59* / -$226.47* / -$197.86* / -$267.04* | -$443.77* / -$495.14* / -$435.25* / -$576.44* | $585.49 / $646.70 / $573.67 / $738.52 | $524.94 / $579.53 / $514.32 / $661.17 | $403.85 / $445.20 / $395.62 / $506.47 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md`.

- What-if $1,000 (1y/2.5y/5y/10y): rule $13.93/$11.58/$9.88/$9.84; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 [NOT EXECUTABLE BY the Owner]

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0011.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. NOT EXECUTABLE BY the Owner (long and short).

Rule: REGIME-RULE view 1; each trade gets its own coin's label on its entry day (UTC). Train and holdout pooled (ten-year file). Source: `backtests/lookback-2026/ten-year/outputs/S1_combined_pf_trades.csv` (locked, read only). The same per-trade figures were first published in `findings/market-regimes/tables/by_regime.csv` (Dec 5); win rate here is after the Kraken cost row.

| book | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| S1_combined | Rising | 841 | +0.40% | -1.24% | 45.1% |  |
| S1_combined | Sideways | 235 | +0.24% | -1.40% | 35.7% |  |
| S1_combined | Falling | 296 | +0.32% | -1.32% | 41.6% |  |
| S1_combined | Unlabeled | 42 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 23:36 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L94` | COMMON clauses S1-S9 + family table for the eight 2026-12-04 veto/filter preregs (sha 05680bea14b4) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L107` | DATED AMENDMENT (common): COMMON amendment: S1 cost text (p90 + 2x p90 at $10k, 2x = 2 x pass/fail, 20-snapshot sample disclosure), DEX unmeasured = null/BLOCKED, S7 allo (sha c740c51fc8c1) |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); mentions 5 line(s): L17, L37, L45, L60, L63; e.g. “S1. paper-fleet `trend_momentum` v1, CEX segment (rules sha256 00454176cbb1…3749, preregistration/trend_moment” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/benchmarks/PLAN-2026-12-04-1230-BH-FEE-V4.md` | mentions 3 line(s): L13, L15, L16; e.g. “- Reported per window: net $ after the MAIN cost, equity end, max DD %, Sharpe (mean daily simple equity retur” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/fee-aware/PLAN-2026-12-04-1205-fee-aware.md` | mentions 6 line(s): L7, L18, L27, L28, L29, L30; e.g. “The motivation for this pass was seen on the full window INCLUDING the 30% holdout block: in the first lookbac” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/five-year/AMENDMENT-2026-12-04-1200-FIVE-YEAR-WINDOW.md` | mentions 4 line(s): L8, L18, L24, L25; e.g. “S1 (trend_momentum v1), S2 (J1K1 + 2xATR stop overlay) and the six fee-aware variants were CHOSEN after seeing” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/AMENDMENT-2026-12-04-1332-TEN-YEAR-STRATEGIES-BH.md` | mentions 6 line(s): L1, L8, L16, L18, L21, L24; e.g. “# Amendment 5: ten-year window for S1, S2, V1–V6 and buy-and-hold. Hindsight lookback, NOT a gate pass.” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | mentions 9 line(s): L22, L31, L36, L47, L63, L86 (+3 more); e.g. “/ P-veto (skip-only on S1) / SCREEN (S1 history contaminated) / same /” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L27` | 2026-12-04: Seed plan folded into the wiki pages |
| 2026-12-04 11:40 | PREREG-LOG row | `backtests/PREREG-LOG.md#L140` | LOOKBACK PLAN (descriptive, not a gate test): FULL-YEAR LOOKBACK 2026, S1 trend_momentum v1 (long/short) + S2 B07 item 3 xs-momentum J1K1 (long, lookback-only 2-ATR stop  (sha 3022c7f2b916) |
| 2026-12-04 11:41 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L141` | LOOKBACK PLAN AMENDMENT 1: run window starts 2025-12-01 (Dec 2025 shown as its own line); headline year 2026-01-01..2027-01-01 unchanged; continuous equity from Dec 1 + h (sha 4aecc922171d) |
| 2026-12-04 11:53 | PREREG-LOG row | `backtests/PREREG-LOG.md#L142` | LOOKBACK FEE-AWARE PLAN (hindsight, NOT a gate pass): 6 frozen variants (S1 short-only; S1 min-move 3x cost; S1 target/time x2; S1 fee cap 0.1% equity; S2 biweekly; short (sha 1ae3c6fcffa7) |
| 2026-12-04 11:57 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L143` | LOOKBACK AMENDMENT 2: FIVE-YEAR WINDOW 2022-01-01..latest (cap 2027-01-01); discloses S1/S2/fee-aware variants were chosen after seeing 2025-12..2026-12, which now sits i (sha 7a811e3355b6) |
| 2026-12-04 12:26 | PREREG-LOG row | `backtests/PREREG-LOG.md#L144` | LOOKBACK PLAN: B&H benchmarks (BTC, ETH, SOL, 1/3 basket no rebalance), official Kraken Pro Tier 1 fee sensitivity (maker 0.40% / taker 0.80% both legs + measured spread; (sha 39696b4a7342) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L159` | round 2 aux manifest (S1 code, spread CSV, first dates, fee meta) (sha a3e36afc1ed2) |
| 2026-12-04 13:07 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L161` | round 2 AMENDMENT 1: P-veto base series is S1 signal-level (not continuous book) (sha 7d79354bd8d6) |
| 2026-12-04 13:27 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L168` | LOOKBACK AMENDMENT 5: ten-year window for S1, S2, V1–V6 and buy-and-hold; FIXED split 2024-01-01 17:00 UTC; Holm over 8 on block B / block A / pre2022_unseen; suspension  (sha 3ea453ed1018) |
| 2026-12-04 14:17 | PREREG-LOG row | `backtests/PREREG-LOG.md#L173` | round 2 S1 SIGNAL PARITY on the five-year snapshot (signals only): 53,689 vs 53,689 signals, 0 differences, max rel ATR diff 5.1e-16; all 1,288 earlier five-year S1 execu (sha aa62b2e0de71) |
| 2026-12-04 14:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L176` | round 2 S1 SIGNAL PARITY on the TEN-YEAR snapshot (signals only): 69,831 vs 69,831, 0 differences, max rel ATR diff 5.4e-16; 1,288/1,288 earlier five-year S1 trades found (sha e43124a6ab1f) |
| 2026-12-04 21:41 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L191` | four-mood PREREG (regime-switching CALM/RANGING/NERVOUS/FREE FALL/UNKNOWN on 1h; family FM-FULL, FM-CALM, FM-RANGE, FM-NERV, S1+RF, RF-HOLD x {BTC, ETH, SOL, BASKET} + S2 (sha c1f7654e5961) |
| 2026-12-04 21:55 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L200` | whale-forward-paper AMENDMENT 1: Lead Brain HL ruling PASS WITH CONDITIONS (21:53 MST); S3 stays PAUSED until later amendment after O3 review window with no objection; S2 aut (sha 3b0121b7c7d2) |
| 2026-12-04 22:29 | PREREG-LOG row | `backtests/PREREG-LOG.md#L215` | Binance.US fee source (COST row only, no Binance/Binance.US price data): official page https://www.binance.us/fees checked 2026-12-04 22:25:55 MST (HTTP Date Sat, 05 Dec  (sha f996d59c7273) |
| 2026-12-04 22:48 | PREREG-LOG row | `backtests/PREREG-LOG.md#L221` | BINANCEUS-FEES.md updated (sole copy): added machine line BUS_BASE_TAKER_PCT: 0.02% (base-tier Advanced (Spot) taker per side, percent; official page check 2026-12-04 22: (sha f4f003b198eb) |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/DATA-SOURCES.md` | mentions 1 line(s): L8; e.g. “- S2 daily bars are UTC days (registered rule ranks Sunday 00:00 UTC); its Dec 2025 / 2026 lines therefore spl” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/LEAD-BRAIN-NOTIFY.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/benchmarks/append_benchmark_sections.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/fee-aware/results.md` | listed in the catalog (results_path); mentions 9 line(s): L6, L23, L84, L145, L206, L398 (+3 more); e.g. “- **DISCLOSURE:** Motivation (S1 short-side gross +$476, t 2.36) was seen on the full window including the hol” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fee-aware/run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fetch_data.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/DATA-SOURCES.md` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/five-year/charts/V2_S1_min_move_3x.png` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/coin-first-dates.csv` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/fetch5.out` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/make_report5.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/five-year/results.md` | listed in the catalog (results_path); mentions 17 line(s): L6, L7, L41, L61, L71, L81 (+11 more); e.g. “- **DISCLOSURE:** S1, S2 and the six fee-aware variants were chosen after seeing 2025-12 to 2026-12 data, whic” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/lookback.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/lookback_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/make_report.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/results.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/run.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/bh_results10.json` |  |
| ~2026-12-04 23:14 | Study folder (grouped) | `backtests/lookback-2026/ten-year/data/` | 55 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/run10.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/update.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/trend_momentum.md` | listed in the catalog (prereg_path) |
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
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/five-year/charts/S1_combined.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/five-year/charts/V1_S1_short_only.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/five-year/charts/V3_S1_wide_slow.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/five-year/charts/V4_S1_fee_cap_0.1pct.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/five-year/charts/V6_S1_short_only_min_move_3x.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/five-year/data/` | 56 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/fetch5.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/five-year/outputs/` | 16 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/five-year/results.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/run5.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/run5.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/outputs/` | 14 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/results.md` | listed in the catalog (results_path); mentions 5 line(s): L280, L281, L292, L304, L321; e.g. “- S1 under Kraken pass/fail costs loses most of the book in block A, so later trades are tiny (min notional $1” |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/bh10.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/build_view.py` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/S1_combined.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/V1_S1_short_only.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/V2_S1_min_move_3x.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/V4_S1_fee_cap_0.1pct.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/V6_S1_short_only_min_move_3x.png` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/make_report10.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/ten-year/outputs/` | 62 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.md` | listed in the catalog (results_path); mentions 1 line(s): L6; e.g. “**Disclosure.** S1, S2 and V1-V6 were chosen after seeing 2025-12..2026-12 and were run on 2022-01-01..2026-12” |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/run10.py` |  |
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.md` | mentions 3 line(s): L29, L31, L70; e.g. “- P-veto [SCREEN (RESEARCH-ONLY; mechanics-checked, effect untested; feeds no S1 decision)] FILTER FAIL (signa” |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/S1_combined.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/V1_S1_short_only.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/V2_S1_min_move_3x.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/V4_S1_fee_cap_0.1pct.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/V6_S1_short_only_min_move_3x.png` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/benchmarks/outputs/` | 28 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/state/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/ten-year/charts/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Chart | `backtests/lookback-2026/ten-year/charts/V3_S1_wide_slow.png` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/terms/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Chart | `findings/active-trading/charts/V3_S1_wide_slow.png` |  |
| 2026-12-04 23:56 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L97` | 2026-12-04 23:56 MST — the Owner approves a shorting, futures and betting research track (t293u) |
| 2026-12-05 11:18 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L245` | four-mood AMENDMENT 4 (answers Overseer 3 review aaa80965, all 11 items by number; plus Lead Brain correction 11:14 MST: team-limit book scored, "source as written, not team  (sha d1e2e546dc91) |
| 2026-12-05 11:39 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L248` | four-mood CODE LOCK v3 (Amendment 4: 2% daily stop, 0.5% risk sizing, RANGING R:R >= 1.5 at fill, RF-HOLD NON-COMPLIANT p = 1, S1+RF sides, holdout t>3, DSR 25 + cumulati (sha 27cb20c9661a) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| 2026-12-05 13:12 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L128` | 2026-12-05 13:12 MST — WEEKLY-DOW and GROSS-SIX requested (the Owner, via Brain Architect) [logged 13:37] |
| 2026-12-05 13:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L267` | gross-six PREREG (GROSS-SIX vs CONTROLS, descriptive comparison: S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM BASKET + six SP2 fewer-trade twins vs C3, M1, M2, be (sha 08e2ba0e8d80) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 15:04 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L306` | pulse-taker-flow PREREG v2 (S1 veto baseline m=12, S2 majors clockwork/Hawkes descriptive, S3 fading m=4; Kraken taker flow BTC/ETH 14-day window; BACKTEST ONLY; veto/fla (sha b4bfa571ab3b) |
| 2026-12-06 15:27 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L327` | pulse-taker-flow CODE LOCK (S1 veto baseline + S3 Leg A runner code/taker_flow.py and helpers, run.sh; mode 444; guard, Kraken-primary cost and 2x, Holm, shuffled timing, (sha 82ea37274f4e) |
| 2026-12-06 16:39 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L360` | pulse-taker-flow RUN COMPLETE (one train 16:33, ONE holdout 16:34 MST; 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY; verdict: INSUFFICIENT SAMPLE for 7 of 12 S1 cells and both (sha 16a6426b9e29) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 7 line(s): L1, L37, L39, L40, L41, L42 (+1 more); e.g. “# What if I had started: S1 and S2 trading rules (M-0011 to M-0018; M-0011, M-0013, M-0015, M-0018: NOT EXECUT” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 3 line(s): L316, L473, L477; e.g. “### Trend momentum” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (research_path) |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 40 line(s): L74, L109, L117, L118, L130, L153 (+34 more); e.g. “Among active trading rules, none made money over the ten years after fees. Least bad: the biweekly version of ” |

Trail size: 114 items. FINDINGS.md conclusion IDs mentioning this method: C-02, C-04.

By type: Amendment / addendum ×3; Chart ×18; Dashboard row ×1; Decision (Lead Brain / the Owner ruling) ×3; FINDINGS.md section ×1; Idea / reference note ×5; PREREG / plan ×4; PREREG-LOG row ×8; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×4; PREREG-LOG: amendment ×8; PREREG-LOG: run complete ×1; Results ×11; SOURCES.md line ×1; Study file ×31; Study folder (grouped) ×14.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
