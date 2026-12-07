# M-0023 Phi spacing between swings

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This rule looks for highs and lows whose time or size spacing follows the golden ratio, then trades that pattern on 4-hour bars. The idea is that “phi-shaped” swings might hint at the next turn. All three versions we ran lost money after fees. The two busier versions lost tens of percent in both stretches (for example about −41% then −49%, and about −61% then −55%), and a pickier version had too few trades to judge and also lost money. This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | PHI-SWING; PHI-SWING-4h-ST; PHI-SWING-4h-S; PHI-SWING-4h-T |
| What it is | Phi-designs rule: time and/or size between highs and lows follows phi. Three 4-hour variants (ST, S, T). |
| Where the idea came from | Team's own phi-swing design. |
| Suggested by | the Owner approved the four phi designs, Dec 4, 2026 |
| Pre-registered / locked | Same phi-designs lock as M-0022 |
| Run dates | Dec 5, 2026 (same run as the phi-designs set) |
| PREREG file(s) | backtests/2026-12-04-phi-designs/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** PHI-SWING-4h-ST underpowered (n=36/33)
- **In plain words:** This hasn't worked so far. PHI-SWING-4h-ST: insufficient sample and FAIL (train 36 trades, −12.68%; holdout 33 trades, −5.67%). PHI-SWING-4h-S (INFO-ONLY): train 250 trades, −41.36%; holdout 254 trades, −48.69%; FAIL. PHI-SWING-4h-T: train 511 trades, −60.68%; holdout 503 trades, −55.27%; FAIL.
- **On disk now (backtests/2026-12-04-phi-designs):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-phi-designs/results.md; backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested); [M-0019](M-0019-winter-phi-on-4-hour-bars.md) Winter phi on 4-hour bars (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-04-phi-designs/results.md</summary>

**results.md › Per-variant results (pass/fail = Kraken-primary cost row)**

| variant | label | block | trades | win rate | total return pf | max DD pf | Sharpe (daily, ann. 365) | cluster t (clusters) | trade t | mean net/trade pf | mean 2x | Holm p | ctrl p (placebo / random / shuffle) | DSR n=7 | DSR floor (209) | DSR 314 | DSR N*=330 | gates passed (coded) | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PHI-SWING-4h-ST | SCREEN | A | 36 | 0.25 | -0.126788 | -0.137623 | -1.29404 | -3.80685 (33) | -4.06155 | -0.00374387 | -0.00592398 | 1 | 1 / 0.975025 / 0.974026 | 5.56245e-12 | 5.22045e-23 | 3.09117e-24 | 2.19347e-24 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-SWING-4h-ST | SCREEN | B (info-only) | 33 | 0.393939 | -0.0567464 | -0.0670938 | -0.889172 | -1.60024 (27) | -1.67062 | -0.00174727 | -0.00357942 | 1 | 0.551449 / 0.293706 / 0.32967 | 6.91788e-06 | 5.80374e-13 | 8.67907e-14 | 6.88572e-14 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-SWING-4h-ST | verdict | - | INSUFFICIENT SAMPLE and FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-S | INFORMATION-ONLY | A | 250 | 0.384 | -0.413604 | -0.420829 | -1.88429 | -4.93215 (168) | -5.85731 | -0.00211129 | -0.00416639 | 1 | 1 / 0.841159 / 0.848152 | 1.25795e-16 | 6.55549e-29 | 3.06393e-30 | 2.11434e-30 | False | - |
| PHI-SWING-4h-S | INFORMATION-ONLY | B (info-only) | 254 | 0.314961 | -0.486858 | -0.489873 | -3.2054 | -6.84789 (126) | -7.49378 | -0.00260001 | -0.00440949 | 1 | 1 / 0.901099 / 0.897103 | 9.7237e-17 | 5.83525e-28 | 3.653e-29 | 2.61237e-29 | False | - |
| PHI-SWING-4h-S | verdict | - | FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-T | SCREEN | A | 511 | 0.383562 | -0.606811 | -0.61223 | -1.98553 | -5.81896 (225) | -7.17739 | -0.00179827 | -0.00368872 | 1 | 0.79021 / 0.639361 / 0.631369 | 3.26922e-16 | 1.07367e-27 | 6.19758e-29 | 4.38803e-29 | False | - |
| PHI-SWING-4h-T | SCREEN | B (info-only) | 503 | 0.397614 | -0.55267 | -0.587887 | -2.36349 | -4.19655 (135) | -6.21102 | -0.00156499 | -0.00332742 | 0.0629371 | 0.00899101 / 0.011988 / 0.00599401 | 1.57768e-11 | 9.91919e-21 | 9.72275e-22 | 7.33695e-22 | False | - |
| PHI-SWING-4h-T | verdict | - | FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |

**results.md › Net R:R (counts and ratios only; not a gate)**

| variant | block | scored trades | median stop distance % | median pass/fail cost in R | mean R multiple net of cost |
|---|---|---|---|---|---|
| PHI-SWING-4h-ST | A | 36 | 4.9601 | 0.327367 | -0.748774 |
| PHI-SWING-4h-ST | B (info-only) | 33 | 4.61076 | 0.353369 | -0.349454 |
| PHI-SWING-4h-S | A | 250 | 4.7234 | 0.347599 | -0.422258 |
| PHI-SWING-4h-S | B (info-only) | 254 | 4.83085 | 0.337433 | -0.520003 |
| PHI-SWING-4h-T | A | 511 | 5.26818 | 0.310624 | -0.359653 |
| PHI-SWING-4h-T | B (info-only) | 503 | 4.70832 | 0.351249 | -0.312998 |

**results.md › CX / phi twin overlap (counts only, from saved trade files)**

| variant | block | n PHI trades | n CX trades | shared entries | shared round trips |
|---|---|---|---|---|---|
| PHI-SWING-4h-ST | A | 36 | 36 | 36 | 0 |
| PHI-SWING-4h-ST | B (info-only) | not measured | not measured | not measured | not measured |
| PHI-SWING-4h-S | A | 250 | 247 | 246 | 0 |
| PHI-SWING-4h-S | B (info-only) | not measured | not measured | not measured | not measured |
| PHI-SWING-4h-T | A | not measured | not measured | not measured | not measured |
| PHI-SWING-4h-T | B (info-only) | not measured | not measured | not measured | not measured |

**results.md › Cost rows (Kraken primary pf and 2x; BUS sensitivity only)**

| variant | block | row | trades | mean net/trade | total return | max DD |
|---|---|---|---|---|---|---|
| PHI-SWING-4h-ST | A | Kraken primary (pass/fail) | 36 | -0.00374387 | -0.126788 | -0.137623 |
| PHI-SWING-4h-ST | A | Kraken 2x hurdle | 36 | -0.00592398 | -0.19312 | -0.200886 |
| PHI-SWING-4h-ST | A | maker sensitivity | 36 | -0.00268776 | -0.0927995 | -0.105279 |
| PHI-SWING-4h-ST | A | gross (no fee) sensitivity | 36 | -0.00156376 | -0.0552291 | -0.0729987 |
| PHI-SWING-4h-ST | A | Binance.US sensitivity only | 36 | -0.00168445 | -0.0593343 | -0.0761953 |
| PHI-SWING-4h-ST | A | Binance.US 2x sensitivity only | 36 | -0.00180514 | -0.0634224 | -0.0793815 |
| PHI-SWING-4h-ST | A | ref 0.70% sensitivity | 36 | -0.00248786 | -0.086224 | -0.0990201 |
| PHI-SWING-4h-ST | A | ref 1.40% sensitivity | 36 | -0.00341196 | -0.11624 | -0.127574 |
| PHI-SWING-4h-ST | B (info-only) | Kraken primary (pass/fail) | 33 | -0.00174727 | -0.0567464 | -0.0670938 |
| PHI-SWING-4h-ST | B (info-only) | Kraken 2x hurdle | 33 | -0.00357942 | -0.112281 | -0.119813 |
| PHI-SWING-4h-ST | B (info-only) | maker sensitivity | 33 | -0.00085665 | -0.0285584 | -0.0444739 |
| PHI-SWING-4h-ST | B (info-only) | gross (no fee) sensitivity | 33 | 8.48712e-05 | 0.00212196 | -0.034292 |
| PHI-SWING-4h-ST | B (info-only) | Binance.US sensitivity only | 33 | -1.05598e-05 | -0.00103036 | -0.0354494 |
| PHI-SWING-4h-ST | B (info-only) | Binance.US 2x sensitivity only | 33 | -0.000105991 | -0.00417323 | -0.0366056 |
| PHI-SWING-4h-ST | B (info-only) | ref 0.70% sensitivity | 33 | -0.000694423 | -0.0233366 | -0.0426157 |
| PHI-SWING-4h-ST | B (info-only) | ref 1.40% sensitivity | 33 | -0.00147372 | -0.0481724 | -0.0591248 |
| PHI-SWING-4h-S | A | Kraken primary (pass/fail) | 250 | -0.00211129 | -0.413604 | -0.420829 |
| PHI-SWING-4h-S | A | Kraken 2x hurdle | 250 | -0.00416639 | -0.650103 | -0.652962 |
| PHI-SWING-4h-S | A | maker sensitivity | 250 | -0.00110786 | -0.245966 | -0.2604 |
| PHI-SWING-4h-S | A | gross (no fee) sensitivity | 250 | -5.17207e-05 | -0.0179904 | -0.0931673 |
| PHI-SWING-4h-S | A | Binance.US sensitivity only | 250 | -0.000154602 | -0.0429156 | -0.100963 |
| PHI-SWING-4h-S | A | Binance.US 2x sensitivity only | 250 | -0.000257482 | -0.0672133 | -0.108694 |
| PHI-SWING-4h-S | A | ref 0.70% sensitivity | 250 | -0.000929723 | -0.211582 | -0.22797 |
| PHI-SWING-4h-S | A | ref 1.40% sensitivity | 250 | -0.00180773 | -0.367226 | -0.376203 |
| PHI-SWING-4h-S | B (info-only) | Kraken primary (pass/fail) | 254 | -0.00260001 | -0.486858 | -0.489873 |
| PHI-SWING-4h-S | B (info-only) | Kraken 2x hurdle | 254 | -0.00440949 | -0.676941 | -0.677892 |
| PHI-SWING-4h-S | B (info-only) | maker sensitivity | 254 | -0.00173492 | -0.360176 | -0.36487 |
| PHI-SWING-4h-S | B (info-only) | gross (no fee) sensitivity | 254 | -0.00082617 | -0.193604 | -0.209068 |
| PHI-SWING-4h-S | B (info-only) | Binance.US sensitivity only | 254 | -0.000918912 | -0.212403 | -0.226252 |
| PHI-SWING-4h-S | B (info-only) | Binance.US 2x sensitivity only | 254 | -0.00101165 | -0.230768 | -0.243065 |
| ... 18 more matching rows in the file (cap 30) |

**results.md › Descriptive windows (from locked final_phi.py; fresh $1,000 book; no p-value, no gate)**

| variant | window | pf net $ (n) | 2x net $ | maker net $ | gross net $ | Binance.US net $ (sensitivity) | Binance.US 2x net $ | max DD pf |
|---|---|---|---|---|---|---|---|---|
| PHI-SWING-4h-ST | full_10y | -176.34 (69) | -283.718 | -118.708 | -53.2243 | -60.3035 | -67.331 | -0.188737 |
| PHI-SWING-4h-ST | 2022_2027 | -128.011 (52) | -214.34 | -82.9 | -32.4513 | -37.9392 | -43.3969 | -0.142074 |
| PHI-SWING-4h-ST | 2026_only | -25.2001 (13) | -47.0255 | -14.4074 | -2.92414 | -4.05448 | -5.18371 | -0.0427713 |
| PHI-SWING-4h-S | full_10y | -699.096 (504) | -885.566 | -517.551 | -208.111 | -246.204 | -282.471 | -0.699381 |
| PHI-SWING-4h-S | 2022_2027 | -619.714 (365) | -815.446 | -461.755 | -224.67 | -252.837 | -279.987 | -0.624579 |
| PHI-SWING-4h-S | 2026_only | -167.62 (76) | -281.219 | -105.484 | -34.3422 | -42.2671 | -50.1287 | -0.193597 |
| PHI-SWING-4h-T | full_10y | -824.529 (1013) | -944.097 | -560.82 | 103.81 | 6.81666 | -83.8764 | -0.828033 |
| PHI-SWING-4h-T | 2022_2027 | -725.513 (740) | -922.257 | -451.873 | 94.4506 | 19.9485 | -51.7787 | -0.728142 |
| PHI-SWING-4h-T | 2026_only | -328.838 (166) | -532.019 | -195.304 | -33.0739 | -52.3133 | -69.7037 | -0.352204 |

**results.md › Verdict summary**

| variant | label | verdict | twin note |
|---|---|---|---|
| PHI-SWING-4h-ST | SCREEN | INSUFFICIENT SAMPLE and FAIL | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-S | INFORMATION-ONLY | FAIL | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-T | SCREEN | FAIL | same entries as the other family, differs only in exit; not independent confirmation |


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
| CX-PHI-SWING-4h-S, M-0023 | $1,010.04 / $1,012.42 / $987.14 / $989.06 | $861.21 / $702.98 / $531.53 / $428.38 | $1,006.43 / $1,004.92 / $976.06 / $975.41 | $865.84 / $712.11 / $544.18 / $442.88 | $847.81 / $674.58 / $488.81 / $374.61 | $829.79 / $637.04 / $433.44 / $306.34 | $793.74 / $561.96 / $322.70 / $169.79 | $946.95 / $881.04 / $793.34 / $750.11 | $937.94 / $862.27 / $765.66 / $715.97 | $919.91 / $824.73 / $710.29 / $647.70 |
| CX-PHI-SWING-4h-ST, M-0023 | $973.51 / $1,058.61 / $1,058.37 / $1,049.67 | $949.46 / $1,008.52 / $970.66 / $938.82 | $972.92 / $1,057.39 / $1,056.25 / $1,046.98 | $950.12 / $1,010.00 / $973.29 / $941.97 | $947.19 / $1,003.92 / $962.65 / $928.50 | $944.27 / $997.84 / $952.01 / $915.04 | $938.42 / $985.69 / $930.74 / $888.12 | $963.28 / $1,037.34 / $1,021.15 / $1,002.55 | $961.81 / $1,034.30 / $1,015.83 / $995.82 | $958.89 / $1,028.23 / $1,005.19 / $982.35 |
| CX-PHI-SWING-4h-T, M-0023 | $905.26 / $989.06 / $922.72 / $1,074.15 | $656.33 / $465.39 / $261.27 / $191.88 | $899.24 / $976.39 / $906.68 / $1,052.69 | $664.26 / $482.06 / $280.96 / $215.50 | $634.13 / $418.68 / $200.74 / $108.17 | $604.01 / $355.31 / $120.52 / $0.84 | $543.75 / $228.56 / -$39.92* / -$213.83* | $799.82 / $767.25 / $641.95 / $698.49 | $784.76 / $735.56 / $601.84 / $644.83 | $754.64 / $672.18 / $521.62 / $537.49 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| CX-PHI-SWING-4h-ST | rule | $949.46 | $1,008.52 | $970.66 | $938.82 |
| CX-PHI-SWING-4h-ST | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| CX-PHI-SWING-4h-ST | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| CX-PHI-SWING-4h-S | rule | $861.21 | $702.98 | $531.53 | $428.38 |
| CX-PHI-SWING-4h-S | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| CX-PHI-SWING-4h-S | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| CX-PHI-SWING-4h-T | rule | $656.33 | $465.39 | $261.27 | $191.88 |
| CX-PHI-SWING-4h-T | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| CX-PHI-SWING-4h-T | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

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
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/` | 2 chart files in this folder; none is named for PHI-SWING (charts are per study) |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/phi-fractaleconomics.md` | mentions 2 line(s): L54, L57; e.g. “## What this means for PHI-TIME, PHI-SWING, PHI-CONFLUENCE and PHI-NEST” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | listed in the catalog (prereg_path); mentions 14 line(s): L1, L7, L17, L20, L27, L28 (+8 more); e.g. “# PREREG phi-designs: four D. Winter golden-ratio designs (PHI-TIME, PHI-SWING, PHI-CONF, PHI-NEST), ten-year” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-winter-cycle/PREREG.md` | mentions 4 line(s): L18, L23, L64, L103; e.g. “/ CX cycle-length-exit variants / same dated §3 update (line 218); "Cycle-exit (CX) twins of the phi designs" ” |
| ~2026-12-04 23:16 | Review packet for Overseer 3 | `backtests/2026-12-04-winter-cycle/REVIEW-PACKET-for-O3.md` | mentions 3 line(s): L45, L46, L47; e.g. “/ CX-PHI-SWING-4h-ST / 36 / 36 / 36 / UNDERPOWERED-BY-COUNT / 15.0 /” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-04-phi-designs/AMENDMENT-1-2026-12-05-O3-REPORTING.md` | mentions 2 line(s): L9, L34; e.g. “Family of 7, Holm m = 7, cost rule, split, coded G6 at n_trials = 209 in locked code, labels (PHI-SWING-4h-S a” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-04-winter-cycle/AMENDMENT-1-2026-12-05-O3-REPORTING.md` | mentions 5 line(s): L28, L36, L54, L55, L56; e.g. “An INFORMATION-ONLY variant (CX-PHI-SWING-4h-S, CX-PHI-CONF-4h) that otherwise meets the prereg's pass wording” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-phi-designs-review.md` | mentions 4 line(s): L34, L45, L65, L89; e.g. “- PHI-SWING: signal bar is cC, the confirmation bar of low C. size = (B-C)/(B-A) and time use iA, iB, iC, vA, ” |
| 2026-12-05 | Overseer review / clearance | `references/2026-12-05-d-winter-fractal-economics-review.md` | mentions 6 line(s): L32, L40, L41, L50, L79, L80; e.g. “/ 4 / Golden ratio between amplitude peaks ("TWO: golden ratio between amplitude peaks") / ESSAY / **Tested di” |
| ~2026-12-05 00:05 | Code lock / hashes | `backtests/2026-12-04-phi-designs/CODE-HASHES.sha256` |  |
| ~2026-12-05 00:05 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/selftest/` | 11 files (code, logs, data, results csv, charts) |
| 2026-12-05 00:05 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L225` | phi-designs CODE LOCK (code/phi_common.py, phi_signals.py, phi_pipeline.py, final_phi.py, run_phi.py, count_phi.py, self_test_phi.py, make_snapshot_phi.py, and selftest/s (sha f770bc55bc37) |
| ~2026-12-05 00:06 | Appendix A (counts) | `backtests/2026-12-04-phi-designs/APPENDIX-A-counts.tsv` | mentions 3 line(s): L4, L5, L6; e.g. “PHI-SWING-4h-ST 36 36 36 15.0 15.0 UNDERPOWERED-BY-COUNT” |
| ~2026-12-05 00:10 | Appendix A (counts) | `backtests/2026-12-04-phi-designs/APPENDIX-A-counts-script.json` |  |
| ~2026-12-05 00:10 | Appendix A (counts) | `backtests/2026-12-04-phi-designs/APPENDIX-A-counts.json` |  |
| ~2026-12-05 00:10 | Review packet for Overseer 3 | `backtests/2026-12-04-phi-designs/REVIEW-PACKET-for-O3.md` | mentions 4 line(s): L40, L41, L42, L46; e.g. “/ PHI-SWING-4h-ST / SCREEN / 36 / 36 / 36 / UNDERPOWERED-BY-COUNT / 15.0 /” |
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
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/LEDGER-ROWS.md` | mentions 3 line(s): L3, L4, L5; e.g. “/ 2026-12-04 phi-designs / PHI-SWING-4h-ST / SCREEN / A n=36 mean=-0.00374387 t=-3.80685 / B n=33 mean=-0.0017” |
| ~2026-12-05 12:04 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/logs/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/LEDGER-ROWS-from-locked-final.md` | mentions 3 line(s): L3, L4, L5; e.g. “/ 2026-12-04 phi-designs / PHI-SWING-4h-ST / SCREEN / A n=36 mean=-0.00374387 t=-3.80685 / B n=33 mean=-0.0017” |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-holdout.json` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-holdout.stderr` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-holdout.stdout` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-train.json` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-train.stderr` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-train.stdout` |  |
| ~2026-12-05 12:04 | Results | `backtests/2026-12-04-phi-designs/report/results-from-locked-final.md` | mentions 18 line(s): L14, L15, L16, L17, L18, L19 (+12 more); e.g. “/ PHI-SWING-4h-ST / SCREEN / A / 36 / 0.25 / -0.126788 / -0.137623 / -1.29404 / -0.00374387 / -3.80685 (33) / ” |
| ~2026-12-05 12:04 | Results | `backtests/2026-12-04-phi-designs/results.json` |  |
| ~2026-12-05 12:06 | Study file | `backtests/2026-12-04-phi-designs/report/write_results_md.py` |  |
| ~2026-12-05 12:06 | Results | `backtests/2026-12-04-phi-designs/results.md` | listed in the catalog (results_path); mentions 82 line(s): L15, L33, L34, L35, L36, L37 (+76 more); e.g. “PBO (set, CSCV S=16): Block A 0.105206, Block B 0.16589. Near-empty series flagged in PBO and G7: PHI-SWING-4h” |
| 2026-12-05 12:06 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L257` | phi-designs RUN COMPLETE (train 11:09-11:41 MST, holdout once 11:41-12:03 MST, final 12:04 MST; BACKTEST ONLY): 0 of 7 variants passed; 0 CANDIDATE; 3 INSUFFICIENT SAMPLE (sha 952de478b671) |
| ~2026-12-05 12:22 | PREREG / plan | `backtests/2026-12-05-winter-2/PREREG.md` | mentions 1 line(s): L137; e.g. “/ phi-designs (PHI-SWING etc.) / results filed (0 of 7) / idea E uses the same zigzag pivots; the 3-swing comp” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 2 line(s): L14, L15; e.g. “/ PHI-SWING-4h-S / — / — / +0.13 / -1.50 / +0.07 / -1.57 / -0.28 / -1.92 / -0.27 / -1.91 / -0.83 / -2.48 /” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 9 line(s): L30, L36, L42, L75, L80, L92 (+3 more); e.g. “/ PHI-SWING-4h-T / Golden-ratio (phi) designs / 297 / -0.22% / -1.87% / -0.32% / 38% / +3.0% → -44.0% / >10× g” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 11 line(s): L119, L120, L174, L180, L186, L219 (+5 more); e.g. “/ PHI-SWING-4h-S / — / — / +0.13 / -1.50 / +0.07 / -1.57 / -0.28 / -1.92 / -0.27 / -1.91 / -0.83 / -2.48 /” |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-phi-designs/results-regimes.md` | mentions 23 line(s): L31, L32, L33, L34, L35, L36 (+17 more); e.g. “/ PHI-SWING-4h-ST / Rising / 14 / 5/14 (0.357143) / 4/14 (0.285714) / -1.4288% / -3.0594% / -1.3707% / -3.9186” |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L262` | phi-designs REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades o (sha 229e4980bf19) |
| ~2026-12-05 13:06 | Results | `backtests/2026-12-04-winter-cycle/report/results-final_wc-first.md` | mentions 3 line(s): L20, L21, L22; e.g. “/ CX-PHI-SWING-4h-ST / SCREEN / 36 / -0.001305 / -0.998 / 1.0000 / 33 / -0.000384 / -0.181 / FAIL / insufficie” |
| ~2026-12-05 13:07 | Results | `backtests/2026-12-04-winter-cycle/results.md` | mentions 49 line(s): L22, L55, L56, L57, L58, L59 (+43 more); e.g. “Nine Appendix A UNDERPOWERED-BY-COUNT series flagged next to PBO and G7: WC-1d-200-PHI-HALF, WC-1d-200-PHI-FUL” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 2 line(s): L174, L176; e.g. “### M-0023 Phi spacing between swings” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L197; e.g. “### M-0023 Phi spacing between swings” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 6 line(s): L40, L41, L42, L74, L75, L76; e.g. “/ PHI-SWING-4h-ST (M-0023) / $949.46 / $501.81 / $1,008.52 / $634.90 / $970.66 / $933.32 / $938.82 / $59,554.1” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md` | mentions 4 line(s): L44, L45, L46, L52; e.g. “/ CX-PHI-SWING-4h-ST (M-0023) / $949.46 / $501.81 / $1,008.52 / $634.90 / $970.66 / $933.32 / $938.82 / $59,55” |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/code/` | 8 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 2 line(s): L122, L276; e.g. “- **How we test it:** Backtest on ten-year price data, with fake-ratio placebo runs. Round 2 tested one versio” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L352, L559, L689, L710, L1267; e.g. “- **Synopsis:** D. Winter's phi, or golden-ratio, idea can be tested in more than one way, so one failed setu” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 5 line(s): L63, L272, L504, L505, L506; e.g. “/ M-0023 / Phi spacing between swings / tested; PHI-SWING-4h-ST underpowered (n=36/33) / This hasn't worked so” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L94; e.g. “- **M-0023 Phi spacing between swings**: What-if $1,000 (CX-PHI-SWING-4h-ST, 1y/2.5y/5y/10y): rule $949.46/$1,” |

Trail size: 65 items. FINDINGS.md conclusion IDs mentioning this method: C-08.

By type: Amendment / addendum ×2; Appendix A (counts) ×3; Chart ×1; Code lock / hashes ×1; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×4; Overseer review / clearance ×2; PREREG / plan ×3; PREREG-LOG row ×2; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×1; PREREG-LOG: clearance ×1; PREREG-LOG: run complete ×1; Results ×9; Review packet for Overseer 3 ×2; SOURCES.md line ×1; Study file ×19; Study folder (grouped) ×5.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
