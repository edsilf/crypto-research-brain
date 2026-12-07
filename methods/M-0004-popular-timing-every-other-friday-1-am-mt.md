# M-0004 Popular timing, every other Friday 1 AM MST

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This plan makes a recurring buy every other Friday at 1 AM Mountain Time, a schedule people sometimes pick around payday. The idea is that a popular day or hour might offer a slightly better price than a plain monthly buy. In our ten-year test it landed in the same tight band as buying on the 1st: after fees, Bitcoin was about $4,293 ahead and Ethereum about $4,725 ahead. The later check period lost a few hundred dollars, just like the other calendars. It has not shown a meaningful edge over the monthly plan or over random days.

| Field | Detail |
|---|---|
| Also known as | B1 |
| What it is | Recurring buy every other Friday at 1 AM Mountain Time. |
| Where the idea came from | Popular payday / Friday timing, tested against M1 and a random-day plan. |
| Suggested by | Popular-timing hypothesis (team lookback) |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This has landed in the same tight band as M1 so far, with no meaningful edge over M1 or over random days (Holm p = 1.0 on the holdout). Ten-year nets: BTC +$4,293.33; ETH +$4,724.62; BTC+ETH +$4,508.98. Holdout nets: BTC −$330.82; ETH −$412.65; BTC+ETH −$371.73.
- **On disk now (backtests/lookback-2026/ten-year/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/dca/results.md; backtests/lookback-2026/ten-year/dca/results.json; also five-year and 2026 windows in backtests/lookback-2026/dca/results.md; backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md
- **Charts:** findings/recurring-buys/charts/

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/dca/results.md</summary>

**results.md › Window ten_year (2017-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 4,293.33 | 259 | -169.95 [-663.33, 299.42] p=0.521 | -165.44 [-684.85, 367.35] p=0.537 | -46,798.33 [-186,760.70, 94,302.85] p=0.519 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B1 | ETH | 4,724.62 | 259 | -934.54 [-6,595.95, 4,380.25] p=0.760 | -581.21 [-4,144.50, 2,930.60] p=0.744 | -174,845.17 [-1,176,469.88, 903,076.78] p=0.742 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B1 | SOL | 248.62 | 143 | 9.86 [-81.54, 101.47] p=0.841 | 13.55 [-97.47, 123.77] p=0.815 | -394.02 [-8,229.82, 6,815.76] p=0.915 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| B1 | basket | 36.22 | 143 | 7.29 [-46.27, 59.56] p=0.800 | 7.14 [-44.37, 55.33] p=0.778 | -156.95 [-3,849.70, 3,626.87] p=0.942 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| B1 | basket_btceth | 4,508.98 | 259 | -552.25 [-3,533.41, 2,236.99] p=0.714 | -373.32 [-2,264.75, 1,520.71] p=0.706 | -110,821.75 [-660,267.14, 466,871.57] p=0.709 | frequency mixed with timing vs M1 (259 vs 120 buys) |

**results.md › Window y2022_2027 (2022-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 177.66 | 128 | 5.89 [-25.16, 36.06] p=0.708 | 0.15 [-11.92, 11.05] p=0.985 | 102.80 [-736.23, 1,043.13] p=0.819 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1 | ETH | -298.82 | 128 | -0.60 [-25.12, 23.79] p=0.968 | -2.56 [-17.70, 11.52] p=0.720 | 289.46 [-740.60, 1,298.44] p=0.582 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1 | SOL | 276.03 | 128 | 6.22 [-64.27, 77.88] p=0.857 | 7.09 [-57.87, 72.32] p=0.840 | 890.19 [-3,215.48, 4,981.53] p=0.669 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1 | basket | 51.62 | 128 | 3.84 [-35.20, 40.60] p=0.846 | 1.56 [-24.08, 26.56] p=0.913 | 427.48 [-1,065.34, 2,077.20] p=0.616 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1 | basket_btceth | -60.58 | 128 | 2.64 [-24.79, 29.57] p=0.849 | -1.20 [-13.52, 10.94] p=0.851 | 196.13 [-648.53, 1,125.15] p=0.641 | frequency mixed with timing vs M1 (128 vs 60 buys) |

**results.md › Window y2026 (2026-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -302.66 | 24 | -5.95 [-41.72, 32.77] p=0.763 | -3.03 [-27.56, 17.36] p=0.836 | 120.14 [-211.04, 463.50] p=0.510 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1 | ETH | -289.07 | 24 | -5.77 [-55.04, 44.39] p=0.798 | -5.93 [-37.26, 24.53] p=0.755 | 196.76 [-182.81, 669.62] p=0.450 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1 | SOL | -248.39 | 24 | 5.39 [-63.79, 77.97] p=0.882 | -3.43 [-47.16, 44.15] p=0.886 | 218.03 [-130.72, 623.30] p=0.376 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1 | basket | -280.04 | 24 | -2.11 [-51.42, 49.45] p=0.948 | -4.13 [-39.72, 26.83] p=0.799 | 178.31 [-173.64, 597.47] p=0.417 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1 | basket_btceth | -295.87 | 24 | -5.86 [-45.87, 34.57] p=0.789 | -4.48 [-33.81, 21.12] p=0.763 | 158.45 [-197.00, 563.29] p=0.483 | frequency mixed with timing vs M1 (24 vs 12 buys) |

**results.md › Window dec2025_onward (2025-12-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -313.16 | 26 | -7.24 [-39.95, 29.50] p=0.668 | -3.35 [-24.31, 19.17] p=0.766 | 101.21 [-221.02, 435.75] p=0.590 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1 | ETH | -305.33 | 26 | -8.28 [-53.64, 39.85] p=0.741 | -5.89 [-36.41, 20.35] p=0.717 | 153.87 [-243.57, 649.79] p=0.534 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1 | SOL | -267.31 | 26 | 3.71 [-55.48, 65.03] p=0.907 | -2.94 [-47.32, 33.97] p=0.900 | 207.70 [-88.47, 581.01] p=0.330 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1 | basket | -295.27 | 26 | -3.94 [-49.29, 38.77] p=0.873 | -4.06 [-37.63, 24.81] p=0.816 | 154.26 [-179.96, 540.43] p=0.393 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1 | basket_btceth | -309.24 | 26 | -7.76 [-44.62, 30.32] p=0.719 | -4.62 [-29.83, 18.17] p=0.731 | 127.54 [-220.02, 517.45] p=0.480 | frequency mixed with timing vs M1 (26 vs 13 buys) |

**results.md › Window y2017 (2017-01-01 00:00 MST .. 2018-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 5,697.73 | 26 | -522.15 [-957.63, -149.36] p=0.043 | -440.23 [-770.90, -132.92] p=0.011 | -7,301.20 [-12,999.36, -2,734.58] p=0.019 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 14,698.04 | 26 | -4,810.01 [-10,174.17, -345.31] p=0.078 | -2,926.01 [-5,826.12, -228.79] p=0.072 | -72,438.85 [-147,314.16, -5,801.58] p=0.079 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket_btceth | 10,197.88 | 26 | -2,666.08 [-5,271.20, -372.01] p=0.069 | -1,683.12 [-3,388.55, -245.32] p=0.045 | -39,870.02 [-77,737.82, -4,646.33] p=0.077 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2018 (2018-01-01 00:00 MST .. 2019-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -472.92 | 26 | 26.91 [-4.43, 57.22] p=0.168 | 3.81 [-25.46, 30.59] p=0.804 | 263.95 [-321.88, 999.52] p=0.498 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | -567.19 | 26 | 42.83 [-78.18, 146.01] p=0.481 | 10.18 [-24.79, 47.80] p=0.612 | 259.90 [-1,305.11, 1,792.04] p=0.757 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket_btceth | -520.05 | 26 | 34.87 [-31.65, 99.82] p=0.346 | 6.99 [-19.21, 38.08] p=0.694 | 261.92 [-493.38, 1,089.02] p=0.614 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2019 (2019-01-01 00:00 MST .. 2020-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 163.95 | 26 | -39.17 [-140.10, 46.50] p=0.471 | -4.86 [-33.45, 25.03] p=0.760 | -754.90 [-2,506.69, 596.52] p=0.391 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | -220.91 | 26 | -1.96 [-92.81, 91.01] p=0.963 | 10.20 [-12.55, 30.42] p=0.374 | -181.22 [-1,522.87, 1,054.88] p=0.814 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket_btceth | -28.48 | 26 | -20.56 [-130.38, 65.77] p=0.711 | 2.67 [-20.16, 25.26] p=0.830 | -468.06 [-1,902.08, 844.66] p=0.593 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2020 (2020-01-01 00:00 MST .. 2021-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 1,948.76 | 26 | -12.97 [-68.78, 53.53] p=0.735 | -31.32 [-69.78, 1.26] p=0.154 | -1,044.07 [-2,148.44, 54.23] p=0.124 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 2,011.87 | 26 | -58.63 [-168.58, 69.24] p=0.361 | -20.65 [-54.52, 16.97] p=0.279 | -2,596.66 [-5,011.47, 94.79] p=0.090 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1 | basket_btceth | 1,980.31 | 26 | -35.80 [-121.66, 61.40] p=0.500 | -25.98 [-61.15, 7.16] p=0.201 | -1,820.37 [-3,563.60, 26.54] p=0.082 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2021 (2021-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 40.25 | 27 | -31.54 [-152.73, 92.08] p=0.664 | 19.95 [-15.29, 53.65] p=0.267 | -540.28 [-2,025.38, 1,297.32] p=0.538 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B1 | ETH | 646.14 | 27 | -167.82 [-420.45, 95.24] p=0.246 | 5.79 [-36.21, 42.62] p=0.824 | -3,279.84 [-7,425.28, 969.20] p=0.201 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B1 | SOL | 1,344.88 | 15 | -22.21 [-170.29, 111.25] p=0.746 | 51.94 [-25.97, 161.17] p=0.392 | -1,843.83 [-4,429.24, 781.04] p=0.270 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1 | basket | 513.07 | 15 | -0.37 [-102.82, 101.12] p=1.000 | 36.65 [-7.19, 86.47] p=0.224 | -784.78 [-2,000.23, 467.64] p=0.320 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1 | basket_btceth | 343.20 | 27 | -99.68 [-284.09, 93.20] p=0.326 | 12.87 [-24.32, 43.95] p=0.497 | -1,910.06 [-4,511.85, 907.93] p=0.209 | frequency mixed with timing vs M1 (27 vs 12 buys) |

**results.md › Window y2022 (2022-01-01 00:00 MST .. 2023-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -352.29 | 26 | 32.35 [-7.24, 74.14] p=0.146 | 11.42 [-21.40, 40.34] p=0.549 | 301.61 [-199.47, 826.51] p=0.296 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | -329.09 | 26 | 33.85 [-21.56, 86.57] p=0.223 | 7.35 [-47.06, 57.96] p=0.816 | 354.33 [-208.69, 1,026.55] p=0.307 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | -731.98 | 26 | 38.31 [-18.61, 99.39] p=0.236 | 14.30 [-44.79, 71.09] p=0.652 | 212.21 [-598.17, 1,243.83] p=0.700 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket | -471.12 | 26 | 34.84 [-12.28, 87.22] p=0.197 | 11.02 [-39.21, 57.99] p=0.664 | 289.38 [-246.66, 985.83] p=0.478 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket_btceth | -340.69 | 26 | 33.10 [-13.04, 83.09] p=0.179 | 9.38 [-36.09, 47.92] p=0.687 | 327.97 [-197.56, 926.22] p=0.328 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2023 (2023-01-01 00:00 MST .. 2024-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 511.32 | 26 | -57.40 [-101.32, -7.53] p=0.058 | -31.47 [-63.67, 2.63] p=0.096 | -1,011.34 [-1,945.62, -90.80] p=0.070 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 267.58 | 26 | -43.45 [-90.99, 0.84] p=0.112 | -22.43 [-48.69, 4.95] p=0.162 | -612.79 [-1,342.43, -40.76] p=0.071 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | 3,359.55 | 26 | -397.81 [-829.74, -27.67] p=0.082 | -104.76 [-233.23, 3.68] p=0.125 | -5,937.51 [-11,956.15, -1,092.30] p=0.084 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket | 1,379.48 | 26 | -166.22 [-338.40, -26.58] p=0.075 | -52.89 [-104.28, -0.60] p=0.100 | -2,520.55 [-4,793.43, -508.89] p=0.034 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket_btceth | 389.45 | 26 | -50.43 [-94.37, -8.69] p=0.052 | -26.95 [-53.52, 3.44] p=0.109 | -812.07 [-1,613.52, -156.77] p=0.058 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2024 (2024-01-01 00:00 MST .. 2025-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 470.54 | 26 | -51.40 [-127.70, 11.06] p=0.165 | -18.17 [-46.17, 8.97] p=0.249 | -699.56 [-1,769.66, 194.58] p=0.245 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 108.91 | 26 | -17.43 [-97.87, 56.66] p=0.663 | -5.32 [-45.95, 31.31] p=0.789 | -330.95 [-1,620.55, 650.69] p=0.606 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | 261.89 | 26 | -45.34 [-173.98, 83.38] p=0.534 | -28.15 [-91.04, 28.42] p=0.437 | -563.68 [-2,217.28, 1,128.84] p=0.561 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket | 280.45 | 26 | -38.05 [-125.75, 41.99] p=0.400 | -17.21 [-63.69, 21.06] p=0.446 | -531.40 [-1,720.26, 695.49] p=0.429 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket_btceth | 289.73 | 26 | -34.41 [-106.38, 33.31] p=0.382 | -11.75 [-46.47, 21.33] p=0.525 | -515.26 [-1,594.10, 448.44] p=0.405 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2025 (2025-01-01 00:00 MST .. 2026-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -138.95 | 26 | -7.33 [-42.85, 36.74] p=0.772 | -1.11 [-22.75, 22.15] p=0.917 | -58.83 [-447.10, 391.01] p=0.831 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | ETH | 42.88 | 26 | -5.39 [-84.15, 70.94] p=0.872 | 2.89 [-30.04, 38.11] p=0.883 | 167.49 [-333.05, 878.10] p=0.741 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | SOL | -251.82 | 26 | -1.04 [-68.41, 72.26] p=0.972 | 0.63 [-40.00, 44.73] p=0.975 | 102.10 [-723.21, 1,069.41] p=0.889 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket | -115.97 | 26 | -4.59 [-59.28, 56.63] p=0.890 | 0.81 [-31.51, 35.61] p=0.958 | 70.25 [-432.01, 789.82] p=0.913 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1 | basket_btceth | -48.04 | 26 | -6.36 [-62.57, 48.60] p=0.835 | 0.89 [-24.91, 29.65] p=0.947 | 54.33 [-394.23, 625.99] p=0.916 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window pre2022_unseen (2017-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 7,518.95 | 131 | -406.16 [-1,101.97, 248.89] p=0.261 | -360.01 [-987.10, 278.01] p=0.265 | -39,142.14 [-99,646.40, 26,989.36] p=0.245 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B1 | ETH | 24,392.04 | 131 | -4,757.23 [-12,006.58, 1,894.21] p=0.167 | -2,952.31 [-7,158.51, 1,108.44] p=0.159 | -406,108.44 [-984,795.65, 190,541.57] p=0.140 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B1 | SOL | 1,344.88 | 15 | -22.21 [-176.39, 111.22] p=0.751 | 51.94 [-25.57, 157.27] p=0.414 | -1,843.83 [-4,619.69, 797.99] p=0.281 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1 | basket | 513.07 | 15 | -0.37 [-108.62, 100.94] p=1.000 | 36.65 [-9.33, 87.85] p=0.210 | -784.78 [-2,075.24, 403.88] p=0.309 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1 | basket_btceth | 15,955.50 | 131 | -2,581.70 [-6,153.72, 795.91] p=0.135 | -1,656.16 [-3,946.29, 420.12] p=0.147 | -222,625.29 [-544,443.84, 76,928.09] p=0.156 | frequency mixed with timing vs M1 (131 vs 60 buys) |

**results.md › Window block_A (2017-01-01 00:00 MST .. 2024-01-01 10:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | 5,006.01 | 183 | -185.66 [-597.72, 252.38] p=0.385 | -190.60 [-618.29, 193.86] p=0.366 | -37,358.79 [-115,127.00, 42,782.62] p=0.398 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B1 | ETH | 10,689.48 | 183 | -1,933.34 [-6,928.64, 3,596.80] p=0.499 | -1,214.41 [-4,855.81, 2,577.74] p=0.489 | -256,955.57 [-963,618.22, 453,781.76] p=0.477 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B1 | SOL | 2,244.72 | 67 | 39.34 [-52.64, 142.07] p=0.411 | 29.72 [-81.37, 139.89] p=0.574 | 653.48 [-5,689.80, 6,469.59] p=0.842 | frequency mixed with timing vs M1 (67 vs 31 buys) |
| B1 | basket | 961.27 | 67 | 25.76 [-19.43, 71.11] p=0.286 | 13.47 [-42.05, 66.17] p=0.606 | 421.90 [-2,388.75, 3,188.25] p=0.792 | frequency mixed with timing vs M1 (67 vs 31 buys) |
| B1 | basket_btceth | 7,847.74 | 183 | -1,059.50 [-3,948.24, 1,859.22] p=0.462 | -702.51 [-2,478.95, 1,176.86] p=0.447 | -147,157.18 [-533,592.45, 248,905.98] p=0.451 | frequency mixed with timing vs M1 (183 vs 85 buys) |

**results.md › Window block_B (2024-01-01 10:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1 | BTC | -330.82 | 76 | 0.90 [-38.24, 38.54] p=0.973 | 2.44 [-23.13, 28.47] p=0.835 | -512.42 [-2,579.34, 1,429.11] p=0.621 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1 | ETH | -412.65 | 76 | -6.66 [-42.46, 35.31] p=0.744 | -2.61 [-28.10, 22.76] p=0.826 | -73.96 [-2,047.49, 1,684.84] p=0.944 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1 | SOL | -470.10 | 76 | -6.32 [-56.13, 43.20] p=0.826 | -5.42 [-32.27, 21.61] p=0.718 | -93.76 [-2,852.30, 2,732.66] p=0.944 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1 | basket | -404.52 | 76 | -4.02 [-40.67, 37.69] p=0.847 | -1.86 [-24.55, 23.35] p=0.866 | -226.71 [-2,225.88, 1,900.38] p=0.833 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1 | basket_btceth | -371.73 | 76 | -2.88 [-41.46, 34.23] p=0.895 | -0.09 [-23.93, 24.38] p=0.998 | -293.19 [-2,229.37, 1,579.40] p=0.781 | frequency mixed with timing vs M1 (76 vs 35 buys) |

**results.md › HOLDOUT block B (2024-01-01 17:00 UTC onward; CONTAMINATED) — Holm-adjusted p (family of 15 per column)**

| test | net | random median | p vs K-matched random | Holm | Holm Δ vs M1 | Holm Δ vs M2 | Holm Δ vs C3 (lump-sum B&H) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B1_BTC | -330.82 | -334.25 | 0.1548 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_basket_btceth | -371.73 | -372.57 | 0.4056 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_basket | -404.52 | -403.51 | 0.6084 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_ETH | -412.65 | -410.60 | 0.7063 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_SOL | -470.10 | -465.77 | 0.8831 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

**results.md › pre2022_unseen (2017-01-01..2022-01-01; least contaminated) — Holm-adjusted p (family of 15 per column)**

| test | net | random median | p vs K-matched random | Holm | Holm Δ vs M1 | Holm Δ vs M2 | Holm Δ vs C3 (lump-sum B&H) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B1_basket | 513.07 | 486.08 | 0.2458 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_SOL | 1,344.88 | 1,299.80 | 0.2777 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_BTC | 7,518.95 | 7,488.23 | 0.3586 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_basket_btceth | 15,955.50 | 16,098.33 | 0.7772 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1_ETH | 24,392.04 | 24,703.69 | 0.7952 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |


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
| B1, BTC | $628.00 / $580.30 / $1,063.47 / $5,147.18 | $614.65 / $567.35 / $1,046.51 / $5,096.39 | $627.68 / $579.99 / $1,063.06 / $5,145.95 | $615.11 / $567.79 / $1,047.09 / $5,098.13 | $613.50 / $566.23 / $1,045.04 / $5,092.00 | $611.89 / $564.66 / $1,043.00 / $5,085.87 | $608.66 / $561.54 / $1,038.90 / $5,073.61 | $622.36 / $574.83 / $1,056.30 / $5,125.72 | $621.56 / $574.05 / $1,055.28 / $5,122.66 | $619.95 / $572.48 / $1,053.23 / $5,116.53 |
| B1, ETH | $659.66 / $568.90 / $654.33 / $6,636.00 | $646.30 / $556.28 / $641.01 / $6,574.05 | $659.33 / $568.59 / $654.00 / $6,634.47 | $646.51 / $556.48 / $641.23 / $6,575.04 | $644.87 / $554.92 / $639.59 / $6,567.42 | $643.22 / $553.37 / $637.95 / $6,559.80 | $639.94 / $550.27 / $634.67 / $6,544.56 | $653.91 / $563.46 / $648.60 / $6,609.33 | $653.08 / $562.69 / $647.78 / $6,605.52 | $651.44 / $561.14 / $646.14 / $6,597.90 |
| B1, SOL | $677.53 / $497.11 / $1,145.78 / $1,135.53 | $663.99 / $485.04 / $1,128.43 / $1,118.25 | $677.20 / $496.81 / $1,145.35 / $1,135.10 | $664.24 / $485.26 / $1,128.74 / $1,118.57 | $662.58 / $483.78 / $1,126.61 / $1,116.45 | $660.92 / $482.30 / $1,124.48 / $1,114.33 | $657.59 / $479.33 / $1,120.22 / $1,110.09 | $671.71 / $491.92 / $1,138.33 / $1,128.11 | $670.88 / $491.18 / $1,137.26 / $1,127.05 | $669.22 / $489.70 / $1,135.13 / $1,124.93 |
| B1, basket | $655.06 / $548.77 / $954.53 / $947.30 | $641.65 / $536.22 / $938.65 / $931.48 | $654.74 / $548.46 / $954.14 / $946.91 | $641.95 / $536.51 / $939.02 / $931.85 | $640.31 / $534.98 / $937.08 / $929.92 | $638.68 / $533.44 / $935.14 / $927.99 | $635.40 / $530.38 / $931.27 / $924.13 | $649.33 / $543.41 / $947.74 / $940.54 | $648.51 / $542.64 / $946.77 / $939.58 | $646.87 / $541.11 / $944.84 / $937.65 |
| B1, basket_btceth | $643.83 / $574.60 / $858.90 / $5,891.59 | $630.48 / $561.81 / $843.76 / $5,835.22 | $643.51 / $574.29 / $858.53 / $5,890.21 | $630.81 / $562.13 / $844.16 / $5,836.59 | $629.18 / $560.58 / $842.32 / $5,829.71 | $627.56 / $559.02 / $840.47 / $5,822.84 | $624.30 / $555.90 / $836.79 / $5,809.08 | $638.13 / $569.15 / $852.45 / $5,867.52 | $637.32 / $568.37 / $851.53 / $5,864.09 | $635.69 / $566.81 / $849.69 / $5,857.21 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| BTC | rule | $614.65 | $567.35 | $1,046.51 | $5,096.39 |
| BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| ETH | rule | $646.30 | $556.28 | $641.01 | $6,574.05 |
| ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| BTC+ETH | rule | $630.48 | $561.81 | $843.76 | $5,835.22 |
| BTC+ETH | B&H BTC+ETH | $481.49 | $499.64 | $638.52 | $134,879.65 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0004.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`). Method: each day's change in the ten-year B1 program's account value is assigned the coin's label for that day (same method as `findings/market-regimes/code/analyze.py`, DCA section). The M1, M2, B1 and C3 rows were already in `findings/market-regimes/tables/dca_by_regime.csv` (Dec 5); this file repeats that computation.

Source: `backtests/lookback-2026/ten-year/dca/outputs/B1_<COIN>_ten_year_pf_daily.csv` (locked ten-year study output, 2017-01-01 to its end date; read only).

| coin | regime | days | USD change on the $1,000 program (after Kraken cost) | mean daily change |
|---|---|---:|---:|---:|
| BTC | Rising | 1626 | $14,445.26 | +0.249% |
| BTC | Sideways | 1104 | -$1,568.68 | +0.036% |
| BTC | Falling | 894 | -$7,962.62 | -0.184% |
| BTC | Unlabeled | 1 | -$620.63 | -10.494% |
| ETH | Rising | 1676 | $23,811.35 | +0.305% |
| ETH | Sideways | 807 | -$7,253.70 | +0.050% |
| ETH | Falling | 1141 | -$11,637.61 | -0.146% |
| ETH | Unlabeled | 1 | -$195.42 | -3.301% |
| SOL | Rising | 714 | $3,371.49 | +0.284% |
| SOL | Sideways | 475 | -$217.69 | +0.025% |
| SOL | Falling | 716 | -$3,029.44 | -0.171% |
| SOL | Unlabeled | 92 | $124.27 | +0.134% |

Before fees: not measured. Only the after-cost (Kraken-primary) daily equity files were kept for this schedule; the regime REPORT notes that fees barely move recurring-buy results. Basket rows: not measured (no single-coin label rule for the basket).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` | spec file |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); spec file |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1233-DCA-PRIORS.md` | mentions 4 line(s): L7, L13, L14, L19; e.g. “These are PRIORS, reported separately from the 24 grid picks that are selected on the first 70% of the five-ye” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md` | mentions 5 line(s): L2, L4, L7, L16, L19; e.g. “Written 2026-12-04 12:37 MST (America/Denver), AFTER Amendment 1 (B1, B1u, B2, C0; sha logged) and BEFORE any ” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md` | mentions 5 line(s): L9, L15, L16, L29, L32; e.g. “- B1, B1u, B2 (Researcher priors, no selection)” |
| 2026-12-04 | Study file | `backtests/lookback-2026/dca/NOTE-2026-12-04-C3-LABEL.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/dca/PLAN-2026-12-04-1232-DCA.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` | mentions 3 line(s): L17, L35, L37; e.g. “- Named priors: B1, B1u, B2 (Researcher note sha fee9d6b8…0865). Reference: C0 (every other Wednesday 13:00 UT” |
| 2026-12-04 | Research note | `raw/research/2026-12-04-dca-timing-popularity.md` | mentions 2 line(s): L143, L156; e.g. “### B1 — one buy per 14-day cycle, Friday early-Denver (River 2026 hour)” |
| 2026-12-04 12:32 | PREREG-LOG row | `backtests/PREREG-LOG.md#L145` | LOOKBACK DCA PLAN (descriptive, not a gate pass): biweekly/monthly × K=1,2,3 × 4 assets, 528 series; select timing on five-year first 70% only; holdout vs median and vs 1 (sha a393e42ad3e3) |
| 2026-12-04 12:32 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L146` | LOOKBACK DCA AMENDMENT 1: Researcher out-of-sample priors B1 (Fri 01:00 America/Denver q14d), B1u (Fri 08:00 UTC q14d), B2 (Mon 00:00 UTC + Fri 01:00 Denver, 2 buys / 14d (sha 6b5813cc47eb) |
| 2026-12-04 12:36 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L147` | LOOKBACK DCA AMENDMENT 2: named monthly priors M1 (1st of month 01:00 America/Denver) and M2 (1st and 15th 01:00 America/Denver, half each); no selection; Holm family is  (sha 50f47971e35e) |
| 2026-12-04 12:38 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L148` | LOOKBACK DCA AMENDMENT 3: M1 and M2 are the two CONTROLS; all other schedules (B1, B1u, B2, 70%-selected grid picks, C0/random) reported as delta net $ and delta % vs M1, (sha 2088eebc3848) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L157` | round 2 variant B (B1, B3 forward-only; B2 dropped; forward-confirmation protocol) (sha 4359a4852fb0) |
| 2026-12-04 13:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L163` | LOOKBACK DCA NOTE: lump-sum buy-and-hold is labelled C3 (lump-sum B&H) as the formal third control alongside M1 and M2; labelling only, no numbers/rules/tests change; exi (sha 0498599389b3) |
| 2026-12-04 13:27 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L167` | LOOKBACK DCA AMENDMENT 4: ten-year window 2017-01-01..2027-01-01 (the Owner standing rule via Lead Brain 13:23); FIXED split 2024-01-01 17:00 UTC; controls M1, M2, C3 (lump-sum B&H (sha 86773ad80d79) |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/LEAD-BRAIN-NOTIFY.md` | spec file |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/make_report_dca.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/dca/results.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/run_dca.py` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/make_report_dca10.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/dca/results.md` | listed in the catalog (results_path); mentions 80 line(s): L109, L110, L111, L112, L113, L135 (+74 more); e.g. “/ B1 / BTC / 4,293.33 / 259 / -169.95 [-663.33, 299.42] p=0.521 / -165.44 [-684.85, 367.35] p=0.537 / -46,798.” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.log` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_ETH.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/dca/charts/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/dca/results.md` | listed in the catalog (results_path); mentions 44 line(s): L8, L9, L80, L81, L82, L83 (+38 more); e.g. “- Every other schedule (B1, B1u, B2, the 24 grid picks selected on block A only, and C0 / the random-day refer” |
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
| 2026-12-05 13:27 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L268` | weekly-dow PREREG (WEEKLY-DOW: one recurring buy per week on each weekday Mon..Sun, 7 gated variants W-Mon..W-Sun vs M1 (primary), M2, B1 and the same-day biweekly; 7 biw (sha 75b9a64bbdcb) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 10 line(s): L41, L52, L63, L74, L85, L173 (+4 more); e.g. “/ B1: every other Friday, 01:00 Denver / Bitcoin / $614.65 / $501.81 / $567.35 / $634.90 / $1,046.51 / $933.32” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 19 line(s): L70, L215, L227, L256, L360, L392 (+13 more); e.g. “Popular and random buy days finished in the same neighborhood as the monthly plans (for Bitcoin: B2 made $4,35” |

Trail size: 56 items. FINDINGS.md conclusion IDs mentioning this method: C-09, C-13, C-22.

By type: Amendment / addendum ×5; Chart ×19; FINDINGS.md section ×1; Idea / reference note ×2; PREREG / plan ×2; PREREG-LOG row ×3; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×4; Research note ×1; Results ×4; Study file ×10; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
