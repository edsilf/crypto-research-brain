# SHORT-ALLOWED results (shorts-futures set v2) BACKTEST ONLY

Review key: eed0a9f8482a1d42 (Overseer 3, CLEARED-WITH-CONDITIONS) + Lead Brain 14:03 MST row. CODE-HASHES d0a2d135, data manifest b6c3b733. Order: train (Block A, first 70%), then holdout once (Block B, last 30%, information-only). No parameter was tuned on either block; the designs were locked before the run.

- NOT EXECUTABLE BY the Owner (Binance.US spot only; shorts/margin/perps unavailable). Research only; no paper or live without a new venue decision by the Owner and a new PREREG.
- FUNDING PROXY: OKX USDT-perp funding, not a US venue's funding. Best possible status is SCREEN 'CANDIDATE (SCREEN), viewed window, forward confirmation required'.
- Labels: SURVIVORSHIP (universe = 2026 coin list, eligibility point-in-time, membership not); mixed Block A; the 14:16 split move; SOL history note where SOL is used; Block B information-only (can fail, never promote); Kraken margin rates of 2026-12-05 applied to 2022-2026 (assumption); margin liquidation NOT MODELLED.
- SA-FM-FULL |BTC/|ETH/|SOL/|BASKET: RISK-RULE-NON-COMPLIANT SCREEN. SA-S2-LS and SA-V5-LS: R:R-NON-COMPLIANT SCREEN. They stay in Holm m = 20 and the DSR count. A short-leg pass needs G2s (short-only cluster t > 3) on >= 100 short trades.
- Costs as locked: Kraken PF fee row with the team floors; MARGIN and NOCARRY rows beside PRIMARY (see JSON mean_MARGIN / mean_NOCARRY).
- Gate bar: >= 100 trades and t > 3 (cluster), Holm-adjusted p <= 0.05, controls, DSR >= 0.95, 2x-cost row > 0. FC-3 regime split and per-trade output are descriptive only and never touch a gate.

## Block A (train)
Run finished 2026-12-05 14:25:02 MST; block epoch [1642377600, 1704128400]; code-hashes d0a2d135; data manifest b6c3b733; prereg 45fd6b1c; n_trials 371.

| variant | n | win rate | total return | max DD | Sharpe (ann) | t (cluster) | t (trade) | Holm-adj p | DSR (n=371) | n short | t short | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| SA-S1 | 1269 | 38.0% | -98.87% | -98.87% | -8.95 | -10.71 | -19.03 | 0.266 | 7.55e-154 | 594 | -6.35 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V1 | 1144 | 37.5% | -98.23% | -98.26% | -8.77 | -10.02 | -18.80 | 1.000 | 7.6e-117 | 1144 | -10.02 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V2 | 1411 | 40.3% | -93.22% | -93.69% | -5.89 | -9.58 | -11.72 | 1.000 | 5.81e-80 | 689 | -4.72 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V3 | 1166 | 26.2% | -98.78% | -98.79% | -6.51 | -8.34 | -14.53 | 0.020 | 1.76e-77 | 532 | -4.01 | FAIL (gates failed: G2_t>3, G3_2x>0, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V4 | 1838 | 39.1% | -84.06% | -84.14% | -7.83 | -14.09 | -17.17 | 1.000 | 4.27e-133 | 900 | -7.22 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V6 | 765 | 39.1% | -78.34% | -79.83% | -4.11 | -5.31 | -9.18 | 1.000 | 9.99e-64 | 765 | -5.31 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-S2-LS | 385 | 38.2% | -11.57% | -19.16% | -0.61 | -1.01 | -0.96 | 1.000 | 3.35e-36 | 102 | -1.07 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) | R:R-NON-COMPLIANT SCREEN (rank exit, no fixed target); can never pass |
| SA-V5-LS | 211 | 37.4% | 0.91% | -15.81% | 0.10 | 0.14 | 0.16 | 1.000 | 1.46e-32 | 54 | -1.10 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) | R:R-NON-COMPLIANT SCREEN (rank exit, no fixed target); can never pass |
| SA-W-4h | 271 | 39.5% | -36.81% | -38.03% | -4.52 | -4.85 | -4.97 | 1.000 | 1.42e-43 | 148 | -2.48 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-W-1d | 35 | 28.6% | -7.74% | -8.63% | -3.19 | -2.97 | -2.87 | 1.000 | 2.22e-25 | 19 | -4.78 | INSUFFICIENT SAMPLE (no verdict): n = 35 < 100 |
| SA-W-1w | 19 | 36.8% | -1.54% | -2.89% | -0.91 | -0.83 | -0.81 | 1.000 | 1.42e-24 | 8 | -1.03 | INSUFFICIENT SAMPLE (no verdict): n = 19 < 100 |
| SA-F-4h | 727 | 26.0% | -87.03% | -87.23% | -5.05 | -7.42 | -9.78 | 1.000 | 1.1e-86 | 347 | -5.74 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-F-1d | 136 | 31.6% | -17.00% | -18.00% | -1.28 | -1.84 | -2.22 | 1.000 | 5.22e-45 | 84 | -1.26 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-F-1w | 3 | 33.3% | -1.09% | -1.55% | -0.85 | -1.64 | -0.90 | 1.000 | 1.11e-30 | 1 | not measured | INSUFFICIENT SAMPLE (no verdict): n = 3 < 100 |
| SA-P-4h | 1095 | 38.9% | -82.40% | -83.21% | -4.77 | -6.38 | -9.19 | 1.000 | 1.17e-67 | 484 | -3.04 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-P-1d | 157 | 49.7% | 3.51% | -9.42% | 0.32 | 0.57 | 0.66 | 1.000 | 5.01e-24 | 62 | 0.21 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-FM-FULL|BTC | 77 | 10.4% | -74.87% | -74.87% | -4.82 | -10.17 | -10.14 | 1.000 | 8.59e-85 | 31 | -8.95 | INSUFFICIENT SAMPLE (no verdict): n = 77 < 100 | RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target); can never pass |
| SA-FM-FULL|ETH | 78 | 15.4% | -71.49% | -71.84% | -3.84 | -6.88 | -7.45 | 1.000 | 5.56e-67 | 39 | -5.02 | INSUFFICIENT SAMPLE (no verdict): n = 78 < 100 | RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target); can never pass |
| SA-FM-FULL|SOL | 80 | 11.2% | -86.32% | -86.32% | -5.37 | -11.22 | -12.82 | 1.000 | 1.06e-177 | 42 | -10.22 | INSUFFICIENT SAMPLE (no verdict): n = 80 < 100 | RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target); can never pass |
| SA-FM-FULL|BASKET | 250 | 14.4% | -80.03% | -80.06% | -6.72 | -12.50 | -16.18 | 1.000 | 6.43e-79 | 115 | -7.54 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) | RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target); can never pass |

