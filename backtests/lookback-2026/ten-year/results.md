# TEN-YEAR LOOKBACK — hindsight lookback, NOT a gate pass

Status: **INTERIM until data covers to 2027-01-01**. Run 2026-12-04T13:33:27-07:00. Window 2017-01-01 00:00 MST .. 2026-12-04 00:00 MST (latest complete America/Denver day). Fixed 70/30 split: 2024-01-01 10:00 MST = 2024-01-01 17:00 UTC.
Amendment: `ten-year/AMENDMENT-2026-12-04-1332-TEN-YEAR-STRATEGIES-BH.md` sha256 `3ea453ed10188a07d4410f9cc87ba033a11dc0911b19493be309b2f819c10ac7`.

**Disclosure.** S1, S2 and V1-V6 were chosen after seeing 2025-12..2026-12 and were run on 2022-01-01..2026-12-04 (five-year). Block B (2024-01-01 onward) is CONTAMINATED; block A includes seen 2022-2023; pre2022_unseen (2017-2021) is the least-contaminated line. Universe is a 2026 snapshot (heavy survivorship in early years). Kraken spread proxy is the 2026-12-03 snapshot for all years.

Costs: {'pf': 'Kraken taker pass/fail (MAIN)', 'pf2x': '2x hurdle', 'maker': 'maker 0.80% RT + spread proxy: SENSITIVITY ONLY', 'gross': 'no costs'}. Options: NOT MEASURED (Deribit terms; no data pulled). Start $1,000; 0.5% risk from stop, 1x max exposure, 2% daily loss stop, max 5 open.

## Net after fees (pf = Kraken taker, MAIN) — USD

| strategy | ten-year continuous (2017-01-01→) trades / net / end equity | 2022–2027 fresh $1,000 trades / net | 2026 fresh $1,000 trades / net | maker ten-year (sensitivity) | gross ten-year |
|---|---|---|---|---:|---:|
| S1_combined | 1414 / -990.06 / 9.94 | 1288 / -990.06 | 917 / -985.51 | -989.19 | 31,913.85 |
| S2_J1K1_stop2ATR | 768 / -318.47 / 683.43 | 763 / -326.49 | 148 / -139.91 | -116.84 | 161.35 |
| V1_S1_short_only | 1288 / -988.31 / 11.69 | 1221 / -987.09 | 855 / -967.34 | -984.99 | 5,497.36 |
| V2_S1_min_move_3x | 1357 / -936.52 / 63.48 | 1462 / -936.47 | 621 / -695.94 | -936.06 | -288.07 |
| V3_S1_wide_slow | 1911 / -990.02 / 9.98 | 1187 / -990.20 | 958 / -967.43 | -988.05 | 460,498.23 |
| V4_S1_fee_cap_0.1pct | 2242 / -840.20 / 159.80 | 1867 / -840.78 | 1916 / -840.05 | -840.06 | 1,005.29 |
| V5_S2_biweekly | 418 / -147.95 / 848.07 | 415 / -147.88 | 80 / -82.23 | -16.89 | 143.43 |
| V6_S1_short_only_min_move_3x | 1289 / -936.45 / 63.55 | 1378 / -935.99 | 286 / -420.01 | -936.22 | -234.78 |

## Holdout and gate (fresh $1,000 per block, pf; Holm over 8 strategies per block)

