# M-0036 61.8% retracement bounce, daily

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Fibonacci levels** · Status: **tested**

## CFO's note

This is the same 61.8% pullback-bounce rule, but on daily bars. The idea is the same: that a pullback to the golden-ratio level may be a place price turns back up. In our test it lost money after fees on both stretches (about −$123 on 146 trades earlier and about −$114 on 159 trades later). The official checks failed. This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | F-1d |
| What it is | Same 61.8% bounce rule on daily bars. |
| Where the idea came from | Common Fibonacci retracement rule; INFO-ONLY holdout. |
| Suggested by | Team Round 2 design |
| Pre-registered / locked | Round 2 prereg 2026-12-04 |
| Run dates | Round 2 finished 9:42 PM MST, Dec 4, 2026 |
| PREREG file(s) | backtests/round2-2026-12/PREREG-round2-2026-12-04.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** underpowered (FINDINGS label)
- **In plain words:** This hasn't worked so far. Train: −$123.07 on 146 trades. Holdout: −$113.74 on 159 trades. Descriptive full span (A+B, not a pass): −$236.81. Gates failed.
- **On disk now (backtests/round2-2026-12):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/round2-2026-12/results.md; backtests/round2-2026-12/WHAT-IF-1-5-10.md
- **Charts:** findings/fibonacci/charts/equity-train.png; equity-holdout.png
- **Related methods / re-tests:** [M-0035](M-0035-61-8-retracement-bounce-4-hour.md) 61.8% retracement bounce, 4-hour (tested); [M-0037](M-0037-61-8-retracement-bounce-weekly.md) 61.8% retracement bounce, weekly (tested); [M-0038](M-0038-fibonacci-kraken-alt-swings.md) Fibonacci Kraken alt swings (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0036-T1:** changes more than timing — not a pure timing variant: Level 0.382; 50-day average condition
- **M-0036-T2:** changes more than timing — not a pure timing variant: SMC rule
- **M-0036-T3:** changes more than timing — not a pure timing variant: Stop 78.6%; 8 trades since 2016

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/round2-2026-12/results.md</summary>

**results.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-1d | INFORMATION-ONLY | UNDERPOWERED-BY-COUNT | 146 | 0.3219 | -123.07 | -12.307 | -20.394 | -0.02054 (-0.392) | -0.928 (67) | 0.454545 | 0.880120 | 0.852148 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.001662 | FAIL |

**results.md › Block A (train)**

- F-1d [INFORMATION-ONLY; UNDERPOWERED-BY-COUNT] FAIL: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 146, mean net/trade on equity -0.000837, cluster t -0.928 (67 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 36, mean -0.002495, t -2.406 (26 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- F-1d: AAVE n 7 win 0.4286 net $7.14; ADA n 3 win 0.3333 net $-9.18; APT n 2 win 0.0000 net $-6.91; ATOM n 6 win 0.1667 net $-12.53; AVAX n 6 win 0.1667 net $-23.37; BCH n 16 win 0.4375 net $26.78; BTC n 15 win 0.1333 net $-52.69; DOGE n 4 win 0.2500 net $-5.14; DOT n 2 win 0.0000 net $-11.13; ETC n 14 win 0.3571 net $-11.72; ETH n 16 win 0.3125 net $-14.80; FIL n 4 win 0.5000 net $-6.52; HBAR n 4 win 0.2500 net $-2.38; LINK n 9 win 0.4444 net $9.86; LTC n 13 win 0.2308 net $-21.98; NEAR n 2 win 1.0000 net $13.55; SHIB n 4 win 0.2500 net $2.53; SOL n 1 win 1.0000 net $0.01; UNI n 4 win 0.5000 net $-3.19; XLM n 11 win 0.4545 net $11.90; XRP n 3 win 0.0000 net $-13.28

**results.md › Block B (holdout, INFORMATION-ONLY)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-1d | INFORMATION-ONLY (Block B fully seen) | UNDERPOWERED-BY-COUNT | 159 | 0.3333 | -113.74 | -11.374 | -21.706 | -0.02322 (-0.444) | -0.682 (52) | 0.301698 | 0.158841 | 0.122877 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.001615 | FAIL |

**results.md › Block B (holdout, INFORMATION-ONLY)**

- F-1d [INFORMATION-ONLY (Block B fully seen); UNDERPOWERED-BY-COUNT] info-only: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 159, mean net/trade on equity -0.000680, cluster t -0.682 (52 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 25, mean -0.001410, t -0.803 (17 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block B fully seen
- F-1d: AAVE n 5 win 0.6000 net $16.00; ADA n 6 win 0.6667 net $17.71; APT n 3 win 0.3333 net $2.61; ATOM n 4 win 0.5000 net $-4.36; AVAX n 5 win 0.2000 net $-12.27; BCH n 6 win 0.1667 net $-25.16; BONK n 6 win 0.0000 net $-26.10; BTC n 6 win 0.1667 net $-19.38; DOGE n 5 win 0.4000 net $3.88; DOT n 7 win 0.4286 net $4.90; ETC n 8 win 0.3750 net $-11.03; ETH n 4 win 0.5000 net $-9.32; FIL n 7 win 0.2857 net $-9.53; HBAR n 6 win 0.0000 net $-24.22; LINK n 5 win 0.4000 net $-7.63; LTC n 4 win 0.2500 net $-3.48; NEAR n 11 win 0.2727 net $-4.55; PEPE n 6 win 0.5000 net $11.62; POL n 5 win 0.2000 net $-3.76; SHIB n 7 win 0.4286 net $-8.62; SOL n 11 win 0.1818 net $-23.98; SUI n 7 win 0.4286 net $-8.61; TRUMP n 4 win 0.0000 net $-18.02; UNI n 5 win 0.6000 net $30.84; WIF n 2 win 0.0000 net $-8.01; XLM n 5 win 0.4000 net $-1.86; XRP n 9 win 0.5556 net $28.56

**results.md › Slices (Block A + Block B trades, by entry fill time; descriptive, no p-values)**

| variant | full ten years n / win / net $ | 2022-2027 n / win / net $ | 2026 n / win / net $ |
|---|---|---|---|
| F-1d | 305 / 0.3279 / -236.81 | 225 / 0.3200 / -221.75 | 62 / 0.3387 / -16.90 |


</details>

<details><summary>Rows for this method in backtests/round2-2026-12/results-train-report.md</summary>

**results-train-report.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-1d | INFORMATION-ONLY | UNDERPOWERED-BY-COUNT | 146 | 0.3219 | -123.07 | -12.307 | -20.394 | -0.02054 (-0.392) | -0.928 (67) | 0.454545 | 0.880120 | 0.852148 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.001662 | FAIL |

**results-train-report.md › Block A (train)**

- F-1d [INFORMATION-ONLY; UNDERPOWERED-BY-COUNT] FAIL: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 146, mean net/trade on equity -0.000837, cluster t -0.928 (67 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 36, mean -0.002495, t -2.406 (26 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- F-1d: AAVE n 7 win 0.4286 net $7.14; ADA n 3 win 0.3333 net $-9.18; APT n 2 win 0.0000 net $-6.91; ATOM n 6 win 0.1667 net $-12.53; AVAX n 6 win 0.1667 net $-23.37; BCH n 16 win 0.4375 net $26.78; BTC n 15 win 0.1333 net $-52.69; DOGE n 4 win 0.2500 net $-5.14; DOT n 2 win 0.0000 net $-11.13; ETC n 14 win 0.3571 net $-11.72; ETH n 16 win 0.3125 net $-14.80; FIL n 4 win 0.5000 net $-6.52; HBAR n 4 win 0.2500 net $-2.38; LINK n 9 win 0.4444 net $9.86; LTC n 13 win 0.2308 net $-21.98; NEAR n 2 win 1.0000 net $13.55; SHIB n 4 win 0.2500 net $2.53; SOL n 1 win 1.0000 net $0.01; UNI n 4 win 0.5000 net $-3.19; XLM n 11 win 0.4545 net $11.90; XRP n 3 win 0.0000 net $-13.28


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/round2-2026-12/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 8 methods, so its rows are keyed by strategy cell, not by method ID.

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
| F-1d, M-0036 | $1,053.15 / $1,039.45 / $979.63 / $1,019.57 | $981.51 / $908.01 / $794.81 / $778.39 | $1,051.41 / $1,036.25 / $975.13 / $1,013.70 | $983.56 / $911.50 / $799.61 / $784.69 | $974.86 / $895.51 / $777.11 / $755.34 | $966.17 / $879.51 / $754.60 / $725.98 | $948.77 / $847.53 / $709.60 / $667.26 | $1,022.71 / $983.47 / $900.87 / $916.81 | $1,018.36 / $975.47 / $889.62 / $902.13 | $1,009.66 / $959.48 / $867.12 / $872.77 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/round2-2026-12/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| F-1d | rule | $981.51 | $908.01 | $794.81 | $778.39 |
| F-1d | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| F-1d | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0036.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

The locked round-2 study kept summary JSON only (no per-trade rows; regime REPORT Dec 5). This split uses the per-trade log of the what-if backfill's re-simulation of the locked F-1d rules, unchanged, over the 10-year trailing window (2016-12-06 to 2026-12-06 16:00 MST; validated against the locked train counts, see `backtests/2026-12-06-what-if-1-5-10/results.md`). It is NOT the study's train/holdout. Source: `backtests/2026-12-06-what-if-1-5-10/outputs/trades-r2.csv`, window 10y, closed trades only (0 still open at the end left out). Rule: REGIME-RULE view 1, coin label on the fill day (UTC). Costs: Kraken-primary rule row as charged by the engine.

| rule | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| F-1d | Rising | 117 | +3.21% | +1.54% | 36.8% |  |
| F-1d | Sideways | 90 | +0.10% | -1.55% | 38.9% |  |
| F-1d | Falling | 99 | -1.98% | -3.61% | 23.2% |  |
| F-1d | Unlabeled | 2 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/ADDENDUM-2026-12-04-2150-results-md-condition-3-gaps.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-1-2026-12-04-PVETO-SIGNAL-LEVEL-BASE.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-2-2026-12-04-1320-O3-FIXES.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-3-2026-12-04-1325-TEN-YEAR-WINDOW.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-4-2026-12-04-1420-SPLIT-1700UTC-SNAPSHOT10Y.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-5-2026-12-04-2150-TWO-KEY-GUARD.md` |  |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-A-2026-12-04-signal-counts-and-power.md` | mentions 3 line(s): L16, L24, L47; e.g. “/ F-1d / 179 / 178 / 111 / 73 / 45 / UNDERPOWERED-CONFIRMED /” |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-B-2026-12-04-blockA-10y-counts-and-power.md` | mentions 2 line(s): L13, L23; e.g. “/ F-1d / 167 / 167 / 131 / 69.7 / 54.7 / UNDERPOWERED-BY-COUNT / 178 / 111 / underpowered /” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | listed in the catalog (prereg_path); mentions 3 line(s): L18, L41, L91; e.g. “/ F-4h, F-1d, F-1w / INFORMATION-ONLY / holdout result carries no weight; needs forward or paper confirmation ” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-clearance-check.md` | mentions 1 line(s): L53; e.g. “R = 1067.58 / 2556.42 = 0.41761; ceil(100/R) = 240. Checked. UNDERPOWERED-BY-COUNT: W-1d (69), W-1w (30), F-1d” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 2 line(s): L41, L101; e.g. “- **F-4h, F-1d, F-1w: contaminated at rule level.** Same family, same coins, same window, the round-1 result i” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-prereg-review.md` | mentions 2 line(s): L58, L60; e.g. “**R-3. Underpowered variants (W-1d, W-1w, F-1d, F-1w; P-1d at risk): ACCEPT; the rule is mechanical.**” |
| 2026-12-04 13:05 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L153` | round 2 MASTER pre-registration (m=9 historical, Holm gate at m=12) (sha 2041b0ebea18) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L154` | round 2 variant W (Winter phi: W-4h, W-1d, W-1w) (sha d9fe01cef9cc) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L155` | round 2 variant F (Fib 61.8%: F-4h, F-1d, F-1w) (sha bec22fc426cc) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L156` | round 2 variant P (pulse: P-4h, P-1d entries BACKTEST-ONLY, P-veto skip-only) (sha 944582cd6fd3) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L157` | round 2 variant B (B1, B3 forward-only; B2 dropped; forward-confirmation protocol) (sha 4359a4852fb0) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L158` | round 2 data snapshot manifest (54 parquet files truncated at 2026-12-03 23:59:59 UTC) (sha bc6d429ab31e) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L159` | round 2 aux manifest (S1 code, spread CSV, first dates, fee meta) (sha a3e36afc1ed2) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L160` | round 2 inventory (coins, bar counts, missing counts) (sha c862a26f4fd8) |
| 2026-12-04 13:07 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L161` | round 2 AMENDMENT 1: P-veto base series is S1 signal-level (not continuous book) (sha 7d79354bd8d6) |
| 2026-12-04 13:08 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L162` | round 2 APPENDIX A: TRAIN signal counts, power flags (<245), compute estimates (sha 9db736b737fc) |
| 2026-12-04 13:18 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L165` | round 2 AMENDMENT 2: Overseer 3 fixes D1-D5 (holdout mask >=, per-block vol deciles, P-veto RC re-run pre-spec, zero-trade p=1 and R:R epsilon 1e-9, rename UNDERPOWERED-B (sha 2349cf272495) |
| 2026-12-04 13:26 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L166` | round 2 AMENDMENT 3: TEN-YEAR standing window 2017-01-01..2027-01-01 cap, split 2024-01-01 00:00 UTC (70% = 2023-12-31 09:36 UTC rounded to nearest Monday), Block A/B, co (sha b5739a106b20) |
| 2026-12-04 14:16 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L169` | round 2 AMENDMENT 4: split 2024-01-01 17:00 UTC (10:00 MST, = DCA/lookback A5), MST-anchored window 2017-01-01 07:00 UTC..cap 2027-01-01 07:00 UTC, END_EXCL 2026-12-04 07 (sha b61b8e29536e) |
| 2026-12-04 14:17 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L170` | round 2 TEN-YEAR RE-SNAPSHOT (Amendment 4 sec 4): data-snapshot-10y/ from raw/history10y (source MANIFEST.sha256 verified, 62 files OK), suspensions removed (8 runs: XRP  (sha 4fdab7a784e4) |
| 2026-12-04 14:17 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L171` | round 2 CODE LOCK (engine, controls, stats, pipeline, variants, common_v2, synthetic, self_test, parity_s1, run_round2), all chmod 444, replacing the stubs (stubs untouch (sha 8010891c728d) |
| 2026-12-04 14:17 | PREREG-LOG row | `backtests/PREREG-LOG.md#L172` | round 2 SYNTHETIC SELF-TEST run 2 (locked code above; SYNTHETIC DATA ONLY, no real price): 78/80 PASS. FAIL x2 = W-4h planted (moderate, strong): primary-placebo p 0.0229 (sha 7ea538548ceb) |
| 2026-12-04 14:17 | PREREG-LOG row | `backtests/PREREG-LOG.md#L173` | round 2 S1 SIGNAL PARITY on the five-year snapshot (signals only): 53,689 vs 53,689 signals, 0 differences, max rel ATR diff 5.1e-16; all 1,288 earlier five-year S1 execu (sha aa62b2e0de71) |
| 2026-12-04 14:21 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L174` | round 2 AMENDMENT-4 CODE LOCK (overrides module + guarded driver + v4 runners), chmod 444: round2_v4 2f538c7c...baa0, run_round2_v4 ab1a6079...8c42, parity_s1_v4 a031ea72 (sha 144ab5e10862) |
| 2026-12-04 14:21 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L175` | round 2 APPENDIX B: ten-year Block A signal counts and power flags (threshold 240): W-4h 372/281 ok; W-1d 69/49 UNDERPOWERED-BY-COUNT; W-1w 30/20 UNDERPOWERED-BY-COUNT; F (sha 39cfa4aa841a) |
| 2026-12-04 14:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L176` | round 2 S1 SIGNAL PARITY on the TEN-YEAR snapshot (signals only): 69,831 vs 69,831, 0 differences, max rel ATR diff 5.4e-16; 1,288/1,288 earlier five-year S1 trades found (sha e43124a6ab1f) |
| 2026-12-04 14:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L177` | round 2 SYNTHETIC SELF-TEST v4 (Amendment-4 config; locked code + round2_v4 overrides; SYNTHETIC DATA ONLY): 86/86 PASS. W-4h planted moderate: n 3163, net +0.00191/trade (sha 63e5e5e0770b) |
| 2026-12-04 15:00 | PREREG-LOG row | `backtests/PREREG-LOG.md#L180` | round 2 RUN LAUNCH: run_round2_v4.py train (Block A) started 14:59:53 MST, exactly as locked (code-hashes 8010891c + code-hashes-v4 144ab5e1 re-verified, 24 round-2 log r (sha ab1a60797995) |
| 2026-12-04 15:02 | PREREG-LOG row | `backtests/PREREG-LOG.md#L181` | round 2 REPORTING ADDENDUM: code/report_round2_v4.py (descriptive stats, DSR9/DSR76, PBO-CSCV, gates via locked stats.gates, verdict text, charts, slices). Written and lo (sha 7eb9ef6ba677) |
| 2026-12-04 15:49 | PREREG-LOG row | `backtests/PREREG-LOG.md#L182` | round 2 STATE CHECK after executor-session interruption: train process PID 854293 (started 14:59:53 MST, cmd 'run_round2_v4.py train') still alive and unchanged; NOT rest (sha n/a (no new ) |
| 2026-12-04 16:39 | PREREG-LOG row | `backtests/PREREG-LOG.md#L184` | round 2 RUN CHAIN armed (orchestration only, no analysis code): run-logs/chain.sh waits for train PID 854293, requires exit_code=0 + results-train.json, runs locked repor (sha e3171952856e) |
| 2026-12-04 21:47 | PREREG-LOG row | `backtests/PREREG-LOG.md#L194` | round 2 TRAIN RESULTS LOCK (holdout in progress): chmod 444 + sha256 of results-train.json, results-train-report.json, results-train-report.md, and results-holdout.LOCK ( (sha fe345763b847) |
| 2026-12-04 21:48 | PREREG-LOG row | `backtests/PREREG-LOG.md#L195` | round 2 COMPLETION: chmod 444 + sha256 of all result files (train, train-report, holdout, final results, charts). BACKTEST ONLY: no paper, no live, no orders, no funds. (sha results-trai) |
| 2026-12-04 21:51 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L196` | round 2 AMENDMENT 5 (two-key guard): code/run_round2_v5.py locked. Future runs require two distinct CLEARED rows (Lead Brain and Overseer 3) for --review <sha prefix>. Does n (sha 3efcaba64611) |
| 2026-12-04 21:51 | PREREG-LOG row | `backtests/PREREG-LOG.md#L197` | round 2 ADDENDUM: results.md vs O3 condition 3 gaps (results.md not edited). Block B verdicts omit the required Block A mixed phrase; P-veto verdicts omit BTC/ETH/SOL (no (sha 67e7528125eb) |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-F-1w.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-F-4h.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-P-4h.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-W-1d.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-W-1w.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-W-4h.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train.tsv` | mentions 1 line(s): L6; e.g. “F-1d 179 178 111 UNDERPOWERED-CONFIRMED 72.6 45.3 0.4 697.0 286.0 179.0” |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/count_signals.run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/drafts/run_round2_v5.py` |  |
| ~2026-12-04 23:14 | Holdout lock | `backtests/round2-2026-12/results-holdout.LOCK` |  |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train-report.md` | mentions 4 line(s): L15, L25, L39, L49; e.g. “/ F-1d / INFORMATION-ONLY / UNDERPOWERED-BY-COUNT / 146 / 0.3219 / -123.07 / -12.307 / -20.394 / -0.02054 (-0.” |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Pp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ps.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wn.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ws.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-rest.txt` | mentions 4 line(s): L11, L12, L22, L23; e.g. “F-1d no-edge random walk (all code paths, draws=200) {"variant": "F-1d", "block": "train", "n": 78, "mean_pf":” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-engine.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-rest.txt` | mentions 4 line(s): L11, L12, L22, L23; e.g. “F-1d no-edge random walk (all code paths, draws=200) {"variant": "F-1d", "block": "train", "n": 78, "mean_pf":” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ps.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-engine.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/variants/VARIANT-F-fib-618.md` | mentions 2 line(s): L1, L11; e.g. “# Round 2 variant spec F: Fibonacci 61.8% retracement bounce, long-only (F-4h, F-1d, F-1w)” |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.tsv` | mentions 1 line(s): L8; e.g. “F-1d 167 167 131 0.2 UNDERPOWERED-BY-COUNT 69.7 54.7 297.0 169.0” |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-F-1d.csv` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-P-1d.csv` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-veto.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/INVENTORY.tsv` |  |
| ~2026-12-04 23:15 | Overseer review / clearance | `backtests/round2-2026-12/PLAN-DRAFT-for-review.md` | mentions 1 line(s): L7; e.g. “2 Fib 61.8% retrace bounce, long-only, swing def1 fixed: F-4h, F-1d, F-1w.” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/charts/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/round2-2026-12/code-hashes-v4.txt` |  |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/round2-2026-12/code-hashes.txt` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/data-snapshot-10y/` | 65 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/data-snapshot/` | 61 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/parity-s1-results-10y-snapshot.txt` |  |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/parity-s1-results-5y-snapshot.txt` |  |
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results-holdout.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results-train-report.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.md` | listed in the catalog (results_path); mentions 8 line(s): L15, L25, L39, L54, L64, L78 (+2 more); e.g. “/ F-1d / INFORMATION-ONLY / UNDERPOWERED-BY-COUNT / 146 / 0.3219 / -123.07 / -12.307 / -20.394 / -0.02054 (-0.” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-log-Pn.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-log-engine.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Pp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Ps.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-rest.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/` | 12 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-run2-results.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Pn.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Pp.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Ps.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Wn.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Wp.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Ws.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-engine.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-rest.txt` | mentions 4 line(s): L11, L12, L22, L23; e.g. “F-1d no-edge random walk (all code paths, draws=200) {"variant": "F-1d", "block": "train", "n": 75, "mean_pf":” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-v4.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wn.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-rest.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-v4.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-results.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/variants/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md` | mentions 1 line(s): L29; e.g. “- F-4h, F-1d, F-1w, W-4h, W-1d: their historical result has no weight. They count only if the forward set alon” |
| ~2026-12-04 23:15 | Chart | `findings/fibonacci/charts/` | 2 chart files in this folder; none is named for F-1d (charts are per study) |
| ~2026-12-04 23:15 | Chart | `findings/fibonacci/charts/equity-holdout.png` | listed in the catalog (charts_path) |
| ~2026-12-04 23:15 | Chart | `findings/fibonacci/charts/equity-train.png` | listed in the catalog (charts_path) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/round2-2026-12/run-logs/` | 9 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 2 line(s): L359, L361; e.g. “### M-0036 61.8% retracement bounce, daily” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L248; e.g. “### M-0036 61.8% retracement bounce, daily” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 15:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L317` | cb5 HARNESS FILE HASHES (backtests/_harness: hx_core, hx_gates, hx_guard, hx_pool, hx_synth, r2_stats_copy, selftest, README, tests/CONTROLS-FROZEN.json, calibration log, (sha 5eed63b3beba) |
| ~2026-12-06 17:31 | Study file | `backtests/round2-2026-12/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 2 line(s): L40, L73; e.g. “/ F-1d (M-0036) / $981.51 / $501.81 / $908.01 / $634.90 / $794.81 / $933.32 / $778.39 / $59,554.13 / 63/141/22” |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/round2-2026-12/code/` | 27 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (research_path); mentions 1 line(s): L129; e.g. “- **How we test it:** Backtest (F-4h, F-1d, F-1w in round 2).” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L563, L728, L734, L736, L1261; e.g. “/ Fibonacci / 61.8% retracement bounce, daily (F-1d) / FAILED / Descriptive full span (A+B, not a pass): −$236” |

Trail size: 125 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×6; Appendix A (counts) ×2; Chart ×3; Code lock / hashes ×2; Counts (Appendix A input) ×12; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×4; Overseer review / clearance ×4; PREREG / plan ×1; PREREG-LOG row ×18; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×8; Results ×6; SOURCES.md line ×1; Self-test ×37; Study file ×8; Study folder (grouped) ×7.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
