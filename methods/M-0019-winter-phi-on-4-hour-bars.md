# M-0019 Winter phi on 4-hour bars

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This rule looks for a “golden ratio” (phi) timing flag on 4-hour Bitcoin-style bars, following claims from D. Winter’s writings. The idea is that price turns might cluster at those special ratios. In our test it lost money after fees on both the earlier stretch (about −$447 on 313 trades) and the later check period (about −$420 on 303 trades). The combined window was about −$868. This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | W-4h; Round 2 Winter phi |
| What it is | Round 2 test of a Winter-style phi flag on 4-hour bars. |
| Where the idea came from | D. Winter golden-ratio / phi market claims, team-coded as a 4h flag. |
| Suggested by | D. Winter material (SOURCES.md); team Round 2 design |
| Pre-registered / locked | Round 2 prereg 2026-12-04 |
| Run dates | Round 2 finished 9:42 PM MST, Dec 4, 2026 |
| PREREG file(s) | backtests/round2-2026-12/PREREG-round2-2026-12-04.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This hasn't worked so far. Official gates failed on train and holdout (INFO-ONLY on Block B, which was already seen). Train: −$447.09 on 313 trades. Holdout: −$420.52 on 303 trades (Holm p = 1.0). Descriptive full span (A+B, not a pass): −$867.61.
- **On disk now (backtests/round2-2026-12):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/round2-2026-12/results.md; backtests/round2-2026-12/WHAT-IF-1-5-10.md
- **Charts:** findings/golden-ratio-phi/charts/equity-train.png; equity-holdout.png
- **Related methods / re-tests:** [M-0020](M-0020-winter-phi-on-daily-bars.md) Winter phi on daily bars (tested); [M-0021](M-0021-winter-phi-on-weekly-bars.md) Winter phi on weekly bars (tested); [M-0022](M-0022-turns-at-phi-spaced-times.md) Turns at phi-spaced times (tested); [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested); [M-0031](M-0031-d-winter-phi-market-claims.md) D. Winter phi-market claims (Dec 3 review) (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0019-T1:** changes more than timing — not a pure timing variant: Direction from 8 harmonics
- **M-0019-T2:** changes more than timing — not a pure timing variant: Majority vote of four windows

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/round2-2026-12/results.md</summary>

**results.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W-4h | INFORMATION-ONLY | ok | 313 | 0.3610 | -447.09 | -44.709 | -46.965 | -0.09016 (-1.723) | -5.527 (161) | 0.795205 | 0.670330 | 0.704296 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.003640 | FAIL |

**results.md › Block A (train)**

- W-4h [INFORMATION-ONLY; ok] FAIL: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 313, mean net/trade on equity -0.001868, cluster t -5.527 (161 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 68, mean -0.001838, t -2.600 (58 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- W-4h: AAVE n 12 win 0.3333 net $-14.46; ADA n 11 win 0.2727 net $-17.51; APT n 6 win 0.1667 net $-20.85; ATOM n 12 win 0.2500 net $-25.60; AVAX n 8 win 0.5000 net $-6.99; BCH n 26 win 0.5385 net $-5.14; BTC n 27 win 0.3704 net $-42.49; DOGE n 12 win 0.4167 net $-14.35; DOT n 19 win 0.3684 net $-21.66; ETC n 23 win 0.2609 net $-56.95; ETH n 28 win 0.2500 net $-82.95; FIL n 10 win 0.2000 net $-29.09; HBAR n 2 win 0.0000 net $-10.36; LINK n 18 win 0.6667 net $27.02; LTC n 31 win 0.2903 net $-58.94; NEAR n 5 win 0.4000 net $-4.14; SHIB n 15 win 0.1333 net $-41.28; SOL n 13 win 0.6154 net $15.43; SUI n 1 win 0.0000 net $-3.87; UNI n 13 win 0.5385 net $-7.78; XLM n 14 win 0.4286 net $-11.22; XRP n 7 win 0.1429 net $-13.94

**results.md › Block B (holdout, INFORMATION-ONLY)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W-4h | INFORMATION-ONLY (Block B fully seen) | ok | 303 | 0.3894 | -420.52 | -42.052 | -41.939 | -0.11650 (-2.226) | -4.923 (109) | 0.317682 | 0.083916 | 0.117882 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.003763 | FAIL |

**results.md › Block B (holdout, INFORMATION-ONLY)**

- W-4h [INFORMATION-ONLY (Block B fully seen); ok] info-only: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 303, mean net/trade on equity -0.001767, cluster t -4.923 (109 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 40, mean -0.002841, t -3.539 (30 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block B fully seen
- W-4h: AAVE n 10 win 0.4000 net $-13.20; ADA n 12 win 0.5833 net $-0.27; APT n 12 win 0.0000 net $-52.67; ATOM n 11 win 0.2727 net $-28.93; AVAX n 6 win 0.8333 net $14.01; BCH n 13 win 0.4615 net $-17.96; BONK n 12 win 0.2500 net $-24.18; BTC n 12 win 0.3333 net $-45.51; DOGE n 14 win 0.2857 net $-24.53; DOT n 15 win 0.2000 net $-42.12; ETC n 8 win 0.3750 net $-11.48; ETH n 14 win 0.5000 net $-14.42; FIL n 10 win 0.4000 net $-12.51; HBAR n 19 win 0.3684 net $-22.36; LINK n 11 win 0.6364 net $8.67; LTC n 13 win 0.4615 net $-9.41; NEAR n 8 win 0.3750 net $-12.00; PEPE n 10 win 0.4000 net $-11.65; POL n 11 win 0.0000 net $-48.46; SHIB n 11 win 0.4545 net $2.22; SOL n 12 win 0.4167 net $-16.06; SUI n 10 win 0.3000 net $-14.96; TRUMP n 8 win 0.5000 net $-3.81; UNI n 13 win 0.6154 net $9.59; WIF n 10 win 0.5000 net $-5.69; XLM n 8 win 0.5000 net $-3.31; XRP n 10 win 0.4000 net $-19.54

**results.md › Slices (Block A + Block B trades, by entry fill time; descriptive, no p-values)**

| variant | full ten years n / win / net $ | 2022-2027 n / win / net $ | 2026 n / win / net $ |
|---|---|---|---|
| W-4h | 616 / 0.3750 / -867.61 | 458 / 0.3646 / -677.23 | 91 / 0.4066 / -106.10 |


</details>

<details><summary>Rows for this method in backtests/round2-2026-12/results-train-report.md</summary>

**results-train-report.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W-4h | INFORMATION-ONLY | ok | 313 | 0.3610 | -447.09 | -44.709 | -46.965 | -0.09016 (-1.723) | -5.527 (161) | 0.795205 | 0.670330 | 0.704296 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.003640 | FAIL |

**results-train-report.md › Block A (train)**

- W-4h [INFORMATION-ONLY; ok] FAIL: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 313, mean net/trade on equity -0.001868, cluster t -5.527 (161 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 68, mean -0.001838, t -2.600 (58 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- W-4h: AAVE n 12 win 0.3333 net $-14.46; ADA n 11 win 0.2727 net $-17.51; APT n 6 win 0.1667 net $-20.85; ATOM n 12 win 0.2500 net $-25.60; AVAX n 8 win 0.5000 net $-6.99; BCH n 26 win 0.5385 net $-5.14; BTC n 27 win 0.3704 net $-42.49; DOGE n 12 win 0.4167 net $-14.35; DOT n 19 win 0.3684 net $-21.66; ETC n 23 win 0.2609 net $-56.95; ETH n 28 win 0.2500 net $-82.95; FIL n 10 win 0.2000 net $-29.09; HBAR n 2 win 0.0000 net $-10.36; LINK n 18 win 0.6667 net $27.02; LTC n 31 win 0.2903 net $-58.94; NEAR n 5 win 0.4000 net $-4.14; SHIB n 15 win 0.1333 net $-41.28; SOL n 13 win 0.6154 net $15.43; SUI n 1 win 0.0000 net $-3.87; UNI n 13 win 0.5385 net $-7.78; XLM n 14 win 0.4286 net $-11.22; XRP n 7 win 0.1429 net $-13.94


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
| W-4h, M-0019 | $1,011.75 / $1,041.83 / $918.16 / $974.39 | $811.77 / $630.88 / $380.63 / $318.43 | $1,006.90 / $1,031.86 / $905.10 / $958.44 | $817.72 / $642.97 / $395.68 / $336.26 | $793.46 / $593.11 / $330.37 / $256.50 | $769.21 / $543.25 / $265.07 / $176.73 | $720.70 / $443.54 / $134.45 / $17.20 | $926.86 / $867.33 / $689.58 / $695.21 | $914.73 / $842.40 / $656.92 / $655.33 | $890.48 / $792.54 / $591.61 / $575.56 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/round2-2026-12/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| W-4h | rule | $811.77 | $630.88 | $380.63 | $318.43 |
| W-4h | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| W-4h | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0019.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

The locked round-2 study kept summary JSON only (no per-trade rows; regime REPORT Dec 5). This split uses the per-trade log of the what-if backfill's re-simulation of the locked W-4h rules, unchanged, over the 10-year trailing window (2016-12-06 to 2026-12-06 16:00 MST; validated against the locked train counts, see `backtests/2026-12-06-what-if-1-5-10/results.md`). It is NOT the study's train/holdout. Source: `backtests/2026-12-06-what-if-1-5-10/outputs/trades-r2.csv`, window 10y, closed trades only (0 still open at the end left out). Rule: REGIME-RULE view 1, coin label on the fill day (UTC). Costs: Kraken-primary rule row as charged by the engine.

| rule | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| W-4h | Rising | 200 | -0.02% | -1.66% | 37.5% |  |
| W-4h | Sideways | 140 | +0.18% | -1.46% | 38.6% |  |
| W-4h | Falling | 249 | -0.10% | -1.74% | 38.2% |  |
| W-4h | Unlabeled | 30 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |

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
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-A-2026-12-04-signal-counts-and-power.md` | mentions 3 line(s): L12, L26, L54; e.g. “/ W-4h / 382 / 382 / 267 / 156 / 109 / ok /” |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-B-2026-12-04-blockA-10y-counts-and-power.md` | mentions 2 line(s): L9, L23; e.g. “/ W-4h / 372 / 372 / 281 / 155.4 / 117.3 / ok / 382 / 267 / ok /” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | listed in the catalog (prereg_path); mentions 8 line(s): L19, L36, L41, L90, L94, L106 (+2 more); e.g. “/ W-4h, W-1d / INFORMATION-ONLY / same /” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-evening-window-review.md` | mentions 1 line(s): L123; e.g. “Results in one paragraph: **all 9 variants FAIL on Block A and Block B; nothing passes any gate.** Block A (tr” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-clearance-check.md` | mentions 1 line(s): L53; e.g. “R = 1067.58 / 2556.42 = 0.41761; ceil(100/R) = 240. Checked. UNDERPOWERED-BY-COUNT: W-1d (69), W-1w (30), F-1d” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 5 line(s): L30, L42, L50, L99, L114; e.g. “/ **Winter phi pilot** (raw/research/batch-04-phi-test v1/v2/v3, Coinbase 1d and 4h) / BTC 2023-07-07, ETH 202” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-prereg-review.md` | mentions 2 line(s): L60, L70; e.g. “- Appendix A (train counts, signals only): W-1d 55 (expected holdout 22/16), W-1w 47 (19/10), F-1d 179 (73/45)” |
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
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train.tsv` | mentions 1 line(s): L2; e.g. “W-4h 382 382 267 792.0 382.0 ok 155.9 108.9 1.9” |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/count_signals.run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/drafts/run_round2_v5.py` |  |
| ~2026-12-04 23:14 | Holdout lock | `backtests/round2-2026-12/results-holdout.LOCK` |  |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train-report.md` | mentions 3 line(s): L11, L21, L35; e.g. “/ W-4h / INFORMATION-ONLY / ok / 313 / 0.3610 / -447.09 / -44.709 / -46.965 / -0.09016 (-1.723) / -5.527 (161)” |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Pp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ps.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wn.txt` | mentions 2 line(s): L1, L2; e.g. “W-4h NO-edge {"variant": "W-4h", "block": "train", "n": 172, "mean_pf": -0.003686949709604578, "t_pf": -8.3284” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wp.txt` | mentions 2 line(s): L1, L2; e.g. “W-4h planted {"variant": "W-4h", "block": "train", "n": 3165, "mean_pf": 0.0018870685852716207, "t_pf": 10.244” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ws.txt` | mentions 2 line(s): L1, L2; e.g. “W-4h planted STRONG (high-vol market) {"variant": "W-4h", "block": "train", "n": 3164, "mean_pf": 0.0035022819” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-rest.txt` | mentions 4 line(s): L3, L4, L22, L23; e.g. “W-4h no-edge random walk (all code paths, draws=200) {"variant": "W-4h", "block": "train", "n": 178, "mean_pf"” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-engine.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-Wp.txt` | mentions 2 line(s): L1, L2; e.g. “W-4h planted {"variant": "W-4h", "block": "train", "n": 3168, "mean_pf": 0.001894791290785965, "t_pf": 10.2882” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-rest.txt` | mentions 4 line(s): L3, L4, L22, L23; e.g. “W-4h no-edge random walk (all code paths, draws=200) {"variant": "W-4h", "block": "train", "n": 178, "mean_pf"” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ps.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-engine.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.tsv` | mentions 1 line(s): L2; e.g. “W-4h 372 372 281 2.6 ok 155.4 117.3” |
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
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.md` | listed in the catalog (results_path); mentions 7 line(s): L11, L21, L35, L50, L60, L74 (+1 more); e.g. “/ W-4h / INFORMATION-ONLY / ok / 313 / 0.3610 / -447.09 / -44.709 / -46.965 / -0.09016 (-1.723) / -5.527 (161)” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-log-Pn.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-log-engine.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Pp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Ps.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-rest.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/` | 12 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-Wn.txt` | mentions 2 line(s): L1, L2; e.g. “W-4h NO-edge {"variant": "W-4h", "block": "train", "n": 172, "mean_pf": -0.003686949709604578, "t_pf": -8.3284” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-run2-results.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Pn.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Pp.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Ps.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Wn.txt` | mentions 2 line(s): L1, L2; e.g. “W-4h NO-edge {"variant": "W-4h", "block": "train", "n": 173, "mean_pf": -0.0037294602067789507, "t_pf": -8.423” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Wp.txt` | mentions 2 line(s): L1, L2; e.g. “W-4h planted {"variant": "W-4h", "block": "train", "n": 3163, "mean_pf": 0.0019071345013438636, "t_pf": 10.427” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Ws.txt` | mentions 2 line(s): L1, L2; e.g. “W-4h planted STRONG (high-vol market) {"variant": "W-4h", "block": "train", "n": 3168, "mean_pf": 0.0035501008” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-engine.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-rest.txt` | mentions 4 line(s): L3, L4, L22, L23; e.g. “W-4h no-edge random walk (all code paths, draws=200) {"variant": "W-4h", "block": "train", "n": 165, "mean_pf"” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-v4.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wn.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-rest.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-v4.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-results.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/variants/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md` | mentions 1 line(s): L29; e.g. “- F-4h, F-1d, F-1w, W-4h, W-1d: their historical result has no weight. They count only if the forward set alon” |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-W-winter-phi.md` | mentions 2 line(s): L1, L10; e.g. “# Round 2 variant spec W: D. Winter phi coherence (W-4h, W-1d, W-1w)” |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/` | 2 chart files in this folder; none is named for W-4h (charts are per study) |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/equity-holdout.png` | listed in the catalog (charts_path) |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/equity-train.png` | listed in the catalog (charts_path) |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/phi-d-winter.md` | mentions 1 line(s): L21; e.g. “No audit, outside backtest or track record exists. His programmer's own note says walk-forward testing was sti” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/phi-fractaleconomics.md` | mentions 1 line(s): L61; e.g. “Round 2's W-4h / W-1d / W-1w test (two strongest cycles about 1.618 apart, then buy in that direction) is a fa” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | mentions 1 line(s): L87; e.g. “- Phi condition (FIXED HERE): the round-2 W phi-coherence condition (file W flag steps 1-5: FFT window 128 clo” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/round2-2026-12/run-logs/` | 9 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | mentions 1 line(s): L451; e.g. “**Next block starts at M-0019** (Winter phi on 4-hour bars; the Golden ratio / D. Winter phi category).” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 1 line(s): L116; e.g. “### M-0019 Winter phi on 4-hour bars” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L164; e.g. “### M-0019 Winter phi on 4-hour bars” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 15:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L317` | cb5 HARNESS FILE HASHES (backtests/_harness: hx_core, hx_gates, hx_guard, hx_pool, hx_synth, r2_stats_copy, selftest, README, tests/CONTROLS-FROZEN.json, calibration log, (sha 5eed63b3beba) |
| ~2026-12-06 17:31 | Study file | `backtests/round2-2026-12/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 2 line(s): L36, L80; e.g. “/ W-4h (M-0019) / $811.77 / $501.81 / $630.88 / $634.90 / $380.63 / $933.32 / $318.43 / $59,554.13 / 104/274/4” |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/round2-2026-12/code/` | 27 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L122; e.g. “- **How we test it:** Backtest on ten-year price data, with fake-ratio placebo runs. Round 2 tested one versio” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L555, L684, L697, L699, L1261; e.g. “/ Golden ratio / phi / Winter phi on 4-hour bars (W-4h) / FAILED / Descriptive full span (A+B, not a pass): −$” |

Trail size: 131 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×6; Appendix A (counts) ×2; Chart ×3; Code lock / hashes ×2; Counts (Appendix A input) ×12; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×6; Overseer review / clearance ×5; PREREG / plan ×2; PREREG-LOG row ×18; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×8; Results ×6; SOURCES.md line ×1; Self-test ×39; Study file ×8; Study folder (grouped) ×7.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