| strategy | block | trades | net USD | t | raw p | Holm p | pf2x net | verdict | contamination |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| S1_combined | block_B | 1052 | -988.87 | -22.58 | 1.0000 | 1.0000 | -990.10 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| S1_combined | block_A | 1414 | -990.06 | -18.24 | 1.0000 | 1.0000 | -990.32 | FAIL | includes seen 2022-2023 |
| S1_combined | pre2022_unseen | 1393 | -985.98 | -17.47 | 1.0000 | 1.0000 | -989.14 | FAIL | least-contaminated (2017-2021 not seen before) |
| S2_J1K1_stop2ATR | block_B | 469 | -231.94 | -1.57 | 0.9415 | 1.0000 | -445.50 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| S2_J1K1_stop2ATR | block_A | 296 | -93.90 | -0.72 | 0.7632 | 1.0000 | -264.69 | FAIL | includes seen 2022-2023 |
| S2_J1K1_stop2ATR | pre2022_unseen | 4 | 0.76 | 0.15 | 0.4448 | 1.0000 | -1.13 | FAIL (insufficient sample: n < 100) | least-contaminated (2017-2021 not seen before) |
| V1_S1_short_only | block_B | 1125 | -985.28 | -19.94 | 1.0000 | 1.0000 | -988.11 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| V1_S1_short_only | block_A | 1279 | -986.90 | -18.16 | 1.0000 | 1.0000 | -989.25 | FAIL | includes seen 2022-2023 |
| V1_S1_short_only | pre2022_unseen | 1233 | -977.68 | -16.71 | 1.0000 | 1.0000 | -984.51 | FAIL | least-contaminated (2017-2021 not seen before) |
| V2_S1_min_move_3x | block_B | 1301 | -936.10 | -12.59 | 1.0000 | 1.0000 | -936.65 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| V2_S1_min_move_3x | block_A | 1357 | -936.52 | -12.32 | 1.0000 | 1.0000 | -936.14 | FAIL | includes seen 2022-2023 |
| V2_S1_min_move_3x | pre2022_unseen | 1357 | -936.52 | -12.32 | 1.0000 | 1.0000 | -936.14 | FAIL | least-contaminated (2017-2021 not seen before) |
| V3_S1_wide_slow | block_B | 1188 | -988.02 | -15.04 | 1.0000 | 1.0000 | -990.17 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| V3_S1_wide_slow | block_A | 1909 | -989.59 | -8.00 | 1.0000 | 1.0000 | -990.30 | FAIL | includes seen 2022-2023 |
| V3_S1_wide_slow | pre2022_unseen | 1867 | -981.19 | -7.04 | 1.0000 | 1.0000 | -988.26 | FAIL | least-contaminated (2017-2021 not seen before) |
| V4_S1_fee_cap_0.1pct | block_B | 1876 | -840.13 | -19.29 | 1.0000 | 1.0000 | -841.61 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| V4_S1_fee_cap_0.1pct | block_A | 2242 | -840.20 | -15.17 | 1.0000 | 1.0000 | -840.12 | FAIL | includes seen 2022-2023 |
| V4_S1_fee_cap_0.1pct | pre2022_unseen | 2242 | -840.20 | -15.17 | 1.0000 | 1.0000 | -840.12 | FAIL | least-contaminated (2017-2021 not seen before) |
| V5_S2_biweekly | block_B | 252 | -156.60 | -1.17 | 0.8780 | 1.0000 | -291.24 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| V5_S2_biweekly | block_A | 162 | 33.07 | 0.37 | 0.3557 | 1.0000 | -82.58 | FAIL | includes seen 2022-2023 |
| V5_S2_biweekly | pre2022_unseen | 2 | -0.33 | not measured | not measured | 1.0000 | -1.47 | FAIL (insufficient sample: n < 100) | least-contaminated (2017-2021 not seen before) |
| V6_S1_short_only_min_move_3x | block_B | 1331 | -932.08 | -12.18 | 1.0000 | 1.0000 | -936.17 | FAIL | CONTAMINATED holdout (2024+ seen in the five-year run) |
| V6_S1_short_only_min_move_3x | block_A | 1288 | -935.97 | -12.66 | 1.0000 | 1.0000 | -936.21 | FAIL | includes seen 2022-2023 |
| V6_S1_short_only_min_move_3x | pre2022_unseen | 1282 | -934.07 | -12.54 | 1.0000 | 1.0000 | -935.56 | FAIL | least-contaminated (2017-2021 not seen before) |

Notes: V1 and V6 short-only choice is holdout-informed. A mechanical PASS here would still be hindsight, NOT a gate pass, and not the Owner's approval.

## Each calendar year (fresh $1,000, pf net USD / trades)

| strategy | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1_combined | -897.07 / 849 | -928.45 / 990 | -974.65 / 967 | -971.05 / 1032 | -966.32 / 1421 | -980.23 / 1239 | -984.10 / 889 | -980.37 / 991 | -979.54 / 1157 | -985.51 / 917 |
| S2_J1K1_stop2ATR | 0.00 / 0 | 0.00 / 0 | 0.00 / 0 | 0.00 / 0 | 0.76 / 4 | -155.17 / 131 | 43.31 / 157 | -5.67 / 157 | -115.36 / 156 | -139.91 / 148 |
| V1_S1_short_only | -595.08 / 303 | -756.24 / 637 | -876.50 / 597 | -860.44 / 659 | -859.80 / 868 | -921.77 / 942 | -961.52 / 742 | -955.29 / 938 | -954.55 / 997 | -967.34 / 855 |
| V2_S1_min_move_3x | -416.71 / 347 | -599.70 / 436 | -576.79 / 367 | -701.50 / 659 | -934.62 / 1304 | -812.58 / 978 | -736.46 / 643 | -909.64 / 1131 | -845.66 / 1038 | -695.94 / 621 |
| V3_S1_wide_slow | -419.55 / 632 | -778.20 / 761 | -932.42 / 818 | -923.61 / 1016 | -909.73 / 1247 | -963.44 / 1044 | -976.48 / 874 | -964.11 / 1046 | -966.90 / 1107 | -967.43 / 958 |
| V4_S1_fee_cap_0.1pct | -508.50 / 897 | -598.79 / 1145 | -757.89 / 1393 | -810.14 / 1837 | -840.33 / 1969 | -840.78 / 1867 | -841.14 / 1745 | -840.52 / 1874 | -840.63 / 1917 | -840.05 / 1916 |
| V5_S2_biweekly | 0.00 / 0 | 0.00 / 0 | 0.00 / 0 | 0.00 / 0 | -0.33 / 2 | -105.21 / 66 | 130.82 / 90 | 43.32 / 86 | -133.86 / 79 | -82.23 / 80 |
| V6_S1_short_only_min_move_3x | -315.13 / 159 | -382.09 / 283 | -397.83 / 189 | -443.18 / 313 | -729.81 / 646 | -597.04 / 573 | -474.88 / 231 | -670.66 / 521 | -672.28 / 587 | -420.01 / 286 |

S2/V5 rank only when >=10 coins have 365 daily bars among the top 20; weeks without a ranking are counted, not filled:

- S2_J1K1_stop2ATR: 517 rank dates, 257 with too few eligible coins; first picks 2021-12-12 (UTC).
- V5_S2_biweekly: 258 rank dates, 128 with too few eligible coins; first picks 2021-12-12 (UTC).

## Lump-sum buy-and-hold (C3), pf net USD on $1,000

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

