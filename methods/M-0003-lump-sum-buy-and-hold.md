# M-0003 Lump-sum buy-and-hold

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This plan puts the full $1,000 in on the first day of the window and holds. The idea is that if prices generally rise over time, being fully invested sooner captures more of the rise. That is what happened over ten years starting January 1, 2017: after fees, $1,000 became about $52,092 in Bitcoin and $180,570 in Ethereum. The picture flips when the start date is worse: over five years starting near the late-2021 peak, Bitcoin was only slightly ahead and Ethereum lost about $588, and a three-coin basket lost money while monthly buys of that basket made a little. This has produced the largest long-run dollars when the start date was early in a long rise, and it has not shown a timing edge of its own.

| Field | Detail |
|---|---|
| Also known as | C3 |
| What it is | Put the full $1,000 in on the window start date and hold. |
| Where the idea came from | Team buy-and-hold control; start-date sensitive. |
| Suggested by | Team control |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026; ten-year figures filed about 1:41 PM MST |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This has produced the largest long-run dollars if the buy was Jan 1, 2017, and the picture flips on the five-year window that starts near the late-2021 top. Ten-year after Kraken costs: BTC $1,000 became $52,091.67 (net +$51,091.67); ETH $180,569.79 (net +$179,569.79); BTC+ETH $116,330.73 (net +$115,330.73). Five-year: BTC net +$74.87; ETH −$588.28. Holdout: BTC +$181.60; ETH −$338.69; BTC+ETH −$78.54. It did not pass the official holdout gate as a timing edge.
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

<details><summary>results.md › Lump-sum buy-and-hold</summary>

**results.md › Lump-sum buy-and-hold (C3), pf net USD on $1,000**


Starts: BTC: 2017-01-01 00:00 MST (window start); ETH: 2017-01-01 00:00 MST (window start); SOL: 2021-06-17 00:00 MDT (first full America/Denver day after first Coinbase SOL-USD hourly bar 2021-06-16 18:00 MDT); basket: 2021-06-17 00:00 MDT (first full America/Denver day after first Coinbase SOL-USD hourly bar 2021-06-16 18:00 MDT); basket_btceth: 2017-01-01 00:00 MST (window start)

| window | BTC | ETH | SOL | basket | basket_btceth |
|---|---:|---:|---:|---:|---:|
| y2017 | 12,998.93 | 87,136.89 | not measured (asset starts after window end) | not measured (asset starts after window end) | 50,067.91 |
| y2018 | -736.87 | -827.09 | not measured (asset starts after window end) | not measured (asset starts after window end) | -781.98 |
| y2019 | 918.84 | -39.69 | not measured (asset starts after window end) | not measured (asset starts after window end) | 439.58 |
| y2020 | 2,992.83 | 4,608.53 | not measured (asset starts after window end) | not measured (asset starts after window end) | 3,800.68 |
| y2021 | 580.53 | 3,925.98 | 3,188.70 * | 1,297.86 * | 2,253.25 |
| y2022 | -653.91 | -683.42 | -944.20 | -760.51 | -668.66 |
| y2023 | 1,522.66 | 880.37 | 9,297.05 | 3,900.03 | 1,201.51 |
| y2024 | 1,170.09 | 439.87 | 825.57 | 811.84 | 804.98 |
| y2025 | -80.12 | -124.61 | -353.92 | -186.22 | -102.37 |
| y2026 | -422.80 | -485.83 | -466.42 | -458.35 | -454.31 |
| full_run | 51,091.67 | 179,569.79 | 642.64 * | 193.17 * | 115,330.73 |
| y2022_2027 | 74.87 | -588.28 | -614.16 | -375.86 | -256.71 |
| dec2025_onward | -414.37 | -459.20 | -475.01 | -449.53 | -436.78 |
| pre2022_unseen | 46,661.09 | 430,500.47 | 3,188.70 * | 1,297.86 * | 238,580.78 |
| block_A | 42,364.80 | 267,645.05 | 1,591.25 * | 539.37 * | 155,004.92 |
| block_B | 181.60 | -338.69 | -376.33 | -177.81 | -78.54 |

