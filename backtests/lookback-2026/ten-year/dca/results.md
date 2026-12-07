# TEN-YEAR DCA BENCHMARKS — hindsight lookback, NOT a gate pass

Status **INTERIM until data covers to 2027-01-01**. Run 2026-12-04T13:36:48-07:00. Window 2017-01-01 00:00 MST .. 2026-12-04 00:00 MST. Fixed 70/30 split 2024-01-01 10:00 MST = 2024-01-01 17:00 UTC (unix 1704128400).
Amendment `ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` sha256 `86773ad80d79e2561be4a36134527ba69ef39f6c40c26f02fb7abafba18512ce`. Builds on: dca/PLAN-2026-12-04-1232-DCA.md a393e42a…5b84; dca/AMENDMENT-2026-12-04-1233 6b5813cc…45dd; dca/AMENDMENT-2026-12-04-1237 50f47971…f48e; dca/AMENDMENT-2026-12-04-1239 2088eebc…4b15; dca/NOTE-2026-12-04-C3-LABEL.md 04985993…4bcc.

**Contamination.** All schedules and the grid were already run on 2022-01-01..2026-12-04. Block B (2024-01-01 onward) lies inside that seen period; block A includes the seen 2022-2023. pre2022_unseen (2017-2021) is the least-contaminated line. Not a gate pass.

Fill convention: Buy at the OPEN of the Coinbase 1h bar whose open equals the scheduled instant; missing or placeholder (flat zero-volume) bars are skipped and their cash stays undeployed. Sell at the CLOSE of the last 1h bar closing at or before end.

Controls: M1 (control), M2 (control), C3 (lump-sum B&H). Deltas = schedule net minus control net (USD on $1,000 total deployed), with paired monthly block-bootstrap 95% CI and two-sided paired-sign p. Kraken taker (pf) is MAIN; maker is sensitivity only.

## Asset starts

- BTC: 2017-01-01 00:00 MST — window start (listed before 2017)
- ETH: 2017-01-01 00:00 MST — window start (listed before 2017)
- SOL: 2021-06-17 00:00 MDT — first full America/Denver day after the first Coinbase SOL-USD hourly bar (2021-06-16 18:00 MDT); SOL earlier history (~2020) only on venues we do not use: not measured
- basket: 2021-06-17 00:00 MDT — first full America/Denver day after the first Coinbase SOL-USD hourly bar (2021-06-16 18:00 MDT); SOL earlier history (~2020) only on venues we do not use: not measured
- basket_btceth: 2017-01-01 00:00 MST — window start (listed before 2017)

## Control levels (pf net USD; maker in brackets)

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

## Window ten_year (2017-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 4,293.33 | 259 | -169.95 [-663.33, 299.42] p=0.521 | -165.44 [-684.85, 367.35] p=0.537 | -46,798.33 [-186,760.70, 94,302.85] p=0.519 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B1 | ETH | 4,724.62 | 259 | -934.54 [-6,595.95, 4,380.25] p=0.760 | -581.21 [-4,144.50, 2,930.60] p=0.744 | -174,845.17 [-1,176,469.88, 903,076.78] p=0.742 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B1 | SOL | 248.62 | 143 | 9.86 [-81.54, 101.47] p=0.841 | 13.55 [-97.47, 123.77] p=0.815 | -394.02 [-8,229.82, 6,815.76] p=0.915 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| B1 | basket | 36.22 | 143 | 7.29 [-46.27, 59.56] p=0.800 | 7.14 [-44.37, 55.33] p=0.778 | -156.95 [-3,849.70, 3,626.87] p=0.942 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| B1 | basket_btceth | 4,508.98 | 259 | -552.25 [-3,533.41, 2,236.99] p=0.714 | -373.32 [-2,264.75, 1,520.71] p=0.706 | -110,821.75 [-660,267.14, 466,871.57] p=0.709 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B1u | BTC | 4,286.59 | 259 | -176.70 [-677.27, 398.70] p=0.510 | -172.19 [-690.83, 372.36] p=0.540 | -46,805.08 [-183,880.77, 97,529.61] p=0.530 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B1u | ETH | 4,731.62 | 259 | -927.54 [-6,518.47, 4,199.36] p=0.736 | -574.21 [-4,086.41, 2,862.40] p=0.764 | -174,838.17 [-1,228,989.14, 723,490.73] p=0.746 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B1u | SOL | 247.31 | 143 | 8.55 [-77.29, 93.35] p=0.845 | 12.24 [-88.17, 113.80] p=0.827 | -395.32 [-8,013.79, 6,971.41] p=0.902 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| B1u | basket | 35.30 | 143 | 6.37 [-39.80, 51.86] p=0.788 | 6.22 [-41.95, 51.15] p=0.798 | -157.88 [-3,661.92, 3,306.90] p=0.946 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| B1u | basket_btceth | 4,509.10 | 259 | -552.12 [-3,608.07, 2,603.79] p=0.722 | -373.20 [-2,255.84, 1,485.25] p=0.714 | -110,821.63 [-677,257.40, 450,853.91] p=0.716 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B2 | BTC | 4,350.55 | 518 | -112.74 [-445.14, 240.44] p=0.518 | -108.23 [-433.39, 194.19] p=0.512 | -46,741.12 [-190,411.48, 96,874.44] p=0.541 | frequency mixed with timing vs M1 (518 vs 120 buys) |
| B2 | ETH | 4,994.66 | 518 | -664.51 [-4,707.74, 2,930.57] p=0.738 | -311.18 [-2,065.98, 1,555.03] p=0.757 | -174,575.14 [-1,195,723.20, 834,775.53] p=0.715 | frequency mixed with timing vs M1 (518 vs 120 buys) |
| B2 | SOL | 239.04 | 285 | 0.28 [-40.30, 35.14] p=0.988 | 3.97 [-51.81, 62.11] p=0.870 | -403.60 [-8,012.35, 7,511.51] p=0.916 | frequency mixed with timing vs M1 (285 vs 66 buys) |
| B2 | basket | 30.91 | 285 | 1.98 [-28.56, 31.41] p=0.893 | 1.83 [-25.47, 30.31] p=0.898 | -162.26 [-3,692.35, 3,584.39] p=0.920 | frequency mixed with timing vs M1 (285 vs 66 buys) |
| B2 | basket_btceth | 4,672.60 | 518 | -388.62 [-2,639.73, 1,692.61] p=0.716 | -209.70 [-1,235.07, 914.56] p=0.689 | -110,658.13 [-647,803.11, 469,433.60] p=0.714 | frequency mixed with timing vs M1 (518 vs 120 buys) |
| C0 | BTC | 4,277.54 | 259 | -185.74 [-793.30, 410.88] p=0.523 | -181.23 [-741.43, 373.89] p=0.533 | -46,814.12 [-190,558.10, 97,047.03] p=0.526 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| C0 | ETH | 4,896.77 | 259 | -762.39 [-5,342.95, 3,585.19] p=0.736 | -409.06 [-2,857.93, 2,021.98] p=0.735 | -174,673.03 [-1,260,660.62, 824,463.21] p=0.721 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| C0 | SOL | 227.91 | 143 | -10.85 [-61.73, 37.91] p=0.656 | -7.16 [-46.36, 32.00] p=0.724 | -414.73 [-7,777.26, 7,254.03] p=0.909 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| C0 | basket | 23.88 | 143 | -5.05 [-20.27, 11.61] p=0.572 | -5.20 [-25.62, 18.37] p=0.630 | -169.29 [-3,891.99, 3,323.36] p=0.931 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| C0 | basket_btceth | 4,587.16 | 259 | -474.07 [-2,854.33, 1,974.45] p=0.699 | -295.15 [-1,811.36, 1,072.80] p=0.684 | -110,743.58 [-693,519.26, 460,049.67] p=0.704 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| M2 vs M1 | — | | | BTC: -4.51 [-23.91, 14.47] p=0.628; ETH: -353.33 [-2,407.08, 1,830.01] p=0.752; SOL: -3.69 [-31.46, 21.00] p=0.768; basket: 0.15 [-14.13, 15.74] p=0.984; basket_btceth: -178.92 [-1,255.76, 892.14] p=0.738 | | | |

## Window y2022_2027 (2022-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 177.66 | 128 | 5.89 [-25.16, 36.06] p=0.708 | 0.15 [-11.92, 11.05] p=0.985 | 102.80 [-736.23, 1,043.13] p=0.819 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1 | ETH | -298.82 | 128 | -0.60 [-25.12, 23.79] p=0.968 | -2.56 [-17.70, 11.52] p=0.720 | 289.46 [-740.60, 1,298.44] p=0.582 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1 | SOL | 276.03 | 128 | 6.22 [-64.27, 77.88] p=0.857 | 7.09 [-57.87, 72.32] p=0.840 | 890.19 [-3,215.48, 4,981.53] p=0.669 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1 | basket | 51.62 | 128 | 3.84 [-35.20, 40.60] p=0.846 | 1.56 [-24.08, 26.56] p=0.913 | 427.48 [-1,065.34, 2,077.20] p=0.616 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1 | basket_btceth | -60.58 | 128 | 2.64 [-24.79, 29.57] p=0.849 | -1.20 [-13.52, 10.94] p=0.851 | 196.13 [-648.53, 1,125.15] p=0.641 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1u | BTC | 178.59 | 128 | 6.81 [-27.31, 40.73] p=0.696 | 1.08 [-10.71, 13.42] p=0.855 | 103.72 [-670.24, 950.94] p=0.831 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1u | ETH | -298.75 | 128 | -0.52 [-25.72, 25.96] p=0.955 | -2.49 [-16.65, 10.90] p=0.717 | 289.53 [-654.62, 1,452.38] p=0.616 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1u | SOL | 278.18 | 128 | 8.37 [-72.70, 81.95] p=0.837 | 9.25 [-66.79, 84.38] p=0.834 | 892.34 [-3,644.94, 5,169.22] p=0.658 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1u | basket | 52.68 | 128 | 4.89 [-38.77, 47.28] p=0.838 | 2.61 [-26.41, 32.84] p=0.862 | 428.53 [-1,070.11, 2,085.81] p=0.612 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1u | basket_btceth | -60.08 | 128 | 3.14 [-23.91, 30.12] p=0.830 | -0.70 [-13.05, 11.17] p=0.907 | 196.63 [-626.15, 1,180.87] p=0.696 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B2 | BTC | 178.46 | 257 | 6.68 [-22.31, 35.82] p=0.684 | 0.95 [-8.33, 10.29] p=0.852 | 103.59 [-658.89, 936.15] p=0.821 | frequency mixed with timing vs M1 (257 vs 60 buys) |
| B2 | ETH | -296.79 | 257 | 1.43 [-23.74, 30.32] p=0.922 | -0.53 [-11.03, 10.05] p=0.926 | 291.49 [-746.14, 1,316.52] p=0.600 | frequency mixed with timing vs M1 (257 vs 60 buys) |
| B2 | SOL | 273.60 | 257 | 3.79 [-40.13, 46.50] p=0.868 | 4.66 [-37.73, 46.43] p=0.827 | 887.76 [-3,158.05, 4,884.16] p=0.644 | frequency mixed with timing vs M1 (257 vs 60 buys) |
| B2 | basket | 51.76 | 257 | 3.97 [-30.03, 34.87] p=0.799 | 1.69 [-18.04, 19.12] p=0.877 | 427.61 [-1,116.84, 1,983.00] p=0.612 | frequency mixed with timing vs M1 (257 vs 60 buys) |
| B2 | basket_btceth | -59.17 | 257 | 4.06 [-22.06, 32.92] p=0.757 | 0.21 [-8.93, 10.27] p=0.967 | 197.54 [-643.57, 1,176.23] p=0.664 | frequency mixed with timing vs M1 (257 vs 60 buys) |
| C0 | BTC | 167.33 | 129 | -4.45 [-16.69, 8.44] p=0.511 | -10.18 [-35.15, 14.13] p=0.446 | 92.46 [-654.97, 1,059.14] p=0.833 | frequency mixed with timing vs M1 (129 vs 60 buys) |
| C0 | ETH | -299.57 | 129 | -1.34 [-19.17, 15.10] p=0.883 | -3.31 [-21.06, 13.07] p=0.681 | 288.71 [-675.09, 1,386.16] p=0.583 | frequency mixed with timing vs M1 (129 vs 60 buys) |
| C0 | SOL | 261.78 | 129 | -8.03 [-46.76, 31.51] p=0.714 | -7.16 [-43.83, 33.95] p=0.740 | 875.94 [-3,340.60, 4,883.32] p=0.664 | frequency mixed with timing vs M1 (129 vs 60 buys) |
| C0 | basket | 43.18 | 129 | -4.61 [-21.06, 14.06] p=0.620 | -6.88 [-30.96, 18.97] p=0.571 | 419.04 [-1,101.41, 2,016.07] p=0.619 | frequency mixed with timing vs M1 (129 vs 60 buys) |
| C0 | basket_btceth | -66.12 | 129 | -2.90 [-16.13, 10.78] p=0.698 | -6.74 [-27.05, 12.13] p=0.523 | 190.59 [-610.81, 1,211.45] p=0.704 | frequency mixed with timing vs M1 (129 vs 60 buys) |
| M2 vs M1 | — | | | BTC: 5.73 [-18.37, 28.74] p=0.641; ETH: 1.96 [-19.86, 25.68] p=0.844; SOL: -0.87 [-19.32, 16.50] p=0.932; basket: 2.27 [-14.99, 19.76] p=0.793; basket_btceth: 3.85 [-18.80, 24.50] p=0.695 | | | |