Control p-values (random / shift / direction controls, from the locked code) and the equal-weight buy-and-hold baseline over the same block. A negative t means a negative mean trade return:

| variant | ctrl random | ctrl shift | ctrl direction | buy-and-hold total return | B&H max DD | B&H Sharpe |
|---|---:|---:|---:|---:|---:|---:|
| SA-S1 | 0.014 | 0.005 | 0.000999 | -50.37% | -74.36% | -0.14 |
| SA-V1 | 0.287 | 0.206 | 0.887 | -50.37% | -74.36% | -0.14 |
| SA-V2 | 0.063 | 0.019 | 0.000999 | -50.37% | -74.36% | -0.14 |
| SA-V3 | 0.000999 | 0.000999 | 0.000999 | -50.37% | -74.36% | -0.14 |
| SA-V4 | 0.068 | 0.035 | 0.000999 | -50.37% | -74.36% | -0.14 |
| SA-V6 | 0.345 | 0.099 | 1.000 | -50.37% | -74.36% | -0.14 |
| SA-S2-LS | 0.137 | 0.113 | 0.005 | -50.37% | -74.36% | -0.14 |
| SA-V5-LS | 0.401 | 0.330 | 0.063 | -50.37% | -74.36% | -0.14 |
| SA-W-4h | 0.259 | 0.133 | 0.288 | -50.37% | -74.36% | -0.14 |
| SA-W-1d | 1.000 | 1.000 | 0.968 | -50.37% | -74.36% | -0.14 |
| SA-W-1w | 0.616 | 0.599 | 0.748 | -50.37% | -74.36% | -0.14 |
| SA-F-4h | 1.000 | 1.000 | 1.000 | -50.37% | -74.36% | -0.14 |
| SA-F-1d | 1.000 | 1.000 | 0.999 | -50.37% | -74.36% | -0.14 |
| SA-F-1w | 0.972 | 0.981 | 0.661 | -50.37% | -74.36% | -0.14 |
| SA-P-4h | 0.082 | 0.019 | 0.178 | -50.37% | -74.36% | -0.14 |
| SA-P-1d | 0.064 | 0.043 | 0.093 | -50.37% | -74.36% | -0.14 |
| SA-FM-FULL|BTC | 0.669 | 0.653 | 0.315 | -3.51% | -66.79% | 0.24 |
| SA-FM-FULL|ETH | 0.162 | 0.174 | 0.031 | -33.01% | -71.79% | 0.06 |
| SA-FM-FULL|SOL | 0.976 | 0.965 | 0.962 | -32.41% | -93.54% | 0.38 |
| SA-FM-FULL|BASKET | 0.059 | 0.065 | 0.040 | -22.98% | -74.61% | 0.13 |

Family: Holm m = 20; DSR n_trials = 371 (log max at launch = 371); PBO = {"pbo": 0.016938616938616938, "n_splits": 12870, "K": 20, "S": 16, "median_logit": 2.2512917986064953}.

