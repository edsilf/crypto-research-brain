# M-0006 Two buys every two weeks (Sun 5 PM + Fri 1 AM MST)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This plan makes two recurring buys every two weeks: Sunday at 5 PM and Friday at 1 AM Mountain Time. The idea is that splitting the purchase across two popular times might improve on a plain monthly buy. In our ten-year test it also landed near the monthly plan (Bitcoin about $4,351 ahead and Ethereum about $4,995 ahead after fees). In 2017–2021 the Ethereum version looked better than random days, but it still trailed monthly buys and that edge did not repeat in the later check period, which lost a few hundred dollars like the other calendars.

| Field | Detail |
|---|---|
| Also known as | B2 |
| What it is | Two recurring buys every two weeks: Sunday 5 PM MST and Friday 1 AM MST. |
| Where the idea came from | Popular split-week timing. |
| Suggested by | Popular-timing hypothesis (team lookback) |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This has also landed near M1. In 2017–2021, B2 on ETH beat random timing (Holm p = 0.015) but still trailed monthly buys and did not pass the later holdout. Ten-year nets: BTC +$4,350.55; ETH +$4,994.66; BTC+ETH +$4,672.60. Holdout nets: BTC −$332.04; ETH −$410.55; BTC+ETH −$371.30. Holm p = 1.0 on the official holdout.
- **On disk now (backtests/lookback-2026/ten-year/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/dca/results.md; backtests/lookback-2026/ten-year/dca/results.json; also five-year and 2026 windows in backtests/lookback-2026/dca/results.md; backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md
- **Charts:** findings/recurring-buys/charts/

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/dca/results.md</summary>

**results.md › Window ten_year (2017-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 4,350.55 | 518 | -112.74 [-445.14, 240.44] p=0.518 | -108.23 [-433.39, 194.19] p=0.512 | -46,741.12 [-190,411.48, 96,874.44] p=0.541 | frequency mixed with timing vs M1 (518 vs 120 buys) |
| B2 | ETH | 4,994.66 | 518 | -664.51 [-4,707.74, 2,930.57] p=0.738 | -311.18 [-2,065.98, 1,555.03] p=0.757 | -174,575.14 [-1,195,723.20, 834,775.53] p=0.715 | frequency mixed with timing vs M1 (518 vs 120 buys) |
| B2 | SOL | 239.04 | 285 | 0.28 [-40.30, 35.14] p=0.988 | 3.97 [-51.81, 62.11] p=0.870 | -403.60 [-8,012.35, 7,511.51] p=0.916 | frequency mixed with timing vs M1 (285 vs 66 buys) |
| B2 | basket | 30.91 | 285 | 1.98 [-28.56, 31.41] p=0.893 | 1.83 [-25.47, 30.31] p=0.898 | -162.26 [-3,692.35, 3,584.39] p=0.920 | frequency mixed with timing vs M1 (285 vs 66 buys) |
| B2 | basket_btceth | 4,672.60 | 518 | -388.62 [-2,639.73, 1,692.61] p=0.716 | -209.70 [-1,235.07, 914.56] p=0.689 | -110,658.13 [-647,803.11, 469,433.60] p=0.714 | frequency mixed with timing vs M1 (518 vs 120 buys) |

**results.md › Window y2022_2027 (2022-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 178.46 | 257 | 6.68 [-22.31, 35.82] p=0.684 | 0.95 [-8.33, 10.29] p=0.852 | 103.59 [-658.89, 936.15] p=0.821 | frequency mixed with timing vs M1 (257 vs 60 buys) |
| B2 | ETH | -296.79 | 257 | 1.43 [-23.74, 30.32] p=0.922 | -0.53 [-11.03, 10.05] p=0.926 | 291.49 [-746.14, 1,316.52] p=0.600 | frequency mixed with timing vs M1 (257 vs 60 buys) |
| B2 | SOL | 273.60 | 257 | 3.79 [-40.13, 46.50] p=0.868 | 4.66 [-37.73, 46.43] p=0.827 | 887.76 [-3,158.05, 4,884.16] p=0.644 | frequency mixed with timing vs M1 (257 vs 60 buys) |
| B2 | basket | 51.76 | 257 | 3.97 [-30.03, 34.87] p=0.799 | 1.69 [-18.04, 19.12] p=0.877 | 427.61 [-1,116.84, 1,983.00] p=0.612 | frequency mixed with timing vs M1 (257 vs 60 buys) |
| B2 | basket_btceth | -59.17 | 257 | 4.06 [-22.06, 32.92] p=0.757 | 0.21 [-8.93, 10.27] p=0.967 | 197.54 [-643.57, 1,176.23] p=0.664 | frequency mixed with timing vs M1 (257 vs 60 buys) |

**results.md › Window y2026 (2026-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | -300.91 | 48 | -4.20 [-35.67, 29.28] p=0.798 | -1.28 [-23.02, 19.04] p=0.904 | 121.89 [-231.30, 459.37] p=0.530 | frequency mixed with timing vs M1 (48 vs 12 buys) |
| B2 | ETH | -281.70 | 48 | 1.60 [-38.47, 48.71] p=0.947 | 1.44 [-26.58, 30.24] p=0.936 | 204.13 [-205.11, 734.33] p=0.435 | frequency mixed with timing vs M1 (48 vs 12 buys) |
| B2 | SOL | -243.84 | 48 | 9.95 [-49.29, 73.79] p=0.786 | 1.12 [-34.21, 42.22] p=0.956 | 222.58 [-134.17, 651.36] p=0.350 | frequency mixed with timing vs M1 (48 vs 12 buys) |
| B2 | basket | -275.48 | 48 | 2.45 [-41.68, 51.50] p=0.909 | 0.43 [-29.99, 29.56] p=0.985 | 182.87 [-191.01, 596.23] p=0.417 | frequency mixed with timing vs M1 (48 vs 12 buys) |
| B2 | basket_btceth | -291.31 | 48 | -1.30 [-37.23, 43.88] p=0.947 | 0.08 [-25.99, 24.12] p=0.997 | 163.01 [-209.69, 605.50] p=0.476 | frequency mixed with timing vs M1 (48 vs 12 buys) |

**results.md › Window dec2025_onward (2025-12-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | -311.49 | 52 | -5.58 [-33.33, 24.63] p=0.733 | -1.69 [-20.44, 19.15] p=0.862 | 102.87 [-200.31, 420.24] p=0.557 | frequency mixed with timing vs M1 (52 vs 13 buys) |
| B2 | ETH | -298.58 | 52 | -1.53 [-38.90, 43.60] p=0.956 | 0.87 [-27.59, 28.44] p=0.955 | 160.62 [-259.29, 662.14] p=0.540 | frequency mixed with timing vs M1 (52 vs 13 buys) |
| B2 | SOL | -262.55 | 52 | 8.47 [-49.18, 63.17] p=0.788 | 1.82 [-34.60, 37.22] p=0.929 | 212.46 [-106.80, 622.63] p=0.335 | frequency mixed with timing vs M1 (52 vs 13 buys) |
| B2 | basket | -290.87 | 52 | 0.46 [-41.58, 45.07] p=0.990 | 0.33 [-28.30, 27.17] p=0.986 | 158.65 [-149.08, 558.17] p=0.382 | frequency mixed with timing vs M1 (52 vs 13 buys) |
| B2 | basket_btceth | -305.04 | 52 | -3.55 [-39.08, 34.49] p=0.857 | -0.41 [-24.71, 22.78] p=0.982 | 131.75 [-224.74, 556.20] p=0.525 | frequency mixed with timing vs M1 (52 vs 13 buys) |

**results.md › Window y2017 (2017-01-01 00:00 MST .. 2018-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 5,773.68 | 53 | -446.20 [-817.11, -126.51] p=0.039 | -364.28 [-651.01, -116.99] p=0.009 | -7,225.25 [-12,447.58, -2,663.98] p=0.016 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | ETH | 15,826.69 | 53 | -3,681.35 [-7,638.82, -165.04] p=0.068 | -1,797.36 [-3,756.66, -205.23] p=0.082 | -71,310.20 [-141,369.65, -6,583.56] p=0.089 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket_btceth | 10,800.19 | 53 | -2,063.77 [-4,256.16, -279.59] p=0.085 | -1,080.82 [-2,112.41, -175.98] p=0.065 | -39,267.72 [-77,965.79, -7,715.06] p=0.070 | frequency mixed with timing vs M1 (53 vs 12 buys) |

**results.md › Window y2018 (2018-01-01 00:00 MST .. 2019-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | -450.05 | 52 | 49.78 [8.91, 82.15] p=0.027 | 26.68 [-3.71, 56.66] p=0.141 | 286.82 [-324.50, 1,063.11] p=0.469 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | -559.60 | 52 | 50.42 [-84.43, 175.68] p=0.472 | 17.77 [-33.61, 75.81] p=0.538 | 267.49 [-1,326.08, 1,847.83] p=0.765 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket_btceth | -504.83 | 52 | 50.10 [-29.44, 121.68] p=0.224 | 22.22 [-10.53, 58.77] p=0.260 | 277.15 [-489.35, 1,150.00] p=0.584 | frequency mixed with timing vs M1 (52 vs 12 buys) |

**results.md › Window y2019 (2019-01-01 00:00 MST .. 2020-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 128.37 | 52 | -74.74 [-227.75, 57.83] p=0.379 | -40.43 [-111.35, 32.42] p=0.332 | -790.47 [-2,422.00, 724.98] p=0.380 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | -240.20 | 52 | -21.25 [-175.77, 106.22] p=0.786 | -9.10 [-72.93, 48.64] p=0.775 | -200.51 [-1,663.08, 1,152.64] p=0.812 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket_btceth | -55.91 | 52 | -48.00 [-204.83, 71.76] p=0.572 | -24.76 [-88.10, 40.30] p=0.469 | -495.49 [-1,973.08, 805.33] p=0.559 | frequency mixed with timing vs M1 (52 vs 12 buys) |

**results.md › Window y2020 (2020-01-01 00:00 MST .. 2021-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 1,928.54 | 52 | -33.19 [-98.99, 44.58] p=0.399 | -51.54 [-103.60, -2.98] p=0.073 | -1,064.29 [-2,181.83, 81.61] p=0.118 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | 1,950.22 | 52 | -120.28 [-284.96, 43.33] p=0.195 | -82.30 [-172.58, 3.67] p=0.104 | -2,658.31 [-5,305.24, 187.69] p=0.097 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B2 | basket_btceth | 1,939.38 | 52 | -76.73 [-192.13, 34.35] p=0.232 | -66.92 [-133.77, -4.36] p=0.074 | -1,861.30 [-3,619.35, 75.45] p=0.087 | frequency mixed with timing vs M1 (52 vs 12 buys) |

**results.md › Window y2021 (2021-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 30.95 | 52 | -40.84 [-186.19, 110.36] p=0.582 | 10.64 [-26.48, 49.58] p=0.646 | -549.58 [-2,040.79, 1,121.06] p=0.540 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | 566.67 | 52 | -247.29 [-600.51, 95.93] p=0.212 | -73.68 [-189.44, 46.47] p=0.269 | -3,359.31 [-7,459.04, 879.85] p=0.208 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | 1,350.53 | 28 | -16.55 [-119.56, 92.23] p=0.788 | 57.60 [-11.82, 126.39] p=0.223 | -1,838.17 [-4,536.45, 789.44] p=0.267 | frequency mixed with timing vs M1 (28 vs 6 buys) |
| B2 | basket | 510.38 | 28 | -3.07 [-82.81, 80.13] p=0.965 | 33.95 [3.01, 69.00] p=0.098 | -787.48 [-2,112.31, 463.99] p=0.294 | frequency mixed with timing vs M1 (28 vs 6 buys) |
| B2 | basket_btceth | 298.81 | 52 | -144.06 [-361.73, 81.28] p=0.245 | -31.52 [-102.41, 44.43] p=0.429 | -1,954.45 [-4,629.29, 701.21] p=0.208 | frequency mixed with timing vs M1 (52 vs 12 buys) |

**results.md › Window y2022 (2022-01-01 00:00 MST .. 2023-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | -355.14 | 52 | 29.50 [3.02, 57.37] p=0.085 | 8.57 [-10.42, 27.33] p=0.423 | 298.76 [-150.08, 800.18] p=0.276 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | -329.81 | 52 | 33.13 [-2.34, 67.76] p=0.118 | 6.63 [-33.13, 41.88] p=0.761 | 353.61 [-179.82, 995.46] p=0.317 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | -736.64 | 52 | 33.66 [-8.88, 81.89] p=0.201 | 9.65 [-30.68, 46.75] p=0.662 | 207.56 [-632.72, 1,273.49] p=0.712 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket | -473.86 | 52 | 32.10 [0.06, 66.72] p=0.094 | 8.28 [-22.57, 36.45] p=0.628 | 286.64 [-323.01, 958.73] p=0.457 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket_btceth | -342.48 | 52 | 31.31 [-0.49, 65.66] p=0.093 | 7.60 [-20.73, 33.18] p=0.587 | 326.19 [-164.15, 878.74] p=0.309 | frequency mixed with timing vs M1 (52 vs 12 buys) |

**results.md › Window y2023 (2023-01-01 00:00 MST .. 2024-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 516.14 | 53 | -52.58 [-98.11, -5.11] p=0.063 | -26.64 [-56.65, 2.51] p=0.119 | -1,006.52 [-1,896.41, -144.78] p=0.050 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | ETH | 273.20 | 53 | -37.82 [-84.46, 3.52] p=0.154 | -16.81 [-39.30, 6.99] p=0.189 | -607.17 [-1,280.71, -23.92] p=0.074 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | SOL | 3,333.47 | 53 | -423.89 [-879.40, -43.50] p=0.090 | -130.84 [-279.51, -9.41] p=0.106 | -5,963.58 [-11,695.92, -736.03] p=0.098 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | basket | 1,374.27 | 53 | -171.43 [-347.62, -25.67] p=0.086 | -58.10 [-118.86, -3.81] p=0.093 | -2,525.76 [-4,647.74, -520.41] p=0.051 | frequency mixed with timing vs M1 (53 vs 12 buys) |
| B2 | basket_btceth | 394.67 | 53 | -45.20 [-88.48, -5.71] p=0.071 | -21.73 [-45.70, 2.78] p=0.121 | -806.84 [-1,547.74, -102.11] p=0.046 | frequency mixed with timing vs M1 (53 vs 12 buys) |

**results.md › Window y2024 (2024-01-01 00:00 MST .. 2025-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 466.62 | 52 | -55.32 [-135.96, 14.11] p=0.226 | -22.09 [-57.31, 14.62] p=0.284 | -703.48 [-1,697.95, 223.58] p=0.219 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | 115.69 | 52 | -10.65 [-91.60, 71.84] p=0.829 | 1.45 [-44.07, 44.54] p=0.952 | -324.18 [-1,569.75, 710.31] p=0.651 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | 285.55 | 52 | -21.68 [-150.65, 108.11] p=0.751 | -4.49 [-64.58, 48.75] p=0.886 | -540.02 [-2,225.64, 1,277.54] p=0.544 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket | 289.28 | 52 | -29.22 [-123.48, 58.49] p=0.546 | -8.38 [-56.31, 31.65] p=0.718 | -522.56 [-1,819.24, 659.17] p=0.450 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket_btceth | 291.15 | 52 | -32.99 [-115.14, 43.92] p=0.479 | -10.32 [-52.05, 27.75] p=0.653 | -513.83 [-1,543.88, 497.58] p=0.386 | frequency mixed with timing vs M1 (52 vs 12 buys) |

**results.md › Window y2025 (2025-01-01 00:00 MST .. 2026-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | -144.15 | 52 | -12.52 [-51.18, 31.52] p=0.573 | -6.31 [-27.81, 18.62] p=0.614 | -64.03 [-492.11, 443.49] p=0.809 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | ETH | 35.60 | 52 | -12.67 [-103.24, 66.74] p=0.769 | -4.38 [-53.19, 35.10] p=0.857 | 160.22 [-380.10, 848.55] p=0.733 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | SOL | -251.47 | 52 | -0.68 [-69.16, 74.85] p=0.986 | 0.99 [-54.58, 49.94] p=0.972 | 102.46 [-721.48, 1,249.54] p=0.898 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket | -120.00 | 52 | -8.62 [-63.83, 56.28] p=0.771 | -3.23 [-36.86, 34.18] p=0.904 | 66.22 [-439.02, 788.68] p=0.926 | frequency mixed with timing vs M1 (52 vs 12 buys) |
| B2 | basket_btceth | -54.27 | 52 | -12.60 [-71.34, 46.03] p=0.668 | -5.34 [-34.58, 23.99] p=0.705 | 48.10 [-371.82, 601.48] p=0.903 | frequency mixed with timing vs M1 (52 vs 12 buys) |

**results.md › Window pre2022_unseen (2017-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 7,623.51 | 262 | -301.60 [-831.87, 252.57] p=0.249 | -255.45 [-700.49, 184.01] p=0.270 | -39,037.58 [-104,529.70, 20,455.34] p=0.256 | frequency mixed with timing vs M1 (262 vs 60 buys) |
| B2 | ETH | 25,671.69 | 262 | -3,477.58 [-8,152.10, 1,456.33] p=0.143 | -1,672.65 [-3,995.24, 489.66] p=0.149 | -404,828.78 [-978,129.37, 152,060.53] p=0.149 | frequency mixed with timing vs M1 (262 vs 60 buys) |
| B2 | SOL | 1,350.53 | 28 | -16.55 [-122.34, 91.77] p=0.791 | 57.60 [-11.82, 134.05] p=0.220 | -1,838.17 [-4,686.03, 755.78] p=0.285 | frequency mixed with timing vs M1 (28 vs 6 buys) |
| B2 | basket | 510.38 | 28 | -3.07 [-77.14, 70.21] p=0.972 | 33.95 [0.79, 69.93] p=0.111 | -787.48 [-2,036.75, 392.86] p=0.347 | frequency mixed with timing vs M1 (28 vs 6 buys) |
| B2 | basket_btceth | 16,647.60 | 262 | -1,889.59 [-4,395.49, 432.59] p=0.151 | -964.05 [-2,161.35, 250.09] p=0.170 | -221,933.18 [-537,486.46, 94,350.00] p=0.152 | frequency mixed with timing vs M1 (262 vs 60 buys) |

**results.md › Window block_A (2017-01-01 00:00 MST .. 2024-01-01 10:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | 5,073.07 | 366 | -118.60 [-371.19, 156.47] p=0.374 | -123.54 [-366.08, 132.65] p=0.367 | -37,291.73 [-116,156.22, 44,350.05] p=0.358 | frequency mixed with timing vs M1 (366 vs 85 buys) |
| B2 | ETH | 11,258.33 | 366 | -1,364.49 [-5,173.59, 2,213.95] p=0.479 | -645.56 [-2,282.45, 1,151.42] p=0.464 | -256,386.72 [-1,000,429.46, 370,749.00] p=0.491 | frequency mixed with timing vs M1 (366 vs 85 buys) |
| B2 | SOL | 2,228.80 | 133 | 23.42 [-37.31, 84.11] p=0.462 | 13.79 [-56.40, 81.57] p=0.688 | 637.55 [-5,583.21, 6,732.35] p=0.841 | frequency mixed with timing vs M1 (133 vs 31 buys) |
| B2 | basket | 952.51 | 133 | 17.00 [-11.82, 49.11] p=0.308 | 4.70 [-31.42, 39.96] p=0.787 | 413.14 [-2,405.54, 3,164.22] p=0.801 | frequency mixed with timing vs M1 (133 vs 31 buys) |
| B2 | basket_btceth | 8,165.70 | 366 | -741.55 [-2,815.92, 1,217.60] p=0.470 | -384.55 [-1,411.92, 662.37] p=0.454 | -146,839.22 [-560,812.98, 226,390.52] p=0.426 | frequency mixed with timing vs M1 (366 vs 85 buys) |

**results.md › Window block_B (2024-01-01 10:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B2 | BTC | -332.04 | 152 | -0.32 [-30.92, 30.41] p=0.986 | 1.21 [-15.83, 19.02] p=0.901 | -513.65 [-2,474.36, 1,625.22] p=0.641 | frequency mixed with timing vs M1 (152 vs 35 buys) |
| B2 | ETH | -410.55 | 152 | -4.55 [-38.95, 30.61] p=0.815 | -0.51 [-21.31, 19.79] p=0.962 | -71.86 [-2,052.49, 1,866.49] p=0.940 | frequency mixed with timing vs M1 (152 vs 35 buys) |
| B2 | SOL | -465.71 | 152 | -1.93 [-57.12, 46.93] p=0.949 | -1.04 [-32.70, 28.23] p=0.967 | -89.38 [-2,666.33, 2,741.32] p=0.957 | frequency mixed with timing vs M1 (152 vs 35 buys) |
| B2 | basket | -402.77 | 152 | -2.27 [-38.69, 36.75] p=0.916 | -0.11 [-21.83, 19.97] p=0.995 | -224.96 [-2,304.59, 1,836.84] p=0.847 | frequency mixed with timing vs M1 (152 vs 35 buys) |
| B2 | basket_btceth | -371.30 | 152 | -2.44 [-35.20, 30.66] p=0.896 | 0.35 [-17.76, 17.42] p=0.957 | -292.75 [-2,016.70, 1,515.30] p=0.756 | frequency mixed with timing vs M1 (152 vs 35 buys) |

**results.md › HOLDOUT block B (2024-01-01 17:00 UTC onward; CONTAMINATED) — Holm-adjusted p (family of 15 per column)**

| test | net | random median | p vs K-matched random | Holm | Holm Δ vs M1 | Holm Δ vs M2 | Holm Δ vs C3 (lump-sum B&H) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B2_BTC | -332.04 | -334.34 | 0.1718 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_basket_btceth | -371.30 | -372.47 | 0.3137 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_basket | -402.77 | -403.59 | 0.3746 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_ETH | -410.55 | -410.52 | 0.5045 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_SOL | -465.71 | -465.62 | 0.5125 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

**results.md › pre2022_unseen (2017-01-01..2022-01-01; least contaminated) — Holm-adjusted p (family of 15 per column)**

| test | net | random median | p vs K-matched random | Holm | Holm Δ vs M1 | Holm Δ vs M2 | Holm Δ vs C3 (lump-sum B&H) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B2_ETH | 25,671.69 | 24,712.51 | 0.0010 | 0.0150 | 1.0000 | 1.0000 | 1.0000 |
| B2_basket_btceth | 16,647.60 | 16,095.36 | 0.0080 | 0.1119 | 1.0000 | 1.0000 | 1.0000 |
| B2_BTC | 7,623.51 | 7,489.22 | 0.0110 | 0.1429 | 1.0000 | 1.0000 | 1.0000 |
| B2_SOL | 1,350.53 | 1,295.49 | 0.1908 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B2_basket | 510.38 | 488.60 | 0.1988 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |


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
| B2, BTC | $627.10 / $573.76 / $1,067.30 / $5,114.46 | $613.76 / $560.85 / $1,050.31 / $5,063.98 | $626.78 / $573.44 / $1,066.89 / $5,113.25 | $614.21 / $561.30 / $1,050.89 / $5,065.71 | $612.60 / $559.74 / $1,048.84 / $5,059.62 | $610.99 / $558.18 / $1,046.79 / $5,053.52 | $607.77 / $555.07 / $1,042.69 / $5,041.33 | $621.46 / $568.30 / $1,060.12 / $5,093.13 | $620.66 / $567.53 / $1,059.09 / $5,090.09 | $619.05 / $565.97 / $1,057.04 / $5,083.99 |
| B2, ETH | $657.11 / $565.38 / $657.66 / $6,640.19 | $643.77 / $552.78 / $644.31 / $6,578.21 | $656.79 / $565.07 / $657.33 / $6,638.66 | $643.99 / $552.98 / $644.53 / $6,579.20 | $642.34 / $551.44 / $642.88 / $6,571.57 | $640.70 / $549.89 / $641.24 / $6,563.95 | $637.42 / $546.79 / $637.96 / $6,548.70 | $651.37 / $559.96 / $651.91 / $6,613.50 | $650.55 / $559.18 / $651.09 / $6,609.69 | $648.91 / $557.63 / $649.45 / $6,602.07 |
| B2, SOL | $673.97 / $493.01 / $1,153.45 / $1,126.10 | $660.46 / $480.98 / $1,136.04 / $1,108.91 | $673.64 / $492.72 / $1,153.03 / $1,125.68 | $660.71 / $481.20 / $1,136.36 / $1,109.22 | $659.05 / $479.72 / $1,134.22 / $1,107.11 | $657.39 / $478.25 / $1,132.08 / $1,105.00 | $654.07 / $475.29 / $1,127.81 / $1,100.78 | $668.17 / $487.85 / $1,145.97 / $1,118.72 | $667.34 / $487.11 / $1,144.91 / $1,117.66 | $665.68 / $485.63 / $1,142.77 / $1,115.55 |
| B2, basket | $652.73 / $544.05 / $959.47 / $942.38 | $639.33 / $531.54 / $943.55 / $926.60 | $652.40 / $543.74 / $959.08 / $941.99 | $639.64 / $531.83 / $943.92 / $926.97 | $638.00 / $530.30 / $941.98 / $925.04 | $636.36 / $528.77 / $940.04 / $923.12 | $633.09 / $525.72 / $936.15 / $919.26 | $647.00 / $538.70 / $952.67 / $935.64 | $646.18 / $537.94 / $951.70 / $934.67 | $644.54 / $536.41 / $949.75 / $932.75 |
| B2, basket_btceth | $642.11 / $569.57 / $862.48 / $5,877.33 | $628.77 / $556.82 / $847.31 / $5,821.10 | $641.78 / $569.26 / $862.11 / $5,875.95 | $629.10 / $557.14 / $847.71 / $5,822.45 | $627.47 / $555.59 / $845.86 / $5,815.59 | $625.85 / $554.03 / $844.02 / $5,808.73 | $622.60 / $550.93 / $840.32 / $5,795.02 | $636.42 / $564.13 / $856.02 / $5,853.32 | $635.60 / $563.35 / $855.09 / $5,849.89 | $633.98 / $561.80 / $853.25 / $5,843.03 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| BTC | rule | $613.76 | $560.85 | $1,050.31 | $5,063.98 |
| BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| ETH | rule | $643.77 | $552.78 | $644.31 | $6,578.21 |
| ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| BTC+ETH | rule | $628.77 | $556.82 | $847.31 | $5,821.10 |
| BTC+ETH | B&H BTC+ETH | $481.49 | $499.64 | $638.52 | $134,879.65 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0006.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`). Method: each day's change in the ten-year B2 program's account value is assigned the coin's label for that day (same method as `findings/market-regimes/code/analyze.py`, DCA section).

Source: `backtests/lookback-2026/ten-year/dca/outputs/B2_<COIN>_ten_year_pf_daily.csv` (locked ten-year study output, 2017-01-01 to its end date; read only).

| coin | regime | days | USD change on the $1,000 program (after Kraken cost) | mean daily change |
|---|---|---:|---:|---:|
| BTC | Rising | 1626 | $14,625.85 | +0.250% |
| BTC | Sideways | 1104 | -$1,586.47 | +0.036% |
| BTC | Falling | 894 | -$8,061.50 | -0.185% |
| BTC | Unlabeled | 1 | -$627.34 | -10.494% |
| ETH | Rising | 1676 | $25,066.02 | +0.312% |
| ETH | Sideways | 807 | -$7,610.87 | +0.053% |
| ETH | Falling | 1141 | -$12,255.85 | -0.149% |
| ETH | Unlabeled | 1 | -$204.64 | -3.301% |
| SOL | Rising | 714 | $3,337.56 | +0.282% |
| SOL | Sideways | 475 | -$213.82 | +0.025% |
| SOL | Falling | 716 | -$2,999.85 | -0.170% |
| SOL | Unlabeled | 92 | $115.14 | +0.124% |

Before fees: not measured. Only the after-cost (Kraken-primary) daily equity files were kept for this schedule; the regime REPORT notes that fees barely move recurring-buy results. Basket rows: not measured (no single-coin label rule for the basket).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` | spec file |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); spec file |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1233-DCA-PRIORS.md` | mentions 3 line(s): L7, L15, L19; e.g. “These are PRIORS, reported separately from the 24 grid picks that are selected on the first 70% of the five-ye” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md` | mentions 4 line(s): L2, L7, L16, L19; e.g. “Written 2026-12-04 12:37 MST (America/Denver), AFTER Amendment 1 (B1, B1u, B2, C0; sha logged) and BEFORE any ” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md` | mentions 5 line(s): L9, L15, L17, L29, L32; e.g. “- B1, B1u, B2 (Researcher priors, no selection)” |
| 2026-12-04 | Study file | `backtests/lookback-2026/dca/NOTE-2026-12-04-C3-LABEL.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/dca/PLAN-2026-12-04-1232-DCA.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` | mentions 3 line(s): L17, L35, L37; e.g. “- Named priors: B1, B1u, B2 (Researcher note sha fee9d6b8…0865). Reference: C0 (every other Wednesday 13:00 UT” |
| 2026-12-04 | Research note | `raw/research/2026-12-04-dca-timing-popularity.md` | mentions 1 line(s): L150; e.g. “### B2 — two buys per 14-day cycle, Monday UTC midnight + Friday early-Denver” |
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
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/dca/results.md` | listed in the catalog (results_path); mentions 80 line(s): L119, L120, L121, L122, L123, L145 (+74 more); e.g. “/ B2 / BTC / 4,350.55 / 518 / -112.74 [-445.14, 240.44] p=0.518 / -108.23 [-433.39, 194.19] p=0.512 / -46,741.” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.log` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_ETH.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/dca/charts/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/dca/results.md` | listed in the catalog (results_path); mentions 44 line(s): L8, L9, L88, L89, L90, L91 (+38 more); e.g. “- Every other schedule (B1, B1u, B2, the 24 grid picks selected on block A only, and C0 / the random-day refer” |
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
| 2026-12-06 15:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L323` | cb5 HARNESS CONTROLS RUN (v2 file set, synthetic data only, seeds 1..200, B2 1000, B4 200): random-sign grid 1 of 200 passed all four gates (0.5 percent, Wilson 95 interv (sha 9acfa037383a) |
| 2026-12-06 17:25 | PREREG-LOG row | `backtests/PREREG-LOG.md#L376` | cb23 NOTE 3 to CB23-COMMON and the six rule files: Overseer 3 conditions C-o1 to C-o5 (2.5 y what-if window Jun 6 2024; Binance.US full descriptive venue row; hx_event co (sha b05cd4eb5cdc) |
| 2026-12-06 17:28 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L380` | cb5 PREREG CONDITIONS FILE (dated conditions to HX-COMMON 233eae65f750, EMA-DONCHIAN 6a56be513db1, TSMOM 0989f985c96f, NOTE harness-v2 fcc59a829d28, NOTE 2 51513e06d8f5;  (sha 383794ef22ce) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 10 line(s): L43, L54, L65, L76, L87, L183 (+4 more); e.g. “/ B2: two buys every two weeks (Mon 00:00 UTC + Fri 01:00 Denver) / Bitcoin / $613.76 / $501.81 / $560.85 / $6” |
| 2026-12-06 17:32 | PREREG-LOG row | `backtests/PREREG-LOG.md#L387` | what-if 1-2.5-5-10 backfill HASH LIST, REPORT-ONLY, NOT a key (text fixes after O3 review 1caaadb2; B0 folder-name note; B2 NOT EXECUTABLE BY the Owner on M-0011 M-0013 M-0015  (sha 3682e7e3f4d8) |
| 2026-12-06 17:52 | PREREG-LOG row | `backtests/PREREG-LOG.md#L390` | cb23 NOTE 6 to CB23-COMMON: implementation notes for the event extension and the primaries driver (hx_event placed in the study code folder, B2 = B4 = 2000 with Holm m =  (sha c49dcbafcc1a) |
| 2026-12-06 17:58 | PREREG-LOG row | `backtests/PREREG-LOG.md#L391` | cb23 extension controls: planted AR(1) drift strength frozen at s_mu 0.018 (calibrated on synthetic seeds 100001 to 100020, ladder 0.006 0.008 0.011 0.014 0.018, bar 18 o (sha cf348db100f0) |
| 2026-12-06 18:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L393` | cb5 v3 SYNTHETIC CONTROLS RESULT (no real price read; rule cost BTC 1.656828 percent round trip, B2 = B4 = 2000, Holm m = 15 pass condition, seeds 1..200; R3 0 of 200, R3 (sha e8fb74de2e05) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L670; e.g. “Appended because this file is add-only. No new web pages were fetched for this pass, so it adds no new links: ” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 20 line(s): L70, L215, L227, L266, L392, L432 (+14 more); e.g. “Popular and random buy days finished in the same neighborhood as the monthly plans (for Bitcoin: B2 made $4,35” |

Trail size: 62 items. FINDINGS.md conclusion IDs mentioning this method: C-13, C-18, C-22.

By type: Amendment / addendum ×5; Chart ×19; FINDINGS.md section ×1; Idea / reference note ×2; PREREG / plan ×2; PREREG-LOG row ×9; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×4; Research note ×1; Results ×4; SOURCES.md line ×1; Study file ×9; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