## Window y2026 (2026-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -302.66 | 24 | -5.95 [-41.72, 32.77] p=0.763 | -3.03 [-27.56, 17.36] p=0.836 | 120.14 [-211.04, 463.50] p=0.510 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1 | ETH | -289.07 | 24 | -5.77 [-55.04, 44.39] p=0.798 | -5.93 [-37.26, 24.53] p=0.755 | 196.76 [-182.81, 669.62] p=0.450 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1 | SOL | -248.39 | 24 | 5.39 [-63.79, 77.97] p=0.882 | -3.43 [-47.16, 44.15] p=0.886 | 218.03 [-130.72, 623.30] p=0.376 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1 | basket | -280.04 | 24 | -2.11 [-51.42, 49.45] p=0.948 | -4.13 [-39.72, 26.83] p=0.799 | 178.31 [-173.64, 597.47] p=0.417 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1 | basket_btceth | -295.87 | 24 | -5.86 [-45.87, 34.57] p=0.789 | -4.48 [-33.81, 21.12] p=0.763 | 158.45 [-197.00, 563.29] p=0.483 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1u | BTC | -302.66 | 24 | -5.95 [-44.55, 30.32] p=0.741 | -3.03 [-26.29, 17.28] p=0.840 | 120.14 [-196.15, 494.65] p=0.528 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1u | ETH | -289.19 | 24 | -5.89 [-55.37, 47.41] p=0.813 | -6.04 [-39.96, 22.93] p=0.763 | 196.64 [-200.20, 683.06] p=0.470 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1u | SOL | -248.52 | 24 | 5.26 [-62.49, 66.92] p=0.897 | -3.56 [-51.29, 40.12] p=0.880 | 217.90 [-130.05, 626.65] p=0.379 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1u | basket | -280.12 | 24 | -2.20 [-48.49, 50.87] p=0.950 | -4.21 [-37.59, 27.25] p=0.820 | 178.22 [-176.13, 528.89] p=0.453 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1u | basket_btceth | -295.92 | 24 | -5.92 [-45.67, 37.62] p=0.791 | -4.54 [-34.51, 21.17] p=0.774 | 158.39 [-215.66, 540.06] p=0.460 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B2 | BTC | -300.91 | 48 | -4.20 [-35.67, 29.28] p=0.798 | -1.28 [-23.02, 19.04] p=0.904 | 121.89 [-231.30, 459.37] p=0.530 | frequency mixed with timing vs M1 (48 vs 12 buys) |
| B2 | ETH | -281.70 | 48 | 1.60 [-38.47, 48.71] p=0.947 | 1.44 [-26.58, 30.24] p=0.936 | 204.13 [-205.11, 734.33] p=0.435 | frequency mixed with timing vs M1 (48 vs 12 buys) |
| B2 | SOL | -243.84 | 48 | 9.95 [-49.29, 73.79] p=0.786 | 1.12 [-34.21, 42.22] p=0.956 | 222.58 [-134.17, 651.36] p=0.350 | frequency mixed with timing vs M1 (48 vs 12 buys) |
| B2 | basket | -275.48 | 48 | 2.45 [-41.68, 51.50] p=0.909 | 0.43 [-29.99, 29.56] p=0.985 | 182.87 [-191.01, 596.23] p=0.417 | frequency mixed with timing vs M1 (48 vs 12 buys) |
| B2 | basket_btceth | -291.31 | 48 | -1.30 [-37.23, 43.88] p=0.947 | 0.08 [-25.99, 24.12] p=0.997 | 163.01 [-209.69, 605.50] p=0.476 | frequency mixed with timing vs M1 (48 vs 12 buys) |
| C0 | BTC | -300.51 | 24 | -3.80 [-36.68, 28.55] p=0.818 | -0.88 [-20.51, 18.05] p=0.941 | 122.29 [-226.56, 487.99] p=0.527 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| C0 | ETH | -282.27 | 24 | 1.03 [-42.00, 43.79] p=0.957 | 0.88 [-27.34, 26.73] p=0.947 | 203.56 [-228.79, 696.42] p=0.442 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| C0 | SOL | -236.93 | 24 | 16.85 [-47.15, 84.65] p=0.656 | 8.03 [-34.72, 49.89] p=0.716 | 229.49 [-135.59, 669.18] p=0.368 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| C0 | basket | -273.24 | 24 | 4.69 [-37.85, 53.97] p=0.857 | 2.67 [-26.12, 32.30] p=0.867 | 185.11 [-184.73, 608.63] p=0.441 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| C0 | basket_btceth | -291.39 | 24 | -1.39 [-35.92, 38.37] p=0.965 | -0.00 [-21.72, 22.63] p=1.000 | 162.93 [-208.09, 575.05] p=0.479 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| M2 vs M1 | — | | | BTC: -2.92 [-20.97, 16.50] p=0.770; ETH: 0.16 [-21.44, 23.68] p=0.993; SOL: 8.82 [-20.88, 38.51] p=0.606; basket: 2.02 [-19.38, 26.15] p=0.865; basket_btceth: -1.38 [-20.18, 19.93] p=0.904 | | | |

## Window dec2025_onward (2025-12-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -313.16 | 26 | -7.24 [-39.95, 29.50] p=0.668 | -3.35 [-24.31, 19.17] p=0.766 | 101.21 [-221.02, 435.75] p=0.590 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1 | ETH | -305.33 | 26 | -8.28 [-53.64, 39.85] p=0.741 | -5.89 [-36.41, 20.35] p=0.717 | 153.87 [-243.57, 649.79] p=0.534 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1 | SOL | -267.31 | 26 | 3.71 [-55.48, 65.03] p=0.907 | -2.94 [-47.32, 33.97] p=0.900 | 207.70 [-88.47, 581.01] p=0.330 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1 | basket | -295.27 | 26 | -3.94 [-49.29, 38.77] p=0.873 | -4.06 [-37.63, 24.81] p=0.816 | 154.26 [-179.96, 540.43] p=0.393 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1 | basket_btceth | -309.24 | 26 | -7.76 [-44.62, 30.32] p=0.719 | -4.62 [-29.83, 18.17] p=0.731 | 127.54 [-220.02, 517.45] p=0.480 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1u | BTC | -313.16 | 26 | -7.24 [-38.78, 25.76] p=0.687 | -3.35 [-24.75, 16.83] p=0.783 | 101.21 [-200.73, 429.09] p=0.581 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1u | ETH | -305.44 | 26 | -8.39 [-51.03, 35.11] p=0.708 | -5.99 [-34.10, 20.11] p=0.700 | 153.76 [-251.19, 608.62] p=0.503 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1u | SOL | -267.44 | 26 | 3.58 [-54.73, 66.88] p=0.913 | -3.07 [-42.57, 33.89] p=0.901 | 207.57 [-122.81, 588.52] p=0.318 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1u | basket | -295.34 | 26 | -4.02 [-48.94, 40.62] p=0.889 | -4.14 [-32.90, 23.37] p=0.804 | 154.18 [-173.95, 546.81] p=0.438 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1u | basket_btceth | -309.30 | 26 | -7.82 [-45.67, 29.95] p=0.677 | -4.67 [-28.64, 17.87] p=0.736 | 127.49 [-235.06, 520.04] p=0.538 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B2 | BTC | -311.49 | 52 | -5.58 [-33.33, 24.63] p=0.733 | -1.69 [-20.44, 19.15] p=0.862 | 102.87 [-200.31, 420.24] p=0.557 | frequency mixed with timing vs M1 (52 vs 13 buys) |
| B2 | ETH | -298.58 | 52 | -1.53 [-38.90, 43.60] p=0.956 | 0.87 [-27.59, 28.44] p=0.955 | 160.62 [-259.29, 662.14] p=0.540 | frequency mixed with timing vs M1 (52 vs 13 buys) |
| B2 | SOL | -262.55 | 52 | 8.47 [-49.18, 63.17] p=0.788 | 1.82 [-34.60, 37.22] p=0.929 | 212.46 [-106.80, 622.63] p=0.335 | frequency mixed with timing vs M1 (52 vs 13 buys) |
| B2 | basket | -290.87 | 52 | 0.46 [-41.58, 45.07] p=0.990 | 0.33 [-28.30, 27.17] p=0.986 | 158.65 [-149.08, 558.17] p=0.382 | frequency mixed with timing vs M1 (52 vs 13 buys) |
| B2 | basket_btceth | -305.04 | 52 | -3.55 [-39.08, 34.49] p=0.857 | -0.41 [-24.71, 22.78] p=0.982 | 131.75 [-224.74, 556.20] p=0.525 | frequency mixed with timing vs M1 (52 vs 13 buys) |
| C0 | BTC | -316.64 | 27 | -10.72 [-38.76, 20.46] p=0.461 | -6.83 [-25.15, 15.87] p=0.516 | 97.73 [-183.83, 465.16] p=0.585 | frequency mixed with timing vs M1 (27 vs 13 buys) |
| C0 | ETH | -308.79 | 27 | -11.74 [-42.89, 23.69] p=0.547 | -9.34 [-29.31, 15.13] p=0.459 | 150.41 [-249.27, 599.98] p=0.538 | frequency mixed with timing vs M1 (27 vs 13 buys) |
| C0 | SOL | -273.40 | 27 | -2.39 [-39.91, 37.24] p=0.915 | -9.04 [-32.06, 19.13] p=0.528 | 201.61 [-100.50, 580.14] p=0.355 | frequency mixed with timing vs M1 (27 vs 13 buys) |
| C0 | basket | -299.61 | 27 | -8.28 [-37.51, 29.69] p=0.638 | -8.40 [-29.96, 13.47] p=0.486 | 149.92 [-170.21, 503.33] p=0.436 | frequency mixed with timing vs M1 (27 vs 13 buys) |
| C0 | basket_btceth | -312.71 | 27 | -11.23 [-42.19, 22.04] p=0.518 | -8.09 [-28.30, 14.30] p=0.458 | 124.07 [-212.23, 547.21] p=0.557 | frequency mixed with timing vs M1 (27 vs 13 buys) |
| M2 vs M1 | — | | | BTC: -3.89 [-20.57, 13.20] p=0.662; ETH: -2.39 [-22.72, 19.01] p=0.843; SOL: 6.65 [-20.11, 33.67] p=0.671; basket: 0.12 [-19.17, 22.21] p=0.994; basket_btceth: -3.14 [-20.81, 16.66] p=0.769 | | | |

