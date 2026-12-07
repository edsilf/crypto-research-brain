# M-0026 Winter cycle rules (FFT cycle forecast family)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This family looks for the strongest repeating price cycles in recent windows, keeps ones spaced by the golden ratio (and a few related filters), and buys when the combined cycle turns up. The idea is that those repeating waves can be projected forward. Of the 13 versions we scored, none passed, five clearly lost with enough trades to judge, and eight had too few trades for a verdict. None of them is eligible for paper trading under this test plan. This hasn't worked so far in the versions we could judge.

| Field | Detail |
|---|---|
| Also known as | WINTER-CYCLE; WC-1d-200-PHI-HALF; WC-1d-200-PHI-FULL; WC-1d-200-STRONG-HALF; WC-1d-200-PV-HALF; WC-1d-200-AMP-HALF; WC-1d-MULTI-HALF; CX-PHI-* |
| What it is | Find the strongest repeating price cycles over recent windows, keep ones spaced by the golden ratio (and related strength/volume/amplitude filters), and buy when the combined cycle turns up. Includes cross-check CX variants that share entry code with the phi-designs set. |
| Where the idea came from | D. Winter / FractalWave FFT cycle forecast (goldenmean.info, fractalwave.works). Team stand-in for Winter's private threshold. |
| Suggested by | D. Winter material; the Owner asked the team to test Winter's market method |
| Pre-registered / locked | PREREG sha 1d6367e3; Overseer 3 CLEARED-WITH-CONDITIONS 11:01 MST Dec 5 (review sha ca42c21b); Lead Brain key followed; Amendment 1 report-only |
| Run dates | Train 11:07-12:09 MST, holdout once 12:09-13:04 MST, final 13:04 MST; results.md written 1:07 PM MST Dec 5, 2026 (sha b42898233afbba2b…); RUN COMPLETE logged 1:07 PM MST Dec 5, 2026 |
| PREREG file(s) | backtests/2026-12-04-winter-cycle/PREREG.md; AMENDMENT-1-2026-12-05-O3-REPORTING.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** 8 of 13 INSUFFICIENT SAMPLE (n < 100 in either block): PHI-HALF 62/41, PHI-FULL 67/46, PV-HALF 4/5, AMP-HALF 24/20, MULTI-HALF 1/0, CX-PHI-SWING-4h-ST 36/33, CX-PHI-CONF-4h 72/65, CX-PHI-NEST-4h 71/55. 5 FAIL with n >= 100 in both blocks: STRONG-HALF 503/577, CX-PHI-TIME-4h 1289/1212, CX-PHI-TIME-1d 224/256, CX-PHI-SWING-4h-S 247/255, CX-PHI-SWING-4h-T 518/494.
- **In plain words:** CANDIDATE or information-only pass: 0 of 13. INSUFFICIENT SAMPLE (no verdict): 8 of 13. FAIL: 5 of 13. 0 of 13 is eligible for paper under this prereg. PBO (set, CSCV S=16, 12,870 splits): Block A 0.708780; Block B 0.244833. G7 (PBO <= 0.5) fails on Block A and holds on Block B. Binding DSR for a CANDIDATE is DSR >= 0.95 at N* = 330. Every variant carries the R:R-NON-COMPLIANT label (planned WC reward 3% vs 5% stop). results.md sha b42898233afbba2bfc5d55a3606811e98734a0edf22a629b9c434525882703f0, written 2026-12-05 13:07 MST.
- **On disk now (backtests/2026-12-04-winter-cycle):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-winter-cycle/results.md; backtests/2026-12-04-winter-cycle/results-train.json; backtests/2026-12-04-winter-cycle/results-holdout.json; backtests/2026-12-04-winter-cycle/results.json; backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md
- **Charts:** findings/market-regimes/charts/winter-cycle-mood-split-train-holdout.png
- **Related methods / re-tests:** [M-0022](M-0022-turns-at-phi-spaced-times.md) Turns at phi-spaced times (tested); [M-0023](M-0023-phi-spacing-between-swings.md) Phi spacing between swings (tested); [M-0024](M-0024-phi-flag-plus-0-618-1-618-price-levels.md) Phi flag plus 0.618 / 1.618 price levels (tested); [M-0025](M-0025-nested-phi-cycles-on-several-timeframes.md) Nested phi cycles on several timeframes (tested); [M-0009](M-0009-cycle-phase-dca-filter.md) Cycle-phase DCA filter (tested); [M-0027](M-0027-fractalwave-length-cycle-windows.md) FractalWave-length cycle windows (tested); [M-0028](M-0028-cross-coin-harmonic-ranking.md) Cross-coin harmonic ranking (tested); [M-0029](M-0029-shrinking-swing-compression.md) Shrinking-swing compression (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0026-T1:** changes more than timing — not a pure timing variant: Ensemble vote and average target price
- **M-0026-T2:** changes more than timing — not a pure timing variant: Target price exit
- **M-0026-T3:** changes more than timing — not a pure timing variant: 3% minimum target

### Numbers pulled verbatim from the result files

<details><summary>results.md › ## Verdict summary</summary>

**results.md › Verdict summary**


| variant | label | Block A n | Block B n | verdict |
|---|---|---|---|---|
| WC-1d-200-PHI-HALF | SCREEN | 62 | 41 | INSUFFICIENT SAMPLE (no verdict) |
| WC-1d-200-PHI-FULL | SCREEN | 67 | 46 | INSUFFICIENT SAMPLE (no verdict) |
| WC-1d-200-STRONG-HALF | SCREEN | 503 | 577 | FAIL |
| WC-1d-200-PV-HALF | SCREEN | 4 | 5 | INSUFFICIENT SAMPLE (no verdict) |
| WC-1d-200-AMP-HALF | SCREEN | 24 | 20 | INSUFFICIENT SAMPLE (no verdict) |
| WC-1d-MULTI-HALF | SCREEN | 1 | 0 | INSUFFICIENT SAMPLE (no verdict) |
| CX-PHI-TIME-4h | SCREEN | 1289 | 1212 | FAIL |
| CX-PHI-TIME-1d | SCREEN | 224 | 256 | FAIL |
| CX-PHI-SWING-4h-ST | SCREEN | 36 | 33 | INSUFFICIENT SAMPLE (no verdict) |
| CX-PHI-SWING-4h-S | INFORMATION-ONLY | 247 | 255 | FAIL |
| CX-PHI-SWING-4h-T | SCREEN | 518 | 494 | FAIL |
| CX-PHI-CONF-4h | INFORMATION-ONLY | 72 | 65 | INSUFFICIENT SAMPLE (no verdict) |
| CX-PHI-NEST-4h | SCREEN | 71 | 55 | INSUFFICIENT SAMPLE (no verdict) |

CANDIDATE or information-only pass: 0 of 13. INSUFFICIENT SAMPLE (no verdict): 8 of 13. FAIL: 5 of 13. 0 of 13 is eligible for paper under this prereg. After this run, later studies must include these 13 trials in the team's cumulative count (already inside N* = 330).

Every line carries the SURVIVORSHIP tag, the mixed Block A note, the split-move disclosure, the R:R-NON-COMPLIANT label, and (for CX-*) the twin sentence. Block B is info-only and cannot promote a variant. No result is called confirmed.

BACKTEST ONLY.




</details>

## Fees: before and after, five cheapest venues

Source: `backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). 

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
| WC-1d-200-AMP-HALF, M-0026 | $964.10 / $929.39 / $946.47 / $982.59 | $951.69 / $901.84 / $900.64 / $911.22 | $963.79 / $928.71 / $945.36 / $980.86 | $951.85 / $902.47 / $901.87 / $913.09 | $950.32 / $899.11 / $896.29 / $904.40 | $948.79 / $895.74 / $890.72 / $895.71 | $945.73 / $889.01 / $879.57 / $878.34 | $958.74 / $917.61 / $926.96 / $952.18 | $957.98 / $915.93 / $924.17 / $947.84 | $956.44 / $912.56 / $918.60 / $939.15 |
| WC-1d-200-PHI-FULL, M-0026 | $922.29 / $979.89 / $968.63 / $1,058.88 | $887.84 / $903.80 / $865.02 / $873.91 | $921.43 / $978.02 / $966.09 / $1,054.37 | $888.15 / $905.32 / $867.02 / $878.59 | $883.89 / $896.00 / $854.32 / $856.06 | $879.62 / $886.67 / $841.62 / $833.52 | $871.09 / $868.03 / $816.22 / $788.45 | $907.35 / $947.26 / $924.18 / $980.00 | $905.22 / $942.60 / $917.83 / $968.73 | $900.95 / $933.28 / $905.13 / $946.20 |
| WC-1d-200-PHI-HALF, M-0026 | $941.57 / $928.41 / $913.67 / $1,014.92 | $909.69 / $865.38 / $824.71 / $849.24 | $940.77 / $926.86 / $911.49 / $1,010.89 | $909.91 / $866.57 / $826.38 / $853.41 | $905.95 / $858.85 / $815.46 / $833.22 | $901.99 / $851.12 / $804.55 / $813.03 | $894.08 / $835.66 / $782.73 / $772.65 | $927.72 / $901.36 / $875.48 / $944.26 | $925.74 / $897.49 / $870.02 / $934.17 | $921.78 / $889.76 / $859.11 / $913.98 |
| WC-1d-200-PV-HALF, M-0026 | $992.77 / $1,020.66 / $1,015.53 / $1,006.15 | $989.60 / $1,012.19 / $1,005.47 / $991.24 | $992.69 / $1,020.46 / $1,015.28 / $1,005.79 | $989.63 / $1,012.37 / $1,005.73 / $991.79 | $989.24 / $1,011.34 / $1,004.51 / $989.99 | $988.85 / $1,010.30 / $1,003.28 / $988.19 | $988.06 / $1,008.23 / $1,000.84 / $984.60 | $991.39 / $1,017.04 / $1,011.24 / $999.87 | $991.20 / $1,016.52 / $1,010.63 / $998.97 | $990.81 / $1,015.48 / $1,009.41 / $997.17 |
| WC-1d-200-STRONG-HALF, M-0026 | $882.40 / $728.81 / $790.66 / $1,516.05 | $595.38 / $249.54 / $145.41 / $185.35 | $875.49 / $717.25 / $774.98 / $1,483.65 | $605.83 / $266.49 / $163.41 / $220.05 | $571.25 / $208.70 / $85.00 / $58.05 | $536.68 / $150.91 / $6.60 / -$103.95* | $467.54 / $35.33 / -$150.21* / -$427.96* | $761.40 / $526.55 / $516.24 / $949.05 | $744.11 / $497.65 / $477.04 / $868.05 | $709.54 / $439.86 / $398.63 / $706.05 |
| WC-1d-MULTI-HALF, M-0026 | $1,000.00 / $1,000.00 / $999.36 / $999.36 | $1,000.00 / $1,000.00 / $997.68 / $997.68 | $1,000.00 / $1,000.00 / $999.32 / $999.32 | $1,000.00 / $1,000.00 / $997.76 / $997.76 | $1,000.00 / $1,000.00 / $997.56 / $997.56 | $1,000.00 / $1,000.00 / $997.36 / $997.36 | $1,000.00 / $1,000.00 / $996.96 / $996.96 | $1,000.00 / $1,000.00 / $998.66 / $998.66 | $1,000.00 / $1,000.00 / $998.56 / $998.56 | $1,000.00 / $1,000.00 / $998.36 / $998.36 |
| M-0003 buy-and-hold, BTC | $514.22 / $648.42 / $949.33 / $60,059.83 | $501.81 / $634.90 / $933.32 / $59,554.13 | $513.92 / $648.09 / $948.94 / $60,047.62 | $502.24 / $635.37 / $933.87 / $59,571.48 | $500.74 / $633.73 / $931.93 / $59,510.44 | $499.24 / $632.10 / $930.00 / $59,449.39 | $496.25 / $628.84 / $926.13 / $59,327.31 | $508.98 / $642.71 / $942.56 / $59,846.17 | $508.23 / $641.89 / $941.60 / $59,815.65 | $506.73 / $640.26 / $939.66 / $59,754.61 |
| M-0003 buy-and-hold, ETH | $473.02 / $375.42 / $354.60 / $211,935.98 | $461.18 / $364.38 / $343.72 / $210,205.16 | $472.73 / $375.15 / $354.33 / $211,893.40 | $461.37 / $364.55 / $343.89 / $210,232.62 | $459.91 / $363.19 / $342.55 / $210,019.70 | $458.45 / $361.83 / $341.21 / $209,806.78 | $455.54 / $359.11 / $338.54 / $209,380.94 | $467.92 / $370.67 / $349.91 / $211,190.76 | $467.19 / $369.99 / $349.25 / $211,084.30 | $465.74 / $368.63 / $347.91 / $210,871.38 |
| M-0003 buy-and-hold, SOL | $459.81 / $356.58 / $327.98 / $1,491.30 | $448.04 / $345.66 / $317.29 / $1,471.13 | $459.52 / $356.31 / $327.72 / $1,490.81 | $448.26 / $345.86 / $317.49 / $1,471.50 | $446.82 / $344.52 / $316.18 / $1,469.03 | $445.37 / $343.18 / $314.86 / $1,466.55 | $442.49 / $340.50 / $312.24 / $1,461.60 | $454.76 / $351.89 / $323.39 / $1,482.64 | $454.03 / $351.22 / $322.73 / $1,481.40 | $452.59 / $349.88 / $321.42 / $1,478.93 |
| M-0003 buy-and-hold, basket | $482.35 / $460.14 / $543.97 / $1,088.45 | $470.34 / $448.31 / $531.44 / $1,071.47 | $482.06 / $459.85 / $543.66 / $1,088.03 | $470.62 / $448.59 / $531.75 / $1,071.87 | $469.15 / $447.15 / $530.22 / $1,069.80 | $467.69 / $445.70 / $528.69 / $1,067.72 | $464.76 / $442.82 / $525.64 / $1,063.58 | $477.22 / $455.09 / $538.62 / $1,081.19 | $476.49 / $454.37 / $537.86 / $1,080.16 | $475.02 / $452.92 / $536.33 / $1,078.09 |
| M-0003 buy-and-hold, basket_btceth | $493.62 / $511.92 / $651.96 / $135,997.90 | $481.49 / $499.64 / $638.52 / $134,879.65 | $493.32 / $511.62 / $651.64 / $135,970.51 | $481.80 / $499.96 / $638.88 / $134,902.05 | $480.32 / $498.46 / $637.24 / $134,765.07 | $478.85 / $496.97 / $635.61 / $134,628.09 | $475.89 / $493.98 / $632.34 / $134,354.12 | $488.45 / $506.69 / $646.24 / $135,518.47 | $487.71 / $505.94 / $645.42 / $135,449.98 | $486.23 / $504.44 / $643.79 / $135,313.00 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| WC-1d-200-PHI-HALF | rule | $909.69 | $865.38 | $824.71 | $849.24 |
| WC-1d-200-PHI-HALF | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| WC-1d-200-PHI-HALF | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| WC-1d-200-PHI-FULL | rule | $887.84 | $903.80 | $865.02 | $873.91 |
| WC-1d-200-PHI-FULL | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| WC-1d-200-PHI-FULL | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| WC-1d-200-STRONG-HALF | rule | $595.38 | $249.54 | $145.41 | $185.35 |
| WC-1d-200-STRONG-HALF | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| WC-1d-200-STRONG-HALF | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| WC-1d-200-PV-HALF | rule | $989.60 | $1,012.19 | $1,005.47 | $991.24 |
| WC-1d-200-PV-HALF | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| WC-1d-200-PV-HALF | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| WC-1d-200-AMP-HALF | rule | $951.69 | $901.84 | $900.64 | $911.22 |
| WC-1d-200-AMP-HALF | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| WC-1d-200-AMP-HALF | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| WC-1d-MULTI-HALF | rule | $1,000.00 | $1,000.00 | $997.68 | $997.68 |
| WC-1d-MULTI-HALF | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| WC-1d-MULTI-HALF | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-04-winter-cycle/results.md`, section "Market-conditions split (descriptive only; not a gate; no verdict change)" (descriptive only; quoted as written).


Added after the holdout and after the locked final step, from saved trade files only, following findings/market-regimes/REGIME-RULE.md exactly. This block does not change any verdict, gate, cost row or Holm m. It is not a signal.

View 1 label: for coin C on UTC day D, R = close(D-1) / close(D-91) - 1 from raw/history10y/1d Coinbase daily closes (placeholder bars dropped). Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%. First 91 days of a coin's history are Unlabeled and are left out of the Rising/Sideways/Falling table, counted separately. A trade gets the label of its own coin on its entry day (UTC).
Per-trade mean = average of each trade's return on its own position size (gross/notional or net/notional). Regime total = those trades compounded on account equity (P&L / equity at entry), in entry-time order, as if only those trades happened; overlaps are ignored, so totals are a rough guide. Win rate = share of trades with net > 0 after Kraken-primary costs (gross win rate also shown). Cells with fewer than 30 trades are marked "too few to judge". Scored trades only.
Per-trade CSV: <brain-root>/backtests/2026-12-04-winter-cycle/report/trades-all.csv (entry/exit time, coin, variant, block, gross and net return, regime). Chart: <brain-root>/findings/market-regimes/charts/winter-cycle-mood-split-train-holdout.png.

### All 13 variants pooled

| block | regime | trades | mean gross | mean net (Kraken) | win rate (net) | win rate (gross) | total gross (on equity) | total net (on equity) | note |
|---|---|---|---|---|---|---|---|---|---|
| train | Rising | 1065 | 0.008411 | -0.008049 | 0.280751 | 0.345540 | 1.243093 | -0.610917 |  |
| train | Sideways | 780 | 0.005080 | -0.011415 | 0.310256 | 0.405128 | 0.447340 | -0.600264 |  |
| train | Falling | 1158 | 0.003312 | -0.013125 | 0.289292 | 0.361831 | 0.409695 | -0.789972 |  |
| train | Unlabeled | 115 | 0.002394 | -0.014009 | 0.260870 | 0.347826 | 0.022555 | -0.153278 |  |
| holdout | Rising | 861 | -0.005242 | -0.021728 | 0.254355 | 0.313589 | -0.377400 | -0.849679 |  |
| holdout | Sideways | 737 | -0.000640 | -0.017122 | 0.248304 | 0.316147 | -0.076203 | -0.726005 |  |
| holdout | Falling | 1436 | -0.000459 | -0.016987 | 0.275070 | 0.363510 | -0.103891 | -0.916634 |  |
| holdout | Unlabeled | 25 | -0.002547 | -0.019747 | 0.280000 | 0.280000 | -0.007119 | -0.048943 | too few to judge |

### Per variant (Rising / Sideways / Falling only)

| variant | block | regime | trades | mean gross | mean net (Kraken) | win rate (net) | total gross (on equity) | total net (on equity) | note |
|---|---|---|---|---|---|---|---|---|---|
| WC-1d-200-PHI-HALF | train | Rising | 19 | 0.007051 | -0.009322 | 0.315789 | 0.012651 | -0.018360 | too few to judge |
| WC-1d-200-PHI-HALF | train | Sideways | 23 | 0.029883 | 0.012948 | 0.434783 | 0.070415 | 0.029617 | too few to judge |
| WC-1d-200-PHI-HALF | train | Falling | 20 | 0.002295 | -0.014105 | 0.300000 | 0.004013 | -0.028393 | too few to judge |
| WC-1d-200-PHI-HALF | holdout | Rising | 4 | -0.043134 | -0.058940 | 0.000000 | -0.017145 | -0.023371 | too few to judge |
| WC-1d-200-PHI-HALF | holdout | Sideways | 5 | 0.033104 | 0.016562 | 0.200000 | 0.016333 | 0.007987 | too few to judge |
| WC-1d-200-PHI-HALF | holdout | Falling | 32 | -0.023668 | -0.039802 | 0.125000 | -0.073671 | -0.120416 |  |
| WC-1d-200-PHI-FULL | train | Rising | 19 | -0.005594 | -0.021846 | 0.263158 | -0.011162 | -0.041263 | too few to judge |
| WC-1d-200-PHI-FULL | train | Sideways | 26 | 0.012773 | -0.004026 | 0.384615 | 0.032893 | -0.011220 | too few to judge |
| WC-1d-200-PHI-FULL | train | Falling | 22 | 0.026325 | 0.009742 | 0.409091 | 0.058517 | 0.020678 | too few to judge |
| WC-1d-200-PHI-FULL | holdout | Rising | 4 | -0.050000 | -0.065750 | 0.000000 | -0.019850 | -0.026042 | too few to judge |
| WC-1d-200-PHI-FULL | holdout | Sideways | 5 | 0.207780 | 0.189814 | 0.200000 | 0.102576 | 0.092978 | too few to judge |
| WC-1d-200-PHI-FULL | holdout | Falling | 37 | -0.027644 | -0.043763 | 0.135135 | -0.097920 | -0.150320 |  |
| WC-1d-200-STRONG-HALF | train | Rising | 190 | 0.026825 | 0.010223 | 0.289474 | 0.590435 | 0.161474 |  |
| WC-1d-200-STRONG-HALF | train | Sideways | 119 | 0.011561 | -0.004959 | 0.285714 | 0.135118 | -0.067281 |  |
| WC-1d-200-STRONG-HALF | train | Falling | 194 | 0.004296 | -0.012058 | 0.319588 | 0.081070 | -0.212860 |  |
| WC-1d-200-STRONG-HALF | holdout | Rising | 151 | -0.011671 | -0.028156 | 0.185430 | -0.165176 | -0.349431 |  |
| WC-1d-200-STRONG-HALF | holdout | Sideways | 120 | -0.017006 | -0.033450 | 0.175000 | -0.186505 | -0.332493 |  |
| WC-1d-200-STRONG-HALF | holdout | Falling | 306 | -0.003553 | -0.020112 | 0.238562 | -0.112572 | -0.465593 |  |
| WC-1d-200-PV-HALF | train | Rising | 1 | -0.050000 | -0.066560 | 0.000000 | -0.005000 | -0.006656 | too few to judge |
| WC-1d-200-PV-HALF | train | Sideways | 3 | -0.030647 | -0.047317 | 0.000000 | -0.009177 | -0.014139 | too few to judge |
| WC-1d-200-PV-HALF | train | Falling | 0 | not measured | not measured | not measured | not measured | not measured | too few to judge |

_(first 45 of 102 lines; the rest is in the source file.)_

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 21:33 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L71` | 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking |
| 2026-12-04 22:24 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L81` | 2026-12-04 22:24 MST — D. Winter's own rules added as extra phi tests (relayed by Brain Architect, the Owner 22:20) |
| 2026-12-04 22:48 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L220` | winter-cycle PREREG (WINTER-CYCLE 6 + CX 7, Holm m = 13, TAU = ln(100), DSR n_trials 264; BACKTEST ONLY) (sha 1d6367e3036c) |
| 2026-12-04 23:04 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L223` | winter-cycle CODE LOCK (15 files chmod 444) after synthetic self-test 120 / 120 PASS (sha dd1b06a8fe73) |
| 2026-12-04 23:04 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L224` | winter-cycle APPENDIX A: Block A counts only (no return/P&L/stop outcome), power flags at 240 (sha e863748a3797) |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/2026-12-04-winter-cycle/prereg/PHI-DESIGNS-COPY-SHAS.txt` |  |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/equity-holdout.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/equity-train.png` |  |
| ~2026-12-04 23:16 | Appendix A (counts) | `backtests/2026-12-04-winter-cycle/APPENDIX-A-counts.json` |  |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-winter-cycle/PREREG.md` | listed in the catalog (prereg_path); mentions 19 line(s): L1, L6, L17, L19, L22, L23 (+13 more); e.g. “# PREREG winter-cycle: D. Winter's own cycle rules (WINTER-CYCLE, 6 variants) + cycle-length-exit variants of” |
| ~2026-12-04 23:16 | README | `backtests/2026-12-04-winter-cycle/README.md` | mentions 2 line(s): L2, L3; e.g. “D. Winter's own FFT cycle rules (WINTER-CYCLE, 6 variants) and Winter cycle-length exits on the phi-design en” |
| ~2026-12-04 23:16 | Review packet for Overseer 3 | `backtests/2026-12-04-winter-cycle/REVIEW-PACKET-for-O3.md` | mentions 14 line(s): L27, L37, L38, L39, L40, L41 (+8 more); e.g. “references/SOURCES.md lines 218–222, dated §3 update 2026-12-04 22:46 MST, names WINTER-CYCLE, the CX twins of” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-04-winter-cycle/code/` | 14 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Code lock / hashes | `backtests/2026-12-04-winter-cycle/prereg/CODE-HASHES.sha256` |  |
| ~2026-12-04 23:16 | Study file | `backtests/2026-12-04-winter-cycle/prereg/DRAFT-HASHES-NOT-A-LOCK.txt` |  |
| ~2026-12-04 23:16 | Study file | `backtests/2026-12-04-winter-cycle/prereg/lock_wc.sh` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-04-winter-cycle/selftest/` | 14 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Self-test | `backtests/2026-12-04-winter-cycle/selftest/selftest-notes.md` | mentions 1 line(s): L8; e.g. “Trivial passes to note: on pure noise and on the non-phi planted market, the phi variants had 0 trades, so the” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-04-winter-cycle/AMENDMENT-1-2026-12-05-O3-REPORTING.md` | listed in the catalog (prereg_path); mentions 9 line(s): L28, L36, L52, L53, L54, L55 (+3 more); e.g. “An INFORMATION-ONLY variant (CX-PHI-SWING-4h-S, CX-PHI-CONF-4h) that otherwise meets the prereg's pass wording” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-winter-2-review.md` | mentions 2 line(s): L19, L79; e.g. “Not locked, and not required by the PREREG: prereg/lock_w2.sh, prereg/WINTER-CYCLE-COPY-SHAS.txt, the selftest” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-winter-cycle-review.md` | mentions 2 line(s): L1, L23; e.g. “# Overseer 3: winter-cycle review (WINTER-CYCLE x6 + CX x7), BACKTEST ONLY” |
| 2026-12-05 | Overseer review / clearance | `references/2026-12-05-d-winter-fractal-economics-review.md` | mentions 7 line(s): L19, L25, L29, L48, L57, L91 (+1 more); e.g. “**Main finding about the sources:** Winter's own sites hold one real market method (the FFT cycle forecast, se” |
| 2026-12-05 10:58 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L117` | 2026-12-05 10:58 MST — Pacing hold removed (the Owner) |
| 2026-12-05 11:06 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L239` | winter-cycle clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding (incl. report-only amendment b (sha ca42c21b5063) |
| 2026-12-05 11:07 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L241` | winter-cycle AMENDMENT 1: Overseer 3 report-only conditions (R:R-NON-COMPLIANT labels, INSUFFICIENT SAMPLE wording, CX twin rule, DSR at cumulative N* = 314, holdout info (sha a59635974284) |
| ~2026-12-05 12:09 | Holdout lock | `backtests/2026-12-04-winter-cycle/results-holdout.LOCK` |  |
| ~2026-12-05 12:09 | Results | `backtests/2026-12-04-winter-cycle/results-train.json` | listed in the catalog (results_path) |
| ~2026-12-05 12:09 | Study folder (grouped) | `backtests/2026-12-04-winter-cycle/results/` | 78 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:22 | PREREG / plan | `backtests/2026-12-05-winter-2/PREREG.md` | mentions 9 line(s): L8, L9, L13, L29, L34, L67 (+3 more); e.g. “- House rules reused (no locked file edited): the WINTER-CYCLE prereg (2026-12-04-winter-cycle/PREREG.md sha 1” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 3 line(s): L35, L36, L37; e.g. “/ WC-1d-200-PHI-FULL / — / — / — / +1.93 / +0.26 / — / — / -3.21 / -4.81 /” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 16 line(s): L13, L41, L43, L44, L45, L52 (+10 more); e.g. “/ WC-1d-200-STRONG-HALF / D. Winter cycle rules (interim) / 341 / +0.98% / -0.68% / +0.88% / 24% / +33.3% → -” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 21 line(s): L59, L140, L141, L142, L157, L185 (+15 more); e.g. “- Winter cycle WC-1d-200-PHI-FULL: +2.7% per trade after fees, but on only 31 trades, which is borderline” |
| ~2026-12-05 13:04 | Study folder (grouped) | `backtests/2026-12-04-winter-cycle/logs/` | 34 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:04 | Results | `backtests/2026-12-04-winter-cycle/results-holdout.json` | listed in the catalog (results_path) |
| ~2026-12-05 13:04 | Results | `backtests/2026-12-04-winter-cycle/results.json` | listed in the catalog (results_path) |
| ~2026-12-05 13:06 | Results | `backtests/2026-12-04-winter-cycle/report/results-final_wc-first.md` | mentions 14 line(s): L1, L12, L13, L14, L15, L16 (+8 more); e.g. “# WINTER-CYCLE results (BACKTEST ONLY)” |
| ~2026-12-05 13:07 | Study file | `backtests/2026-12-04-winter-cycle/report/complete_results.py` |  |
| ~2026-12-05 13:07 | Study file | `backtests/2026-12-04-winter-cycle/report/regime-split.csv` |  |
| ~2026-12-05 13:07 | Study file | `backtests/2026-12-04-winter-cycle/report/trades-all.csv` |  |
| ~2026-12-05 13:07 | Results | `backtests/2026-12-04-winter-cycle/results.md` | listed in the catalog (results_path); mentions 185 line(s): L1, L22, L31, L32, L33, L34 (+179 more); e.g. “# WINTER-CYCLE results (BACKTEST ONLY)” |
| 2026-12-05 13:07 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L264` | winter-cycle RUN COMPLETE (train 11:07-12:09 MST, holdout once 12:09-13:04 MST, final 13:04 MST; review sha prefix ca42c21b50634dad; CODE LOCK dd1b06a8; Amendment 1 a5963 (sha b42898233afb) |
| ~2026-12-05 13:07 | Chart | `findings/market-regimes/charts/winter-cycle-mood-split-train-holdout.png` | listed in the catalog (charts_path) |
| ~2026-12-05 13:12 | Review packet for Overseer 3 | `backtests/2026-12-05-winter-2/REVIEW-PACKET-for-O3.md` | mentions 1 line(s): L13; e.g. “/ reused copies / 6 byte-identical winter-cycle files (wc_common, wc_spectral, phi_common, phi_signals, wc_syn” |
| ~2026-12-05 13:22 | PREREG / plan | `backtests/2026-12-05-gross-six/PREREG.md` | mentions 2 line(s): L61, L176; e.g. “/ WC-PHI-FULL / WC-1d-200-PHI-FULL (backtests/2026-12-04-winter-cycle, PREREG sha 1d6367e3..., CODE LOCK dd1b0” |
| 2026-12-05 13:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L267` | gross-six PREREG (GROSS-SIX vs CONTROLS, descriptive comparison: S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM BASKET + six SP2 fewer-trade twins vs C3, M1, M2, be (sha 08e2ba0e8d80) |
| ~2026-12-05 13:37 | Review packet for Overseer 3 | `backtests/2026-12-05-gross-six/REVIEW-PACKET-for-O3.md` | mentions 1 line(s): L27; e.g. “/ WC-PHI-FULL / 2026-12-04-winter-cycle WC-1d-200-PHI-FULL (PREREG 1d6367e3..., CODE LOCK dd1b06a8...) / byte-” |
| ~2026-12-05 14:22 | Amendment / addendum | `backtests/2026-12-05-winter-2/report/addendum.md` | mentions 2 line(s): L115, L116; e.g. “- RANK-TOP3/TOP5, DCA-PHASE and FW-STRONG/FW-PHI: same spectral rule as WINTER-CYCLE (0 of 13 CANDIDATE, read ” |
| ~2026-12-05 14:22 | Results | `backtests/2026-12-05-winter-2/results.md` | mentions 3 line(s): L3, L391, L392; e.g. “PREREG c854a44bad08f0111050b6b3269c823d80ab7458d2df3d57ad1335be70384471; CODE-HASHES 67f5dcf0185de9e27f61c0027” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 3 line(s): L107, L244, L246; e.g. “/ SP-EXIT-FULL / Exit after one full dominant cycle plus 5% stop (team M-0026 WC-1d-200-PHI-FULL). / T3 / CLAI” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L221; e.g. “### M-0026 Winter cycle rules (FFT cycle forecast family)” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L5; e.g. “M-0011 (Trend-and-momentum, long and short), M-0012 (Cross-section momentum, weekly), M-0013 (S1 short-only), ” |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-WINTER.md` | mentions 1 line(s): L56; e.g. “### M-0026 Winter cycle rules (FFT cycle forecast family)” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md` | mentions 8 line(s): L46, L72, L73, L74, L75, L76 (+2 more); e.g. “Positions still open at the end (1y/2.5y/5y/10y): CX-PHI-TIME-4h: 2/2/0/0; CX-PHI-TIME-1d: 1/1/1/1. Open-posit” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 22 line(s): L1, L36, L37, L38, L39, L40 (+16 more); e.g. “# What if I had started: WINTER-CYCLE (M-0026) and its phi twins” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L39; e.g. “- M-0026 Winter cycle rules (FFT cycle forecast family) (tested): all three timing rows dropped as CLAIM or SI” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L275; e.g. “- **WINTER-CYCLE** (FFT phi-cycle variants): Winter's own method from [fractaleconomics.net](https://www.fract” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L41; e.g. “- M-0026 Winter cycle rules (FFT cycle forecast family) (tested): all three timing rows dropped as CLAIM or SI” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 24 line(s): L62, L63, L64, L65, L66, L71 (+18 more); e.g. “/ M-0022 / Turns at phi-spaced times / tested / This hasn't worked so far. Both variants failed after Kraken c” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L41; e.g. “- M-0026 Winter cycle rules (FFT cycle forecast family) (tested): all three timing rows dropped as CLAIM or SI” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 5 line(s): L92, L93, L94, L95, L96; e.g. “- **M-0026 Winter cycle rules (FFT cycle forecast family)**: What-if $1,000 (WC-1d-200-PHI-HALF, 1y/2.5y/5y/10” |

Trail size: 61 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×2; Appendix A (counts) ×1; Chart ×3; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×3; Holdout lock ×1; Idea / reference note ×3; Overseer review / clearance ×3; PREREG / plan ×4; PREREG-LOG: Appendix A ×1; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×2; PREREG-LOG: amendment ×1; PREREG-LOG: clearance ×1; PREREG-LOG: run complete ×1; README ×1; Results ×7; Review packet for Overseer 3 ×3; SOURCES.md line ×1; Self-test ×1; Study file ×15; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
