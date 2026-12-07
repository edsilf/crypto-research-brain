# M-0082 Four-mood regime switching

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Market moods / regime switching** · Status: **tested**

## CFO's note

This labels the market as calm, ranging, nervous, or free-fall using only earlier data, then uses a different tactic in each mood. The idea is that one tactic does not fit every weather, so the rule should change with conditions. None of the 25 scored versions passed in the earlier stretch or the later check period, and every one lost money after fees. Examples in training include large losses on Bitcoin, Ethereum, and a basket (about −82%, −74%, and −88% on the team-limit book), while buy-and-hold was far ahead on Bitcoin over the same window. This hasn't worked so far after fees.

| Field | Detail |
|---|---|
| Also known as | FOUR-MOOD; FM-FULL; FM-CALM; FM-RANGE; FM-NERV; S1+RF; S2+RF; RF-HOLD |
| What it is | Label the market as calm, ranging, nervous, or free fall using only earlier data, and use a different tactic in each mood (25 scored members). Team-limit book (2% daily stop, 0.5% risk sizing, R:R ≥1.5 skip on ranging) is scored; a 'source as written' book (3% daily kill, full equity) is descriptive only. |
| Where the idea came from | A 'quant prompt' image the Owner shared, describing four moods and a kill switch. |
| Suggested by | the Owner, approved Dec 4, 2026, 6:35 PM MST; later asked to see both books side by side |
| Pre-registered / locked | CODE LOCK v3 27cb20c9 at 11:39 MST Dec 5; O3 CLEARED-WITH-CONDITIONS 11:43 (review sha 372c1fd4); Amendment 4 |
| Run dates | Dec 5, 2026, 11:45–11:48 MST (train then holdout once); report about 11:51 MST |
| PREREG file(s) | backtests/2026-12-04-four-mood/PREREG.md; strategies/four-mood-regime.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** Several members INSUFFICIENT SAMPLE (n<100), including all FM-NERV units and most SOL legs
- **In plain words:** This hasn't worked so far. 0 of 25 scored members passed in train or holdout, and every one lost money after Kraken costs. Train examples, team-limit book: FM-FULL|BTC 248 trades, −82.4% (buy-and-hold +3,332%); source-as-written book on the same member was −95.1% with 115 days losing 2% or more vs 14 on the team-limit book. FM-FULL|ETH −73.7%; FM-FULL|BASKET −87.6%; S1+RF|BTC −96.4%; RF-HOLD books went to about −100% and are a NON-COMPLIANT SCREEN (no stop). Buy-and-hold beat everything by a wide margin over the same train window. Shorts in S1+RF were negative on every unit too (and are unmeasured for borrow/funding). Holdout: 0 of 25 had mean net above zero on KRK_PF. Report sha cited by the Backtester: 4ceaec6a.
- **On disk now (backtests/2026-12-04-four-mood):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-four-mood/results.md; results-train.md; results-holdout.md; backtests/2026-12-04-four-mood/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested); [M-0012](M-0012-cross-section-momentum-weekly.md) Cross-section momentum, weekly (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0082-T1:** changes more than timing — not a pure timing variant: R1 to R4 table
- **M-0082-T2:** changes more than timing — not a pure timing variant: ATR phases
- **M-0082-T3:** changes more than timing — not a pure timing variant: Voting detector
- **M-0082-T4:** changes more than timing — not a pure timing variant: 200-day MA slope and ATR percentile

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-04-four-mood/results.md</summary>

**results.md › TRAIN (Block A): team-limit book (scored), row KRK_PF**

| member | verdict | trades | win rate | total return | max DD | Sharpe | t_gate | B&H return / Sharpe | Holm p | DSR@25 | DSR@cum | days loss>=2% | controls p_rand / p_shuf |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-FULL|BTC | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 248 | 20.2% | -82.4% | -82.5% | -3.02 | -8.14 | 3332% / 1.06 | 1.000 | 2.63e-27 | 6.48e-42 | 14 | not computed (screen failed) |
| FM-CALM|BTC | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 127 | 24.4% | -41.7% | -42.7% | -1.66 | -4.39 | 3332% / 1.06 | 1.000 | 1.17e-39 | 1.17e-67 | 1 | not computed (screen failed) |
| FM-RANGE|BTC | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 118 | 14.4% | -73.2% | -73.2% | -3.37 | -13.78 | 3332% / 1.06 | 1.000 | 6.76e-242 | 0.00e+00 | 13 | not computed (screen failed) |
| FM-NERV|BTC | INSUFFICIENT SAMPLE (n<100) | 31 | 38.7% | -3.4% | -7.1% | -0.26 | -1.27 | 3332% / 1.06 | 1.000 | 2.94e-24 | 8.17e-48 | 0 | not computed (screen failed) |
| S1+RF|BTC | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 672 | 32.9% | -96.4% | -96.4% | -6.64 | -18.50 | 3332% / 1.06 | 1.000 | 0.00e+00 | 0.00e+00 | 13 | not computed (screen failed) |
| FM-FULL|ETH | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 246 | 25.2% | -73.7% | -75.5% | -2.86 | -6.26 | 14339% / 1.22 | 1.000 | 1.10e-73 | 4.96e-116 | 10 | not computed (screen failed) |
| FM-CALM|ETH | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 110 | 27.3% | -20.1% | -24.0% | -0.80 | -2.54 | 14339% / 1.22 | 1.000 | 4.23e-27 | 6.37e-50 | 0 | not computed (screen failed) |
| FM-RANGE|ETH | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 130 | 22.3% | -67.3% | -68.0% | -2.96 | -10.74 | 14339% / 1.22 | 1.000 | 1.30e-143 | 4.86e-226 | 10 | not computed (screen failed) |
| FM-NERV|ETH | INSUFFICIENT SAMPLE (n<100) | 26 | 30.8% | -4.2% | -7.5% | -0.43 | -1.44 | 14339% / 1.22 | 1.000 | 3.77e-25 | 2.04e-48 | 0 | not computed (screen failed) |
| S1+RF|ETH | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 736 | 44.0% | -88.8% | -88.9% | -4.81 | -10.83 | 14339% / 1.22 | 1.000 | 1.78e-161 | 2.92e-232 | 3 | not computed (screen failed) |
| FM-FULL|SOL | INSUFFICIENT SAMPLE (n<100) | 78 | 15.4% | -43.1% | -43.1% | -4.16 | -7.64 | -33% / 0.42 | 1.000 | 1.04e-60 | 3.86e-89 | 3 | not computed (screen failed) |
| FM-CALM|SOL | INSUFFICIENT SAMPLE (n<100) | 27 | 29.6% | -7.9% | -8.9% | -1.47 | -2.52 | -33% / 0.42 | 1.000 | 1.17e-18 | 1.20e-31 | 0 | not computed (screen failed) |
| FM-RANGE|SOL | INSUFFICIENT SAMPLE (n<100) | 52 | 9.6% | -38.3% | -38.3% | -3.82 | -11.83 | -33% / 0.42 | 1.000 | 1.21e-74 | 1.53e-111 | 3 | not computed (screen failed) |
| FM-NERV|SOL | INSUFFICIENT SAMPLE (n<100) | 7 | 42.9% | -0.7% | -2.3% | -0.27 | -0.83 | -33% / 0.42 | 1.000 | 2.79e-09 | 3.22e-17 | 0 | not computed (screen failed) |
| S1+RF|SOL | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 221 | 39.8% | -46.9% | -47.9% | -2.56 | -6.64 | -33% / 0.42 | 1.000 | 1.38e-80 | 1.69e-129 | 0 | not computed (screen failed) |
| FM-FULL|BASKET | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 496 | 21.0% | -87.6% | -88.2% | -3.76 | -11.83 | 9558% / 1.20 | 1.000 | 1.59e-75 | 3.06e-113 | 12 | not computed (screen failed) |
| FM-CALM|BASKET | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 246 | 27.2% | -45.6% | -48.1% | -1.48 | -4.51 | 9558% / 1.20 | 1.000 | 4.26e-34 | 6.86e-59 | 1 | not computed (screen failed) |
| FM-RANGE|BASKET | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 262 | 16.4% | -78.0% | -78.4% | -3.88 | -19.07 | 9558% / 1.20 | 1.000 | 2.00e-215 | 0.00e+00 | 12 | not computed (screen failed) |
| FM-NERV|BASKET | INSUFFICIENT SAMPLE (n<100) | 64 | 35.9% | -8.1% | -12.7% | -0.52 | -2.09 | 9558% / 1.20 | 1.000 | 8.81e-28 | 4.34e-53 | 0 | not computed (screen failed) |
| S1+RF|BASKET | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 1108 | 41.1% | -98.4% | -98.4% | -6.43 | -15.18 | 9558% / 1.20 | 1.000 | 2.20e-261 | 0.00e+00 | 26 | not computed (screen failed) |
| S2+RF|U27 | FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) | 108 | 38.0% | -5.7% | -9.6% | -0.30 | -0.22 | 5566% / 1.12 | 1.000 | 4.63e-26 | 3.30e-51 | 1 | not computed (screen failed) |

**results.md › TRAIN (Block A): team-limit book (scored), row KRK_PF › TRAIN (Block A): cost rows (Kraken primary, BUS sensitivity): mean net per trade / total net USD / t_gate**