## Block B (holdout, information-only)
Run finished 2026-12-05 14:28:40 MST; block epoch [1704128400, 1796367600]; code-hashes d0a2d135; data manifest b6c3b733; prereg 45fd6b1c; n_trials 371.

| variant | n | win rate | total return | max DD | Sharpe (ann) | t (cluster) | t (trade) | Holm-adj p | DSR (n=371) | n short | t short | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| SA-S1 | 1052 | 32.3% | -98.88% | -98.88% | -8.21 | -13.52 | -22.57 | 1.000 | 0.000 | 432 | -8.24 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V1 | 1142 | 38.7% | -98.53% | -98.55% | -7.65 | -11.82 | -19.78 | 1.000 | 2.52e-197 | 1142 | -11.82 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V2 | 1300 | 39.0% | -93.59% | -93.59% | -5.11 | -9.75 | -12.61 | 1.000 | 1.01e-109 | 559 | -4.98 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V3 | 1188 | 27.9% | -98.81% | -98.81% | -5.97 | -9.51 | -15.03 | 0.881 | 9.13e-105 | 515 | -5.42 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V4 | 1879 | 38.6% | -84.12% | -84.12% | -6.68 | -14.78 | -19.33 | 1.000 | 3.1e-265 | 846 | -9.34 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-V6 | 1331 | 39.8% | -93.04% | -93.14% | -4.73 | -8.56 | -12.06 | 1.000 | 9.45e-97 | 1331 | -8.56 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-S2-LS | 581 | 36.3% | -24.50% | -28.87% | -0.87 | -1.23 | -1.66 | 0.220 | 7.34e-57 | 112 | -0.53 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) | R:R-NON-COMPLIANT SCREEN (rank exit, no fixed target); can never pass |
| SA-V5-LS | 316 | 35.1% | -19.10% | -26.46% | -0.69 | -1.07 | -1.41 | 1.000 | 6.64e-56 | 64 | -0.93 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) | R:R-NON-COMPLIANT SCREEN (rank exit, no fixed target); can never pass |
| SA-W-4h | 488 | 42.2% | -51.49% | -51.49% | -4.57 | -5.41 | -5.60 | 1.000 | 7.38e-63 | 232 | -3.17 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-W-1d | 111 | 37.8% | -9.83% | -13.62% | -1.37 | -1.81 | -1.81 | 1.000 | 4.56e-39 | 61 | -1.44 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-W-1w | 24 | 58.3% | 3.87% | -1.87% | 1.24 | 1.17 | 1.56 | 1.000 | 1.37e-19 | 11 | 0.88 | INSUFFICIENT SAMPLE (no verdict): n = 24 < 100 |
| SA-F-4h | 1120 | 24.0% | -97.03% | -97.10% | -5.87 | -11.42 | -13.85 | 1.000 | 4.38e-149 | 603 | -7.03 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-F-1d | 251 | 35.1% | -12.15% | -18.02% | -0.44 | -0.66 | -0.94 | 1.000 | 3.2e-54 | 119 | -1.08 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-F-1w | 39 | 41.0% | -0.19% | -4.46% | -0.00 | 0.14 | 0.15 | 1.000 | 2.58e-48 | 19 | 0.21 | INSUFFICIENT SAMPLE (no verdict): n = 39 < 100 |
| SA-P-4h | 1633 | 38.7% | -93.11% | -93.11% | -5.11 | -8.69 | -11.57 | 1.000 | 6.35e-109 | 709 | -4.51 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-P-1d | 280 | 42.5% | -6.39% | -14.52% | -0.32 | -0.53 | -0.71 | 1.000 | 6.77e-44 | 89 | 0.22 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) |
| SA-FM-FULL|BTC | 120 | 5.8% | -89.29% | -89.29% | -5.62 | -21.15 | -22.51 | 1.000 | 0.000 | 60 | -15.61 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) | RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target); can never pass |
| SA-FM-FULL|ETH | 149 | 22.8% | -88.31% | -88.31% | -4.96 | -11.47 | -11.53 | 0.247 | 1.59e-221 | 80 | -7.73 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) | RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target); can never pass |
| SA-FM-FULL|SOL | 144 | 16.0% | -93.57% | -93.57% | -5.08 | -12.63 | -12.09 | 1.000 | 2.16e-218 | 71 | -10.42 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) | RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target); can never pass |
| SA-FM-FULL|BASKET | 366 | 16.9% | -88.16% | -88.16% | -7.02 | -16.27 | -20.78 | 0.968 | 1.83e-258 | 188 | -11.38 | FAIL (gates failed: G2_t>3, G3_2x>0, G4_holm<=0.05, G5_controls, G6_dsr>=0.95, G2s_short_t>3, G3m_margin>0) | RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target); can never pass |

Control p-values (random / shift / direction controls, from the locked code) and the equal-weight buy-and-hold baseline over the same block. A negative t means a negative mean trade return:

