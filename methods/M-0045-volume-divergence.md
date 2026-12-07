# M-0045 Volume divergence

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **tested**

## CFO's note

This rule looks for a new price low that is not matched by similarly heavy selling volume, using candle volume as a stand-in. The idea is that a decline on light selling may be running out of steam. Both the 4-hour and daily versions lost money after fees in the earlier stretch and in the later check period. The 4-hour book was especially weak later (about −81% total return). This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | PULSE-DIVERGE; DV-4h; DV-1d |
| What it is | Pulse-set design: a new price low without matching sell volume (candle-volume proxy in this run). |
| Where the idea came from | Queued pulse design approved Dec 4, 2026. |
| Suggested by | the Owner, Dec 4, 2026, 9:30–9:33 PM MST |
| Pre-registered / locked | Same pulse-set lock as M-0043 |
| Run dates | Train about 12:03 PM, holdout (one-shot) about 12:22 PM MST, Dec 5, 2026 |
| PREREG file(s) | backtests/2026-12-04-pulse-set/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** Both DV variants above 100 trades in both blocks
- **In plain words:** Train and holdout both done, using a candle-volume proxy (not taker-side data). DV-4h: train 484 trades, return -53.89%, cluster t -4.21; holdout 660 trades, return -81.25%, cluster t -7.80. DV-1d: train 150 trades, -15.56%, t -1.82; holdout 145 trades, -17.5%, t -1.98. Gates not met in both blocks.
- **On disk now (backtests/2026-12-04-pulse-set):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-pulse-set/results.md; backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0040](M-0040-volume-and-range-burst-4-hour.md) Volume-and-range burst, 4-hour (tested); [M-0041](M-0041-volume-and-range-burst-daily.md) Volume-and-range burst, daily (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0045-T1:** changes more than timing — not a pure timing variant: OBV divergence; target 1.5 ATR, stop 1 ATR
- **M-0045-T2:** changes more than timing — not a pure timing variant: OBV pivots 5/5; stop 0.5 ATR; 2R
- **M-0045-T3:** changes more than timing — not a pure timing variant: OBV above SMA(20) and close above SMA(50)
- **M-0045-T4:** changes more than timing — not a pure timing variant: Event study

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-04-pulse-set/results.md</summary>

**results.md › TRAIN block (tuning window; SCREEN) › Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)**

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DV-4h | 484 | 0.396694 | -53.89% | -59.15% | -1.41085 | -4.21387 (165) | -0.00156654 | 0.251748 | 0.345654 | 0.364635 | 1 | 6.69289e-13 | 1.19651e-23 | 9.78224e-25 | 6.93873e-25 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| DV-1d | 150 | 0.36 | -15.56% | -21.06% | -0.630427 | -1.81637 (59) | -0.00109413 | 0.984016 | 0.997003 | 0.989011 | 1 | 1.07042e-06 | 2.92279e-14 | 4.60996e-15 | 3.57516e-15 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |

**results.md › TRAIN block (tuning window; SCREEN) › Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)**

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| DV-4h | 8.53476e-05 (t 0.228769, n 484) | -0.00156654 (t -4.21387, n 484) | -0.00326012 (t -8.40989, n 482) | -0.000792801 (t -2.1303, n 483) | -1.1856e-05 (t -0.0316511, n 483) | -9.37083e-05 (t -0.250419, n 483) | -0.000650941 (t -1.73844, n 483) | -0.0013166 (t -3.56497, n 483) |
| DV-1d | -0.000527836 (t -0.872377, n 150) | -0.00109413 (t -1.81637, n 150) | -0.00166043 (t -2.76417, n 150) | -0.000818847 (t -1.35708, n 150) | -0.000557325 (t -0.921854, n 150) | -0.000586814 (t -0.971403, n 150) | -0.000768712 (t -1.27284, n 150) | -0.00100959 (t -1.67428, n 150) |

