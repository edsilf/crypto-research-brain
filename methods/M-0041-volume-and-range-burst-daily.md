# M-0041 Volume-and-range burst, daily

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **tested**

## CFO's note

This is the same volume-and-range burst rule on daily bars, so it trades less often. The idea is that a daily burst might be more meaningful than a 4-hour one. It made money on the earlier stretch (about +$194 on 334 trades) but that profit did not repeat later (about −$137 on 221 trades), and it failed the check that asks the result to survive double fees. Across both stretches it was only slightly ahead (about +$57), which is not a passing result. Training profit that fades on the later period is what we saw here.

| Field | Detail |
|---|---|
| Also known as | P-1d |
| What it is | Round 2 candle-proxy pulse on daily bars. |
| Where the idea came from | Pulse / volume-buying claims, daily variant. |
| Suggested by | Team Round 2 design |
| Pre-registered / locked | Round 2 prereg 2026-12-04 |
| Run dates | Round 2 finished 9:42 PM MST, Dec 4, 2026 |
| PREREG file(s) | backtests/round2-2026-12/PREREG-round2-2026-12-04.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** at-risk (FINDINGS label on the holdout)
- **In plain words:** Training profit did not repeat on the holdout and failed the 2× fees gate. Train: +$194.47 on 334 trades. Holdout: −$137.26 on 221 trades. Descriptive full span (A+B, not a pass): +$57.21. Holdout label INFO-ONLY (train was SCREEN). Backtest only.
- **On disk now (backtests/round2-2026-12):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/round2-2026-12/results.md; backtests/round2-2026-12/WHAT-IF-1-5-10.md
- **Charts:** findings/pulse/charts/
- **Related methods / re-tests:** [M-0040](M-0040-volume-and-range-burst-4-hour.md) Volume-and-range burst, 4-hour (tested); [M-0043](M-0043-volume-spike-while-price-holds.md) Volume spike while price holds (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0041-T1:** changes more than timing — not a pure timing variant: Volume only 2.5x, 2.2R target
- **M-0041-T2:** changes more than timing — not a pure timing variant: Volume 1.5x median 20 days
- **M-0041-T3:** changes more than timing — not a pure timing variant: Close above 20-bar high; exit below 10-bar low

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/round2-2026-12/results.md</summary>

**results.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-1d | SCREEN | AT-RISK | 334 | 0.5000 | 194.47 | 19.447 | -15.291 | 0.02439 (0.466) | 1.339 (119) | 0.007992 | 0.002997 | 0.009990 | 0.906094 | 0.087912 | 0.000000 / 0.000000 | -0.000074 | FAIL |

**results.md › Block A (train)**

- P-1d [SCREEN; AT-RISK] FAIL: failed G2_t>3; not robust to cost doubling; failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 334, mean net/trade on equity 0.000564, cluster t 1.339 (119 clusters), Holm12 0.087912, DSR76 0.000000; BTC/ETH/SOL: n 62, mean 0.001729, t 2.319 (45 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- P-1d: AAVE n 11 win 0.4545 net $-0.40; ADA n 14 win 0.4286 net $-10.93; APT n 5 win 0.6000 net $10.22; ATOM n 15 win 0.3333 net $-32.90; AVAX n 8 win 0.6250 net $19.41; BCH n 32 win 0.5312 net $34.09; BTC n 24 win 0.6250 net $55.23; DOGE n 19 win 0.3684 net $-32.37; DOT n 6 win 0.5000 net $3.79; ETC n 35 win 0.5429 net $59.19; ETH n 28 win 0.5714 net $27.46; FIL n 13 win 0.5385 net $21.22; HBAR n 6 win 0.3333 net $-9.94; LINK n 17 win 0.5294 net $8.19; LTC n 31 win 0.5484 net $40.26; NEAR n 4 win 0.2500 net $-7.30; SHIB n 14 win 0.2857 net $-19.55; SOL n 8 win 0.7500 net $43.34; SUI n 3 win 0.3333 net $-4.49; UNI n 10 win 0.6000 net $12.21; XLM n 20 win 0.4000 net $-19.72; XRP n 11 win 0.4545 net $-2.54

**results.md › Block B (holdout, INFORMATION-ONLY)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-1d | INFORMATION-ONLY (Block B fully seen) | AT-RISK | 221 | 0.3846 | -137.26 | -13.726 | -20.222 | -0.03571 (-0.682) | -1.183 (58) | 0.047952 | 0.006993 | 0.031968 | 0.848152 | 0.527473 | 0.000000 / 0.000000 | -0.001251 | FAIL |

**results.md › Block B (holdout, INFORMATION-ONLY)**

- P-1d [INFORMATION-ONLY (Block B fully seen); AT-RISK] info-only: failed G2_t>3; net <= 0 at pass/fail cost (and not robust to cost doubling); failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 221, mean net/trade on equity -0.000630, cluster t -1.183 (58 clusters), Holm12 0.527473, DSR76 0.000000; BTC/ETH/SOL: n 19, mean 0.000977, t 0.757 (13 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block B fully seen
- P-1d: AAVE n 13 win 0.2308 net $-23.35; ADA n 10 win 0.4000 net $-9.89; APT n 12 win 0.1667 net $-36.25; ATOM n 6 win 0.1667 net $-14.87; AVAX n 8 win 0.3750 net $-5.09; BCH n 12 win 0.3333 net $-15.50; BONK n 13 win 0.2308 net $-28.84; BTC n 5 win 0.6000 net $13.63; DOGE n 14 win 0.5714 net $16.61; DOT n 6 win 0.3333 net $0.91; ETC n 14 win 0.3571 net $-20.18; ETH n 3 win 0.6667 net $8.50; FIL n 11 win 0.5455 net $8.96; HBAR n 12 win 0.5000 net $4.14; LINK n 2 win 1.0000 net $12.25; LTC n 5 win 0.6000 net $1.99; NEAR n 7 win 0.2857 net $-11.50; PEPE n 8 win 0.2500 net $-15.72; POL n 5 win 0.6000 net $11.09; SHIB n 8 win 0.6250 net $19.39; SOL n 3 win 0.0000 net $-17.48; SUI n 7 win 0.7143 net $23.79; TRUMP n 9 win 0.2222 net $-21.42; UNI n 9 win 0.3333 net $-11.46; WIF n 6 win 0.1667 net $-19.08; XLM n 9 win 0.3333 net $-9.93; XRP n 4 win 0.5000 net $2.06

**results.md › Slices (Block A + Block B trades, by entry fill time; descriptive, no p-values)**

| variant | full ten years n / win / net $ | 2022-2027 n / win / net $ | 2026 n / win / net $ |
|---|---|---|---|
| P-1d | 555 / 0.4541 / 57.21 | 349 / 0.4069 / -158.93 | 73 / 0.3425 / -75.26 |


</details>

<details><summary>Rows for this method in backtests/round2-2026-12/results-train-report.md</summary>

**results-train-report.md › Block A (train)**

| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-1d | SCREEN | AT-RISK | 334 | 0.5000 | 194.47 | 19.447 | -15.291 | 0.02439 (0.466) | 1.339 (119) | 0.007992 | 0.002997 | 0.009990 | 0.906094 | 0.087912 | 0.000000 / 0.000000 | -0.000074 | FAIL |

**results-train-report.md › Block A (train)**

- P-1d [SCREEN; AT-RISK] FAIL: failed G2_t>3; not robust to cost doubling; failed G4_holm12<0.05; failed G5 (not every control p <= 0.05); failed G6_dsr76>=0.95. n 334, mean net/trade on equity 0.000564, cluster t 1.339 (119 clusters), Holm12 0.087912, DSR76 0.000000; BTC/ETH/SOL: n 62, mean 0.001729, t 2.319 (45 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- P-1d: AAVE n 11 win 0.4545 net $-0.40; ADA n 14 win 0.4286 net $-10.93; APT n 5 win 0.6000 net $10.22; ATOM n 15 win 0.3333 net $-32.90; AVAX n 8 win 0.6250 net $19.41; BCH n 32 win 0.5312 net $34.09; BTC n 24 win 0.6250 net $55.23; DOGE n 19 win 0.3684 net $-32.37; DOT n 6 win 0.5000 net $3.79; ETC n 35 win 0.5429 net $59.19; ETH n 28 win 0.5714 net $27.46; FIL n 13 win 0.5385 net $21.22; HBAR n 6 win 0.3333 net $-9.94; LINK n 17 win 0.5294 net $8.19; LTC n 31 win 0.5484 net $40.26; NEAR n 4 win 0.2500 net $-7.30; SHIB n 14 win 0.2857 net $-19.55; SOL n 8 win 0.7500 net $43.34; SUI n 3 win 0.3333 net $-4.49; UNI n 10 win 0.6000 net $12.21; XLM n 20 win 0.4000 net $-19.72; XRP n 11 win 0.4545 net $-2.54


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
| P-1d, M-0041 | $969.24 / $968.78 / $1,035.68 / $1,413.27 | $916.43 / $854.39 / $820.17 / $1,007.28 | $967.96 / $966.01 / $1,030.44 / $1,403.39 | $918.16 / $857.92 / $826.30 / $1,018.06 | $911.78 / $844.07 / $800.12 / $968.66 | $905.39 / $830.21 / $773.95 / $919.25 | $892.62 / $802.49 / $721.60 / $820.45 | $946.89 / $920.28 / $944.07 / $1,240.36 | $943.70 / $913.35 / $930.99 / $1,215.66 | $937.31 / $899.49 / $904.81 / $1,166.26 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/round2-2026-12/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| P-1d | rule | $916.43 | $854.39 | $820.17 | $1,007.28 |
| P-1d | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| P-1d | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0041.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

The locked round-2 study kept summary JSON only (no per-trade rows; regime REPORT Dec 5). This split uses the per-trade log of the what-if backfill's re-simulation of the locked P-1d rules, unchanged, over the 10-year trailing window (2016-12-06 to 2026-12-06 16:00 MST; validated against the locked train counts, see `backtests/2026-12-06-what-if-1-5-10/results.md`). It is NOT the study's train/holdout. Source: `backtests/2026-12-06-what-if-1-5-10/outputs/trades-r2.csv`, window 10y, closed trades only (3 still open at the end left out). Rule: REGIME-RULE view 1, coin label on the fill day (UTC). Costs: Kraken-primary rule row as charged by the engine.

| rule | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| P-1d | Rising | 245 | +0.47% | -1.17% | 42.9% |  |
| P-1d | Sideways | 135 | +2.52% | +0.86% | 52.6% |  |
| P-1d | Falling | 151 | -0.68% | -2.32% | 41.1% |  |
| P-1d | Unlabeled | 28 | | | | first 91 days of a coin or after the label file ends (2026-12-03) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/ADDENDUM-2026-12-04-2150-results-md-condition-3-gaps.md` | mentions 1 line(s): L6; e.g. “- Conditions 4 disclosures (split moved to 2024-01-01 17:00 UTC at 14:16 MST after the ten-year lookback outco” |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-1-2026-12-04-PVETO-SIGNAL-LEVEL-BASE.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-2-2026-12-04-1320-O3-FIXES.md` | mentions 1 line(s): L9; e.g. “## 2. D2: volatility-matched deciles per block (file P, P-4h and P-1d primary control)” |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-3-2026-12-04-1325-TEN-YEAR-WINDOW.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-4-2026-12-04-1420-SPLIT-1700UTC-SNAPSHOT10Y.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-5-2026-12-04-2150-TWO-KEY-GUARD.md` |  |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-A-2026-12-04-signal-counts-and-power.md` | mentions 3 line(s): L19, L25, L50; e.g. “/ P-1d / 446 / 380 / 147 / 155 / 60 / AT-RISK /” |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-B-2026-12-04-blockA-10y-counts-and-power.md` | mentions 2 line(s): L16, L23; e.g. “/ P-1d / 538 / 454 / 231 / 189.6 / 96.5 / AT-RISK / 380 / 147 / AT-RISK /” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | listed in the catalog (prereg_path); mentions 4 line(s): L21, L41, L92, L125; e.g. “/ P-4h entry, P-1d entry / SCREEN, BACKTEST-ONLY / same; never paper or live without the Owner's OK /” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions/2026-12-04-1241-lead-brain-pulse-backtest.md` | mentions 1 line(s): L3; e.g. “Round 2: the pulse entry variants (P-4h, P-1d) are allowed in backtests only. There is no paper or live use wi” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-evening-window-review.md` | mentions 1 line(s): L123; e.g. “Results in one paragraph: **all 9 variants FAIL on Block A and Block B; nothing passes any gate.** Block A (tr” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-clearance-check.md` | mentions 1 line(s): L53; e.g. “R = 1067.58 / 2556.42 = 0.41761; ceil(100/R) = 240. Checked. UNDERPOWERED-BY-COUNT: W-1d (69), W-1w (30), F-1d” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 4 line(s): L44, L51, L87, L102; e.g. “- **P-4h, P-1d, B1: path-contaminated only.** No earlier test used these rules.” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-prereg-review.md` | mentions 4 line(s): L58, L60, L70, L86; e.g. “**R-3. Underpowered variants (W-1d, W-1w, F-1d, F-1w; P-1d at risk): ACCEPT; the rule is mechanical.**” |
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
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train.tsv` | mentions 1 line(s): L9; e.g. “P-1d 446 380 147 AT-RISK 155.0 60.0 0.1 1030.0 446.0” |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/count_signals.run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/drafts/run_round2_v5.py` |  |
| ~2026-12-04 23:14 | Holdout lock | `backtests/round2-2026-12/results-holdout.LOCK` |  |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train-report.md` | mentions 4 line(s): L18, L28, L42, L49; e.g. “/ P-1d / SCREEN / AT-RISK / 334 / 0.5000 / 194.47 / 19.447 / -15.291 / 0.02439 (0.466) / 1.339 (119) / 0.00799” |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Pp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ps.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wn.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ws.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-rest.txt` | mentions 4 line(s): L17, L18, L22, L23; e.g. “P-1d no-edge random walk (all code paths, draws=200) {"variant": "P-1d", "block": "train", "n": 0, "mean_pf": ” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-engine.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/selftest-log-rest.txt` | mentions 4 line(s): L17, L18, L22, L23; e.g. “P-1d no-edge random walk (all code paths, draws=200) {"variant": "P-1d", "block": "train", "n": 0, "mean_pf": ” |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ps.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-engine.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/variants/VARIANT-P-pulse.md` | mentions 4 line(s): L1, L5, L7, L19; e.g. “# Round 2 variant spec P: pulse (P-4h entry, P-1d entry, P-veto)” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-04-pulse-set/PREREG.md` | mentions 1 line(s): L10; e.g. “- D3 Path contamination: round-2 P-4h and P-1d (candle pulse BUY: volume x3 + range x2 bullish burst) Block A ” |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.tsv` | mentions 1 line(s): L6; e.g. “P-1d 538 454 231 0.2 AT-RISK 189.6 96.5” |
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
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.md` | listed in the catalog (results_path); mentions 8 line(s): L18, L28, L42, L57, L67, L81 (+2 more); e.g. “/ P-1d / SCREEN / AT-RISK / 334 / 0.5000 / 194.47 / 19.447 / -15.291 / 0.02439 (0.466) / 1.339 (119) / 0.00799” |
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
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-rest.txt` | mentions 4 line(s): L17, L18, L22, L23; e.g. “P-1d no-edge random walk (all code paths, draws=200) {"variant": "P-1d", "block": "train", "n": 0, "mean_pf": ” |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-v4.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wn.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-rest.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-v4.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-results.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/variants/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md` | mentions 1 line(s): L30; e.g. “- P-4h, P-1d, W-1w, B1: the historical block (holdout) is a screen. Promotion to paper needs forward data meet” |
| ~2026-12-04 23:15 | Chart | `findings/pulse/charts/` | 2 chart files in this folder; none is named for P-1d (charts are per study) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/round2-2026-12/run-logs/` | 9 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-pulse-set-review.md` | mentions 2 line(s): L28, L53; e.g. “1. **Round-2 P-4h/P-1d contamination.** DISCLOSED as PREREG D3 (the builder viewed round-2 Block A and Block B” |
| ~2026-12-05 12:27 | Results | `backtests/2026-12-04-pulse-set/results.md` | mentions 1 line(s): L7; e.g. “- (a) Path contamination: the builder viewed round-2 P-4h/P-1d Block A and Block B outcomes before writing the” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-sa-results-review.md` | mentions 1 line(s): L4; e.g. “Train: shorts lose hard: S1 -98.9% (t -10.7), V1 -98.2%, V3 -98.8%, V4 -84.1%, F-4h -87.0%, P-4h -82.4%. Best:” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 2 line(s): L140, L142; e.g. “### M-0041 Volume-and-range burst, daily” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L293; e.g. “### M-0041 Volume-and-range burst, daily” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 15:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L317` | cb5 HARNESS FILE HASHES (backtests/_harness: hx_core, hx_gates, hx_guard, hx_pool, hx_synth, r2_stats_copy, selftest, README, tests/CONTROLS-FROZEN.json, calibration log, (sha 5eed63b3beba) |
| ~2026-12-06 17:31 | Study file | `backtests/round2-2026-12/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 3 line(s): L43, L45, L76; e.g. “/ P-1d (M-0041) / $916.43 / $501.81 / $854.39 / $634.90 / $820.17 / $933.32 / $1,007.28 / $59,554.13 / 73/186/” |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/round2-2026-12/code/` | 27 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L146; e.g. “- **How we test it:** Backtest only, as a skip filter and as candle-based volume bursts (round 2: P-4h, P-1d, ” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 8 line(s): L61, L448, L566, L760, L773, L775 (+2 more); e.g. “- Round 2 (one way of testing phi, Fibonacci, and pulse) finished at 9:42 PM MST on Dec 4, 2026. Every histori” |

Trail size: 128 items. FINDINGS.md conclusion IDs mentioning this method: C-20.

By type: Amendment / addendum ×6; Appendix A (counts) ×2; Chart ×1; Code lock / hashes ×2; Counts (Appendix A input) ×12; Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×3; Overseer review / clearance ×7; PREREG / plan ×2; PREREG-LOG row ×18; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×8; Results ×7; SOURCES.md line ×1; Self-test ×37; Study file ×8; Study folder (grouped) ×7.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