| variant | ctrl random | ctrl shift | ctrl direction | buy-and-hold total return | B&H max DD | B&H Sharpe |
|---|---:|---:|---:|---:|---:|---:|
| SA-S1 | 0.876 | 0.894 | 0.087 | -46.51% | -78.50% | 0.04 |
| SA-V1 | 0.188 | 0.155 | 1.000 | -46.51% | -78.50% | 0.04 |
| SA-V2 | 0.480 | 0.489 | 0.004 | -46.51% | -78.50% | 0.04 |
| SA-V3 | 0.049 | 0.037 | 0.000999 | -46.51% | -78.50% | 0.04 |
| SA-V4 | 0.266 | 0.283 | 0.000999 | -46.51% | -78.50% | 0.04 |
| SA-V6 | 0.837 | 0.775 | 0.452 | -46.51% | -78.50% | 0.04 |
| SA-S2-LS | 0.011 | 0.004 | 0.000999 | -46.51% | -78.50% | 0.04 |
| SA-V5-LS | 0.124 | 0.098 | 0.018 | -46.51% | -78.50% | 0.04 |
| SA-W-4h | 0.464 | 0.323 | 0.377 | -46.51% | -78.50% | 0.04 |
| SA-W-1d | 0.803 | 0.810 | 0.864 | -46.51% | -78.50% | 0.04 |
| SA-W-1w | 0.137 | 0.123 | 0.090 | -46.51% | -78.50% | 0.04 |
| SA-F-4h | 1.000 | 1.000 | 1.000 | -46.51% | -78.50% | 0.04 |
| SA-F-1d | 0.894 | 0.902 | 0.871 | -46.51% | -78.50% | 0.04 |
| SA-F-1w | 0.418 | 0.462 | 0.535 | -46.51% | -78.50% | 0.04 |
| SA-P-4h | 0.419 | 0.387 | 0.120 | -46.51% | -78.50% | 0.04 |
| SA-P-1d | 0.560 | 0.380 | 0.309 | -46.51% | -78.50% | 0.04 |
| SA-FM-FULL|BTC | 0.856 | 0.847 | 0.780 | 21.39% | -58.05% | 0.38 |
| SA-FM-FULL|ETH | 0.013 | 0.016 | 0.017 | -31.36% | -67.59% | 0.14 |
| SA-FM-FULL|SOL | 0.929 | 0.930 | 0.737 | -36.69% | -76.26% | 0.19 |
| SA-FM-FULL|BASKET | 0.057 | 0.053 | 0.021 | -15.55% | -64.16% | 0.19 |

Family: Holm m = 20; DSR n_trials = 371 (log max at launch = 371); PBO = {"pbo": 0.0037296037296037296, "n_splits": 12870, "K": 20, "S": 16, "median_logit": 2.2512917986064953}.

## Market conditions, Block A (train): Rising / Sideways / Falling (FC-3, descriptive)

## Market conditions (SA, train; descriptive only, never a gate)

Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means; 'n < 30' cells are marked too few to judge. Label price sources used: coinbase-snapshot 11117 trades.