| member | KRK_PF | KRK_PF_2X_D1 | BUS_TT (sens.) | BUS_TT_2X (sens.) | KRK_MAKER (sens.) | GROSS |
|---|---|---|---|---|---|---|
| FM-FULL|BTC | -0.0152 / -824.5 / -8.14 | -0.0300 / -939.4 / -13.66 | 0.0007 / 124.2 / 0.43 | -0.0001 / -0.5 / -0.03 | -0.0070 / -579.5 / -3.92 | 0.0017 / 286.2 / 1.00 |
| FM-CALM|BTC | -0.0115 / -416.6 / -4.39 | -0.0281 / -716.3 / -9.52 | 0.0053 / 395.4 / 1.84 | 0.0044 / 330.0 / 1.50 | -0.0023 / -43.0 / -0.82 | 0.0063 / 463.9 / 2.17 |
| FM-RANGE|BTC | -0.0182 / -731.7 / -13.78 | -0.0341 / -863.6 / -28.28 | -0.0024 / -199.8 / -1.93 | -0.0032 / -242.7 / -2.48 | -0.0106 / -573.2 / -9.09 | -0.0014 / -126.9 / -1.15 |
| FM-NERV|BTC | -0.0127 / -33.9 / -1.27 | -0.0200 / -81.3 / -1.99 | 0.0030 / 46.5 / 0.30 | 0.0020 / 41.3 / 0.20 | -0.0046 / 6.5 / -0.46 | 0.0039 / 51.7 / 0.39 |
| S1+RF|BTC | -0.0162 / -963.9 / -18.50 | -0.0315 / -988.1 / -28.27 | -0.0003 / 86.2 / -0.35 | -0.0013 / -124.0 / -1.47 | -0.0079 / -799.8 / -9.11 | 0.0007 / 346.8 / 0.73 |
| FM-FULL|ETH | -0.0128 / -738.0 / -6.26 | -0.0290 / -902.4 / -12.16 | 0.0026 / 159.3 / 1.36 | 0.0020 / 80.5 / 1.02 | -0.0045 / -451.2 / -2.25 | 0.0033 / 243.8 / 1.70 |
| FM-CALM|ETH | -0.0085 / -201.1 / -2.54 | -0.0244 / -492.0 / -6.88 | 0.0080 / 274.8 / 2.27 | 0.0074 / 251.1 / 2.09 | -0.0000 / 16.6 / -0.01 | 0.0087 / 299.0 / 2.46 |
| FM-RANGE|ETH | -0.0162 / -674.3 / -10.74 | -0.0326 / -835.9 / -18.02 | -0.0009 / -79.8 / -0.62 | -0.0016 / -124.8 / -1.05 | -0.0082 / -455.1 / -5.19 | -0.0003 / -32.5 / -0.18 |
| FM-NERV|ETH | -0.0156 / -42.1 / -1.44 | -0.0265 / -76.4 / -2.30 | 0.0000 / 4.2 / 0.00 | -0.0006 / 2.2 / -0.06 | -0.0076 / -18.6 / -0.70 | 0.0007 / 6.2 / 0.06 |
| S1+RF|ETH | -0.0125 / -887.8 / -10.83 | -0.0292 / -983.0 / -25.29 | 0.0032 / 718.1 / 2.81 | 0.0026 / 530.6 / 2.24 | -0.0044 / -548.4 / -3.80 | 0.0039 / 928.5 / 3.38 |
| FM-FULL|SOL | -0.0252 / -431.3 / -7.64 | -0.0361 / -577.3 / -7.80 | -0.0089 / -150.8 / -2.76 | -0.0095 / -161.8 / -2.92 | -0.0156 / -282.0 / -4.72 | -0.0069 / -110.9 / -2.02 |
| FM-CALM|SOL | -0.0162 / -79.3 / -2.52 | -0.0380 / -168.5 / -8.10 | -0.0006 / 8.8 / -0.09 | -0.0013 / 4.7 / -0.20 | -0.0082 / -35.0 / -1.27 | 0.0001 / 13.0 / 0.02 |
| FM-RANGE|SOL | -0.0266 / -382.8 / -11.83 | -0.0424 / -580.5 / -24.08 | -0.0116 / -170.2 / -5.40 | -0.0127 / -195.5 / -6.18 | -0.0192 / -286.3 / -8.80 | -0.0108 / -157.9 / -5.02 |
| FM-NERV|SOL | -0.0232 / -7.3 / -0.83 | -0.0055 / -1.1 / -0.13 | -0.0077 / 0.5 / -0.27 | -0.0084 / 0.2 / -0.30 | -0.0153 / -3.3 / -0.54 | -0.0070 / 0.9 / -0.25 |
| S1+RF|SOL | -0.0154 / -468.8 / -6.64 | -0.0316 / -731.7 / -14.10 | 0.0002 / 18.2 / 0.09 | -0.0005 / -11.0 / -0.21 | -0.0074 / -258.2 / -3.18 | 0.0009 / 48.2 / 0.38 |
| FM-FULL|BASKET | -0.0160 / -876.0 / -11.83 | -0.0301 / -962.7 / -18.29 | -0.0003 / 39.3 / -0.26 | -0.0009 / -43.7 / -0.68 | -0.0072 / -641.2 / -5.29 | 0.0005 / 219.6 / 0.41 |
| FM-CALM|BASKET | -0.0096 / -455.7 / -4.51 | -0.0258 / -779.8 / -10.94 | 0.0059 / 585.4 / 2.56 | 0.0051 / 495.1 / 2.21 | -0.0017 / -75.7 / -0.83 | 0.0067 / 681.1 / 2.92 |
| FM-RANGE|BASKET | -0.0184 / -781.0 / -19.07 | -0.0345 / -893.8 / -31.52 | -0.0033 / -252.6 / -3.37 | -0.0045 / -334.4 / -4.62 | -0.0108 / -622.7 / -10.54 | -0.0026 / -196.5 / -2.64 |
| FM-NERV|BASKET | -0.0150 / -81.1 / -2.09 | -0.0222 / -130.8 / -2.76 | 0.0006 / 36.9 / 0.08 | -0.0002 / 30.2 / -0.03 | -0.0070 / -22.3 / -0.97 | 0.0014 / 43.6 / 0.20 |
| S1+RF|BASKET | -0.0129 / -983.8 / -15.18 | -0.0296 / -989.6 / -22.95 | 0.0014 / 930.6 / 1.79 | 0.0006 / 367.0 / 0.81 | -0.0063 / -926.2 / -8.75 | 0.0022 / 1746.1 / 2.83 |
| S2+RF|U27 | -0.0030 / -57.0 / -0.22 | -0.0197 / -121.3 / -1.54 | 0.0127 / 13.1 / 0.75 | 0.0119 / 9.1 / 0.70 | 0.0051 / -21.7 / 0.30 | 0.0136 / 17.0 / 0.80 |

**results.md › TRAIN (Block A): team-limit book (scored), row KRK_PF › TRAIN (Block A): S1+RF long and short separately (KRK_PF; short side has no borrow/funding cost and cannot be done on US spot)**

| member | long n | long mean net | long total net USD | short n | short mean net | short total net USD | label |
|---|---|---|---|---|---|---|---|
| S1+RF|BTC | 393 | -0.0159 | -634.0 | 279 | -0.0167 | -329.9 | SCREEN (shorts unmeasured) |
| S1+RF|ETH | 400 | -0.0116 | -495.3 | 336 | -0.0135 | -392.4 | SCREEN (shorts unmeasured) |
| S1+RF|SOL | 110 | -0.0155 | -233.3 | 111 | -0.0152 | -235.5 | SCREEN (shorts unmeasured) |
| S1+RF|BASKET | 648 | -0.0122 | -645.6 | 460 | -0.0140 | -338.2 | SCREEN (shorts unmeasured) |

**results.md › TRAIN (Block A): team-limit book (scored), row KRK_PF › TRAIN (Block A): entry risk (0.5% sizing) and R-multiples, FM variants (KRK_PF)**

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

**results.md › TRAIN (Block A): team-limit book vs 'source as written, not team limits' (FM variants, row KRK_PF), side by side**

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

**results.md › HOLDOUT (Block B, INFORMATION-ONLY, run once): team-limit book (scored), row KRK_PF**

