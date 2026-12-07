# M-0007 Random-day plan

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This is a recurring buy every other Wednesday at 13:00 UTC, used as a plain “random day” comparison for the other calendars. The idea is not that Wednesday is special; it is a noise reference so popular days have something to beat. In our ten-year test it landed in the same band as the monthly and Friday plans: after fees, Bitcoin was about $4,278 ahead and Ethereum about $4,897 ahead, again because the market rose. The later check period lost a few hundred dollars, just like the rest. The popular calendars have not clearly beaten this random-day plan.

| Field | Detail |
|---|---|
| Also known as | C0; every other Wednesday 13:00 UTC |
| What it is | Noise-reference recurring buy every other Wednesday at 13:00 UTC. |
| Where the idea came from | Random-timing control so calendar edges have something to beat. |
| Suggested by | Team control |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This has landed in the same band as M1, B1, and B2. Ten-year nets: BTC +$4,277.54; ETH +$4,896.77; BTC+ETH +$4,587.16. Holdout nets: BTC −$333.67; ETH −$412.62; BTC+ETH −$373.15.
- **On disk now (backtests/lookback-2026/ten-year/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/dca/results.md; backtests/lookback-2026/ten-year/dca/results.json; also five-year and 2026 windows in backtests/lookback-2026/dca/results.md; backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md
- **Charts:** findings/recurring-buys/charts/

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/dca/results.md</summary>

**results.md › Window ten_year (2017-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 4,277.54 | 259 | -185.74 [-793.30, 410.88] p=0.523 | -181.23 [-741.43, 373.89] p=0.533 | -46,814.12 [-190,558.10, 97,047.03] p=0.526 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| C0 | ETH | 4,896.77 | 259 | -762.39 [-5,342.95, 3,585.19] p=0.736 | -409.06 [-2,857.93, 2,021.98] p=0.735 | -174,673.03 [-1,260,660.62, 824,463.21] p=0.721 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| C0 | SOL | 227.91 | 143 | -10.85 [-61.73, 37.91] p=0.656 | -7.16 [-46.36, 32.00] p=0.724 | -414.73 [-7,777.26, 7,254.03] p=0.909 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| C0 | basket | 23.88 | 143 | -5.05 [-20.27, 11.61] p=0.572 | -5.20 [-25.62, 18.37] p=0.630 | -169.29 [-3,891.99, 3,323.36] p=0.931 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| C0 | basket_btceth | 4,587.16 | 259 | -474.07 [-2,854.33, 1,974.45] p=0.699 | -295.15 [-1,811.36, 1,072.80] p=0.684 | -110,743.58 [-693,519.26, 460,049.67] p=0.704 | frequency mixed with timing vs M1 (259 vs 120 buys) |

**results.md › Window y2022_2027 (2022-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 167.33 | 129 | -4.45 [-16.69, 8.44] p=0.511 | -10.18 [-35.15, 14.13] p=0.446 | 92.46 [-654.97, 1,059.14] p=0.833 | frequency mixed with timing vs M1 (129 vs 60 buys) |
| C0 | ETH | -299.57 | 129 | -1.34 [-19.17, 15.10] p=0.883 | -3.31 [-21.06, 13.07] p=0.681 | 288.71 [-675.09, 1,386.16] p=0.583 | frequency mixed with timing vs M1 (129 vs 60 buys) |
| C0 | SOL | 261.78 | 129 | -8.03 [-46.76, 31.51] p=0.714 | -7.16 [-43.83, 33.95] p=0.740 | 875.94 [-3,340.60, 4,883.32] p=0.664 | frequency mixed with timing vs M1 (129 vs 60 buys) |
| C0 | basket | 43.18 | 129 | -4.61 [-21.06, 14.06] p=0.620 | -6.88 [-30.96, 18.97] p=0.571 | 419.04 [-1,101.41, 2,016.07] p=0.619 | frequency mixed with timing vs M1 (129 vs 60 buys) |
| C0 | basket_btceth | -66.12 | 129 | -2.90 [-16.13, 10.78] p=0.698 | -6.74 [-27.05, 12.13] p=0.523 | 190.59 [-610.81, 1,211.45] p=0.704 | frequency mixed with timing vs M1 (129 vs 60 buys) |

**results.md › Window y2026 (2026-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | -300.51 | 24 | -3.80 [-36.68, 28.55] p=0.818 | -0.88 [-20.51, 18.05] p=0.941 | 122.29 [-226.56, 487.99] p=0.527 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| C0 | ETH | -282.27 | 24 | 1.03 [-42.00, 43.79] p=0.957 | 0.88 [-27.34, 26.73] p=0.947 | 203.56 [-228.79, 696.42] p=0.442 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| C0 | SOL | -236.93 | 24 | 16.85 [-47.15, 84.65] p=0.656 | 8.03 [-34.72, 49.89] p=0.716 | 229.49 [-135.59, 669.18] p=0.368 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| C0 | basket | -273.24 | 24 | 4.69 [-37.85, 53.97] p=0.857 | 2.67 [-26.12, 32.30] p=0.867 | 185.11 [-184.73, 608.63] p=0.441 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| C0 | basket_btceth | -291.39 | 24 | -1.39 [-35.92, 38.37] p=0.965 | -0.00 [-21.72, 22.63] p=1.000 | 162.93 [-208.09, 575.05] p=0.479 | frequency mixed with timing vs M1 (24 vs 12 buys) |

**results.md › Window dec2025_onward (2025-12-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | -316.64 | 27 | -10.72 [-38.76, 20.46] p=0.461 | -6.83 [-25.15, 15.87] p=0.516 | 97.73 [-183.83, 465.16] p=0.585 | frequency mixed with timing vs M1 (27 vs 13 buys) |
| C0 | ETH | -308.79 | 27 | -11.74 [-42.89, 23.69] p=0.547 | -9.34 [-29.31, 15.13] p=0.459 | 150.41 [-249.27, 599.98] p=0.538 | frequency mixed with timing vs M1 (27 vs 13 buys) |
| C0 | SOL | -273.40 | 27 | -2.39 [-39.91, 37.24] p=0.915 | -9.04 [-32.06, 19.13] p=0.528 | 201.61 [-100.50, 580.14] p=0.355 | frequency mixed with timing vs M1 (27 vs 13 buys) |
| C0 | basket | -299.61 | 27 | -8.28 [-37.51, 29.69] p=0.638 | -8.40 [-29.96, 13.47] p=0.486 | 149.92 [-170.21, 503.33] p=0.436 | frequency mixed with timing vs M1 (27 vs 13 buys) |
| C0 | basket_btceth | -312.71 | 27 | -11.23 [-42.19, 22.04] p=0.518 | -8.09 [-28.30, 14.30] p=0.458 | 124.07 [-212.23, 547.21] p=0.557 | frequency mixed with timing vs M1 (27 vs 13 buys) |

**results.md › Window y2017 (2017-01-01 00:00 MST .. 2018-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 5,703.60 | 26 | -516.28 [-933.91, -148.21] p=0.020 | -434.37 [-737.31, -173.65] p=0.002 | -7,295.33 [-13,115.01, -2,501.30] p=0.019 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | 15,694.18 | 26 | -3,813.87 [-7,757.89, -466.99] p=0.084 | -1,929.87 [-3,923.71, -212.66] p=0.082 | -71,442.71 [-143,305.13, -9,459.96] p=0.076 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket_btceth | 10,698.89 | 26 | -2,165.07 [-4,312.84, -237.18] p=0.065 | -1,182.12 [-2,331.47, -218.45] p=0.064 | -39,369.02 [-76,402.55, -4,426.90] p=0.060 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2018 (2018-01-01 00:00 MST .. 2019-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | -481.52 | 26 | 18.31 [-8.99, 44.62] p=0.214 | -4.79 [-36.15, 23.17] p=0.758 | 255.35 [-342.07, 1,007.11] p=0.515 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | -577.64 | 26 | 32.38 [-54.28, 118.24] p=0.481 | -0.27 [-41.90, 45.37] p=0.997 | 249.45 [-1,315.84, 1,665.99] p=0.760 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket_btceth | -529.58 | 26 | 25.34 [-26.53, 85.13] p=0.380 | -2.53 [-35.05, 31.86] p=0.874 | 252.40 [-488.98, 1,082.35] p=0.632 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2019 (2019-01-01 00:00 MST .. 2020-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 164.18 | 26 | -38.93 [-140.48, 44.25] p=0.473 | -4.62 [-34.15, 26.28] p=0.776 | -754.66 [-2,352.35, 675.50] p=0.379 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | -230.78 | 26 | -11.83 [-124.20, 93.26] p=0.846 | 0.32 [-37.39, 36.59] p=0.991 | -191.09 [-1,636.55, 1,112.62] p=0.815 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket_btceth | -33.30 | 26 | -25.38 [-140.09, 69.31] p=0.654 | -2.15 [-38.36, 31.73] p=0.906 | -472.88 [-1,898.17, 791.78] p=0.552 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2020 (2020-01-01 00:00 MST .. 2021-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 1,835.34 | 27 | -126.40 [-257.28, -23.42] p=0.079 | -144.75 [-286.43, -33.51] p=0.022 | -1,157.49 [-2,368.56, 123.05] p=0.103 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | ETH | 1,893.52 | 27 | -176.98 [-369.11, 34.53] p=0.144 | -139.00 [-282.26, -0.61] p=0.077 | -2,715.01 [-5,228.86, 409.60] p=0.109 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| C0 | basket_btceth | 1,864.43 | 27 | -151.69 [-297.83, -0.63] p=0.076 | -141.87 [-266.72, -33.97] p=0.065 | -1,936.25 [-3,735.14, -31.07] p=0.086 | frequency mixed with timing vs M1 (27 vs 12 buys) |

**results.md › Window y2021 (2021-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 23.73 | 26 | -48.05 [-179.29, 86.49] p=0.537 | 3.43 [-50.31, 50.39] p=0.891 | -556.79 [-2,114.05, 1,172.26] p=0.551 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | 527.21 | 26 | -286.75 [-656.20, 78.73] p=0.194 | -113.15 [-283.67, 59.51] p=0.227 | -3,398.77 [-7,684.68, 1,300.32] p=0.191 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | 1,335.43 | 14 | -31.66 [-140.16, 82.70] p=0.634 | 42.50 [-6.36, 80.86] p=0.138 | -1,853.27 [-4,839.44, 793.82] p=0.252 | frequency mixed with timing vs M1 (14 vs 6 buys) |
| C0 | basket | 517.21 | 14 | 3.77 [-57.69, 70.54] p=0.914 | 40.79 [5.34, 78.00] p=0.111 | -780.64 [-1,934.05, 379.01] p=0.305 | frequency mixed with timing vs M1 (14 vs 6 buys) |
| C0 | basket_btceth | 275.47 | 26 | -167.40 [-399.08, 71.31] p=0.257 | -54.86 [-146.70, 41.97] p=0.296 | -1,977.78 [-4,532.92, 915.96] p=0.203 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2022 (2022-01-01 00:00 MST .. 2023-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | -356.42 | 26 | 28.22 [-13.41, 72.10] p=0.278 | 7.29 [-20.29, 35.34] p=0.625 | 297.48 [-189.59, 830.14] p=0.276 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | -331.02 | 26 | 31.92 [-23.09, 87.17] p=0.305 | 5.42 [-48.01, 55.90] p=0.844 | 352.40 [-193.33, 1,006.03] p=0.316 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | -734.99 | 26 | 35.31 [-16.45, 92.97] p=0.266 | 11.30 [-40.96, 63.19] p=0.710 | 209.21 [-668.68, 1,262.68] p=0.716 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket | -474.14 | 26 | 31.82 [-18.43, 82.30] p=0.249 | 8.00 [-35.22, 48.42] p=0.729 | 286.36 [-314.65, 1,054.65] p=0.463 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket_btceth | -343.72 | 26 | 30.07 [-16.10, 78.45] p=0.267 | 6.36 [-32.95, 41.99] p=0.775 | 324.94 [-151.05, 862.43] p=0.300 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2023 (2023-01-01 00:00 MST .. 2024-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 502.68 | 26 | -66.04 [-111.59, -17.34] p=0.023 | -40.11 [-68.54, -14.35] p=0.025 | -1,019.98 [-1,971.66, -135.83] p=0.058 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | 272.15 | 26 | -38.87 [-78.06, -5.50] p=0.054 | -17.86 [-33.05, -3.14] p=0.068 | -608.22 [-1,237.19, -35.05] p=0.077 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | 3,320.31 | 26 | -437.05 [-886.00, -42.10] p=0.085 | -144.00 [-301.94, -16.39] p=0.089 | -5,976.74 [-11,894.48, -801.86] p=0.071 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket | 1,365.05 | 26 | -180.66 [-342.20, -27.51] p=0.057 | -67.32 [-129.30, -12.14] p=0.043 | -2,534.98 [-4,688.79, -512.33] p=0.048 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket_btceth | 387.41 | 26 | -52.46 [-89.72, -16.11] p=0.030 | -28.98 [-50.45, -8.17] p=0.017 | -814.10 [-1,627.05, -107.63] p=0.048 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2024 (2024-01-01 00:00 MST .. 2025-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 461.77 | 26 | -60.16 [-123.69, -2.39] p=0.077 | -26.94 [-49.72, -6.13] p=0.026 | -708.32 [-1,780.38, 222.71] p=0.226 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | ETH | 100.76 | 26 | -25.58 [-91.66, 35.31] p=0.467 | -13.48 [-44.81, 12.35] p=0.447 | -339.11 [-1,641.27, 640.08] p=0.614 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | SOL | 259.11 | 26 | -48.11 [-153.77, 51.38] p=0.424 | -30.92 [-81.17, 11.05] p=0.269 | -566.45 [-2,229.58, 1,231.43] p=0.558 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket | 273.88 | 26 | -44.62 [-116.11, 27.10] p=0.272 | -23.78 [-55.38, 3.74] p=0.187 | -537.96 [-1,773.28, 663.09] p=0.427 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| C0 | basket_btceth | 281.27 | 26 | -42.87 [-102.36, 16.44] p=0.255 | -20.21 [-45.30, 1.84] p=0.147 | -523.72 [-1,609.14, 464.79] p=0.371 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2025 (2025-01-01 00:00 MST .. 2026-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | -135.91 | 27 | -4.28 [-40.09, 48.21] p=0.893 | 1.94 [-18.09, 29.00] p=0.935 | -55.78 [-437.71, 398.85] p=0.792 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | ETH | 48.01 | 27 | -0.27 [-81.76, 75.41] p=0.992 | 8.02 [-33.03, 48.33] p=0.718 | 172.62 [-338.41, 887.65] p=0.699 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | SOL | -237.61 | 27 | 13.17 [-48.51, 79.21] p=0.717 | 14.84 [-14.60, 49.92] p=0.416 | 116.31 [-622.03, 1,188.38] p=0.867 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | basket | -108.50 | 27 | 2.88 [-49.61, 67.90] p=0.925 | 8.27 [-16.66, 38.03] p=0.630 | 77.72 [-405.36, 733.38] p=0.919 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| C0 | basket_btceth | -43.95 | 27 | -2.27 [-56.19, 60.34] p=0.931 | 4.98 [-21.15, 33.82] p=0.751 | 58.42 [-325.07, 592.54] p=0.890 | frequency mixed with timing vs M1 (27 vs 12 buys) |

**results.md › Window pre2022_unseen (2017-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 7,488.05 | 131 | -437.07 [-1,191.77, 279.94] p=0.272 | -390.92 [-1,098.31, 258.41] p=0.230 | -39,173.05 [-98,826.19, 23,930.55] p=0.236 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| C0 | ETH | 25,203.18 | 131 | -3,946.09 [-9,434.46, 1,119.38] p=0.143 | -2,141.17 [-5,052.37, 613.85] p=0.154 | -405,297.29 [-999,062.66, 147,419.73] p=0.178 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| C0 | SOL | 1,335.43 | 14 | -31.66 [-134.92, 87.93] p=0.631 | 42.50 [-2.13, 81.84] p=0.150 | -1,853.27 [-4,727.64, 700.30] p=0.261 | frequency mixed with timing vs M1 (14 vs 6 buys) |
| C0 | basket | 517.21 | 14 | 3.77 [-61.18, 76.57] p=0.895 | 40.79 [5.97, 76.23] p=0.094 | -780.64 [-2,027.18, 472.63] p=0.322 | frequency mixed with timing vs M1 (14 vs 6 buys) |
| C0 | basket_btceth | 16,345.61 | 131 | -2,191.58 [-5,102.94, 535.08] p=0.151 | -1,266.04 [-3,061.43, 278.11] p=0.155 | -222,235.17 [-538,773.47, 57,864.24] p=0.176 | frequency mixed with timing vs M1 (131 vs 60 buys) |

**results.md › Window block_A (2017-01-01 00:00 MST .. 2024-01-01 10:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | 4,986.19 | 183 | -205.48 [-647.29, 238.32] p=0.383 | -210.42 [-661.40, 223.51] p=0.357 | -37,378.61 [-113,457.94, 43,284.29] p=0.351 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| C0 | ETH | 11,051.98 | 183 | -1,570.84 [-5,811.17, 3,059.57] p=0.497 | -851.91 [-3,125.93, 1,427.45] p=0.488 | -256,593.07 [-933,173.80, 431,518.04] p=0.490 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| C0 | SOL | 2,218.74 | 66 | 13.36 [-44.64, 71.37] p=0.649 | 3.73 [-55.63, 64.60] p=0.918 | 627.49 [-5,243.54, 6,377.51] p=0.841 | frequency mixed with timing vs M1 (66 vs 31 buys) |
| C0 | basket | 947.90 | 66 | 12.39 [-17.39, 43.50] p=0.470 | 0.10 [-37.23, 36.67] p=0.996 | 408.53 [-2,681.75, 3,282.00] p=0.783 | frequency mixed with timing vs M1 (66 vs 31 buys) |
| C0 | basket_btceth | 8,019.08 | 183 | -888.16 [-3,303.66, 1,369.64] p=0.470 | -531.17 [-1,870.83, 786.49] p=0.441 | -146,985.84 [-532,915.44, 230,542.72] p=0.442 | frequency mixed with timing vs M1 (183 vs 85 buys) |

**results.md › Window block_B (2024-01-01 10:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| C0 | BTC | -333.67 | 77 | -1.94 [-36.78, 33.06] p=0.905 | -0.41 [-17.76, 17.51] p=0.975 | -515.27 [-2,576.81, 1,492.26] p=0.625 | frequency mixed with timing vs M1 (77 vs 35 buys) |
| C0 | ETH | -412.62 | 77 | -6.63 [-40.55, 31.44] p=0.741 | -2.58 [-22.52, 18.72] p=0.813 | -73.94 [-2,010.84, 1,713.65] p=0.939 | frequency mixed with timing vs M1 (77 vs 35 buys) |
| C0 | SOL | -468.52 | 77 | -4.75 [-57.96, 45.34] p=0.878 | -3.85 [-34.89, 26.60] p=0.848 | -92.19 [-2,852.78, 2,788.24] p=0.955 | frequency mixed with timing vs M1 (77 vs 35 buys) |
| C0 | basket | -404.94 | 77 | -4.44 [-41.50, 31.63] p=0.829 | -2.28 [-23.40, 17.55] p=0.840 | -227.13 [-2,365.40, 1,770.34] p=0.836 | frequency mixed with timing vs M1 (77 vs 35 buys) |
| C0 | basket_btceth | -373.15 | 77 | -4.29 [-35.06, 32.10] p=0.819 | -1.50 [-19.06, 18.35] p=0.892 | -294.60 [-2,350.86, 1,603.10] p=0.752 | frequency mixed with timing vs M1 (77 vs 35 buys) |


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
| C0, BTC | $627.57 / $573.39 / $1,055.65 / $5,157.99 | $614.22 / $560.49 / $1,038.75 / $5,107.12 | $627.24 / $573.07 / $1,055.24 / $5,156.76 | $614.68 / $560.93 / $1,039.33 / $5,108.86 | $613.07 / $559.37 / $1,037.29 / $5,102.72 | $611.46 / $557.82 / $1,035.25 / $5,096.58 | $608.23 / $554.70 / $1,031.17 / $5,084.29 | $621.93 / $567.94 / $1,048.51 / $5,136.50 | $621.12 / $567.16 / $1,047.49 / $5,133.43 | $619.51 / $565.60 / $1,045.45 / $5,127.28 |
| C0, ETH | $656.00 / $564.20 / $651.54 / $6,850.34 | $642.67 / $551.62 / $638.25 / $6,786.66 | $655.67 / $563.89 / $651.22 / $6,848.78 | $642.88 / $551.82 / $638.46 / $6,787.67 | $641.24 / $550.27 / $636.83 / $6,779.83 | $639.60 / $548.72 / $635.19 / $6,772.00 | $636.32 / $545.63 / $631.92 / $6,756.33 | $650.26 / $558.78 / $645.82 / $6,822.92 | $649.44 / $558.01 / $645.00 / $6,819.01 | $647.80 / $556.46 / $643.37 / $6,811.17 |
| C0, SOL | $679.73 / $493.66 / $1,134.96 / $1,116.83 | $666.17 / $481.62 / $1,117.69 / $1,099.71 | $679.40 / $493.36 / $1,134.54 / $1,116.41 | $666.42 / $481.84 / $1,118.01 / $1,100.02 | $664.76 / $480.36 / $1,115.89 / $1,097.92 | $663.10 / $478.88 / $1,113.77 / $1,095.82 | $659.77 / $475.93 / $1,109.53 / $1,091.62 | $673.91 / $488.49 / $1,127.54 / $1,109.47 | $673.08 / $487.75 / $1,126.48 / $1,108.42 | $671.41 / $486.27 / $1,124.37 / $1,106.32 |
| C0, basket | $654.43 / $543.75 / $947.38 / $936.14 | $641.02 / $531.24 / $931.57 / $920.41 | $654.10 / $543.44 / $947.00 / $935.75 | $641.33 / $531.53 / $931.93 / $920.78 | $639.69 / $530.00 / $930.00 / $918.86 | $638.05 / $528.47 / $928.07 / $916.94 | $634.77 / $525.42 / $924.21 / $913.10 | $648.70 / $538.40 / $940.62 / $929.42 | $647.88 / $537.64 / $939.66 / $928.46 | $646.24 / $536.11 / $937.73 / $926.54 |
| C0, basket_btceth | $641.78 / $568.79 / $853.59 / $6,004.17 | $628.44 / $556.05 / $838.50 / $5,946.89 | $641.46 / $568.48 / $853.23 / $6,002.77 | $628.78 / $556.37 / $838.90 / $5,948.26 | $627.15 / $554.82 / $837.06 / $5,941.28 | $625.53 / $553.27 / $835.22 / $5,934.29 | $622.28 / $550.16 / $831.55 / $5,920.31 | $636.09 / $563.36 / $847.16 / $5,979.71 | $635.28 / $562.58 / $846.25 / $5,976.22 | $633.65 / $561.03 / $844.41 / $5,969.23 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| BTC | rule | $614.22 | $560.49 | $1,038.75 | $5,107.12 |
| BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| ETH | rule | $642.67 | $551.62 | $638.25 | $6,786.66 |
| ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| BTC+ETH | rule | $628.44 | $556.05 | $838.50 | $5,946.89 |
| BTC+ETH | B&H BTC+ETH | $481.49 | $499.64 | $638.52 | $134,879.65 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0007.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`). Method: each day's change in the ten-year C0 program's account value is assigned the coin's label for that day (same method as `findings/market-regimes/code/analyze.py`, DCA section).

Source: `backtests/lookback-2026/ten-year/dca/outputs/C0_<COIN>_ten_year_pf_daily.csv` (locked ten-year study output, 2017-01-01 to its end date; read only).

| coin | regime | days | USD change on the $1,000 program (after Kraken cost) | mean daily change |
|---|---|---:|---:|---:|
| BTC | Rising | 1626 | $14,398.76 | +0.249% |
| BTC | Sideways | 1104 | -$1,561.59 | +0.036% |
| BTC | Falling | 894 | -$7,940.85 | -0.184% |
| BTC | Unlabeled | 1 | -$618.78 | -10.494% |
| ETH | Rising | 1676 | $24,620.54 | +0.310% |
| ETH | Sideways | 807 | -$7,480.79 | +0.052% |
| ETH | Falling | 1141 | -$12,041.68 | -0.149% |
| ETH | Unlabeled | 1 | -$201.30 | -3.301% |
| SOL | Rising | 714 | $3,297.53 | +0.281% |
| SOL | Sideways | 475 | -$210.15 | +0.025% |
| SOL | Falling | 716 | -$2,972.22 | -0.171% |
| SOL | Unlabeled | 92 | $112.76 | +0.122% |

Before fees: not measured. Only the after-cost (Kraken-primary) daily equity files were kept for this schedule; the regime REPORT notes that fees barely move recurring-buy results. Basket rows: not measured (no single-coin label rule for the basket).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` | spec file |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); spec file |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1233-DCA-PRIORS.md` | mentions 3 line(s): L7, L16, L19; e.g. “These are PRIORS, reported separately from the 24 grid picks that are selected on the first 70% of the five-ye” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md` | mentions 3 line(s): L2, L16, L19; e.g. “Written 2026-12-04 12:37 MST (America/Denver), AFTER Amendment 1 (B1, B1u, B2, C0; sha logged) and BEFORE any ” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md` | mentions 6 line(s): L7, L11, L15, L16, L29, L32; e.g. “M1 (monthly, one buy on the 1st at 01:00 America/Denver) and M2 (semi-monthly, buys on the 1st and the 15th at” |
| 2026-12-04 | Study file | `backtests/lookback-2026/dca/NOTE-2026-12-04-C3-LABEL.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/dca/PLAN-2026-12-04-1232-DCA.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` | mentions 2 line(s): L17, L35; e.g. “- Named priors: B1, B1u, B2 (Researcher note sha fee9d6b8…0865). Reference: C0 (every other Wednesday 13:00 UT” |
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
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/make_report_dca10.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/dca/results.md` | listed in the catalog (results_path); mentions 80 line(s): L124, L125, L126, L127, L128, L150 (+74 more); e.g. “/ C0 / BTC / 4,277.54 / 259 / -185.74 [-793.30, 410.88] p=0.523 / -181.23 [-741.43, 373.89] p=0.533 / -46,814.” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.log` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_ETH.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/dca/charts/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/dca/results.md` | listed in the catalog (results_path); mentions 40 line(s): L8, L9, L92, L93, L94, L95 (+34 more); e.g. “- Every other schedule (B1, B1u, B2, the 24 grid picks selected on block A only, and C0 / the random-day refer” |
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
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 10 line(s): L44, L55, L66, L77, L88, L188 (+4 more); e.g. “/ C0: every other Wednesday, 13:00 UTC / Bitcoin / $614.22 / $501.81 / $560.49 / $634.90 / $1,038.75 / $933.32” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 11 line(s): L59, L70, L215, L227, L271, L392 (+5 more); e.g. “- Day and time of recurring buys did not matter in a way we could measure. Popular calendars, the 1st of the m” |

Trail size: 52 items. FINDINGS.md conclusion IDs mentioning this method: C-13, C-22.

By type: Amendment / addendum ×5; Chart ×19; FINDINGS.md section ×1; Idea / reference note ×2; PREREG / plan ×2; PREREG-LOG row ×2; PREREG-LOG: amendment ×4; Results ×4; Study file ×9; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