## Window y2017 (2017-01-01 00:00 MST .. 2018-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 5,697.73 | 26 | -522.15 [-957.63, -149.36] p=0.043 | -440.23 [-770.90, -132.92] p=0.011 | -7,301.20 [-12,999.36, -2,734.58] p=0.019 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 14,698.04 | 26 | -4,810.01 [-10,174.17, -345.31] p=0.078 | -2,926.01 [-5,826.12, -228.79] p=0.072 | -72,438.85 [-147,314.16, -5,801.58] p=0.079 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket_btceth | 10,197.88 | 26 | -2,666.08 [-5,271.20, -372.01] p=0.069 | -1,683.12 [-3,388.55, -245.32] p=0.045 | -39,870.02 [-77,737.82, -4,646.33] p=0.077 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | BTC | 5,689.37 | 26 | -530.50 [-985.48, -163.57] p=0.032 | -448.59 [-780.09, -163.80] p=0.011 | -7,309.55 [-12,615.93, -2,654.18] p=0.014 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 14,736.57 | 26 | -4,771.48 [-10,141.96, -435.80] p=0.068 | -2,887.48 [-5,871.15, -389.80] p=0.075 | -72,400.32 [-155,852.16, -8,103.11] p=0.088 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket_btceth | 10,212.97 | 26 | -2,650.99 [-5,358.10, -214.44] p=0.073 | -1,668.04 [-3,421.48, -179.84] p=0.060 | -39,854.94 [-78,202.75, -5,173.13] p=0.062 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B2 | BTC | 5,773.68 | 53 | -446.20 [-817.11, -126.51] p=0.039 | -364.28 [-651.01, -116.99] p=0.009 | -7,225.25 [-12,447.58, -2,663.98] p=0.016 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | ETH | 15,826.69 | 53 | -3,681.35 [-7,638.82, -165.04] p=0.068 | -1,797.36 [-3,756.66, -205.23] p=0.082 | -71,310.20 [-141,369.65, -6,583.56] p=0.089 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket_btceth | 10,800.19 | 53 | -2,063.77 [-4,256.16, -279.59] p=0.085 | -1,080.82 [-2,112.41, -175.98] p=0.065 | -39,267.72 [-77,965.79, -7,715.06] p=0.070 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| C0 | BTC | 5,703.60 | 26 | -516.28 [-933.91, -148.21] p=0.020 | -434.37 [-737.31, -173.65] p=0.002 | -7,295.33 [-13,115.01, -2,501.30] p=0.019 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | 15,694.18 | 26 | -3,813.87 [-7,757.89, -466.99] p=0.084 | -1,929.87 [-3,923.71, -212.66] p=0.082 | -71,442.71 [-143,305.13, -9,459.96] p=0.076 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket_btceth | 10,698.89 | 26 | -2,165.07 [-4,312.84, -237.18] p=0.065 | -1,182.12 [-2,331.47, -218.45] p=0.064 | -39,369.02 [-76,402.55, -4,426.90] p=0.060 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| M2 vs M1 | — | | | BTC: -81.91 [-193.79, 18.30] p=0.185; ETH: -1,883.99 [-3,821.51, -123.16] p=0.069; SOL: not measured; basket: not measured; basket_btceth: -982.95 [-2,052.89, -71.14] p=0.088 | | | |

## Window y2018 (2018-01-01 00:00 MST .. 2019-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -472.92 | 26 | 26.91 [-4.43, 57.22] p=0.168 | 3.81 [-25.46, 30.59] p=0.804 | 263.95 [-321.88, 999.52] p=0.498 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | -567.19 | 26 | 42.83 [-78.18, 146.01] p=0.481 | 10.18 [-24.79, 47.80] p=0.612 | 259.90 [-1,305.11, 1,792.04] p=0.757 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket_btceth | -520.05 | 26 | 34.87 [-31.65, 99.82] p=0.346 | 6.99 [-19.21, 38.08] p=0.694 | 261.92 [-493.38, 1,089.02] p=0.614 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | BTC | -473.49 | 26 | 26.34 [-11.15, 57.79] p=0.194 | 3.24 [-31.25, 31.46] p=0.854 | 263.38 [-326.18, 1,000.53] p=0.513 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | -567.06 | 26 | 42.96 [-72.43, 146.02] p=0.466 | 10.30 [-23.65, 48.16] p=0.629 | 260.03 [-1,198.23, 1,745.89] p=0.746 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket_btceth | -520.28 | 26 | 34.65 [-36.61, 101.20] p=0.380 | 6.77 [-24.41, 38.04] p=0.693 | 261.70 [-525.14, 1,129.13] p=0.618 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B2 | BTC | -450.05 | 52 | 49.78 [8.91, 82.15] p=0.027 | 26.68 [-3.71, 56.66] p=0.141 | 286.82 [-324.50, 1,063.11] p=0.469 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | -559.60 | 52 | 50.42 [-84.43, 175.68] p=0.472 | 17.77 [-33.61, 75.81] p=0.538 | 267.49 [-1,326.08, 1,847.83] p=0.765 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket_btceth | -504.83 | 52 | 50.10 [-29.44, 121.68] p=0.224 | 22.22 [-10.53, 58.77] p=0.260 | 277.15 [-489.35, 1,150.00] p=0.584 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| C0 | BTC | -481.52 | 26 | 18.31 [-8.99, 44.62] p=0.214 | -4.79 [-36.15, 23.17] p=0.758 | 255.35 [-342.07, 1,007.11] p=0.515 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | -577.64 | 26 | 32.38 [-54.28, 118.24] p=0.481 | -0.27 [-41.90, 45.37] p=0.997 | 249.45 [-1,315.84, 1,665.99] p=0.760 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket_btceth | -529.58 | 26 | 25.34 [-26.53, 85.13] p=0.380 | -2.53 [-35.05, 31.86] p=0.874 | 252.40 [-488.98, 1,082.35] p=0.632 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| M2 vs M1 | — | | | BTC: 23.10 [-4.56, 51.59] p=0.172; ETH: 32.65 [-65.14, 117.52] p=0.532; SOL: not measured; basket: not measured; basket_btceth: 27.88 [-29.38, 86.86] p=0.339 | | | |

## Window y2019 (2019-01-01 00:00 MST .. 2020-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 163.95 | 26 | -39.17 [-140.10, 46.50] p=0.471 | -4.86 [-33.45, 25.03] p=0.760 | -754.90 [-2,506.69, 596.52] p=0.391 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | -220.91 | 26 | -1.96 [-92.81, 91.01] p=0.963 | 10.20 [-12.55, 30.42] p=0.374 | -181.22 [-1,522.87, 1,054.88] p=0.814 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket_btceth | -28.48 | 26 | -20.56 [-130.38, 65.77] p=0.711 | 2.67 [-20.16, 25.26] p=0.830 | -468.06 [-1,902.08, 844.66] p=0.593 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | BTC | 162.56 | 26 | -40.55 [-150.53, 50.39] p=0.482 | -6.24 [-36.33, 21.92] p=0.674 | -756.28 [-2,292.13, 717.52] p=0.393 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | -221.60 | 26 | -2.65 [-105.29, 96.05] p=0.960 | 9.51 [-10.08, 28.31] p=0.398 | -181.90 [-1,613.88, 1,076.89] p=0.815 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket_btceth | -29.52 | 26 | -21.60 [-125.63, 59.73] p=0.721 | 1.63 [-20.29, 24.10] p=0.888 | -469.09 [-1,959.06, 781.59] p=0.553 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B2 | BTC | 128.37 | 52 | -74.74 [-227.75, 57.83] p=0.379 | -40.43 [-111.35, 32.42] p=0.332 | -790.47 [-2,422.00, 724.98] p=0.380 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | -240.20 | 52 | -21.25 [-175.77, 106.22] p=0.786 | -9.10 [-72.93, 48.64] p=0.775 | -200.51 [-1,663.08, 1,152.64] p=0.812 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket_btceth | -55.91 | 52 | -48.00 [-204.83, 71.76] p=0.572 | -24.76 [-88.10, 40.30] p=0.469 | -495.49 [-1,973.08, 805.33] p=0.559 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| C0 | BTC | 164.18 | 26 | -38.93 [-140.48, 44.25] p=0.473 | -4.62 [-34.15, 26.28] p=0.776 | -754.66 [-2,352.35, 675.50] p=0.379 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | -230.78 | 26 | -11.83 [-124.20, 93.26] p=0.846 | 0.32 [-37.39, 36.59] p=0.991 | -191.09 [-1,636.55, 1,112.62] p=0.815 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket_btceth | -33.30 | 26 | -25.38 [-140.09, 69.31] p=0.654 | -2.15 [-38.36, 31.73] p=0.906 | -472.88 [-1,898.17, 791.78] p=0.552 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| M2 vs M1 | — | | | BTC: -34.31 [-116.01, 34.95] p=0.446; ETH: -12.15 [-93.26, 66.14] p=0.765; SOL: not measured; basket: not measured; basket_btceth: -23.23 [-100.71, 49.41] p=0.627 | | | |

## Window y2020 (2020-01-01 00:00 MST .. 2021-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 1,948.76 | 26 | -12.97 [-68.78, 53.53] p=0.735 | -31.32 [-69.78, 1.26] p=0.154 | -1,044.07 [-2,148.44, 54.23] p=0.124 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 2,011.87 | 26 | -58.63 [-168.58, 69.24] p=0.361 | -20.65 [-54.52, 16.97] p=0.279 | -2,596.66 [-5,011.47, 94.79] p=0.090 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket_btceth | 1,980.31 | 26 | -35.80 [-121.66, 61.40] p=0.500 | -25.98 [-61.15, 7.16] p=0.201 | -1,820.37 [-3,563.60, 26.54] p=0.082 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | BTC | 1,940.78 | 26 | -20.95 [-78.87, 47.61] p=0.555 | -39.30 [-85.40, -2.85] p=0.084 | -1,052.05 [-2,165.94, 215.66] p=0.127 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 2,011.10 | 26 | -59.40 [-164.67, 75.55] p=0.381 | -21.42 [-55.59, 19.25] p=0.308 | -2,597.43 [-5,033.94, 81.17] p=0.104 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket_btceth | 1,975.94 | 26 | -40.18 [-119.98, 52.22] p=0.428 | -30.36 [-66.19, 7.59] p=0.150 | -1,824.74 [-3,560.46, -79.62] p=0.087 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B2 | BTC | 1,928.54 | 52 | -33.19 [-98.99, 44.58] p=0.399 | -51.54 [-103.60, -2.98] p=0.073 | -1,064.29 [-2,181.83, 81.61] p=0.118 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | 1,950.22 | 52 | -120.28 [-284.96, 43.33] p=0.195 | -82.30 [-172.58, 3.67] p=0.104 | -2,658.31 [-5,305.24, 187.69] p=0.097 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket_btceth | 1,939.38 | 52 | -76.73 [-192.13, 34.35] p=0.232 | -66.92 [-133.77, -4.36] p=0.074 | -1,861.30 [-3,619.35, 75.45] p=0.087 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| C0 | BTC | 1,835.34 | 27 | -126.40 [-257.28, -23.42] p=0.079 | -144.75 [-286.43, -33.51] p=0.022 | -1,157.49 [-2,368.56, 123.05] p=0.103 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | ETH | 1,893.52 | 27 | -176.98 [-369.11, 34.53] p=0.144 | -139.00 [-282.26, -0.61] p=0.077 | -2,715.01 [-5,228.86, 409.60] p=0.109 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket_btceth | 1,864.43 | 27 | -151.69 [-297.83, -0.63] p=0.076 | -141.87 [-266.72, -33.97] p=0.065 | -1,936.25 [-3,735.14, -31.07] p=0.086 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| M2 vs M1 | — | | | BTC: 18.35 [-23.43, 68.86] p=0.590; ETH: -37.98 [-123.53, 58.67] p=0.482; SOL: not measured; basket: not measured; basket_btceth: -9.81 [-71.98, 66.80] p=0.820 | | | |