| member | verdict | trades | win rate | total return | max DD | Sharpe | t_gate | B&H return / Sharpe | Holm p | DSR@25 | DSR@cum | days loss>=2% | controls p_rand / p_shuf |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-FULL|BTC | FAIL (G2,G3,G4,G5,G6) | 100 | 8.0% | -68.3% | -68.4% | -5.07 | -15.06 | 18% / 0.36 | 1.000 | 4.38e-197 | 2.87e-295 | 8 | not computed (not a train survivor) |
| FM-CALM|BTC | INSUFFICIENT SAMPLE (n<100) | 42 | 2.4% | -36.2% | -36.4% | -3.43 | -18.33 | 18% / 0.36 | 1.000 | 2.28e-141 | 4.50e-227 | 1 | not computed (not a train survivor) |
| FM-RANGE|BTC | INSUFFICIENT SAMPLE (n<100) | 55 | 9.1% | -54.6% | -54.6% | -4.04 | -18.04 | 18% / 0.36 | 1.000 | 7.04e-191 | 2.88e-298 | 9 | not computed (not a train survivor) |
| FM-NERV|BTC | INSUFFICIENT SAMPLE (n<100) | 12 | 8.3% | -6.4% | -6.7% | -1.39 | -3.19 | 18% / 0.36 | 1.000 | 7.17e-32 | 2.97e-57 | 0 | not computed (not a train survivor) |
| S1+RF|BTC | FAIL (G2,G3,G4,G5,G6) | 353 | 21.2% | -89.0% | -89.0% | -8.32 | -20.95 | 18% / 0.36 | 1.000 | 0.00e+00 | 0.00e+00 | 12 | not computed (not a train survivor) |
| FM-FULL|ETH | INSUFFICIENT SAMPLE (n<100) | 92 | 21.7% | -51.6% | -51.6% | -3.56 | -8.33 | -34% / 0.12 | 1.000 | 9.39e-91 | 2.08e-144 | 4 | not computed (not a train survivor) |
| FM-CALM|ETH | INSUFFICIENT SAMPLE (n<100) | 32 | 15.6% | -17.4% | -17.4% | -1.96 | -4.77 | -34% / 0.12 | 1.000 | 6.73e-34 | 2.03e-58 | 0 | not computed (not a train survivor) |
| FM-RANGE|ETH | INSUFFICIENT SAMPLE (n<100) | 62 | 24.2% | -44.6% | -44.6% | -3.40 | -7.77 | -34% / 0.12 | 1.000 | 7.71e-123 | 1.54e-197 | 4 | not computed (not a train survivor) |
| FM-NERV|ETH | INSUFFICIENT SAMPLE (n<100) | 7 | 28.6% | -2.6% | -3.9% | -0.82 | -2.31 | -34% / 0.12 | 1.000 | 1.01e-22 | 1.81e-42 | 0 | not computed (not a train survivor) |
| S1+RF|ETH | FAIL (G2,G3,G4,G5,G6) | 314 | 39.5% | -74.8% | -74.8% | -6.49 | -11.21 | -34% / 0.12 | 1.000 | 7.09e-157 | 3.58e-224 | 2 | not computed (not a train survivor) |
| FM-FULL|SOL | FAIL (G2,G3,G4,G5,G6) | 109 | 18.3% | -57.5% | -57.5% | -4.38 | -9.11 | -38% / 0.19 | 1.000 | 1.75e-129 | 5.80e-199 | 7 | not computed (not a train survivor) |
| FM-CALM|SOL | INSUFFICIENT SAMPLE (n<100) | 41 | 14.6% | -21.7% | -22.2% | -2.53 | -8.62 | -38% / 0.19 | 1.000 | 3.99e-41 | 1.47e-68 | 0 | not computed (not a train survivor) |
| FM-RANGE|SOL | INSUFFICIENT SAMPLE (n<100) | 66 | 16.7% | -49.8% | -49.8% | -3.78 | -9.95 | -38% / 0.19 | 1.000 | 5.59e-162 | 5.06e-256 | 9 | not computed (not a train survivor) |
| FM-NERV|SOL | INSUFFICIENT SAMPLE (n<100) | 8 | 25.0% | -1.9% | -3.4% | -0.60 | -1.12 | -38% / 0.19 | 1.000 | 2.12e-16 | 7.20e-31 | 0 | not computed (not a train survivor) |
| S1+RF|SOL | FAIL (G2,G3,G4,G5,G6) | 319 | 36.1% | -73.2% | -73.2% | -6.38 | -10.94 | -38% / 0.19 | 1.000 | 7.37e-135 | 3.34e-193 | 1 | not computed (not a train survivor) |
| FM-FULL|BASKET | FAIL (G2,G3,G4,G5,G6) | 246 | 15.9% | -74.0% | -74.0% | -5.78 | -14.73 | -18% / 0.17 | 1.000 | 3.64e-127 | 1.67e-185 | 2 | not computed (not a train survivor) |
| FM-CALM|BASKET | INSUFFICIENT SAMPLE (n<100) | 97 | 11.3% | -43.3% | -43.7% | -3.73 | -13.50 | -18% / 0.17 | 1.000 | 1.01e-87 | 2.08e-138 | 1 | not computed (not a train survivor) |
| FM-RANGE|BASKET | FAIL (G2,G3,G4,G5,G6) | 157 | 12.1% | -63.5% | -63.5% | -5.24 | -19.43 | -18% / 0.17 | 1.000 | 5.09e-220 | 0.00e+00 | 5 | not computed (not a train survivor) |
| FM-NERV|BASKET | INSUFFICIENT SAMPLE (n<100) | 27 | 18.5% | -8.9% | -11.7% | -1.45 | -3.30 | -18% / 0.17 | 1.000 | 2.14e-27 | 8.98e-49 | 0 | not computed (not a train survivor) |
| S1+RF|BASKET | FAIL (G2,G3,G4,G5,G6) | 768 | 31.8% | -98.1% | -98.1% | -9.46 | -19.22 | -18% / 0.17 | 1.000 | 4.68e-257 | 0.00e+00 | 56 | not computed (not a train survivor) |
| S2+RF|U27 | FAIL (G2,G3,G4,G5,G6) | 147 | 36.1% | -5.9% | -14.3% | -0.37 | -1.60 | -22% / 0.13 | 1.000 | 9.41e-19 | 2.15e-36 | 0 | not computed (not a train survivor) |

**results.md › HOLDOUT (Block B, INFORMATION-ONLY, run once): team-limit bo › HOLDOUT (Block B, INFORMATION-ONLY, run once): cost rows (Kraken primary, BUS sensitivity): mean net per trade / total net USD / t_gate**

| member | KRK_PF | KRK_PF_2X_D1 | BUS_TT (sens.) | BUS_TT_2X (sens.) | KRK_MAKER (sens.) | GROSS |
|---|---|---|---|---|---|---|
| FM-FULL|BTC | -0.0187 / -682.7 / -15.06 | -0.0346 / -770.4 / -22.25 | -0.0038 / -225.6 / -3.34 | -0.0046 / -255.2 / -3.86 | -0.0112 / -507.2 / -9.34 | -0.0024 / -149.8 / -2.12 |
| FM-CALM|BTC | -0.0214 / -362.2 / -18.33 | -0.0350 / -498.7 / -23.04 | -0.0046 / -98.6 / -3.62 | -0.0056 / -118.8 / -4.38 | -0.0123 / -239.2 / -9.65 | -0.0037 / -78.0 / -2.86 |
| FM-RANGE|BTC | -0.0188 / -546.0 / -18.04 | -0.0330 / -645.4 / -19.54 | -0.0027 / -127.4 / -2.37 | -0.0036 / -168.5 / -3.24 | -0.0103 / -382.6 / -9.03 | -0.0017 / -84.3 / -1.51 |
| FM-NERV|BTC | -0.0262 / -63.8 / -3.19 | -0.0428 / -102.3 / -5.34 | -0.0107 / -26.0 / -1.29 | -0.0117 / -28.4 / -1.41 | -0.0183 / -44.6 / -2.21 | -0.0097 / -23.6 / -1.18 |
| S1+RF|BTC | -0.0165 / -889.7 / -20.95 | -0.0336 / -979.8 / -39.17 | -0.0009 / -75.5 / -1.15 | -0.0019 / -190.1 / -2.38 | -0.0085 / -673.4 / -10.80 | 0.0001 / 55.3 / 0.08 |
| FM-FULL|ETH | -0.0155 / -516.0 / -8.33 | -0.0314 / -649.6 / -14.59 | -0.0004 / -18.2 / -0.21 | -0.0014 / -69.4 / -0.83 | -0.0085 / -331.0 / -4.84 | 0.0003 / 18.0 / 0.18 |
| FM-CALM|ETH | -0.0148 / -174.5 / -4.77 | -0.0250 / -231.6 / -7.23 | 0.0019 / 14.1 / 0.53 | 0.0000 / -11.5 / 0.00 | -0.0069 / -91.7 / -2.21 | 0.0026 / 22.3 / 0.72 |
| FM-RANGE|ETH | -0.0149 / -446.5 / -7.77 | -0.0314 / -578.3 / -13.32 | 0.0002 / -15.9 / 0.13 | -0.0004 / -43.3 / -0.23 | -0.0070 / -273.8 / -3.87 | 0.0009 / 12.2 / 0.49 |
| FM-NERV|ETH | -0.0268 / -25.8 / -2.31 | -0.0428 / -41.8 / -3.58 | -0.0112 / -9.7 / -0.96 | -0.0119 / -10.4 / -1.02 | -0.0188 / -17.6 / -1.62 | -0.0106 / -9.0 / -0.91 |
| S1+RF|ETH | -0.0138 / -747.5 / -11.21 | -0.0298 / -938.5 / -23.77 | 0.0018 / 72.1 / 1.42 | 0.0011 / 8.5 / 0.91 | -0.0058 / -471.9 / -4.71 | 0.0025 / 139.8 / 1.94 |
| FM-FULL|SOL | -0.0193 / -574.5 / -9.11 | -0.0341 / -724.3 / -15.85 | -0.0033 / -143.6 / -1.73 | -0.0039 / -165.4 / -2.01 | -0.0117 / -432.6 / -6.25 | -0.0026 / -111.4 / -1.37 |
| FM-CALM|SOL | -0.0228 / -216.9 / -8.62 | -0.0383 / -350.6 / -18.52 | -0.0073 / -70.6 / -2.86 | -0.0080 / -78.3 / -3.13 | -0.0153 / -149.1 / -5.79 | -0.0066 / -62.9 / -2.59 |
| FM-RANGE|SOL | -0.0194 / -498.3 / -9.95 | -0.0316 / -655.3 / -13.42 | -0.0015 / -98.8 / -0.75 | -0.0022 / -125.5 / -1.11 | -0.0098 / -325.8 / -4.77 | -0.0008 / -71.3 / -0.39 |
| FM-NERV|SOL | -0.0218 / -18.5 / -1.12 | -0.0273 / -28.3 / -1.23 | -0.0062 / -3.4 / -0.32 | -0.0069 / -4.1 / -0.35 | -0.0138 / -10.8 / -0.71 | -0.0055 / -2.8 / -0.28 |
| S1+RF|SOL | -0.0176 / -731.6 / -10.94 | -0.0333 / -917.8 / -20.30 | -0.0020 / -103.4 / -1.25 | -0.0027 / -150.4 / -1.68 | -0.0096 / -501.5 / -5.97 | -0.0013 / -53.8 / -0.81 |
| FM-FULL|BASKET | -0.0180 / -739.7 / -14.73 | -0.0334 / -836.7 / -26.03 | -0.0027 / -211.0 / -2.69 | -0.0045 / -298.3 / -4.75 | -0.0113 / -612.3 / -10.33 | -0.0018 / -140.5 / -1.78 |
| FM-CALM|BASKET | -0.0196 / -433.0 / -13.50 | -0.0331 / -600.6 / -18.66 | -0.0038 / -117.8 / -2.51 | -0.0048 / -150.3 / -3.31 | -0.0113 / -308.7 / -7.40 | -0.0030 / -93.9 / -2.02 |
| FM-RANGE|BASKET | -0.0194 / -634.9 / -19.43 | -0.0311 / -710.5 / -21.12 | -0.0015 / -97.0 / -1.42 | -0.0022 / -141.5 / -2.15 | -0.0088 / -410.3 / -7.88 | -0.0007 / -50.2 / -0.69 |
| FM-NERV|BASKET | -0.0250 / -88.6 / -3.30 | -0.0374 / -136.8 / -4.51 | -0.0095 / -31.6 / -1.24 | -0.0103 / -34.7 / -1.35 | -0.0171 / -59.8 / -2.24 | -0.0087 / -28.5 / -1.14 |
| S1+RF|BASKET | -0.0157 / -981.1 / -19.22 | -0.0324 / -988.2 / -29.20 | -0.0004 / -75.1 / -0.49 | -0.0011 / -271.7 / -1.58 | -0.0081 / -903.9 / -11.22 | 0.0004 / 174.5 / 0.48 |
| S2+RF|U27 | -0.0154 / -62.6 / -1.60 | -0.0154 / -117.3 / -0.98 | 0.0002 / 38.8 / 0.02 | -0.0007 / 33.0 / -0.07 | -0.0074 / -11.9 / -0.77 | 0.0011 / 44.6 / 0.08 |