**results.md › TRAIN block (tuning window; SCREEN) › Secondaries, bootstrap, skips (C7)**

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| DV-4h | 63, -0.00204945, -2.66061 | 347, -0.00184489, -4.5012 | [-0.0022866576481268006, -0.0008142259798789132] | 629 | {"coin_open": 44, "cooldown": 28, "cap_skipped": 66, "daily_stop_block": 5} | 2 |
| DV-1d | 30, -0.000943319, -0.796263 | 125, -0.00107809, -1.62248 | [-0.002250227615040572, 0.00013886075426755755] | 250 | {"coin_open": 45, "cap_skipped": 49, "cooldown": 6} | 0 |

**results.md › TRAIN block (tuning window; SCREEN) › Verdict lines (as built by the locked code)**

- DV-4h [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 484, mean net/trade -0.0015665404400639776, cluster t -4.213865972011293 (165 clusters), Holm8 1.0, DSR219 1.1965084883910736e-23; BTC/ETH/SOL: n 63, mean -0.002049452612548106, t -2.660614913331382 (53 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; DV sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY)
- DV-1d [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 150, mean net/trade -0.0010941338561807458, cluster t -1.8163693846442135 (59 clusters), Holm8 1.0, DSR219 2.922788666973899e-14; BTC/ETH/SOL: n 30, mean -0.0009433191508548664, t -0.7962625934662237 (23 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; DV sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY)

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)**

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DV-4h | 660 | 0.301515 | -81.25% | -81.35% | -3.90922 | -7.80338 (123) | -0.00249098 | 0.959041 | 0.993007 | 0.992008 | 1 | 4.7187e-34 | 3.74869e-59 | 1.21495e-61 | 5.54178e-62 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| DV-1d | 145 | 0.337931 | -17.5% | -19.14% | -1.04024 | -1.97765 (52) | -0.0012222 | 0.436563 | 0.471528 | 0.511489 | 1 | 3.24774e-09 | 1.78387e-21 | 8.57952e-23 | 5.64801e-23 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)**

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| DV-4h | -0.000553065 (t -1.68626, n 651) | -0.00249098 (t -7.80338, n 660) | -0.00416281 (t -12.245, n 605) | -0.0015223 (t -4.65723, n 652) | -0.000683333 (t -2.0565, n 651) | -0.000775653 (t -2.33669, n 651) | -0.00136378 (t -4.17167, n 652) | -0.00210012 (t -6.54068, n 661) |
| DV-1d | -0.000635834 (t -1.02021, n 145) | -0.0012222 (t -1.97765, n 145) | -0.00173876 (t -2.90212, n 145) | -0.000937763 (t -1.51251, n 145) | -0.000667547 (t -1.07301, n 145) | -0.00069926 (t -1.12598, n 145) | -0.000884718 (t -1.42409, n 145) | -0.0011336 (t -1.83002, n 145) |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Secondaries, bootstrap, skips (C7)**

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| DV-4h | 54, -0.00274986, -3.31424 | 504, -0.00249355, -7.13038 | [-0.0030908029302422484, -0.0018499214675507744] | 1084 | {"coin_open": 93, "cap_skipped": 254, "daily_stop_block": 25, "cooldown": 50, "min_notional": 2} | 0 |
| DV-1d | 18, -0.00176239, -1.13535 | 107, -0.000697303, -0.949884 | [-0.002387859506360526, 3.6989783078666094e-05] | 335 | {"cap_skipped": 126, "coin_open": 51, "cooldown": 10} | 3 |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Verdict lines (as built by the locked code)**