| variant | regime | n | mean gross | mean net (Kraken) | mean Binance.US-like | win rate net | judge |
|---|---|---:|---:|---:|---:|---:|---|
| SA-S1 | Rising | 42 | -0.084% | -0.435% | -0.184% | 28.571% | ok |
| SA-S1 | Sideways | 305 | -0.017% | -0.553% | -0.117% | 28.852% | ok |
| SA-S1 | Falling | 919 | 0.037% | -0.272% | -0.063% | 41.458% | ok |
| SA-S1 | Unlabeled | 3 | -0.500% | -0.750% | -0.600% | 33.333% | too few to judge |
| SA-S1 | check | 1269 | buckets sum to total: True | | | | |
| SA-V1 | Rising | 174 | 0.025% | -0.398% | -0.075% | 37.356% | ok |
| SA-V1 | Sideways | 346 | 0.078% | -0.400% | -0.022% | 36.994% | ok |
| SA-V1 | Falling | 615 | 0.003% | -0.304% | -0.097% | 37.724% | ok |
| SA-V1 | Unlabeled | 9 | 0.129% | -0.157% | 0.029% | 44.444% | too few to judge |
| SA-V1 | check | 1144 | buckets sum to total: True | | | | |
| SA-V2 | Rising | 289 | 0.024% | -0.189% | -0.076% | 40.484% | ok |
| SA-V2 | Sideways | 309 | 0.004% | -0.217% | -0.096% | 38.188% | ok |
| SA-V2 | Falling | 763 | 0.033% | -0.170% | -0.067% | 41.284% | ok |
| SA-V2 | Unlabeled | 50 | -0.066% | -0.227% | -0.166% | 36.000% | ok |
| SA-V2 | check | 1411 | buckets sum to total: True | | | | |
| SA-V3 | Rising | 110 | 0.043% | -0.410% | -0.057% | 25.455% | ok |
| SA-V3 | Sideways | 337 | 0.046% | -0.427% | -0.054% | 29.080% | ok |
| SA-V3 | Falling | 702 | 0.012% | -0.325% | -0.088% | 25.356% | ok |
| SA-V3 | Unlabeled | 17 | -0.190% | -0.617% | -0.290% | 11.765% | too few to judge |
| SA-V3 | check | 1166 | buckets sum to total: True | | | | |
| SA-V4 | Rising | 120 | 0.001% | -0.100% | -0.099% | 36.667% | ok |
| SA-V4 | Sideways | 473 | -0.002% | -0.100% | -0.102% | 37.421% | ok |
| SA-V4 | Falling | 1214 | 0.004% | -0.096% | -0.096% | 40.445% | ok |
| SA-V4 | Unlabeled | 31 | -0.095% | -0.188% | -0.195% | 19.355% | ok |
| SA-V4 | check | 1838 | buckets sum to total: True | | | | |
| SA-V6 | Rising | 177 | -0.010% | -0.208% | -0.110% | 38.418% | ok |
| SA-V6 | Sideways | 143 | -0.037% | -0.237% | -0.137% | 36.364% | ok |
| SA-V6 | Falling | 421 | 0.025% | -0.173% | -0.075% | 40.380% | ok |
| SA-V6 | Unlabeled | 24 | 0.005% | -0.198% | -0.095% | 37.500% | too few to judge |
| SA-V6 | check | 765 | buckets sum to total: True | | | | |
| SA-S2-LS | Rising | 100 | 0.001% | -0.066% | -0.099% | 39.000% | ok |
| SA-S2-LS | Sideways | 122 | 0.082% | 0.000% | -0.018% | 35.246% | ok |
| SA-S2-LS | Falling | 160 | 0.023% | -0.035% | -0.077% | 40.000% | ok |
| SA-S2-LS | Unlabeled | 3 | 0.039% | -0.004% | -0.061% | 33.333% | too few to judge |
| SA-S2-LS | check | 385 | buckets sum to total: True | | | | |
| SA-V5-LS | Rising | 51 | 0.002% | -0.069% | -0.098% | 45.098% | ok |
| SA-V5-LS | Sideways | 69 | 0.173% | 0.090% | 0.073% | 37.681% | ok |
| SA-V5-LS | Falling | 90 | 0.059% | -0.001% | -0.041% | 33.333% | ok |
| SA-V5-LS | Unlabeled | 1 | -0.323% | -0.357% | -0.423% | 0.000% | too few to judge |
| SA-V5-LS | check | 211 | buckets sum to total: True | | | | |
| SA-W-4h | Rising | 80 | 0.125% | -0.050% | 0.025% | 48.750% | ok |
| SA-W-4h | Sideways | 56 | 0.048% | -0.180% | -0.052% | 39.286% | ok |
| SA-W-4h | Falling | 126 | -0.017% | -0.206% | -0.117% | 36.508% | ok |
| SA-W-4h | Unlabeled | 9 | -0.438% | -0.622% | -0.538% | 0.000% | too few to judge |
| SA-W-4h | check | 271 | buckets sum to total: True | | | | |
| SA-W-1d | Rising | 6 | -0.368% | -0.437% | -0.468% | 16.667% | too few to judge |
| SA-W-1d | Sideways | 13 | -0.105% | -0.206% | -0.205% | 30.769% | too few to judge |
| SA-W-1d | Falling | 16 | -0.101% | -0.175% | -0.201% | 31.250% | too few to judge |
| SA-W-1d | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-W-1d | check | 35 | buckets sum to total: True | | | | |
| SA-W-1w | Rising | 10 | -0.134% | -0.157% | -0.234% | 40.000% | too few to judge |
| SA-W-1w | Sideways | 6 | -0.138% | -0.165% | -0.238% | 16.667% | too few to judge |
| SA-W-1w | Falling | 3 | 0.377% | 0.353% | 0.277% | 66.667% | too few to judge |
| SA-W-1w | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-W-1w | check | 19 | buckets sum to total: True | | | | |
| SA-F-4h | Rising | 163 | 0.082% | -0.151% | -0.018% | 33.129% | ok |
| SA-F-4h | Sideways | 225 | 0.002% | -0.346% | -0.098% | 21.778% | ok |
| SA-F-4h | Falling | 322 | 0.006% | -0.270% | -0.094% | 26.398% | ok |
| SA-F-4h | Unlabeled | 17 | -0.356% | -0.672% | -0.456% | 5.882% | too few to judge |
| SA-F-4h | check | 727 | buckets sum to total: True | | | | |
| SA-F-1d | Rising | 26 | 0.243% | 0.146% | 0.143% | 53.846% | too few to judge |
| SA-F-1d | Sideways | 52 | -0.014% | -0.128% | -0.114% | 30.769% | ok |
| SA-F-1d | Falling | 57 | -0.155% | -0.257% | -0.255% | 22.807% | ok |
| SA-F-1d | Unlabeled | 1 | -0.500% | -0.586% | -0.600% | 0.000% | too few to judge |
| SA-F-1d | check | 136 | buckets sum to total: True | | | | |
| SA-F-1w | Rising | 3 | -0.199% | -0.247% | -0.299% | 33.333% | too few to judge |
| SA-F-1w | Sideways | 0 | - | - | - | - | too few to judge |
| SA-F-1w | Falling | 0 | - | - | - | - | too few to judge |
| SA-F-1w | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-F-1w | check | 3 | buckets sum to total: True | | | | |
| SA-P-4h | Rising | 242 | -0.035% | -0.194% | -0.135% | 34.711% | ok |
| SA-P-4h | Sideways | 362 | 0.079% | -0.168% | -0.021% | 38.398% | ok |
| SA-P-4h | Falling | 463 | 0.059% | -0.123% | -0.041% | 41.685% | ok |
| SA-P-4h | Unlabeled | 28 | -0.022% | -0.177% | -0.122% | 35.714% | too few to judge |
| SA-P-4h | check | 1095 | buckets sum to total: True | | | | |
| SA-P-1d | Rising | 35 | 0.100% | 0.039% | -0.000% | 48.571% | ok |
| SA-P-1d | Sideways | 53 | 0.083% | 0.001% | -0.017% | 49.057% | ok |
| SA-P-1d | Falling | 67 | 0.111% | 0.046% | 0.011% | 50.746% | ok |
| SA-P-1d | Unlabeled | 2 | 0.125% | 0.080% | 0.025% | 50.000% | too few to judge |
| SA-P-1d | check | 157 | buckets sum to total: True | | | | |
| SA-FM-FULL|BTC | Rising | 12 | -0.222% | -2.114% | -0.322% | 0.000% | too few to judge |
| SA-FM-FULL|BTC | Sideways | 38 | 0.318% | -1.387% | 0.218% | 15.789% | ok |
| SA-FM-FULL|BTC | Falling | 27 | -0.461% | -2.145% | -0.561% | 7.407% | too few to judge |
| SA-FM-FULL|BTC | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|BTC | check | 77 | buckets sum to total: True | | | | |
| SA-FM-FULL|ETH | Rising | 21 | -0.050% | -1.671% | -0.150% | 14.286% | too few to judge |
| SA-FM-FULL|ETH | Sideways | 36 | 0.639% | -1.077% | 0.539% | 25.000% | ok |
| SA-FM-FULL|ETH | Falling | 21 | -0.721% | -2.382% | -0.821% | 0.000% | too few to judge |
| SA-FM-FULL|ETH | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|ETH | check | 78 | buckets sum to total: True | | | | |
| SA-FM-FULL|SOL | Rising | 12 | -0.507% | -2.022% | -0.607% | 16.667% | too few to judge |
| SA-FM-FULL|SOL | Sideways | 26 | -0.639% | -2.278% | -0.739% | 7.692% | too few to judge |
| SA-FM-FULL|SOL | Falling | 42 | -1.059% | -2.662% | -1.159% | 11.905% | ok |
| SA-FM-FULL|SOL | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|SOL | check | 80 | buckets sum to total: True | | | | |
| SA-FM-FULL|BASKET | Rising | 47 | -0.198% | -0.724% | -0.298% | 6.383% | ok |
| SA-FM-FULL|BASKET | Sideways | 111 | 0.004% | -0.530% | -0.096% | 18.018% | ok |
| SA-FM-FULL|BASKET | Falling | 92 | -0.216% | -0.727% | -0.316% | 14.130% | ok |
| SA-FM-FULL|BASKET | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|BASKET | check | 250 | buckets sum to total: True | | | | |

