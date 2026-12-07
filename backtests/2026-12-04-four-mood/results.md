# four-mood results (BACKTEST ONLY), team-limit book vs 'source as written, not team limits'

Run 2026-12-05 11:45-11:48 MST by the Crypto Backtester executor through the guard (review sha prefix 372c1fd4; CODE LOCK v3 27cb20c9; Amendment 4 d1e2e546). Train (Block A, 2017-01-01 to 2024-01-01 17:00 UTC) ran first; holdout (Block B, to 2026-12-04 00:00 MST) ran once.

**Disclosures on every line below:** survivorship: universe = 2026 survivors; dead/delisted coins absent; long-only results biased upward | block_A: mixed: 2022-01-01..SPLIT seen by five-year work; before 2022 not known to be seen, not verified | block_B: INFORMATION-ONLY / SCREEN: seen by earlier work; nothing is called confirmed | split: SPLIT 2024-01-01 17:00 UTC was moved at 14:16 MST 2026-12-04, after the ten-year lookback outcomes existed | sol: SOL before 2021-06-17 not measured | interim: interim until 2027-01-01 | costs: Coinbase prices, Kraken-cost proxy (one 2026-12-03 depth snapshot) | risk: team limits (Amendment 4): 2% daily stop, 0.5% risk sizing, RANGING R:R >= 1.5 at the fill; source-as-written book (3% kill, full equity) is descriptive only

Verdict wording: SCREEN PASS (viewed window, Coinbase prices / Kraken-cost proxy), FAIL (gates that failed), or INSUFFICIENT SAMPLE (fewer than 100 trades, G1). Nothing is called confirmed. Primary cost row KRK_PF (Kraken fees + measured Kraken spread proxy, 0.70% floor); BUS rows are sensitivity only.