## Window y2021 (2021-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 40.25 | 27 | -31.54 [-152.73, 92.08] p=0.664 | 19.95 [-15.29, 53.65] p=0.267 | -540.28 [-2,025.38, 1,297.32] p=0.538 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B1 | ETH | 646.14 | 27 | -167.82 [-420.45, 95.24] p=0.246 | 5.79 [-36.21, 42.62] p=0.824 | -3,279.84 [-7,425.28, 969.20] p=0.201 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B1 | SOL | 1,344.88 | 15 | -22.21 [-170.29, 111.25] p=0.746 | 51.94 [-25.97, 161.17] p=0.392 | -1,843.83 [-4,429.24, 781.04] p=0.270 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1 | basket | 513.07 | 15 | -0.37 [-102.82, 101.12] p=1.000 | 36.65 [-7.19, 86.47] p=0.224 | -784.78 [-2,000.23, 467.64] p=0.320 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1 | basket_btceth | 343.20 | 27 | -99.68 [-284.09, 93.20] p=0.326 | 12.87 [-24.32, 43.95] p=0.497 | -1,910.06 [-4,511.85, 907.93] p=0.209 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B1u | BTC | 38.85 | 27 | -32.93 [-155.71, 95.95] p=0.643 | 18.55 [-18.81, 50.95] p=0.346 | -541.68 [-2,060.48, 1,221.12] p=0.568 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B1u | ETH | 646.60 | 27 | -167.36 [-422.48, 119.84] p=0.259 | 6.24 [-34.44, 45.78] p=0.798 | -3,279.38 [-7,619.00, 1,013.60] p=0.216 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B1u | SOL | 1,336.97 | 15 | -30.12 [-170.60, 121.19] p=0.717 | 44.03 [-28.05, 143.07] p=0.564 | -1,851.73 [-4,589.85, 801.55] p=0.267 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1u | basket | 507.25 | 15 | -6.20 [-117.63, 101.57] p=0.944 | 30.82 [-15.50, 84.94] p=0.300 | -790.61 [-2,106.97, 456.42] p=0.304 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1u | basket_btceth | 342.73 | 27 | -100.15 [-289.38, 79.83] p=0.327 | 12.40 [-24.85, 43.23] p=0.506 | -1,910.53 [-4,403.57, 802.17] p=0.208 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B2 | BTC | 30.95 | 52 | -40.84 [-186.19, 110.36] p=0.582 | 10.64 [-26.48, 49.58] p=0.646 | -549.58 [-2,040.79, 1,121.06] p=0.540 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | 566.67 | 52 | -247.29 [-600.51, 95.93] p=0.212 | -73.68 [-189.44, 46.47] p=0.269 | -3,359.31 [-7,459.04, 879.85] p=0.208 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | 1,350.53 | 28 | -16.55 [-119.56, 92.23] p=0.788 | 57.60 [-11.82, 126.39] p=0.223 | -1,838.17 [-4,536.45, 789.44] p=0.267 | frequency mixed with timing vs M1 (28 vs 6 buys) |
| B2 | basket | 510.38 | 28 | -3.07 [-82.81, 80.13] p=0.965 | 33.95 [3.01, 69.00] p=0.098 | -787.48 [-2,112.31, 463.99] p=0.294 | frequency mixed with timing vs M1 (28 vs 6 buys) |
| B2 | basket_btceth | 298.81 | 52 | -144.06 [-361.73, 81.28] p=0.245 | -31.52 [-102.41, 44.43] p=0.429 | -1,954.45 [-4,629.29, 701.21] p=0.208 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| C0 | BTC | 23.73 | 26 | -48.05 [-179.29, 86.49] p=0.537 | 3.43 [-50.31, 50.39] p=0.891 | -556.79 [-2,114.05, 1,172.26] p=0.551 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | 527.21 | 26 | -286.75 [-656.20, 78.73] p=0.194 | -113.15 [-283.67, 59.51] p=0.227 | -3,398.77 [-7,684.68, 1,300.32] p=0.191 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | 1,335.43 | 14 | -31.66 [-140.16, 82.70] p=0.634 | 42.50 [-6.36, 80.86] p=0.138 | -1,853.27 [-4,839.44, 793.82] p=0.252 | frequency mixed with timing vs M1 (14 vs 6 buys) |
| C0 | basket | 517.21 | 14 | 3.77 [-57.69, 70.54] p=0.914 | 40.79 [5.34, 78.00] p=0.111 | -780.64 [-1,934.05, 379.01] p=0.305 | frequency mixed with timing vs M1 (14 vs 6 buys) |
| C0 | basket_btceth | 275.47 | 26 | -167.40 [-399.08, 71.31] p=0.257 | -54.86 [-146.70, 41.97] p=0.296 | -1,977.78 [-4,532.92, 915.96] p=0.203 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| M2 vs M1 | — | | | BTC: -51.48 [-152.44, 55.31] p=0.340; ETH: -173.60 [-402.43, 53.80] p=0.182; SOL: -74.15 [-211.26, 90.02] p=0.438; basket: -37.02 [-127.23, 62.82] p=0.468; basket_btceth: -112.54 [-260.85, 42.56] p=0.190 | | | |

## Window y2022 (2022-01-01 00:00 MST .. 2023-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -352.29 | 26 | 32.35 [-7.24, 74.14] p=0.146 | 11.42 [-21.40, 40.34] p=0.549 | 301.61 [-199.47, 826.51] p=0.296 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | -329.09 | 26 | 33.85 [-21.56, 86.57] p=0.223 | 7.35 [-47.06, 57.96] p=0.816 | 354.33 [-208.69, 1,026.55] p=0.307 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | -731.98 | 26 | 38.31 [-18.61, 99.39] p=0.236 | 14.30 [-44.79, 71.09] p=0.652 | 212.21 [-598.17, 1,243.83] p=0.700 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket | -471.12 | 26 | 34.84 [-12.28, 87.22] p=0.197 | 11.02 [-39.21, 57.99] p=0.664 | 289.38 [-246.66, 985.83] p=0.478 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket_btceth | -340.69 | 26 | 33.10 [-13.04, 83.09] p=0.179 | 9.38 [-36.09, 47.92] p=0.687 | 327.97 [-197.56, 926.22] p=0.328 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | BTC | -351.81 | 26 | 32.83 [-5.91, 73.60] p=0.152 | 11.90 [-22.33, 40.68] p=0.487 | 302.10 [-176.62, 855.44] p=0.318 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | -328.75 | 26 | 34.19 [-19.43, 92.30] p=0.233 | 7.69 [-47.47, 58.78] p=0.811 | 354.67 [-211.67, 1,022.37] p=0.316 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | -731.58 | 26 | 38.72 [-16.87, 103.48] p=0.273 | 14.70 [-44.08, 73.08] p=0.637 | 212.62 [-625.56, 1,205.12] p=0.699 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket | -470.71 | 26 | 35.24 [-15.53, 85.00] p=0.197 | 11.43 [-34.36, 58.98] p=0.640 | 289.79 [-256.17, 1,048.83] p=0.480 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket_btceth | -340.28 | 26 | 33.51 [-10.44, 84.67] p=0.187 | 9.80 [-32.86, 49.14] p=0.679 | 328.38 [-173.69, 952.06] p=0.301 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B2 | BTC | -355.14 | 52 | 29.50 [3.02, 57.37] p=0.085 | 8.57 [-10.42, 27.33] p=0.423 | 298.76 [-150.08, 800.18] p=0.276 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | -329.81 | 52 | 33.13 [-2.34, 67.76] p=0.118 | 6.63 [-33.13, 41.88] p=0.761 | 353.61 [-179.82, 995.46] p=0.317 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | -736.64 | 52 | 33.66 [-8.88, 81.89] p=0.201 | 9.65 [-30.68, 46.75] p=0.662 | 207.56 [-632.72, 1,273.49] p=0.712 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket | -473.86 | 52 | 32.10 [0.06, 66.72] p=0.094 | 8.28 [-22.57, 36.45] p=0.628 | 286.64 [-323.01, 958.73] p=0.457 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket_btceth | -342.48 | 52 | 31.31 [-0.49, 65.66] p=0.093 | 7.60 [-20.73, 33.18] p=0.587 | 326.19 [-164.15, 878.74] p=0.309 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| C0 | BTC | -356.42 | 26 | 28.22 [-13.41, 72.10] p=0.278 | 7.29 [-20.29, 35.34] p=0.625 | 297.48 [-189.59, 830.14] p=0.276 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | -331.02 | 26 | 31.92 [-23.09, 87.17] p=0.305 | 5.42 [-48.01, 55.90] p=0.844 | 352.40 [-193.33, 1,006.03] p=0.316 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | -734.99 | 26 | 35.31 [-16.45, 92.97] p=0.266 | 11.30 [-40.96, 63.19] p=0.710 | 209.21 [-668.68, 1,262.68] p=0.716 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket | -474.14 | 26 | 31.82 [-18.43, 82.30] p=0.249 | 8.00 [-35.22, 48.42] p=0.729 | 286.36 [-314.65, 1,054.65] p=0.463 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket_btceth | -343.72 | 26 | 30.07 [-16.10, 78.45] p=0.267 | 6.36 [-32.95, 41.99] p=0.775 | 324.94 [-151.05, 862.43] p=0.300 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| M2 vs M1 | — | | | BTC: 20.93 [-9.79, 47.64] p=0.198; ETH: 26.50 [-11.54, 58.98] p=0.180; SOL: 24.01 [-24.53, 67.94] p=0.329; basket: 23.81 [-11.65, 60.65] p=0.216; basket_btceth: 23.71 [-5.66, 52.31] p=0.170 | | | |

