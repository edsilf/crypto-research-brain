# M-0022 Turns at phi-spaced times

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This rule enters at times spaced by the golden ratio, on 4-hour and daily bars — the team’s own timing design, not a literal copy of Winter’s method. The idea is that those special time gaps might mark turning points. Both versions lost money after fees in the earlier stretch and in the later check period. The busy 4-hour version was the worst (about −88% and −86% total return on more than a thousand trades each). This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | PHI-TIME; PHI-TIME-4h; PHI-TIME-1d |
| What it is | Phi-designs rule: enter at times spaced by the golden ratio. Variants on 4-hour and daily bars. |
| Where the idea came from | Team's own phi-timing design, not Winter's literal method. |
| Suggested by | the Owner approved the four phi designs (decisions.md, Dec 4, 2026, 9:30–9:33 PM MST) |
| Pre-registered / locked | PREREG sha 6ac2bd78; CODE-HASHES f770bc55 (lock about 00:05 MST Dec 5); Amendment 1 11:08 MST |
| Run dates | Dec 5, 2026: train 11:09–11:41 MST, holdout 11:41–12:03 MST, report 12:04–12:06 MST |
| PREREG file(s) | backtests/2026-12-04-phi-designs/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This hasn't worked so far. Both variants failed after Kraken costs in train and holdout. PHI-TIME-4h (busiest): train 1,239 trades, total return −87.60% (cluster t −7.09); holdout 1,146 trades, −86.28%. PHI-TIME-1d: train 211 trades, −19.61%; holdout 214 trades, −25.54%. 0 of 7 designs in the set passed.
- **On disk now (backtests/2026-12-04-phi-designs):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-phi-designs/results.md (sha 952de478); backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested); [M-0019](M-0019-winter-phi-on-4-hour-bars.md) Winter phi on 4-hour bars (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-04-phi-designs/results.md</summary>

**results.md › Per-variant results (pass/fail = Kraken-primary cost row)**

| variant | label | block | trades | win rate | total return pf | max DD pf | Sharpe (daily, ann. 365) | cluster t (clusters) | trade t | mean net/trade pf | mean 2x | Holm p | ctrl p (placebo / random / shuffle) | DSR n=7 | DSR floor (209) | DSR 314 | DSR N*=330 | gates passed (coded) | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PHI-TIME-4h | SCREEN | A | 1239 | 0.373688 | -0.875969 | -0.877316 | -2.44608 | -7.08872 (316) | -10.5742 | -0.00164659 | -0.00363103 | 1 | 0.872128 / 0.314685 / 0.305694 | 2.2806e-22 | 2.76191e-36 | 9.17467e-38 | 6.07871e-38 | False | - |
| PHI-TIME-4h | SCREEN | B (info-only) | 1146 | 0.356021 | -0.862767 | -0.866527 | -3.47244 | -6.72455 (154) | -10.6928 | -0.00168732 | -0.0034229 | 1 | 0.2997 / 0.000999001 / 0.001998 | 4.23232e-19 | 2.66892e-31 | 1.33502e-32 | 9.29299e-33 | False | - |
| PHI-TIME-4h | verdict | - | FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-TIME-1d | SCREEN | A | 211 | 0.345972 | -0.196069 | -0.25561 | -0.807127 | -1.99495 (91) | -2.92187 | -0.00100541 | -0.00156956 | 1 | 0.765235 / 0.987013 / 0.987013 | 3.09943e-07 | 3.42197e-15 | 4.18358e-16 | 3.23973e-16 | False | - |
| PHI-TIME-1d | SCREEN | B (info-only) | 214 | 0.327103 | -0.255437 | -0.267042 | -1.38509 | -2.80178 (59) | -4.07111 | -0.0013462 | -0.00194162 | 1 | 0.835165 / 0.767233 / 0.767233 | 1.70939e-07 | 3.35876e-15 | 4.46754e-16 | 3.49589e-16 | False | - |
| PHI-TIME-1d | verdict | - | FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |

**results.md › Net R:R (counts and ratios only; not a gate)**

| variant | block | scored trades | median stop distance % | median pass/fail cost in R | mean R multiple net of cost |
|---|---|---|---|---|---|
| PHI-TIME-4h | A | 1239 | 5.56929 | 0.293558 | -0.330441 |
| PHI-TIME-4h | B (info-only) | 1146 | 5.05208 | 0.327096 | -0.337465 |
| PHI-TIME-1d | A | 211 | 16.496 | 0.0984404 | -0.201083 |
| PHI-TIME-1d | B (info-only) | 214 | 14.8193 | 0.108281 | -0.26924 |

**results.md › CX / phi twin overlap (counts only, from saved trade files)**

| variant | block | n PHI trades | n CX trades | shared entries | shared round trips |
|---|---|---|---|---|---|
| PHI-TIME-4h | A | 1239 | 1289 | 1135 | 10 |
| PHI-TIME-4h | B (info-only) | not measured | not measured | not measured | not measured |
| PHI-TIME-1d | A | 211 | 224 | 207 | 0 |
| PHI-TIME-1d | B (info-only) | not measured | not measured | not measured | not measured |

**results.md › Cost rows (Kraken primary pf and 2x; BUS sensitivity only)**

| variant | block | row | trades | mean net/trade | total return | max DD |
|---|---|---|---|---|---|---|
| PHI-TIME-4h | A | Kraken primary (pass/fail) | 1239 | -0.00164659 | -0.875969 | -0.877316 |
| PHI-TIME-4h | A | Kraken 2x hurdle | 837 | -0.00363103 | -0.953922 | -0.953922 |
| PHI-TIME-4h | A | maker sensitivity | 1269 | -0.000827331 | -0.666116 | -0.687338 |
| PHI-TIME-4h | A | gross (no fee) sensitivity | 1275 | 2.44242e-05 | -0.0129517 | -0.266837 |
| PHI-TIME-4h | A | Binance.US sensitivity only | 1274 | -7.76896e-05 | -0.13349 | -0.304087 |
| PHI-TIME-4h | A | Binance.US 2x sensitivity only | 1269 | -0.000158809 | -0.218102 | -0.344465 |
| PHI-TIME-4h | A | ref 0.70% sensitivity | 1270 | -0.000664752 | -0.58949 | -0.635303 |
| PHI-TIME-4h | A | ref 1.40% sensitivity | 1257 | -0.00131824 | -0.818307 | -0.831057 |
| PHI-TIME-4h | B (info-only) | Kraken primary (pass/fail) | 1146 | -0.00168732 | -0.862767 | -0.866527 |
| PHI-TIME-4h | B (info-only) | Kraken 2x hurdle | 859 | -0.0034229 | -0.949742 | -0.950055 |
| PHI-TIME-4h | B (info-only) | maker sensitivity | 1141 | -0.000868605 | -0.647658 | -0.675782 |
| PHI-TIME-4h | B (info-only) | gross (no fee) sensitivity | 1145 | 9.20732e-05 | 0.0562048 | -0.215084 |
| PHI-TIME-4h | B (info-only) | Binance.US sensitivity only | 1145 | -2.53977e-07 | -0.0497972 | -0.248487 |
| PHI-TIME-4h | B (info-only) | Binance.US 2x sensitivity only | 1145 | -9.37391e-05 | -0.146318 | -0.284991 |
| PHI-TIME-4h | B (info-only) | ref 0.70% sensitivity | 1142 | -0.000645575 | -0.545702 | -0.585911 |
| PHI-TIME-4h | B (info-only) | ref 1.40% sensitivity | 1147 | -0.00140749 | -0.810964 | -0.819094 |
| PHI-TIME-1d | A | Kraken primary (pass/fail) | 211 | -0.00100541 | -0.196069 | -0.25561 |
| PHI-TIME-1d | A | Kraken 2x hurdle | 209 | -0.00156956 | -0.28442 | -0.330944 |
| PHI-TIME-1d | A | maker sensitivity | 211 | -0.000764365 | -0.153685 | -0.220041 |
| PHI-TIME-1d | A | gross (no fee) sensitivity | 211 | -0.000491657 | -0.1034 | -0.177822 |
| PHI-TIME-1d | A | Binance.US sensitivity only | 211 | -0.000518828 | -0.108545 | -0.182098 |
| PHI-TIME-1d | A | Binance.US 2x sensitivity only | 211 | -0.000545999 | -0.11366 | -0.186353 |
| PHI-TIME-1d | A | ref 0.70% sensitivity | 211 | -0.000717809 | -0.145297 | -0.213014 |
| PHI-TIME-1d | A | ref 1.40% sensitivity | 211 | -0.000926435 | -0.182501 | -0.244168 |
| PHI-TIME-1d | B (info-only) | Kraken primary (pass/fail) | 214 | -0.0013462 | -0.255437 | -0.267042 |
| PHI-TIME-1d | B (info-only) | Kraken 2x hurdle | 214 | -0.00194162 | -0.345027 | -0.353845 |
| PHI-TIME-1d | B (info-only) | maker sensitivity | 214 | -0.00105744 | -0.207744 | -0.22782 |
| PHI-TIME-1d | B (info-only) | gross (no fee) sensitivity | 214 | -0.000750782 | -0.153802 | -0.183854 |
| PHI-TIME-1d | B (info-only) | Binance.US sensitivity only | 214 | -0.000783111 | -0.159654 | -0.188652 |
| PHI-TIME-1d | B (info-only) | Binance.US 2x sensitivity only | 214 | -0.00081544 | -0.165467 | -0.193422 |
| ... 2 more matching rows in the file (cap 30) |

**results.md › Descriptive windows (from locked final_phi.py; fresh $1,000 book; no p-value, no gate)**

| variant | window | pf net $ (n) | 2x net $ | maker net $ | gross net $ | Binance.US net $ (sensitivity) | Binance.US 2x net $ | max DD pf |
|---|---|---|---|---|---|---|---|---|
| PHI-TIME-4h | full_10y | -945.504 (1595) | -961.373 | -892.786 | 28.9385 | -187.508 | -341.43 | -0.94607 |
| PHI-TIME-4h | 2022_2027 | -940.362 (1452) | -956.262 | -828.773 | -69.7714 | -223.536 | -340.684 | -0.940899 |
| PHI-TIME-4h | 2026_only | -659.621 (414) | -824.952 | -504.768 | -161.335 | -198.452 | -238.743 | -0.672578 |
| PHI-TIME-1d | full_10y | -400.677 (427) | -531.834 | -327.404 | -238.648 | -248.257 | -257.745 | -0.418472 |
| PHI-TIME-1d | 2022_2027 | -342.341 (321) | -458.557 | -276.86 | -201.753 | -210.045 | -218.252 | -0.348281 |
| PHI-TIME-1d | 2026_only | -118.568 (66) | -159.048 | -98.192 | -76.2373 | -78.42 | -80.5979 | -0.121463 |

**results.md › Verdict summary**

| variant | label | verdict | twin note |
|---|---|---|---|
| PHI-TIME-4h | SCREEN | FAIL | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-TIME-1d | SCREEN | FAIL | same entries as the other family, differs only in exit; not independent confirmation |


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 4 methods, so its rows are keyed by strategy cell, not by method ID.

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
| CX-PHI-TIME-1d, M-0022 | $992.96 / $936.10 / $849.29 / $859.06 | $864.78 / $643.54 / $446.55 / $364.86 | $989.85 / $929.04 / $839.55 / $847.06 | $868.66 / $653.64 / $459.42 / $379.02 | $853.13 / $618.34 / $410.69 / $319.01 | $837.59 / $583.03 / $361.96 / $259.01 | $806.52 / $512.42 / $264.49 / $139.00 | $938.58 / $812.53 / $678.73 / $649.04 | $930.81 / $794.87 / $654.36 / $619.04 | $915.27 / $759.57 / $605.63 / $559.03 |
| CX-PHI-TIME-4h, M-0022 | $1,078.12 / $973.98 / $1,074.49 / $1,368.48 | $536.00 / $191.55 / $99.13 / $99.07 | $1,065.00 / $955.04 / $1,050.77 / $1,337.55 | $553.58 / $216.31 / $125.98 / $131.36 | $488.01 / $121.60 / $7.41 / -$23.28* | $422.45 / $26.89 / -$111.15* / -$177.92* | $291.31 / -$162.53* / -$348.28* / -$487.19* | $848.63 / $642.50 / $659.51 / $827.24 | $815.85 / $595.14 / $600.23 / $749.92 | $750.28 / $500.44 / $481.67 / $595.28 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| CX-PHI-TIME-4h | rule | $536.00 | $191.55 | $99.13 | $99.07 |
| CX-PHI-TIME-4h | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| CX-PHI-TIME-4h | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| CX-PHI-TIME-1d | rule | $864.78 | $643.54 | $446.55 | $364.86 |
| CX-PHI-TIME-1d | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| CX-PHI-TIME-1d | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-04-phi-designs/results-regimes.md`, section "Market conditions split, descriptive only, not gated; no verdict change" (descriptive only; quoted as written). Set-wide: this study folder serves several methods.


Set: `2026-12-04-phi-designs`. Written 2026-12-05 12:58 PM MST. Report-layer only: this file reads saved per-trade outputs. No strategy was re-run and the holdout was not re-run. Verdicts in `results.md` are unchanged.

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

Measured trades in the per-trade CSV: 4659.

## Main table (top-line variants)

### Train (Block A)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| PHI-TIME-4h | Rising | 386 | 156/386 (0.404145) | 139/386 (0.360104) | -0.2518% | -1.8883% | -9.4204% | -46.7519% |  |
| PHI-TIME-4h | Sideways | 306 | 145/306 (0.473856) | 125/306 (0.408497) | 0.7475% | -0.9035% | 15.5791% | -37.8417% |  |
| PHI-TIME-4h | Falling | 479 | 193/479 (0.402923) | 165/479 (0.344468) | -0.0311% | -1.6751% | -9.3648% | -60.3028% |  |
| PHI-TIME-1d | Rising | 76 | 30/76 (0.394737) | 28/76 (0.368421) | -1.6852% | -3.3106% | -2.3630% | -5.6803% |  |
| PHI-TIME-1d | Sideways | 41 | 14/41 (0.341463) | 14/41 (0.341463) | -1.9377% | -3.5574% | -2.0720% | -4.7290% |  |
| PHI-TIME-1d | Falling | 90 | 31/90 (0.344444) | 29/90 (0.322222) | -2.4797% | -4.1068% | -6.3185% | -10.8125% |  |
| PHI-SWING-4h-ST | Rising | 14 | 5/14 (0.357143) | 4/14 (0.285714) | -1.4288% | -3.0594% | -1.3707% | -3.9186% | too few to judge |
| PHI-SWING-4h-ST | Sideways | 8 | 1/8 (0.125000) | 1/8 (0.125000) | -2.2210% | -3.8583% | -2.2515% | -4.6375% | too few to judge |
| PHI-SWING-4h-ST | Falling | 14 | 4/14 (0.285714) | 4/14 (0.285714) | -0.8487% | -2.4881% | -2.0034% | -4.6972% | too few to judge |
| PHI-SWING-4h-S | Rising | 92 | 40/92 (0.434783) | 36/92 (0.391304) | -0.7872% | -2.4231% | -0.8586% | -15.7261% |  |
| PHI-SWING-4h-S | Sideways | 72 | 24/72 (0.333333) | 20/72 (0.277778) | -1.0843% | -2.7169% | -7.9465% | -23.6219% |  |
| PHI-SWING-4h-S | Falling | 73 | 33/73 (0.452055) | 33/73 (0.452055) | 0.7879% | -0.8554% | 5.8276% | -8.2142% |  |
| PHI-SWING-4h-T | Rising | 158 | 59/158 (0.373418) | 55/158 (0.348101) | -1.1484% | -2.7758% | -8.0804% | -28.1643% |  |
| PHI-SWING-4h-T | Sideways | 131 | 49/131 (0.374046) | 46/131 (0.351145) | -0.4018% | -2.0419% | -3.3775% | -26.9203% |  |
| PHI-SWING-4h-T | Falling | 198 | 87/198 (0.439394) | 83/198 (0.419192) | 0.1362% | -1.5079% | 8.7768% | -23.9855% |  |
| PHI-CONF-4h | Rising | 30 | 13/30 (0.433333) | 12/30 (0.400000) | 0.3876% | -1.2684% | 1.2699% | -3.0807% |  |
| PHI-CONF-4h | Sideways | 15 | 4/15 (0.266667) | 4/15 (0.266667) | -1.3730% | -3.0108% | -1.7403% | -4.2844% | too few to judge |
| PHI-CONF-4h | Falling | 21 | 10/21 (0.476190) | 8/21 (0.380952) | 0.9337% | -0.7148% | 0.6128% | -3.2792% | too few to judge |
| PHI-NEST-4h | Rising | 27 | 17/27 (0.629630) | 16/27 (0.592593) | 4.2822% | 2.6054% | 6.0548% | 1.5928% | too few to judge |
| PHI-NEST-4h | Sideways | 20 | 9/20 (0.450000) | 9/20 (0.450000) | 1.2392% | -0.4134% | 1.5860% | -3.2071% | too few to judge |
| PHI-NEST-4h | Falling | 20 | 8/20 (0.400000) | 5/20 (0.250000) | -0.6676% | -2.3086% | -1.2412% | -5.7274% | too few to judge |


_(first 45 of 97 lines; the rest is in the source file.)_

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Study file | `backtests/2026-12-04-phi-designs/report/regime-stats-2026-12-04-phi-designs.csv` |  |
| 2026-12-04 | Study file | `backtests/2026-12-04-phi-designs/report/trades-2026-12-04-phi-designs.csv` |  |
| 2026-12-04 21:30 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L62` | 2026-12-04 21:30 MST — the Owner approves four extra D. Winter phi designs (backtest only) |
| 2026-12-04 22:24 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L81` | 2026-12-04 22:24 MST — D. Winter's own rules added as extra phi tests (relayed by Brain Architect, the Owner 22:20) |
| 2026-12-04 22:42 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L219` | phi-designs PREREG lock (PHI-TIME-4h, PHI-TIME-1d, PHI-SWING-4h-ST, PHI-SWING-4h-S, PHI-SWING-4h-T, PHI-CONF-4h, PHI-NEST-4h on 27 coins point-in-time, 10y Coinbase snaps (sha 6ac2bd786b99) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/data-snapshot/` | 66 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/` | 2 chart files in this folder; none is named for PHI-TIME (charts are per study) |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/phi-fractaleconomics.md` | mentions 2 line(s): L54, L56; e.g. “## What this means for PHI-TIME, PHI-SWING, PHI-CONFLUENCE and PHI-NEST” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | listed in the catalog (prereg_path); mentions 9 line(s): L1, L7, L16, L20, L26, L49 (+3 more); e.g. “# PREREG phi-designs: four D. Winter golden-ratio designs (PHI-TIME, PHI-SWING, PHI-CONF, PHI-NEST), ten-year” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-winter-cycle/PREREG.md` | mentions 3 line(s): L18, L23, L64; e.g. “/ CX cycle-length-exit variants / same dated §3 update (line 218); "Cycle-exit (CX) twins of the phi designs" ” |
| ~2026-12-04 23:16 | Review packet for Overseer 3 | `backtests/2026-12-04-winter-cycle/REVIEW-PACKET-for-O3.md` | mentions 2 line(s): L43, L44; e.g. “/ CX-PHI-TIME-4h / 1614 / 1607 / 1093 / OK-BY-COUNT / 671.1 /” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-04-phi-designs/AMENDMENT-1-2026-12-05-O3-REPORTING.md` | mentions 1 line(s): L34; e.g. “If Block A or Block B has under 100 scored trades, the variant is reported `INSUFFICIENT SAMPLE` and FAIL. Thi” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-04-winter-cycle/AMENDMENT-1-2026-12-05-O3-REPORTING.md` | mentions 3 line(s): L36, L52, L53; e.g. “This applies mechanically to the nine Appendix A UNDERPOWERED-BY-COUNT variants (WC-1d-200-PHI-HALF, WC-1d-200” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-phi-designs-review.md` | mentions 3 line(s): L33, L38, L65; e.g. “- PHI-TIME: setup = confirmed high B with the preceding confirmed low A (A's confirmation precedes B's). The l” |
| 2026-12-05 | Overseer review / clearance | `references/2026-12-05-d-winter-fractal-economics-review.md` | mentions 3 line(s): L43, L48, L84; e.g. “/ 15 / Phi-spaced time projections after a swing / not explicit in Winter's own market text; the team's PHI-TI” |
| ~2026-12-05 00:05 | Code lock / hashes | `backtests/2026-12-04-phi-designs/CODE-HASHES.sha256` |  |
| ~2026-12-05 00:05 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/selftest/` | 11 files (code, logs, data, results csv, charts) |
| 2026-12-05 00:05 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L225` | phi-designs CODE LOCK (code/phi_common.py, phi_signals.py, phi_pipeline.py, final_phi.py, run_phi.py, count_phi.py, self_test_phi.py, make_snapshot_phi.py, and selftest/s (sha f770bc55bc37) |
| ~2026-12-05 00:06 | Appendix A (counts) | `backtests/2026-12-04-phi-designs/APPENDIX-A-counts.tsv` | mentions 2 line(s): L2, L3; e.g. “PHI-TIME-4h 1614 1607 990 671.1 413.4 ok” |
| ~2026-12-05 00:10 | Appendix A (counts) | `backtests/2026-12-04-phi-designs/APPENDIX-A-counts-script.json` |  |
| ~2026-12-05 00:10 | Appendix A (counts) | `backtests/2026-12-04-phi-designs/APPENDIX-A-counts.json` |  |
| ~2026-12-05 00:10 | Review packet for Overseer 3 | `backtests/2026-12-04-phi-designs/REVIEW-PACKET-for-O3.md` | mentions 4 line(s): L28, L38, L39, L46; e.g. “PREREG §0b cites references/SOURCES.md section 3 "D. Winter's golden-ratio market idea" plus the 22:07 MST up” |
| 2026-12-05 00:10 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L228` | phi-designs APPENDIX A: Block A counts only (no return/P&L/stop outcome), power flags at 240; 4 UNDERPOWERED-BY-COUNT (PHI-TIME-1d, PHI-SWING-4h-ST, PHI-CONF-4h, PHI-NEST (sha acac984973f8) |
| 2026-12-05 11:06 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L240` | phi-designs clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding (DSR at cumulative 314, twin ru (sha 72b09940b69b) |
| ~2026-12-05 11:07 | Study file | `backtests/2026-12-04-phi-designs/report/dsr_at_nstar.py` |  |
| 2026-12-05 11:08 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L242` | phi-designs O3 REPORTING AMENDMENT (report-only; no change to signals, entries, exits, costs, or Holm m=7; no new CODE LOCK) (sha 838c309a4676) |
| 2026-12-05 11:08 | PREREG-LOG row | `backtests/PREREG-LOG.md#L243` | phi-designs report-only DSR-at-N* script (reads saved equity CSVs + set var_sr; calls locked stats.dsr) (sha 61c7106ef7fe) |
| 2026-12-05 11:08 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L244` | phi-designs APPENDIX A paperwork (condition 6a): lock APPENDIX-A-counts-script.json and APPENDIX-A-counts.tsv (sha d244e214f164) |
| ~2026-12-05 11:41 | Holdout lock | `backtests/2026-12-04-phi-designs/results-holdout.LOCK` |  |
| ~2026-12-05 11:41 | Results | `backtests/2026-12-04-phi-designs/results-train.json` |  |
| ~2026-12-05 11:41 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/results/` | 42 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:03 | Results | `backtests/2026-12-04-phi-designs/results-holdout.json` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/LEDGER-ROWS.md` | mentions 2 line(s): L1, L2; e.g. “/ 2026-12-04 phi-designs / PHI-TIME-4h / SCREEN / A n=1239 mean=-0.00164659 t=-7.08872 / B n=1146 mean=-0.0016” |
| ~2026-12-05 12:04 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/logs/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/LEDGER-ROWS-from-locked-final.md` | mentions 2 line(s): L1, L2; e.g. “/ 2026-12-04 phi-designs / PHI-TIME-4h / SCREEN / A n=1239 mean=-0.00164659 t=-7.08872 / B n=1146 mean=-0.0016” |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-holdout.json` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-holdout.stderr` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-holdout.stdout` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-train.json` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-train.stderr` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-train.stdout` |  |
| ~2026-12-05 12:04 | Results | `backtests/2026-12-04-phi-designs/report/results-from-locked-final.md` | mentions 12 line(s): L8, L9, L10, L11, L12, L13 (+6 more); e.g. “/ PHI-TIME-4h / SCREEN / A / 1239 / 0.373688 / -0.875969 / -0.877316 / -2.44608 / -0.00164659 / -7.08872 (316)” |
| ~2026-12-05 12:04 | Results | `backtests/2026-12-04-phi-designs/results.json` |  |
| ~2026-12-05 12:06 | Study file | `backtests/2026-12-04-phi-designs/report/write_results_md.py` |  |
| ~2026-12-05 12:06 | Results | `backtests/2026-12-04-phi-designs/results.md` | listed in the catalog (results_path); mentions 54 line(s): L27, L28, L29, L30, L31, L32 (+48 more); e.g. “/ PHI-TIME-4h / SCREEN / A / 1239 / 0.373688 / -0.875969 / -0.877316 / -2.44608 / -7.08872 (316) / -10.5742 / ” |
| 2026-12-05 12:06 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L257` | phi-designs RUN COMPLETE (train 11:09-11:41 MST, holdout once 11:41-12:03 MST, final 12:04 MST; BACKTEST ONLY): 0 of 7 variants passed; 0 CANDIDATE; 3 INSUFFICIENT SAMPLE (sha 952de478b671) |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 2 line(s): L16, L17; e.g. “/ PHI-TIME-1d / — / — / -5.49 / -7.07 / +8.99 / +7.28 / -5.97 / -7.57 / +0.27 / -1.39 / -3.82 / -5.44 /” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 6 line(s): L26, L38, L60, L82, L111, L129; e.g. “/ PHI-TIME-4h / Golden-ratio (phi) designs / 706 / -0.03% / -1.67% / -0.12% / 37% / -2.9% → -102.4% / gross ≤ ” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 8 line(s): L121, L122, L170, L182, L204, L226 (+2 more); e.g. “/ PHI-TIME-1d / — / — / -5.49 / -7.07 / +8.99 / +7.28 / -5.97 / -7.57 / +0.27 / -1.39 / -3.82 / -5.44 /” |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-phi-designs/results-regimes.md` | mentions 16 line(s): L25, L26, L27, L28, L29, L30 (+10 more); e.g. “/ PHI-TIME-4h / Rising / 386 / 156/386 (0.404145) / 139/386 (0.360104) / -0.2518% / -1.8883% / -9.4204% / -46.” |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L262` | phi-designs REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades o (sha 229e4980bf19) |
| ~2026-12-05 13:06 | Results | `backtests/2026-12-04-winter-cycle/report/results-final_wc-first.md` | mentions 2 line(s): L18, L19; e.g. “/ CX-PHI-TIME-4h / SCREEN / 1289 / -0.001159 / -3.582 / 1.0000 / 1212 / -0.001555 / -5.019 / FAIL / /” |
| ~2026-12-05 13:07 | Results | `backtests/2026-12-04-winter-cycle/results.md` | mentions 33 line(s): L22, L49, L50, L51, L52, L53 (+27 more); e.g. “Nine Appendix A UNDERPOWERED-BY-COUNT series flagged next to PBO and G7: WC-1d-200-PHI-HALF, WC-1d-200-PHI-FUL” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 2 line(s): L155, L157; e.g. “### M-0022 Turns at phi-spaced times” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L191; e.g. “### M-0022 Turns at phi-spaced times” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 5 line(s): L38, L39, L46, L77, L78; e.g. “/ PHI-TIME-4h (M-0022) / $536.00 / $501.81 / $191.55 / $634.90 / $99.13 / $933.32 / $99.07 / $59,554.13 / 438/” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md` | mentions 4 line(s): L42, L43, L50, L52; e.g. “/ CX-PHI-TIME-4h (M-0022) / $536.00 / $501.81 / $191.55 / $634.90 / $99.13 / $933.32 / $99.07 / $59,554.13 / 4” |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/code/` | 8 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 2 line(s): L122, L276; e.g. “- **How we test it:** Backtest on ten-year price data, with fake-ratio placebo runs. Round 2 tested one versio” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L352, L558, L688, L710, L1267; e.g. “- **Synopsis:** D. Winter's phi, or golden-ratio, idea can be tested in more than one way, so one failed setu” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 4 line(s): L62, L271, L507, L508; e.g. “/ M-0022 / Turns at phi-spaced times / tested / This hasn't worked so far. Both variants failed after Kraken c” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L93; e.g. “- **M-0022 Turns at phi-spaced times**: What-if $1,000 (CX-PHI-TIME-4h, 1y/2.5y/5y/10y): rule $536.00/$191.55/” |

Trail size: 63 items. FINDINGS.md conclusion IDs mentioning this method: C-08.

By type: Amendment / addendum ×2; Appendix A (counts) ×3; Chart ×1; Code lock / hashes ×1; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×3; Overseer review / clearance ×2; PREREG / plan ×2; PREREG-LOG row ×2; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×1; PREREG-LOG: clearance ×1; PREREG-LOG: run complete ×1; Results ×9; Review packet for Overseer 3 ×2; SOURCES.md line ×1; Study file ×19; Study folder (grouped) ×5.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