## Per coin (pf net USD; trades; first entry)

### S1_combined

| coin | ten-year continuous | 2022–2027 fresh | 2026 fresh |
|---|---|---|---|
| AAVE | no trades | 10.08 (46; from 2022-01-02) | -39.75 (25; from 2026-01-11) |
| ADA | no trades | -42.68 (87; from 2022-01-05) | -19.62 (35; from 2026-01-01) |
| APT | no trades | no trades | -21.03 (26; from 2026-01-01) |
| ATOM | no trades | -7.84 (56; from 2022-01-01) | -65.97 (63; from 2026-01-01) |
| AVAX | no trades | -84.09 (80; from 2022-01-01) | -30.57 (26; from 2026-01-01) |
| BCH | -15.15 (90; from 2018-01-02) | -41.24 (58; from 2022-01-03) | -62.60 (33; from 2026-01-01) |
| BONK | no trades | no trades | -10.03 (7; from 2026-01-04) |
| BTC | -525.91 (534; from 2017-01-01) | -193.71 (189; from 2022-01-03) | -178.90 (112; from 2026-01-02) |
| DOGE | no trades | -82.83 (102; from 2022-01-05) | -8.46 (37; from 2026-01-08) |
| DOT | -0.23 (1; from 2023-08-12) | -55.14 (70; from 2022-01-01) | -22.14 (35; from 2026-01-01) |
| ETC | -2.07 (8; from 2018-08-24) | -12.23 (32; from 2022-01-25) | -25.00 (23; from 2026-01-04) |
| ETH | -235.81 (418; from 2017-01-03) | -119.08 (143; from 2022-01-02) | -88.53 (71; from 2026-01-02) |
| FIL | no trades | -47.62 (33; from 2022-01-04) | -25.57 (21; from 2026-01-01) |
| HBAR | no trades | -1.01 (4; from 2022-12-03) | -40.90 (19; from 2026-01-10) |
| LINK | no trades | -49.26 (73; from 2022-01-01) | -13.03 (28; from 2026-01-01) |
| LTC | -209.92 (359; from 2017-01-01) | -56.14 (61; from 2022-01-04) | -50.06 (35; from 2026-01-12) |
| NEAR | no trades | -0.36 (1; from 2022-09-17) | -12.45 (26; from 2026-01-01) |
| PEPE | no trades | no trades | -29.02 (12; from 2026-01-10) |
| POL | no trades | no trades | -45.71 (53; from 2026-01-09) |
| SHIB | no trades | 2.16 (25; from 2022-01-16) | -14.84 (13; from 2026-01-04) |
| SOL | no trades | -91.54 (109; from 2022-01-01) | -50.13 (67; from 2026-01-01) |
| SUI | no trades | no trades | -1.66 (9; from 2026-01-28) |
| TRUMP | no trades | no trades | -46.42 (31; from 2026-01-03) |
| UNI | -0.46 (2; from 2023-06-03) | -75.58 (49; from 2022-01-02) | -7.07 (11; from 2026-01-07) |
| WIF | no trades | no trades | -9.97 (14; from 2026-01-03) |
| XLM | -0.25 (1; from 2022-12-11) | -41.93 (70; from 2022-01-10) | -35.14 (28; from 2026-01-05) |
| XRP | -0.26 (1; from 2019-03-20) | no trades | -30.94 (57; from 2026-01-02) |

### S2_J1K1_stop2ATR

| coin | ten-year continuous | 2022–2027 fresh | 2026 fresh |
|---|---|---|---|
| AAVE | -21.76 (48; from 2021-12-18) | -28.81 (48; from 2022-01-01) | -13.03 (8; from 2026-01-17) |
| ADA | 15.75 (26; from 2022-03-26) | 15.57 (26; from 2022-03-26) | -12.59 (5; from 2026-06-13) |
| APT | -0.82 (13; from 2023-10-21) | -0.81 (13; from 2023-10-21) | no trades |
| ATOM | -19.08 (24; from 2021-12-25) | -24.59 (24; from 2022-01-01) | no trades |
| AVAX | -0.42 (28; from 2022-12-03) | -0.42 (28; from 2022-12-03) | -12.27 (8; from 2026-02-28) |
| BCH | 17.82 (50; from 2022-01-22) | 17.61 (50; from 2022-01-22) | -17.25 (8; from 2026-01-24) |
| BONK | -5.18 (15; from 2024-12-28) | -5.12 (15; from 2024-12-28) | 1.97 (4; from 2026-01-03) |
| BTC | -56.28 (59; from 2021-12-11) | -53.14 (58; from 2022-01-22) | -22.57 (11; from 2026-01-17) |
| DOGE | 10.43 (35; from 2022-07-02) | 10.31 (35; from 2022-07-02) | 18.20 (6; from 2026-01-03) |
| DOT | -36.21 (24; from 2022-06-18) | -35.79 (24; from 2022-06-18) | -20.37 (6; from 2026-02-28) |
| ETC | -26.20 (25; from 2022-01-15) | -25.89 (25; from 2022-01-15) | no trades |
| ETH | -8.00 (44; from 2021-12-11) | -6.39 (43; from 2022-01-29) | -7.77 (8; from 2026-01-17) |
| FIL | -15.52 (30; from 2022-01-29) | -15.33 (30; from 2022-01-29) | 2.59 (4; from 2026-05-09) |
| HBAR | 13.25 (22; from 2023-10-14) | 13.10 (22; from 2023-10-14) | -19.47 (8; from 2026-01-31) |
| LINK | -12.76 (37; from 2021-12-18) | -15.02 (36; from 2022-01-08) | 9.43 (5; from 2026-02-21) |
| LTC | -62.53 (48; from 2022-01-15) | -61.80 (48; from 2022-01-15) | -23.42 (8; from 2026-01-31) |
| NEAR | 17.49 (27; from 2023-09-09) | 17.29 (27; from 2023-09-09) | 37.08 (10; from 2026-02-28) |
| PEPE | -3.61 (7; from 2026-01-03) | -3.57 (7; from 2026-01-03) | -4.56 (7; from 2026-01-03) |
| POL | 1.69 (1; from 2026-02-07) | 1.67 (1; from 2026-02-07) | 2.14 (1; from 2026-02-07) |
| SHIB | -44.02 (19; from 2022-10-29) | -43.50 (19; from 2022-10-29) | no trades |
| SOL | 11.09 (43; from 2022-06-18) | 10.96 (43; from 2022-06-18) | 6.14 (5; from 2026-01-17) |
| SUI | 10.97 (20; from 2024-06-08) | 10.84 (20; from 2024-06-08) | -3.21 (5; from 2026-01-03) |
| TRUMP | -4.36 (2; from 2026-03-14) | -4.31 (2; from 2026-03-14) | -5.50 (2; from 2026-03-14) |
| UNI | -18.85 (45; from 2021-12-18) | -20.95 (44; from 2022-01-01) | 5.15 (9; from 2026-02-21) |
| XLM | -61.07 (44; from 2021-12-25) | -58.33 (43; from 2022-01-08) | -28.09 (10; from 2026-01-10) |
| XRP | -20.30 (32; from 2023-07-22) | -20.06 (32; from 2023-07-22) | -32.51 (10; from 2026-01-10) |