## Window y2023 (2023-01-01 00:00 MST .. 2024-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 511.32 | 26 | -57.40 [-101.32, -7.53] p=0.058 | -31.47 [-63.67, 2.63] p=0.096 | -1,011.34 [-1,945.62, -90.80] p=0.070 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 267.58 | 26 | -43.45 [-90.99, 0.84] p=0.112 | -22.43 [-48.69, 4.95] p=0.162 | -612.79 [-1,342.43, -40.76] p=0.071 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | 3,359.55 | 26 | -397.81 [-829.74, -27.67] p=0.082 | -104.76 [-233.23, 3.68] p=0.125 | -5,937.51 [-11,956.15, -1,092.30] p=0.084 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket | 1,379.48 | 26 | -166.22 [-338.40, -26.58] p=0.075 | -52.89 [-104.28, -0.60] p=0.100 | -2,520.55 [-4,793.43, -508.89] p=0.034 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket_btceth | 389.45 | 26 | -50.43 [-94.37, -8.69] p=0.052 | -26.95 [-53.52, 3.44] p=0.109 | -812.07 [-1,613.52, -156.77] p=0.058 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | BTC | 512.92 | 26 | -55.80 [-100.18, -5.48] p=0.052 | -29.87 [-59.69, 2.37] p=0.112 | -1,009.74 [-1,966.60, -127.80] p=0.068 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 267.06 | 26 | -43.96 [-88.83, 1.26] p=0.106 | -22.95 [-48.83, 3.30] p=0.128 | -613.31 [-1,310.71, -57.31] p=0.068 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | 3,369.16 | 26 | -388.20 [-804.56, -45.58] p=0.095 | -95.15 [-216.29, 1.99] p=0.132 | -5,927.89 [-12,114.21, -873.73] p=0.087 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket | 1,383.05 | 26 | -162.65 [-331.58, -29.27] p=0.086 | -49.32 [-98.75, 0.45] p=0.092 | -2,516.98 [-4,684.32, -591.97] p=0.058 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket_btceth | 389.99 | 26 | -49.88 [-91.02, -7.63] p=0.076 | -26.41 [-52.74, 2.89] p=0.101 | -811.52 [-1,636.00, -108.03] p=0.058 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B2 | BTC | 516.14 | 53 | -52.58 [-98.11, -5.11] p=0.063 | -26.64 [-56.65, 2.51] p=0.119 | -1,006.52 [-1,896.41, -144.78] p=0.050 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | ETH | 273.20 | 53 | -37.82 [-84.46, 3.52] p=0.154 | -16.81 [-39.30, 6.99] p=0.189 | -607.17 [-1,280.71, -23.92] p=0.074 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | SOL | 3,333.47 | 53 | -423.89 [-879.40, -43.50] p=0.090 | -130.84 [-279.51, -9.41] p=0.106 | -5,963.58 [-11,695.92, -736.03] p=0.098 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | basket | 1,374.27 | 53 | -171.43 [-347.62, -25.67] p=0.086 | -58.10 [-118.86, -3.81] p=0.093 | -2,525.76 [-4,647.74, -520.41] p=0.051 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | basket_btceth | 394.67 | 53 | -45.20 [-88.48, -5.71] p=0.071 | -21.73 [-45.70, 2.78] p=0.121 | -806.84 [-1,547.74, -102.11] p=0.046 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| C0 | BTC | 502.68 | 26 | -66.04 [-111.59, -17.34] p=0.023 | -40.11 [-68.54, -14.35] p=0.025 | -1,019.98 [-1,971.66, -135.83] p=0.058 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | 272.15 | 26 | -38.87 [-78.06, -5.50] p=0.054 | -17.86 [-33.05, -3.14] p=0.068 | -608.22 [-1,237.19, -35.05] p=0.077 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | 3,320.31 | 26 | -437.05 [-886.00, -42.10] p=0.085 | -144.00 [-301.94, -16.39] p=0.089 | -5,976.74 [-11,894.48, -801.86] p=0.071 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket | 1,365.05 | 26 | -180.66 [-342.20, -27.51] p=0.057 | -67.32 [-129.30, -12.14] p=0.043 | -2,534.98 [-4,688.79, -512.33] p=0.048 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket_btceth | 387.41 | 26 | -52.46 [-89.72, -16.11] p=0.030 | -28.98 [-50.45, -8.17] p=0.017 | -814.10 [-1,627.05, -107.63] p=0.048 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| M2 vs M1 | — | | | BTC: -25.94 [-55.49, -1.83] p=0.099; ETH: -21.02 [-52.65, 6.89] p=0.197; SOL: -293.05 [-595.51, -33.49] p=0.085; basket: -113.33 [-224.18, -14.50] p=0.073; basket_btceth: -23.48 [-51.84, 1.20] p=0.149 | | | |

## Window y2024 (2024-01-01 00:00 MST .. 2025-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 470.54 | 26 | -51.40 [-127.70, 11.06] p=0.165 | -18.17 [-46.17, 8.97] p=0.249 | -699.56 [-1,769.66, 194.58] p=0.245 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 108.91 | 26 | -17.43 [-97.87, 56.66] p=0.663 | -5.32 [-45.95, 31.31] p=0.789 | -330.95 [-1,620.55, 650.69] p=0.606 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | 261.89 | 26 | -45.34 [-173.98, 83.38] p=0.534 | -28.15 [-91.04, 28.42] p=0.437 | -563.68 [-2,217.28, 1,128.84] p=0.561 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket | 280.45 | 26 | -38.05 [-125.75, 41.99] p=0.400 | -17.21 [-63.69, 21.06] p=0.446 | -531.40 [-1,720.26, 695.49] p=0.429 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket_btceth | 289.73 | 26 | -34.41 [-106.38, 33.31] p=0.382 | -11.75 [-46.47, 21.33] p=0.525 | -515.26 [-1,594.10, 448.44] p=0.405 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | BTC | 472.09 | 26 | -49.84 [-120.27, 7.31] p=0.202 | -16.62 [-44.18, 8.06] p=0.296 | -698.00 [-1,710.08, 238.88] p=0.214 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 110.73 | 26 | -15.61 [-90.91, 53.10] p=0.686 | -3.51 [-40.94, 31.10] p=0.881 | -329.14 [-1,567.92, 758.93] p=0.620 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | 264.86 | 26 | -42.36 [-163.64, 70.90] p=0.536 | -25.18 [-88.07, 26.53] p=0.442 | -560.70 [-2,137.56, 1,275.72] p=0.565 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket | 282.56 | 26 | -35.94 [-120.96, 45.34] p=0.425 | -15.10 [-55.17, 21.36] p=0.499 | -529.28 [-1,777.81, 716.70] p=0.445 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket_btceth | 291.41 | 26 | -32.73 [-106.61, 34.71] p=0.412 | -10.06 [-43.29, 20.80] p=0.557 | -513.57 [-1,657.64, 411.58] p=0.403 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B2 | BTC | 466.62 | 52 | -55.32 [-135.96, 14.11] p=0.226 | -22.09 [-57.31, 14.62] p=0.284 | -703.48 [-1,697.95, 223.58] p=0.219 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | 115.69 | 52 | -10.65 [-91.60, 71.84] p=0.829 | 1.45 [-44.07, 44.54] p=0.952 | -324.18 [-1,569.75, 710.31] p=0.651 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | 285.55 | 52 | -21.68 [-150.65, 108.11] p=0.751 | -4.49 [-64.58, 48.75] p=0.886 | -540.02 [-2,225.64, 1,277.54] p=0.544 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket | 289.28 | 52 | -29.22 [-123.48, 58.49] p=0.546 | -8.38 [-56.31, 31.65] p=0.718 | -522.56 [-1,819.24, 659.17] p=0.450 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket_btceth | 291.15 | 52 | -32.99 [-115.14, 43.92] p=0.479 | -10.32 [-52.05, 27.75] p=0.653 | -513.83 [-1,543.88, 497.58] p=0.386 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| C0 | BTC | 461.77 | 26 | -60.16 [-123.69, -2.39] p=0.077 | -26.94 [-49.72, -6.13] p=0.026 | -708.32 [-1,780.38, 222.71] p=0.226 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | 100.76 | 26 | -25.58 [-91.66, 35.31] p=0.467 | -13.48 [-44.81, 12.35] p=0.447 | -339.11 [-1,641.27, 640.08] p=0.614 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | 259.11 | 26 | -48.11 [-153.77, 51.38] p=0.424 | -30.92 [-81.17, 11.05] p=0.269 | -566.45 [-2,229.58, 1,231.43] p=0.558 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket | 273.88 | 26 | -44.62 [-116.11, 27.10] p=0.272 | -23.78 [-55.38, 3.74] p=0.187 | -537.96 [-1,773.28, 663.09] p=0.427 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket_btceth | 281.27 | 26 | -42.87 [-102.36, 16.44] p=0.255 | -20.21 [-45.30, 1.84] p=0.147 | -523.72 [-1,609.14, 464.79] p=0.371 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| M2 vs M1 | — | | | BTC: -33.23 [-79.53, 8.06] p=0.183; ETH: -12.10 [-55.69, 30.99] p=0.607; SOL: -17.19 [-91.94, 54.28] p=0.682; basket: -20.84 [-71.87, 28.04] p=0.442; basket_btceth: -22.66 [-63.68, 18.40] p=0.348 | | | |

## Window y2025 (2025-01-01 00:00 MST .. 2026-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -138.95 | 26 | -7.33 [-42.85, 36.74] p=0.772 | -1.11 [-22.75, 22.15] p=0.917 | -58.83 [-447.10, 391.01] p=0.831 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 42.88 | 26 | -5.39 [-84.15, 70.94] p=0.872 | 2.89 [-30.04, 38.11] p=0.883 | 167.49 [-333.05, 878.10] p=0.741 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | -251.82 | 26 | -1.04 [-68.41, 72.26] p=0.972 | 0.63 [-40.00, 44.73] p=0.975 | 102.10 [-723.21, 1,069.41] p=0.889 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket | -115.97 | 26 | -4.59 [-59.28, 56.63] p=0.890 | 0.81 [-31.51, 35.61] p=0.958 | 70.25 [-432.01, 789.82] p=0.913 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket_btceth | -48.04 | 26 | -6.36 [-62.57, 48.60] p=0.835 | 0.89 [-24.91, 29.65] p=0.947 | 54.33 [-394.23, 625.99] p=0.916 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | BTC | -138.50 | 26 | -6.87 [-43.49, 35.46] p=0.785 | -0.66 [-21.66, 23.52] p=0.944 | -58.38 [-486.65, 453.10] p=0.821 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 41.99 | 26 | -6.29 [-74.77, 64.49] p=0.885 | 2.00 [-32.98, 34.32] p=0.907 | 166.60 [-347.30, 832.85] p=0.724 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | -250.88 | 26 | -0.10 [-63.21, 70.87] p=0.999 | 1.58 [-39.11, 43.53] p=0.945 | 103.04 [-713.19, 1,146.19] p=0.879 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket | -115.80 | 26 | -4.42 [-62.18, 56.73] p=0.893 | 0.97 [-30.21, 31.20] p=0.951 | 70.42 [-440.32, 749.23] p=0.922 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket_btceth | -48.26 | 26 | -6.58 [-58.09, 51.08] p=0.845 | 0.67 [-24.93, 28.66] p=0.966 | 54.11 [-368.35, 557.91] p=0.901 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B2 | BTC | -144.15 | 52 | -12.52 [-51.18, 31.52] p=0.573 | -6.31 [-27.81, 18.62] p=0.614 | -64.03 [-492.11, 443.49] p=0.809 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | 35.60 | 52 | -12.67 [-103.24, 66.74] p=0.769 | -4.38 [-53.19, 35.10] p=0.857 | 160.22 [-380.10, 848.55] p=0.733 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | -251.47 | 52 | -0.68 [-69.16, 74.85] p=0.986 | 0.99 [-54.58, 49.94] p=0.972 | 102.46 [-721.48, 1,249.54] p=0.898 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket | -120.00 | 52 | -8.62 [-63.83, 56.28] p=0.771 | -3.23 [-36.86, 34.18] p=0.904 | 66.22 [-439.02, 788.68] p=0.926 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket_btceth | -54.27 | 52 | -12.60 [-71.34, 46.03] p=0.668 | -5.34 [-34.58, 23.99] p=0.705 | 48.10 [-371.82, 601.48] p=0.903 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| C0 | BTC | -135.91 | 27 | -4.28 [-40.09, 48.21] p=0.893 | 1.94 [-18.09, 29.00] p=0.935 | -55.78 [-437.71, 398.85] p=0.792 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | ETH | 48.01 | 27 | -0.27 [-81.76, 75.41] p=0.992 | 8.02 [-33.03, 48.33] p=0.718 | 172.62 [-338.41, 887.65] p=0.699 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | SOL | -237.61 | 27 | 13.17 [-48.51, 79.21] p=0.717 | 14.84 [-14.60, 49.92] p=0.416 | 116.31 [-622.03, 1,188.38] p=0.867 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | basket | -108.50 | 27 | 2.88 [-49.61, 67.90] p=0.925 | 8.27 [-16.66, 38.03] p=0.630 | 77.72 [-405.36, 733.38] p=0.919 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | basket_btceth | -43.95 | 27 | -2.27 [-56.19, 60.34] p=0.931 | 4.98 [-21.15, 33.82] p=0.751 | 58.42 [-325.07, 592.54] p=0.890 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| M2 vs M1 | — | | | BTC: -6.21 [-23.96, 16.33] p=0.597; ETH: -8.29 [-53.02, 38.81] p=0.738; SOL: -1.67 [-37.02, 35.24] p=0.923; basket: -5.39 [-34.61, 26.21] p=0.744; basket_btceth: -7.25 [-38.04, 23.80] p=0.655 | | | |

