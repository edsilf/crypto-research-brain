# M-0043 Volume spike while price holds

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **tested**

## CFO's note

This rule looks for a volume spike while the price itself is holding steady, on 4-hour and daily bars. The idea is that heavy trading without a big price change might precede a later move. The 4-hour version lost about half the stake after fees in both stretches (about −50% earlier and −49% later); before fees, the later 4-hour stretch was slightly positive. The daily version was slightly ahead but had too few trades to tell (67 earlier, 74 later). Overall, this hasn't passed so far, and costs mattered on the 4-hour book.

| Field | Detail |
|---|---|
| Also known as | PULSE-VOLSPIKE; VS-4h; VS-1d |
| What it is | Pulse-set design: a volume spike while price holds, on 4-hour and daily bars. |
| Where the idea came from | Queued pulse design approved Dec 4, 2026, then locked as the pulse-set. |
| Suggested by | the Owner, Dec 4, 2026, 9:30–9:33 PM MST |
| Pre-registered / locked | PREREG 06e49df5ac8c; CODE LOCK v2 6af7c1f7 at 11:37 MST Dec 5; O3 cleared 11:41; Lead Brain key 11:44 |
| Run dates | Train 11:43 AM to about 12:03 PM MST, holdout (one-shot) about 12:03 to 12:22 PM MST, results.md regenerated 12:27 PM MST, Dec 5, 2026 |
| PREREG file(s) | backtests/2026-12-04-pulse-set/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** VS-1d underpowered (train n=67, holdout n=74); VS-4h n=545 / 517
- **In plain words:** Train and holdout both done. Kraken pass/fail book. VS-4h: train 545 trades, return -50.17%, cluster t -4.44; holdout 517 trades, return -48.88%, mean net/trade -0.126%, cluster t -3.76 (before costs the holdout mean is +0.034%/trade, t 0.99; at double cost -0.299%/trade). Binance.US-fee sensitivity row for the holdout is +0.026%/trade (t 0.74, sensitivity only, never a verdict row). VS-1d: train 67 trades, +13.33%; holdout 74 trades, +1.47%; both INSUFFICIENT SAMPLE, so neither evidence for nor against. 0 of 8 pulse variants pass the edge bar.
- **On disk now (backtests/2026-12-04-pulse-set):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-pulse-set/results.md; results-train.json; backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0040](M-0040-volume-and-range-burst-4-hour.md) Volume-and-range burst, 4-hour (tested); [M-0041](M-0041-volume-and-range-burst-daily.md) Volume-and-range burst, daily (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-04-pulse-set/results.md</summary>

**results.md › TRAIN block (tuning window; SCREEN) › Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)**

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VS-4h | 545 | 0.411009 | -50.17% | -52.31% | -1.44199 | -4.4431 (205) | -0.00124992 | 0.0839161 | 0.032967 | 0.038961 | 0.503497 | 2.99497e-13 | 3.56846e-24 | 2.81039e-25 | 1.98334e-25 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| VS-1d | 67 | 0.61194 | 13.33% | -2.753% | 0.860568 | 2.66839 (40) | 0.00188996 | 0.000999001 | 0.000999001 | 0.000999001 | 0.00799201 | 0.246792 | 0.000292326 | 0.000118838 | 0.000104783 | INSUFFICIENT SAMPLE (n=67), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |

**results.md › TRAIN block (tuning window; SCREEN) › Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)**

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| VS-4h | 0.000248588 (t 0.862138, n 546) | -0.00124992 (t -4.4431, n 545) | -0.00273577 (t -9.22933, n 545) | -0.000575379 (t -2.01816, n 546) | 0.000160916 (t 0.555656, n 545) | 9.57909e-05 (t 0.331025, n 545) | -0.000424435 (t -1.47985, n 545) | -0.00108814 (t -3.83788, n 545) |
| VS-1d | 0.00245774 (t 3.38676, n 67) | 0.00188996 (t 2.66839, n 67) | 0.00132217 (t 1.90655, n 67) | 0.00216903 (t 3.02631, n 67) | 0.00243415 (t 3.3559, n 67) | 0.00241056 (t 3.32499, n 67) | 0.00221355 (t 3.08418, n 67) | 0.00196936 (t 2.77293, n 67) |