### V1_S1_short_only

| coin | ten-year continuous | 2022–2027 fresh | 2026 fresh |
|---|---|---|---|
| AAVE | -0.32 (1; from 2022-12-24) | -3.59 (45; from 2022-01-04) | -37.75 (22; from 2026-01-12) |
| ADA | -0.04 (1; from 2022-12-11) | -77.36 (97; from 2022-01-03) | -9.92 (36; from 2026-01-29) |
| APT | no trades | -0.10 (4; from 2022-11-20) | -23.32 (24; from 2026-01-06) |
| ATOM | -0.28 (2; from 2020-06-18) | -20.17 (44; from 2022-01-08) | -52.78 (49; from 2026-01-12) |
| AVAX | -0.11 (2; from 2022-12-11) | -48.36 (71; from 2022-01-05) | -42.32 (25; from 2026-01-11) |
| BCH | -57.38 (172; from 2018-01-05) | -43.58 (64; from 2022-01-03) | -67.66 (44; from 2026-01-01) |
| BONK | no trades | no trades | -12.29 (14; from 2026-01-09) |
| BTC | -337.08 (341; from 2017-01-05) | -198.38 (172; from 2022-01-03) | -153.24 (99; from 2026-01-07) |
| DOGE | -0.09 (1; from 2023-10-09) | -106.98 (104; from 2022-01-05) | -24.05 (35; from 2026-01-06) |
| DOT | -0.15 (2; from 2023-08-15) | -42.75 (52; from 2022-01-08) | -28.93 (30; from 2026-01-28) |
| ETC | -29.70 (79; from 2018-08-20) | -26.79 (37; from 2022-01-04) | -20.09 (17; from 2026-01-11) |
| ETH | -260.81 (302; from 2017-01-11) | -105.87 (144; from 2022-01-03) | -60.26 (69; from 2026-01-16) |
| FIL | no trades | -10.20 (21; from 2022-02-21) | -19.32 (17; from 2026-01-07) |
| HBAR | -0.27 (1; from 2022-12-03) | -6.81 (20; from 2022-10-27) | -37.77 (18; from 2026-01-10) |
| LINK | 0.28 (3; from 2019-09-11) | -57.64 (63; from 2022-01-13) | -20.05 (16; from 2026-01-07) |
| LTC | -282.60 (291; from 2017-01-05) | -46.85 (41; from 2022-01-04) | -62.44 (32; from 2026-01-06) |
| NEAR | -0.27 (1; from 2022-10-08) | -4.08 (9; from 2022-09-21) | -24.41 (15; from 2026-01-12) |
| PEPE | no trades | no trades | -18.09 (10; from 2026-01-10) |
| POL | no trades | -0.06 (1; from 2026-07-22) | -57.71 (44; from 2026-01-12) |
| SHIB | no trades | 4.90 (12; from 2022-01-05) | -11.81 (9; from 2026-02-19) |
| SOL | no trades | -78.85 (108; from 2022-01-03) | -52.59 (66; from 2026-01-15) |
| SUI | no trades | no trades | -1.54 (9; from 2026-01-28) |
| TRUMP | no trades | no trades | -17.31 (25; from 2026-01-06) |
| UNI | -0.40 (3; from 2022-12-11) | -58.08 (51; from 2022-01-13) | -15.91 (15; from 2026-01-07) |
| WIF | no trades | no trades | -6.84 (21; from 2026-01-28) |
| XLM | -7.69 (42; from 2019-03-26) | -55.11 (58; from 2022-01-10) | -46.35 (36; from 2026-01-07) |
| XRP | -11.40 (44; from 2019-03-20) | -0.38 (3; from 2023-10-08) | -42.59 (58; from 2026-01-11) |

