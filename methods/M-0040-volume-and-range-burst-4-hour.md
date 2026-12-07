# M-0040 Volume-and-range burst, 4-hour

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **tested**

## CFO's note

This rule looks for a burst of volume and candle range on 4-hour bars, using the candle itself as a stand-in for “who is buying.” The idea is that a sudden surge in activity might kick off a follow-through move. In our test it lost a great deal after fees: about −$902 on 1,788 trades earlier and about −$889 on 1,337 trades later (about −$1,792 across both). This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | P-4h; candle-proxy pulse |
| What it is | Round 2 candle-proxy pulse: a volume-and-range burst on 4-hour bars. |
| Where the idea came from | Pulse / volume-buying claims, candle proxy (not taker data). |
| Suggested by | Team Round 2 design; pulse research |
| Pre-registered / locked | Round 2 prereg 2026-12-04 |
| Run dates | Round 2 finished 9:42 PM MST, Dec 4, 2026 |
| PREREG file(s) | backtests/round2-2026-12/PREREG-round2-2026-12-04.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This hasn't worked so far. Train: −$902.17 on 1,788 trades. Holdout: −$889.49 on 1,337 trades. Descriptive full span (A+B, not a pass): −$1,791.66. Gates failed. Holdout label INFO-ONLY (train was SCREEN). Backtest only.
- **On disk now (backtests/round2-2026-12):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/round2-2026-12/results.md; backtests/round2-2026-12/WHAT-IF-1-5-10.md
- **Charts:** findings/pulse/charts/
- **Related methods / re-tests:** [M-0041](M-0041-volume-and-range-burst-daily.md) Volume-and-range burst, daily (tested); [M-0043](M-0043-volume-spike-while-price-holds.md) Volume spike while price holds (tested); [M-0044](M-0044-quiet-then-loud.md) Quiet then loud (tested); [M-0045](M-0045-volume-divergence.md) Volume divergence (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0040-T1:** changes more than timing — not a pure timing variant: Volume only; target 2.2R; stop at pattern extreme
- **M-0040-T2:** changes more than timing — not a pure timing variant: Volume only 2.5x; 2.2R target
- **M-0040-T3:** changes more than timing — not a pure timing variant: Baseline type; close above 20-bar high; -6% stop
- **M-0040-T4:** changes more than timing — not a pure timing variant: Break of 20-bar high/low; 1.5 ATR stop; 2R target
- **M-0040-T5:** changes more than timing — not a pure timing variant: Volume 4x of 72 bars, +0.4% candle; stop -1.5%, target +3%

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/round2-2026-12/results.md</summary>

**results.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-4h | SCREEN | ok | 1788 | 0.4072 | -902.17 | -90.217 | -90.986 | -0.12116 (-2.315) | -6.189 (336) | 0.001998 | 0.000999 | 0.002997 | 0.038961 | 0.023976 | 0.000000 / 0.000000 | -0.003052 | FAIL |

**results.md › Block A (train)**

- P-4h [SCREEN; ok] FAIL: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G6_dsr76>=0.95. n 1788, mean net/trade on equity -0.001263, cluster t -6.189 (336 clusters), Holm12 0.023976, DSR76 0.000000; BTC/ETH/SOL: n 465, mean -0.000881, t -2.718 (242 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- P-4h: AAVE n 67 win 0.3881 net $-29.03; ADA n 52 win 0.4038 net $-19.13; APT n 24 win 0.2917 net $-7.86; ATOM n 89 win 0.3483 net $-63.93; AVAX n 53 win 0.4528 net $-0.51; BCH n 169 win 0.3609 net $-116.70; BTC n 185 win 0.4757 net $-145.92; DOGE n 75 win 0.3067 net $-52.37; DOT n 35 win 0.2571 net $-27.33; ETC n 169 win 0.4260 net $-81.69; ETH n 175 win 0.4743 net $-69.30; FIL n 74 win 0.2703 net $-63.16; HBAR n 19 win 0.3158 net $-5.54; LINK n 91 win 0.4725 net $-23.41; LTC n 178 win 0.4270 net $-89.32; NEAR n 22 win 0.4545 net $-1.89; SHIB n 54 win 0.3333 net $-24.03; SOL n 41 win 0.3659 net $-7.45; SUI n 8 win 0.2500 net $-3.76; UNI n 56 win 0.4821 net $-6.54; XLM n 95 win 0.4316 net $-22.81; XRP n 57 win 0.4386 net $-40.48

**results.md › Block B (holdout, INFORMATION-ONLY)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-4h | INFORMATION-ONLY (Block B fully seen) | ok | 1337 | 0.3822 | -889.49 | -88.949 | -89.101 | -0.20553 (-3.927) | -6.887 (154) | 0.001998 | 0.000999 | 0.000999 | 0.002997 | 0.023976 | 0.000000 / 0.000000 | -0.003142 | FAIL |

**results.md › Block B (holdout, INFORMATION-ONLY)**

- P-4h [INFORMATION-ONLY (Block B fully seen); ok] info-only: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G6_dsr76>=0.95. n 1337, mean net/trade on equity -0.001602, cluster t -6.887 (154 clusters), Holm12 0.023976, DSR76 0.000000; BTC/ETH/SOL: n 274, mean -0.002082, t -5.051 (122 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block B fully seen
- P-4h: AAVE n 74 win 0.4189 net $-31.56; ADA n 71 win 0.3803 net $-73.35; APT n 62 win 0.3387 net $-68.56; ATOM n 52 win 0.4231 net $-45.68; AVAX n 70 win 0.2857 net $-79.74; BCH n 76 win 0.4211 net $-32.91; BONK n 77 win 0.4026 net $-18.55; BTC n 96 win 0.3542 net $-108.97; DOGE n 69 win 0.4348 net $-22.83; DOT n 35 win 0.3429 net $-30.36; ETC n 71 win 0.2817 net $-90.79; ETH n 48 win 0.4792 net $1.43; FIL n 47 win 0.4043 net $-9.35; HBAR n 32 win 0.4688 net $1.21; LINK n 35 win 0.3714 net $-24.00; LTC n 31 win 0.3871 net $-27.66; NEAR n 32 win 0.4375 net $-7.06; PEPE n 27 win 0.3704 net $-23.53; POL n 31 win 0.3871 net $-14.03; SHIB n 48 win 0.3542 net $-25.27; SOL n 30 win 0.3333 net $-15.68; SUI n 36 win 0.5278 net $15.48; TRUMP n 37 win 0.3243 net $-23.51; UNI n 46 win 0.3478 net $-56.03; WIF n 22 win 0.4091 net $-11.83; XLM n 42 win 0.3095 net $-53.15; XRP n 40 win 0.4250 net $-13.20

**results.md › Slices (Block A + Block B trades, by entry fill time; descriptive, no p-values)**

| variant | full ten years n / win / net $ | 2022-2027 n / win / net $ | 2026 n / win / net $ |
|---|---|---|---|
| P-4h | 3125 / 0.3965 / -1791.66 | 2083 / 0.3778 / -1216.12 | 439 / 0.3303 / -238.23 |


</details>

<details><summary>Rows for this method in backtests/round2-2026-12/results-train-report.md</summary>

**results-train-report.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-4h | SCREEN | ok | 1788 | 0.4072 | -902.17 | -90.217 | -90.986 | -0.12116 (-2.315) | -6.189 (336) | 0.001998 | 0.000999 | 0.002997 | 0.038961 | 0.023976 | 0.000000 / 0.000000 | -0.003052 | FAIL |

**results-train-report.md › Block A (train)**

- P-4h [SCREEN; ok] FAIL: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G6_dsr76>=0.95. n 1788, mean net/trade on equity -0.001263, cluster t -6.189 (336 clusters), Holm12 0.023976, DSR76 0.000000; BTC/ETH/SOL: n 465, mean -0.000881, t -2.718 (242 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- P-4h: AAVE n 67 win 0.3881 net $-29.03; ADA n 52 win 0.4038 net $-19.13; APT n 24 win 0.2917 net $-7.86; ATOM n 89 win 0.3483 net $-63.93; AVAX n 53 win 0.4528 net $-0.51; BCH n 169 win 0.3609 net $-116.70; BTC n 185 win 0.4757 net $-145.92; DOGE n 75 win 0.3067 net $-52.37; DOT n 35 win 0.2571 net $-27.33; ETC n 169 win 0.4260 net $-81.69; ETH n 175 win 0.4743 net $-69.30; FIL n 74 win 0.2703 net $-63.16; HBAR n 19 win 0.3158 net $-5.54; LINK n 91 win 0.4725 net $-23.41; LTC n 178 win 0.4270 net $-89.32; NEAR n 22 win 0.4545 net $-1.89; SHIB n 54 win 0.3333 net $-24.03; SOL n 41 win 0.3659 net $-7.45; SUI n 8 win 0.2500 net $-3.76; UNI n 56 win 0.4821 net $-6.54; XLM n 95 win 0.4316 net $-22.81; XRP n 57 win 0.4386 net $-40.48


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
| P-4h, M-0040 | $784.18 / $1,144.43 / $951.20 / $1,497.45 | $275.98 / $126.44 / $52.49 / $49.84 | $771.90 / $1,119.77 / $929.32 / $1,462.12 | $293.32 / $157.69 / $75.95 / $84.12 | $231.97 / $34.35 / -$33.45* / -$92.55* | $170.61 / -$88.99* / -$142.86* / -$269.22* | $47.90 / -$335.68* / -$361.67* / -$622.55* | $569.43 / $712.74 / $568.28 / $879.12 | $538.75 / $651.06 / $513.58 / $790.79 | $477.39 / $527.72 / $404.17 / $614.12 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/round2-2026-12/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| P-4h | rule | $275.98 | $126.44 | $52.49 | $49.84 |
| P-4h | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| P-4h | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0040.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

The locked round-2 study kept summary JSON only (no per-trade rows; regime REPORT Dec 5). This split uses the per-trade log of the what-if backfill's re-simulation of the locked P-4h rules, unchanged, over the 10-year trailing window (2016-12-06 to 2026-12-06 16:00 MST; validated against the locked train counts, see `backtests/2026-12-06-what-if-1-5-10/results.md`). It is NOT the study's train/holdout. Source: `backtests/2026-12-06-what-if-1-5-10/outputs/trades-r2.csv`, window 10y, closed trades only (0 still open at the end left out). Rule: REGIME-RULE view 1, coin label on the fill day (UTC). Costs: Kraken-primary rule row as charged by the engine.

| rule | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| P-4h | Rising | 694 | +0.64% | -1.00% | 43.8% |  |
| P-4h | Sideways | 589 | +0.45% | -1.19% | 43.0% |  |
| P-4h | Falling | 724 | -0.26% | -1.90% | 36.6% |  |
| P-4h | Unlabeled | 108 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/ADDENDUM-2026-12-04-2150-results-md-condition-3-gaps.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-1-2026-12-04-PVETO-SIGNAL-LEVEL-BASE.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-2-2026-12-04-1320-O3-FIXES.md` | mentions 1 line(s): L9; e.g. “## 2. D2: volatility-matched deciles per block (file P, P-4h and P-1d primary control)” |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-3-2026-12-04-1325-TEN-YEAR-WINDOW.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-4-2026-12-04-1420-SPLIT-1700UTC-SNAPSHOT10Y.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-5-2026-12-04-2150-TWO-KEY-GUARD.md` |  |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-A-2026-12-04-signal-counts-and-power.md` | mentions 3 line(s): L18, L26, L51; e.g. “/ P-4h / 2756 / 2566 / 859 / 1047 / 350 / ok /” |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-B-2026-12-04-blockA-10y-counts-and-power.md` | mentions 2 line(s): L15, L23; e.g. “/ P-4h / 2,860 / 2,644 / 1,204 / 1,104.2 / 502.8 / ok / 2,566 / 859 / ok /” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | listed in the catalog (prereg_path); mentions 4 line(s): L21, L41, L92, L125; e.g. “/ P-4h entry, P-1d entry / SCREEN, BACKTEST-ONLY / same; never paper or live without the Owner's OK /” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions/2026-12-04-1241-lead-brain-pulse-backtest.md` | mentions 1 line(s): L3; e.g. “Round 2: the pulse entry variants (P-4h, P-1d) are allowed in backtests only. There is no paper or live use wi” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-evening-window-review.md` | mentions 1 line(s): L123; e.g. “Results in one paragraph: **all 9 variants FAIL on Block A and Block B; nothing passes any gate.** Block A (tr” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-clearance-check.md` | mentions 2 line(s): L31, L53; e.g. “/ 2 / vol deciles per block / MET (code-read; no dedicated test) / controls.vol_matched_entry takes cut points” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 4 line(s): L44, L51, L87, L102; e.g. “- **P-4h, P-1d, B1: path-contaminated only.** No earlier test used these rules.” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-prereg-review.md` | mentions 3 line(s): L60, L70, L86; e.g. “- Appendix A (train counts, signals only): W-1d 55 (expected holdout 22/16), W-1w 47 (19/10), F-1d 179 (73/45)” |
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
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train.tsv` | mentions 1 line(s): L8; e.g. “P-4h 2756 2566 859 ok 1046.9 350.5 0.6 8016.0 2756.0” |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/count_signals.run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/drafts/run_round2_v5.py` |  |
| ~2026-12-04 23:14 | Holdout lock | `backtests/round2-2026-12/results-holdout.LOCK` |  |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train-report.md` | mentions 3 line(s): L17, L27, L41; e.g. “/ P-4h / SCREEN / ok / 1788 / 0.4072 / -902.17 / -90.217 / -90.986 / -0.12116 (-2.315) / -6.189 (336) / 0.0019” |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Pp.txt` | mentions 2 line(s): L1, L2; e.g. “P-4h planted burst+drift {"variant": "P-4h", "block": "train", "n": 338, "mean_pf": 0.002717928888090829, "t_p” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ps.txt` | mentions 2 line(s): L1, L2; e.g. “P-4h planted STRONG (high-vol market) {"variant": "P-4h", "block": "train", "n": 359, "mean_pf": 0.00511891349” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wn.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ws.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-rest.txt` | mentions 4 line(s): L15, L16, L22, L23; e.g. “P-4h no-edge random walk (all code paths, draws=200) {"variant": "P-4h", "block": "train", "n": 191, "mean_pf"” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-engine.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-rest.txt` | mentions 4 line(s): L15, L16, L22, L23; e.g. “P-4h no-edge random walk (all code paths, draws=200) {"variant": "P-4h", "block": "train", "n": 191, "mean_pf"” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ps.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-engine.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/variants/VARIANT-P-pulse.md` | mentions 4 line(s): L1, L5, L7, L19; e.g. “# Round 2 variant spec P: pulse (P-4h entry, P-1d entry, P-veto)” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-04-pulse-set/PREREG.md` | mentions 1 line(s): L10; e.g. “- D3 Path contamination: round-2 P-4h and P-1d (candle pulse BUY: volume x3 + range x2 bullish burst) Block A ” |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.tsv` | mentions 1 line(s): L5; e.g. “P-4h 2860 2644 1204 1.0 ok 1104.2 502.8” |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-F-1d.csv` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-P-1d.csv` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-veto.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/INVENTORY.tsv` |  |
| ~2026-12-04 23:15 | Overseer review / clearance | `backtests/round2-2026-12/PLAN-DRAFT-for-review.md` | mentions 1 line(s): L8; e.g. “3 Pulse (volume/range burst from candles; trade-level Hawkes descriptive only on Kraken trades): P-4h entry, P” |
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
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.md` | listed in the catalog (results_path); mentions 7 line(s): L17, L27, L41, L56, L66, L80 (+1 more); e.g. “/ P-4h / SCREEN / ok / 1788 / 0.4072 / -902.17 / -90.217 / -90.986 / -0.12116 (-2.315) / -6.189 (336) / 0.0019” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-log-Pn.txt` | mentions 2 line(s): L1, L2; e.g. “P-4h burst, NO drift {"variant": "P-4h", "block": "train", "n": 328, "mean_pf": -0.0034946703740842714, "t_pf"” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-log-engine.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Pp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Ps.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-rest.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/` | 12 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-Pn.txt` | mentions 2 line(s): L1, L2; e.g. “P-4h burst, NO drift {"variant": "P-4h", "block": "train", "n": 328, "mean_pf": -0.0034946703740842714, "t_pf"” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-Pp.txt` | mentions 2 line(s): L1, L2; e.g. “P-4h planted burst+drift {"variant": "P-4h", "block": "train", "n": 338, "mean_pf": 0.002717928888090829, "t_p” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-run2-results.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Pn.txt` | mentions 2 line(s): L1, L2; e.g. “P-4h burst, NO drift {"variant": "P-4h", "block": "train", "n": 328, "mean_pf": -0.0026167385480223232, "t_pf"” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Pp.txt` | mentions 2 line(s): L1, L2; e.g. “P-4h planted burst+drift {"variant": "P-4h", "block": "train", "n": 339, "mean_pf": 0.002557509688252145, "t_p” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Ps.txt` | mentions 2 line(s): L1, L2; e.g. “P-4h planted STRONG (high-vol market) {"variant": "P-4h", "block": "train", "n": 358, "mean_pf": 0.00532971458” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Wn.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Wp.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Ws.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-engine.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-rest.txt` | mentions 4 line(s): L15, L16, L22, L23; e.g. “P-4h no-edge random walk (all code paths, draws=200) {"variant": "P-4h", "block": "train", "n": 192, "mean_pf"” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-v4.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wn.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-rest.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-v4.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-results.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/variants/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md` | mentions 2 line(s): L17, L30; e.g. “- Primary statistic: mean net return on equity at entry per shadow trade; primary p = volatility-matched rando” |
| ~2026-12-04 23:15 | Chart | `findings/pulse/charts/` | 2 chart files in this folder; none is named for P-4h (charts are per study) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/round2-2026-12/run-logs/` | 9 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-pulse-set-review.md` | mentions 2 line(s): L28, L53; e.g. “1. **Round-2 P-4h/P-1d contamination.** DISCLOSED as PREREG D3 (the builder viewed round-2 Block A and Block B” |
| ~2026-12-05 12:27 | Results | `backtests/2026-12-04-pulse-set/results.md` | mentions 1 line(s): L7; e.g. “- (a) Path contamination: the builder viewed round-2 P-4h/P-1d Block A and Block B outcomes before writing the” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-sa-results-review.md` | mentions 1 line(s): L4; e.g. “Train: shorts lose hard: S1 -98.9% (t -10.7), V1 -98.2%, V3 -98.8%, V4 -84.1%, F-4h -87.0%, P-4h -82.4%. Best:” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 2 line(s): L125, L127; e.g. “### M-0040 Volume-and-range burst, 4-hour” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L281; e.g. “### M-0040 Volume-and-range burst, 4-hour” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 15:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L317` | cb5 HARNESS FILE HASHES (backtests/_harness: hx_core, hx_gates, hx_guard, hx_pool, hx_synth, r2_stats_copy, selftest, README, tests/CONTROLS-FROZEN.json, calibration log, (sha 5eed63b3beba) |
| ~2026-12-06 17:31 | Study file | `backtests/round2-2026-12/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 3 line(s): L42, L45, L77; e.g. “/ P-4h (M-0040) / $275.98 / $501.81 / $126.44 / $634.90 / $52.49 / $933.32 / $49.84 / $59,554.13 / 495/1169/15” |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/round2-2026-12/code/` | 27 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L146; e.g. “- **How we test it:** Backtest only, as a skip filter and as candle-based volume bursts (round 2: P-4h, P-1d, ” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L565, L760, L773, L775, L1261; e.g. “/ Pulse / Volume-and-range burst, 4-hour (P-4h) / FAILED / Descriptive full span (A+B, not a pass): −$1,791.66” |

Trail size: 130 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×6; Appendix A (counts) ×2; Chart ×1; Code lock / hashes ×2; Counts (Appendix A input) ×12; Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×3; Overseer review / clearance ×7; PREREG / plan ×2; PREREG-LOG row ×18; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×8; Results ×7; SOURCES.md line ×1; Self-test ×39; Study file ×8; Study folder (grouped) ×7.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