## Window pre2022_unseen (2017-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 7,518.95 | 131 | -406.16 [-1,101.97, 248.89] p=0.261 | -360.01 [-987.10, 278.01] p=0.265 | -39,142.14 [-99,646.40, 26,989.36] p=0.245 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B1 | ETH | 24,392.04 | 131 | -4,757.23 [-12,006.58, 1,894.21] p=0.167 | -2,952.31 [-7,158.51, 1,108.44] p=0.159 | -406,108.44 [-984,795.65, 190,541.57] p=0.140 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B1 | SOL | 1,344.88 | 15 | -22.21 [-176.39, 111.22] p=0.751 | 51.94 [-25.57, 157.27] p=0.414 | -1,843.83 [-4,619.69, 797.99] p=0.281 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1 | basket | 513.07 | 15 | -0.37 [-108.62, 100.94] p=1.000 | 36.65 [-9.33, 87.85] p=0.210 | -784.78 [-2,075.24, 403.88] p=0.309 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1 | basket_btceth | 15,955.50 | 131 | -2,581.70 [-6,153.72, 795.91] p=0.135 | -1,656.16 [-3,946.29, 420.12] p=0.147 | -222,625.29 [-544,443.84, 76,928.09] p=0.156 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B1u | BTC | 7,507.25 | 131 | -417.86 [-1,160.04, 328.67] p=0.277 | -371.72 [-1,017.50, 304.30] p=0.252 | -39,153.84 [-106,698.92, 25,257.00] p=0.235 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B1u | ETH | 24,425.59 | 131 | -4,723.68 [-11,185.41, 1,484.40] p=0.168 | -2,918.75 [-6,816.08, 746.75] p=0.160 | -406,074.88 [-947,655.59, 138,903.58] p=0.163 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B1u | SOL | 1,336.97 | 15 | -30.12 [-168.85, 112.60] p=0.709 | 44.03 [-29.07, 147.59] p=0.561 | -1,851.73 [-4,446.11, 781.05] p=0.284 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1u | basket | 507.25 | 15 | -6.20 [-120.38, 98.62] p=0.947 | 30.82 [-14.83, 82.10] p=0.291 | -790.61 [-1,978.94, 556.12] p=0.302 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1u | basket_btceth | 15,966.42 | 131 | -2,570.77 [-6,215.09, 755.06] p=0.152 | -1,645.23 [-3,984.25, 500.39] p=0.146 | -222,614.36 [-539,906.06, 63,162.19] p=0.154 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B2 | BTC | 7,623.51 | 262 | -301.60 [-831.87, 252.57] p=0.249 | -255.45 [-700.49, 184.01] p=0.270 | -39,037.58 [-104,529.70, 20,455.34] p=0.256 | frequency mixed with timing vs M1 (262 vs 60 buys) |
| B2 | ETH | 25,671.69 | 262 | -3,477.58 [-8,152.10, 1,456.33] p=0.143 | -1,672.65 [-3,995.24, 489.66] p=0.149 | -404,828.78 [-978,129.37, 152,060.53] p=0.149 | frequency mixed with timing vs M1 (262 vs 60 buys) |
| B2 | SOL | 1,350.53 | 28 | -16.55 [-122.34, 91.77] p=0.791 | 57.60 [-11.82, 134.05] p=0.220 | -1,838.17 [-4,686.03, 755.78] p=0.285 | frequency mixed with timing vs M1 (28 vs 6 buys) |
| B2 | basket | 510.38 | 28 | -3.07 [-77.14, 70.21] p=0.972 | 33.95 [0.79, 69.93] p=0.111 | -787.48 [-2,036.75, 392.86] p=0.347 | frequency mixed with timing vs M1 (28 vs 6 buys) |
| B2 | basket_btceth | 16,647.60 | 262 | -1,889.59 [-4,395.49, 432.59] p=0.151 | -964.05 [-2,161.35, 250.09] p=0.170 | -221,933.18 [-537,486.46, 94,350.00] p=0.152 | frequency mixed with timing vs M1 (262 vs 60 buys) |
| C0 | BTC | 7,488.05 | 131 | -437.07 [-1,191.77, 279.94] p=0.272 | -390.92 [-1,098.31, 258.41] p=0.230 | -39,173.05 [-98,826.19, 23,930.55] p=0.236 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| C0 | ETH | 25,203.18 | 131 | -3,946.09 [-9,434.46, 1,119.38] p=0.143 | -2,141.17 [-5,052.37, 613.85] p=0.154 | -405,297.29 [-999,062.66, 147,419.73] p=0.178 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| C0 | SOL | 1,335.43 | 14 | -31.66 [-134.92, 87.93] p=0.631 | 42.50 [-2.13, 81.84] p=0.150 | -1,853.27 [-4,727.64, 700.30] p=0.261 | frequency mixed with timing vs M1 (14 vs 6 buys) |
| C0 | basket | 517.21 | 14 | 3.77 [-61.18, 76.57] p=0.895 | 40.79 [5.97, 76.23] p=0.094 | -780.64 [-2,027.18, 472.63] p=0.322 | frequency mixed with timing vs M1 (14 vs 6 buys) |
| C0 | basket_btceth | 16,345.61 | 131 | -2,191.58 [-5,102.94, 535.08] p=0.151 | -1,266.04 [-3,061.43, 278.11] p=0.155 | -222,235.17 [-538,773.47, 57,864.24] p=0.176 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| M2 vs M1 | — | | | BTC: -46.15 [-128.96, 37.15] p=0.315; ETH: -1,804.92 [-4,177.36, 756.39] p=0.169; SOL: -74.15 [-212.87, 94.26] p=0.437; basket: -37.02 [-128.06, 64.74] p=0.459; basket_btceth: -925.54 [-2,215.90, 167.87] p=0.161 | | | |

## Window block_A (2017-01-01 00:00 MST .. 2024-01-01 10:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 5,006.01 | 183 | -185.66 [-597.72, 252.38] p=0.385 | -190.60 [-618.29, 193.86] p=0.366 | -37,358.79 [-115,127.00, 42,782.62] p=0.398 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B1 | ETH | 10,689.48 | 183 | -1,933.34 [-6,928.64, 3,596.80] p=0.499 | -1,214.41 [-4,855.81, 2,577.74] p=0.489 | -256,955.57 [-963,618.22, 453,781.76] p=0.477 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B1 | SOL | 2,244.72 | 67 | 39.34 [-52.64, 142.07] p=0.411 | 29.72 [-81.37, 139.89] p=0.574 | 653.48 [-5,689.80, 6,469.59] p=0.842 | frequency mixed with timing vs M1 (67 vs 31 buys) |
| B1 | basket | 961.27 | 67 | 25.76 [-19.43, 71.11] p=0.286 | 13.47 [-42.05, 66.17] p=0.606 | 421.90 [-2,388.75, 3,188.25] p=0.792 | frequency mixed with timing vs M1 (67 vs 31 buys) |
| B1 | basket_btceth | 7,847.74 | 183 | -1,059.50 [-3,948.24, 1,859.22] p=0.462 | -702.51 [-2,478.95, 1,176.86] p=0.447 | -147,157.18 [-533,592.45, 248,905.98] p=0.451 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B1u | BTC | 4,998.02 | 183 | -193.65 [-616.68, 250.20] p=0.362 | -198.59 [-617.60, 229.88] p=0.379 | -37,366.78 [-116,766.58, 39,258.15] p=0.384 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B1u | ETH | 10,704.22 | 183 | -1,918.61 [-7,270.19, 3,341.35] p=0.483 | -1,199.68 [-4,571.06, 2,175.59] p=0.494 | -256,940.83 [-943,436.41, 439,090.41] p=0.509 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B1u | SOL | 2,240.77 | 67 | 35.39 [-51.46, 130.28] p=0.494 | 25.77 [-72.02, 133.49] p=0.640 | 649.53 [-5,959.22, 6,416.45] p=0.864 | frequency mixed with timing vs M1 (67 vs 31 buys) |
| B1u | basket | 958.87 | 67 | 23.36 [-18.74, 71.75] p=0.310 | 11.07 [-35.56, 58.07] p=0.665 | 419.50 [-2,532.10, 3,293.63] p=0.796 | frequency mixed with timing vs M1 (67 vs 31 buys) |
| B1u | basket_btceth | 7,851.12 | 183 | -1,056.13 [-3,873.97, 1,860.95] p=0.431 | -699.14 [-2,698.93, 1,088.68] p=0.456 | -147,153.81 [-555,167.80, 217,768.78] p=0.468 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B2 | BTC | 5,073.07 | 366 | -118.60 [-371.19, 156.47] p=0.374 | -123.54 [-366.08, 132.65] p=0.367 | -37,291.73 [-116,156.22, 44,350.05] p=0.358 | frequency mixed with timing vs M1 (366 vs 85 buys) |
| B2 | ETH | 11,258.33 | 366 | -1,364.49 [-5,173.59, 2,213.95] p=0.479 | -645.56 [-2,282.45, 1,151.42] p=0.464 | -256,386.72 [-1,000,429.46, 370,749.00] p=0.491 | frequency mixed with timing vs M1 (366 vs 85 buys) |
| B2 | SOL | 2,228.80 | 133 | 23.42 [-37.31, 84.11] p=0.462 | 13.79 [-56.40, 81.57] p=0.688 | 637.55 [-5,583.21, 6,732.35] p=0.841 | frequency mixed with timing vs M1 (133 vs 31 buys) |
| B2 | basket | 952.51 | 133 | 17.00 [-11.82, 49.11] p=0.308 | 4.70 [-31.42, 39.96] p=0.787 | 413.14 [-2,405.54, 3,164.22] p=0.801 | frequency mixed with timing vs M1 (133 vs 31 buys) |
| B2 | basket_btceth | 8,165.70 | 366 | -741.55 [-2,815.92, 1,217.60] p=0.470 | -384.55 [-1,411.92, 662.37] p=0.454 | -146,839.22 [-560,812.98, 226,390.52] p=0.426 | frequency mixed with timing vs M1 (366 vs 85 buys) |
| C0 | BTC | 4,986.19 | 183 | -205.48 [-647.29, 238.32] p=0.383 | -210.42 [-661.40, 223.51] p=0.357 | -37,378.61 [-113,457.94, 43,284.29] p=0.351 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| C0 | ETH | 11,051.98 | 183 | -1,570.84 [-5,811.17, 3,059.57] p=0.497 | -851.91 [-3,125.93, 1,427.45] p=0.488 | -256,593.07 [-933,173.80, 431,518.04] p=0.490 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| C0 | SOL | 2,218.74 | 66 | 13.36 [-44.64, 71.37] p=0.649 | 3.73 [-55.63, 64.60] p=0.918 | 627.49 [-5,243.54, 6,377.51] p=0.841 | frequency mixed with timing vs M1 (66 vs 31 buys) |
| C0 | basket | 947.90 | 66 | 12.39 [-17.39, 43.50] p=0.470 | 0.10 [-37.23, 36.67] p=0.996 | 408.53 [-2,681.75, 3,282.00] p=0.783 | frequency mixed with timing vs M1 (66 vs 31 buys) |
| C0 | basket_btceth | 8,019.08 | 183 | -888.16 [-3,303.66, 1,369.64] p=0.470 | -531.17 [-1,870.83, 786.49] p=0.441 | -146,985.84 [-532,915.44, 230,542.72] p=0.442 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| M2 vs M1 | — | | | BTC: 4.94 [-15.50, 25.03] p=0.647; ETH: -718.92 [-2,839.33, 1,397.15] p=0.493; SOL: 9.63 [-32.87, 50.52] p=0.684; basket: 12.30 [-13.45, 38.52] p=0.379; basket_btceth: -356.99 [-1,351.75, 540.84] p=0.493 | | | |