### V2_S1_min_move_3x

| coin | ten-year continuous | 2022–2027 fresh | 2026 fresh |
|---|---|---|---|
| AAVE | no trades | -26.17 (101; from 2022-01-04) | -29.52 (22; from 2026-01-31) |
| ADA | no trades | -47.23 (58; from 2022-01-08) | -14.31 (16; from 2026-01-31) |
| APT | no trades | -16.72 (80; from 2022-11-01) | -93.40 (53; from 2026-01-06) |
| ATOM | -7.64 (35; from 2020-02-11) | -76.48 (124; from 2022-01-01) | -25.17 (15; from 2026-01-09) |
| AVAX | no trades | -101.87 (118; from 2022-01-05) | -18.46 (17; from 2026-02-05) |
| BCH | -108.28 (214; from 2018-01-02) | -40.49 (32; from 2022-01-26) | -11.07 (17; from 2026-02-02) |
| BONK | no trades | no trades | -29.63 (28; from 2026-01-02) |
| BTC | -205.46 (150; from 2017-01-04) | -6.87 (17; from 2022-01-20) | -9.66 (4; from 2026-02-05) |
| DOGE | no trades | -87.04 (106; from 2022-01-11) | 1.24 (13; from 2026-01-06) |
| DOT | no trades | -47.67 (44; from 2022-01-05) | -26.95 (24; from 2026-01-18) |
| ETC | -50.53 (107; from 2018-08-20) | -38.97 (64; from 2022-01-25) | -1.55 (4; from 2026-09-08) |
| ETH | -217.89 (305; from 2017-01-03) | -34.52 (52; from 2022-01-06) | 2.08 (7; from 2026-01-31) |
| FIL | 0.32 (6; from 2021-05-10) | -45.89 (96; from 2022-01-10) | -109.23 (45; from 2026-01-01) |
| HBAR | no trades | -6.43 (32; from 2023-01-14) | -19.87 (9; from 2026-02-02) |
| LINK | -21.25 (74; from 2019-07-09) | -75.47 (79; from 2022-01-03) | -2.99 (5; from 2026-02-05) |
| LTC | -284.37 (342; from 2017-01-05) | -6.78 (38; from 2022-01-05) | -3.70 (2; from 2026-01-15) |
| NEAR | no trades | -16.58 (53; from 2022-09-15) | -102.44 (87; from 2026-01-13) |
| PEPE | no trades | no trades | -43.07 (40; from 2026-01-01) |
| POL | no trades | no trades | -22.49 (24; from 2026-01-08) |
| SHIB | -0.48 (1; from 2021-10-20) | -51.79 (69; from 2022-01-05) | -23.01 (10; from 2026-01-04) |
| SOL | no trades | -108.49 (172; from 2022-01-05) | -12.22 (14; from 2026-01-31) |
| SUI | no trades | -9.38 (29; from 2023-06-05) | -25.17 (24; from 2026-01-05) |
| TRUMP | no trades | no trades | -9.06 (39; from 2026-02-05) |
| UNI | no trades | -87.69 (74; from 2022-01-05) | -61.25 (45; from 2026-01-05) |
| WIF | no trades | no trades | -6.71 (22; from 2026-01-02) |
| XLM | -16.88 (72; from 2019-03-26) | -3.45 (23; from 2022-01-05) | 11.49 (20; from 2026-02-04) |
| XRP | -24.07 (51; from 2019-04-02) | -0.49 (1; from 2024-01-10) | -9.87 (15; from 2026-01-31) |

### V3_S1_wide_slow

