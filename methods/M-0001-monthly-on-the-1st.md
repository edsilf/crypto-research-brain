# M-0001 Monthly on the 1st

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This plan buys a set dollar amount of Bitcoin, Ethereum, or both on the 1st of every month and simply holds what it bought. The idea is that spreading purchases across many months softens the impact of buying at a high. In our ten-year test, after exchange fees, $1,000 grew to about $5,463 in Bitcoin and $6,659 in Ethereum because those markets rose over that long stretch. A later check period lost a few hundred dollars, and over a five-year stretch that started near the late-2021 peak this monthly plan made a little (about $48 on a three-coin basket) while a one-time buy of the same basket lost money. It has made money in long rising markets and has not shown a special timing edge over other calendars.

| Field | Detail |
|---|---|
| Also known as | M1 |
| What it is | Buy a fixed amount on the first of each month and hold. |
| Where the idea came from | Team control for recurring buys; compared with lump-sum and other calendars. |
| Suggested by | Team control (the Owner's recurring-buys brief) |
| Pre-registered / locked | Lookback plan 2026-12-04 (PLAN-2026-12-04-1140-lookback.md) |
| Run dates | Dec 4, 2026; ten-year figures filed about 1:41 PM MST |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files (calendar-buy counts are in the DCA result files, not repeated on the scoreboard)
- **In plain words:** This has made money over the ten-year window because the market rose, and it did not pass the holdout gate. After Kraken costs, $1,000 became BTC $5,463.29 (net +$4,463.29), ETH $6,659.16 (net +$5,659.16), BTC+ETH $6,061.22 (net +$5,061.22). Holdout nets: BTC −$331.72; ETH −$405.99; BTC+ETH −$368.86. Five-year basket M1 was $1,047.79 (net +$47.79), ahead of lump-sum on that later start.
- **On disk now (backtests/lookback-2026/ten-year/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-06-what-if-1-5-10):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-06-sa-blocks-backfill):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/dca/results.md; backtests/lookback-2026/ten-year/dca/results.json; also five-year and 2026 windows in backtests/lookback-2026/dca/results.md; backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md; backtests/2026-12-06-what-if-1-5-10/results.md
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
| M1, BTC | $640.39 / $578.96 / $1,061.50 / $4,919.05 | $626.94 / $566.02 / $1,044.56 / $4,870.15 | $640.07 / $578.65 / $1,061.09 / $4,917.87 | $627.40 / $566.46 / $1,045.14 / $4,871.83 | $625.78 / $564.90 / $1,043.10 / $4,865.92 | $624.15 / $563.34 / $1,041.05 / $4,860.02 | $620.90 / $560.21 / $1,036.96 / $4,848.22 | $634.71 / $573.50 / $1,054.34 / $4,898.39 | $633.90 / $572.71 / $1,053.32 / $4,895.44 | $632.27 / $571.15 / $1,051.28 / $4,889.53 |
| M1, ETH | $671.25 / $572.86 / $657.44 / $6,170.01 | $657.80 / $560.21 / $644.10 / $6,111.86 | $670.92 / $572.55 / $657.11 / $6,168.58 | $658.01 / $560.41 / $644.31 / $6,112.78 | $656.36 / $558.85 / $642.67 / $6,105.63 | $654.70 / $557.29 / $641.03 / $6,098.47 | $651.39 / $554.18 / $637.75 / $6,084.17 | $665.46 / $567.41 / $651.70 / $6,144.98 | $664.63 / $566.63 / $650.88 / $6,141.40 | $662.98 / $565.08 / $649.23 / $6,134.24 |
| M1, SOL | $681.88 / $498.27 / $1,154.66 / $1,126.62 | $668.31 / $486.19 / $1,137.23 / $1,109.43 | $681.55 / $497.98 / $1,154.23 / $1,126.20 | $668.56 / $486.42 / $1,137.55 / $1,109.74 | $666.89 / $484.93 / $1,135.41 / $1,107.63 | $665.22 / $483.45 / $1,133.27 / $1,105.52 | $661.89 / $480.49 / $1,129.00 / $1,101.30 | $676.05 / $493.08 / $1,147.17 / $1,119.24 | $675.22 / $492.34 / $1,146.11 / $1,118.18 | $673.55 / $490.86 / $1,143.97 / $1,116.07 |
| M1, basket | $664.51 / $550.03 / $957.87 / $940.70 | $651.01 / $537.47 / $941.96 / $924.94 | $664.18 / $549.73 / $957.48 / $940.32 | $651.32 / $537.76 / $942.33 / $925.31 | $649.67 / $536.23 / $940.39 / $923.38 | $648.03 / $534.70 / $938.45 / $921.46 | $644.73 / $531.63 / $934.57 / $917.61 | $658.74 / $544.66 / $951.07 / $933.97 | $657.92 / $543.90 / $950.10 / $933.01 | $656.27 / $542.36 / $948.16 / $931.08 |
| M1, basket_btceth | $655.82 / $575.91 / $859.47 / $5,544.53 | $642.37 / $563.11 / $844.33 / $5,491.00 | $655.49 / $575.60 / $859.10 / $5,543.22 | $642.71 / $563.44 / $844.73 / $5,492.30 | $641.07 / $561.88 / $842.88 / $5,485.78 | $639.43 / $560.32 / $841.04 / $5,479.25 | $636.15 / $557.20 / $837.35 / $5,466.19 | $650.08 / $570.45 / $853.02 / $5,521.68 | $649.26 / $569.67 / $852.10 / $5,518.42 | $647.62 / $568.12 / $850.25 / $5,511.89 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| BTC | rule | $626.94 | $566.02 | $1,044.56 | $4,870.15 |
| BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| ETH | rule | $657.80 | $560.21 | $644.10 | $6,111.86 |
| ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| BTC+ETH | rule | $642.37 | $563.11 | $844.33 | $5,491.00 |
| BTC+ETH | B&H BTC+ETH | $481.49 | $499.64 | $638.52 | $134,879.65 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0001.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`). Method: each day's change in the ten-year M1 program's account value is assigned the coin's label for that day (same method as `findings/market-regimes/code/analyze.py`, DCA section). The M1, M2, B1 and C3 rows were already in `findings/market-regimes/tables/dca_by_regime.csv` (Dec 5); this file repeats that computation.

Source: `backtests/lookback-2026/ten-year/dca/outputs/M1_<COIN>_ten_year_pf_daily.csv` (locked ten-year study output, 2017-01-01 to its end date; read only).

| coin | regime | days | USD change on the $1,000 program (after Kraken cost) | mean daily change |
|---|---|---:|---:|---:|
| BTC | Rising | 1626 | $14,977.50 | +0.253% |
| BTC | Sideways | 1104 | -$1,624.64 | +0.037% |
| BTC | Falling | 894 | -$8,249.01 | -0.187% |
| BTC | Unlabeled | 1 | -$640.55 | -10.494% |
| ETH | Rising | 1676 | $28,120.14 | +0.325% |
| ETH | Sideways | 807 | -$8,486.66 | +0.058% |
| ETH | Falling | 1141 | -$13,747.00 | -0.156% |
| ETH | Unlabeled | 1 | -$227.32 | -3.301% |
| SOL | Rising | 714 | $3,323.60 | +0.281% |
| SOL | Sideways | 475 | -$210.68 | +0.026% |
| SOL | Falling | 716 | -$2,981.57 | -0.169% |
| SOL | Unlabeled | 92 | $107.41 | +0.117% |

Before fees: not measured. Only the after-cost (Kraken-primary) daily equity files were kept for this schedule; the regime REPORT notes that fees barely move recurring-buy results. Basket rows: not measured (no single-coin label rule for the basket).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` | spec file |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); spec file |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1233-DCA-PRIORS.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md` | mentions 5 line(s): L1, L7, L10, L16, L19; e.g. “# Amendment 2 to PLAN-2026-12-04-1232-DCA.md: monthly named priors M1 and M2” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md` | mentions 10 line(s): L1, L4, L7, L8, L12, L15 (+4 more); e.g. “# Amendment 3 to PLAN-2026-12-04-1232-DCA.md: M1 and M2 are the controls; report differences” |
| 2026-12-04 | Study file | `backtests/lookback-2026/dca/NOTE-2026-12-04-C3-LABEL.md` | mentions 1 line(s): L6; e.g. “Lump-sum buy-and-hold is now the formal third control, labelled **C3 (lump-sum B&H)**, alongside M1 and M2.” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/dca/PLAN-2026-12-04-1232-DCA.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` | mentions 4 line(s): L4, L16, L35, L37; e.g. “Builds on, does not edit: dca/PLAN-2026-12-04-1232-DCA.md (sha a393e42a…5b84), AMENDMENT-2026-12-04-1233-DCA-P” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L27` | 2026-12-04: Seed plan folded into the wiki pages |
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
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/dca/results.md` | listed in the catalog (results_path); mentions 326 line(s): L10, L22, L107, L109, L110, L111 (+320 more); e.g. “Controls: M1 (control), M2 (control), C3 (lump-sum B&H). Deltas = schedule net minus control net (USD on $1,00” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.log` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_ETH.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/dca/charts/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/dca/results.md` | listed in the catalog (results_path); mentions 62 line(s): L3, L7, L8, L12, L18, L19 (+56 more); e.g. “**INTERIM until data covers to 2027-01-01.** Run 2026-12-04T12:47:09-07:00. Parent plan `dca/PLAN-2026-12-04-1” |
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
| 2026-12-05 13:37 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L276` | weekly-dow clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, conditions C1–C9 of the review accepted as binding (accumulation screen label; months as unit, (sha fe9b184f679d) |
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-what-if-1-5-10/backups-20261206-1640/` | 11 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-what-if-1-5-10/backups-20261206-1717/` | 16 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-what-if-1-5-10/backups-20261206-1726/` | 7 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-what-if-1-5-10/backups-20261206-1730/` | 12 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study folder (grouped) | `backtests/2026-12-06-what-if-1-5-10/backups-20261206-1842/` | 3 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| ~2026-12-06 16:06 | Study folder (grouped) | `backtests/2026-12-06-what-if-1-5-10/data/` | 55 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:32 | Study folder (grouped) | `backtests/2026-12-06-what-if-1-5-10/outputs/` | 23 files (code, logs, data, results csv, charts) |
| ~2026-12-06 17:21 | Study folder (grouped) | `backtests/2026-12-06-what-if-1-5-10/code/` | 20 files (code, logs, data, results csv, charts) |
| ~2026-12-06 17:31 | README | `backtests/2026-12-06-what-if-1-5-10/README.md` |  |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 10 line(s): L39, L50, L61, L72, L83, L223 (+4 more); e.g. “/ M1: monthly on the 1st, 01:00 Denver / Bitcoin / $626.94 / $501.81 / $566.02 / $634.90 / $1,044.56 / $933.32” |
| 2026-12-06 17:32 | PREREG-LOG row | `backtests/PREREG-LOG.md#L387` | what-if 1-2.5-5-10 backfill HASH LIST, REPORT-ONLY, NOT a key (text fixes after O3 review 1caaadb2; B0 folder-name note; B2 NOT EXECUTABLE BY the Owner on M-0011 M-0013 M-0015  (sha 3682e7e3f4d8) |
| 2026-12-06 18:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L394` | RE-HASH, REPORT ONLY, NOT a key (Lead Technician, audit SA-11): references/fees.md changed after the hash first logged in row 22 (sha 611f980a7d76) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 3 line(s): L45, L330, L331; e.g. “### Monthly on the 1st, and the 1st plus 15th (controls M1 and M2), plus lump-sum buy-and-hold (C3)” |
| ~2026-12-06 18:40 | Study folder (grouped) | `backtests/2026-12-06-sa-blocks-backfill/code/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 31 line(s): L68, L90, L92, L97, L109, L140 (+25 more); e.g. “Worked best: lump-sum buy-and-hold of Ethereum (C3 ETH). It made $179,570 per $1,000 over ten years after fees” |
| ~2026-12-06 18:42 | Code lock / hashes | `backtests/2026-12-06-what-if-1-5-10/HASH-LIST.sha256` |  |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | listed in the catalog (results_path) |
| 2026-12-06 18:45 | PREREG-LOG row | `backtests/PREREG-LOG.md#L411` | RE-HASH CONFIRMATION, REPORT ONLY, NOT a key (Crypto Backtester, audit SA-11): references/fees.md edit of 2026-12-06 17:31 MST is wording-only (sha 611f980a7d76) |
| 2026-12-06 18:45 | PREREG-LOG row | `backtests/PREREG-LOG.md#L412` | what-if 1-2.5-5-10 HASH LIST re-hash, REPORT ONLY, NOT a key (Crypto Backtester, audit SA-04): text fix for M-0146 and M-0147 in the not-measured table (stale queued repl (sha ff329a887159) |
| 2026-12-06 18:45 | PREREG-LOG row | `backtests/PREREG-LOG.md#L413` | SA-03 / SA-05 block backfill HASH LIST, REPORT ONLY, DESCRIPTIVE POST-HOC, NOT a key (Crypto Backtester): five-venue fee rows and Rising / Sideways / Falling splits from  (sha 28943fc0ac66) |
| ~2026-12-06 18:46 | Study folder (grouped) | `backtests/2026-12-06-sa-blocks-backfill/outputs/` | 87 files (code, logs, data, results csv, charts) |
| 2026-12-06 18:47 | PREREG-LOG row | `backtests/PREREG-LOG.md#L414` | SA-03 / SA-05 block backfill HASH LIST re-hash, REPORT ONLY, DESCRIPTIVE POST-HOC, NOT a key (Crypto Backtester): per-trade output file added for the per-trade rule (R-TR (sha 5c66f3484c8d) |
| ~2026-12-06 18:48 | Code lock / hashes | `backtests/2026-12-06-sa-blocks-backfill/HASH-LIST.sha256` |  |
| ~2026-12-06 18:48 | Results | `backtests/2026-12-06-sa-blocks-backfill/results.md` |  |

Trail size: 82 items. FINDINGS.md conclusion IDs mentioning this method: C-22.

By type: Amendment / addendum ×5; Chart ×19; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×3; FINDINGS.md section ×1; Idea / reference note ×3; PREREG / plan ×2; PREREG-LOG row ×8; PREREG-LOG: PREREG ×2; PREREG-LOG: amendment ×4; PREREG-LOG: clearance ×1; README ×1; Results ×6; SOURCES.md line ×1; Study file ×10; Study folder (grouped) ×14.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