**results.md › HOLDOUT (Block B, INFORMATION-ONLY, run once): team-limit bo › HOLDOUT (Block B, INFORMATION-ONLY, run once): S1+RF long and short separately (KRK_PF; short side has no borrow/funding cost and cannot be done on US spot)**

| member | long n | long mean net | long total net USD | short n | short mean net | short total net USD | label |
|---|---|---|---|---|---|---|---|
| S1+RF|BTC | 187 | -0.0165 | -493.4 | 166 | -0.0164 | -396.3 | SCREEN (shorts unmeasured) |
| S1+RF|ETH | 174 | -0.0151 | -474.8 | 140 | -0.0121 | -272.7 | SCREEN (shorts unmeasured) |
| S1+RF|SOL | 164 | -0.0204 | -443.2 | 155 | -0.0145 | -288.4 | SCREEN (shorts unmeasured) |
| S1+RF|BASKET | 414 | -0.0170 | -594.0 | 354 | -0.0142 | -387.1 | SCREEN (shorts unmeasured) |

**results.md › HOLDOUT (Block B, INFORMATION-ONLY, run once): team-limit bo › HOLDOUT (Block B, INFORMATION-ONLY, run once): entry risk (0.5% sizing) and R-multiples, FM variants (KRK_PF)**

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

**results.md › HOLDOUT (Block B, INFORMATION-ONLY, run once): team-limit book vs 'source as written, not team limits' (FM variants, row KRK_PF), side by side**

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

**results.md › Descriptive full-window slices (holdout mode, no p-value, no gate): FM and S1/S2 members, KRK_PF total net USD (n trades)**