| coin | ten-year continuous | 2022–2027 fresh | 2026 fresh |
|---|---|---|---|
| AAVE | -0.27 (1; from 2022-12-24) | -17.01 (49; from 2022-01-02) | -50.44 (31; from 2026-01-11) |
| ADA | no trades | -22.47 (63; from 2022-01-03) | -11.95 (35; from 2026-01-01) |
| APT | no trades | -0.06 (3; from 2022-11-01) | -30.12 (28; from 2026-01-22) |
| ATOM | -0.30 (1; from 2020-06-20) | -40.22 (62; from 2022-01-01) | -68.01 (54; from 2026-01-01) |
| AVAX | no trades | -29.30 (73; from 2022-01-01) | -22.95 (28; from 2026-01-01) |
| BCH | -60.45 (211; from 2018-01-02) | -70.72 (60; from 2022-01-04) | -59.15 (42; from 2026-01-01) |
| BONK | no trades | no trades | 7.81 (12; from 2026-01-04) |
| BTC | -337.44 (551; from 2017-01-01) | -190.58 (163; from 2022-01-03) | -184.86 (109; from 2026-01-02) |
| DOGE | no trades | -105.61 (65; from 2022-01-08) | -75.83 (39; from 2026-01-02) |
| DOT | -0.77 (3; from 2022-10-09) | -62.49 (56; from 2022-01-01) | -8.15 (35; from 2026-01-01) |
| ETC | -39.86 (113; from 2018-08-20) | -22.11 (41; from 2022-01-13) | -10.40 (19; from 2026-01-11) |
| ETH | -293.73 (493; from 2017-01-03) | -106.82 (145; from 2022-01-04) | -56.57 (73; from 2026-01-02) |
| FIL | no trades | -23.77 (27; from 2022-01-04) | -6.92 (23; from 2026-01-01) |
| HBAR | -0.53 (2; from 2022-12-09) | -7.38 (14; from 2022-10-27) | -34.07 (24; from 2026-02-02) |
| LINK | 0.58 (2; from 2019-09-11) | -21.54 (54; from 2022-01-01) | -3.76 (25; from 2026-01-01) |
| LTC | -238.76 (426; from 2017-01-01) | -63.30 (55; from 2022-01-04) | -73.34 (40; from 2026-01-12) |
| NEAR | no trades | -3.63 (11; from 2022-09-17) | -25.73 (32; from 2026-01-02) |
| PEPE | no trades | no trades | -13.91 (9; from 2026-01-18) |
| POL | no trades | no trades | -77.69 (64; from 2026-01-05) |
| SHIB | no trades | -6.42 (19; from 2022-02-06) | -12.13 (14; from 2026-02-02) |
| SOL | no trades | -82.70 (93; from 2022-01-01) | -34.91 (62; from 2026-01-18) |
| SUI | no trades | no trades | -10.17 (10; from 2026-02-18) |
| TRUMP | no trades | no trades | -28.55 (25; from 2026-01-03) |
| UNI | -0.18 (3; from 2023-05-21) | -106.83 (69; from 2022-01-02) | -14.77 (22; from 2026-01-07) |
| WIF | no trades | no trades | -23.91 (22; from 2026-01-03) |
| XLM | -7.97 (46; from 2019-03-26) | -7.26 (65; from 2022-01-14) | -32.87 (34; from 2026-01-05) |
| XRP | -10.35 (59; from 2019-03-13) | no trades | -4.09 (47; from 2026-01-02) |

### V4_S1_fee_cap_0.1pct

| coin | ten-year continuous | 2022–2027 fresh | 2026 fresh |
|---|---|---|---|
| AAVE | no trades | -10.65 (73; from 2022-01-02) | -27.56 (46; from 2026-01-05) |
| ADA | no trades | -59.92 (143; from 2022-01-05) | -20.39 (82; from 2026-01-01) |
| APT | no trades | -3.59 (7; from 2022-11-01) | -31.46 (61; from 2026-01-01) |
| ATOM | no trades | -26.96 (109; from 2022-01-01) | -42.95 (100; from 2026-01-01) |
| AVAX | no trades | -54.47 (122; from 2022-01-01) | -36.22 (62; from 2026-01-01) |
| BCH | -59.98 (300; from 2018-01-02) | -41.43 (76; from 2022-01-03) | -34.50 (69; from 2026-01-01) |
| BONK | no trades | no trades | -8.84 (24; from 2026-01-04) |
| BTC | -292.40 (602; from 2017-01-01) | -90.90 (191; from 2022-01-03) | -69.07 (168; from 2026-01-02) |
| DOGE | no trades | -79.86 (151; from 2022-01-05) | -47.24 (105; from 2026-01-03) |
| DOT | no trades | -54.33 (90; from 2022-01-01) | -19.42 (66; from 2026-01-01) |
| ETC | -35.38 (133; from 2018-08-20) | -19.74 (58; from 2022-01-13) | -19.86 (40; from 2026-01-11) |
| ETH | -213.89 (621; from 2017-01-03) | -82.42 (197; from 2022-01-02) | -73.67 (155; from 2026-01-02) |
| FIL | no trades | -33.56 (53; from 2022-01-04) | -22.64 (42; from 2026-01-01) |
| HBAR | no trades | -3.05 (9; from 2022-10-27) | -22.16 (40; from 2026-01-10) |
| LINK | no trades | -51.88 (113; from 2022-01-01) | -23.26 (61; from 2026-01-01) |
| LTC | -237.54 (581; from 2017-01-01) | -33.92 (85; from 2022-01-04) | -39.90 (60; from 2026-01-06) |
| NEAR | no trades | -4.61 (13; from 2022-09-17) | -20.93 (78; from 2026-01-01) |
| PEPE | no trades | no trades | -12.68 (23; from 2026-01-10) |
| POL | no trades | no trades | -37.34 (91; from 2026-01-04) |
| SHIB | no trades | -4.55 (40; from 2022-01-16) | -5.30 (25; from 2026-01-01) |
| SOL | no trades | -100.36 (188; from 2022-01-01) | -74.22 (158; from 2026-01-01) |
| SUI | no trades | no trades | -2.00 (22; from 2026-01-28) |
| TRUMP | no trades | no trades | -32.38 (50; from 2026-01-03) |
| UNI | no trades | -57.32 (85; from 2022-01-02) | -19.98 (52; from 2026-01-07) |
| WIF | no trades | no trades | -16.57 (37; from 2026-01-03) |
| XLM | no trades | -27.27 (64; from 2022-01-10) | -25.34 (64; from 2026-01-05) |
| XRP | -1.01 (5; from 2019-03-11) | no trades | -54.16 (135; from 2026-01-02) |

### V5_S2_biweekly