Chart: findings/market-regimes/charts/shorts-futures-SA_regime_split_train.png; per-trade files: results/SA/per-trade-train-*.csv and trades-train-*.csv

## Market conditions, Block B (holdout): Rising / Sideways / Falling (FC-3, descriptive)

## Market conditions (SA, holdout; descriptive only, never a gate)

Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means; 'n < 30' cells are marked too few to judge. Label price sources used: coinbase-snapshot 13514 trades.

| variant | regime | n | mean gross | mean net (Kraken) | mean Binance.US-like | win rate net | judge |
|---|---|---:|---:|---:|---:|---:|---|
| SA-S1 | Rising | 599 | 0.005% | -0.327% | -0.095% | 35.392% | ok |
| SA-S1 | Sideways | 306 | -0.028% | -0.527% | -0.128% | 27.778% | ok |
| SA-S1 | Falling | 142 | -0.053% | -0.616% | -0.153% | 28.169% | ok |
| SA-S1 | Unlabeled | 5 | 0.745% | 0.242% | 0.645% | 60.000% | too few to judge |
| SA-S1 | check | 1052 | buckets sum to total: True | | | | |
| SA-V1 | Rising | 429 | 0.011% | -0.326% | -0.089% | 38.462% | ok |
| SA-V1 | Sideways | 345 | 0.028% | -0.436% | -0.072% | 34.493% | ok |
| SA-V1 | Falling | 353 | 0.081% | -0.349% | -0.019% | 42.493% | ok |
| SA-V1 | Unlabeled | 15 | 0.269% | -0.090% | 0.169% | 53.333% | too few to judge |
| SA-V1 | check | 1142 | buckets sum to total: True | | | | |
| SA-V2 | Rising | 886 | -0.011% | -0.200% | -0.111% | 39.616% | ok |
| SA-V2 | Sideways | 188 | 0.028% | -0.167% | -0.072% | 42.021% | ok |
| SA-V2 | Falling | 168 | -0.030% | -0.284% | -0.130% | 33.333% | ok |
| SA-V2 | Unlabeled | 58 | -0.029% | -0.223% | -0.129% | 36.207% | ok |
| SA-V2 | check | 1300 | buckets sum to total: True | | | | |
| SA-V3 | Rising | 515 | 0.014% | -0.379% | -0.086% | 25.049% | ok |
| SA-V3 | Sideways | 351 | 0.074% | -0.383% | -0.026% | 28.775% | ok |
| SA-V3 | Falling | 311 | 0.103% | -0.322% | 0.003% | 31.511% | ok |
| SA-V3 | Unlabeled | 11 | -0.167% | -0.113% | -0.267% | 36.364% | too few to judge |
| SA-V3 | check | 1188 | buckets sum to total: True | | | | |
| SA-V4 | Rising | 798 | -0.008% | -0.109% | -0.108% | 38.221% | ok |
| SA-V4 | Sideways | 538 | 0.003% | -0.096% | -0.097% | 35.688% | ok |
| SA-V4 | Falling | 532 | 0.014% | -0.087% | -0.086% | 41.541% | ok |
| SA-V4 | Unlabeled | 11 | 0.335% | 0.188% | 0.235% | 72.727% | too few to judge |
| SA-V4 | check | 1879 | buckets sum to total: True | | | | |
| SA-V6 | Rising | 611 | -0.009% | -0.217% | -0.109% | 37.971% | ok |
| SA-V6 | Sideways | 238 | 0.039% | -0.175% | -0.061% | 40.756% | ok |
| SA-V6 | Falling | 446 | 0.030% | -0.180% | -0.070% | 41.480% | ok |
| SA-V6 | Unlabeled | 36 | 0.058% | -0.116% | -0.042% | 44.444% | ok |
| SA-V6 | check | 1331 | buckets sum to total: True | | | | |
| SA-S2-LS | Rising | 229 | 0.032% | -0.029% | -0.068% | 39.301% | ok |
| SA-S2-LS | Sideways | 146 | 0.026% | -0.053% | -0.074% | 31.507% | ok |
| SA-S2-LS | Falling | 206 | 0.007% | -0.057% | -0.093% | 36.408% | ok |
| SA-S2-LS | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-S2-LS | check | 581 | buckets sum to total: True | | | | |
| SA-V5-LS | Rising | 126 | 0.064% | 0.003% | -0.036% | 35.714% | ok |
| SA-V5-LS | Sideways | 78 | 0.030% | -0.047% | -0.070% | 34.615% | ok |
| SA-V5-LS | Falling | 112 | -0.077% | -0.141% | -0.177% | 34.821% | ok |
| SA-V5-LS | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-V5-LS | check | 316 | buckets sum to total: True | | | | |
| SA-W-4h | Rising | 144 | 0.013% | -0.134% | -0.087% | 40.972% | ok |
| SA-W-4h | Sideways | 107 | 0.045% | -0.176% | -0.055% | 43.925% | ok |
| SA-W-4h | Falling | 229 | 0.064% | -0.132% | -0.036% | 43.231% | ok |
| SA-W-4h | Unlabeled | 8 | -0.346% | -0.426% | -0.446% | 12.500% | too few to judge |
| SA-W-4h | check | 488 | buckets sum to total: True | | | | |
| SA-W-1d | Rising | 41 | -0.013% | -0.075% | -0.113% | 39.024% | ok |
| SA-W-1d | Sideways | 37 | 0.034% | -0.043% | -0.066% | 43.243% | ok |
| SA-W-1d | Falling | 33 | -0.111% | -0.178% | -0.211% | 30.303% | ok |
| SA-W-1d | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-W-1d | check | 111 | buckets sum to total: True | | | | |
| SA-W-1w | Rising | 14 | 0.093% | 0.071% | -0.007% | 50.000% | too few to judge |
| SA-W-1w | Sideways | 5 | 0.396% | 0.368% | 0.296% | 80.000% | too few to judge |
| SA-W-1w | Falling | 5 | 0.228% | 0.208% | 0.128% | 60.000% | too few to judge |
| SA-W-1w | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-W-1w | check | 24 | buckets sum to total: True | | | | |
| SA-F-4h | Rising | 358 | 0.040% | -0.180% | -0.060% | 30.726% | ok |
| SA-F-4h | Sideways | 253 | -0.044% | -0.354% | -0.144% | 22.530% | ok |
| SA-F-4h | Falling | 492 | -0.065% | -0.380% | -0.165% | 20.122% | ok |
| SA-F-4h | Unlabeled | 17 | -0.127% | -0.261% | -0.227% | 17.647% | too few to judge |
| SA-F-4h | check | 1120 | buckets sum to total: True | | | | |
| SA-F-1d | Rising | 78 | -0.009% | -0.088% | -0.109% | 30.769% | ok |
| SA-F-1d | Sideways | 82 | 0.145% | 0.026% | 0.045% | 41.463% | ok |
| SA-F-1d | Falling | 90 | -0.004% | -0.092% | -0.104% | 32.222% | ok |
| SA-F-1d | Unlabeled | 1 | 1.644% | 1.539% | 1.544% | 100.000% | too few to judge |
| SA-F-1d | check | 251 | buckets sum to total: True | | | | |
| SA-F-1w | Rising | 30 | 0.004% | -0.028% | -0.096% | 36.667% | ok |
| SA-F-1w | Sideways | 4 | 0.562% | 0.534% | 0.462% | 75.000% | too few to judge |
| SA-F-1w | Falling | 5 | -0.088% | -0.128% | -0.188% | 40.000% | too few to judge |
| SA-F-1w | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-F-1w | check | 39 | buckets sum to total: True | | | | |
| SA-P-4h | Rising | 510 | 0.009% | -0.148% | -0.091% | 38.235% | ok |
| SA-P-4h | Sideways | 404 | 0.049% | -0.148% | -0.051% | 41.337% | ok |
| SA-P-4h | Falling | 691 | 0.015% | -0.189% | -0.085% | 36.469% | ok |
| SA-P-4h | Unlabeled | 28 | 0.261% | 0.157% | 0.161% | 64.286% | too few to judge |
| SA-P-4h | check | 1633 | buckets sum to total: True | | | | |
| SA-P-1d | Rising | 112 | -0.013% | -0.074% | -0.113% | 37.500% | ok |
| SA-P-1d | Sideways | 59 | 0.120% | 0.047% | 0.020% | 52.542% | ok |
| SA-P-1d | Falling | 102 | 0.052% | -0.011% | -0.048% | 42.157% | ok |
| SA-P-1d | Unlabeled | 7 | 0.036% | 0.002% | -0.064% | 42.857% | too few to judge |
| SA-P-1d | check | 280 | buckets sum to total: True | | | | |
| SA-FM-FULL|BTC | Rising | 56 | -0.272% | -1.845% | -0.372% | 3.571% | ok |
| SA-FM-FULL|BTC | Sideways | 35 | -0.458% | -1.930% | -0.558% | 2.857% | ok |
| SA-FM-FULL|BTC | Falling | 29 | -0.180% | -1.725% | -0.280% | 13.793% | too few to judge |
| SA-FM-FULL|BTC | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|BTC | check | 120 | buckets sum to total: True | | | | |
| SA-FM-FULL|ETH | Rising | 67 | 0.158% | -1.326% | 0.058% | 23.881% | ok |
| SA-FM-FULL|ETH | Sideways | 32 | 0.366% | -1.157% | 0.266% | 25.000% | ok |
| SA-FM-FULL|ETH | Falling | 50 | -0.138% | -1.711% | -0.238% | 20.000% | ok |
| SA-FM-FULL|ETH | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|ETH | check | 149 | buckets sum to total: True | | | | |
| SA-FM-FULL|SOL | Rising | 52 | -0.489% | -1.802% | -0.589% | 23.077% | ok |
| SA-FM-FULL|SOL | Sideways | 56 | -0.131% | -1.823% | -0.231% | 14.286% | ok |
| SA-FM-FULL|SOL | Falling | 36 | -0.582% | -2.045% | -0.682% | 8.333% | ok |
| SA-FM-FULL|SOL | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|SOL | check | 144 | buckets sum to total: True | | | | |
| SA-FM-FULL|BASKET | Rising | 173 | -0.038% | -0.538% | -0.138% | 19.653% | ok |
| SA-FM-FULL|BASKET | Sideways | 95 | -0.083% | -0.632% | -0.183% | 13.684% | ok |
| SA-FM-FULL|BASKET | Falling | 98 | -0.100% | -0.600% | -0.200% | 15.306% | ok |
| SA-FM-FULL|BASKET | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|BASKET | check | 366 | buckets sum to total: True | | | | |

Chart: findings/market-regimes/charts/shorts-futures-SA_regime_split_holdout.png; per-trade files: results/SA/per-trade-holdout-*.csv and trades-holdout-*.csv

