# M-0002 1st and 15th

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This plan buys a set dollar amount on the 1st and the 15th of every month and holds what it bought. The idea is the same as the monthly plan, just with twice as many, smaller purchases. In our ten-year test it almost matched the once-a-month plan: after fees, $1,000 in Bitcoin finished about $4,459 ahead, and Ethereum about $5,306 ahead, because the market rose over that window. The later check period lost a few hundred dollars, similar to the monthly plan. Buying twice a month has not stood out from buying once a month.

| Field | Detail |
|---|---|
| Also known as | M2 |
| What it is | Buy a fixed amount on the 1st and the 15th of each month and hold. |
| Where the idea came from | Team control; twice-monthly counterpart to M1. |
| Suggested by | Team control (the Owner's recurring-buys brief) |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026; ten-year figures filed about 1:41 PM MST |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This has almost matched M1 so far. Ten-year after Kraken costs: BTC net +$4,458.77; ETH +$5,305.83; BTC+ETH +$4,882.30. Holdout nets: BTC −$333.26; ETH −$410.04; BTC+ETH −$371.65. It did not pass the holdout gate.
- **On disk now (backtests/lookback-2026/ten-year/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/dca/results.md; backtests/lookback-2026/ten-year/dca/results.json; also five-year and 2026 windows in backtests/lookback-2026/dca/results.md; backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md
- **Charts:** findings/recurring-buys/charts/

### Numbers pulled verbatim from the result files

<details><summary>results.md › Control levels</summary>

**results.md › Control levels (pf net USD; maker in brackets)**


| asset | window | M1 (control) | M2 (control) | C3 (lump-sum B&H) |
|---|---|---:|---:|---:|
| BTC | ten_year | 4,463.29 [4,507.17] | 4,458.77 [4,502.62] | 51,091.67 [51,510.09] |
| BTC | y2022_2027 | 171.78 [181.19] | 177.51 [186.97] | 74.87 [83.50] |
| BTC | y2026 | -296.71 [-291.06] | -299.63 [-294.00] | -422.80 [-418.16] |
| BTC | dec2025_onward | -305.92 [-300.34] | -309.81 [-304.26] | -414.37 [-409.67] |
| BTC | y2017 | 6,219.88 [6,277.87] | 6,137.96 [6,195.30] | 12,998.93 [13,111.37] |
| BTC | y2018 | -499.83 [-495.81] | -476.73 [-472.53] | -736.87 [-734.75] |
| BTC | y2019 | 203.11 [212.78] | 168.80 [178.19] | 918.84 [934.26] |
| BTC | y2020 | 1,961.73 [1,985.52] | 1,980.08 [2,004.02] | 2,992.83 [3,024.90] |
| BTC | y2021 | 71.79 [80.39] | 20.30 [28.50] | 580.53 [593.22] |
| BTC | y2022 | -384.64 [-379.70] | -363.71 [-358.60] | -653.91 [-651.13] |
| BTC | y2023 | 568.72 [581.32] | 542.78 [555.18] | 1,522.66 [1,542.92] |
| BTC | y2024 | 521.94 [534.16] | 488.71 [500.67] | 1,170.09 [1,187.53] |
| BTC | y2025 | -131.63 [-124.65] | -137.84 [-130.92] | -80.12 [-72.73] |
| BTC | pre2022_unseen | 7,925.12 [7,996.81] | 7,878.97 [7,950.29] | 46,661.09 [47,043.93] |
| BTC | block_A | 5,191.67 [5,241.40] | 5,196.61 [5,246.38] | 42,364.80 [42,713.12] |
| BTC | block_B | -331.72 [-326.35] | -333.26 [-327.90] | 181.60 [191.09] |
| ETH | ten_year | 5,659.16 [5,712.65] | 5,305.83 [5,356.48] | 179,569.79 [181,020.20] |
| ETH | y2022_2027 | -298.22 [-292.59] | -296.26 [-290.61] | -588.28 [-584.97] |
| ETH | y2026 | -283.30 [-277.54] | -283.14 [-277.38] | -485.83 [-481.70] |
| ETH | dec2025_onward | -297.05 [-291.40] | -299.44 [-293.82] | -459.20 [-454.85] |
| ETH | y2017 | 19,508.04 [19,672.77] | 17,624.05 [17,773.65] | 87,136.89 [87,844.84] |
| ETH | y2018 | -610.02 [-606.89] | -577.36 [-573.97] | -827.09 [-825.70] |
| ETH | y2019 | -218.95 [-212.68] | -231.10 [-224.93] | -39.69 [-31.98] |
| ETH | y2020 | 2,070.50 [2,095.16] | 2,032.52 [2,056.87] | 4,608.53 [4,653.58] |
| ETH | y2021 | 813.96 [828.53] | 640.35 [653.53] | 3,925.98 [3,965.54] |
| ETH | y2022 | -362.94 [-357.82] | -336.44 [-331.11] | -683.42 [-680.88] |
| ETH | y2023 | 311.02 [321.55] | 290.01 [300.37] | 880.37 [895.47] |
| ETH | y2024 | 126.34 [135.39] | 114.24 [123.19] | 439.87 [451.43] |
| ETH | y2025 | 48.28 [56.70] | 39.99 [48.34] | -124.61 [-117.58] |
| ETH | pre2022_unseen | 29,149.27 [29,391.44] | 27,344.34 [27,572.02] | 430,500.47 [433,966.46] |
| ETH | block_A | 12,622.82 [12,732.25] | 11,903.90 [12,007.55] | 267,645.05 [269,802.91] |
| ETH | block_B | -405.99 [-401.22] | -410.04 [-405.30] | -338.69 [-333.38] |
| SOL | ten_year | 238.76 [248.71] | 235.07 [244.99] | 642.64 [655.83] |
| SOL | y2022_2027 | 269.81 [280.01] | 268.94 [279.13] | -614.16 [-611.06] |
| SOL | y2026 | -253.78 [-247.79] | -244.96 [-238.89] | -466.42 [-462.13] |
| SOL | dec2025_onward | -271.02 [-265.16] | -264.37 [-258.46] | -475.01 [-470.79] |
| SOL | y2017 | not measured [not measured] | not measured [not measured] | not measured [not measured] |
| SOL | y2018 | not measured [not measured] | not measured [not measured] | not measured [not measured] |
| SOL | y2019 | not measured [not measured] | not measured [not measured] | not measured [not measured] |
| SOL | y2020 | not measured [not measured] | not measured [not measured] | not measured [not measured] |
| SOL | y2021 | 1,367.09 [1,386.10] | 1,292.93 [1,311.35] | 3,188.70 [3,222.35] |
| SOL | y2022 | -770.30 [-768.45] | -746.28 [-744.24] | -944.20 [-943.75] |
| SOL | y2023 | 3,757.36 [3,795.57] | 3,464.31 [3,500.17] | 9,297.05 [9,379.76] |
| SOL | y2024 | 307.23 [317.73] | 290.04 [300.40] | 825.57 [840.23] |
| SOL | y2025 | -250.79 [-244.77] | -252.46 [-246.45] | -353.92 [-348.73] |
| SOL | pre2022_unseen | 1,367.09 [1,386.10] | 1,292.93 [1,311.35] | 3,188.70 [3,222.35] |
| SOL | block_A | 2,205.38 [2,231.13] | 2,215.01 [2,240.83] | 1,591.25 [1,612.06] |
| SOL | block_B | -463.78 [-459.47] | -464.67 [-460.37] | -376.33 [-371.32] |
| basket | ten_year | 28.93 [37.20] | 29.08 [37.35] | 193.17 [202.76] |
| basket | y2022_2027 | 47.79 [56.20] | 50.06 [58.50] | -375.86 [-370.84] |
| basket | y2026 | -277.93 [-272.13] | -275.91 [-270.09] | -458.35 [-454.00] |
| basket | dec2025_onward | -291.33 [-285.64] | -291.21 [-285.51] | -449.53 [-445.10] |
| basket | y2017 | not measured [not measured] | not measured [not measured] | not measured [not measured] |
| basket | y2018 | not measured [not measured] | not measured [not measured] | not measured [not measured] |
| basket | y2019 | not measured [not measured] | not measured [not measured] | not measured [not measured] |
| basket | y2020 | not measured [not measured] | not measured [not measured] | not measured [not measured] |
| basket | y2021 | 513.44 [525.60] | 476.42 [488.28] | 1,297.86 [1,316.31] |
| basket | y2022 | -505.96 [-501.99] | -482.15 [-477.99] | -760.51 [-758.58] |
| basket | y2023 | 1,545.70 [1,566.15] | 1,432.37 [1,451.90] | 3,900.03 [3,939.39] |
| basket | y2024 | 318.50 [329.09] | 297.66 [308.09] | 811.84 [826.40] |
| basket | y2025 | -111.38 [-104.24] | -116.77 [-109.68] | -186.22 [-179.68] |
| basket | pre2022_unseen | 513.44 [525.60] | 476.42 [488.28] | 1,297.86 [1,316.31] |
| basket | block_A | 935.51 [951.05] | 947.80 [963.45] | 539.37 [551.73] |
| basket | block_B | -400.50 [-395.68] | -402.66 [-397.86] | -177.81 [-171.20] |
| basket_btceth | ten_year | 5,061.22 [5,109.91] | 4,882.30 [4,929.55] | 115,330.73 [116,265.15] |
| basket_btceth | y2022_2027 | -63.22 [-55.70] | -59.38 [-51.82] | -256.71 [-250.74] |
| basket_btceth | y2026 | -290.00 [-284.30] | -291.39 [-285.69] | -454.31 [-449.93] |
| basket_btceth | dec2025_onward | -301.48 [-295.87] | -304.63 [-299.04] | -436.78 [-432.26] |
| basket_btceth | y2017 | 12,863.96 [12,975.32] | 11,881.01 [11,984.47] | 50,067.91 [50,478.11] |
| basket_btceth | y2018 | -554.92 [-551.35] | -527.05 [-523.25] | -781.98 [-780.23] |
| basket_btceth | y2019 | -7.92 [0.05] | -31.15 [-23.37] | 439.58 [451.14] |
| basket_btceth | y2020 | 2,016.11 [2,040.34] | 2,006.30 [2,030.45] | 3,800.68 [3,839.24] |
| basket_btceth | y2021 | 442.87 [454.46] | 330.33 [341.01] | 2,253.25 [2,279.38] |
| basket_btceth | y2022 | -373.79 [-368.76] | -350.08 [-344.86] | -668.66 [-666.00] |
| basket_btceth | y2023 | 439.87 [451.44] | 416.39 [427.77] | 1,201.51 [1,219.20] |
| basket_btceth | y2024 | 324.14 [334.77] | 301.47 [311.93] | 804.98 [819.48] |
| basket_btceth | y2025 | -41.68 [-33.98] | -48.93 [-41.29] | -102.37 [-95.16] |
| basket_btceth | pre2022_unseen | 18,537.19 [18,694.12] | 17,611.66 [17,761.15] | 238,580.78 [240,505.19] |
| basket_btceth | block_A | 8,907.25 [8,986.82] | 8,550.25 [8,626.96] | 155,004.92 [156,258.02] |
| basket_btceth | block_B | -368.86 [-363.79] | -371.65 [-366.60] | -78.54 [-71.14] |



</details>

## Fees: before and after, five cheapest venues

Source: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 8 methods, so its rows are keyed by strategy cell, not by method ID.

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
| M2, BTC | $632.61 / $575.46 / $1,065.68 / $5,137.17 | $619.22 / $562.55 / $1,048.70 / $5,086.46 | $632.28 / $575.15 / $1,065.27 / $5,135.94 | $619.68 / $562.99 / $1,049.28 / $5,088.20 | $618.06 / $561.43 / $1,047.24 / $5,082.08 | $616.45 / $559.87 / $1,045.19 / $5,075.96 | $613.21 / $556.75 / $1,041.09 / $5,063.72 | $626.95 / $570.00 / $1,058.51 / $5,115.74 | $626.14 / $569.22 / $1,057.48 / $5,112.68 | $624.53 / $567.67 / $1,055.43 / $5,106.56 |
| M2, ETH | $662.58 / $567.19 / $656.88 / $6,545.89 | $649.20 / $554.59 / $643.54 / $6,484.68 | $662.25 / $566.88 / $656.55 / $6,544.39 | $649.41 / $554.79 / $643.75 / $6,485.65 | $647.76 / $553.24 / $642.11 / $6,478.12 | $646.12 / $551.68 / $640.47 / $6,470.60 | $642.83 / $548.58 / $637.19 / $6,455.54 | $656.82 / $561.77 / $651.13 / $6,519.54 | $656.00 / $560.99 / $650.31 / $6,515.77 | $654.35 / $559.44 / $648.67 / $6,508.24 |
| M2, SOL | $680.36 / $496.50 / $1,147.33 / $1,123.29 | $666.79 / $484.44 / $1,129.96 / $1,106.12 | $680.02 / $496.21 / $1,146.91 / $1,122.87 | $667.04 / $484.66 / $1,130.28 / $1,106.43 | $665.38 / $483.18 / $1,128.15 / $1,104.33 | $663.71 / $481.70 / $1,126.02 / $1,102.22 | $660.39 / $478.74 / $1,121.76 / $1,098.00 | $674.53 / $491.32 / $1,139.87 / $1,115.91 | $673.70 / $490.58 / $1,138.81 / $1,114.86 | $672.03 / $489.10 / $1,136.68 / $1,112.75 |
| M2, basket | $658.52 / $546.39 / $956.63 / $940.84 | $645.07 / $533.86 / $940.74 / $925.08 | $658.19 / $546.08 / $956.24 / $940.46 | $645.38 / $534.15 / $941.11 / $925.44 | $643.74 / $532.62 / $939.17 / $923.52 | $642.09 / $531.09 / $937.23 / $921.59 | $638.81 / $528.02 / $933.34 / $917.75 | $652.77 / $541.03 / $949.84 / $934.10 | $651.95 / $540.27 / $948.87 / $933.14 | $650.30 / $538.74 / $946.93 / $931.22 |
| M2, basket_btceth | $647.60 / $571.33 / $861.28 / $5,841.53 | $634.21 / $558.57 / $846.12 / $5,785.57 | $647.27 / $571.02 / $860.91 / $5,840.16 | $634.54 / $558.89 / $846.52 / $5,786.93 | $632.91 / $557.33 / $844.67 / $5,780.10 | $631.28 / $555.78 / $842.83 / $5,773.28 | $628.02 / $552.67 / $839.14 / $5,759.63 | $641.89 / $565.89 / $854.82 / $5,817.64 | $641.07 / $565.11 / $853.90 / $5,814.23 | $639.44 / $563.55 / $852.05 / $5,807.40 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| BTC | rule | $619.22 | $562.55 | $1,048.70 | $5,086.46 |
| BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| ETH | rule | $649.20 | $554.59 | $643.54 | $6,484.68 |
| ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| BTC+ETH | rule | $634.21 | $558.57 | $846.12 | $5,785.57 |
| BTC+ETH | B&H BTC+ETH | $481.49 | $499.64 | $638.52 | $134,879.65 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0002.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`). Method: each day's change in the ten-year M2 program's account value is assigned the coin's label for that day (same method as `findings/market-regimes/code/analyze.py`, DCA section). The M1, M2, B1 and C3 rows were already in `findings/market-regimes/tables/dca_by_regime.csv` (Dec 5); this file repeats that computation.

Source: `backtests/lookback-2026/ten-year/dca/outputs/M2_<COIN>_ten_year_pf_daily.csv` (locked ten-year study output, 2017-01-01 to its end date; read only).

| coin | regime | days | USD change on the $1,000 program (after Kraken cost) | mean daily change |
|---|---|---:|---:|---:|
| BTC | Rising | 1626 | $14,958.37 | +0.252% |
| BTC | Sideways | 1104 | -$1,621.53 | +0.037% |
| BTC | Falling | 894 | -$8,238.04 | -0.186% |
| BTC | Unlabeled | 1 | -$640.03 | -10.494% |
| ETH | Rising | 1676 | $26,489.57 | +0.318% |
| ETH | Sideways | 807 | -$8,019.10 | +0.055% |
| ETH | Falling | 1141 | -$12,949.38 | -0.152% |
| ETH | Unlabeled | 1 | -$215.26 | -3.301% |
| SOL | Rising | 714 | $3,310.62 | +0.280% |
| SOL | Sideways | 475 | -$205.04 | +0.026% |
| SOL | Falling | 716 | -$2,972.74 | -0.169% |
| SOL | Unlabeled | 92 | $102.22 | +0.111% |

Before fees: not measured. Only the after-cost (Kraken-primary) daily equity files were kept for this schedule; the regime REPORT notes that fees barely move recurring-buy results. Basket rows: not measured (no single-coin label rule for the basket).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` | spec file |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); spec file |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1233-DCA-PRIORS.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md` | mentions 5 line(s): L1, L7, L11, L16, L19; e.g. “# Amendment 2 to PLAN-2026-12-04-1232-DCA.md: monthly named priors M1 and M2” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md` | mentions 9 line(s): L1, L4, L7, L8, L12, L15 (+3 more); e.g. “# Amendment 3 to PLAN-2026-12-04-1232-DCA.md: M1 and M2 are the controls; report differences” |
| 2026-12-04 | Study file | `backtests/lookback-2026/dca/NOTE-2026-12-04-C3-LABEL.md` | mentions 1 line(s): L6; e.g. “Lump-sum buy-and-hold is now the formal third control, labelled **C3 (lump-sum B&H)**, alongside M1 and M2.” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/dca/PLAN-2026-12-04-1232-DCA.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` | mentions 4 line(s): L4, L16, L35, L37; e.g. “Builds on, does not edit: dca/PLAN-2026-12-04-1232-DCA.md (sha a393e42a…5b84), AMENDMENT-2026-12-04-1233-DCA-P” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L27` | 2026-12-04: Seed plan folded into the wiki pages |
| 2026-12-04 | Research note | `raw/research/2026-12-04-dca-timing-popularity.md` | mentions 3 line(s): L57, L128, L129; e.g. “/ 15th, or 1st and 15th / 0 as a "cheapest day" claim / AI Quant Guide past-3y BTC: 15th slightly dearer than ” |
| 2026-12-04 12:32 | PREREG-LOG row | `backtests/PREREG-LOG.md#L145` | LOOKBACK DCA PLAN (descriptive, not a gate pass): biweekly/monthly × K=1,2,3 × 4 assets, 528 series; select timing on five-year first 70% only; holdout vs median and vs 1 (sha a393e42ad3e3) |
| 2026-12-04 12:32 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L146` | LOOKBACK DCA AMENDMENT 1: Researcher out-of-sample priors B1 (Fri 01:00 America/Denver q14d), B1u (Fri 08:00 UTC q14d), B2 (Mon 00:00 UTC + Fri 01:00 Denver, 2 buys / 14d (sha 6b5813cc47eb) |
| 2026-12-04 12:36 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L147` | LOOKBACK DCA AMENDMENT 2: named monthly priors M1 (1st of month 01:00 America/Denver) and M2 (1st and 15th 01:00 America/Denver, half each); no selection; Holm family is  (sha 50f47971e35e) |
| 2026-12-04 12:38 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L148` | LOOKBACK DCA AMENDMENT 3: M1 and M2 are the two CONTROLS; all other schedules (B1, B1u, B2, 70%-selected grid picks, C0/random) reported as delta net $ and delta % vs M1, (sha 2088eebc3848) |
| 2026-12-04 13:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L163` | LOOKBACK DCA NOTE: lump-sum buy-and-hold is labelled C3 (lump-sum B&H) as the formal third control alongside M1 and M2; labelling only, no numbers/rules/tests change; exi (sha 0498599389b3) |
| 2026-12-04 13:27 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L167` | LOOKBACK DCA AMENDMENT 4: ten-year window 2017-01-01..2027-01-01 (the Owner standing rule via Lead Brain 13:23); FIXED split 2024-01-01 17:00 UTC; controls M1, M2, C3 (lump-sum B&H (sha 86773ad80d79) |
| 2026-12-04 21:33 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L71` | 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/LEAD-BRAIN-NOTIFY.md` | spec file |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/make_report_dca.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/dca/results.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/run_dca.py` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/make_report_dca10.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/dca/results.md` | listed in the catalog (results_path); mentions 37 line(s): L10, L22, L107, L129, L133, L155 (+31 more); e.g. “Controls: M1 (control), M2 (control), C3 (lump-sum B&H). Deltas = schedule net minus control net (USD on $1,00” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.log` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_ETH.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/dca/charts/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/dca/results.md` | listed in the catalog (results_path); mentions 62 line(s): L3, L7, L8, L12, L22, L23 (+56 more); e.g. “**INTERIM until data covers to 2027-01-01.** Run 2026-12-04T12:47:09-07:00. Parent plan `dca/PLAN-2026-12-04-1” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/ten-year/dca/charts/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_ETH.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_basket_btceth.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/dca/charts/overlay.png` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/dca/results.json` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.py` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/dca-schedules-overlay.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/five-year-control-dca-overlay.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_BTC.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_SOL.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_basket.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/heatmap_block_A_ETH.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket_btceth.png` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/dca/outputs/` | 120 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/ten-year/dca/outputs/` | 245 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| 2026-12-05 13:12 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L128` | 2026-12-05 13:12 MST — WEEKLY-DOW and GROSS-SIX requested (the Owner, via Brain Architect) [logged 13:37] |
| 2026-12-05 13:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L267` | gross-six PREREG (GROSS-SIX vs CONTROLS, descriptive comparison: S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM BASKET + six SP2 fewer-trade twins vs C3, M1, M2, be (sha 08e2ba0e8d80) |
| 2026-12-05 13:27 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L268` | weekly-dow PREREG (WEEKLY-DOW: one recurring buy per week on each weekday Mon..Sun, 7 gated variants W-Mon..W-Sun vs M1 (primary), M2, B1 and the same-day biweekly; 7 biw (sha 75b9a64bbdcb) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 10 line(s): L40, L51, L62, L73, L84, L228 (+4 more); e.g. “/ M2: 1st and 15th, 01:00 Denver / Bitcoin / $619.22 / $501.81 / $562.55 / $634.90 / $1,048.70 / $933.32 / $5,” |
| ~2026-12-06 18:31 | Study file | `RULES.md` | mentions 1 line(s): L141; e.g. “The Conclusions section of `FINDINGS.md` always keeps a "Controls" block, with charts, showing what $1,000 bec” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 3 line(s): L45, L330, L331; e.g. “### Monthly on the 1st, and the 1st plus 15th (controls M1 and M2), plus lump-sum buy-and-hold (C3)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 21 line(s): L59, L68, L109, L203, L215, L217 (+15 more); e.g. “- Day and time of recurring buys did not matter in a way we could measure. Popular calendars, the 1st of the m” |

Trail size: 61 items. FINDINGS.md conclusion IDs mentioning this method: C-22.

By type: Amendment / addendum ×5; Chart ×19; Decision (Lead Brain / the Owner ruling) ×3; FINDINGS.md section ×1; Idea / reference note ×2; PREREG / plan ×2; PREREG-LOG row ×2; PREREG-LOG: PREREG ×2; PREREG-LOG: amendment ×4; Research note ×1; Results ×4; SOURCES.md line ×1; Study file ×11; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