| coin | ten-year continuous | 2022–2027 fresh | 2026 fresh |
|---|---|---|---|
| AAVE | -8.45 (27; from 2021-12-25) | -2.99 (26; from 2022-03-19) | -10.76 (4; from 2026-01-17) |
| ADA | 56.13 (16; from 2022-06-11) | 56.13 (16; from 2022-06-11) | -10.86 (3; from 2026-07-04) |
| APT | 0.44 (5; from 2023-10-28) | 0.44 (5; from 2023-10-28) | no trades |
| ATOM | -22.29 (12; from 2021-12-25) | -27.99 (12; from 2022-01-08) | no trades |
| AVAX | 45.70 (13; from 2022-12-10) | 45.71 (13; from 2022-12-10) | -4.09 (2; from 2026-02-28) |
| BCH | 45.49 (21; from 2022-01-22) | 45.50 (21; from 2022-01-22) | -21.60 (5; from 2026-03-28) |
| BONK | 5.48 (5; from 2025-04-12) | 5.48 (5; from 2025-04-12) | -1.65 (2; from 2026-01-03) |
| BTC | -50.46 (34; from 2021-12-11) | -50.58 (33; from 2022-01-22) | -12.97 (6; from 2026-01-17) |
| DOGE | -17.67 (24; from 2022-08-20) | -17.67 (24; from 2022-08-20) | 12.99 (5; from 2026-01-03) |
| DOT | -39.24 (16; from 2022-08-06) | -39.24 (16; from 2022-08-06) | -9.51 (4; from 2026-02-28) |
| ETC | 15.41 (10; from 2022-02-05) | 15.41 (10; from 2022-02-05) | no trades |
| ETH | -26.82 (31; from 2021-12-11) | -26.36 (30; from 2022-02-05) | -10.18 (5; from 2026-01-17) |
| FIL | -5.36 (19; from 2022-02-19) | -5.36 (19; from 2022-02-19) | -1.18 (4; from 2026-05-09) |
| HBAR | 10.79 (12; from 2023-10-14) | 10.79 (12; from 2023-10-14) | -7.09 (4; from 2026-01-31) |
| LINK | 24.98 (17; from 2022-01-08) | 24.96 (17; from 2022-01-08) | 9.38 (2; from 2026-07-18) |
| LTC | -66.99 (29; from 2022-02-05) | -67.00 (29; from 2022-02-05) | -16.56 (3; from 2026-01-31) |
| NEAR | 36.35 (14; from 2023-12-23) | 36.35 (14; from 2023-12-23) | 40.12 (6; from 2026-02-28) |
| PEPE | -12.07 (5; from 2026-01-03) | -12.07 (5; from 2026-01-03) | -13.00 (5; from 2026-01-03) |
| SHIB | -17.95 (9; from 2022-10-29) | -17.96 (9; from 2022-10-29) | no trades |
| SOL | 26.92 (22; from 2022-07-09) | 26.92 (22; from 2022-07-09) | 14.75 (3; from 2026-01-17) |
| SUI | 17.11 (14; from 2024-06-08) | 17.11 (14; from 2024-06-08) | -10.15 (5; from 2026-01-03) |
| TRUMP | -9.39 (2; from 2026-03-14) | -9.40 (2; from 2026-03-14) | -10.12 (2; from 2026-03-14) |
| UNI | -36.06 (23; from 2022-03-19) | -36.07 (23; from 2022-03-19) | -2.10 (6; from 2026-02-28) |
| XLM | -57.50 (22; from 2021-12-25) | -57.51 (22; from 2022-01-08) | -6.65 (2; from 2026-03-14) |
| XRP | -62.49 (16; from 2023-07-22) | -62.49 (16; from 2023-07-22) | -11.01 (2; from 2026-01-31) |

### V6_S1_short_only_min_move_3x

| coin | ten-year continuous | 2022–2027 fresh | 2026 fresh |
|---|---|---|---|
| AAVE | -5.16 (32; from 2020-12-29) | -29.02 (71; from 2022-01-04) | -18.12 (8; from 2026-01-31) |
| ADA | -0.76 (8; from 2021-04-17) | -37.57 (64; from 2022-01-08) | -27.49 (13; from 2026-01-31) |
| APT | no trades | -28.38 (73; from 2022-11-02) | -46.05 (27; from 2026-01-06) |
| ATOM | -28.48 (87; from 2020-02-15) | -78.43 (73; from 2022-01-08) | -13.00 (8; from 2026-01-31) |
| AVAX | no trades | -66.68 (109; from 2022-01-05) | -16.11 (10; from 2026-02-05) |
| BCH | -77.38 (155; from 2018-01-08) | -44.85 (32; from 2022-01-26) | -14.32 (9; from 2026-02-05) |
| BONK | no trades | -4.80 (48; from 2023-12-26) | -1.81 (9; from 2026-01-07) |
| BTC | -186.95 (135; from 2017-01-05) | -17.73 (22; from 2022-01-20) | -13.14 (4; from 2026-02-05) |
| DOGE | -5.46 (13; from 2021-06-18) | -58.24 (96; from 2022-01-18) | 5.12 (9; from 2026-01-06) |
| DOT | -3.00 (10; from 2021-07-05) | -42.22 (43; from 2022-01-05) | -57.47 (15; from 2026-01-18) |
| ETC | -64.25 (77; from 2018-08-20) | -43.69 (30; from 2022-02-14) | no trades |
| ETH | -213.19 (201; from 2017-01-11) | -50.81 (53; from 2022-01-06) | 1.18 (7; from 2026-01-31) |
| FIL | -6.43 (29; from 2020-12-23) | -28.95 (69; from 2022-01-10) | -43.52 (21; from 2026-01-07) |
| HBAR | no trades | -19.76 (29; from 2023-01-24) | -4.50 (1; from 2026-10-18) |
| LINK | -61.48 (116; from 2019-07-09) | -69.06 (76; from 2022-01-13) | 0.75 (2; from 2026-02-05) |
| LTC | -194.49 (218; from 2017-01-05) | -14.69 (28; from 2022-01-05) | -7.09 (1; from 2026-01-15) |
| NEAR | no trades | -45.08 (72; from 2022-09-15) | -52.33 (29; from 2026-01-18) |
| PEPE | no trades | 0.62 (4; from 2024-12-17) | -2.22 (11; from 2026-01-08) |
| POL | no trades | -2.22 (6; from 2025-01-19) | -32.23 (12; from 2026-01-11) |
| SHIB | -1.02 (2; from 2021-12-17) | -30.90 (47; from 2022-01-05) | 4.63 (2; from 2026-02-05) |
| SOL | -3.30 (14; from 2021-07-08) | -102.27 (158; from 2022-01-05) | -6.67 (11; from 2026-01-31) |
| SUI | no trades | -35.55 (67; from 2023-06-05) | -12.91 (12; from 2026-01-08) |
| TRUMP | no trades | no trades | -1.64 (20; from 2026-02-05) |
| UNI | -8.29 (64; from 2020-09-30) | -65.93 (68; from 2022-01-05) | -48.86 (23; from 2026-01-18) |
| WIF | no trades | -1.08 (5; from 2024-11-30) | -9.90 (6; from 2026-01-07) |
| XLM | -54.02 (86; from 2019-03-26) | -9.08 (14; from 2022-01-05) | 3.88 (6; from 2026-02-04) |
| XRP | -22.80 (42; from 2019-04-25) | -9.64 (21; from 2023-08-17) | -6.21 (10; from 2026-01-31) |