| member | 10y | 2022-2027 | 2026 |
|---|---|---|---|
| FM-FULL|BTC | -935.8 (336) | -297.3 (147) | -25.4 (25) |
| FM-CALM|BTC | -624.0 (169) | -304.4 (62) | -37.3 (8) |
| FM-RANGE|BTC | -881.2 (178) | -372.1 (109) | -47.7 (22) |
| FM-NERV|BTC | -95.5 (43) | -53.9 (20) | -13.3 (4) |
| S1+RF|BTC | -986.2 (788) | -102.4 (279) | -1.9 (9) |
| FM-FULL|ETH | -877.4 (340) | -355.1 (166) | -50.1 (29) |
| FM-CALM|ETH | -331.6 (142) | -211.4 (56) | -59.0 (8) |
| FM-RANGE|ETH | -819.4 (193) | -343.1 (109) | -50.5 (20) |
| FM-NERV|ETH | -66.9 (33) | -33.9 (12) | -19.7 (4) |
| S1+RF|ETH | -967.8 (988) | -255.3 (449) | -16.0 (64) |
| FM-FULL|SOL | -770.6 (199) | -682.6 (187) | -102.8 (40) |
| FM-CALM|SOL | -280.0 (69) | -253.8 (64) | -57.0 (11) |
| FM-RANGE|SOL | -691.3 (125) | -610.8 (116) | -101.8 (22) |
| FM-NERV|SOL | -25.7 (15) | -22.6 (14) | -3.4 (4) |
| S1+RF|SOL | -857.4 (540) | -803.8 (504) | -95.2 (98) |
| FM-FULL|BASKET | -971.5 (766) | -266.7 (419) | -16.7 (76) |
| FM-CALM|BASKET | -682.9 (340) | -363.1 (155) | -53.2 (23) |
| FM-RANGE|BASKET | -917.0 (419) | -348.8 (267) | -26.9 (46) |
| FM-NERV|BASKET | -164.5 (91) | -87.4 (46) | -26.0 (12) |
| S1+RF|BASKET | -987.9 (1128) | -27.7 (140) | -1.3 (5) |
| S2+RF|U27 | -116.1 (255) | -121.5 (253) | -7.8 (40) |


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/2026-12-04-four-mood/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). 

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
| FM-CALM, BASKET | $966.44 / $922.52 / $967.51 / $1,425.03 | $849.86 / $605.37 / $436.83 / $317.05 | $963.59 / $914.79 / $954.56 / $1,398.05 | $852.49 / $613.34 / $449.50 / $345.70 | $838.24 / $574.69 / $384.75 / $210.79 | $824.00 / $536.04 / $320.00 / $75.87 | $795.51 / $458.74 / $190.49 / -$193.96* | $916.59 / $787.25 / $740.88 / $952.82 | $909.46 / $767.93 / $708.51 / $885.37 | $895.22 / $729.28 / $643.75 / $750.45 |
| FM-CALM, BTC | $980.66 / $939.61 / $931.28 / $1,202.44 | $906.74 / $666.89 / $541.77 / $376.05 | $978.88 / $933.02 / $921.88 / $1,182.49 | $909.28 / $676.24 / $555.13 / $404.39 | $900.36 / $643.32 / $508.11 / $304.64 | $891.43 / $610.40 / $461.09 / $204.88 | $873.59 / $544.56 / $367.06 / $5.37 | $949.43 / $824.38 / $766.72 / $853.29 | $944.97 / $807.92 / $743.21 / $803.42 | $936.05 / $775.00 / $696.19 / $703.66 |
| FM-CALM, ETH | $978.20 / $991.35 / $1,033.47 / $1,259.89 | $918.87 / $855.77 / $758.45 / $668.39 | $976.74 / $988.02 / $1,026.70 / $1,245.34 | $919.81 / $857.92 / $762.81 / $677.78 | $912.51 / $841.24 / $728.98 / $605.02 | $905.21 / $824.56 / $695.15 / $532.25 | $890.61 / $791.20 / $627.48 / $386.72 | $952.65 / $932.98 / $915.05 / $1,005.22 | $949.00 / $924.64 / $898.14 / $968.83 | $941.71 / $907.96 / $864.31 / $896.07 |
| FM-CALM, SOL | $986.05 / $937.36 / $964.23 / $964.49 | $917.56 / $786.41 / $720.41 / $719.98 | $984.37 / $933.66 / $958.25 / $958.49 | $918.82 / $789.17 / $724.87 / $724.45 | $910.41 / $770.65 / $694.95 / $694.45 | $902.01 / $752.12 / $665.03 / $664.44 | $885.20 / $715.08 / $605.19 / $604.43 | $956.64 / $872.53 / $859.51 / $859.47 | $952.44 / $863.27 / $844.55 / $844.47 | $944.03 / $844.74 / $814.63 / $814.47 |
| FM-FULL, BASKET | $955.33 / $957.60 / $915.76 / $1,260.88 | $594.21 / $307.98 / $97.19 / $28.52 | $946.51 / $941.73 / $895.78 / $1,230.86 | $602.35 / $322.74 / $116.38 / $59.94 | $558.23 / $243.38 / $16.46 / -$90.17* | $514.11 / $164.02 / -$83.46* / -$240.29* | $425.86 / $5.31 / -$283.31* / -$540.52* | $800.90 / $679.85 / $566.03 / $735.47 | $778.84 / $640.17 / $516.07 / $660.41 | $734.72 / $560.81 / $416.15 / $510.30 |
| FM-FULL, BTC | $978.39 / $903.12 / $929.71 / $1,186.87 | $723.60 / $367.64 / $157.92 / $64.17 | $972.24 / $890.19 / $911.08 / $1,159.76 | $732.34 / $386.00 / $184.39 / $102.68 | $701.58 / $321.37 / $91.22 / -$32.85* | $670.83 / $256.73 / -$1.94* / -$168.37* | $609.31 / $127.45 / -$188.28* / -$439.42* | $870.74 / $676.88 / $603.63 / $712.53 | $855.37 / $644.56 / $557.05 / $644.77 | $824.61 / $579.92 / $463.89 / $509.25 |
| FM-FULL, ETH | $962.16 / $996.54 / $985.09 / $1,232.68 | $743.63 / $529.58 / $253.42 / $122.57 | $956.78 / $985.05 / $967.08 / $1,205.37 | $747.10 / $536.99 / $265.03 / $140.19 | $720.21 / $479.55 / $175.03 / $3.63 | $693.33 / $422.10 / $85.02 / -$132.93* | $639.56 / $307.22 / -$94.99* / -$406.06* | $868.07 / $795.48 / $670.06 / $754.71 | $854.63 / $766.76 / $625.06 / $686.43 | $827.74 / $709.32 / $535.05 / $549.87 |
| FM-FULL, SOL | $914.48 / $901.68 / $881.62 / $836.02 | $658.15 / $432.29 / $263.06 / $229.36 | $908.19 / $890.16 / $866.44 / $821.13 | $662.84 / $440.89 / $274.39 / $240.47 | $631.39 / $383.29 / $198.48 / $166.02 | $599.94 / $325.69 / $122.58 / $91.58 | $537.03 / $210.49 / -$29.23* / -$57.31* | $804.39 / $700.08 / $615.96 / $575.47 | $788.66 / $671.28 / $578.00 / $538.24 | $757.21 / $613.68 / $502.10 / $463.80 |
| FM-NERV, BASKET | $1,000.12 / $980.12 / $1,008.13 / $1,011.31 | $969.79 / $933.24 / $907.36 / $835.51 | $999.38 / $978.98 / $1,005.68 / $1,007.03 | $970.49 / $934.48 / $909.97 / $840.12 | $966.79 / $928.78 / $897.70 / $818.72 | $963.08 / $923.07 / $885.43 / $797.32 | $955.68 / $911.66 / $860.89 / $754.52 | $987.16 / $960.15 / $965.19 / $936.41 | $985.31 / $957.30 / $959.05 / $925.71 | $981.60 / $951.60 / $946.78 / $904.31 |
| FM-NERV, BTC | $1,000.41 / $978.79 / $1,018.47 / $1,024.82 | $985.46 / $944.04 / $943.79 / $904.47 | $1,000.05 / $977.95 / $1,016.67 / $1,021.92 | $985.98 / $945.24 / $946.35 / $908.60 | $984.17 / $941.04 / $937.34 / $894.07 | $982.37 / $936.85 / $928.33 / $879.55 | $978.76 / $928.46 / $910.30 / $850.49 | $994.10 / $964.11 / $986.92 / $973.97 | $993.19 / $962.01 / $982.41 / $966.71 | $991.39 / $957.82 / $973.40 / $952.18 |
| FM-NERV, ETH | $989.36 / $989.36 / $995.58 / $998.10 | $979.34 / $979.34 / $964.95 / $933.13 | $989.11 / $989.11 / $994.83 / $996.50 | $979.50 / $979.50 / $965.44 / $934.16 | $978.27 / $978.27 / $961.67 / $926.17 | $977.03 / $977.03 / $957.90 / $918.18 | $974.57 / $974.57 / $950.36 / $902.19 | $985.05 / $985.05 / $982.39 / $970.13 | $984.43 / $984.43 / $980.51 / $966.13 | $983.20 / $983.20 / $976.74 / $958.14 |
| FM-NERV, SOL | $1,007.04 / $1,004.19 / $999.90 / $997.93 | $996.48 / $991.06 / $977.30 / $974.29 | $1,006.78 / $1,003.87 / $999.34 / $997.35 | $996.67 / $991.30 / $977.72 / $974.73 | $995.37 / $989.69 / $974.94 / $971.83 | $994.08 / $988.08 / $972.17 / $968.93 | $991.48 / $984.85 / $966.63 / $963.13 | $1,002.50 / $998.55 / $990.19 / $987.78 | $1,001.86 / $997.74 / $988.81 / $986.33 | $1,000.56 / $996.13 / $986.03 / $983.43 |
| FM-RANGE, BASKET | $978.39 / $965.81 / $879.16 / $914.13 | $711.61 / $431.65 / $187.19 / $83.02 | $971.87 / $952.75 / $862.26 / $893.86 | $717.48 / $443.32 / $203.48 / $103.24 | $684.87 / $378.01 / $119.02 / $1.87 | $652.25 / $312.70 / $34.56 / -$99.49* | $587.03 / $182.08 / -$134.36* / -$302.21* | $864.24 / $737.22 / $583.55 / $559.36 | $847.94 / $704.57 / $541.32 / $508.68 | $815.32 / $639.26 / $456.86 / $407.32 |
| FM-RANGE, BTC | $984.29 / $967.25 / $923.89 / $911.78 | $758.03 / $548.68 / $275.65 / $118.83 | $978.83 / $957.14 / $908.24 / $892.63 | $765.79 / $563.04 / $297.88 / $146.02 | $738.47 / $512.51 / $219.63 / $50.30 | $711.16 / $461.98 / $141.38 / -$45.41* | $656.53 / $360.93 / -$15.12* / -$236.85* | $888.70 / $790.40 / $650.01 / $576.76 | $875.04 / $765.14 / $610.88 / $528.90 | $847.73 / $714.61 / $532.63 / $433.18 |
| FM-RANGE, ETH | $973.17 / $986.35 / $960.42 / $1,013.16 | $763.21 / $552.07 / $336.10 / $180.63 | $968.00 / $975.66 / $945.06 / $992.68 | $766.55 / $558.96 / $346.01 / $193.84 | $740.72 / $505.53 / $269.21 / $91.42 | $714.89 / $452.11 / $192.40 / -$10.99* | $663.23 / $345.26 / $38.80 / -$215.82* | $882.77 / $799.36 / $691.62 / $654.71 | $869.86 / $772.65 / $653.22 / $603.50 | $844.03 / $719.23 / $576.41 / $501.08 |
| FM-RANGE, SOL | $946.62 / $956.10 / $861.11 / $843.33 | $717.37 / $544.11 / $342.68 / $308.71 | $940.99 / $945.98 / $848.39 / $830.21 | $721.57 / $551.65 / $352.17 / $318.49 | $693.43 / $501.10 / $288.55 / $252.89 | $665.30 / $450.54 / $224.93 / $187.28 | $609.04 / $349.43 / $97.70 / $56.07 | $848.16 / $779.15 / $638.45 / $613.72 | $834.09 / $753.87 / $606.64 / $580.91 | $805.96 / $703.32 / $543.02 / $515.31 |
| M-0003 buy-and-hold, BTC | $514.22 / $648.42 / $949.33 / $60,059.83 | $501.81 / $634.90 / $933.32 / $59,554.13 | $513.92 / $648.09 / $948.94 / $60,047.62 | $502.24 / $635.37 / $933.87 / $59,571.48 | $500.74 / $633.73 / $931.93 / $59,510.44 | $499.24 / $632.10 / $930.00 / $59,449.39 | $496.25 / $628.84 / $926.13 / $59,327.31 | $508.98 / $642.71 / $942.56 / $59,846.17 | $508.23 / $641.89 / $941.60 / $59,815.65 | $506.73 / $640.26 / $939.66 / $59,754.61 |
| M-0003 buy-and-hold, ETH | $473.02 / $375.42 / $354.60 / $211,935.98 | $461.18 / $364.38 / $343.72 / $210,205.16 | $472.73 / $375.15 / $354.33 / $211,893.40 | $461.37 / $364.55 / $343.89 / $210,232.62 | $459.91 / $363.19 / $342.55 / $210,019.70 | $458.45 / $361.83 / $341.21 / $209,806.78 | $455.54 / $359.11 / $338.54 / $209,380.94 | $467.92 / $370.67 / $349.91 / $211,190.76 | $467.19 / $369.99 / $349.25 / $211,084.30 | $465.74 / $368.63 / $347.91 / $210,871.38 |
| M-0003 buy-and-hold, SOL | $459.81 / $356.58 / $327.98 / $1,491.30 | $448.04 / $345.66 / $317.29 / $1,471.13 | $459.52 / $356.31 / $327.72 / $1,490.81 | $448.26 / $345.86 / $317.49 / $1,471.50 | $446.82 / $344.52 / $316.18 / $1,469.03 | $445.37 / $343.18 / $314.86 / $1,466.55 | $442.49 / $340.50 / $312.24 / $1,461.60 | $454.76 / $351.89 / $323.39 / $1,482.64 | $454.03 / $351.22 / $322.73 / $1,481.40 | $452.59 / $349.88 / $321.42 / $1,478.93 |
| M-0003 buy-and-hold, basket | $482.35 / $460.14 / $543.97 / $1,088.45 | $470.34 / $448.31 / $531.44 / $1,071.47 | $482.06 / $459.85 / $543.66 / $1,088.03 | $470.62 / $448.59 / $531.75 / $1,071.87 | $469.15 / $447.15 / $530.22 / $1,069.80 | $467.69 / $445.70 / $528.69 / $1,067.72 | $464.76 / $442.82 / $525.64 / $1,063.58 | $477.22 / $455.09 / $538.62 / $1,081.19 | $476.49 / $454.37 / $537.86 / $1,080.16 | $475.02 / $452.92 / $536.33 / $1,078.09 |
| M-0003 buy-and-hold, basket_btceth | $493.62 / $511.92 / $651.96 / $135,997.90 | $481.49 / $499.64 / $638.52 / $134,879.65 | $493.32 / $511.62 / $651.64 / $135,970.51 | $481.80 / $499.96 / $638.88 / $134,902.05 | $480.32 / $498.46 / $637.24 / $134,765.07 | $478.85 / $496.97 / $635.61 / $134,628.09 | $475.89 / $493.98 / $632.34 / $134,354.12 | $488.45 / $506.69 / $646.24 / $135,518.47 | $487.71 / $505.94 / $645.42 / $135,449.98 | $486.23 / $504.44 / $643.79 / $135,313.00 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-04-four-mood/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| FM-FULL on BTC | rule | $723.60 | $367.64 | $157.92 | $64.17 |
| FM-FULL on BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| FM-CALM on BTC | rule | $906.74 | $666.89 | $541.77 | $376.05 |
| FM-CALM on BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| FM-RANGE on BTC | rule | $758.03 | $548.68 | $275.65 | $118.83 |
| FM-RANGE on BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| FM-NERV on BTC | rule | $985.46 | $944.04 | $943.79 | $904.47 |
| FM-NERV on BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| FM-FULL on ETH | rule | $743.63 | $529.58 | $253.42 | $122.57 |
| FM-FULL on ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| FM-CALM on ETH | rule | $918.87 | $855.77 | $758.45 | $668.39 |
| FM-CALM on ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| FM-RANGE on ETH | rule | $763.21 | $552.07 | $336.10 | $180.63 |
| FM-RANGE on ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| FM-NERV on ETH | rule | $979.34 | $979.34 | $964.95 | $933.13 |
| FM-NERV on ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| FM-FULL on BASKET | rule | $594.21 | $307.98 | $97.19 | $28.52 |
| FM-FULL on BASKET | B&H basket | $470.34 | $448.31 | $531.44 | $1,071.47 |
| FM-CALM on BASKET | rule | $849.86 | $605.37 | $436.83 | $317.05 |
| FM-CALM on BASKET | B&H basket | $470.34 | $448.31 | $531.44 | $1,071.47 |
| FM-RANGE on BASKET | rule | $711.61 | $431.65 | $187.19 | $83.02 |
| FM-RANGE on BASKET | B&H basket | $470.34 | $448.31 | $531.44 | $1,071.47 |
| FM-NERV on BASKET | rule | $969.79 | $933.24 | $907.36 | $835.51 |
| FM-NERV on BASKET | B&H basket | $470.34 | $448.31 | $531.44 | $1,071.47 |

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-04-four-mood/results-regimes.md`, section "Market conditions split, descriptive only, not gated; no verdict change" (descriptive only; quoted as written).


Set: `2026-12-04-four-mood`. Written 2026-12-05 12:58 PM MST. Report-layer only: this file reads saved per-trade outputs. No strategy was re-run and the holdout was not re-run. Verdicts in `results.md` are unchanged.

Rule: `findings/market-regimes/REGIME-RULE.md` (View 1: trailing 90-day mood of the coin itself). Rule file sha256 `eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225`.

- Price source: `raw/history10y/1d/<COIN>.parquet` (Coinbase daily closes; placeholder bars dropped).
- For coin C on UTC day D: R = close(D-1) / close(D-91) - 1 (closes up to the day before D).
- Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%.
- A trade gets the label of its own coin on its entry day (UTC date of the entry timestamp).
- Gross = return on the trade's own position size, before costs. Net = after the Kraken primary cost the backtest itself charged.
- Per-trade mean = average of those position-size returns. Regime total = those trades compounded on account equity (trade P&L / equity at entry), as if only those trades happened. Overlaps are ignored, so totals are a rough guide; means are the cleaner comparison.
- Win rate gross = share of trades with gross return > 0. Win rate net = share with net return > 0 (after Kraken costs).
- Cells with fewer than 30 trades are marked "too few to judge". Numbers in those cells are still the measured values, not estimates.
- Percentages in the tables are shown to 4 decimal places; full-precision values are in the stats CSV. Counts are exact integers.

Measured trades in the per-trade CSV: 8167.

## Not measured

- RF-HOLD (all universes, train and holdout) is not measured: the saved `trades_KRK_PF` rows have no coin, no entry/exit prices and no exit time, so a coin-level regime label and a gross return on position size cannot be formed. Logged row counts (all with 0 usable fields): RF-HOLD|BASKET train 968 / holdout 412; RF-HOLD|BTC 822 / 356; RF-HOLD|ETH 817 / 370; RF-HOLD|SOL 251 / 343.
- Four-mood 'source as written, not team limits' is not measured: the JSON report.source_as_written object has summary rows only, not a per-trade list with entry/exit time, coin, and gross and net return.

## Main table (top-line variants)

### Train (Block A)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| FM-FULL|BASKET | Rising | 231 | 78/231 (0.337662) | 57/231 (0.246753) | 0.0893% | -1.5528% | 17.7248% | -56.6045% |  |
| FM-FULL|BASKET | Sideways | 118 | 34/118 (0.288136) | 18/118 (0.152542) | 0.0494% | -1.5922% | 0.5475% | -43.5341% |  |
| FM-FULL|BASKET | Falling | 147 | 45/147 (0.306122) | 29/147 (0.197279) | -0.0575% | -1.6960% | 1.8193% | -49.4543% |  |
| FM-CALM|BASKET | Rising | 134 | 56/134 (0.417910) | 40/134 (0.298507) | 0.7280% | -0.9201% | 32.6738% | -26.5548% |  |
| FM-CALM|BASKET | Sideways | 64 | 28/64 (0.437500) | 16/64 (0.250000) | 0.8567% | -0.7925% | 17.3249% | -13.8759% |  |
| FM-CALM|BASKET | Falling | 48 | 20/48 (0.416667) | 11/48 (0.229167) | 0.3233% | -1.3150% | 4.4044% | -14.0466% |  |
| FM-RANGE|BASKET | Rising | 93 | 24/93 (0.258065) | 16/93 (0.172043) | -0.2976% | -1.9343% | -6.4265% | -42.0565% |  |
| FM-RANGE|BASKET | Sideways | 80 | 18/80 (0.225000) | 12/80 (0.150000) | -0.1439% | -1.7815% | -4.0983% | -37.4899% |  |
| FM-RANGE|BASKET | Falling | 89 | 21/89 (0.235955) | 15/89 (0.168539) | -0.1443% | -1.7854% | -3.5954% | -39.5748% |  |
| FM-NERV|BASKET | Rising | 41 | 14/41 (0.341463) | 13/41 (0.317073) | -0.2601% | -1.9000% | -0.1508% | -7.4840% |  |
| FM-NERV|BASKET | Sideways | 17 | 9/17 (0.529412) | 8/17 (0.470588) | 1.9303% | 0.2720% | 5.0954% | 0.8116% | too few to judge |
| FM-NERV|BASKET | Falling | 6 | 3/6 (0.500000) | 2/6 (0.333333) | -2.1662% | -3.7817% | -0.5368% | -1.4673% | too few to judge |
| S1+RF|BASKET | Rising | 546 | 263/546 (0.481685) | 235/546 (0.430403) | 0.3363% | -1.3070% | 70.9973% | -82.4768% |  |
| S1+RF|BASKET | Sideways | 264 | 125/264 (0.473485) | 87/264 (0.329545) | 0.2255% | -1.4196% | 25.8758% | -72.8165% |  |
| S1+RF|BASKET | Falling | 298 | 147/298 (0.493289) | 133/298 (0.446309) | 0.4815% | -1.1586% | 31.5929% | -66.1031% |  |
| S2+RF|U27 | Rising | 27 | 13/27 (0.481481) | 11/27 (0.407407) | -0.6333% | -2.2746% | -0.4480% | -2.1729% | too few to judge |
| S2+RF|U27 | Sideways | 44 | 17/44 (0.386364) | 12/44 (0.272727) | -1.4056% | -3.0405% | -4.3445% | -7.5009% |  |

_(first 45 of 185 lines; the rest is in the source file.)_

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-four-mood/AMENDMENT-1-2026-12-04-SOURCES-AND-ZERO-ATR.md` | mentions 1 line(s): L10; e.g. “- references/SOURCES.md section 6, heading "## 6. Mood and regime (four-mood "quant prompt")", entry heading "” |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-four-mood/AMENDMENT-2-2026-12-04-SOURCE-LINE-CLARIFIED.md` | mentions 1 line(s): L12; e.g. “- references/SOURCES.md section 6, heading "## 6. Mood and regime (four-mood "quant prompt")", entry heading "” |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-four-mood/AMENDMENT-3-2026-12-04-BINANCEUS-COST-ROW.md` |  |
| 2026-12-04 | Appendix A (counts) | `backtests/2026-12-04-four-mood/APPENDIX-A-2026-12-04-power-counts.md` | mentions 28 line(s): L7, L8, L9, L10, L11, L12 (+22 more); e.g. “/ FM-FULL/BTC / 991 / 412 / 169 / 172.06 / 70.58 / AT-RISK /” |
| 2026-12-04 | Study file | `backtests/2026-12-04-four-mood/report/regime-stats-2026-12-04-four-mood.csv` |  |
| 2026-12-04 | Study file | `backtests/2026-12-04-four-mood/report/trades-2026-12-04-four-mood.csv` |  |
| 2026-12-04 21:41 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L191` | four-mood PREREG (regime-switching CALM/RANGING/NERVOUS/FREE FALL/UNKNOWN on 1h; family FM-FULL, FM-CALM, FM-RANGE, FM-NERV, S1+RF, RF-HOLD x {BTC, ETH, SOL, BASKET} + S2 (sha c1f7654e5961) |
| 2026-12-04 22:08 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L207` | four-mood CODE LOCK (fm_params, fm_regime, killswitch, fm_engine, fm_s1s2 copy, fm_stats, r2_stats_copy, fm_pipeline, synthetic, selftest, guard_test, count_signals, run_ (sha a74c5e82aa67) |
| 2026-12-04 22:08 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L208` | four-mood APPENDIX A: Block A signal counts and power flags (counts only, no outcomes): 12 UNDERPOWERED-BY-COUNT, 4 AT-RISK, 9 OK-BY-COUNT at threshold 240 (sha a12045bfd3d4) |
| 2026-12-04 22:10 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L209` | four-mood SOURCES AMENDMENT (Amendment 1: cites references/SOURCES.md section 6, lines 148-154; binding source line per Lead Brain 22:09; wording difference vs SOURCES.md lin (sha f4d7fc48d97d) |
| 2026-12-04 22:11 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L210` | four-mood SOURCES AMENDMENT (Amendment 2: supersedes Amendment 1 binding source line only; new line per the Owner via Lead Brain 22:10; SOURCES.md section 6 Source line updated to  (sha f2a1c9fe0723) |
| 2026-12-04 22:30 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L216` | four-mood AMENDMENT 3: add BUS_TT and BUS_TT_2X as sensitivity/descriptive cost rows only (Binance.US base taker 0.02%/side + the same measured Kraken spread/slippage pro (sha 0190a77c2810) |
| 2026-12-04 22:57 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L222` | four-mood CODE LOCK v2 (Amendment 3: BUS_TT / BUS_TT_2X sensitivity rows; fm_params, fm_s1s2, fm_pipeline, selftest updated; other listed files unchanged), chmod 444, aft (sha 358cde3b7cd5) |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/2026-12-04-four-mood/COUNTS-train.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-four-mood/DATA-SOURCES.md` |  |
| ~2026-12-04 23:15 | README | `backtests/2026-12-04-four-mood/README.md` | mentions 1 line(s): L2; e.g. “- PREREG.md (chmod 444, sha c1f7654e5961f29364febac0d1cd60ee77c052e3082c92aea8da52b906b0692a, logged 21:41 MST” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-04-four-mood/data-snapshot/` | 64 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Amendment / addendum | `backtests/2026-12-04-four-mood/drafts/AMENDMENT-1-DRAFT-SOURCES-AND-ZERO-ATR.md` | mentions 1 line(s): L9; e.g. “- SOURCES.md section "## 6. Mood and regime (four-mood \"quant prompt\")", entry heading "### Four-mood regime” |
| ~2026-12-04 23:15 | Strategy note | `strategies/four-mood-regime.md` | listed in the catalog (prereg_path); mentions 1 line(s): L1; e.g. “# Four-mood regime switching” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-four-mood/PREREG.md` | listed in the catalog (prereg_path); mentions 13 line(s): L86, L87, L88, L89, L91, L93 (+7 more); e.g. “- FM-FULL: the full four-mood strategy (section 6).” |
| 2026-12-05 | Overseer review / clearance | `backtests/2026-12-04-four-mood/AMENDMENT-4-2026-12-05-O3-REVIEW.md` | mentions 8 line(s): L25, L26, L30, L31, L34, L71 (+2 more); e.g. “4. **CALM / NERVOUS / S2+RF R:R not enforced.** These carry the label "R:R NOT ENFORCED AT ENTRY (trailing exi” |
| 2026-12-05 | Appendix A (counts) | `backtests/2026-12-04-four-mood/APPENDIX-A-v2-2026-12-05-power-counts.md` | mentions 27 line(s): L9, L10, L11, L12, L13, L14 (+21 more); e.g. “/ FM-FULL/BTC / 991 / 412 / 169 / 172.06 / 70.58 / AT-RISK / 412 / 169, AT-RISK / 0 /” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-four-mood-review.md` | mentions 11 line(s): L33, L40, L42, L43, L50, L53 (+5 more); e.g. “- Thresholds: there is no tuning step (everything frozen from the prompt). The plateau test (G7) is real: it r” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-four-mood-v3-clearance.md` | mentions 5 line(s): L32, L33, L34, L46, L51; e.g. “/ 4 / R-multiple and cost-in-R reporting; CALM/NERVOUS/S2 label / MET / fm_report.r_report: mean win in R, mea” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-gross-six-review.md` | mentions 4 line(s): L37, L49, L71, L73; e.g. “- BUS_TT = 2 x 0.02% + measured Kraken RT, no 0.70% floor: 0.07% to 0.10% RT, far below the CEX floor. Sensiti” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md` | mentions 3 line(s): L51, L66, L90; e.g. “- SA: books keep gross exposure <= 1.0x equity (lookback Book MAX_EXP 1.0; sa_engine_r2 notional = min(0.5% x ” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md` | mentions 2 line(s): L21, L49; e.g. “- SCREEN: SA-W-4h, SA-W-1d, SA-W-1w, SA-F-4h, SA-F-1d, SA-F-1w, SA-P-4h, SA-P-1d, SA-FM-FULL/BTC, /ETH, /SOL, ” |
| ~2026-12-05 00:52 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/REVIEW-PACKET-for-O3.md` | mentions 5 line(s): L53, L84, L85, L86, L87; e.g. “- SHORT-ALLOWED, Holm m = 20: SA-S1, SA-V1, SA-V2, SA-V3, SA-V4, SA-V6, SA-S2-LS, SA-V5-LS, SA-W-4h, SA-W-1d, ” |
| ~2026-12-05 01:23 | README | `backtests/2026-12-05-shorts-futures-set/README.md` | mentions 1 line(s): L10; e.g. “/ SHORT-ALLOWED / prereg/PREREG-SHORT-ALLOWED.md / 20 / SA-S1, SA-V1, SA-V2, SA-V3, SA-V4, SA-V6, SA-S2-LS, SA” |
| ~2026-12-05 11:18 | Study folder (grouped) | `backtests/2026-12-04-four-mood/code/` | 17 files (code, logs, data, results csv, charts) |
| 2026-12-05 11:18 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L245` | four-mood AMENDMENT 4 (answers Overseer 3 review aaa80965, all 11 items by number; plus Lead Brain correction 11:14 MST: team-limit book scored, "source as written, not team  (sha d1e2e546dc91) |
| ~2026-12-05 11:19 | Counts (Appendix A input) | `backtests/2026-12-04-four-mood/COUNTS-train-v2.json` |  |
| ~2026-12-05 11:19 | Code lock / hashes | `backtests/2026-12-04-four-mood/prereg/CODE-HASHES.sha256` |  |
| ~2026-12-05 11:19 | Amendment / addendum | `backtests/2026-12-04-four-mood/selftest-part-amend4.json` |  |
| ~2026-12-05 11:19 | Self-test | `backtests/2026-12-04-four-mood/selftest-part-lookahead.json` |  |
| ~2026-12-05 11:19 | Self-test | `backtests/2026-12-04-four-mood/selftest-part-parity.json` |  |
| ~2026-12-05 11:19 | Self-test | `backtests/2026-12-04-four-mood/selftest-part-units.json` |  |
| ~2026-12-05 11:20 | Self-test | `backtests/2026-12-04-four-mood/selftest-part-driver.json` |  |
| ~2026-12-05 11:20 | Self-test | `backtests/2026-12-04-four-mood/selftest-part-plateau.json` |  |
| 2026-12-05 11:20 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L246` | four-mood APPENDIX A v2 under Amendment 4 (Block A signal counts and power flags, counts only, no outcomes; RANGING R:R >= 1.5 at fill): 12 UNDERPOWERED-BY-COUNT, 4 AT-RI (sha 7dd2b30bb91f) |
| ~2026-12-05 11:21 | Study file | `backtests/2026-12-04-four-mood/drafts/packet-v3-body.md` | mentions 5 line(s): L8, L9, L10, L18, L20; e.g. “/ 4 / CALM / NERVOUS / S2+RF "R:R NOT ENFORCED" label; R-multiples and cost in R / A.4. fm_params.RR_NOT_ENFOR” |
| ~2026-12-05 11:31 | Self-test | `backtests/2026-12-04-four-mood/selftest-part-planted.json` |  |
| ~2026-12-05 11:32 | Self-test | `backtests/2026-12-04-four-mood/selftest-part-null.json` |  |
| ~2026-12-05 11:38 | Study file | `backtests/2026-12-04-four-mood/guard-test-results.json` |  |
| ~2026-12-05 11:38 | Self-test | `backtests/2026-12-04-four-mood/selftest-results.json` |  |
| ~2026-12-05 11:39 | Review packet for Overseer 3 | `backtests/2026-12-04-four-mood/REVIEW-PACKET-for-O3-v3.md` | mentions 34 line(s): L28, L29, L37, L38, L39, L40 (+28 more); e.g. “- Planted edge (HL_TT row): FM-FULL/BASKET t_gate 12.13, p_rand and p_shuf both 0.000999. FM-CALM/AAA t_gate 7” |
| 2026-12-05 11:39 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L248` | four-mood CODE LOCK v3 (Amendment 4: 2% daily stop, 0.5% risk sizing, RANGING R:R >= 1.5 at fill, RF-HOLD NON-COMPLIANT p = 1, S1+RF sides, holdout t>3, DSR 25 + cumulati (sha 27cb20c9661a) |
| 2026-12-05 11:45 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L253` | four-mood clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding ("source as written, not team lim (sha 372c1fd4453f) |
| ~2026-12-05 11:46 | Results | `backtests/2026-12-04-four-mood/results-train.json` |  |
| ~2026-12-05 11:46 | Results | `backtests/2026-12-04-four-mood/results-train.md` | listed in the catalog (results_path); mentions 41 line(s): L9, L10, L11, L12, L13, L14 (+35 more); e.g. “/ FM-FULL/BTC / FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) / n=248 win=0.20161290322580644 mean_net=-0.015162761800929” |
| ~2026-12-05 11:46 | Study folder (grouped) | `backtests/2026-12-04-four-mood/results-train/` | 25 files (code, logs, data, results csv, charts) |
| ~2026-12-05 11:47 | Study folder (grouped) | `backtests/2026-12-04-four-mood/logs/` | 17 files (code, logs, data, results csv, charts) |
| ~2026-12-05 11:47 | Holdout lock | `backtests/2026-12-04-four-mood/results-holdout.LOCK` |  |
| ~2026-12-05 11:48 | Results | `backtests/2026-12-04-four-mood/results-holdout.json` |  |
| ~2026-12-05 11:48 | Results | `backtests/2026-12-04-four-mood/results-holdout.md` | listed in the catalog (results_path); mentions 41 line(s): L9, L10, L11, L12, L13, L14 (+35 more); e.g. “/ FM-FULL/BTC / FAIL (G2,G3,G4,G5,G6) / n=100 win=0.08 mean_net=-0.018745506690355688 t_gate=-15.0590366273702” |
| ~2026-12-05 11:48 | Study folder (grouped) | `backtests/2026-12-04-four-mood/results-holdout/` | 25 files (code, logs, data, results csv, charts) |
| ~2026-12-05 11:51 | Study file | `backtests/2026-12-04-four-mood/report/make_results_md.py` |  |
| ~2026-12-05 11:51 | Results | `backtests/2026-12-04-four-mood/results.md` | listed in the catalog (results_path); mentions 227 line(s): L21, L22, L23, L24, L25, L26 (+221 more); e.g. “/ FM-FULL/BTC / FAIL (G2,G3,G4,G5,G6,G7,G8,G9,G10) / 248 / 20.2% / -82.4% / -82.5% / -3.02 / -8.14 / 3332% / 1” |
| 2026-12-05 11:51 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L254` | four-mood RUN COMPLETE (train 11:45-11:46 MST, holdout once 11:47-11:48 MST; review sha prefix 372c1fd4; CODE LOCK v3 27cb20c9; backtest only): 0 of 25 SCREEN PASS; 0 tra (sha 4ceaec6a7495) |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 1 line(s): L298; e.g. “- Four-mood RF-HOLD: net-only log with no coin or prices” |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-four-mood/results-regimes.md` | mentions 127 line(s): L21, L30, L31, L32, L33, L34 (+121 more); e.g. “- RF-HOLD (all universes, train and holdout) is not measured: the saved `trades_KRK_PF` rows have no coin, no ” |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L261` | four-mood REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades onl (sha dea7fc4b1f25) |
| ~2026-12-05 12:59 | Code lock / hashes | `findings/market-regimes/tables/set-regimes-manifest.txt` | mentions 1 line(s): L9; e.g. “note: RF-HOLD and source-as-written not measured” |
| ~2026-12-05 13:22 | PREREG / plan | `backtests/2026-12-05-gross-six/PREREG.md` | mentions 8 line(s): L31, L33, L47, L63, L69, L121 (+2 more); e.g. “FM-CALM reads backtests/2026-12-04-four-mood/data-snapshot (MANIFEST.tsv sha256 914c5ad089f5fcd3782a4ca81af41f” |
| 2026-12-05 13:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L267` | gross-six PREREG (GROSS-SIX vs CONTROLS, descriptive comparison: S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM BASKET + six SP2 fewer-trade twins vs C3, M1, M2, be (sha 08e2ba0e8d80) |
| ~2026-12-05 13:37 | README | `backtests/2026-12-05-gross-six/README.md` | mentions 1 line(s): L9; e.g. “Data: Coinbase Exchange public candles via the round-2 ten-year snapshot (and the four-mood copy for FM-CALM).” |
| ~2026-12-05 13:37 | Review packet for Overseer 3 | `backtests/2026-12-05-gross-six/REVIEW-PACKET-for-O3.md` | mentions 3 line(s): L19, L29, L35; e.g. “/ four-mood data-snapshot MANIFEST.tsv (FM-CALM only, content-identical) / 914c5ad089f5fcd3782a4ca81af41faf59d” |
| ~2026-12-05 13:54 | Results | `backtests/2026-12-05-gross-six/results.md` | mentions 100 line(s): L77, L78, L79, L80, L81, L82 (+94 more); e.g. “/ FM-CALM / KRK_TAKER / 246 / +27.2% / -45.57% / -48.10% / -1.47 / -4.26 / +0.202% / -0.242% / 1.0000 / /” |
| ~2026-12-05 13:56 | Amendment / addendum | `backtests/2026-12-05-gross-six/report/ADDENDUM-C-LABELS.md` | mentions 42 line(s): L7, L21, L61, L62, L63, L64 (+36 more); e.g. “**C4 header:** S1, S2, V3: CONTAMINATED (picked after 2025-26 was seen). WC-PHI-FULL, PHI-NEST, FM-CALM: Block” |
| 2026-12-05 14:03 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L297` | short-allowed clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, NOT EXECUTABLE BY the Owner, research only; all review conditions accepted as binding (OKX proxy  (sha eed0a9f8482a) |
| ~2026-12-05 14:25 | Study file | `backtests/2026-12-05-shorts-futures-set/results/SA/regime-split-train.md` | mentions 20 line(s): L87, L88, L89, L90, L91, L92 (+14 more); e.g. “/ SA-FM-FULL/BTC / Rising / 12 / -0.222% / -2.114% / -0.322% / 0.000% / too few to judge /” |
| ~2026-12-05 14:28 | Study file | `backtests/2026-12-05-shorts-futures-set/results/SA/regime-split-holdout.md` | mentions 20 line(s): L87, L88, L89, L90, L91, L92 (+14 more); e.g. “/ SA-FM-FULL/BTC / Rising / 56 / -0.272% / -1.845% / -0.372% / 3.571% / ok /” |
| ~2026-12-05 14:30 | Results | `backtests/2026-12-05-shorts-futures-set/results/SA/results.md` | mentions 57 line(s): L8, L33, L34, L35, L36, L58 (+51 more); e.g. “- SA-FM-FULL /BTC//ETH//SOL//BASKET: RISK-RULE-NON-COMPLIANT SCREEN. SA-S2-LS and SA-V5-LS: R:R-NON-COMPLIANT ” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-sa-results-review.md` | mentions 1 line(s): L4; e.g. “Train: shorts lose hard: S1 -98.9% (t -10.7), V1 -98.2%, V3 -98.8%, V4 -84.1%, F-4h -87.0%, P-4h -82.4%. Best:” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 3 line(s): L16, L395, L410; e.g. “Scope of this block: the 15 catalog methods with status "tested" from M-0040 to M-0082 in catalog order: M-004” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L394; e.g. “### M-0082 Four-mood regime switching” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-OTHER.md` | mentions 2 line(s): L34, L39; e.g. “### M-0082 Four-mood regime switching” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-four-mood/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 34 line(s): L1, L22, L39, L40, L41, L42 (+28 more); e.g. “# What if I had started: four-mood regime switching (M-0082)” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L27; e.g. “/ 17 / M-0082-T1 / M-0082 / Four-mood regime switching / tested / T1 slot, single cell; T2: none / timing file” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L23; e.g. “- M-0082 Four-mood regime switching (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-OTHER.md` | mentions 1 line(s): L12; e.g. “### M-0082-T1 (parent M-0082 Four-mood regime switching)” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L187; e.g. “### Four-mood regime switching: calm, ranging, nervous, free fall” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L29; e.g. “/ 17 / M-0082-T1 / M-0082 / Four-mood regime switching / tested / T1 slot, single cell; T2: none / timing file” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L25; e.g. “- M-0082 Four-mood regime switching (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-OTHER.md` | mentions 1 line(s): L14; e.g. “### M-0082-T1 (parent M-0082 Four-mood regime switching)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L579, L1173, L1266; e.g. “/ Market moods / Four-mood regime switching / QUEUED / — / — / Calm / ranging / nervous / free fall. After sca” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 19 line(s): L124, L278, L544, L545, L546, L547 (+13 more); e.g. “/ M-0082 / Four-mood regime switching / tested; Several members INSUFFICIENT SAMPLE (n<100), including all FM-” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L29; e.g. “/ 17 / M-0082-T1 / M-0082 / Four-mood regime switching / tested / T1 slot, single cell; T2: none / timing file” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L25; e.g. “- M-0082 Four-mood regime switching (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-OTHER.md` | mentions 1 line(s): L15; e.g. “### M-0082-T1 (parent M-0082 Four-mood regime switching)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 3 line(s): L31, L100, L190; e.g. “- Four-mood FM-CALM on the basket: 246 trades and net -455.7455 equal the locked train result.” |

Trail size: 92 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×6; Appendix A (counts) ×2; Code lock / hashes ×2; Counts (Appendix A input) ×2; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×3; Overseer review / clearance ×6; PREREG / plan ×7; PREREG-LOG row ×1; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×2; PREREG-LOG: amendment ×6; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×1; README ×3; Results ×9; Review packet for Overseer 3 ×3; SOURCES.md line ×1; Self-test ×8; Strategy note ×1; Study file ×17; Study folder (grouped) ×5.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
