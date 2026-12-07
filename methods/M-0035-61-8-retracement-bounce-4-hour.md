# M-0035 61.8% retracement bounce, 4-hour

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Fibonacci levels** · Status: **tested**

## CFO's note

After a rise from a swing low to a swing high, this rule buys a bounce at the 61.8% retracement on 4-hour bars, aiming for a return to the high. The idea is that pullbacks often stall near that “golden” fraction of the prior move. In our test it lost a great deal after fees: about −$796 on 950 trades in the earlier stretch and about −$893 on 786 trades in the later check period (about −$1,689 across both). This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | F-4h |
| What it is | After a rise from a swing low to a swing high, buy a bounce at the 61.8% retracement, aiming for a return to the high, on 4-hour bars. |
| Where the idea came from | Common Fibonacci retracement rule. Information-only because an earlier Fibonacci test already saw some of this data. |
| Suggested by | Team Round 2 design |
| Pre-registered / locked | Round 2 prereg 2026-12-04 |
| Run dates | Round 2 finished 9:42 PM MST, Dec 4, 2026 |
| PREREG file(s) | backtests/round2-2026-12/PREREG-round2-2026-12-04.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This hasn't worked so far. Official gates failed on train and holdout (INFO-ONLY). Train: −$795.92 on 950 trades. Holdout: −$893.24 on 786 trades (Holm p = 1.0). Descriptive full span (A+B, not a pass): −$1,689.16.
- **On disk now (backtests/round2-2026-12):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/round2-2026-12/results.md; backtests/round2-2026-12/WHAT-IF-1-5-10.md
- **Charts:** findings/fibonacci/charts/equity-train.png; equity-holdout.png
- **Related methods / re-tests:** [M-0036](M-0036-61-8-retracement-bounce-daily.md) 61.8% retracement bounce, daily (tested); [M-0037](M-0037-61-8-retracement-bounce-weekly.md) 61.8% retracement bounce, weekly (tested); [M-0038](M-0038-fibonacci-kraken-alt-swings.md) Fibonacci Kraken alt swings (tested); [M-0030](M-0030-phi-fibonacci-levels.md) Phi / Fibonacci levels (Dec 3 pre-registered test) (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0035-T1:** changes more than timing — not a pure timing variant: Level 0.382, trend and impulse conditions
- **M-0035-T2:** changes more than timing — not a pure timing variant: SMC zone 50% to 61.8%/70.5% after a structure break
- **M-0035-T3:** changes more than timing — not a pure timing variant: Golden pocket 0.618 to 0.65; target 2R
- **M-0035-T4:** changes more than timing — not a pure timing variant: Rule as in B2#11

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/round2-2026-12/results.md</summary>

**results.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-4h | INFORMATION-ONLY | ok | 950 | 0.3053 | -795.92 | -79.592 | -81.383 | -0.08100 (-1.548) | -4.584 (280) | 0.127872 | 0.003996 | 0.003996 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.004973 | FAIL |

**results.md › Block A (train)**

- F-4h [INFORMATION-ONLY; ok] FAIL: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 950, mean net/trade on equity -0.001607, cluster t -4.584 (280 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 238, mean -0.003011, t -5.460 (172 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- F-4h: AAVE n 40 win 0.2500 net $-34.99; ADA n 38 win 0.2368 net $-26.61; APT n 12 win 0.0833 net $-14.46; ATOM n 54 win 0.2593 net $-49.65; AVAX n 31 win 0.4516 net $5.76; BCH n 78 win 0.3590 net $-10.99; BTC n 86 win 0.2674 net $-191.26; DOGE n 35 win 0.2571 net $-32.79; DOT n 29 win 0.2414 net $-3.03; ETC n 61 win 0.3443 net $-41.61; ETH n 92 win 0.2826 net $-192.93; FIL n 35 win 0.2286 net $-57.78; HBAR n 13 win 0.3846 net $-4.55; LINK n 50 win 0.2600 net $-33.77; LTC n 93 win 0.4301 net $28.07; NEAR n 11 win 0.4545 net $6.55; SHIB n 34 win 0.3235 net $-17.16; SOL n 21 win 0.0952 net $-31.35; SUI n 4 win 0.0000 net $-9.07; UNI n 36 win 0.2778 net $-26.67; XLM n 68 win 0.3529 net $-20.34; XRP n 29 win 0.3448 net $-37.29

**results.md › Block B (holdout, INFORMATION-ONLY)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-4h | INFORMATION-ONLY (Block B fully seen) | ok | 786 | 0.2112 | -893.24 | -89.324 | -89.385 | -0.19236 (-3.675) | -7.991 (146) | 0.595405 | 0.137862 | 0.133866 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.005611 | FAIL |

**results.md › Block B (holdout, INFORMATION-ONLY)**

- F-4h [INFORMATION-ONLY (Block B fully seen); ok] info-only: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 786, mean net/trade on equity -0.002769, cluster t -7.991 (146 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 133, mean -0.004333, t -6.389 (77 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block B fully seen
- F-4h: AAVE n 34 win 0.1471 net $-48.70; ADA n 29 win 0.1724 net $-36.71; APT n 30 win 0.1667 net $-26.54; ATOM n 24 win 0.1667 net $-44.09; AVAX n 30 win 0.2667 net $-22.01; BCH n 44 win 0.2727 net $-45.69; BONK n 35 win 0.2571 net $-16.94; BTC n 26 win 0.3077 net $-32.68; DOGE n 29 win 0.1379 net $-31.20; DOT n 27 win 0.1111 net $-49.48; ETC n 34 win 0.0294 net $-65.11; ETH n 22 win 0.3182 net $-26.27; FIL n 35 win 0.3143 net $-22.39; HBAR n 36 win 0.1944 net $-45.77; LINK n 20 win 0.2500 net $-33.16; LTC n 31 win 0.2258 net $-26.92; NEAR n 33 win 0.2727 net $-52.37; PEPE n 20 win 0.2000 net $-11.01; POL n 22 win 0.2273 net $-10.17; SHIB n 30 win 0.2000 net $-41.80; SOL n 25 win 0.2400 net $-33.17; SUI n 30 win 0.3333 net $19.22; TRUMP n 20 win 0.1500 net $-25.09; UNI n 34 win 0.1471 net $-39.07; WIF n 20 win 0.2000 net $-9.16; XLM n 23 win 0.1304 net $-58.81; XRP n 43 win 0.2326 net $-58.17

**results.md › Slices (Block A + Block B trades, by entry fill time; descriptive, no p-values)**

| variant | full ten years n / win / net $ | 2022-2027 n / win / net $ | 2026 n / win / net $ |
|---|---|---|---|
| F-4h | 1736 / 0.2627 / -1689.16 | 1236 / 0.2306 / -1269.94 | 238 / 0.2185 / -117.03 |


</details>

<details><summary>Rows for this method in backtests/round2-2026-12/results-train-report.md</summary>

**results-train-report.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-4h | INFORMATION-ONLY | ok | 950 | 0.3053 | -795.92 | -79.592 | -81.383 | -0.08100 (-1.548) | -4.584 (280) | 0.127872 | 0.003996 | 0.003996 | n/a | 1.000000 | 0.000000 / 0.000000 | -0.004973 | FAIL |

**results-train-report.md › Block A (train)**

- F-4h [INFORMATION-ONLY; ok] FAIL: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 950, mean net/trade on equity -0.001607, cluster t -4.584 (280 clusters), Holm12 1.000000, DSR76 0.000000; BTC/ETH/SOL: n 238, mean -0.003011, t -5.460 (172 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- F-4h: AAVE n 40 win 0.2500 net $-34.99; ADA n 38 win 0.2368 net $-26.61; APT n 12 win 0.0833 net $-14.46; ATOM n 54 win 0.2593 net $-49.65; AVAX n 31 win 0.4516 net $5.76; BCH n 78 win 0.3590 net $-10.99; BTC n 86 win 0.2674 net $-191.26; DOGE n 35 win 0.2571 net $-32.79; DOT n 29 win 0.2414 net $-3.03; ETC n 61 win 0.3443 net $-41.61; ETH n 92 win 0.2826 net $-192.93; FIL n 35 win 0.2286 net $-57.78; HBAR n 13 win 0.3846 net $-4.55; LINK n 50 win 0.2600 net $-33.77; LTC n 93 win 0.4301 net $28.07; NEAR n 11 win 0.4545 net $6.55; SHIB n 34 win 0.3235 net $-17.16; SOL n 21 win 0.0952 net $-31.35; SUI n 4 win 0.0000 net $-9.07; UNI n 36 win 0.2778 net $-26.67; XLM n 68 win 0.3529 net $-20.34; XRP n 29 win 0.3448 net $-37.29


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
| F-4h, M-0035 | $956.10 / $1,030.06 / $1,035.31 / $1,472.10 | $421.27 / $148.73 / $38.74 / $33.08 | $943.14 / $1,008.67 / $1,011.07 / $1,437.02 | $437.70 / $174.61 / $65.66 / $68.79 | $372.90 / $67.67 / -$55.55* / -$106.62* | $308.10 / -$39.26* / -$176.75* / -$282.03* | $178.51 / -$253.12* / -$419.17* / -$632.86* | $729.30 / $655.80 / $611.09 / $858.15 | $696.90 / $602.33 / $550.49 / $770.45 | $632.10 / $495.40 / $429.28 / $595.03 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/round2-2026-12/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| F-4h | rule | $421.27 | $148.73 | $38.74 | $33.08 |
| F-4h | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| F-4h | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0035.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

The locked round-2 study kept summary JSON only (no per-trade rows; regime REPORT Dec 5). This split uses the per-trade log of the what-if backfill's re-simulation of the locked F-4h rules, unchanged, over the 10-year trailing window (2016-12-06 to 2026-12-06 16:00 MST; validated against the locked train counts, see `backtests/2026-12-06-what-if-1-5-10/results.md`). It is NOT the study's train/holdout. Source: `backtests/2026-12-06-what-if-1-5-10/outputs/trades-r2.csv`, window 10y, closed trades only (0 still open at the end left out). Rule: REGIME-RULE view 1, coin label on the fill day (UTC). Costs: Kraken-primary rule row as charged by the engine.

| rule | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| F-4h | Rising | 527 | +0.95% | -0.70% | 29.8% |  |
| F-4h | Sideways | 351 | +0.41% | -1.24% | 21.4% |  |
| F-4h | Falling | 491 | +0.74% | -0.91% | 27.5% |  |
| F-4h | Unlabeled | 58 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |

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
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-A-2026-12-04-signal-counts-and-power.md` | mentions 3 line(s): L15, L26, L49; e.g. “/ F-4h / 1212 / 1210 / 662 / 494 / 270 / ok /” |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-B-2026-12-04-blockA-10y-counts-and-power.md` | mentions 2 line(s): L12, L23; e.g. “/ F-4h / 1,151 / 1,150 / 827 / 480.3 / 345.4 / ok / 1,210 / 662 / ok /” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | listed in the catalog (prereg_path); mentions 3 line(s): L18, L41, L91; e.g. “/ F-4h, F-1d, F-1w / INFORMATION-ONLY / holdout result carries no weight; needs forward or paper confirmation ” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-evening-window-review.md` | mentions 1 line(s): L123; e.g. “Results in one paragraph: **all 9 variants FAIL on Block A and Block B; nothing passes any gate.** Block A (tr” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-clearance-check.md` | mentions 1 line(s): L53; e.g. “R = 1067.58 / 2556.42 = 0.41761; ceil(100/R) = 240. Checked. UNDERPOWERED-BY-COUNT: W-1d (69), W-1w (30), F-1d” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 2 line(s): L41, L101; e.g. “- **F-4h, F-1d, F-1w: contaminated at rule level.** Same family, same coins, same window, the round-1 result i” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-prereg-review.md` | mentions 1 line(s): L60; e.g. “- Appendix A (train counts, signals only): W-1d 55 (expected holdout 22/16), W-1w 47 (19/10), F-1d 179 (73/45)” |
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
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train.tsv` | mentions 1 line(s): L5; e.g. “F-4h 1212 1210 662 ok 493.7 270.1 1.3 4346.0 1975.0 1216.0” |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/count_signals.run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/drafts/run_round2_v5.py` |  |
| ~2026-12-04 23:14 | Holdout lock | `backtests/round2-2026-12/results-holdout.LOCK` |  |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train-report.md` | mentions 3 line(s): L14, L24, L38; e.g. “/ F-4h / INFORMATION-ONLY / ok / 950 / 0.3053 / -795.92 / -79.592 / -81.383 / -0.08100 (-1.548) / -4.584 (280)” |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Pp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ps.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wn.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ws.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-rest.txt` | mentions 4 line(s): L9, L10, L22, L23; e.g. “F-4h no-edge random walk (all code paths, draws=200) {"variant": "F-4h", "block": "train", "n": 461, "mean_pf"” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-engine.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-rest.txt` | mentions 4 line(s): L9, L10, L22, L23; e.g. “F-4h no-edge random walk (all code paths, draws=200) {"variant": "F-4h", "block": "train", "n": 461, "mean_pf"” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ps.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-engine.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/variants/VARIANT-F-fib-618.md` | mentions 2 line(s): L1, L10; e.g. “# Round 2 variant spec F: Fibonacci 61.8% retracement bounce, long-only (F-4h, F-1d, F-1w)” |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.tsv` | mentions 1 line(s): L7; e.g. “F-4h 1151 1150 827 1.2 ok 480.3 345.4 1978.0 1152.0” |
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
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.md` | listed in the catalog (results_path); mentions 7 line(s): L14, L24, L38, L53, L63, L77 (+1 more); e.g. “/ F-4h / INFORMATION-ONLY / ok / 950 / 0.3053 / -795.92 / -79.592 / -81.383 / -0.08100 (-1.548) / -4.584 (280)” |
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
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-rest.txt` | mentions 4 line(s): L9, L10, L22, L23; e.g. “F-4h no-edge random walk (all code paths, draws=200) {"variant": "F-4h", "block": "train", "n": 451, "mean_pf"” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-v4.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wn.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-rest.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-v4.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-results.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/variants/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md` | mentions 1 line(s): L29; e.g. “- F-4h, F-1d, F-1w, W-4h, W-1d: their historical result has no weight. They count only if the forward set alon” |
| ~2026-12-04 23:15 | Chart | `findings/fibonacci/charts/` | 2 chart files in this folder; none is named for F-4h (charts are per study) |
| ~2026-12-04 23:15 | Chart | `findings/fibonacci/charts/equity-holdout.png` | listed in the catalog (charts_path) |
| ~2026-12-04 23:15 | Chart | `findings/fibonacci/charts/equity-train.png` | listed in the catalog (charts_path) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/round2-2026-12/run-logs/` | 9 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-sa-results-review.md` | mentions 1 line(s): L4; e.g. “Train: shorts lose hard: S1 -98.9% (t -10.7), V1 -98.2%, V3 -98.8%, V4 -84.1%, F-4h -87.0%, P-4h -82.4%. Best:” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 2 line(s): L349, L351; e.g. “### M-0035 61.8% retracement bounce, 4-hour” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L237; e.g. “### M-0035 61.8% retracement bounce, 4-hour” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 15:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L317` | cb5 HARNESS FILE HASHES (backtests/_harness: hx_core, hx_gates, hx_guard, hx_pool, hx_synth, r2_stats_copy, selftest, README, tests/CONTROLS-FROZEN.json, calibration log, (sha 5eed63b3beba) |
| ~2026-12-06 17:31 | Study file | `backtests/round2-2026-12/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 2 line(s): L39, L75; e.g. “/ F-4h (M-0035) / $421.27 / $501.81 / $148.73 / $634.90 / $38.74 / $933.32 / $33.08 / $59,554.13 / 272/687/112” |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/round2-2026-12/code/` | 27 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (research_path); mentions 1 line(s): L129; e.g. “- **How we test it:** Backtest (F-4h, F-1d, F-1w in round 2).” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L562, L728, L734, L736, L1261; e.g. “/ Fibonacci / 61.8% retracement bounce, 4-hour (F-4h) / FAILED / Descriptive full span (A+B, not a pass): −$1,” |

Trail size: 127 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×6; Appendix A (counts) ×2; Chart ×3; Code lock / hashes ×2; Counts (Appendix A input) ×12; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×4; Overseer review / clearance ×6; PREREG / plan ×1; PREREG-LOG row ×18; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×8; Results ×6; SOURCES.md line ×1; Self-test ×37; Study file ×8; Study folder (grouped) ×7.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