## Coin start dates (Coinbase, no back-fill)

| coin | first daily (UTC) | window entry (UTC) |
|---|---|---|
| BTC | 2015-07-20 | 2017-01-01 07:00 (window start; listed earlier) |
| ETH | 2016-05-18 | 2017-01-01 07:00 (window start; listed earlier) |
| SOL | 2021-06-17 | 2021-06-17 00:00 |
| XRP | 2019-02-26 | 2019-02-26 00:00 |
| DOGE | 2021-06-03 | 2021-06-03 00:00 |
| ADA | 2021-03-18 | 2021-03-18 00:00 |
| AVAX | 2021-09-30 | 2021-09-30 00:00 |
| LINK | 2019-06-27 | 2019-06-27 00:00 |
| DOT | 2021-06-16 | 2021-06-16 00:00 |
| LTC | 2016-08-17 | 2017-01-01 07:00 (window start; listed earlier) |
| BCH | 2017-12-20 | 2017-12-20 00:00 |
| POL | 2024-09-04 | 2024-09-04 00:00 |
| UNI | 2020-09-17 | 2020-09-17 00:00 |
| ATOM | 2020-01-14 | 2020-01-14 00:00 |
| XLM | 2019-03-14 | 2019-03-14 00:00 |
| AAVE | 2020-12-15 | 2020-12-15 00:00 |
| NEAR | 2022-09-01 | 2022-09-01 00:00 |
| SHIB | 2021-09-09 | 2021-09-09 00:00 |
| APT | 2022-10-19 | 2022-10-19 00:00 |
| SUI | 2023-05-18 | 2023-05-18 00:00 |
| FIL | 2020-12-09 | 2020-12-09 00:00 |
| ETC | 2018-08-08 | 2018-08-08 00:00 |
| HBAR | 2022-10-13 | 2022-10-13 00:00 |
| BONK | 2023-12-14 | 2023-12-14 00:00 |
| WIF | 2024-11-13 | 2024-11-13 00:00 |
| TRUMP | 2025-01-21 | 2025-01-21 00:00 |
| PEPE | 2024-11-13 | 2024-11-13 00:00 |

Suspensions removed from the engine view (Amendment 5): BCH 1h 2018-11-15 17:00..2018-11-18 23:00 UTC (79 bars); BCH 1h 2018-11-19 01:00..2018-11-20 21:00 UTC (45 bars); XRP 1h 2021-01-19 19:00..2023-06-30 23:00 UTC (21413 bars); XRP 1h 2023-07-01 01:00..2023-07-09 23:00 UTC (215 bars); XRP 1h 2023-07-10 01:00..2023-07-13 19:00 UTC (91 bars); BCH 1d 2018-11-16 00:00..2018-11-19 00:00 UTC (4 bars); ETH 1d 2016-05-21 00:00..2016-05-22 00:00 UTC (2 bars); XRP 1d 2021-01-20 00:00..2023-07-12 00:00 UTC (904 bars)

## Files

- `results.json`, `bh_results10.json`, `outputs/<strategy>_pf_trades.csv`, `outputs/<strategy>_pf_daily.csv`, `outputs/<strategy>_pf_fresh_y2022_2027_daily.csv`, `outputs/<strategy>_pf_fresh_y2026_daily.csv`, `outputs/BH_<asset>_<window>_pf_daily.csv`
- Charts: `charts/<strategy>.png` (8), `charts/overlay.png` (with B&H dashed)
- Data: `<brain-root>/raw/history10y/` (DATA-SOURCES.md); engine view `data/`