## Window block_B (2024-01-01 10:00 MST .. 2026-12-04 00:00 MST) — deltas, pf

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -330.82 | 76 | 0.90 [-38.24, 38.54] p=0.973 | 2.44 [-23.13, 28.47] p=0.835 | -512.42 [-2,579.34, 1,429.11] p=0.621 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1 | ETH | -412.65 | 76 | -6.66 [-42.46, 35.31] p=0.744 | -2.61 [-28.10, 22.76] p=0.826 | -73.96 [-2,047.49, 1,684.84] p=0.944 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1 | SOL | -470.10 | 76 | -6.32 [-56.13, 43.20] p=0.826 | -5.42 [-32.27, 21.61] p=0.718 | -93.76 [-2,852.30, 2,732.66] p=0.944 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1 | basket | -404.52 | 76 | -4.02 [-40.67, 37.69] p=0.847 | -1.86 [-24.55, 23.35] p=0.866 | -226.71 [-2,225.88, 1,900.38] p=0.833 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1 | basket_btceth | -371.73 | 76 | -2.88 [-41.46, 34.23] p=0.895 | -0.09 [-23.93, 24.38] p=0.998 | -293.19 [-2,229.37, 1,579.40] p=0.781 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1u | BTC | -330.44 | 76 | 1.29 [-37.77, 40.73] p=0.962 | 2.82 [-21.75, 28.68] p=0.820 | -512.04 [-2,756.08, 1,424.08] p=0.602 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1u | ETH | -412.56 | 76 | -6.56 [-45.47, 34.89] p=0.738 | -2.52 [-27.30, 23.76] p=0.830 | -73.87 [-2,100.87, 1,702.57] p=0.940 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1u | SOL | -469.60 | 76 | -5.82 [-59.23, 45.86] p=0.817 | -4.93 [-34.69, 22.99] p=0.753 | -93.27 [-2,772.91, 2,749.45] p=0.956 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1u | basket | -404.20 | 76 | -3.70 [-43.94, 39.32] p=0.854 | -1.54 [-27.52, 19.42] p=0.906 | -226.39 [-2,387.91, 1,827.52] p=0.840 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1u | basket_btceth | -371.50 | 76 | -2.64 [-38.88, 37.50] p=0.896 | 0.15 [-23.63, 22.86] p=0.992 | -292.95 [-2,301.69, 1,498.26] p=0.773 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B2 | BTC | -332.04 | 152 | -0.32 [-30.92, 30.41] p=0.986 | 1.21 [-15.83, 19.02] p=0.901 | -513.65 [-2,474.36, 1,625.22] p=0.641 | frequency mixed with timing vs M1 (152 vs 35 buys) |
| B2 | ETH | -410.55 | 152 | -4.55 [-38.95, 30.61] p=0.815 | -0.51 [-21.31, 19.79] p=0.962 | -71.86 [-2,052.49, 1,866.49] p=0.940 | frequency mixed with timing vs M1 (152 vs 35 buys) |
| B2 | SOL | -465.71 | 152 | -1.93 [-57.12, 46.93] p=0.949 | -1.04 [-32.70, 28.23] p=0.967 | -89.38 [-2,666.33, 2,741.32] p=0.957 | frequency mixed with timing vs M1 (152 vs 35 buys) |
| B2 | basket | -402.77 | 152 | -2.27 [-38.69, 36.75] p=0.916 | -0.11 [-21.83, 19.97] p=0.995 | -224.96 [-2,304.59, 1,836.84] p=0.847 | frequency mixed with timing vs M1 (152 vs 35 buys) |
| B2 | basket_btceth | -371.30 | 152 | -2.44 [-35.20, 30.66] p=0.896 | 0.35 [-17.76, 17.42] p=0.957 | -292.75 [-2,016.70, 1,515.30] p=0.756 | frequency mixed with timing vs M1 (152 vs 35 buys) |
| C0 | BTC | -333.67 | 77 | -1.94 [-36.78, 33.06] p=0.905 | -0.41 [-17.76, 17.51] p=0.975 | -515.27 [-2,576.81, 1,492.26] p=0.625 | frequency mixed with timing vs M1 (77 vs 35 buys) |
| C0 | ETH | -412.62 | 77 | -6.63 [-40.55, 31.44] p=0.741 | -2.58 [-22.52, 18.72] p=0.813 | -73.94 [-2,010.84, 1,713.65] p=0.939 | frequency mixed with timing vs M1 (77 vs 35 buys) |
| C0 | SOL | -468.52 | 77 | -4.75 [-57.96, 45.34] p=0.878 | -3.85 [-34.89, 26.60] p=0.848 | -92.19 [-2,852.78, 2,788.24] p=0.955 | frequency mixed with timing vs M1 (77 vs 35 buys) |
| C0 | basket | -404.94 | 77 | -4.44 [-41.50, 31.63] p=0.829 | -2.28 [-23.40, 17.55] p=0.840 | -227.13 [-2,365.40, 1,770.34] p=0.836 | frequency mixed with timing vs M1 (77 vs 35 buys) |
| C0 | basket_btceth | -373.15 | 77 | -4.29 [-35.06, 32.10] p=0.819 | -1.50 [-19.06, 18.35] p=0.892 | -294.60 [-2,350.86, 1,603.10] p=0.752 | frequency mixed with timing vs M1 (77 vs 35 buys) |
| M2 vs M1 | — | | | BTC: -1.53 [-17.93, 15.64] p=0.861; ETH: -4.05 [-22.69, 15.89] p=0.679; SOL: -0.90 [-28.33, 27.02] p=0.956; basket: -2.16 [-21.88, 18.26] p=0.857; basket_btceth: -2.79 [-20.10, 14.95] p=0.756 | | | |

## HOLDOUT block B (2024-01-01 17:00 UTC onward; CONTAMINATED) — Holm-adjusted p (family of 15 per column)

| test | net | random median | p vs K-matched random | Holm | Holm Δ vs M1 | Holm Δ vs M2 | Holm Δ vs C3 (lump-sum B&H) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B1u_BTC | -330.44 | -334.37 | 0.1249 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_BTC | -330.82 | -334.25 | 0.1548 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_BTC | -332.04 | -334.34 | 0.1718 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_basket_btceth | -371.30 | -372.47 | 0.3137 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_basket | -402.77 | -403.59 | 0.3746 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_basket_btceth | -371.50 | -372.63 | 0.3756 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_basket_btceth | -371.73 | -372.57 | 0.4056 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_ETH | -410.55 | -410.52 | 0.5045 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_SOL | -465.71 | -465.62 | 0.5125 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_basket | -404.20 | -403.65 | 0.5584 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_basket | -404.52 | -403.51 | 0.6084 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_ETH | -412.65 | -410.60 | 0.7063 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_ETH | -412.56 | -410.49 | 0.7123 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_SOL | -469.60 | -465.77 | 0.8342 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_SOL | -470.10 | -465.77 | 0.8831 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

Grid picks (selected on block A) vs K-matched random on block B, Holm over 30:

- monthly_K1_BTC (D01_18UTC): block-B net -316.86, raw p 0.0899, Holm 1.0000
- biweekly_K1_BTC (Sun12UTC): block-B net -331.35, raw p 0.1768, Holm 1.0000
- monthly_K1_basket_btceth (D01_18UTC): block-B net -359.61, raw p 0.2587, Holm 1.0000
- biweekly_K3_basket (Tue12UTC): block-B net -402.37, raw p 0.2957, Holm 1.0000
- biweekly_K1_basket (Mon18UTC): block-B net -402.19, raw p 0.3447, Holm 1.0000
- biweekly_K2_BTC (Sun12UTC): block-B net -333.49, raw p 0.3546, Holm 1.0000
- biweekly_K1_basket_btceth (Sun12UTC): block-B net -371.39, raw p 0.3626, Holm 1.0000
- biweekly_K3_SOL (Tue12UTC): block-B net -465.45, raw p 0.4406, Holm 1.0000
- biweekly_K1_SOL (Mon18UTC): block-B net -465.15, raw p 0.4525, Holm 1.0000
- biweekly_K2_basket_btceth (Sun12UTC): block-B net -372.47, raw p 0.4715, Holm 1.0000
- biweekly_K2_SOL (Wed18UTC): block-B net -465.46, raw p 0.4815, Holm 1.0000
- monthly_K2_BTC (D01_18UTC): block-B net -325.69, raw p 0.4815, Holm 1.0000
- monthly_K1_ETH (D01_18UTC): block-B net -402.35, raw p 0.5405, Holm 1.0000
- biweekly_K2_basket (Mon18UTC): block-B net -404.02, raw p 0.5674, Holm 1.0000
- biweekly_K1_ETH (Sun12UTC): block-B net -411.44, raw p 0.5884, Holm 1.0000
- biweekly_K2_ETH (Sun12UTC): block-B net -411.45, raw p 0.6154, Holm 1.0000
- biweekly_K3_BTC (Mon12UTC): block-B net -335.13, raw p 0.6374, Holm 1.0000
- monthly_K2_basket_btceth (D01_18UTC): block-B net -366.55, raw p 0.6703, Holm 1.0000
- biweekly_K3_basket_btceth (Mon12UTC): block-B net -373.53, raw p 0.7143, Holm 1.0000
- biweekly_K3_ETH (Mon12UTC): block-B net -411.92, raw p 0.7303, Holm 1.0000
- monthly_K3_BTC (D01_18UTC): block-B net -330.10, raw p 0.8452, Holm 1.0000
- monthly_K2_ETH (D01_18UTC): block-B net -407.40, raw p 0.8531, Holm 1.0000
- monthly_K3_basket_btceth (D01_18UTC): block-B net -370.78, raw p 0.9451, Holm 1.0000
- monthly_K2_basket (D22_12UTC): block-B net -404.67, raw p 0.9800, Holm 1.0000
- monthly_K1_SOL (D22_12UTC): block-B net -472.26, raw p 0.9860, Holm 1.0000
- monthly_K2_SOL (D22_12UTC): block-B net -467.17, raw p 0.9900, Holm 1.0000
- monthly_K3_ETH (D01_18UTC): block-B net -411.45, raw p 0.9920, Holm 1.0000
- monthly_K1_basket (D22_12UTC): block-B net -410.46, raw p 0.9930, Holm 1.0000
- monthly_K3_basket (D22_12UTC): block-B net -406.64, raw p 0.9990, Holm 1.0000
- monthly_K3_SOL (D22_12UTC): block-B net -468.28, raw p 1.0000, Holm 1.0000

