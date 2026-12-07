# M-0044 Quiet then loud

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **tested**

## CFO's note

This rule waits for volume to shrink, then looks for volume and price to jump together — a “quiet then loud” pattern. The idea is that a lull followed by a burst might mark the start of a move. The 4-hour version lost money after fees (about −9% earlier on 102 trades and about −23% later on 90 trades, with the later count a bit short of what we need). The daily version barely traded (11 and 9 trades) and cannot be judged. This hasn't worked in the version we could almost measure, and the daily sample is too small.

| Field | Detail |
|---|---|
| Also known as | PULSE-QUIETLOUD; QL-4h; QL-1d |
| What it is | Pulse-set design: shrinking volume, then volume and price jump together. |
| Where the idea came from | Queued pulse design approved Dec 4, 2026. |
| Suggested by | the Owner, Dec 4, 2026, 9:30–9:33 PM MST |
| Pre-registered / locked | Same pulse-set lock as M-0043 |
| Run dates | Train about 12:03 PM, holdout (one-shot) about 12:22 PM MST, Dec 5, 2026 |
| PREREG file(s) | backtests/2026-12-04-pulse-set/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** QL-1d underpowered (11 / 9); QL-4h underpowered by count in holdout (n=90); train n=102
- **In plain words:** Train and holdout both done. QL-4h: train 102 trades, return -8.95%, cluster t -1.26; holdout 90 trades, return -23.49%, cluster t -4.48 (INSUFFICIENT SAMPLE at n=90). QL-1d: train 11 trades, -1.21%; holdout 9 trades, +2.32% (INSUFFICIENT SAMPLE, not evidence either way). Gates not met.
- **On disk now (backtests/2026-12-04-pulse-set):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-pulse-set/results.md; backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0040](M-0040-volume-and-range-burst-4-hour.md) Volume-and-range burst, 4-hour (tested); [M-0041](M-0041-volume-and-range-burst-daily.md) Volume-and-range burst, daily (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0044-T1:** changes more than timing — not a pure timing variant: NR7 quiet measure
- **M-0044-T2:** changes more than timing — not a pure timing variant: ATR% quiet measure
- **M-0044-T3:** changes more than timing — not a pure timing variant: Squeeze quiet measure

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-04-pulse-set/results.md</summary>

**results.md › TRAIN block (tuning window; SCREEN) › Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)**

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QL-4h | 102 | 0.480392 | -8.95% | -11.64% | -0.441686 | -1.26373 (79) | -0.000891571 | 0.0599401 | 0.0989011 | 0.0879121 | 0.41958 | 5.31502e-06 | 1.52821e-13 | 2.35091e-14 | 1.81639e-14 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| QL-1d | 11 | 0.363636 | -1.212% | -3.187% | -0.283247 | -0.608133 (11) | -0.00109013 | 0.601399 | 0.718282 | 0.696304 | 1 | 0.000174617 | 3.07697e-10 | 7.24376e-11 | 5.93363e-11 | INSUFFICIENT SAMPLE (n=11), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |

**results.md › TRAIN block (tuning window; SCREEN) › Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)**

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| QL-4h | 0.00089661 (t 1.25997, n 102) | -0.000891571 (t -1.26373, n 102) | -0.002637 (t -3.74824, n 102) | -1.6221e-05 (t -0.0229372, n 102) | 0.000815361 (t 1.1463, n 102) | 0.000734112 (t 1.03246, n 102) | 0.000130679 (t 0.184718, n 102) | -0.000635252 (t -0.900612, n 102) |
| QL-1d | -0.000454545 (t -0.250713, n 11) | -0.00109013 (t -0.608133, n 11) | -0.00172571 (t -0.972987, n 11) | -0.000779794 (t -0.432479, n 11) | -0.000484976 (t -0.267446, n 11) | -0.000515407 (t -0.28417, n 11) | -0.000726088 (t -0.402601, n 11) | -0.000997631 (t -0.556018, n 11) |

