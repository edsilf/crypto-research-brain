# M-0012 Cross-section momentum, weekly

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Active trading rules** · Status: **tested**

## CFO's note

Each week this rule ranks coins by recent strength and trades the leaders, rather than buying on a calendar. The idea is that recent winners may keep leading for a while. In our ten-year test, after fees, $1,000 shrank to about $683 (a loss of about $318) on 768 trades, and the later check period also lost money (about −$232). It lost less than the busier trend-and-momentum rule because it trades less often, but it still hasn't worked so far after fees. There were almost no trades before late 2021, so most of the record is from later years.

| Field | Detail |
|---|---|
| Also known as | S2 |
| What it is | Weekly cross-section momentum trading rule (not a calendar buy). |
| Where the idea came from | Team active-trading rule. |
| Suggested by | Team lookback |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This hasn't worked so far after fees, though it lost less than S1 because it trades less often. Ten-year: $1,000 became $683.43 (net −$318.47) on 768 trades. Holdout net −$231.94 (FAIL; Holm p = 1.0). Almost no trades before late 2021. Official gates failed (Holm p = 1.0).
- **On disk now (backtests/lookback-2026):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/ten-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/five-year):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/fee-aware):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/benchmarks):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/results.md; also five-year/results.md, lookback-2026/results.md, fee-aware/results.md; backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md
- **Charts:** findings/active-trading/charts/
- **Related methods / re-tests:** [M-0017](M-0017-s2-ranked-every-other-sunday.md) S2, ranked every other Sunday (tested); [M-0095](M-0095-cross-sectional-momentum.md) Cross-sectional momentum (Batch 07, long only) (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0012-T1:** changes more than timing — not a pure timing variant: Formation 3 weeks, quintiles long-short, universe 1,707 coins (market cap > $1 million)
- **M-0012-T2:** changes more than timing — not a pure timing variant: Same as T1 with 2 weeks (3.3% per week)
- **M-0012-T3:** changes more than timing — not a pure timing variant: Same with 4 weeks (2.5% per week)
- **M-0012-T4:** changes more than timing — not a pure timing variant: Top 30 by cap, long/short H winners/losers (H 5, 10, 15)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/results.md</summary>

**results.md › Net after fees (pf = Kraken taker, MAIN) — USD**

| strategy | ten-year continuous (2017-01-01→) trades / net / end equity | 2022–2027 fresh $1,000 trades / net | 2026 fresh $1,000 trades / net | maker ten-year (sensitivity) | gross ten-year |
|---|---|---|---|---:|---:|
| S2_J1K1_stop2ATR | 768 / -318.47 / 683.43 | 763 / -326.49 | 148 / -139.91 | -116.84 | 161.35 |

**results.md › Holdout and gate (fresh $1,000 per block, pf; Holm over 8 strategies per block)**

| strategy | block | trades | net USD | t | raw p | Holm p | pf2x net | verdict | contamination |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| S2_J1K1_stop2ATR | block_B | 469 | -231.94 | -1.57 | 0.9415 | 1.0000 | -445.50 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| S2_J1K1_stop2ATR | block_A | 296 | -93.90 | -0.72 | 0.7632 | 1.0000 | -264.69 | FAIL | includes seen 2022-2023 |
| S2_J1K1_stop2ATR | pre2022_unseen | 4 | 0.76 | 0.15 | 0.4448 | 1.0000 | -1.13 | FAIL (insufficient sample: n < 100) | least-contaminated (2017-2021 not seen before) |

**results.md › Each calendar year (fresh $1,000, pf net USD / trades)**

| strategy | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S2_J1K1_stop2ATR | 0.00 / 0 | 0.00 / 0 | 0.00 / 0 | 0.00 / 0 | 0.76 / 4 | -155.17 / 131 | 43.31 / 157 | -5.67 / 157 | -115.36 / 156 | -139.91 / 148 |

**results.md › Each calendar year (fresh $1,000, pf net USD / trades)**

- S2_J1K1_stop2ATR: 517 rank dates, 257 with too few eligible coins; first picks 2021-12-12 (UTC).


</details>

<details><summary>Rows for this method in backtests/lookback-2026/five-year/results.md</summary>

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block B: 30% holdout, CONTAMINATED by selection (gate family)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| S2_J1K1_stop2ATR | 235 | 32.8% | -168.52 | -1.94 | 0.973124 | 1.0 | True | False | False | False | False | FAIL |

**results.md › Gate check (pf row, fresh $1,000 per block; mechanical) › Block A: first 70%, less-contaminated in-sample block (Holm over its own 8 p-values)**

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| S2_J1K1_stop2ATR | 513 | 33.9% | -244.64 | -1.39 | 0.917767 | 1.0 | True | False | False | False | False | FAIL |

**results.md › 2026-only slice (fresh $1,000 at 2026-01-01 through the latest day)**

| strategy / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S2_J1K1_stop2ATR / pf taker (MAIN) | 148 | 29.1% | -37.39 | -139.91 | 862.49 | -19.36 | -1.37 | -1.91 | 0.9711 |
| S2_J1K1_stop2ATR / maker 0.80% RT (SENSITIVITY only) | 148 | 32.4% | -36.92 | -91.15 | 911.73 | -16.13 | -0.84 | -1.17 | 0.8790 |
| S2_J1K1_stop2ATR / gross | 148 | 36.5% | -36.40 | -36.40 | 967.04 | -12.57 | -0.27 | -0.40 | 0.6543 |

**results.md › Per-year table (each year a fresh $1,000 book; net after Kraken taker fees = pf)**

| strategy | year | trades | win rate | pf net $ | pf end equity $ | pf max DD % | pf Sharpe | maker net $ (SENSITIVITY) | gross $ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| S2_J1K1_stop2ATR | 2022 | 124 | 30.6% | -196.64 | 807.35 | -19.71 | -2.15 | -123.49 | -41.42 |
| S2_J1K1_stop2ATR | 2023 | 152 | 36.8% | 28.15 | 1,028.73 | -13.07 | 0.29 | 93.16 | 166.03 |
| S2_J1K1_stop2ATR | 2024 | 157 | 36.3% | -5.67 | 986.62 | -19.92 | -0.05 | 45.47 | 101.89 |
| S2_J1K1_stop2ATR | 2025 | 156 | 32.1% | -115.36 | 878.95 | -13.68 | -1.08 | -70.42 | -20.08 |
| S2_J1K1_stop2ATR | 2026 (to date) | 148 | 29.1% | -139.91 | 862.49 | -19.36 | -1.37 | -91.15 | -36.40 |

**results.md › Blocks (fresh $1,000)**

| strategy / block / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S2_J1K1_stop2ATR / A / pf taker (MAIN) | 513 | 33.9% | 132.45 | -244.64 | 770.10 | -31.53 | -0.61 | -1.39 | 0.9178 |
| S2_J1K1_stop2ATR / A / maker 0.80% RT (SENSITIVITY only) | 513 | 35.7% | 156.42 | -58.06 | 961.08 | -17.70 | -0.05 | -0.15 | 0.5608 |
| S2_J1K1_stop2ATR / A / pf 2x hurdle | 506 | 29.8% | 92.23 | -519.68 | 488.91 | -53.48 | -1.65 | -3.68 | 0.9999 |
| S2_J1K1_stop2ATR / B contaminated / pf taker (MAIN) | 235 | 32.8% | -6.36 | -168.52 | 833.79 | -27.45 | -1.01 | -1.94 | 0.9731 |
| S2_J1K1_stop2ATR / B contaminated / maker 0.80% RT (SENSITIVITY only) | 235 | 35.3% | -7.76 | -94.75 | 908.12 | -22.60 | -0.51 | -0.99 | 0.8378 |
| S2_J1K1_stop2ATR / B contaminated / pf 2x hurdle | 235 | 30.2% | -3.51 | -302.47 | 698.93 | -36.52 | -2.00 | -3.93 | 0.9999 |

**results.md › Per-coin (pf, continuous book): top 3 and bottom 3 by net $**

- S2_J1K1_stop2ATR: top [('BCH', 49, 16.5682), ('ADA', 27, 16.473), ('NEAR', 27, 16.1716)]; bottom [('BTC', 54, -49.5226), ('LTC', 47, -64.6286), ('XRP', 39, -121.0292)]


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
| S2_J1K1_stop2ATR, M-0012 | $956.84 / $1,041.32 / $1,118.77 / $1,118.77 | $846.58 / $782.96 / $672.84 / $672.84 | $954.17 / $1,035.05 / $1,107.93 / $1,107.93 | $849.92 / $790.67 / $685.31 / $685.31 | $836.55 / $759.34 / $631.13 / $631.13 | $823.19 / $728.01 / $576.94 / $576.94 | $796.46 / $665.34 / $468.58 / $468.58 | $910.06 / $931.66 / $929.13 / $929.13 | $903.38 / $915.99 / $902.04 / $902.04 | $890.02 / $884.66 / $847.86 / $847.86 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md`.

- What-if $1,000 (1y/2.5y/5y/10y): rule $846.58/$782.96/$672.84/$672.84; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0012.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1; each trade gets its own coin's label on its entry day (UTC). Train and holdout pooled (ten-year file). Source: `backtests/lookback-2026/ten-year/outputs/S2_J1K1_stop2ATR_pf_trades.csv` (locked, read only). The same per-trade figures were first published in `findings/market-regimes/tables/by_regime.csv` (Dec 5); win rate here is after the Kraken cost row.

| book | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| S2_J1K1_stop2ATR | Rising | 269 | +0.74% | -0.91% | 35.3% |  |
| S2_J1K1_stop2ATR | Sideways | 221 | +0.60% | -1.05% | 30.3% |  |
| S2_J1K1_stop2ATR | Falling | 278 | +0.16% | -1.49% | 36.3% |  |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); mentions 2 line(s): L28, L64; e.g. “S2. B07 item 3 cross-sectional momentum J1K1 (2026-12-03-b07-xs-momentum/test_plan.md).” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/benchmarks/PLAN-2026-12-04-1230-BH-FEE-V4.md` | mentions 3 line(s): L13, L15, L16; e.g. “- Reported per window: net $ after the MAIN cost, equity end, max DD %, Sharpe (mean daily simple equity retur” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/fee-aware/PLAN-2026-12-04-1205-fee-aware.md` | mentions 4 line(s): L8, L18, L31, L33; e.g. “+$475.98 on the 2026-rebased book (t 2.36) while every net row was strongly negative, and S2 had a positive gr” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/five-year/AMENDMENT-2026-12-04-1200-FIVE-YEAR-WINDOW.md` | mentions 3 line(s): L8, L18, L24; e.g. “S1 (trend_momentum v1), S2 (J1K1 + 2xATR stop overlay) and the six fee-aware variants were CHOSEN after seeing” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/AMENDMENT-2026-12-04-1332-TEN-YEAR-STRATEGIES-BH.md` | mentions 5 line(s): L1, L8, L16, L21, L24; e.g. “# Amendment 5: ten-year window for S1, S2, V1–V6 and buy-and-hold. Hindsight lookback, NOT a gate pass.” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | mentions 1 line(s): L123; e.g. “/ lookback-2026 / five-year / fee-aware / B&H / DCA / whole 2022-01-01..2026-12-03, same 27 coins; S1/S2 resul” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L27` | 2026-12-04: Seed plan folded into the wiki pages |
| 2026-12-04 11:40 | PREREG-LOG row | `backtests/PREREG-LOG.md#L140` | LOOKBACK PLAN (descriptive, not a gate test): FULL-YEAR LOOKBACK 2026, S1 trend_momentum v1 (long/short) + S2 B07 item 3 xs-momentum J1K1 (long, lookback-only 2-ATR stop  (sha 3022c7f2b916) |
| 2026-12-04 11:41 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L141` | LOOKBACK PLAN AMENDMENT 1: run window starts 2025-12-01 (Dec 2025 shown as its own line); headline year 2026-01-01..2027-01-01 unchanged; continuous equity from Dec 1 + h (sha 4aecc922171d) |
| 2026-12-04 11:53 | PREREG-LOG row | `backtests/PREREG-LOG.md#L142` | LOOKBACK FEE-AWARE PLAN (hindsight, NOT a gate pass): 6 frozen variants (S1 short-only; S1 min-move 3x cost; S1 target/time x2; S1 fee cap 0.1% equity; S2 biweekly; short (sha 1ae3c6fcffa7) |
| 2026-12-04 11:57 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L143` | LOOKBACK AMENDMENT 2: FIVE-YEAR WINDOW 2022-01-01..latest (cap 2027-01-01); discloses S1/S2/fee-aware variants were chosen after seeing 2025-12..2026-12, which now sits i (sha 7a811e3355b6) |
| 2026-12-04 12:26 | PREREG-LOG row | `backtests/PREREG-LOG.md#L144` | LOOKBACK PLAN: B&H benchmarks (BTC, ETH, SOL, 1/3 basket no rebalance), official Kraken Pro Tier 1 fee sensitivity (maker 0.40% / taker 0.80% both legs + measured spread; (sha 39696b4a7342) |
| 2026-12-04 13:27 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L168` | LOOKBACK AMENDMENT 5: ten-year window for S1, S2, V1–V6 and buy-and-hold; FIXED split 2024-01-01 17:00 UTC; Holm over 8 on block B / block A / pre2022_unseen; suspension  (sha 3ea453ed1018) |
| 2026-12-04 21:41 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L191` | four-mood PREREG (regime-switching CALM/RANGING/NERVOUS/FREE FALL/UNKNOWN on 1h; family FM-FULL, FM-CALM, FM-RANGE, FM-NERV, S1+RF, RF-HOLD x {BTC, ETH, SOL, BASKET} + S2 (sha c1f7654e5961) |
| 2026-12-04 21:55 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L200` | whale-forward-paper AMENDMENT 1: Lead Brain HL ruling PASS WITH CONDITIONS (21:53 MST); S3 stays PAUSED until later amendment after O3 review window with no objection; S2 aut (sha 3b0121b7c7d2) |
| 2026-12-04 22:29 | PREREG-LOG row | `backtests/PREREG-LOG.md#L215` | Binance.US fee source (COST row only, no Binance/Binance.US price data): official page https://www.binance.us/fees checked 2026-12-04 22:25:55 MST (HTTP Date Sat, 05 Dec  (sha f996d59c7273) |
| 2026-12-04 22:34 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L218` | whale-forward-paper AMENDMENT 2: S2 frozen selection BLOCKED (0 of 60 wallets qualified, none had >=30 BTC/ETH buy events); S2 stays PAUSED in code; S3 stays PAUSED pendi (sha ac2ad11c5186) |
| 2026-12-04 22:48 | PREREG-LOG row | `backtests/PREREG-LOG.md#L221` | BINANCEUS-FEES.md updated (sole copy): added machine line BUS_BASE_TAKER_PCT: 0.02% (base-tier Advanced (Spot) taker per side, percent; official page check 2026-12-04 22: (sha f4f003b198eb) |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/DATA-SOURCES.md` | mentions 1 line(s): L8; e.g. “- S2 daily bars are UTC days (registered rule ranks Sunday 00:00 UTC); its Dec 2025 / 2026 lines therefore spl” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/LEAD-BRAIN-NOTIFY.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/benchmarks/append_benchmark_sections.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/fee-aware/results.md` | listed in the catalog (results_path); mentions 6 line(s): L267, L399, L400, L416, L429, L439; e.g. “## V5_S2_biweekly: S2 J1K1 (2xATR stop overlay) ranked every 2nd Sunday (anchor 2025-12-07 UTC)” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fee-aware/run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/fetch_data.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/DATA-SOURCES.md` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/five-year/charts/S2_J1K1_stop2ATR.png` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/coin-first-dates.csv` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/fetch5.out` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/make_report5.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/five-year/results.md` | listed in the catalog (results_path); mentions 12 line(s): L6, L51, L101, L310, L325, L326 (+6 more); e.g. “- **DISCLOSURE:** S1, S2 and the six fee-aware variants were chosen after seeing 2025-12 to 2026-12 data, whic” |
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
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/five-year/charts/V5_S2_biweekly.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/five-year/data/` | 56 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/fetch5.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/five-year/outputs/` | 16 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/five-year/results.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/run5.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/five-year/run5.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/outputs/` | 14 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/results.md` | listed in the catalog (results_path); mentions 5 line(s): L283, L293, L294, L305, L322; e.g. “- S2's 2% daily loss stop cannot bind: entries happen only at the Sunday 00:00 UTC open, before any loss that ” |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/bh10.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/build_view.py` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/S2_J1K1_stop2ATR.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/charts/V5_S2_biweekly.png` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/make_report10.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/ten-year/outputs/` | 62 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.md` | listed in the catalog (results_path); mentions 2 line(s): L6, L67; e.g. “**Disclosure.** S1, S2 and V1-V6 were chosen after seeing 2025-12..2026-12 and were run on 2022-01-01..2026-12” |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/run10.py` |  |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/S2_J1K1_stop2ATR.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/active-trading/charts/V5_S2_biweekly.png` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/benchmarks/outputs/` | 28 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/state/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/ten-year/charts/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/terms/` | 7 files (code, logs, data, results csv, charts) |
| 2026-12-04 23:56 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L97` | 2026-12-04 23:56 MST — the Owner approves a shorting, futures and betting research track (t293u) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| 2026-12-05 13:12 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L128` | 2026-12-05 13:12 MST — WEEKLY-DOW and GROSS-SIX requested (the Owner, via Brain Architect) [logged 13:37] |
| 2026-12-05 13:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L267` | gross-six PREREG (GROSS-SIX vs CONTROLS, descriptive comparison: S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM BASKET + six SP2 fewer-trade twins vs C3, M1, M2, be (sha 08e2ba0e8d80) |
| 2026-12-05 14:03 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L297` | short-allowed clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, NOT EXECUTABLE BY the Owner, research only; all review conditions accepted as binding (OKX proxy  (sha eed0a9f8482a) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 15:04 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L306` | pulse-taker-flow PREREG v2 (S1 veto baseline m=12, S2 majors clockwork/Hawkes descriptive, S3 fading m=4; Kraken taker flow BTC/ETH 14-day window; BACKTEST ONLY; veto/fla (sha b4bfa571ab3b) |
| 2026-12-06 16:39 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L360` | pulse-taker-flow RUN COMPLETE (one train 16:33, ONE holdout 16:34 MST; 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY; verdict: INSUFFICIENT SAMPLE for 7 of 12 S1 cells and both (sha 16a6426b9e29) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 5 line(s): L1, L22, L38, L43, L46; e.g. “# What if I had started: S1 and S2 trading rules (M-0011 to M-0018; M-0011, M-0013, M-0015, M-0018: NOT EXECUT” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 34 line(s): L74, L109, L119, L120, L126, L130 (+28 more); e.g. “Among active trading rules, none made money over the ten years after fees. Least bad: the biweekly version of ” |

Trail size: 90 items. FINDINGS.md conclusion IDs mentioning this method: C-04.

By type: Amendment / addendum ×3; Chart ×6; Decision (Lead Brain / the Owner ruling) ×3; FINDINGS.md section ×1; Idea / reference note ×4; PREREG / plan ×4; PREREG-LOG row ×5; PREREG-LOG: PREREG ×3; PREREG-LOG: amendment ×5; PREREG-LOG: clearance ×1; PREREG-LOG: run complete ×1; Results ×10; Study file ×30; Study folder (grouped) ×14.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