## pre2022_unseen (2017-01-01..2022-01-01; least contaminated) — Holm-adjusted p (family of 15 per column)

| test | net | random median | p vs K-matched random | Holm | Holm Δ vs M1 | Holm Δ vs M2 | Holm Δ vs C3 (lump-sum B&H) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B2_ETH | 25,671.69 | 24,712.51 | 0.0010 | 0.0150 | 1.0000 | 1.0000 | 1.0000 |
| B2_basket_btceth | 16,647.60 | 16,095.36 | 0.0080 | 0.1119 | 1.0000 | 1.0000 | 1.0000 |
| B2_BTC | 7,623.51 | 7,489.22 | 0.0110 | 0.1429 | 1.0000 | 1.0000 | 1.0000 |
| B2_SOL | 1,350.53 | 1,295.49 | 0.1908 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_basket | 510.38 | 488.60 | 0.1988 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_basket | 513.07 | 486.08 | 0.2458 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_SOL | 1,344.88 | 1,299.80 | 0.2777 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_SOL | 1,336.97 | 1,298.03 | 0.3157 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_basket | 507.25 | 488.67 | 0.3187 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_BTC | 7,518.95 | 7,488.23 | 0.3586 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_BTC | 7,507.25 | 7,492.62 | 0.4366 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_basket_btceth | 15,966.42 | 16,102.65 | 0.7702 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_ETH | 24,425.59 | 24,716.92 | 0.7732 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_basket_btceth | 15,955.50 | 16,098.33 | 0.7772 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_ETH | 24,392.04 | 24,703.69 | 0.7952 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

Plain language (block B vs random): B1u_BTC: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B1_BTC: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B2_BTC: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B2_basket_btceth: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B2_basket: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B1u_basket_btceth: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B1_basket_btceth: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B2_ETH: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B2_SOL: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B1u_basket: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B1_basket: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B1_ETH: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B1u_ETH: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B1u_SOL: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05); B1_SOL: does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05)

## Grid picks (best timing on block A per schedule/K/asset), pf net USD

| pick | timing | block A | block B | ten_year | y2022_2027 | y2026 | Δ vs M1 ten_year | Δ vs C3 ten_year |
|---|---|---:|---:|---:|---:|---:|---|---|
| biweekly_K1_BTC | Sun12UTC | 5,161.49 | -331.35 | 4,425.80 | 179.37 | -303.59 | -37.49 [-138.97, 68.40] p=0.482 | -46,665.87 [-200,147.32, 90,612.05] p=0.534 |
| biweekly_K1_ETH | Sun12UTC | 11,901.07 | -411.44 | 5,299.64 | -295.08 | -287.93 | -359.52 [-2,469.28, 1,688.48] p=0.756 | -174,270.15 [-1,228,760.31, 855,166.69] p=0.736 |
| biweekly_K1_SOL | Mon18UTC | 2,275.16 | -465.15 | 246.24 | 275.38 | -256.06 | 7.48 [-65.18, 79.49] p=0.859 | -396.40 [-8,779.13, 7,491.61] p=0.923 |
| biweekly_K1_basket | Mon18UTC | 974.44 | -402.19 | 34.31 | 51.94 | -285.90 | 5.38 [-34.13, 48.45] p=0.804 | -158.86 [-3,838.69, 3,641.70] p=0.936 |
| biweekly_K1_basket_btceth | Sun12UTC | 8,531.28 | -371.39 | 4,862.72 | -57.86 | -295.76 | -198.51 [-1,251.29, 862.98] p=0.716 | -110,468.01 [-631,666.37, 501,082.70] p=0.714 |
| biweekly_K2_BTC | Sun12UTC | 5,091.60 | -333.49 | 4,365.85 | 178.85 | -301.13 | -97.43 [-387.82, 195.87] p=0.531 | -46,725.81 [-192,158.86, 93,875.41] p=0.489 |
| biweekly_K2_ETH | Sun12UTC | 11,328.49 | -411.45 | 5,027.71 | -295.81 | -282.55 | -631.46 [-4,297.98, 3,005.84] p=0.738 | -174,542.09 [-1,275,103.97, 889,563.97] p=0.742 |
| biweekly_K2_SOL | Wed18UTC | 2,263.61 | -465.46 | 245.17 | 282.42 | -241.50 | 6.41 [-54.98, 66.33] p=0.838 | -397.46 [-7,999.34, 6,879.48] p=0.924 |
| biweekly_K2_basket | Mon18UTC | 968.65 | -404.02 | 32.84 | 53.96 | -280.15 | 3.91 [-34.13, 45.27] p=0.837 | -160.33 [-3,757.10, 3,401.27] p=0.922 |
| biweekly_K2_basket_btceth | Sun12UTC | 8,210.04 | -372.47 | 4,696.78 | -58.48 | -291.84 | -364.44 [-2,453.15, 1,450.80] p=0.720 | -110,633.95 [-696,365.45, 503,882.40] p=0.713 |
| biweekly_K3_BTC | Mon12UTC | 5,054.72 | -335.13 | 4,326.23 | 178.97 | -302.20 | -137.06 [-551.68, 258.68] p=0.521 | -46,765.44 [-195,503.25, 96,835.84] p=0.527 |
| biweekly_K3_ETH | Mon12UTC | 11,135.05 | -411.92 | 4,926.10 | -295.38 | -284.72 | -733.07 [-4,835.10, 3,289.48] p=0.760 | -174,643.70 [-1,238,504.72, 922,049.17] p=0.752 |
| biweekly_K3_SOL | Tue12UTC | 2,264.46 | -465.45 | 246.26 | 280.70 | -238.07 | 7.50 [-58.17, 72.44] p=0.841 | -396.38 [-8,403.41, 6,690.55] p=0.938 |
| biweekly_K3_basket | Tue12UTC | 967.77 | -402.37 | 33.79 | 54.81 | -271.29 | 4.86 [-37.18, 43.21] p=0.816 | -159.38 [-3,693.98, 3,600.51] p=0.928 |
| biweekly_K3_basket_btceth | Mon12UTC | 8,094.88 | -373.53 | 4,626.16 | -58.20 | -293.46 | -435.06 [-2,749.31, 1,928.22] p=0.709 | -110,704.57 [-665,183.75, 478,213.28] p=0.702 |
| monthly_K1_BTC | D01_18UTC | 5,229.24 | -316.86 | 4,442.93 | 173.76 | -295.37 | -20.36 [-83.74, 44.27] p=0.540 | -46,648.74 [-173,525.88, 103,060.67] p=0.502 |
| monthly_K1_ETH | D01_18UTC | 12,864.37 | -402.35 | 5,702.55 | -296.75 | -279.93 | 43.39 [-216.53, 306.16] p=0.743 | -173,867.24 [-1,213,687.22, 772,049.90] p=0.750 |
| monthly_K1_SOL | D22_12UTC | 2,335.99 | -472.26 | 273.15 | 290.64 | -255.31 | 34.39 [-261.99, 322.20] p=0.805 | -369.49 [-7,817.20, 6,508.04] p=0.932 |
| monthly_K1_basket | D22_12UTC | 1,005.59 | -410.46 | 47.61 | 60.48 | -287.21 | 18.68 [-120.75, 149.45] p=0.788 | -145.56 [-3,837.27, 3,380.26] p=0.944 |
| monthly_K1_basket_btceth | D01_18UTC | 9,046.81 | -359.61 | 5,072.74 | -61.49 | -287.65 | 11.51 [-93.67, 115.43] p=0.826 | -110,257.99 [-706,475.57, 473,829.26] p=0.724 |
| monthly_K2_BTC | D01_18UTC | 5,206.80 | -325.69 | 4,441.27 | 177.01 | -297.31 | -22.02 [-89.72, 53.70] p=0.551 | -46,650.40 [-188,722.86, 101,022.90] p=0.522 |
| monthly_K2_ETH | D01_18UTC | 11,825.22 | -407.40 | 5,235.62 | -294.94 | -282.49 | -423.54 [-2,938.63, 1,968.87] p=0.749 | -174,334.17 [-1,115,954.28, 950,002.31] p=0.751 |
| monthly_K2_SOL | D22_12UTC | 2,247.21 | -467.17 | 244.59 | 280.56 | -234.92 | 5.83 [-73.64, 87.92] p=0.895 | -398.05 [-8,222.36, 7,203.64] p=0.926 |
| monthly_K2_basket | D22_12UTC | 962.04 | -404.67 | 34.63 | 56.84 | -270.56 | 5.70 [-41.84, 52.43] p=0.825 | -158.54 [-3,640.35, 3,372.50] p=0.929 |
| monthly_K2_basket_btceth | D01_18UTC | 8,516.01 | -366.55 | 4,838.44 | -58.96 | -289.90 | -222.78 [-1,507.46, 966.62] p=0.729 | -110,492.29 [-691,727.06, 459,533.09] p=0.715 |
| monthly_K3_BTC | D01_18UTC | 5,112.18 | -330.10 | 4,366.61 | 179.64 | -302.90 | -96.68 [-380.34, 204.44] p=0.497 | -46,725.06 [-183,625.90, 98,482.18] p=0.532 |
| monthly_K3_ETH | D01_18UTC | 11,686.24 | -411.45 | 5,176.55 | -294.63 | -286.15 | -482.61 [-3,364.32, 2,276.51] p=0.754 | -174,393.24 [-1,194,813.31, 864,093.11] p=0.744 |
| monthly_K3_SOL | D22_12UTC | 2,323.28 | -468.28 | 260.40 | 300.03 | -235.09 | 21.64 [-136.36, 173.01] p=0.806 | -382.23 [-8,533.87, 7,090.27] p=0.913 |
| monthly_K3_basket | D22_12UTC | 994.68 | -406.64 | 40.72 | 64.26 | -268.25 | 11.79 [-61.58, 79.64] p=0.739 | -152.45 [-3,845.68, 3,181.57] p=0.926 |
| monthly_K3_basket_btceth | D01_18UTC | 8,399.21 | -370.78 | 4,771.58 | -57.49 | -294.53 | -289.64 [-1,776.92, 1,260.12] p=0.719 | -110,559.15 [-719,905.66, 423,718.76] p=0.703 |

## Files

- `results.json` (keys control_levels, C3_levels/bh_levels, named[..].vs.{M1,M2,C3,BH}, controls_vs_bh, M2_vs_M1, grid_picks, permutation, holm, labels)
- `outputs/<schedule>_<asset>_<window>_pf_daily.csv`, `outputs/C3_<asset>_<window>_pf_daily.csv`
- `charts/overlay.png`, `charts/heatmap_block_A_<asset>.png`