- DV-4h [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 660, mean net/trade -0.002490978120747437, cluster t -7.803381500813222 (123 clusters), Holm8 1.0, DSR219 3.748691481554925e-59; BTC/ETH/SOL: n 54, mean -0.0027498592616970663, t -3.3142374302774473 (37 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; DV sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY)
- DV-1d [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 145, mean net/trade -0.0012222018915420678, cluster t -1.97765343911588 (52 clusters), Holm8 1.0, DSR219 1.783869662782566e-21; BTC/ETH/SOL: n 18, mean -0.0017623926258525703, t -1.135349636121771 (14 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; DV sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY)

**results.md › Descriptive slices (Kraken pf row only; no bus_tt; not verdict rows)**

| variant | slice | n | win rate | total return | max drawdown | Sharpe ann |
|---|---|---|---|---|---|---|
| DV-4h | full_ten_years | 1108 | 0.344765 | -90.52% | -90.89% | -2.31138 |
| DV-4h | 2022_2027 | 949 | 0.320337 | -89.53% | -89.55% | -3.33929 |
| DV-4h | 2026_only | 251 | 0.310757 | -50.24% | -52.2% | -4.69902 |
| DV-1d | full_ten_years | 295 | 0.349153 | -30.34% | -33.37% | -0.774143 |
| DV-1d | 2022_2027 | 239 | 0.32636 | -30.02% | -30.54% | -1.17349 |
| DV-1d | 2026_only | 53 | 0.320755 | -8.58% | -9.482% | -1.49753 |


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
| DV-1d, M-0045 | $957.44 / $897.06 / $822.10 / $838.09 | $916.12 / $825.02 / $699.54 / $691.77 | $956.44 / $895.32 / $819.12 / $834.54 | $917.31 / $827.21 / $703.16 / $695.96 | $912.30 / $818.48 / $688.30 / $678.19 | $907.28 / $809.75 / $673.43 / $660.42 | $897.25 / $792.29 / $643.70 / $624.89 | $939.88 / $866.50 / $770.06 / $775.91 | $937.38 / $862.14 / $762.63 / $767.02 | $932.36 / $853.41 / $747.76 / $749.26 |
| DV-4h, M-0045 | $856.34 / $756.08 / $785.96 / $919.75 | $462.66 / $217.73 / $104.42 / $94.77 | $846.80 / $743.01 / $769.38 / $899.65 | $474.61 / $233.49 / $122.61 / $115.70 | $426.90 / $168.16 / $39.69 / $15.20 | $379.18 / $102.84 / -$43.22* / -$85.31* | $283.75 / -$27.81* / -$209.06* / -$286.32* | $689.33 / $527.44 / $495.75 / $567.98 | $665.48 / $494.78 / $454.29 / $517.73 | $617.76 / $429.46 / $371.37 / $417.22 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| DV-4h | rule | $462.66 | $217.73 | $104.42 | $94.77 |
| DV-4h | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| DV-4h | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| DV-1d | rule | $916.12 | $825.02 | $699.54 | $691.77 |
| DV-1d | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| DV-1d | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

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
| 2026-12-04 21:30 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L62` | 2026-12-04 21:30 MST — the Owner approves four extra D. Winter phi designs (backtest only) |
| 2026-12-04 21:33 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L71` | 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking |
| 2026-12-04 21:46 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L193` | pulse-set PREREG (PULSE-VOLSPIKE, PULSE-QUIETLOUD, PULSE-DIVERGE on 27 coins point-in-time; PULSE-TAKER on BTC/ETH/SOL with SAMPLED Coinbase taker imbalance TKS1000; each (sha 06e49df5ac8c) |
| 2026-12-04 22:20 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L212` | pulse-set AMENDMENT 1: SOURCES.md citation (references/SOURCES.md section 4 entry "The four newer pulse ideas", sha 0c9a283c2c87aa3753aa7852b0544ab36afdadc7af1462d8ca2693 (sha 12240907d880) |
| 2026-12-04 22:21 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L213` | pulse-set CODE LOCK (engine pulse_engine.py + pulse_signals.py, guarded driver run_pulse.py, selftest.py, selftest_fpr.py, count_signals.py, taker data code; round-2 engi (sha 934da8480393) |
| 2026-12-04 22:21 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L214` | pulse-set APPENDIX A: raw signal COUNTS only (post-declustering, eligible, ATR present; no return, no exit, no P&L computed) and power flags (<240 UNDERPOWERED-BY-COUNT,  (sha 3961a17de2c2) |
| 2026-12-04 22:30 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L217` | pulse-set AMENDMENT 2: add bus_tt and bus_tt_2x as sensitivity/descriptive cost rows only (Binance.US base taker 0.02%/side + the same measured Kraken spread/slippage pro (sha 2401ee97b129) |
| ~2026-12-04 23:15 | Appendix A (counts) | `backtests/2026-12-04-pulse-set/APPENDIX-A-signal-counts.json` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-04-pulse-set/PREREG.md` | listed in the catalog (prereg_path); mentions 4 line(s): L1, L14, L35, L54; e.g. “# PRE-REGISTRATION: PULSE SET (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/data/` | 224 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/2026-12-04-pulse-set/prereg/CODE-HASHES-v1.sha256` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-dv4h-diagnostic.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-fpr-TK-4h.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-notes.md` | mentions 1 line(s): L3; e.g. “1. "planted effect detected [DV-4h]" FAILED on its mean > 0 sub-criterion only. The three controls did detect ” |
| ~2026-12-04 23:15 | Chart | `findings/pulse/charts/` | 2 chart files in this folder; none is named for DV- (charts are per study) |
| ~2026-12-04 23:16 | Appendix A (counts) | `backtests/2026-12-04-pulse-set/APPENDIX-A-signal-counts.tsv` | mentions 2 line(s): L6, L7; e.g. “DV-4h 629 1084 ok” |
| ~2026-12-04 23:16 | README | `backtests/2026-12-04-pulse-set/README.md` | mentions 1 line(s): L1; e.g. “# Pulse set (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE): BACKTEST ONLY, NOT RUN” |
| ~2026-12-04 23:16 | Self-test | `backtests/2026-12-04-pulse-set/selftest-results-v1.json` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/taker-probe/` | 4 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-pulse-set-review.md` | mentions 4 line(s): L29, L30, L41, L54; e.g. “2. **VS-4h 641/641.** Recounted with the locked signal code (`pulse_engine.raw_counts`, counts only). Result: ” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-pulse-set-v2-clearance.md` | mentions 1 line(s): L33; e.g. “- DV-4h planted: mean pf -0.0009614749527139126, n 272, C1/C2/C3 p = 0.005, net < 0.” |
| ~2026-12-05 11:06 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/logs/` | 10 files (code, logs, data, results csv, charts) |
| ~2026-12-05 11:32 | Self-test | `backtests/2026-12-04-pulse-set/selftest-results.json` |  |
| ~2026-12-05 11:36 | Code lock / hashes | `backtests/2026-12-04-pulse-set/prereg/CODE-HASHES.sha256` |  |
| 2026-12-05 11:37 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L247` | pulse-set CODE LOCK v2 (Amendment 2 PulseCost wrapper in pulse_engine.py, run_pulse.py, selftest.py; 34 files hashed and chmod 444, including fee file and Amendment 2) af (sha 6af7c1f704de) |
| 2026-12-05 11:42 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L250` | pulse-set clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding (C4: taker data counts as measure (sha 1f9c413a12c7) |
| 2026-12-05 11:44 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L251` | pulse-set clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding (C4: taker data counts as measure (sha 1f9c413a12c7) |
| ~2026-12-05 11:53 | Study file | `backtests/2026-12-04-pulse-set/report/make_report.py` |  |
| ~2026-12-05 11:59 | Results | `backtests/2026-12-04-pulse-set/results-train.json` |  |
| ~2026-12-05 12:03 | Holdout lock | `backtests/2026-12-04-pulse-set/results-holdout.LOCK` |  |
| ~2026-12-05 12:03 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/run-logs/` | 3 files (code, logs, data, results csv, charts) |
| 2026-12-05 12:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L255` | pulse-set report-layer script (formatting + report-layer DSR at 314 and 330; applies O3 C1, C2, C3, C5, C7; no new signal, cost, control or gate) (sha 6bc4237c1d92) |
| 2026-12-05 12:05 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L256` | pulse-set TRAIN RUN COMPLETE (run_pulse.py train through the guard; both CLEARED rows: Overseer 3 11:41, Lead Brain 11:44; TK NOT MEASURED, no MANIFEST.tsv; ran 11:43-~12:03  (sha 24726cc7208f) |
| ~2026-12-05 12:22 | Results | `backtests/2026-12-04-pulse-set/results-holdout.json` |  |
| ~2026-12-05 12:22 | Results | `backtests/2026-12-04-pulse-set/results-slices.json` |  |
| ~2026-12-05 12:22 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/results/` | 36 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:27 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/code/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:27 | Results | `backtests/2026-12-04-pulse-set/results.md` | listed in the catalog (results_path); mentions 24 line(s): L1, L44, L56, L57, L71, L72 (+18 more); e.g. “# Pulse set results (PULSE-VOLSPIKE, PULSE-QUIETLOUD, PULSE-DIVERGE, PULSE-TAKER; 4h and 1d)” |
| 2026-12-05 12:30 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L259` | pulse-set RUN COMPLETE (train then ONE holdout through the guard; report-layer DSR at 314 and 330; TK NOT MEASURED, no MANIFEST.tsv; backtest only): 0 of 8 variants pass  (sha 87d8978af593) |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 2 line(s): L18, L19; e.g. “/ PULSE-DV-1d / — / — / — / — / -3.85 / -5.46 / -1.42 / -3.05 / -2.22 / -3.86 /” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 6 line(s): L34, L35, L71, L83, L112, L118; e.g. “/ PULSE-DV-4h / Pulse / volume ideas / 276 / -0.44% / -2.08% / -0.54% / 32% / -15.4% → -55.5% / gross ≤ 0 / /” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 8 line(s): L123, L124, L178, L179, L215, L227 (+2 more); e.g. “/ PULSE-DV-1d / — / — / — / — / -3.85 / -5.46 / -1.42 / -3.05 / -2.22 / -3.86 /” |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-pulse-set/results-regimes.md` | mentions 16 line(s): L41, L42, L43, L44, L45, L46 (+10 more); e.g. “/ DV-4h / Rising / 106 / 41/106 (0.386792) / 39/106 (0.367925) / 0.2293% / -1.4055% / -1.9351% / -16.0308% / /” |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L263` | pulse-set REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades onl (sha cacea922b5e7) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 1 line(s): L198; e.g. “### M-0045 Volume divergence” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L325; e.g. “### M-0045 Volume divergence” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L5; e.g. “M-0011 (Trend-and-momentum, long and short), M-0012 (Cross-section momentum, weekly), M-0013 (S1 short-only), ” |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-PULSE.md` | mentions 1 line(s): L44; e.g. “### M-0045 Volume divergence” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 5 line(s): L24, L42, L43, L71, L72; e.g. “VS = volume spike while price holds (M-0043), QL = quiet then loud (M-0044), DV = volume divergence (M-0045). ” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L25; e.g. “/ 15 / M-0045-T3 / M-0045 / Volume divergence / tested / single cell (Researcher label kept: M-0045-T3); T2: n” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L21; e.g. “- M-0045 Volume divergence (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-PULSE.md` | mentions 1 line(s): L24; e.g. “### M-0045-T3 (parent M-0045 Volume divergence)” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L150; e.g. “### The four newer pulse ideas (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L27; e.g. “/ 15 / M-0045-T3 / M-0045 / Volume divergence / tested / single cell (Researcher label kept: M-0045-T3); T2: n” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L23; e.g. “- M-0045 Volume divergence (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-PULSE.md` | mentions 1 line(s): L26; e.g. “### M-0045-T3 (parent M-0045 Volume divergence)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L368, L571, L767, L782, L1267; e.g. “- **Synopsis:** Unlike whale labels, the pulse ideas can be backtested properly on free data. The Owner approved bac” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 4 line(s): L93, L277, L516, L517; e.g. “/ M-0045 / Volume divergence / tested; Both DV variants above 100 trades in both blocks / Train and holdout bo” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L27; e.g. “/ 15 / M-0045-T3 / M-0045 / Volume divergence / tested / single cell (Researcher label kept: M-0045-T3); T2: n” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L23; e.g. “- M-0045 Volume divergence (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-PULSE.md` | mentions 1 line(s): L26; e.g. “### M-0045-T3 (parent M-0045 Volume divergence)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L99; e.g. “- **M-0045 Volume divergence**: What-if $1,000 (DV-4h, 1y/2.5y/5y/10y): rule $462.66/$217.73/$104.42/$94.77; B” |

Trail size: 67 items. FINDINGS.md conclusion IDs mentioning this method: C-10.

By type: Amendment / addendum ×2; Appendix A (counts) ×2; Chart ×1; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×3; Overseer review / clearance ×2; PREREG / plan ×5; PREREG-LOG row ×2; PREREG-LOG: Appendix A ×1; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×3; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×2; README ×1; Results ×6; SOURCES.md line ×1; Self-test ×5; Study file ×15; Study folder (grouped) ×6.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