**results.md › TRAIN block (tuning window; SCREEN) › Secondaries, bootstrap, skips (C7)**

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| VS-4h | 76, -0.00231638, -3.59338 | 343, -0.00127561, -3.5585 | [-0.0017940507827215251, -0.0006908549083919359] | 641 | {"coin_open": 25, "cooldown": 52, "cap_skipped": 13, "daily_stop_block": 5} | 1 |
| VS-1d | 9, 0.00186147, 0.83689 | 42, 0.0016468, 1.96204 | [0.0005337407494791262, 0.003364176915788533] | 77 | {"cooldown": 7, "cap_skipped": 2, "coin_open": 1} | 0 |

**results.md › TRAIN block (tuning window; SCREEN) › Verdict lines (as built by the locked code)**

- VS-4h [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 545, mean net/trade -0.001249917148664388, cluster t -4.443104916996354 (205 clusters), Holm8 0.5034965034965035, DSR219 3.568460792991481e-24; BTC/ETH/SOL: n 76, mean -0.002316375146113278, t -3.5933796809911005 (59 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- VS-1d [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G1_n>=100, G2_cluster_t>3, G6_dsr219>=0.95. n 67, mean net/trade 0.0018899551212545333, cluster t 2.6683873681546717 (40 clusters), Holm8 0.007992007992007992, DSR219 0.00029232583230890465; BTC/ETH/SOL: n 9, mean 0.0018614677063270634, t 0.8368900243264245 (8 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)**

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VS-4h | 517 | 0.410058 | -48.88% | -50.38% | -2.04985 | -3.75873 (145) | -0.00125982 | 0.003996 | 0.000999001 | 0.000999001 | 0.027972 | 4.18136e-13 | 1.5971e-26 | 6.51471e-28 | 4.1975e-28 | gates not met: G3_net>0_pf_and_2x, G6_dsr330>=0.95 (binding) |
| VS-1d | 74 | 0.459459 | 1.47% | -5.783% | 0.148795 | 0.289292 (34) | 0.000223884 | 0.002997 | 0.004995 | 0.004995 | 0.023976 | 0.000146387 | 3.71426e-13 | 3.82511e-14 | 2.79256e-14 | INSUFFICIENT SAMPLE (n=74), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)**

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| VS-4h | 0.000338861 (t 0.98576, n 516) | -0.00125982 (t -3.75873, n 517) | -0.00298585 (t -8.79263, n 516) | -0.000458049 (t -1.35869, n 516) | 0.000255753 (t 0.744836, n 516) | 0.000172645 (t 0.503313, n 516) | -0.000337732 (t -0.991102, n 516) | -0.000970829 (t -2.93022, n 518) |
| VS-1d | 0.000787065 (t 1.01326, n 74) | 0.000223884 (t 0.289292, n 74) | -0.000339297 (t -0.439239, n 74) | 0.000496537 (t 0.640483, n 74) | 0.000755558 (t 0.972597, n 74) | 0.000724052 (t 0.93193, n 74) | 0.000548493 (t 0.707501, n 74) | 0.000309921 (t 0.400418, n 74) |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Secondaries, bootstrap, skips (C7)**

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| VS-4h | 58, -0.000513258, -0.577306 | 323, -0.00117854, -2.60706 | [-0.0019351547926679644, -0.0006125005810783357] | 641 | {"coin_open": 27, "cooldown": 46, "cap_skipped": 46, "daily_stop_block": 3} | 2 |
| VS-1d | 2, 0.00147598, 0.809246 | 45, 0.000191362, 0.223108 | [-0.0012891619446953513, 0.0017888474809537357] | 88 | {"coin_open": 6, "cooldown": 3, "cap_skipped": 5} | 0 |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Verdict lines (as built by the locked code)**

- VS-4h [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 517, mean net/trade -0.001259818154334723, cluster t -3.758733899344334 (145 clusters), Holm8 0.027972027972027972, DSR219 1.5971011908549044e-26; BTC/ETH/SOL: n 58, mean -0.0005132579253811471, t -0.5773063032880313 (43 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- VS-1d [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G1_n>=100, G2_cluster_t>3, G3_net>0_pf_and_2x, G6_dsr219>=0.95 (not robust to cost doubling). n 74, mean net/trade 0.0002238836215409121, cluster t 0.28929226370395594 (34 clusters), Holm8 0.023976023976023976, DSR219 3.7142642154785887e-13; BTC/ETH/SOL: n 2, mean 0.0014759802376231469, t 0.809246004603985 (2 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified

**results.md › Descriptive slices (Kraken pf row only; no bus_tt; not verdict rows)**

| variant | slice | n | win rate | total return | max drawdown | Sharpe ann |
|---|---|---|---|---|---|---|
| VS-4h | full_ten_years | 1061 | 0.409991 | -74.44% | -75.43% | -1.63833 |
| VS-4h | 2022_2027 | 814 | 0.395577 | -70.79% | -71.4% | -2.32091 |
| VS-4h | 2026_only | 187 | 0.352941 | -31.25% | -33.64% | -3.10508 |
| VS-1d | full_ten_years | 141 | 0.531915 | 14.99% | -5.783% | 0.528135 |
| VS-1d | 2022_2027 | 107 | 0.514019 | 8.513% | -5.783% | 0.483586 |
| VS-1d | 2026_only | 31 | 0.354839 | -3.188% | -4.589% | -0.736855 |

**results.md › Notes added by hand after generation (not produced by make_report.py)**

- VS-4h holdout: Kraken-cost mean net/trade is negative (-0.00125982, cluster t -3.75873) while C1/C2/C3 p are 0.003996 / 0.000999 / 0.000999. The controls are one-sided "control mean >= observed" tests, so the controls did even worse than VS-4h at the same cost. VS-4h therefore beats random entry but not zero. Its gross mean (before cost) is positive in train (0.000248588, t 0.862138) and is shown in the cost-row table for holdout.


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 3 methods, so its rows are keyed by strategy cell, not by method ID.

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
| VS-1d, M-0043 | $990.45 / $1,027.75 / $1,155.25 / $1,241.89 | $970.01 / $990.89 / $1,087.25 / $1,152.16 | $989.96 / $1,026.86 / $1,153.59 / $1,239.70 | $970.83 / $992.16 / $1,089.02 / $1,154.40 | $968.37 / $987.71 / $1,080.74 / $1,143.46 | $965.92 / $983.26 / $1,072.46 / $1,132.52 | $961.01 / $974.36 / $1,055.90 / $1,110.65 | $981.87 / $1,012.18 / $1,126.27 / $1,203.61 | $980.64 / $1,009.96 / $1,122.13 / $1,198.14 | $978.19 / $1,005.51 / $1,113.85 / $1,187.20 |
| VS-4h, M-0043 | $957.45 / $1,113.66 / $1,028.72 / $1,164.98 | $660.26 / $534.92 / $281.23 / $246.07 | $950.26 / $1,099.59 / $1,010.46 / $1,142.50 | $669.78 / $551.00 / $298.31 / $265.88 | $633.82 / $480.67 / $207.01 / $153.49 | $597.86 / $410.33 / $115.71 / $41.10 | $525.95 / $269.67 / -$66.89* / -$183.67* | $831.59 / $867.49 / $709.17 / $771.62 | $813.61 / $832.33 / $663.52 / $715.43 | $777.66 / $762.00 / $572.22 / $603.04 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| VS-4h | rule | $660.26 | $534.92 | $281.23 | $246.07 |
| VS-4h | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| VS-4h | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| VS-1d | rule | $970.01 | $990.89 | $1,087.25 | $1,152.16 |
| VS-1d | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| VS-1d | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-04-pulse-set/results-regimes.md`, section "Market conditions split, descriptive only, not gated; no verdict change" (descriptive only; quoted as written). Set-wide: this study folder serves several methods.


Set: `2026-12-04-pulse-set`. Written 2026-12-05 12:58 PM MST. Report-layer only: this file reads saved per-trade outputs. No strategy was re-run and the holdout was not re-run. Verdicts in `results.md` are unchanged.

Rule: `findings/market-regimes/REGIME-RULE.md` (View 1: trailing 90-day mood of the coin itself). Rule file sha256 `eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225`.

- Price source: `raw/history10y/1d/<COIN>.parquet` (Coinbase daily closes; placeholder bars dropped).
- For coin C on UTC day D: R = close(D-1) / close(D-91) - 1 (closes up to the day before D).
- Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%.
- A trade gets the label of its own coin on its entry day (UTC date of the entry timestamp).
- Gross = return on the trade's own position size, before costs. Net = after the Kraken primary cost the backtest itself charged.
- Per-trade mean = average of those position-size returns. Regime total = those trades compounded on account equity (trade P&L / equity at entry), as if only those trades happened. Overlaps are ignored, so totals are a rough guide; means are the cleaner comparison.
- Win rate gross = share of trades with gross return > 0. Win rate net = share with net return > 0 (after Kraken costs).
- Cells with fewer than 30 trades are marked "too few to judge". Numbers in those cells are still the measured values, not estimates.
- Percentages in the tables are shown to 4 decimal places; full-precision values are in the stats CSV. Counts are exact integers.

Measured trades in the per-trade CSV: 2854.

## Not measured

- PULSE-TAKER (TK-4h, TK-1d) is not measured: no taker trade files were written in this run (no data/taker/MANIFEST.tsv; TK was already marked NOT MEASURED in results.md).

## Main table (top-line variants)

### Train (Block A)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| VS-4h | Rising | 146 | 67/146 (0.458904) | 62/146 (0.424658) | 0.7926% | -0.8451% | 2.9234% | -13.2854% |  |
| VS-4h | Sideways | 155 | 75/155 (0.483871) | 68/155 (0.438710) | 0.8772% | -0.7665% | 18.0856% | -10.0836% |  |
| VS-4h | Falling | 202 | 81/202 (0.400990) | 74/202 (0.366337) | -0.9802% | -2.6024% | -8.4273% | -34.4897% |  |
| VS-1d | Rising | 16 | 9/16 (0.562500) | 9/16 (0.562500) | 6.8310% | 5.1497% | 2.2082% | 1.3794% | too few to judge |
| VS-1d | Sideways | 23 | 16/23 (0.695652) | 16/23 (0.695652) | 8.5914% | 6.8972% | 9.2005% | 7.3305% | too few to judge |
| VS-1d | Falling | 19 | 9/19 (0.473684) | 9/19 (0.473684) | -0.5237% | -2.1637% | 0.7812% | -0.0727% | too few to judge |
| QL-4h | Rising | 36 | 20/36 (0.555556) | 20/36 (0.555556) | 2.0168% | 0.3678% | 6.1886% | 0.3787% |  |
| QL-4h | Sideways | 29 | 14/29 (0.482759) | 14/29 (0.482759) | 0.7935% | -0.8470% | 2.5282% | -3.1820% | too few to judge |
| QL-4h | Falling | 30 | 12/30 (0.400000) | 12/30 (0.400000) | -0.6249% | -2.2517% | -0.0561% | -5.9363% |  |
| QL-1d | Rising | 5 | 1/5 (0.200000) | 1/5 (0.200000) | -11.1496% | -12.7056% | -1.2499% | -1.5293% | too few to judge |
| QL-1d | Sideways | 5 | 2/5 (0.400000) | 2/5 (0.400000) | 1.0657% | -0.5629% | -0.0094% | -0.3616% | too few to judge |
| QL-1d | Falling | 1 | 1/1 (1.000000) | 1/1 (1.000000) | 21.9922% | 20.1298% | 0.7500% | 0.6865% | too few to judge |
| DV-4h | Rising | 106 | 41/106 (0.386792) | 39/106 (0.367925) | 0.2293% | -1.4055% | -1.9351% | -16.0308% |  |
| DV-4h | Sideways | 125 | 56/125 (0.448000) | 50/125 (0.400000) | 0.8974% | -0.7543% | 3.3301% | -19.5983% |  |
| DV-4h | Falling | 210 | 93/210 (0.442857) | 86/210 (0.409524) | 0.4170% | -1.2254% | 5.4214% | -26.2908% |  |
| DV-1d | Rising | 23 | 9/23 (0.391304) | 8/23 (0.347826) | -2.6029% | -4.2139% | -2.0187% | -3.1571% | too few to judge |
| DV-1d | Sideways | 36 | 11/36 (0.305556) | 10/36 (0.277778) | -2.7398% | -4.3688% | -5.5007% | -7.6464% |  |
| DV-1d | Falling | 82 | 38/82 (0.463415) | 33/82 (0.402439) | 1.0818% | -0.5746% | 0.6375% | -3.9611% |  |

_(first 45 of 95 lines; the rest is in the source file.)_

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-pulse-set/AMENDMENT-1-2026-12-04-SOURCES-GUARD.md` | mentions 1 line(s): L6; e.g. “- Entry cited: references/SOURCES.md, section "4. Pulse", entry "The four newer pulse ideas (PULSE-VOLSPIKE, P” |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-pulse-set/AMENDMENT-2-2026-12-04-BINANCEUS-COST-ROW.md` |  |
| 2026-12-04 | Study file | `backtests/2026-12-04-pulse-set/report/regime-stats-2026-12-04-pulse-set.csv` |  |
| 2026-12-04 | Study file | `backtests/2026-12-04-pulse-set/report/trades-2026-12-04-pulse-set.csv` |  |
| 2026-12-04 21:33 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L71` | 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking |
| 2026-12-04 21:46 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L193` | pulse-set PREREG (PULSE-VOLSPIKE, PULSE-QUIETLOUD, PULSE-DIVERGE on 27 coins point-in-time; PULSE-TAKER on BTC/ETH/SOL with SAMPLED Coinbase taker imbalance TKS1000; each (sha 06e49df5ac8c) |
| 2026-12-04 22:20 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L212` | pulse-set AMENDMENT 1: SOURCES.md citation (references/SOURCES.md section 4 entry "The four newer pulse ideas", sha 0c9a283c2c87aa3753aa7852b0544ab36afdadc7af1462d8ca2693 (sha 12240907d880) |
| 2026-12-04 22:21 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L213` | pulse-set CODE LOCK (engine pulse_engine.py + pulse_signals.py, guarded driver run_pulse.py, selftest.py, selftest_fpr.py, count_signals.py, taker data code; round-2 engi (sha 934da8480393) |
| 2026-12-04 22:21 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L214` | pulse-set APPENDIX A: raw signal COUNTS only (post-declustering, eligible, ATR present; no return, no exit, no P&L computed) and power flags (<240 UNDERPOWERED-BY-COUNT,  (sha 3961a17de2c2) |
| 2026-12-04 22:30 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L217` | pulse-set AMENDMENT 2: add bus_tt and bus_tt_2x as sensitivity/descriptive cost rows only (Binance.US base taker 0.02%/side + the same measured Kraken spread/slippage pro (sha 2401ee97b129) |
| ~2026-12-04 23:15 | Appendix A (counts) | `backtests/2026-12-04-pulse-set/APPENDIX-A-signal-counts.json` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-04-pulse-set/PREREG.md` | listed in the catalog (prereg_path); mentions 3 line(s): L1, L28, L54; e.g. “# PRE-REGISTRATION: PULSE SET (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/data/` | 224 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/2026-12-04-pulse-set/prereg/CODE-HASHES-v1.sha256` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-dv4h-diagnostic.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-fpr-TK-4h.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-notes.md` |  |
| ~2026-12-04 23:15 | Chart | `findings/pulse/charts/` | 2 chart files in this folder; none is named for VS- (charts are per study) |
| ~2026-12-04 23:16 | Appendix A (counts) | `backtests/2026-12-04-pulse-set/APPENDIX-A-signal-counts.tsv` | mentions 2 line(s): L2, L3; e.g. “VS-4h 641 641 ok” |
| ~2026-12-04 23:16 | README | `backtests/2026-12-04-pulse-set/README.md` | mentions 1 line(s): L1; e.g. “# Pulse set (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE): BACKTEST ONLY, NOT RUN” |
| ~2026-12-04 23:16 | Self-test | `backtests/2026-12-04-pulse-set/selftest-results-v1.json` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/taker-probe/` | 4 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-pulse-set-review.md` | mentions 4 line(s): L3, L29, L41, L54; e.g. “Written Sat 2026-12-05 about 11:03 MST (America/Denver) by Crypto Overseer 3, on Lead Brain's 10:55 AM request. Lo” |
| ~2026-12-05 11:06 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/logs/` | 10 files (code, logs, data, results csv, charts) |
| ~2026-12-05 11:32 | Self-test | `backtests/2026-12-04-pulse-set/selftest-results.json` |  |
| ~2026-12-05 11:36 | Code lock / hashes | `backtests/2026-12-04-pulse-set/prereg/CODE-HASHES.sha256` |  |
| 2026-12-05 11:37 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L247` | pulse-set CODE LOCK v2 (Amendment 2 PulseCost wrapper in pulse_engine.py, run_pulse.py, selftest.py; 34 files hashed and chmod 444, including fee file and Amendment 2) af (sha 6af7c1f704de) |
| 2026-12-05 11:42 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L250` | pulse-set clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding (C4: taker data counts as measure (sha 1f9c413a12c7) |
| 2026-12-05 11:44 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L251` | pulse-set clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding (C4: taker data counts as measure (sha 1f9c413a12c7) |
| ~2026-12-05 11:53 | Study file | `backtests/2026-12-04-pulse-set/report/make_report.py` |  |
| ~2026-12-05 11:59 | Results | `backtests/2026-12-04-pulse-set/results-train.json` | listed in the catalog (results_path) |
| ~2026-12-05 12:03 | Holdout lock | `backtests/2026-12-04-pulse-set/results-holdout.LOCK` |  |
| ~2026-12-05 12:03 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/run-logs/` | 3 files (code, logs, data, results csv, charts) |
| 2026-12-05 12:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L255` | pulse-set report-layer script (formatting + report-layer DSR at 314 and 330; applies O3 C1, C2, C3, C5, C7; no new signal, cost, control or gate) (sha 6bc4237c1d92) |
| 2026-12-05 12:05 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L256` | pulse-set TRAIN RUN COMPLETE (run_pulse.py train through the guard; both CLEARED rows: Overseer 3 11:41, Lead Brain 11:44; TK NOT MEASURED, no MANIFEST.tsv; ran 11:43-~12:03  (sha 24726cc7208f) |
| ~2026-12-05 12:22 | Results | `backtests/2026-12-04-pulse-set/results-holdout.json` |  |
| ~2026-12-05 12:22 | Results | `backtests/2026-12-04-pulse-set/results-slices.json` |  |
| ~2026-12-05 12:22 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/results/` | 36 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:27 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/code/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:27 | Results | `backtests/2026-12-04-pulse-set/results.md` | listed in the catalog (results_path); mentions 27 line(s): L1, L44, L52, L53, L67, L68 (+21 more); e.g. “# Pulse set results (PULSE-VOLSPIKE, PULSE-QUIETLOUD, PULSE-DIVERGE, PULSE-TAKER; 4h and 1d)” |
| 2026-12-05 12:30 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L259` | pulse-set RUN COMPLETE (train then ONE holdout through the guard; report-layer DSR at 314 and 330; TK NOT MEASURED, no MANIFEST.tsv; backtest only): 0 of 8 variants pass  (sha 87d8978af593) |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 2 line(s): L21, L22; e.g. “/ PULSE-VS-1d / — / — / — / — / — / +9.45 / +7.74 / -1.71 / -3.36 /” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 6 line(s): L7, L18, L53, L63, L100, L114; e.g. “/ PULSE-VS-1d / Pulse / volume ideas / 47 / +5.82% / +4.13% / +5.72% / 51% / +7.3% → +4.9% / 33% / /” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 8 line(s): L126, L127, L151, L162, L197, L207 (+2 more); e.g. “/ PULSE-VS-1d / — / — / — / — / — / +9.45 / +7.74 / -1.71 / -3.36 /” |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-pulse-set/results-regimes.md` | mentions 16 line(s): L29, L30, L31, L32, L33, L34 (+10 more); e.g. “/ VS-4h / Rising / 146 / 67/146 (0.458904) / 62/146 (0.424658) / 0.7926% / -0.8451% / 2.9234% / -13.2854% / /” |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L263` | pulse-set REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades onl (sha cacea922b5e7) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 2 line(s): L166, L168; e.g. “### M-0043 Volume spike while price holds” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L309; e.g. “### M-0043 Volume spike while price holds” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 6 line(s): L24, L38, L39, L45, L75, L76; e.g. “VS = volume spike while price holds (M-0043), QL = quiet then loud (M-0044), DV = volume divergence (M-0045). ” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L150; e.g. “### The four newer pulse ideas (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L368, L568, L764, L782, L1267; e.g. “- **Synopsis:** Unlike whale labels, the pulse ideas can be backtested properly on free data. The Owner approved bac” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 4 line(s): L91, L275, L520, L521; e.g. “/ M-0043 / Volume spike while price holds / tested; VS-1d underpowered (train n=67, holdout n=74); VS-4h n=545” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L97; e.g. “- **M-0043 Volume spike while price holds**: What-if $1,000 (VS-4h, 1y/2.5y/5y/10y): rule $660.26/$534.92/$281” |

Trail size: 54 items. FINDINGS.md conclusion IDs mentioning this method: C-10.

By type: Amendment / addendum ×2; Appendix A (counts) ×2; Chart ×1; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×2; Overseer review / clearance ×1; PREREG / plan ×1; PREREG-LOG row ×2; PREREG-LOG: Appendix A ×1; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×3; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×2; README ×1; Results ×6; SOURCES.md line ×1; Self-test ×5; Study file ×9; Study folder (grouped) ×6.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