Holm m = 25. DSR is shown at n_trials = 25 and at the cumulative count 330 (floor 314 = highest on PREREG-LOG, raised to 314 - 25 + 41 effective configs evaluated; no --cum-trials was needed because the log's highest count is 314).

## In plain words

- **Train:** 0 of 25 members passed. Members with 100+ train trades: 18. Members with mean net per trade above zero on KRK_PF: 0. Members that cleared the t > 3 screen: 0.
- **Holdout (information only, the train survivor list was empty so no holdout control was computed):** 0 of 25 had mean net above zero on KRK_PF; 0 SCREEN PASS.
- **Team-limit book (scored) vs source as written (descriptive):** the team-limit book uses a 2% daily stop, 0.5% risk per trade sized from the stop, and skips RANGING entries below R:R 1.5. The source-as-written book uses the prompt's own rules: 3% daily kill, full equity per unit, no R:R check. See the side-by-side tables. It has no gate, no p-value, no Holm slot and is not in m; it never rescues a FAIL.

## TRAIN (Block A): team-limit book (scored), row KRK_PF

| member | verdict | trades | win rate | total return | max DD | Sharpe | t_gate | B&H return / Sharpe | Holm p | DSR@25 | DSR@cum | days loss>=2% | controls p_rand / p_shuf |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-FULL|BTC | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 248 | 20.2% | -82.4% | -82.5% | -3.02 | -8.14 | 3332% / 1.06 | 1.000 | 2.63e-27 | 6.48e-42 | 14 | not computed (screen failed) |
| FM-CALM|BTC | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 127 | 24.4% | -41.7% | -42.7% | -1.66 | -4.39 | 3332% / 1.06 | 1.000 | 1.17e-39 | 1.17e-67 | 1 | not computed (screen failed) |
| FM-RANGE|BTC | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 118 | 14.4% | -73.2% | -73.2% | -3.37 | -13.78 | 3332% / 1.06 | 1.000 | 6.76e-242 | 0.00e+00 | 13 | not computed (screen failed) |
| FM-NERV|BTC | INSUFFICIENT SAMPLE (n<100) | 31 | 38.7% | -3.4% | -7.1% | -0.26 | -1.27 | 3332% / 1.06 | 1.000 | 2.94e-24 | 8.17e-48 | 0 | not computed (screen failed) |
| S1+RF|BTC | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 672 | 32.9% | -96.4% | -96.4% | -6.64 | -18.50 | 3332% / 1.06 | 1.000 | 0.00e+00 | 0.00e+00 | 13 | not computed (screen failed) |
| RF-HOLD|BTC | NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% ... | 822 | 20.4% | -100.0% | -100.0% | -4.11 | -10.70 | 3332% / 1.06 | 1.000 | 3.27e-71 | 6.35e-105 | 303 | not computed: NON-COMPLIANT |
| FM-FULL|ETH | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 246 | 25.2% | -73.7% | -75.5% | -2.86 | -6.26 | 14339% / 1.22 | 1.000 | 1.10e-73 | 4.96e-116 | 10 | not computed (screen failed) |
| FM-CALM|ETH | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 110 | 27.3% | -20.1% | -24.0% | -0.80 | -2.54 | 14339% / 1.22 | 1.000 | 4.23e-27 | 6.37e-50 | 0 | not computed (screen failed) |
| FM-RANGE|ETH | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 130 | 22.3% | -67.3% | -68.0% | -2.96 | -10.74 | 14339% / 1.22 | 1.000 | 1.30e-143 | 4.86e-226 | 10 | not computed (screen failed) |
| FM-NERV|ETH | INSUFFICIENT SAMPLE (n<100) | 26 | 30.8% | -4.2% | -7.5% | -0.43 | -1.44 | 14339% / 1.22 | 1.000 | 3.77e-25 | 2.04e-48 | 0 | not computed (screen failed) |
| S1+RF|ETH | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 736 | 44.0% | -88.8% | -88.9% | -4.81 | -10.83 | 14339% / 1.22 | 1.000 | 1.78e-161 | 2.92e-232 | 3 | not computed (screen failed) |
| RF-HOLD|ETH | NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% ... | 817 | 25.3% | -100.0% | -100.0% | -3.70 | -8.71 | 14339% / 1.22 | 1.000 | 2.47e-81 | 2.18e-122 | 399 | not computed: NON-COMPLIANT |
| FM-FULL|SOL | INSUFFICIENT SAMPLE (n<100) | 78 | 15.4% | -43.1% | -43.1% | -4.16 | -7.64 | -33% / 0.42 | 1.000 | 1.04e-60 | 3.86e-89 | 3 | not computed (screen failed) |
| FM-CALM|SOL | INSUFFICIENT SAMPLE (n<100) | 27 | 29.6% | -7.9% | -8.9% | -1.47 | -2.52 | -33% / 0.42 | 1.000 | 1.17e-18 | 1.20e-31 | 0 | not computed (screen failed) |
| FM-RANGE|SOL | INSUFFICIENT SAMPLE (n<100) | 52 | 9.6% | -38.3% | -38.3% | -3.82 | -11.83 | -33% / 0.42 | 1.000 | 1.21e-74 | 1.53e-111 | 3 | not computed (screen failed) |
| FM-NERV|SOL | INSUFFICIENT SAMPLE (n<100) | 7 | 42.9% | -0.7% | -2.3% | -0.27 | -0.83 | -33% / 0.42 | 1.000 | 2.79e-09 | 3.22e-17 | 0 | not computed (screen failed) |
| S1+RF|SOL | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 221 | 39.8% | -46.9% | -47.9% | -2.56 | -6.64 | -33% / 0.42 | 1.000 | 1.38e-80 | 1.69e-129 | 0 | not computed (screen failed) |
| RF-HOLD|SOL | NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% ... | 251 | 27.5% | -98.7% | -98.9% | -3.33 | -3.51 | -33% / 0.42 | 1.000 | 1.07e-23 | 1.22e-35 | 148 | not computed: NON-COMPLIANT |
| FM-FULL|BASKET | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 496 | 21.0% | -87.6% | -88.2% | -3.76 | -11.83 | 9558% / 1.20 | 1.000 | 1.59e-75 | 3.06e-113 | 12 | not computed (screen failed) |
| FM-CALM|BASKET | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 246 | 27.2% | -45.6% | -48.1% | -1.48 | -4.51 | 9558% / 1.20 | 1.000 | 4.26e-34 | 6.86e-59 | 1 | not computed (screen failed) |
| FM-RANGE|BASKET | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 262 | 16.4% | -78.0% | -78.4% | -3.88 | -19.07 | 9558% / 1.20 | 1.000 | 2.00e-215 | 0.00e+00 | 12 | not computed (screen failed) |
| FM-NERV|BASKET | INSUFFICIENT SAMPLE (n<100) | 64 | 35.9% | -8.1% | -12.7% | -0.52 | -2.09 | 9558% / 1.20 | 1.000 | 8.81e-28 | 4.34e-53 | 0 | not computed (screen failed) |
| S1+RF|BASKET | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 1108 | 41.1% | -98.4% | -98.4% | -6.43 | -15.18 | 9558% / 1.20 | 1.000 | 2.20e-261 | 0.00e+00 | 26 | not computed (screen failed) |
| RF-HOLD|BASKET | NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% ... | 968 | 23.1% | -100.0% | -100.0% | -4.68 | -7.99 | 9558% / 1.20 | 1.000 | 1.24e-98 | 3.26e-142 | 230 | not computed: NON-COMPLIANT |
| S2+RF|U27 | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 108 | 38.0% | -5.7% | -9.6% | -0.30 | -0.22 | 5566% / 1.12 | 1.000 | 4.63e-26 | 3.30e-51 | 1 | not computed (screen failed) |

Labels: RF-HOLD rows = 'NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% sizing)' (info-only, Holm p = 1 forced, never a paper candidate on this prereg). FM-CALM, FM-NERV, S2+RF and the CALM/NERVOUS legs of FM-FULL = 'R:R NOT ENFORCED AT ENTRY (trailing exit, no target); no path to paper without a new prereg that adds an entry-time R:R rule'. The total return of RF-HOLD rows is the equity change of the exposure book. Gate letters: G1 n>=100, G2 mean and total net>0, G3 t>3, G4 Holm p<0.05, G5 Sharpe beats B&H, G6 survives 2x fees with a one-bar delay, G7 plateau, G8 walk-forward, G9 DSR>=0.95 at both counts, G10 PBO<0.5. G7-G10 are not computed for members that fail the screen, so they show as failed.

### TRAIN (Block A): cost rows (Kraken primary, BUS sensitivity): mean net per trade / total net USD / t_gate

| member | KRK_PF | KRK_PF_2X_D1 | BUS_TT (sens.) | BUS_TT_2X (sens.) | KRK_MAKER (sens.) | GROSS |
|---|---|---|---|---|---|---|
| FM-FULL|BTC | -0.0152 / -824.5 / -8.14 | -0.0300 / -939.4 / -13.66 | 0.0007 / 124.2 / 0.43 | -0.0001 / -0.5 / -0.03 | -0.0070 / -579.5 / -3.92 | 0.0017 / 286.2 / 1.00 |
| FM-CALM|BTC | -0.0115 / -416.6 / -4.39 | -0.0281 / -716.3 / -9.52 | 0.0053 / 395.4 / 1.84 | 0.0044 / 330.0 / 1.50 | -0.0023 / -43.0 / -0.82 | 0.0063 / 463.9 / 2.17 |
| FM-RANGE|BTC | -0.0182 / -731.7 / -13.78 | -0.0341 / -863.6 / -28.28 | -0.0024 / -199.8 / -1.93 | -0.0032 / -242.7 / -2.48 | -0.0106 / -573.2 / -9.09 | -0.0014 / -126.9 / -1.15 |
| FM-NERV|BTC | -0.0127 / -33.9 / -1.27 | -0.0200 / -81.3 / -1.99 | 0.0030 / 46.5 / 0.30 | 0.0020 / 41.3 / 0.20 | -0.0046 / 6.5 / -0.46 | 0.0039 / 51.7 / 0.39 |
| S1+RF|BTC | -0.0162 / -963.9 / -18.50 | -0.0315 / -988.1 / -28.27 | -0.0003 / 86.2 / -0.35 | -0.0013 / -124.0 / -1.47 | -0.0079 / -799.8 / -9.11 | 0.0007 / 346.8 / 0.73 |
| RF-HOLD|BTC | -0.0065 / -1000.0 / -10.70 | -0.0113 / -1000.0 / -17.51 | -0.0021 / 79.1 / -3.42 | -0.0023 / -461.1 / -3.89 | -0.0042 / -995.4 / -7.05 | -0.0018 / 1160.7 / -2.96 |
| FM-FULL|ETH | -0.0128 / -738.0 / -6.26 | -0.0290 / -902.4 / -12.16 | 0.0026 / 159.3 / 1.36 | 0.0020 / 80.5 / 1.02 | -0.0045 / -451.2 / -2.25 | 0.0033 / 243.8 / 1.70 |
| FM-CALM|ETH | -0.0085 / -201.1 / -2.54 | -0.0244 / -492.0 / -6.88 | 0.0080 / 274.8 / 2.27 | 0.0074 / 251.1 / 2.09 | -0.0000 / 16.6 / -0.01 | 0.0087 / 299.0 / 2.46 |
| FM-RANGE|ETH | -0.0162 / -674.3 / -10.74 | -0.0326 / -835.9 / -18.02 | -0.0009 / -79.8 / -0.62 | -0.0016 / -124.8 / -1.05 | -0.0082 / -455.1 / -5.19 | -0.0003 / -32.5 / -0.18 |
| FM-NERV|ETH | -0.0156 / -42.1 / -1.44 | -0.0265 / -76.4 / -2.30 | 0.0000 / 4.2 / 0.00 | -0.0006 / 2.2 / -0.06 | -0.0076 / -18.6 / -0.70 | 0.0007 / 6.2 / 0.06 |
| S1+RF|ETH | -0.0125 / -887.8 / -10.83 | -0.0292 / -983.0 / -25.29 | 0.0032 / 718.1 / 2.81 | 0.0026 / 530.6 / 2.24 | -0.0044 / -548.4 / -3.80 | 0.0039 / 928.5 / 3.38 |
| RF-HOLD|ETH | -0.0080 / -1000.0 / -8.71 | -0.0127 / -1000.0 / -13.38 | -0.0035 / -522.9 / -3.78 | -0.0036 / -706.7 / -3.99 | -0.0057 / -998.3 / -6.21 | -0.0033 / -223.9 / -3.56 |
| FM-FULL|SOL | -0.0252 / -431.3 / -7.64 | -0.0361 / -577.3 / -7.80 | -0.0089 / -150.8 / -2.76 | -0.0095 / -161.8 / -2.92 | -0.0156 / -282.0 / -4.72 | -0.0069 / -110.9 / -2.02 |
| FM-CALM|SOL | -0.0162 / -79.3 / -2.52 | -0.0380 / -168.5 / -8.10 | -0.0006 / 8.8 / -0.09 | -0.0013 / 4.7 / -0.20 | -0.0082 / -35.0 / -1.27 | 0.0001 / 13.0 / 0.02 |
| FM-RANGE|SOL | -0.0266 / -382.8 / -11.83 | -0.0424 / -580.5 / -24.08 | -0.0116 / -170.2 / -5.40 | -0.0127 / -195.5 / -6.18 | -0.0192 / -286.3 / -8.80 | -0.0108 / -157.9 / -5.02 |
| FM-NERV|SOL | -0.0232 / -7.3 / -0.83 | -0.0055 / -1.1 / -0.13 | -0.0077 / 0.5 / -0.27 | -0.0084 / 0.2 / -0.30 | -0.0153 / -3.3 / -0.54 | -0.0070 / 0.9 / -0.25 |
| S1+RF|SOL | -0.0154 / -468.8 / -6.64 | -0.0316 / -731.7 / -14.10 | 0.0002 / 18.2 / 0.09 | -0.0005 / -11.0 / -0.21 | -0.0074 / -258.2 / -3.18 | 0.0009 / 48.2 / 0.38 |
| RF-HOLD|SOL | -0.0061 / -987.1 / -3.51 | -0.0101 / -999.6 / -5.76 | -0.0018 / -506.4 / -1.04 | -0.0020 / -580.7 / -1.15 | -0.0039 / -916.3 / -2.25 | -0.0016 / -419.0 / -0.93 |
| FM-FULL|BASKET | -0.0160 / -876.0 / -11.83 | -0.0301 / -962.7 / -18.29 | -0.0003 / 39.3 / -0.26 | -0.0009 / -43.7 / -0.68 | -0.0072 / -641.2 / -5.29 | 0.0005 / 219.6 / 0.41 |
| FM-CALM|BASKET | -0.0096 / -455.7 / -4.51 | -0.0258 / -779.8 / -10.94 | 0.0059 / 585.4 / 2.56 | 0.0051 / 495.1 / 2.21 | -0.0017 / -75.7 / -0.83 | 0.0067 / 681.1 / 2.92 |
| FM-RANGE|BASKET | -0.0184 / -781.0 / -19.07 | -0.0345 / -893.8 / -31.52 | -0.0033 / -252.6 / -3.37 | -0.0045 / -334.4 / -4.62 | -0.0108 / -622.7 / -10.54 | -0.0026 / -196.5 / -2.64 |
| FM-NERV|BASKET | -0.0150 / -81.1 / -2.09 | -0.0222 / -130.8 / -2.76 | 0.0006 / 36.9 / 0.08 | -0.0002 / 30.2 / -0.03 | -0.0070 / -22.3 / -0.97 | 0.0014 / 43.6 / 0.20 |
| S1+RF|BASKET | -0.0129 / -983.8 / -15.18 | -0.0296 / -989.6 / -22.95 | 0.0014 / 930.6 / 1.79 | 0.0006 / 367.0 / 0.81 | -0.0063 / -926.2 / -8.75 | 0.0022 / 1746.1 / 2.83 |
| RF-HOLD|BASKET | -0.0064 / -999.9 / -7.99 | -0.0101 / -1000.0 / -12.38 | -0.0029 / -214.3 / -3.61 | -0.0031 / -498.0 / -3.84 | -0.0046 / -989.2 / -5.75 | -0.0027 / 229.7 / -3.39 |
| S2+RF|U27 | -0.0030 / -57.0 / -0.22 | -0.0197 / -121.3 / -1.54 | 0.0127 / 13.1 / 0.75 | 0.0119 / 9.1 / 0.70 | 0.0051 / -21.7 / 0.30 | 0.0136 / 17.0 / 0.80 |

### TRAIN (Block A): S1+RF long and short separately (KRK_PF; short side has no borrow/funding cost and cannot be done on US spot)

| member | long n | long mean net | long total net USD | short n | short mean net | short total net USD | label |
|---|---|---|---|---|---|---|---|
| S1+RF|BTC | 393 | -0.0159 | -634.0 | 279 | -0.0167 | -329.9 | SCREEN (shorts unmeasured) |
| S1+RF|ETH | 400 | -0.0116 | -495.3 | 336 | -0.0135 | -392.4 | SCREEN (shorts unmeasured) |
| S1+RF|SOL | 110 | -0.0155 | -233.3 | 111 | -0.0152 | -235.5 | SCREEN (shorts unmeasured) |
| S1+RF|BASKET | 648 | -0.0122 | -645.6 | 460 | -0.0140 | -338.2 | SCREEN (shorts unmeasured) |

### TRAIN (Block A): RF-HOLD (NON-COMPLIANT SCREEN) worst segment, 1st-percentile segment, max drawdown

| member | segments | worst segment | 1st pct segment | max DD |
|---|---|---|---|---|
| RF-HOLD|BTC | 822 | -14.06% | -10.07% | -100.0% |
| RF-HOLD|ETH | 817 | -20.70% | -11.73% | -100.0% |
| RF-HOLD|SOL | 251 | -16.23% | -14.07% | -98.9% |
| RF-HOLD|BASKET | 968 | -12.80% | -8.06% | -100.0% |

### TRAIN (Block A): entry risk (0.5% sizing) and R-multiples, FM variants (KRK_PF)

| member | median risk | max risk | share cut by cap | share below 1 unit | sub | n | mean win R | mean loss R | payoff | exit shares | median cost in R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-FULL|BTC | 0.500% | 0.500% | 0.940 | 0.940 | CALM | 107 | 2.69 | -0.81 | 3.31 | stop 0.36, trail 0.64 | 1.09 |
| FM-FULL|BTC | 0.500% | 0.500% | 0.940 | 0.940 | NERV | 23 | 1.99 | -0.87 | 2.30 | stop 0.48, time 0.04, trail 0.48 | 0.40 |
| FM-FULL|BTC | 0.500% | 0.500% | 0.940 | 0.940 | RANGE | 118 | 2.17 | -0.98 | 2.22 | kill_flatten 0.03, stop 0.73, target 0.23, time 0.01 | 2.05 |
| FM-CALM|BTC | 0.500% | 0.500% | 1.000 | 1.000 | CALM | 127 | 2.16 | -0.83 | 2.59 | stop 0.36, trail 0.64 | 1.09 |
| FM-RANGE|BTC | 0.500% | 0.500% | 0.873 | 0.873 | RANGE | 118 | 2.16 | -0.97 | 2.22 | kill_flatten 0.04, stop 0.73, target 0.22, time 0.01 | 1.97 |
| FM-NERV|BTC | 0.500% | 0.500% | 1.000 | 1.000 | NERV | 31 | 2.23 | -0.86 | 2.58 | stop 0.39, time 0.03, trail 0.58 | 0.49 |
| FM-FULL|ETH | 0.500% | 0.500% | 0.955 | 0.955 | CALM | 101 | 2.10 | -0.78 | 2.70 | kill_flatten 0.01, stop 0.27, trail 0.72 | 0.80 |
| FM-FULL|ETH | 0.500% | 0.500% | 0.955 | 0.955 | NERV | 20 | 1.38 | -0.80 | 1.72 | stop 0.30, trail 0.70 | 0.35 |
| FM-FULL|ETH | 0.500% | 0.500% | 0.955 | 0.955 | RANGE | 125 | 2.28 | -0.99 | 2.30 | kill_flatten 0.02, stop 0.71, target 0.24, time 0.02 | 1.57 |
| FM-CALM|ETH | 0.500% | 0.500% | 1.000 | 1.000 | CALM | 110 | 2.08 | -0.77 | 2.69 | kill_flatten 0.01, stop 0.28, trail 0.71 | 0.79 |
| FM-RANGE|ETH | 0.500% | 0.500% | 0.931 | 0.931 | RANGE | 130 | 2.19 | -0.99 | 2.21 | kill_flatten 0.03, stop 0.69, target 0.24, time 0.04 | 1.54 |
| FM-NERV|ETH | 0.500% | 0.500% | 1.000 | 1.000 | NERV | 26 | 1.21 | -0.79 | 1.52 | stop 0.31, trail 0.69 | 0.36 |
| FM-FULL|SOL | 0.500% | 0.500% | 0.987 | 0.987 | CALM | 19 | 1.57 | -0.72 | 2.19 | stop 0.42, trail 0.58 | 0.74 |
| FM-FULL|SOL | 0.500% | 0.500% | 0.987 | 0.987 | NERV | 6 | 1.39 | -0.77 | 1.81 | stop 0.33, trail 0.67 | 0.22 |
| FM-FULL|SOL | 0.500% | 0.500% | 0.987 | 0.987 | RANGE | 53 | 2.61 | -1.00 | 2.61 | stop 0.87, target 0.13 | 1.15 |
| FM-CALM|SOL | 0.500% | 0.500% | 1.000 | 1.000 | CALM | 27 | 1.74 | -0.72 | 2.42 | stop 0.41, trail 0.59 | 0.69 |
| FM-RANGE|SOL | 0.500% | 0.500% | 0.981 | 0.981 | RANGE | 52 | 2.46 | -0.99 | 2.50 | kill_flatten 0.02, stop 0.87, target 0.12 | 1.19 |
| FM-NERV|SOL | 0.500% | 0.500% | 1.000 | 1.000 | NERV | 7 | 1.09 | -0.77 | 1.41 | stop 0.29, trail 0.71 | 0.22 |
| FM-FULL|BASKET | 0.485% | 0.500% | 0.480 | 0.490 | CALM | 220 | 2.07 | -0.78 | 2.66 | kill_flatten 0.01, stop 0.31, trail 0.67 | 0.88 |
| FM-FULL|BASKET | 0.485% | 0.500% | 0.480 | 0.490 | NERV | 42 | 1.61 | -0.86 | 1.87 | stop 0.45, trail 0.55 | 0.36 |
| FM-FULL|BASKET | 0.485% | 0.500% | 0.480 | 0.490 | RANGE | 234 | 2.33 | -0.99 | 2.36 | kill_flatten 0.02, stop 0.75, target 0.20, time 0.03 | 1.63 |
| FM-CALM|BASKET | 0.500% | 0.500% | 0.695 | 0.683 | CALM | 246 | 2.28 | -0.77 | 2.94 | kill_flatten 0.02, stop 0.31, trail 0.67 | 0.89 |
| FM-RANGE|BASKET | 0.330% | 0.500% | 0.195 | 0.202 | RANGE | 262 | 2.23 | -0.97 | 2.29 | kill_flatten 0.05, stop 0.73, target 0.21, time 0.01 | 1.66 |
| FM-NERV|BASKET | 0.500% | 0.500% | 0.766 | 1.000 | NERV | 64 | 1.66 | -0.83 | 2.01 | stop 0.34, time 0.02, trail 0.64 | 0.40 |

## TRAIN (Block A): team-limit book vs 'source as written, not team limits' (FM variants, row KRK_PF), side by side

In plain words: the left block is the scored team-limit book (2% daily stop, 0.5% risk per trade, RANGING skipped under R:R 1.5). The right block is the same entries under the prompt's own rules (3% daily kill, full equity per unit, no R:R check). The right block is descriptive only: no gate, no Holm slot, not in m.

| member | team limit: n | win | total return | max DD | Sharpe | t | days loss>=2% | source as written, not team limits: n | win | total return | max DD | Sharpe | t | days loss>=2% | max entry risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-FULL|BTC | 248 | 20.2% | -82.4% | -82.5% | -3.02 | -8.14 | 14 | 207 | 17.4% | -95.1% | -95.2% | -2.84 | -8.48 | 115 | 3.48% |
| FM-CALM|BTC | 127 | 24.4% | -41.7% | -42.7% | -1.66 | -4.39 | 1 | 107 | 23.4% | -67.7% | -69.1% | -1.15 | -3.26 | 57 | 3.48% |
| FM-RANGE|BTC | 118 | 14.4% | -73.2% | -73.2% | -3.37 | -13.78 | 13 | 118 | 15.3% | -87.7% | -87.7% | -3.14 | -13.37 | 68 | 2.20% |
| FM-NERV|BTC | 31 | 38.7% | -3.4% | -7.1% | -0.26 | -1.27 | 0 | 31 | 38.7% | -17.6% | -26.6% | -0.44 | -1.20 | 15 | 3.23% |
| FM-FULL|ETH | 246 | 25.2% | -73.7% | -75.5% | -2.86 | -6.26 | 10 | 198 | 23.2% | -91.9% | -93.8% | -2.07 | -5.91 | 118 | 6.00% |
| FM-CALM|ETH | 110 | 27.3% | -20.1% | -24.0% | -0.80 | -2.54 | 0 | 86 | 26.7% | -55.8% | -64.1% | -0.80 | -2.24 | 55 | 3.20% |
| FM-RANGE|ETH | 130 | 22.3% | -67.3% | -68.0% | -2.96 | -10.74 | 10 | 118 | 17.8% | -87.6% | -88.0% | -2.86 | -11.37 | 78 | 2.65% |
| FM-NERV|ETH | 26 | 30.8% | -4.2% | -7.5% | -0.43 | -1.44 | 0 | 26 | 26.9% | -21.3% | -31.2% | -0.54 | -1.62 | 13 | 6.00% |
| FM-FULL|SOL | 78 | 15.4% | -43.1% | -43.1% | -4.16 | -7.64 | 3 | 63 | 14.3% | -76.5% | -76.5% | -3.89 | -9.15 | 44 | 5.36% |
| FM-CALM|SOL | 27 | 29.6% | -7.9% | -8.9% | -1.47 | -2.52 | 0 | 22 | 22.7% | -27.8% | -30.3% | -1.47 | -2.16 | 10 | 3.70% |
| FM-RANGE|SOL | 52 | 9.6% | -38.3% | -38.3% | -3.82 | -11.83 | 3 | 50 | 10.0% | -72.2% | -72.2% | -3.83 | -11.43 | 37 | 3.18% |
| FM-NERV|SOL | 7 | 42.9% | -0.7% | -2.3% | -0.27 | -0.83 | 0 | 7 | 42.9% | -4.0% | -13.5% | -0.23 | -0.44 | 5 | 5.36% |
| FM-FULL|BASKET | 496 | 21.0% | -87.6% | -88.2% | -3.76 | -11.83 | 12 | 504 | 21.4% | -91.8% | -92.5% | -3.62 | -11.50 | 29 | 2.00% |
| FM-CALM|BASKET | 246 | 27.2% | -45.6% | -48.1% | -1.48 | -4.51 | 1 | 237 | 27.8% | -52.7% | -55.9% | -1.41 | -4.11 | 9 | 1.24% |
| FM-RANGE|BASKET | 262 | 16.4% | -78.0% | -78.4% | -3.88 | -19.07 | 12 | 258 | 15.5% | -80.8% | -81.1% | -3.93 | -18.23 | 17 | 1.13% |
| FM-NERV|BASKET | 64 | 35.9% | -8.1% | -12.7% | -0.52 | -2.09 | 0 | 63 | 34.9% | -15.0% | -20.5% | -0.69 | -2.10 | 1 | 2.00% |

## HOLDOUT (Block B, INFORMATION-ONLY, run once): team-limit book (scored), row KRK_PF

| member | verdict | trades | win rate | total return | max DD | Sharpe | t_gate | B&H return / Sharpe | Holm p | DSR@25 | DSR@cum | days loss>=2% | controls p_rand / p_shuf |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-FULL|BTC | FAIL (G2,G3,G4,G5,G6) | 100 | 8.0% | -68.3% | -68.4% | -5.07 | -15.06 | 18% / 0.36 | 1.000 | 4.38e-197 | 2.87e-295 | 8 | not computed (not a train survivor) |
| FM-CALM|BTC | INSUFFICIENT SAMPLE (n<100) | 42 | 2.4% | -36.2% | -36.4% | -3.43 | -18.33 | 18% / 0.36 | 1.000 | 2.28e-141 | 4.50e-227 | 1 | not computed (not a train survivor) |
| FM-RANGE|BTC | INSUFFICIENT SAMPLE (n<100) | 55 | 9.1% | -54.6% | -54.6% | -4.04 | -18.04 | 18% / 0.36 | 1.000 | 7.04e-191 | 2.88e-298 | 9 | not computed (not a train survivor) |
| FM-NERV|BTC | INSUFFICIENT SAMPLE (n<100) | 12 | 8.3% | -6.4% | -6.7% | -1.39 | -3.19 | 18% / 0.36 | 1.000 | 7.17e-32 | 2.97e-57 | 0 | not computed (not a train survivor) |
| S1+RF|BTC | FAIL (G2,G3,G4,G5,G6) | 353 | 21.2% | -89.0% | -89.0% | -8.32 | -20.95 | 18% / 0.36 | 1.000 | 0.00e+00 | 0.00e+00 | 12 | not computed (not a train survivor) |
| RF-HOLD|BTC | NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% ... | 356 | 17.4% | -99.5% | -99.5% | -7.19 | -7.84 | 18% / 0.36 | 1.000 | 1.21e-93 | 6.47e-131 | 108 | not computed: NON-COMPLIANT |
| FM-FULL|ETH | INSUFFICIENT SAMPLE (n<100) | 92 | 21.7% | -51.6% | -51.6% | -3.56 | -8.33 | -34% / 0.12 | 1.000 | 9.39e-91 | 2.08e-144 | 4 | not computed (not a train survivor) |
| FM-CALM|ETH | INSUFFICIENT SAMPLE (n<100) | 32 | 15.6% | -17.4% | -17.4% | -1.96 | -4.77 | -34% / 0.12 | 1.000 | 6.73e-34 | 2.03e-58 | 0 | not computed (not a train survivor) |
| FM-RANGE|ETH | INSUFFICIENT SAMPLE (n<100) | 62 | 24.2% | -44.6% | -44.6% | -3.40 | -7.77 | -34% / 0.12 | 1.000 | 7.71e-123 | 1.54e-197 | 4 | not computed (not a train survivor) |
| FM-NERV|ETH | INSUFFICIENT SAMPLE (n<100) | 7 | 28.6% | -2.6% | -3.9% | -0.82 | -2.31 | -34% / 0.12 | 1.000 | 1.01e-22 | 1.81e-42 | 0 | not computed (not a train survivor) |
| S1+RF|ETH | FAIL (G2,G3,G4,G5,G6) | 314 | 39.5% | -74.8% | -74.8% | -6.49 | -11.21 | -34% / 0.12 | 1.000 | 7.09e-157 | 3.58e-224 | 2 | not computed (not a train survivor) |
| RF-HOLD|ETH | NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% ... | 370 | 23.0% | -99.5% | -99.6% | -5.25 | -5.51 | -34% / 0.12 | 1.000 | 1.94e-53 | 8.14e-79 | 145 | not computed: NON-COMPLIANT |
| FM-FULL|SOL | FAIL (G2,G3,G4,G5,G6) | 109 | 18.3% | -57.5% | -57.5% | -4.38 | -9.11 | -38% / 0.19 | 1.000 | 1.75e-129 | 5.80e-199 | 7 | not computed (not a train survivor) |
| FM-CALM|SOL | INSUFFICIENT SAMPLE (n<100) | 41 | 14.6% | -21.7% | -22.2% | -2.53 | -8.62 | -38% / 0.19 | 1.000 | 3.99e-41 | 1.47e-68 | 0 | not computed (not a train survivor) |
| FM-RANGE|SOL | INSUFFICIENT SAMPLE (n<100) | 66 | 16.7% | -49.8% | -49.8% | -3.78 | -9.95 | -38% / 0.19 | 1.000 | 5.59e-162 | 5.06e-256 | 9 | not computed (not a train survivor) |
| FM-NERV|SOL | INSUFFICIENT SAMPLE (n<100) | 8 | 25.0% | -1.9% | -3.4% | -0.60 | -1.12 | -38% / 0.19 | 1.000 | 2.12e-16 | 7.20e-31 | 0 | not computed (not a train survivor) |
| S1+RF|SOL | FAIL (G2,G3,G4,G5,G6) | 319 | 36.1% | -73.2% | -73.2% | -6.38 | -10.94 | -38% / 0.19 | 1.000 | 7.37e-135 | 3.34e-193 | 1 | not computed (not a train survivor) |
| RF-HOLD|SOL | NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% ... | 343 | 28.0% | -99.4% | -99.4% | -4.21 | -5.37 | -38% / 0.19 | 1.000 | 2.16e-56 | 1.21e-86 | 165 | not computed: NON-COMPLIANT |
| FM-FULL|BASKET | FAIL (G2,G3,G4,G5,G6) | 246 | 15.9% | -74.0% | -74.0% | -5.78 | -14.73 | -18% / 0.17 | 1.000 | 3.64e-127 | 1.67e-185 | 2 | not computed (not a train survivor) |
| FM-CALM|BASKET | INSUFFICIENT SAMPLE (n<100) | 97 | 11.3% | -43.3% | -43.7% | -3.73 | -13.50 | -18% / 0.17 | 1.000 | 1.01e-87 | 2.08e-138 | 1 | not computed (not a train survivor) |
| FM-RANGE|BASKET | FAIL (G2,G3,G4,G5,G6) | 157 | 12.1% | -63.5% | -63.5% | -5.24 | -19.43 | -18% / 0.17 | 1.000 | 5.09e-220 | 0.00e+00 | 5 | not computed (not a train survivor) |
| FM-NERV|BASKET | INSUFFICIENT SAMPLE (n<100) | 27 | 18.5% | -8.9% | -11.7% | -1.45 | -3.30 | -18% / 0.17 | 1.000 | 2.14e-27 | 8.98e-49 | 0 | not computed (not a train survivor) |
| S1+RF|BASKET | FAIL (G2,G3,G4,G5,G6) | 768 | 31.8% | -98.1% | -98.1% | -9.46 | -19.22 | -18% / 0.17 | 1.000 | 4.68e-257 | 0.00e+00 | 56 | not computed (not a train survivor) |
| RF-HOLD|BASKET | NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% ... | 412 | 18.0% | -99.5% | -99.5% | -6.77 | -7.06 | -18% / 0.17 | 1.000 | 2.22e-85 | 1.21e-120 | 102 | not computed: NON-COMPLIANT |
| S2+RF|U27 | FAIL (G2,G3,G4,G5,G6) | 147 | 36.1% | -5.9% | -14.3% | -0.37 | -1.60 | -22% / 0.13 | 1.000 | 9.41e-19 | 2.15e-36 | 0 | not computed (not a train survivor) |

Labels: RF-HOLD rows = 'NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% sizing)' (info-only, Holm p = 1 forced, never a paper candidate on this prereg). FM-CALM, FM-NERV, S2+RF and the CALM/NERVOUS legs of FM-FULL = 'R:R NOT ENFORCED AT ENTRY (trailing exit, no target); no path to paper without a new prereg that adds an entry-time R:R rule'. The total return of RF-HOLD rows is the equity change of the exposure book. Gate letters: G1 n>=100, G2 mean and total net>0, G3 t>3, G4 Holm p<0.05, G5 Sharpe beats B&H, G6 survives 2x fees with a one-bar delay, G7 plateau, G8 walk-forward, G9 DSR>=0.95 at both counts, G10 PBO<0.5. G7-G10 are not computed for members that fail the screen, so they show as failed.

### HOLDOUT (Block B, INFORMATION-ONLY, run once): cost rows (Kraken primary, BUS sensitivity): mean net per trade / total net USD / t_gate

| member | KRK_PF | KRK_PF_2X_D1 | BUS_TT (sens.) | BUS_TT_2X (sens.) | KRK_MAKER (sens.) | GROSS |
|---|---|---|---|---|---|---|
| FM-FULL|BTC | -0.0187 / -682.7 / -15.06 | -0.0346 / -770.4 / -22.25 | -0.0038 / -225.6 / -3.34 | -0.0046 / -255.2 / -3.86 | -0.0112 / -507.2 / -9.34 | -0.0024 / -149.8 / -2.12 |
| FM-CALM|BTC | -0.0214 / -362.2 / -18.33 | -0.0350 / -498.7 / -23.04 | -0.0046 / -98.6 / -3.62 | -0.0056 / -118.8 / -4.38 | -0.0123 / -239.2 / -9.65 | -0.0037 / -78.0 / -2.86 |
| FM-RANGE|BTC | -0.0188 / -546.0 / -18.04 | -0.0330 / -645.4 / -19.54 | -0.0027 / -127.4 / -2.37 | -0.0036 / -168.5 / -3.24 | -0.0103 / -382.6 / -9.03 | -0.0017 / -84.3 / -1.51 |
| FM-NERV|BTC | -0.0262 / -63.8 / -3.19 | -0.0428 / -102.3 / -5.34 | -0.0107 / -26.0 / -1.29 | -0.0117 / -28.4 / -1.41 | -0.0183 / -44.6 / -2.21 | -0.0097 / -23.6 / -1.18 |
| S1+RF|BTC | -0.0165 / -889.7 / -20.95 | -0.0336 / -979.8 / -39.17 | -0.0009 / -75.5 / -1.15 | -0.0019 / -190.1 / -2.38 | -0.0085 / -673.4 / -10.80 | 0.0001 / 55.3 / 0.08 |
| RF-HOLD|BTC | -0.0053 / -994.8 / -7.84 | -0.0101 / -1000.0 / -13.48 | -0.0006 / -164.5 / -0.93 | -0.0009 / -390.4 / -1.39 | -0.0029 / -929.7 / -4.43 | -0.0003 / 145.1 / -0.45 |
| FM-FULL|ETH | -0.0155 / -516.0 / -8.33 | -0.0314 / -649.6 / -14.59 | -0.0004 / -18.2 / -0.21 | -0.0014 / -69.4 / -0.83 | -0.0085 / -331.0 / -4.84 | 0.0003 / 18.0 / 0.18 |
| FM-CALM|ETH | -0.0148 / -174.5 / -4.77 | -0.0250 / -231.6 / -7.23 | 0.0019 / 14.1 / 0.53 | 0.0000 / -11.5 / 0.00 | -0.0069 / -91.7 / -2.21 | 0.0026 / 22.3 / 0.72 |
| FM-RANGE|ETH | -0.0149 / -446.5 / -7.77 | -0.0314 / -578.3 / -13.32 | 0.0002 / -15.9 / 0.13 | -0.0004 / -43.3 / -0.23 | -0.0070 / -273.8 / -3.87 | 0.0009 / 12.2 / 0.49 |
| FM-NERV|ETH | -0.0268 / -25.8 / -2.31 | -0.0428 / -41.8 / -3.58 | -0.0112 / -9.7 / -0.96 | -0.0119 / -10.4 / -1.02 | -0.0188 / -17.6 / -1.62 | -0.0106 / -9.0 / -0.91 |
| S1+RF|ETH | -0.0138 / -747.5 / -11.21 | -0.0298 / -938.5 / -23.77 | 0.0018 / 72.1 / 1.42 | 0.0011 / 8.5 / 0.91 | -0.0058 / -471.9 / -4.71 | 0.0025 / 139.8 / 1.94 |
| RF-HOLD|ETH | -0.0051 / -995.5 / -5.51 | -0.0101 / -1000.0 / -10.23 | -0.0002 / -65.7 / -0.18 | -0.0004 / -253.7 / -0.41 | -0.0026 / -930.3 / -2.84 | 0.0000 / 169.8 / 0.05 |
| FM-FULL|SOL | -0.0193 / -574.5 / -9.11 | -0.0341 / -724.3 / -15.85 | -0.0033 / -143.6 / -1.73 | -0.0039 / -165.4 / -2.01 | -0.0117 / -432.6 / -6.25 | -0.0026 / -111.4 / -1.37 |
| FM-CALM|SOL | -0.0228 / -216.9 / -8.62 | -0.0383 / -350.6 / -18.52 | -0.0073 / -70.6 / -2.86 | -0.0080 / -78.3 / -3.13 | -0.0153 / -149.1 / -5.79 | -0.0066 / -62.9 / -2.59 |
| FM-RANGE|SOL | -0.0194 / -498.3 / -9.95 | -0.0316 / -655.3 / -13.42 | -0.0015 / -98.8 / -0.75 | -0.0022 / -125.5 / -1.11 | -0.0098 / -325.8 / -4.77 | -0.0008 / -71.3 / -0.39 |
| FM-NERV|SOL | -0.0218 / -18.5 / -1.12 | -0.0273 / -28.3 / -1.23 | -0.0062 / -3.4 / -0.32 | -0.0069 / -4.1 / -0.35 | -0.0138 / -10.8 / -0.71 | -0.0055 / -2.8 / -0.28 |
| S1+RF|SOL | -0.0176 / -731.6 / -10.94 | -0.0333 / -917.8 / -20.30 | -0.0020 / -103.4 / -1.25 | -0.0027 / -150.4 / -1.68 | -0.0096 / -501.5 / -5.97 | -0.0013 / -53.8 / -0.81 |
| RF-HOLD|SOL | -0.0050 / -994.2 / -5.37 | -0.0100 / -1000.0 / -9.73 | -0.0004 / -163.4 / -0.45 | -0.0006 / -330.5 / -0.68 | -0.0027 / -926.0 / -2.93 | -0.0002 / 45.4 / -0.22 |
| FM-FULL|BASKET | -0.0180 / -739.7 / -14.73 | -0.0334 / -836.7 / -26.03 | -0.0027 / -211.0 / -2.69 | -0.0045 / -298.3 / -4.75 | -0.0113 / -612.3 / -10.33 | -0.0018 / -140.5 / -1.78 |
| FM-CALM|BASKET | -0.0196 / -433.0 / -13.50 | -0.0331 / -600.6 / -18.66 | -0.0038 / -117.8 / -2.51 | -0.0048 / -150.3 / -3.31 | -0.0113 / -308.7 / -7.40 | -0.0030 / -93.9 / -2.02 |
| FM-RANGE|BASKET | -0.0194 / -634.9 / -19.43 | -0.0311 / -710.5 / -21.12 | -0.0015 / -97.0 / -1.42 | -0.0022 / -141.5 / -2.15 | -0.0088 / -410.3 / -7.88 | -0.0007 / -50.2 / -0.69 |
| FM-NERV|BASKET | -0.0250 / -88.6 / -3.30 | -0.0374 / -136.8 / -4.51 | -0.0095 / -31.6 / -1.24 | -0.0103 / -34.7 / -1.35 | -0.0171 / -59.8 / -2.24 | -0.0087 / -28.5 / -1.14 |
| S1+RF|BASKET | -0.0157 / -981.1 / -19.22 | -0.0324 / -988.2 / -29.20 | -0.0004 / -75.1 / -0.49 | -0.0011 / -271.7 / -1.58 | -0.0081 / -903.9 / -11.22 | 0.0004 / 174.5 / 0.48 |
| RF-HOLD|BASKET | -0.0050 / -994.6 / -7.06 | -0.0101 / -1000.0 / -12.78 | -0.0003 / -81.7 / -0.42 | -0.0005 / -287.8 / -0.77 | -0.0026 / -924.5 / -3.80 | -0.0000 / 183.8 / -0.07 |
| S2+RF|U27 | -0.0154 / -62.6 / -1.60 | -0.0154 / -117.3 / -0.98 | 0.0002 / 38.8 / 0.02 | -0.0007 / 33.0 / -0.07 | -0.0074 / -11.9 / -0.77 | 0.0011 / 44.6 / 0.08 |

### HOLDOUT (Block B, INFORMATION-ONLY, run once): S1+RF long and short separately (KRK_PF; short side has no borrow/funding cost and cannot be done on US spot)

| member | long n | long mean net | long total net USD | short n | short mean net | short total net USD | label |
|---|---|---|---|---|---|---|---|
| S1+RF|BTC | 187 | -0.0165 | -493.4 | 166 | -0.0164 | -396.3 | SCREEN (shorts unmeasured) |
| S1+RF|ETH | 174 | -0.0151 | -474.8 | 140 | -0.0121 | -272.7 | SCREEN (shorts unmeasured) |
| S1+RF|SOL | 164 | -0.0204 | -443.2 | 155 | -0.0145 | -288.4 | SCREEN (shorts unmeasured) |
| S1+RF|BASKET | 414 | -0.0170 | -594.0 | 354 | -0.0142 | -387.1 | SCREEN (shorts unmeasured) |

### HOLDOUT (Block B, INFORMATION-ONLY, run once): RF-HOLD (NON-COMPLIANT SCREEN) worst segment, 1st-percentile segment, max drawdown

| member | segments | worst segment | 1st pct segment | max DD |
|---|---|---|---|---|
| RF-HOLD|BTC | 356 | -9.99% | -7.34% | -99.5% |
| RF-HOLD|ETH | 370 | -11.75% | -8.03% | -99.6% |
| RF-HOLD|SOL | 343 | -13.75% | -9.51% | -99.4% |
| RF-HOLD|BASKET | 412 | -9.85% | -7.82% | -99.5% |

### HOLDOUT (Block B, INFORMATION-ONLY, run once): entry risk (0.5% sizing) and R-multiples, FM variants (KRK_PF)

| member | median risk | max risk | share cut by cap | share below 1 unit | sub | n | mean win R | mean loss R | payoff | exit shares | median cost in R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-FULL|BTC | 0.500% | 0.500% | 0.860 | 0.850 | CALM | 39 | 0.60 | -0.80 | 0.75 | kill_flatten 0.03, stop 0.46, trail 0.51 | 1.43 |
| FM-FULL|BTC | 0.500% | 0.500% | 0.860 | 0.850 | NERV | 6 | 1.18 | -0.80 | 1.48 | stop 0.33, trail 0.67 | 0.68 |
| FM-FULL|BTC | 0.500% | 0.500% | 0.860 | 0.850 | RANGE | 55 | 1.81 | -0.98 | 1.85 | kill_flatten 0.02, stop 0.75, target 0.18, time 0.05 | 2.20 |
| FM-CALM|BTC | 0.500% | 0.500% | 0.952 | 0.952 | CALM | 42 | 0.58 | -0.77 | 0.76 | kill_flatten 0.05, stop 0.45, trail 0.50 | 1.48 |
| FM-RANGE|BTC | 0.500% | 0.500% | 0.709 | 0.691 | RANGE | 55 | 1.71 | -0.98 | 1.75 | kill_flatten 0.05, stop 0.76, target 0.15, time 0.04 | 2.49 |
| FM-NERV|BTC | 0.500% | 0.500% | 1.000 | 1.000 | NERV | 12 | 1.18 | -0.92 | 1.28 | stop 0.58, trail 0.42 | 0.75 |
| FM-FULL|ETH | 0.500% | 0.500% | 0.935 | 0.935 | CALM | 27 | 1.70 | -0.79 | 2.14 | kill_flatten 0.04, stop 0.26, trail 0.70 | 1.26 |
| FM-FULL|ETH | 0.500% | 0.500% | 0.935 | 0.935 | NERV | 5 | 0.60 | -0.79 | 0.76 | stop 0.40, trail 0.60 | 0.39 |
| FM-FULL|ETH | 0.500% | 0.500% | 0.935 | 0.935 | RANGE | 60 | 2.36 | -0.96 | 2.45 | kill_flatten 0.07, stop 0.65, target 0.27, time 0.02 | 1.80 |
| FM-CALM|ETH | 0.500% | 0.500% | 1.000 | 1.000 | CALM | 32 | 1.30 | -0.81 | 1.60 | kill_flatten 0.03, stop 0.25, trail 0.72 | 1.22 |
| FM-RANGE|ETH | 0.500% | 0.500% | 0.903 | 0.903 | RANGE | 62 | 2.25 | -1.00 | 2.25 | stop 0.68, target 0.31, time 0.02 | 1.76 |
| FM-NERV|ETH | 0.500% | 0.500% | 1.000 | 1.000 | NERV | 7 | 1.19 | -0.84 | 1.43 | stop 0.43, trail 0.57 | 0.44 |
| FM-FULL|SOL | 0.500% | 0.500% | 0.963 | 0.963 | CALM | 37 | 1.11 | -0.72 | 1.54 | kill_flatten 0.03, stop 0.27, trail 0.70 | 0.84 |
| FM-FULL|SOL | 0.500% | 0.500% | 0.963 | 0.963 | NERV | 6 | 2.09 | -0.85 | 2.45 | stop 0.50, trail 0.50 | 0.32 |
| FM-FULL|SOL | 0.500% | 0.500% | 0.963 | 0.963 | RANGE | 66 | 1.91 | -0.99 | 1.93 | kill_flatten 0.06, stop 0.71, target 0.21, time 0.02 | 1.45 |
| FM-CALM|SOL | 0.500% | 0.500% | 1.000 | 1.000 | CALM | 41 | 1.28 | -0.79 | 1.62 | kill_flatten 0.02, stop 0.32, trail 0.66 | 0.81 |
| FM-RANGE|SOL | 0.500% | 0.500% | 0.924 | 0.924 | RANGE | 66 | 2.01 | -1.01 | 1.99 | kill_flatten 0.02, stop 0.79, target 0.18, time 0.02 | 1.55 |
| FM-NERV|SOL | 0.500% | 0.500% | 1.000 | 1.000 | NERV | 8 | 2.09 | -0.78 | 2.67 | stop 0.50, trail 0.50 | 0.41 |
| FM-FULL|BASKET | 0.374% | 0.500% | 0.220 | 0.272 | CALM | 86 | 1.31 | -0.79 | 1.67 | stop 0.33, trail 0.67 | 1.19 |
| FM-FULL|BASKET | 0.374% | 0.500% | 0.220 | 0.272 | NERV | 16 | 1.56 | -0.94 | 1.66 | stop 0.56, trail 0.44 | 0.52 |
| FM-FULL|BASKET | 0.374% | 0.500% | 0.220 | 0.272 | RANGE | 144 | 2.18 | -0.99 | 2.20 | kill_flatten 0.01, stop 0.71, target 0.25, time 0.03 | 1.82 |
| FM-CALM|BASKET | 0.450% | 0.500% | 0.381 | 0.402 | CALM | 97 | 1.05 | -0.82 | 1.28 | stop 0.37, trail 0.63 | 1.23 |
| FM-RANGE|BASKET | 0.292% | 0.500% | 0.070 | 0.089 | RANGE | 157 | 1.89 | -1.00 | 1.89 | kill_flatten 0.03, stop 0.78, target 0.17, time 0.03 | 1.89 |
| FM-NERV|BASKET | 0.478% | 0.500% | 0.407 | 1.000 | NERV | 27 | 1.44 | -0.86 | 1.68 | stop 0.52, trail 0.48 | 0.58 |

## HOLDOUT (Block B, INFORMATION-ONLY, run once): team-limit book vs 'source as written, not team limits' (FM variants, row KRK_PF), side by side

In plain words: the left block is the scored team-limit book (2% daily stop, 0.5% risk per trade, RANGING skipped under R:R 1.5). The right block is the same entries under the prompt's own rules (3% daily kill, full equity per unit, no R:R check). The right block is descriptive only: no gate, no Holm slot, not in m.

| member | team limit: n | win | total return | max DD | Sharpe | t | days loss>=2% | source as written, not team limits: n | win | total return | max DD | Sharpe | t | days loss>=2% | max entry risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-FULL|BTC | 100 | 8.0% | -68.3% | -68.4% | -5.07 | -15.06 | 8 | 86 | 8.1% | -78.1% | -78.2% | -4.71 | -14.23 | 43 | 1.53% |
| FM-CALM|BTC | 42 | 2.4% | -36.2% | -36.4% | -3.43 | -18.33 | 1 | 43 | 2.3% | -58.5% | -58.9% | -3.54 | -17.46 | 22 | 1.53% |
| FM-RANGE|BTC | 55 | 9.1% | -54.6% | -54.6% | -4.04 | -18.04 | 9 | 53 | 13.2% | -61.3% | -61.3% | -3.55 | -14.60 | 29 | 1.27% |
| FM-NERV|BTC | 12 | 8.3% | -6.4% | -6.7% | -1.39 | -3.19 | 0 | 12 | 8.3% | -15.7% | -16.8% | -1.56 | -3.50 | 1 | 2.42% |
| FM-FULL|ETH | 92 | 21.7% | -51.6% | -51.6% | -3.56 | -8.33 | 4 | 77 | 22.1% | -68.0% | -68.0% | -3.34 | -7.54 | 42 | 2.16% |
| FM-CALM|ETH | 32 | 15.6% | -17.4% | -17.4% | -1.96 | -4.77 | 0 | 28 | 14.3% | -32.9% | -32.9% | -1.73 | -4.14 | 11 | 2.32% |
| FM-RANGE|ETH | 62 | 24.2% | -44.6% | -44.6% | -3.40 | -7.77 | 4 | 65 | 21.5% | -63.3% | -63.3% | -3.45 | -8.42 | 37 | 1.55% |
| FM-NERV|ETH | 7 | 28.6% | -2.6% | -3.9% | -0.82 | -2.31 | 0 | 7 | 28.6% | -9.1% | -12.3% | -0.96 | -2.31 | 2 | 2.16% |
| FM-FULL|SOL | 109 | 18.3% | -57.5% | -57.5% | -4.38 | -9.11 | 7 | 96 | 17.7% | -84.1% | -84.1% | -4.27 | -10.94 | 59 | 3.76% |
| FM-CALM|SOL | 41 | 14.6% | -21.7% | -22.2% | -2.53 | -8.62 | 0 | 39 | 12.8% | -59.0% | -60.3% | -2.69 | -8.49 | 29 | 3.07% |
| FM-RANGE|SOL | 66 | 16.7% | -49.8% | -49.8% | -3.78 | -9.95 | 9 | 65 | 15.4% | -70.3% | -70.3% | -3.57 | -9.92 | 38 | 2.46% |
| FM-NERV|SOL | 8 | 25.0% | -1.9% | -3.4% | -0.60 | -1.12 | 0 | 8 | 12.5% | -13.2% | -17.6% | -1.00 | -1.71 | 4 | 3.96% |
| FM-FULL|BASKET | 246 | 15.9% | -74.0% | -74.0% | -5.78 | -14.73 | 2 | 233 | 15.9% | -73.7% | -73.7% | -5.57 | -14.50 | 7 | 1.32% |
| FM-CALM|BASKET | 97 | 11.3% | -43.3% | -43.7% | -3.73 | -13.50 | 1 | 95 | 13.7% | -43.6% | -44.3% | -3.25 | -10.66 | 3 | 1.03% |
| FM-RANGE|BASKET | 157 | 12.1% | -63.5% | -63.5% | -5.24 | -19.43 | 5 | 159 | 13.2% | -63.5% | -63.5% | -5.16 | -18.34 | 5 | 0.83% |
| FM-NERV|BASKET | 27 | 18.5% | -8.9% | -11.7% | -1.45 | -3.30 | 0 | 27 | 18.5% | -10.8% | -13.8% | -1.53 | -3.30 | 0 | 1.32% |

## Descriptive full-window slices (holdout mode, no p-value, no gate): FM and S1/S2 members, KRK_PF total net USD (n trades)

| member | 10y | 2022-2027 | 2026 |
|---|---|---|---|
| FM-FULL|BTC | -935.8 (336) | -297.3 (147) | -25.4 (25) |
| FM-CALM|BTC | -624.0 (169) | -304.4 (62) | -37.3 (8) |
| FM-RANGE|BTC | -881.2 (178) | -372.1 (109) | -47.7 (22) |
| FM-NERV|BTC | -95.5 (43) | -53.9 (20) | -13.3 (4) |
| S1+RF|BTC | -986.2 (788) | -102.4 (279) | -1.9 (9) |
| RF-HOLD|BTC | -15.8 (1178) | -9.3 (604) | -1.8 (107) |
| FM-FULL|ETH | -877.4 (340) | -355.1 (166) | -50.1 (29) |
| FM-CALM|ETH | -331.6 (142) | -211.4 (56) | -59.0 (8) |
| FM-RANGE|ETH | -819.4 (193) | -343.1 (109) | -50.5 (20) |
| FM-NERV|ETH | -66.9 (33) | -33.9 (12) | -19.7 (4) |
| S1+RF|ETH | -967.8 (988) | -255.3 (449) | -16.0 (64) |
| RF-HOLD|ETH | -16.7 (1187) | -9.1 (604) | -1.8 (105) |
| FM-FULL|SOL | -770.6 (199) | -682.6 (187) | -102.8 (40) |
| FM-CALM|SOL | -280.0 (69) | -253.8 (64) | -57.0 (11) |
| FM-RANGE|SOL | -691.3 (125) | -610.8 (116) | -101.8 (22) |
| FM-NERV|SOL | -25.7 (15) | -22.6 (14) | -3.4 (4) |
| S1+RF|SOL | -857.4 (540) | -803.8 (504) | -95.2 (98) |
| RF-HOLD|SOL | -8.9 (594) | -8.2 (560) | -1.3 (95) |
| FM-FULL|BASKET | -971.5 (766) | -266.7 (419) | -16.7 (76) |
| FM-CALM|BASKET | -682.9 (340) | -363.1 (155) | -53.2 (23) |
| FM-RANGE|BASKET | -917.0 (419) | -348.8 (267) | -26.9 (46) |
| FM-NERV|BASKET | -164.5 (91) | -87.4 (46) | -26.0 (12) |
| S1+RF|BASKET | -987.9 (1128) | -27.7 (140) | -1.3 (5) |
| RF-HOLD|BASKET | -13.9 (1380) | -8.9 (704) | -1.6 (121) |
| S2+RF|U27 | -116.1 (255) | -121.5 (253) | -7.8 (40) |

## Files
results-train.json / results-train.md and results-holdout.json / results-holdout.md are the locked driver's own outputs (unrounded, every verdict line with all labels). Per-member JSON is in results-train/ and results-holdout/. This file is generated by report/make_results_md.py from those JSONs. Logs: logs/run-train.out, logs/run-holdout.out.
