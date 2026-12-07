# M-0020 Winter phi on daily bars

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This is the same Winter-style phi flag, but on daily bars instead of 4-hour bars. The idea is that a slower chart might give cleaner turns. In our test it lost money after fees on the earlier stretch (about −$35 on 55 trades) and the later check period (about −$51 on 60 trades). There were too few trades to put much weight on the size of those losses, and the official checks still failed. This hasn't worked so far, and the sample is small.

| Field | Detail |
|---|---|
| Also known as | W-1d |
| What it is | Round 2 Winter-style phi flag on daily bars. |
| Where the idea came from | D. Winter phi claims, daily variant. |
| Suggested by | D. Winter material; team Round 2 design |
| Pre-registered / locked | Round 2 prereg 2026-12-04 |
| Run dates | Round 2 finished 9:42 PM MST, Dec 4, 2026 |
| PREREG file(s) | backtests/round2-2026-12/PREREG-round2-2026-12-04.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** underpowered
- **In plain words:** This hasn't worked so far, and the trade count is too small to trust. Train: −$35.06 on 55 trades. Holdout: −$50.63 on 60 trades. Descriptive full span (A+B, not a pass): −$85.69. Gates failed. Label: INFO-ONLY.
- **On disk now (backtests/round2-2026-12):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/round2-2026-12/results.md; backtests/round2-2026-12/WHAT-IF-1-5-10.md
- **Charts:** findings/golden-ratio-phi/charts/equity-train.png; equity-holdout.png
- **Related methods / re-tests:** [M-0019](M-0019-winter-phi-on-4-hour-bars.md) Winter phi on 4-hour bars (tested); [M-0021](M-0021-winter-phi-on-weekly-bars.md) Winter phi on weekly bars (tested); [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0020-T1:** changes more than timing — not a pure timing variant: Top 10 harmonics plus trend
- **M-0020-T2:** changes more than timing — not a pure timing variant: 5% stop
- **M-0020-T3:** changes more than timing — not a pure timing variant: 3% minimum target
- **M-0020-T4:** changes more than timing — not a pure timing variant: Window length only

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/round2-2026-12/results.md</summary>

**results.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W-1d | INFORMATION-ONLY | UNDERPOWERED-BY-COUNT | 55 | 0.3818 | -35.06 | -3.506 | -7.502 | -0.01461 (-0.279) | -0.761 (40) | 0.788212 | 0.649351 | 0.700300 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.001250 | FAIL |

**results.md › Block A (train)**

- W-1d [INFORMATION-ONLY; UNDERPOWERED-BY-COUNT] FAIL: failed G1_n>=100; failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 55, mean net/trade on equity -0.000631, cluster t -0.761 (40 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 13, mean -0.001118, t -0.744 (12 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- W-1d: AAVE n 3 win 1.0000 net $15.53; ADA n 4 win 0.2500 net $-6.57; ATOM n 2 win 0.0000 net $-6.72; AVAX n 1 win 0.0000 net $-5.18; BCH n 5 win 0.4000 net $-9.23; BTC n 8 win 0.3750 net $-5.33; DOT n 2 win 0.5000 net $-3.10; ETC n 4 win 0.5000 net $2.14; ETH n 4 win 0.2500 net $-8.61; FIL n 2 win 0.0000 net $-5.99; LINK n 4 win 0.0000 net $-15.84; LTC n 5 win 0.8000 net $14.34; SOL n 1 win 0.0000 net $-0.73; UNI n 4 win 0.2500 net $0.30; XLM n 4 win 0.7500 net $11.22; XRP n 2 win 0.0000 net $-11.28

**results.md › Block B (holdout, INFORMATION-ONLY)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W-1d | INFORMATION-ONLY (Block B fully seen) | UNDERPOWERED-BY-COUNT | 60 | 0.3833 | -50.63 | -5.063 | -9.689 | -0.02965 (-0.566) | -0.886 (32) | 0.140859 | 0.319680 | 0.284715 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.001573 | FAIL |

**results.md › Block B (holdout, INFORMATION-ONLY)**

- W-1d [INFORMATION-ONLY (Block B fully seen); UNDERPOWERED-BY-COUNT] info-only: failed G1_n>=100; failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 60, mean net/trade on equity -0.000832, cluster t -0.886 (32 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 8, mean 0.001265, t 0.818 (7 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block B fully seen
- W-1d: AAVE n 1 win 0.0000 net $-5.38; ADA n 1 win 0.0000 net $-5.90; APT n 1 win 0.0000 net $-5.74; ATOM n 2 win 0.5000 net $-4.29; AVAX n 2 win 0.0000 net $-11.95; BCH n 6 win 0.5000 net $6.50; BONK n 1 win 0.0000 net $-5.42; BTC n 2 win 1.0000 net $12.42; DOGE n 4 win 0.5000 net $-3.32; DOT n 5 win 0.6000 net $5.40; ETC n 2 win 0.5000 net $0.53; ETH n 4 win 0.5000 net $5.92; FIL n 5 win 0.6000 net $6.55; HBAR n 2 win 0.5000 net $0.62; LINK n 1 win 1.0000 net $6.82; LTC n 3 win 0.0000 net $-12.60; NEAR n 1 win 0.0000 net $-5.64; PEPE n 2 win 0.5000 net $1.70; SHIB n 1 win 0.0000 net $-5.83; SOL n 1 win 0.0000 net $-2.04; SUI n 2 win 0.5000 net $4.68; TRUMP n 1 win 0.0000 net $-5.23; UNI n 1 win 0.0000 net $-5.68; WIF n 2 win 0.0000 net $-11.27; XLM n 3 win 0.6667 net $7.59; XRP n 4 win 0.0000 net $-19.07

**results.md › Slices (Block A + Block B trades, by entry fill time; descriptive, no p-values)**

| variant | full ten years n / win / net $ | 2022-2027 n / win / net $ | 2026 n / win / net $ |
|---|---|---|---|
| W-1d | 115 / 0.3826 / -85.69 | 81 / 0.4074 / -47.25 | 24 / 0.3333 / -28.53 |


</details>

<details><summary>Rows for this method in backtests/round2-2026-12/results-train-report.md</summary>

**results-train-report.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W-1d | INFORMATION-ONLY | UNDERPOWERED-BY-COUNT | 55 | 0.3818 | -35.06 | -3.506 | -7.502 | -0.01461 (-0.279) | -0.761 (40) | 0.788212 | 0.649351 | 0.700300 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.001250 | FAIL |

**results-train-report.md › Block A (train)**

- W-1d [INFORMATION-ONLY; UNDERPOWERED-BY-COUNT] FAIL: failed G1_n>=100; failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 55, mean net/trade on equity -0.000631, cluster t -0.761 (40 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 13, mean -0.001118, t -0.744 (12 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- W-1d: AAVE n 3 win 1.0000 net $15.53; ADA n 4 win 0.2500 net $-6.57; ATOM n 2 win 0.0000 net $-6.72; AVAX n 1 win 0.0000 net $-5.18; BCH n 5 win 0.4000 net $-9.23; BTC n 8 win 0.3750 net $-5.33; DOT n 2 win 0.5000 net $-3.10; ETC n 4 win 0.5000 net $2.14; ETH n 4 win 0.2500 net $-8.61; FIL n 2 win 0.0000 net $-5.99; LINK n 4 win 0.0000 net $-15.84; LTC n 5 win 0.8000 net $14.34; SOL n 1 win 0.0000 net $-0.73; UNI n 4 win 0.2500 net $0.30; XLM n 4 win 0.7500 net $11.22; XRP n 2 win 0.0000 net $-11.28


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
| W-1d, M-0020 | $989.34 / $961.91 / $1,007.05 / $991.45 | $967.16 / $924.52 / $944.61 / $916.09 | $988.80 / $961.00 / $1,005.53 / $989.62 | $967.77 / $925.60 / $946.43 / $918.26 | $965.08 / $921.06 / $938.85 / $909.11 | $962.38 / $916.52 / $931.27 / $899.96 | $956.99 / $907.45 / $916.12 / $881.66 | $979.90 / $946.02 / $980.53 / $959.43 | $978.56 / $943.75 / $976.74 / $954.85 | $975.86 / $939.22 / $969.16 / $945.70 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/round2-2026-12/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| W-1d | rule | $967.16 | $924.52 | $944.61 | $916.09 |
| W-1d | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| W-1d | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0020.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

The locked round-2 study kept summary JSON only (no per-trade rows; regime REPORT Dec 5). This split uses the per-trade log of the what-if backfill's re-simulation of the locked W-1d rules, unchanged, over the 10-year trailing window (2016-12-06 to 2026-12-06 16:00 MST; validated against the locked train counts, see `backtests/2026-12-06-what-if-1-5-10/results.md`). It is NOT the study's train/holdout. Source: `backtests/2026-12-06-what-if-1-5-10/outputs/trades-r2.csv`, window 10y, closed trades only (0 still open at the end left out). Rule: REGIME-RULE view 1, coin label on the fill day (UTC). Costs: Kraken-primary rule row as charged by the engine.

| rule | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| W-1d | Rising | 42 | -1.75% | -3.39% | 35.7% |  |
| W-1d | Sideways | 37 | -0.06% | -1.71% | 45.9% |  |
| W-1d | Falling | 36 | -2.08% | -3.71% | 33.3% |  |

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
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-A-2026-12-04-signal-counts-and-power.md` | mentions 3 line(s): L13, L24, L52; e.g. “/ W-1d / 55 / 55 / 39 / 22 / 16 / UNDERPOWERED-CONFIRMED /” |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-B-2026-12-04-blockA-10y-counts-and-power.md` | mentions 2 line(s): L10, L23; e.g. “/ W-1d / 69 / 69 / 49 / 28.8 / 20.5 / UNDERPOWERED-BY-COUNT / 55 / 39 / underpowered /” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | listed in the catalog (prereg_path); mentions 7 line(s): L19, L36, L41, L90, L106, L119 (+1 more); e.g. “/ W-4h, W-1d / INFORMATION-ONLY / same /” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-clearance-check.md` | mentions 1 line(s): L53; e.g. “R = 1067.58 / 2556.42 = 0.41761; ceil(100/R) = 240. Checked. UNDERPOWERED-BY-COUNT: W-1d (69), W-1w (30), F-1d” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 5 line(s): L30, L42, L50, L99, L114; e.g. “/ **Winter phi pilot** (raw/research/batch-04-phi-test v1/v2/v3, Coinbase 1d and 4h) / BTC 2023-07-07, ETH 202” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-prereg-review.md` | mentions 3 line(s): L58, L60, L70; e.g. “**R-3. Underpowered variants (W-1d, W-1w, F-1d, F-1w; P-1d at risk): ACCEPT; the rule is mechanical.**” |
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
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train.tsv` | mentions 1 line(s): L3; e.g. “W-1d 55 55 39 117.0 55.0 UNDERPOWERED-CONFIRMED 22.4 15.9 0.3” |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/count_signals.run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/drafts/run_round2_v5.py` |  |
| ~2026-12-04 23:14 | Holdout lock | `backtests/round2-2026-12/results-holdout.LOCK` |  |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train-report.md` | mentions 4 line(s): L12, L22, L36, L49; e.g. “/ W-1d / INFORMATION-ONLY / UNDERPOWERED-BY-COUNT / 55 / 0.3818 / -35.06 / -3.506 / -7.502 / -0.01461 (-0.279)” |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Pp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ps.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wn.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ws.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-rest.txt` | mentions 4 line(s): L5, L6, L22, L23; e.g. “W-1d no-edge random walk (all code paths, draws=200) {"variant": "W-1d", "block": "train", "n": 22, "mean_pf":” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-engine.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-rest.txt` | mentions 4 line(s): L5, L6, L22, L23; e.g. “W-1d no-edge random walk (all code paths, draws=200) {"variant": "W-1d", "block": "train", "n": 22, "mean_pf":” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ps.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-engine.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.tsv` | mentions 1 line(s): L3; e.g. “W-1d 69 69 49 0.4 UNDERPOWERED-BY-COUNT 28.8 20.5” |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-F-1d.csv` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-P-1d.csv` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-veto.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/INVENTORY.tsv` |  |
| ~2026-12-04 23:15 | Overseer review / clearance | `backtests/round2-2026-12/PLAN-DRAFT-for-review.md` | mentions 1 line(s): L6; e.g. “1 D. Winter phi coherence (FFT dominant-cycle ratios near 1.618): W-4h, W-1d, W-1w.” |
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
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.md` | listed in the catalog (results_path); mentions 8 line(s): L12, L22, L36, L51, L61, L75 (+2 more); e.g. “/ W-1d / INFORMATION-ONLY / UNDERPOWERED-BY-COUNT / 55 / 0.3818 / -35.06 / -3.506 / -7.502 / -0.01461 (-0.279)” |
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
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-rest.txt` | mentions 4 line(s): L5, L6, L22, L23; e.g. “W-1d no-edge random walk (all code paths, draws=200) {"variant": "W-1d", "block": "train", "n": 19, "mean_pf":” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-v4.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wn.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-rest.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-v4.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-results.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/variants/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md` | mentions 1 line(s): L29; e.g. “- F-4h, F-1d, F-1w, W-4h, W-1d: their historical result has no weight. They count only if the forward set alon” |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-W-winter-phi.md` | mentions 3 line(s): L1, L11, L31; e.g. “# Round 2 variant spec W: D. Winter phi coherence (W-4h, W-1d, W-1w)” |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/` | 2 chart files in this folder; none is named for W-1d (charts are per study) |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/equity-holdout.png` | listed in the catalog (charts_path) |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/equity-train.png` | listed in the catalog (charts_path) |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/phi-d-winter.md` | mentions 1 line(s): L21; e.g. “No audit, outside backtest or track record exists. His programmer's own note says walk-forward testing was sti” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/phi-fractaleconomics.md` | mentions 1 line(s): L61; e.g. “Round 2's W-4h / W-1d / W-1w test (two strongest cycles about 1.618 apart, then buy in that direction) is a fa” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | mentions 1 line(s): L59; e.g. “- FIXED HERE, NOT REGISTERED (decided before any real-data count, from structure and from synthetic random-wal” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/round2-2026-12/run-logs/` | 9 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md` | mentions 2 line(s): L66, L92; e.g. “- SA Block A raw signal counts (Appendix A f2d3309a): SA-W-1d (24/24), SA-W-1w (23/19), SA-F-1w (6/15) underpo” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 1 line(s): L133; e.g. “### M-0020 Winter phi on daily bars” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L174; e.g. “### M-0020 Winter phi on daily bars” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 15:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L317` | cb5 HARNESS FILE HASHES (backtests/_harness: hx_core, hx_gates, hx_guard, hx_pool, hx_synth, r2_stats_copy, selftest, README, tests/CONTROLS-FROZEN.json, calibration log, (sha 5eed63b3beba) |
| ~2026-12-06 17:31 | Study file | `backtests/round2-2026-12/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 2 line(s): L37, L78; e.g. “/ W-1d (M-0020) / $967.16 / $501.81 / $924.52 / $634.90 / $944.61 / $933.32 / $916.09 / $59,554.13 / 26/53/84/” |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/round2-2026-12/code/` | 27 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L122; e.g. “- **How we test it:** Backtest on ten-year price data, with fake-ratio placebo runs. Round 2 tested one versio” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L556, L684, L697, L699, L1261; e.g. “/ Golden ratio / phi / Winter phi on daily bars (W-1d) / FAILED / Descriptive full span (A+B, not a pass): −$8” |

Trail size: 128 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×6; Appendix A (counts) ×2; Chart ×3; Code lock / hashes ×2; Counts (Appendix A input) ×12; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×5; Overseer review / clearance ×5; PREREG / plan ×2; PREREG-LOG row ×18; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×8; Results ×6; SOURCES.md line ×1; Self-test ×37; Study file ×8; Study folder (grouped) ×7.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