`*` = asset starts after the window start (SOL/basket from 2021-06-17 MDT).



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
| M-0003 buy-and-hold, BTC | $514.22 / $648.42 / $949.33 / $60,059.83 | $501.81 / $634.90 / $933.32 / $59,554.13 | $513.92 / $648.09 / $948.94 / $60,047.62 | $502.24 / $635.37 / $933.87 / $59,571.48 | $500.74 / $633.73 / $931.93 / $59,510.44 | $499.24 / $632.10 / $930.00 / $59,449.39 | $496.25 / $628.84 / $926.13 / $59,327.31 | $508.98 / $642.71 / $942.56 / $59,846.17 | $508.23 / $641.89 / $941.60 / $59,815.65 | $506.73 / $640.26 / $939.66 / $59,754.61 |
| M-0003 buy-and-hold, ETH | $473.02 / $375.42 / $354.60 / $211,935.98 | $461.18 / $364.38 / $343.72 / $210,205.16 | $472.73 / $375.15 / $354.33 / $211,893.40 | $461.37 / $364.55 / $343.89 / $210,232.62 | $459.91 / $363.19 / $342.55 / $210,019.70 | $458.45 / $361.83 / $341.21 / $209,806.78 | $455.54 / $359.11 / $338.54 / $209,380.94 | $467.92 / $370.67 / $349.91 / $211,190.76 | $467.19 / $369.99 / $349.25 / $211,084.30 | $465.74 / $368.63 / $347.91 / $210,871.38 |
| M-0003 buy-and-hold, SOL | $459.81 / $356.58 / $327.98 / $1,491.30 | $448.04 / $345.66 / $317.29 / $1,471.13 | $459.52 / $356.31 / $327.72 / $1,490.81 | $448.26 / $345.86 / $317.49 / $1,471.50 | $446.82 / $344.52 / $316.18 / $1,469.03 | $445.37 / $343.18 / $314.86 / $1,466.55 | $442.49 / $340.50 / $312.24 / $1,461.60 | $454.76 / $351.89 / $323.39 / $1,482.64 | $454.03 / $351.22 / $322.73 / $1,481.40 | $452.59 / $349.88 / $321.42 / $1,478.93 |
| M-0003 buy-and-hold, basket | $482.35 / $460.14 / $543.97 / $1,088.45 | $470.34 / $448.31 / $531.44 / $1,071.47 | $482.06 / $459.85 / $543.66 / $1,088.03 | $470.62 / $448.59 / $531.75 / $1,071.87 | $469.15 / $447.15 / $530.22 / $1,069.80 | $467.69 / $445.70 / $528.69 / $1,067.72 | $464.76 / $442.82 / $525.64 / $1,063.58 | $477.22 / $455.09 / $538.62 / $1,081.19 | $476.49 / $454.37 / $537.86 / $1,080.16 | $475.02 / $452.92 / $536.33 / $1,078.09 |
| M-0003 buy-and-hold, basket_btceth | $493.62 / $511.92 / $651.96 / $135,997.90 | $481.49 / $499.64 / $638.52 / $134,879.65 | $493.32 / $511.62 / $651.64 / $135,970.51 | $481.80 / $499.96 / $638.88 / $134,902.05 | $480.32 / $498.46 / $637.24 / $134,765.07 | $478.85 / $496.97 / $635.61 / $134,628.09 | $475.89 / $493.98 / $632.34 / $134,354.12 | $488.45 / $506.69 / $646.24 / $135,518.47 | $487.71 / $505.94 / $645.42 / $135,449.98 | $486.23 / $504.44 / $643.79 / $135,313.00 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| BTC | buy-and-hold | $501.81 | $634.90 | $933.32 | $59,554.13 |
| ETH | buy-and-hold | $461.18 | $364.38 | $343.72 | $210,205.16 |
| BTC+ETH | buy-and-hold | $481.49 | $499.64 | $638.52 | $134,879.65 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0003.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`). Method: each day's change in the ten-year C3 program's account value is assigned the coin's label for that day (same method as `findings/market-regimes/code/analyze.py`, DCA section). The M1, M2, B1 and C3 rows were already in `findings/market-regimes/tables/dca_by_regime.csv` (Dec 5); this file repeats that computation.

Source: `backtests/lookback-2026/ten-year/dca/outputs/C3_<COIN>_ten_year_pf_daily.csv` (locked ten-year study output, 2017-01-01 to its end date; read only).

| coin | regime | days | USD change on the $1,000 program (after Kraken cost) | mean daily change |
|---|---|---:|---:|---:|
| BTC | Rising | 1626 | $159,954.90 | +0.475% |
| BTC | Sideways | 1104 | -$16,702.65 | +0.129% |
| BTC | Falling | 894 | -$86,052.99 | -0.292% |
| BTC | Unlabeled | 1 | -$6,107.60 | -10.494% |
| ETH | Rising | 1676 | $828,112.26 | +0.619% |
| ETH | Sideways | 807 | -$238,049.53 | +0.200% |
| ETH | Falling | 1141 | -$404,328.91 | -0.219% |
| ETH | Unlabeled | 1 | -$6,164.02 | -3.301% |
| SOL | Rising | 714 | $6,575.33 | +0.502% |
| SOL | Sideways | 475 | -$1,615.82 | +0.012% |
| SOL | Falling | 716 | -$7,253.73 | -0.292% |
| SOL | Unlabeled | 92 | $2,936.85 | +1.909% |

Before fees: not measured. Only the after-cost (Kraken-primary) daily equity files were kept for this schedule; the regime REPORT notes that fees barely move recurring-buy results. Basket rows: not measured (no single-coin label rule for the basket).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` | spec file |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); spec file |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1233-DCA-PRIORS.md` | mentions 1 line(s): L19; e.g. “For each prior × asset, report MAIN net $, maker-row net, max DD, Sharpe, trade (buy) count, and net minus lum” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md` | mentions 2 line(s): L7, L16; e.g. “M1 and M2 are PRIORS, reported with B1, B1u and B2, separate from the 24 grid picks selected on the first 70% ” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md` | mentions 2 line(s): L8, L12; e.g. “Every other schedule is reported as a DIFFERENCE versus M1, versus M2, and versus lump-sum B&H (from the hashe” |
| 2026-12-04 | Study file | `backtests/lookback-2026/dca/NOTE-2026-12-04-C3-LABEL.md` | mentions 2 line(s): L1, L6; e.g. “# Note: lump-sum buy-and-hold is labelled C3 (labelling only)” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/dca/PLAN-2026-12-04-1232-DCA.md` | mentions 4 line(s): L5, L20, L27, L31; e.g. “Lump-sum B&H from that plan is the comparison benchmark. This file freezes the DCA grid and the anti-cherry-pi” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/AMENDMENT-2026-12-04-1332-TEN-YEAR-STRATEGIES-BH.md` | mentions 2 line(s): L20, L21; e.g. “## Buy-and-hold benchmarks (C3 in DCA reports)” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` | mentions 6 line(s): L4, L16, L25, L34, L35, L37; e.g. “Builds on, does not edit: dca/PLAN-2026-12-04-1232-DCA.md (sha a393e42a…5b84), AMENDMENT-2026-12-04-1233-DCA-P” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L27` | 2026-12-04: Seed plan folded into the wiki pages |
| 2026-12-04 12:32 | PREREG-LOG row | `backtests/PREREG-LOG.md#L145` | LOOKBACK DCA PLAN (descriptive, not a gate pass): biweekly/monthly × K=1,2,3 × 4 assets, 528 series; select timing on five-year first 70% only; holdout vs median and vs 1 (sha a393e42ad3e3) |
| 2026-12-04 12:32 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L146` | LOOKBACK DCA AMENDMENT 1: Researcher out-of-sample priors B1 (Fri 01:00 America/Denver q14d), B1u (Fri 08:00 UTC q14d), B2 (Mon 00:00 UTC + Fri 01:00 Denver, 2 buys / 14d (sha 6b5813cc47eb) |
| 2026-12-04 12:36 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L147` | LOOKBACK DCA AMENDMENT 2: named monthly priors M1 (1st of month 01:00 America/Denver) and M2 (1st and 15th 01:00 America/Denver, half each); no selection; Holm family is  (sha 50f47971e35e) |
| 2026-12-04 12:38 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L148` | LOOKBACK DCA AMENDMENT 3: M1 and M2 are the two CONTROLS; all other schedules (B1, B1u, B2, 70%-selected grid picks, C0/random) reported as delta net $ and delta % vs M1, (sha 2088eebc3848) |
| 2026-12-04 13:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L163` | LOOKBACK DCA NOTE: lump-sum buy-and-hold is labelled C3 (lump-sum B&H) as the formal third control alongside M1 and M2; labelling only, no numbers/rules/tests change; exi (sha 0498599389b3) |
| 2026-12-04 13:27 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L167` | LOOKBACK DCA AMENDMENT 4: ten-year window 2017-01-01..2027-01-01 (the Owner standing rule via Lead Brain 13:23); FIXED split 2024-01-01 17:00 UTC; controls M1, M2, C3 (lump-sum B&H (sha 86773ad80d79) |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/LEAD-BRAIN-NOTIFY.md` | spec file |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/make_report_dca.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/dca/results.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/run_dca.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/fee-aware/results.md` | mentions 3 line(s): L392, L406, L414; e.g. “Compared with the fee-aware variants' 2026-rebased $1,000 book and with the Dec 2025–onward lump-sum B&H book.” |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/five-year/results.md` | mentions 1 line(s): L314; e.g. “## Buy-and-hold benchmarks (lump-sum; $1,000; Kraken taker MAIN)” |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/make_report_dca10.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/dca/results.md` | listed in the catalog (results_path); mentions 23 line(s): L4, L10, L22, L107, L133, L159 (+17 more); e.g. “Amendment `ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` sha256 `86773ad80d79e2561be4a36134527ba69ef” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.log` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_ETH.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/dca/charts/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/dca/results.md` | listed in the catalog (results_path); mentions 67 line(s): L7, L8, L12, L14, L16, L26 (+61 more); e.g. “- **Controls:** M1 = monthly on the 1st at 01:00 America/Denver (DST-aware). M2 = 1st and 15th at 01:00 Americ” |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/results.md` | mentions 1 line(s): L311; e.g. “The Dec 2025 strategy lines are one month of a book that continues into 2026; the B&H Dec 2025-onward lines ar” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/ten-year/dca/charts/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_ETH.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_basket_btceth.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/dca/charts/overlay.png` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/dca/results.json` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.py` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/results.md` | mentions 1 line(s): L72; e.g. “## Lump-sum buy-and-hold (C3), pf net USD on $1,000” |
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
| 2026-12-05 11:37 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L247` | pulse-set CODE LOCK v2 (Amendment 2 PulseCost wrapper in pulse_engine.py, run_pulse.py, selftest.py; 34 files hashed and chmod 444, including fee file and Amendment 2) af (sha 6af7c1f704de) |
| 2026-12-05 12:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L255` | pulse-set report-layer script (formatting + report-layer DSR at 314 and 330; applies O3 C1, C2, C3, C5, C7; no new signal, cost, control or gate) (sha 6bc4237c1d92) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file |
| 2026-12-05 13:12 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L128` | 2026-12-05 13:12 MST — WEEKLY-DOW and GROSS-SIX requested (the Owner, via Brain Architect) [logged 13:37] |
| 2026-12-05 13:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L267` | gross-six PREREG (GROSS-SIX vs CONTROLS, descriptive comparison: S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM BASKET + six SP2 fewer-trade twins vs C3, M1, M2, be (sha 08e2ba0e8d80) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 1 line(s): L25; e.g. “## Buy-and-hold (M-0003 lump-sum, the C3 control)” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 3 line(s): L45, L331, L339; e.g. “### Monthly on the 1st, and the 1st plus 15th (controls M1 and M2), plus lump-sum buy-and-hold (C3)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 45 line(s): L56, L58, L68, L70, L72, L76 (+39 more); e.g. “- Lump-sum and recurring buys made money over ten years only because the market rose. Buy Bitcoin or Ethereum ” |

Trail size: 64 items. FINDINGS.md conclusion IDs mentioning this method: C-01, C-03, C-11, C-12, C-22.

By type: Amendment / addendum ×6; Chart ×19; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Idea / reference note ×2; PREREG / plan ×2; PREREG-LOG row ×3; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×5; Results ×8; SOURCES.md line ×1; Study file ×10; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
