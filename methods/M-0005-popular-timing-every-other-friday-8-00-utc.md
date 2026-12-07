# M-0005 Popular timing, every other Friday 8:00 UTC

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This is the same every-other-Friday recurring buy as the 1 AM Mountain Time plan, just timed at 8:00 UTC (2 AM Mountain Time). The idea is to check whether a one-hour timezone shift changes the result. In our ten-year test it almost matched its twin: after fees, Bitcoin was about $4,287 ahead and Ethereum about $4,732 ahead. The later check period also lost a few hundred dollars. The hour shift has not made a noticeable difference.

| Field | Detail |
|---|---|
| Also known as | B1u; B1 UTC twin (2 AM MST) |
| What it is | UTC twin of B1: every other Friday at 8:00 UTC (2 AM MST). |
| Where the idea came from | Timezone twin of B1, in the result files though not a separate FINDINGS scoreboard row. |
| Suggested by | Team lookback |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** This has almost matched B1. Ten-year nets: BTC +$4,286.59; ETH +$4,731.62; BTC+ETH +$4,509.10. Holdout nets: BTC −$330.44; ETH −$412.56; BTC+ETH −$371.50.
- **On disk now (backtests/lookback-2026/ten-year/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/dca/results.md; backtests/lookback-2026/ten-year/dca/results.json; also five-year and 2026 windows in backtests/lookback-2026/dca/results.md; backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md
- **Charts:** findings/recurring-buys/charts/

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/dca/results.md</summary>

**results.md › Window ten_year (2017-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 4,286.59 | 259 | -176.70 [-677.27, 398.70] p=0.510 | -172.19 [-690.83, 372.36] p=0.540 | -46,805.08 [-183,880.77, 97,529.61] p=0.530 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B1u | ETH | 4,731.62 | 259 | -927.54 [-6,518.47, 4,199.36] p=0.736 | -574.21 [-4,086.41, 2,862.40] p=0.764 | -174,838.17 [-1,228,989.14, 723,490.73] p=0.746 | frequency mixed with timing vs M1 (259 vs 120 buys) |
| B1u | SOL | 247.31 | 143 | 8.55 [-77.29, 93.35] p=0.845 | 12.24 [-88.17, 113.80] p=0.827 | -395.32 [-8,013.79, 6,971.41] p=0.902 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| B1u | basket | 35.30 | 143 | 6.37 [-39.80, 51.86] p=0.788 | 6.22 [-41.95, 51.15] p=0.798 | -157.88 [-3,661.92, 3,306.90] p=0.946 | frequency mixed with timing vs M1 (143 vs 66 buys) |
| B1u | basket_btceth | 4,509.10 | 259 | -552.12 [-3,608.07, 2,603.79] p=0.722 | -373.20 [-2,255.84, 1,485.25] p=0.714 | -110,821.63 [-677,257.40, 450,853.91] p=0.716 | frequency mixed with timing vs M1 (259 vs 120 buys) |

**results.md › Window y2022_2027 (2022-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 178.59 | 128 | 6.81 [-27.31, 40.73] p=0.696 | 1.08 [-10.71, 13.42] p=0.855 | 103.72 [-670.24, 950.94] p=0.831 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1u | ETH | -298.75 | 128 | -0.52 [-25.72, 25.96] p=0.955 | -2.49 [-16.65, 10.90] p=0.717 | 289.53 [-654.62, 1,452.38] p=0.616 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1u | SOL | 278.18 | 128 | 8.37 [-72.70, 81.95] p=0.837 | 9.25 [-66.79, 84.38] p=0.834 | 892.34 [-3,644.94, 5,169.22] p=0.658 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1u | basket | 52.68 | 128 | 4.89 [-38.77, 47.28] p=0.838 | 2.61 [-26.41, 32.84] p=0.862 | 428.53 [-1,070.11, 2,085.81] p=0.612 | frequency mixed with timing vs M1 (128 vs 60 buys) |
| B1u | basket_btceth | -60.08 | 128 | 3.14 [-23.91, 30.12] p=0.830 | -0.70 [-13.05, 11.17] p=0.907 | 196.63 [-626.15, 1,180.87] p=0.696 | frequency mixed with timing vs M1 (128 vs 60 buys) |

**results.md › Window y2026 (2026-01-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | -302.66 | 24 | -5.95 [-44.55, 30.32] p=0.741 | -3.03 [-26.29, 17.28] p=0.840 | 120.14 [-196.15, 494.65] p=0.528 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1u | ETH | -289.19 | 24 | -5.89 [-55.37, 47.41] p=0.813 | -6.04 [-39.96, 22.93] p=0.763 | 196.64 [-200.20, 683.06] p=0.470 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1u | SOL | -248.52 | 24 | 5.26 [-62.49, 66.92] p=0.897 | -3.56 [-51.29, 40.12] p=0.880 | 217.90 [-130.05, 626.65] p=0.379 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1u | basket | -280.12 | 24 | -2.20 [-48.49, 50.87] p=0.950 | -4.21 [-37.59, 27.25] p=0.820 | 178.22 [-176.13, 528.89] p=0.453 | frequency mixed with timing vs M1 (24 vs 12 buys) |
| B1u | basket_btceth | -295.92 | 24 | -5.92 [-45.67, 37.62] p=0.791 | -4.54 [-34.51, 21.17] p=0.774 | 158.39 [-215.66, 540.06] p=0.460 | frequency mixed with timing vs M1 (24 vs 12 buys) |

**results.md › Window dec2025_onward (2025-12-01 00:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | -313.16 | 26 | -7.24 [-38.78, 25.76] p=0.687 | -3.35 [-24.75, 16.83] p=0.783 | 101.21 [-200.73, 429.09] p=0.581 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1u | ETH | -305.44 | 26 | -8.39 [-51.03, 35.11] p=0.708 | -5.99 [-34.10, 20.11] p=0.700 | 153.76 [-251.19, 608.62] p=0.503 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1u | SOL | -267.44 | 26 | 3.58 [-54.73, 66.88] p=0.913 | -3.07 [-42.57, 33.89] p=0.901 | 207.57 [-122.81, 588.52] p=0.318 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1u | basket | -295.34 | 26 | -4.02 [-48.94, 40.62] p=0.889 | -4.14 [-32.90, 23.37] p=0.804 | 154.18 [-173.95, 546.81] p=0.438 | frequency mixed with timing vs M1 (26 vs 13 buys) |
| B1u | basket_btceth | -309.30 | 26 | -7.82 [-45.67, 29.95] p=0.677 | -4.67 [-28.64, 17.87] p=0.736 | 127.49 [-235.06, 520.04] p=0.538 | frequency mixed with timing vs M1 (26 vs 13 buys) |

**results.md › Window y2017 (2017-01-01 00:00 MST .. 2018-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 5,689.37 | 26 | -530.50 [-985.48, -163.57] p=0.032 | -448.59 [-780.09, -163.80] p=0.011 | -7,309.55 [-12,615.93, -2,654.18] p=0.014 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 14,736.57 | 26 | -4,771.48 [-10,141.96, -435.80] p=0.068 | -2,887.48 [-5,871.15, -389.80] p=0.075 | -72,400.32 [-155,852.16, -8,103.11] p=0.088 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket_btceth | 10,212.97 | 26 | -2,650.99 [-5,358.10, -214.44] p=0.073 | -1,668.04 [-3,421.48, -179.84] p=0.060 | -39,854.94 [-78,202.75, -5,173.13] p=0.062 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2018 (2018-01-01 00:00 MST .. 2019-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | -473.49 | 26 | 26.34 [-11.15, 57.79] p=0.194 | 3.24 [-31.25, 31.46] p=0.854 | 263.38 [-326.18, 1,000.53] p=0.513 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | -567.06 | 26 | 42.96 [-72.43, 146.02] p=0.466 | 10.30 [-23.65, 48.16] p=0.629 | 260.03 [-1,198.23, 1,745.89] p=0.746 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket_btceth | -520.28 | 26 | 34.65 [-36.61, 101.20] p=0.380 | 6.77 [-24.41, 38.04] p=0.693 | 261.70 [-525.14, 1,129.13] p=0.618 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2019 (2019-01-01 00:00 MST .. 2020-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 162.56 | 26 | -40.55 [-150.53, 50.39] p=0.482 | -6.24 [-36.33, 21.92] p=0.674 | -756.28 [-2,292.13, 717.52] p=0.393 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | -221.60 | 26 | -2.65 [-105.29, 96.05] p=0.960 | 9.51 [-10.08, 28.31] p=0.398 | -181.90 [-1,613.88, 1,076.89] p=0.815 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket_btceth | -29.52 | 26 | -21.60 [-125.63, 59.73] p=0.721 | 1.63 [-20.29, 24.10] p=0.888 | -469.09 [-1,959.06, 781.59] p=0.553 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2020 (2020-01-01 00:00 MST .. 2021-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 1,940.78 | 26 | -20.95 [-78.87, 47.61] p=0.555 | -39.30 [-85.40, -2.85] p=0.084 | -1,052.05 [-2,165.94, 215.66] p=0.127 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 2,011.10 | 26 | -59.40 [-164.67, 75.55] p=0.381 | -21.42 [-55.59, 19.25] p=0.308 | -2,597.43 [-5,033.94, 81.17] p=0.104 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket | not measured | not measured | not measured | not measured | not measured | not measured |
| B1u | basket_btceth | 1,975.94 | 26 | -40.18 [-119.98, 52.22] p=0.428 | -30.36 [-66.19, 7.59] p=0.150 | -1,824.74 [-3,560.46, -79.62] p=0.087 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2021 (2021-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 38.85 | 27 | -32.93 [-155.71, 95.95] p=0.643 | 18.55 [-18.81, 50.95] p=0.346 | -541.68 [-2,060.48, 1,221.12] p=0.568 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B1u | ETH | 646.60 | 27 | -167.36 [-422.48, 119.84] p=0.259 | 6.24 [-34.44, 45.78] p=0.798 | -3,279.38 [-7,619.00, 1,013.60] p=0.216 | frequency mixed with timing vs M1 (27 vs 12 buys) |
| B1u | SOL | 1,336.97 | 15 | -30.12 [-170.60, 121.19] p=0.717 | 44.03 [-28.05, 143.07] p=0.564 | -1,851.73 [-4,589.85, 801.55] p=0.267 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1u | basket | 507.25 | 15 | -6.20 [-117.63, 101.57] p=0.944 | 30.82 [-15.50, 84.94] p=0.300 | -790.61 [-2,106.97, 456.42] p=0.304 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1u | basket_btceth | 342.73 | 27 | -100.15 [-289.38, 79.83] p=0.327 | 12.40 [-24.85, 43.23] p=0.506 | -1,910.53 [-4,403.57, 802.17] p=0.208 | frequency mixed with timing vs M1 (27 vs 12 buys) |

**results.md › Window y2022 (2022-01-01 00:00 MST .. 2023-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | -351.81 | 26 | 32.83 [-5.91, 73.60] p=0.152 | 11.90 [-22.33, 40.68] p=0.487 | 302.10 [-176.62, 855.44] p=0.318 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | -328.75 | 26 | 34.19 [-19.43, 92.30] p=0.233 | 7.69 [-47.47, 58.78] p=0.811 | 354.67 [-211.67, 1,022.37] p=0.316 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | -731.58 | 26 | 38.72 [-16.87, 103.48] p=0.273 | 14.70 [-44.08, 73.08] p=0.637 | 212.62 [-625.56, 1,205.12] p=0.699 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket | -470.71 | 26 | 35.24 [-15.53, 85.00] p=0.197 | 11.43 [-34.36, 58.98] p=0.640 | 289.79 [-256.17, 1,048.83] p=0.480 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket_btceth | -340.28 | 26 | 33.51 [-10.44, 84.67] p=0.187 | 9.80 [-32.86, 49.14] p=0.679 | 328.38 [-173.69, 952.06] p=0.301 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2023 (2023-01-01 00:00 MST .. 2024-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 512.92 | 26 | -55.80 [-100.18, -5.48] p=0.052 | -29.87 [-59.69, 2.37] p=0.112 | -1,009.74 [-1,966.60, -127.80] p=0.068 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 267.06 | 26 | -43.96 [-88.83, 1.26] p=0.106 | -22.95 [-48.83, 3.30] p=0.128 | -613.31 [-1,310.71, -57.31] p=0.068 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | 3,369.16 | 26 | -388.20 [-804.56, -45.58] p=0.095 | -95.15 [-216.29, 1.99] p=0.132 | -5,927.89 [-12,114.21, -873.73] p=0.087 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket | 1,383.05 | 26 | -162.65 [-331.58, -29.27] p=0.086 | -49.32 [-98.75, 0.45] p=0.092 | -2,516.98 [-4,684.32, -591.97] p=0.058 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket_btceth | 389.99 | 26 | -49.88 [-91.02, -7.63] p=0.076 | -26.41 [-52.74, 2.89] p=0.101 | -811.52 [-1,636.00, -108.03] p=0.058 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2024 (2024-01-01 00:00 MST .. 2025-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 472.09 | 26 | -49.84 [-120.27, 7.31] p=0.202 | -16.62 [-44.18, 8.06] p=0.296 | -698.00 [-1,710.08, 238.88] p=0.214 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 110.73 | 26 | -15.61 [-90.91, 53.10] p=0.686 | -3.51 [-40.94, 31.10] p=0.881 | -329.14 [-1,567.92, 758.93] p=0.620 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | 264.86 | 26 | -42.36 [-163.64, 70.90] p=0.536 | -25.18 [-88.07, 26.53] p=0.442 | -560.70 [-2,137.56, 1,275.72] p=0.565 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket | 282.56 | 26 | -35.94 [-120.96, 45.34] p=0.425 | -15.10 [-55.17, 21.36] p=0.499 | -529.28 [-1,777.81, 716.70] p=0.445 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket_btceth | 291.41 | 26 | -32.73 [-106.61, 34.71] p=0.412 | -10.06 [-43.29, 20.80] p=0.557 | -513.57 [-1,657.64, 411.58] p=0.403 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window y2025 (2025-01-01 00:00 MST .. 2026-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | -138.50 | 26 | -6.87 [-43.49, 35.46] p=0.785 | -0.66 [-21.66, 23.52] p=0.944 | -58.38 [-486.65, 453.10] p=0.821 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | ETH | 41.99 | 26 | -6.29 [-74.77, 64.49] p=0.885 | 2.00 [-32.98, 34.32] p=0.907 | 166.60 [-347.30, 832.85] p=0.724 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | SOL | -250.88 | 26 | -0.10 [-63.21, 70.87] p=0.999 | 1.58 [-39.11, 43.53] p=0.945 | 103.04 [-713.19, 1,146.19] p=0.879 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket | -115.80 | 26 | -4.42 [-62.18, 56.73] p=0.893 | 0.97 [-30.21, 31.20] p=0.951 | 70.42 [-440.32, 749.23] p=0.922 | frequency mixed with timing vs M1 (26 vs 12 buys) |
| B1u | basket_btceth | -48.26 | 26 | -6.58 [-58.09, 51.08] p=0.845 | 0.67 [-24.93, 28.66] p=0.966 | 54.11 [-368.35, 557.91] p=0.901 | frequency mixed with timing vs M1 (26 vs 12 buys) |

**results.md › Window pre2022_unseen (2017-01-01 00:00 MST .. 2022-01-01 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 7,507.25 | 131 | -417.86 [-1,160.04, 328.67] p=0.277 | -371.72 [-1,017.50, 304.30] p=0.252 | -39,153.84 [-106,698.92, 25,257.00] p=0.235 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B1u | ETH | 24,425.59 | 131 | -4,723.68 [-11,185.41, 1,484.40] p=0.168 | -2,918.75 [-6,816.08, 746.75] p=0.160 | -406,074.88 [-947,655.59, 138,903.58] p=0.163 | frequency mixed with timing vs M1 (131 vs 60 buys) |
| B1u | SOL | 1,336.97 | 15 | -30.12 [-168.85, 112.60] p=0.709 | 44.03 [-29.07, 147.59] p=0.561 | -1,851.73 [-4,446.11, 781.05] p=0.284 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1u | basket | 507.25 | 15 | -6.20 [-120.38, 98.62] p=0.947 | 30.82 [-14.83, 82.10] p=0.291 | -790.61 [-1,978.94, 556.12] p=0.302 | frequency mixed with timing vs M1 (15 vs 6 buys) |
| B1u | basket_btceth | 15,966.42 | 131 | -2,570.77 [-6,215.09, 755.06] p=0.152 | -1,645.23 [-3,984.25, 500.39] p=0.146 | -222,614.36 [-539,906.06, 63,162.19] p=0.154 | frequency mixed with timing vs M1 (131 vs 60 buys) |

**results.md › Window block_A (2017-01-01 00:00 MST .. 2024-01-01 10:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | 4,998.02 | 183 | -193.65 [-616.68, 250.20] p=0.362 | -198.59 [-617.60, 229.88] p=0.379 | -37,366.78 [-116,766.58, 39,258.15] p=0.384 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B1u | ETH | 10,704.22 | 183 | -1,918.61 [-7,270.19, 3,341.35] p=0.483 | -1,199.68 [-4,571.06, 2,175.59] p=0.494 | -256,940.83 [-943,436.41, 439,090.41] p=0.509 | frequency mixed with timing vs M1 (183 vs 85 buys) |
| B1u | SOL | 2,240.77 | 67 | 35.39 [-51.46, 130.28] p=0.494 | 25.77 [-72.02, 133.49] p=0.640 | 649.53 [-5,959.22, 6,416.45] p=0.864 | frequency mixed with timing vs M1 (67 vs 31 buys) |
| B1u | basket | 958.87 | 67 | 23.36 [-18.74, 71.75] p=0.310 | 11.07 [-35.56, 58.07] p=0.665 | 419.50 [-2,532.10, 3,293.63] p=0.796 | frequency mixed with timing vs M1 (67 vs 31 buys) |
| B1u | basket_btceth | 7,851.12 | 183 | -1,056.13 [-3,873.97, 1,860.95] p=0.431 | -699.14 [-2,698.93, 1,088.68] p=0.456 | -147,153.81 [-555,167.80, 217,768.78] p=0.468 | frequency mixed with timing vs M1 (183 vs 85 buys) |

**results.md › Window block_B (2024-01-01 10:00 MST .. 2026-12-04 00:00 MST) — deltas, pf**

| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs C3 (lump-sum B&H) [CI] p | frequency vs M1 |
|---|---|---:|---:|---|---|---|---|
| B1u | BTC | -330.44 | 76 | 1.29 [-37.77, 40.73] p=0.962 | 2.82 [-21.75, 28.68] p=0.820 | -512.04 [-2,756.08, 1,424.08] p=0.602 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1u | ETH | -412.56 | 76 | -6.56 [-45.47, 34.89] p=0.738 | -2.52 [-27.30, 23.76] p=0.830 | -73.87 [-2,100.87, 1,702.57] p=0.940 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1u | SOL | -469.60 | 76 | -5.82 [-59.23, 45.86] p=0.817 | -4.93 [-34.69, 22.99] p=0.753 | -93.27 [-2,772.91, 2,749.45] p=0.956 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1u | basket | -404.20 | 76 | -3.70 [-43.94, 39.32] p=0.854 | -1.54 [-27.52, 19.42] p=0.906 | -226.39 [-2,387.91, 1,827.52] p=0.840 | frequency mixed with timing vs M1 (76 vs 35 buys) |
| B1u | basket_btceth | -371.50 | 76 | -2.64 [-38.88, 37.50] p=0.896 | 0.15 [-23.63, 22.86] p=0.992 | -292.95 [-2,301.69, 1,498.26] p=0.773 | frequency mixed with timing vs M1 (76 vs 35 buys) |

**results.md › HOLDOUT block B (2024-01-01 17:00 UTC onward; CONTAMINATED) — Holm-adjusted p (family of 15 per column)**

| test | net | random median | p vs K-matched random | Holm | Holm Δ vs M1 | Holm Δ vs M2 | Holm Δ vs C3 (lump-sum B&H) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B1u_BTC | -330.44 | -334.37 | 0.1249 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_basket_btceth | -371.50 | -372.63 | 0.3756 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_basket | -404.20 | -403.65 | 0.5584 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_ETH | -412.56 | -410.49 | 0.7123 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_SOL | -469.60 | -465.77 | 0.8342 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

**results.md › pre2022_unseen (2017-01-01..2022-01-01; least contaminated) — Holm-adjusted p (family of 15 per column)**

| test | net | random median | p vs K-matched random | Holm | Holm Δ vs M1 | Holm Δ vs M2 | Holm Δ vs C3 (lump-sum B&H) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B1u_SOL | 1,336.97 | 1,298.03 | 0.3157 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_basket | 507.25 | 488.67 | 0.3187 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_BTC | 7,507.25 | 7,492.62 | 0.4366 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_basket_btceth | 15,966.42 | 16,102.65 | 0.7702 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| B1u_ETH | 24,425.59 | 24,716.92 | 0.7732 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |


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
| B1u, BTC | $627.36 / $580.57 / $1,064.28 / $5,141.16 | $614.01 / $567.62 / $1,047.32 / $5,090.42 | $627.04 / $580.26 / $1,063.87 / $5,139.94 | $614.47 / $568.06 / $1,047.90 / $5,092.16 | $612.86 / $566.50 / $1,045.85 / $5,086.04 | $611.25 / $564.93 / $1,043.80 / $5,079.91 | $608.03 / $561.80 / $1,039.71 / $5,067.66 | $621.72 / $575.10 / $1,057.12 / $5,119.72 | $620.92 / $574.32 / $1,056.09 / $5,116.66 | $619.30 / $572.75 / $1,054.04 / $5,110.54 |
| B1u, ETH | $659.09 / $568.87 / $654.40 / $6,642.42 | $645.73 / $556.25 / $641.08 / $6,580.43 | $658.76 / $568.56 / $654.07 / $6,640.90 | $645.95 / $556.45 / $641.29 / $6,581.41 | $644.30 / $554.90 / $639.65 / $6,573.78 | $642.66 / $553.34 / $638.01 / $6,566.16 | $639.37 / $550.24 / $634.74 / $6,550.91 | $653.34 / $563.44 / $648.66 / $6,615.73 | $652.52 / $562.66 / $647.84 / $6,611.92 | $650.87 / $561.11 / $646.21 / $6,604.29 |
| B1u, SOL | $676.66 / $497.38 / $1,147.68 / $1,134.35 | $663.12 / $485.31 / $1,130.31 / $1,117.08 | $676.32 / $497.09 / $1,147.25 / $1,133.92 | $663.37 / $485.53 / $1,130.63 / $1,117.40 | $661.71 / $484.05 / $1,128.49 / $1,115.28 | $660.05 / $482.57 / $1,126.36 / $1,113.16 | $656.73 / $479.61 / $1,122.10 / $1,108.93 | $670.84 / $492.20 / $1,140.22 / $1,126.93 | $670.01 / $491.46 / $1,139.15 / $1,125.87 | $668.35 / $489.98 / $1,137.02 / $1,123.75 |
| B1u, basket | $654.37 / $548.94 / $955.45 / $946.47 | $640.96 / $536.39 / $939.57 / $930.66 | $654.04 / $548.64 / $955.06 / $946.08 | $641.26 / $536.68 / $939.94 / $931.03 | $639.62 / $535.15 / $938.00 / $929.10 | $637.99 / $533.62 / $936.06 / $927.17 | $634.71 / $530.55 / $932.18 / $923.30 | $648.63 / $543.58 / $948.67 / $939.71 | $647.82 / $542.81 / $947.70 / $938.75 | $646.18 / $541.28 / $945.76 / $936.82 |
| B1u, basket_btceth | $643.22 / $574.72 / $859.34 / $5,891.79 | $629.87 / $561.93 / $844.20 / $5,835.43 | $642.90 / $574.41 / $858.97 / $5,890.42 | $630.21 / $562.25 / $844.60 / $5,836.79 | $628.58 / $560.70 / $842.75 / $5,829.91 | $626.95 / $559.14 / $840.91 / $5,823.04 | $623.70 / $556.02 / $837.22 / $5,809.29 | $637.53 / $569.27 / $852.89 / $5,867.73 | $636.72 / $568.49 / $851.97 / $5,864.29 | $635.09 / $566.93 / $850.12 / $5,857.41 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| BTC | rule | $614.01 | $567.62 | $1,047.32 | $5,090.42 |
| BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| ETH | rule | $645.73 | $556.25 | $641.08 | $6,580.43 |
| ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| BTC+ETH | rule | $629.87 | $561.93 | $844.20 | $5,835.43 |
| BTC+ETH | B&H BTC+ETH | $481.49 | $499.64 | $638.52 | $134,879.65 |

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0005.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels.

Rule: REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`). Method: each day's change in the ten-year B1u program's account value is assigned the coin's label for that day (same method as `findings/market-regimes/code/analyze.py`, DCA section).

Source: `backtests/lookback-2026/ten-year/dca/outputs/B1u_<COIN>_ten_year_pf_daily.csv` (locked ten-year study output, 2017-01-01 to its end date; read only).

| coin | regime | days | USD change on the $1,000 program (after Kraken cost) | mean daily change |
|---|---|---:|---:|---:|
| BTC | Rising | 1626 | $14,425.67 | +0.249% |
| BTC | Sideways | 1104 | -$1,566.50 | +0.036% |
| BTC | Falling | 894 | -$7,952.75 | -0.184% |
| BTC | Unlabeled | 1 | -$619.84 | -10.494% |
| ETH | Rising | 1676 | $23,844.33 | +0.305% |
| ETH | Sideways | 807 | -$7,263.15 | +0.050% |
| ETH | Falling | 1141 | -$11,653.90 | -0.146% |
| ETH | Unlabeled | 1 | -$195.66 | -3.301% |
| SOL | Rising | 714 | $3,367.27 | +0.283% |
| SOL | Sideways | 475 | -$217.68 | +0.025% |
| SOL | Falling | 716 | -$3,026.10 | -0.171% |
| SOL | Unlabeled | 92 | $123.83 | +0.133% |

Before fees: not measured. Only the after-cost (Kraken-primary) daily equity files were kept for this schedule; the regime REPORT notes that fees barely move recurring-buy results. Basket rows: not measured (no single-coin label rule for the basket).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` | spec file |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); spec file |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1233-DCA-PRIORS.md` | mentions 3 line(s): L7, L14, L19; e.g. “These are PRIORS, reported separately from the 24 grid picks that are selected on the first 70% of the five-ye” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md` | mentions 4 line(s): L2, L7, L16, L19; e.g. “Written 2026-12-04 12:37 MST (America/Denver), AFTER Amendment 1 (B1, B1u, B2, C0; sha logged) and BEFORE any ” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md` | mentions 5 line(s): L9, L15, L16, L29, L32; e.g. “- B1, B1u, B2 (Researcher priors, no selection)” |
| 2026-12-04 | Study file | `backtests/lookback-2026/dca/NOTE-2026-12-04-C3-LABEL.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/dca/PLAN-2026-12-04-1232-DCA.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` | mentions 3 line(s): L17, L35, L37; e.g. “- Named priors: B1, B1u, B2 (Researcher note sha fee9d6b8…0865). Reference: C0 (every other Wednesday 13:00 UT” |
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
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/dca/results.md` | listed in the catalog (results_path); mentions 80 line(s): L114, L115, L116, L117, L118, L140 (+74 more); e.g. “/ B1u / BTC / 4,286.59 / 259 / -176.70 [-677.27, 398.70] p=0.510 / -172.19 [-690.83, 372.36] p=0.540 / -46,805” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.log` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_ETH.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/dca/charts/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/dca/results.md` | listed in the catalog (results_path); mentions 44 line(s): L8, L9, L84, L85, L86, L87 (+38 more); e.g. “- Every other schedule (B1, B1u, B2, the 24 grid picks selected on block A only, and C0 / the random-day refer” |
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
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 10 line(s): L42, L53, L64, L75, L86, L178 (+4 more); e.g. “/ B1u: every other Friday, 08:00 UTC / Bitcoin / $614.01 / $501.81 / $567.62 / $634.90 / $1,047.32 / $933.32 /” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 6 line(s): L215, L227, L261, L464, L1259, L1317; e.g. “**Lump-sum versus recurring buys.** If you put $1,000 into Bitcoin all at once on January 1, 2017 and held it,” |

Trail size: 52 items. FINDINGS.md conclusion IDs mentioning this method: C-22.

By type: Amendment / addendum ×5; Chart ×19; FINDINGS.md section ×1; Idea / reference note ×2; PREREG / plan ×2; PREREG-LOG row ×2; PREREG-LOG: amendment ×4; Results ×4; Study file ×9; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