**results.md › TRAIN block (tuning window; SCREEN) › Secondaries, bootstrap, skips (C7)**

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| QL-4h | 18, -0.00393923, -2.86065 | 66, -0.00161997, -1.9542 | [-0.0022208247087216844, 0.0005175430017129218] | 103 | {"cooldown": 1} | 0 |
| QL-1d | 0, not measured, not measured | 7, -0.00208844, -0.991532 | [-0.004470215215782934, 0.0023219100297088326] | 11 | {} | 0 |

**results.md › TRAIN block (tuning window; SCREEN) › Verdict lines (as built by the locked code)**

- QL-4h [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 102, mean net/trade -0.0008915708962378302, cluster t -1.2637310270719844 (79 clusters), Holm8 0.4195804195804196, DSR219 1.5282095008066017e-13; BTC/ETH/SOL: n 18, mean -0.003939232961654386, t -2.8606543415421 (17 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- QL-1d [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G1_n>=100, G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 11, mean net/trade -0.0010901282170787117, cluster t -0.6081326519106812 (11 clusters), Holm8 1.0, DSR219 3.0769701188423544e-10; BTC/ETH/SOL: n 0, mean None, t None (0 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)**

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QL-4h | 90 | 0.311111 | -23.49% | -23.9% | -2.20244 | -4.48004 (60) | -0.00293938 | 0.88012 | 0.9001 | 0.91009 | 1 | 1.55565e-23 | 3.50354e-48 | 9.99527e-51 | 4.46932e-51 | INSUFFICIENT SAMPLE (n=90), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |
| QL-1d | 9 | 0.666667 | 2.316% | -1.288% | 0.594955 | 1.26618 (8) | 0.00257913 | 0.01998 | 0.01998 | 0.018981 | 0.11988 | 0.000697894 | 3.88975e-13 | 3.04961e-14 | 2.14195e-14 | INSUFFICIENT SAMPLE (n=9), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)**

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| QL-4h | -0.00103979 (t -1.54771, n 90) | -0.00293938 (t -4.48004, n 90) | -0.00475419 (t -7.46399, n 90) | -0.00207687 (t -3.11876, n 90) | -0.00115398 (t -1.72176, n 90) | -0.00126817 (t -1.89639, n 90) | -0.00188982 (t -2.83206, n 90) | -0.00263076 (t -4.01591, n 90) |
| QL-1d | 0.00333333 (t 1.60997, n 9) | 0.00257913 (t 1.26618, n 9) | 0.00182492 (t 0.910258, n 9) | 0.00294367 (t 1.4324, n 9) | 0.00328998 (t 1.58741, n 9) | 0.00324663 (t 1.56486, n 9) | 0.00301436 (t 1.46736, n 9) | 0.00269539 (t 1.32235, n 9) |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Secondaries, bootstrap, skips (C7)**

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| QL-4h | 11, -0.00507435, -3.00583 | 67, -0.00325013, -4.43789 | [-0.004162918551314665, -0.0015727396572744726] | 98 | {"cap_skipped": 7, "coin_open": 1} | 0 |
| QL-1d | 1, 0.0068227, not measured | 7, 0.00142714, 0.620929 | [-0.0015484380650586888, 0.005887592791718601] | 9 | {} | 0 |

**results.md › HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN;  › Verdict lines (as built by the locked code)**

- QL-4h [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G1_n>=100, G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 90, mean net/trade -0.002939378159047617, cluster t -4.4800396118309616 (60 clusters), Holm8 1.0, DSR219 3.5035401243022335e-48; BTC/ETH/SOL: n 11, mean -0.005074350876689704, t -3.0058339630375466 (8 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- QL-1d [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G1_n>=100, G2_cluster_t>3, G4_holm8<0.05, G6_dsr219>=0.95. n 9, mean net/trade 0.002579127731675882, cluster t 1.266177325471148 (8 clusters), Holm8 0.11988011988011987, DSR219 3.8897485750191447e-13; BTC/ETH/SOL: n 1, mean 0.0068227038334135424, t None (1 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified

**results.md › Descriptive slices (Kraken pf row only; no bus_tt; not verdict rows)**

| variant | slice | n | win rate | total return | max drawdown | Sharpe ann |
|---|---|---|---|---|---|---|
| QL-4h | full_ten_years | 192 | 0.401042 | -30.33% | -30.56% | -1.07656 |
| QL-4h | 2022_2027 | 132 | 0.393939 | -23.59% | -25.97% | -1.41957 |
| QL-4h | 2026_only | 26 | 0.269231 | -8.776% | -9.872% | -2.47423 |
| QL-1d | full_ten_years | 20 | 0.5 | 1.076% | -3.82% | 0.126298 |
| QL-1d | 2022_2027 | 14 | 0.5 | 0.6855% | -3.005% | 0.131547 |
| QL-1d | 2026_only | 2 | 0.5 | 0.07889% | -1.118% | 0.0765587 |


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
| QL-1d, M-0044 | $1,002.47 / $1,022.35 / $1,017.05 / $1,024.55 | $1,000.79 / $1,016.63 / $1,006.85 / $1,010.76 | $1,002.43 / $1,022.22 / $1,016.81 / $1,024.22 | $1,000.86 / $1,016.81 / $1,007.16 / $1,011.15 | $1,000.66 / $1,016.12 / $1,005.92 / $1,009.48 | $1,000.46 / $1,015.43 / $1,004.68 / $1,007.80 | $1,000.06 / $1,014.04 / $1,002.21 / $1,004.45 | $1,001.76 / $1,019.93 / $1,012.72 / $1,018.69 | $1,001.66 / $1,019.58 / $1,012.11 / $1,017.85 | $1,001.46 / $1,018.89 / $1,010.87 / $1,016.18 |
| QL-4h, M-0044 | $949.50 / $924.26 / $1,007.22 / $1,013.73 | $883.05 / $788.79 / $759.49 / $696.66 | $947.90 / $920.98 / $1,001.20 / $1,006.01 | $885.46 / $793.34 / $766.33 / $705.00 | $877.45 / $776.98 / $736.22 / $666.41 | $869.45 / $760.61 / $706.11 / $627.82 | $853.44 / $727.88 / $645.88 / $550.64 | $921.48 / $866.98 / $901.83 / $878.66 | $917.48 / $858.80 / $886.78 / $859.36 | $909.47 / $842.43 / $856.67 / $820.77 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| QL-4h | rule | $883.05 | $788.79 | $759.49 | $696.66 |
| QL-4h | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| QL-4h | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| QL-1d | rule | $1,000.79 | $1,016.63 | $1,006.85 | $1,010.76 |
| QL-1d | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| QL-1d | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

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
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-04-pulse-set/PREREG.md` | listed in the catalog (prereg_path); mentions 3 line(s): L1, L30, L54; e.g. “# PRE-REGISTRATION: PULSE SET (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/data/` | 224 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/2026-12-04-pulse-set/prereg/CODE-HASHES-v1.sha256` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-dv4h-diagnostic.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-fpr-TK-4h.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-pulse-set/selftest-notes.md` |  |
| ~2026-12-04 23:15 | Chart | `findings/pulse/charts/` | 2 chart files in this folder; none is named for QL- (charts are per study) |
| ~2026-12-04 23:16 | Appendix A (counts) | `backtests/2026-12-04-pulse-set/APPENDIX-A-signal-counts.tsv` | mentions 2 line(s): L4, L5; e.g. “QL-4h 103 98 UNDERPOWERED-BY-COUNT” |
| ~2026-12-04 23:16 | README | `backtests/2026-12-04-pulse-set/README.md` | mentions 1 line(s): L1; e.g. “# Pulse set (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE): BACKTEST ONLY, NOT RUN” |
| ~2026-12-04 23:16 | Self-test | `backtests/2026-12-04-pulse-set/selftest-results-v1.json` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-04-pulse-set/taker-probe/` | 4 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-pulse-set-review.md` | mentions 3 line(s): L29, L41, L54; e.g. “2. **VS-4h 641/641.** Recounted with the locked signal code (`pulse_engine.raw_counts`, counts only). Result: ” |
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
| ~2026-12-05 12:27 | Results | `backtests/2026-12-04-pulse-set/results.md` | listed in the catalog (results_path); mentions 25 line(s): L1, L44, L54, L55, L69, L70 (+19 more); e.g. “# Pulse set results (PULSE-VOLSPIKE, PULSE-QUIETLOUD, PULSE-DIVERGE, PULSE-TAKER; 4h and 1d)” |
| 2026-12-05 12:30 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L259` | pulse-set RUN COMPLETE (train then ONE holdout through the guard; report-layer DSR at 314 and 330; TK NOT MEASURED, no MANIFEST.tsv; backtest only): 0 of 8 variants pass  (sha 87d8978af593) |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 1 line(s): L20; e.g. “/ PULSE-QL-4h / — / — / -0.69 / -2.33 / — / — / +0.66 / -0.98 / -1.61 / -3.26 /” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 6 line(s): L12, L46, L70, L87, L127, L131; e.g. “/ PULSE-QL-4h / Pulse / volume ideas / 57 / +0.98% / -0.67% / +0.88% / 47% / +4.8% → -4.7% / 198% / /” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 7 line(s): L125, L156, L190, L214, L231, L271 (+1 more); e.g. “/ PULSE-QL-4h / — / — / -0.69 / -2.33 / — / — / +0.66 / -0.98 / -1.61 / -3.26 /” |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-pulse-set/results-regimes.md` | mentions 14 line(s): L35, L36, L37, L38, L39, L40 (+8 more); e.g. “/ QL-4h / Rising / 36 / 20/36 (0.555556) / 20/36 (0.555556) / 2.0168% / 0.3678% / 6.1886% / 0.3787% / /” |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L263` | pulse-set REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades onl (sha cacea922b5e7) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 1 line(s): L179; e.g. “### M-0044 Quiet then loud” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L315; e.g. “### M-0044 Quiet then loud” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L5; e.g. “M-0011 (Trend-and-momentum, long and short), M-0012 (Cross-section momentum, weekly), M-0013 (S1 short-only), ” |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-PULSE.md` | mentions 1 line(s): L32; e.g. “### M-0044 Quiet then loud” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 5 line(s): L24, L40, L41, L73, L74; e.g. “VS = volume spike while price holds (M-0043), QL = quiet then loud (M-0044), DV = volume divergence (M-0045). ” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L24; e.g. “/ 14 / M-0044-T1 / M-0044 / Quiet then loud / tested / T1 slot, single cell; T2: none / timing file / quiet wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L20; e.g. “- M-0044 Quiet then loud (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-PULSE.md` | mentions 1 line(s): L18; e.g. “### M-0044-T1 (parent M-0044 Quiet then loud)” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L150; e.g. “### The four newer pulse ideas (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L26; e.g. “/ 14 / M-0044-T1 / M-0044 / Quiet then loud / tested / T1 slot, single cell; T2: none / timing file / quiet wi” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L22; e.g. “- M-0044 Quiet then loud (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-PULSE.md` | mentions 1 line(s): L20; e.g. “### M-0044-T1 (parent M-0044 Quiet then loud)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L368, L570, L766, L782, L1267; e.g. “- **Synopsis:** Unlike whale labels, the pulse ideas can be backtested properly on free data. The Owner approved bac” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 4 line(s): L92, L276, L518, L519; e.g. “/ M-0044 / Quiet then loud / tested; QL-1d underpowered (11 / 9); QL-4h underpowered by count in holdout (n=90” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L26; e.g. “/ 14 / M-0044-T1 / M-0044 / Quiet then loud / tested / T1 slot, single cell; T2: none / timing file / quiet wi” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L22; e.g. “- M-0044 Quiet then loud (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-PULSE.md` | mentions 1 line(s): L20; e.g. “### M-0044-T1 (parent M-0044 Quiet then loud)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L98; e.g. “- **M-0044 Quiet then loud**: What-if $1,000 (QL-4h, 1y/2.5y/5y/10y): rule $883.05/$788.79/$759.49/$696.66; B&” |

Trail size: 65 items. FINDINGS.md conclusion IDs mentioning this method: C-10.

By type: Amendment / addendum ×2; Appendix A (counts) ×2; Chart ×1; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×3; Overseer review / clearance ×1; PREREG / plan ×5; PREREG-LOG row ×2; PREREG-LOG: Appendix A ×1; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×3; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×2; README ×1; Results ×6; SOURCES.md line ×1; Self-test ×5; Study file ×15; Study folder (grouped) ×6.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
