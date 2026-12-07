# GROSS-SIX: report-layer addendum (Overseer 3 conditions C1-C4, C7-C9)

**DESCRIPTIVE COMPARISON. No gate, no verdict. Not a pass, not a CANDIDATE, not a reason to paper-trade.**

Backtest only: no paper, no live, no funds, no Binance.US order, no posting. The word "confirmed" is not used. A book that beats a control is described as "beat in a viewed window", never as an edge.

**C4 header:** S1, S2, V3: CONTAMINATED (picked after 2025-26 was seen). WC-PHI-FULL, PHI-NEST, FM-CALM: Block B VIEWED; Block A MIXED. All six SELECTED ON THE WHOLE WINDOW. INFO-ONLY HOLDOUT: Block B can fail a book but can never promote one. Twins (-SP): new rules applied to books whose outcomes were already seen. Survivorship (2026 coin list). Spread proxy (one 2026-12-03 snapshot). SOL not measured before its start (2021-06-18). Coinbase prices with Kraken costs.

**C3:** KRK_TAKER is the only basis; BUS_TT is SENSITIVITY ONLY (0.07% to 0.10% RT, below the 0.70% CEX floor; LOWER BOUND for the 8 unmeasured coins); KRK_MAKER is SENSITIVITY ONLY and assumes every order fills; GROSS is before fees; none of them can rescue or promote a book.

**C7:** strategy-minus-control is not exposure-matched. BASKET control rows in Block A and the full window: late start 2021-06-18; months before it count the control as 0 P&L; not period-matched; read BTC or basket_btceth for a period-matched view.

**C8 (every p and CI):** uncorrected, descriptive: 120 comparisons per cost row per block; not a test result.

**C5:** DSR N used = 371; true cumulative count 359 per the 13:36 NOTE row, PREREG floor 352; run at 371 as the stricter side. DSR is descriptive.

**C9 run notes:** run_gs.BLOCKS_OVERRIDE is empty and gs_regime.SNAP is None in the real run (assigned only in selftest_gs.py; run_gs.main never sets them). Code sha at run time equals the locked CODE-HASHES (driver verify_code; CODE-HASHES sha f36112d603ca9b3e9a65c58c558cfdbee7b3814183ed225c76514abc491e848f). PREREG sha 08e2ba0e8d8004de454446cf99c7649bdb5e09b52c434411a83fa905881003a8. Review prefix 3ad8e6f85b7a24fe.

**C3 Kraken RT per coin:** BTC 1.656828%, ETH 1.625796%, SOL 1.629840% (full table in results.md). BUS_TT BTC 0.096828%, ETH 0.065796%, SOL 0.069840%.

**C2 risk-rule labels:** S2: R:R-NON-COMPLIANT SCREEN (fixed equal-weight sizing, no 0.5% risk sizing, no profit target; 2 ATR stop overlay); WC-PHI-FULL: R:R-NON-COMPLIANT SCREEN (no profit target; 5% stop); FM-CALM: R:R NOT ENFORCED AT ENTRY (trailing exit, no target); S1: includes simulated SHORT legs, not a manual Binance.US spot buy; V3: includes simulated SHORT legs, not a manual Binance.US spot buy; PHI-NEST: gross R:R exactly 1.5; net R:R lower. Twins carry the label of their original. Controls: ACCUMULATION / BUY-AND-HOLD BENCHMARK: no stop, no 0.5% sizing, no R:R; not a trade signal. None of the twelve books or the controls can go to paper without a new prereg and the full path (30 days paper, small size, the Owner's approval).

**Control names:** BEST-WEEKLY = W-Sun and BEST-BIWEEKLY = B-Sun (WEEKLY-DOW Block A picks, hand-off sha 0517d6a48e820345984e4b5b0c7e00c3913c23779ec2ccf80565db415d440562). They were selected on Block A only, so Block B rows are out-of-selection.

## 1. Kraken taker row (the only basis): all 12 books, Blocks A (train), B (holdout), full

Edge bar (information only, 1x Kraken taker row only, the 3.20% 2x row was not run): bar met / bar not met. Any n under 100 reads INSUFFICIENT SAMPLE (no verdict).

| book | block | trades | win rate | total return | max DD | Sharpe | t (net/eq) | sign-flip p (uncorrected) | DSR (N=371) | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| S1 | A | 1414 | 42.5% | -99.01% | -99.01% | -5.69 | -18.24 | 1.0000 | 0.0000 |  |
| S1 | B | 1052 | 32.3% | -98.89% | -98.89% | -8.22 | -22.58 | 1.0000 | 0.0000 |  |
| S1 | full | 1414 | 42.5% | -99.01% | -99.01% | -4.72 | -18.24 | 1.0000 | 0.0000 |  |
| S1-SP | A | 1082 | 39.0% | -98.75% | -98.75% | -5.77 | -19.63 | 1.0000 | 0.0000 |  |
| S1-SP | B | 1018 | 36.1% | -98.59% | -98.59% | -7.96 | -21.07 | 1.0000 | 0.0000 |  |
| S1-SP | full | 1095 | 38.5% | -98.95% | -98.96% | -4.91 | -20.10 | 1.0000 | 0.0000 |  |
| S2 | A | 296 | 36.1% | -9.34% | -19.64% | -0.21 | -0.72 | 0.7560 | 0.0000 |  |
| S2 | B | 469 | 33.5% | -22.98% | -29.21% | -0.71 | -1.57 | 0.9378 | 0.0000 |  |
| S2 | full | 768 | 34.2% | -31.66% | -35.63% | -0.44 | -1.78 | 0.9630 | 0.0000 |  |
| S2-SP | A | 162 | 37.0% | 2.49% | -15.83% | 0.09 | 0.37 | 0.3641 | 0.0000 |  |
| S2-SP | B | 252 | 32.9% | -16.05% | -26.01% | -0.50 | -1.17 | 0.8720 | 0.0000 |  |
| S2-SP | full | 418 | 34.2% | -15.19% | -26.01% | -0.18 | -0.65 | 0.7292 | 0.0000 |  |
| V3 | A | 1909 | 34.1% | -98.96% | -98.97% | -2.58 | -8.00 | 1.0000 | 0.0000 |  |
| V3 | B | 1188 | 28.0% | -98.80% | -98.82% | -5.94 | -15.04 | 1.0000 | 0.0000 |  |
| V3 | full | 1911 | 34.1% | -99.00% | -99.01% | -2.18 | -8.07 | 1.0000 | 0.0000 |  |
| V3-SP | A | 1225 | 30.5% | -98.25% | -98.27% | -3.84 | -12.49 | 1.0000 | 0.0000 |  |
| V3-SP | B | 1068 | 26.6% | -98.21% | -98.30% | -5.51 | -14.13 | 1.0000 | 0.0000 |  |
| V3-SP | full | 1248 | 30.3% | -98.72% | -98.72% | -3.40 | -13.18 | 1.0000 | 0.0000 |  |
| WC-PHI-FULL | A | 67 | 35.8% | -3.31% | -6.82% | -0.12 | -0.44 | 0.6739 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| WC-PHI-FULL | B | 46 | 13.0% | -9.62% | -19.66% | -0.57 | -0.76 | 0.6687 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| WC-PHI-FULL | full | 113 | 26.5% | -12.61% | -19.66% | -0.29 | -0.88 | 0.7743 | 0.0000 |  |
| WC-PHI-FULL-SP | A | 36 | 38.9% | -4.88% | -7.32% | -0.30 | -1.09 | 0.8584 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| WC-PHI-FULL-SP | B | 21 | 14.3% | 0.83% | -10.37% | 0.09 | 0.12 | 0.5021 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| WC-PHI-FULL-SP | full | 57 | 29.8% | -4.09% | -10.37% | -0.13 | -0.27 | 0.5311 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST | A | 67 | 44.8% | -7.37% | -9.58% | -0.41 | -1.53 | 0.9341 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST | B | 58 | 25.9% | -15.98% | -15.98% | -1.75 | -4.26 | 0.9999 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST | full | 125 | 36.0% | -22.18% | -24.03% | -0.87 | -3.86 | 1.0000 | 0.0000 |  |
| PHI-NEST-SP | A | 49 | 46.9% | -4.70% | -6.24% | -0.32 | -1.10 | 0.8677 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST-SP | B | 42 | 23.8% | -13.03% | -13.03% | -1.78 | -4.00 | 0.9999 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST-SP | full | 91 | 36.3% | -17.11% | -18.46% | -0.82 | -3.33 | 0.9991 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| FM-CALM | A | 246 | 27.2% | -45.57% | -48.10% | -1.47 | -4.26 | 1.0000 | 0.0000 |  |
| FM-CALM | B | 97 | 11.3% | -43.30% | -43.68% | -3.73 | -12.66 | 1.0000 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| FM-CALM | full | 340 | 23.2% | -68.29% | -69.76% | -2.01 | -7.59 | 1.0000 | 0.0000 |  |
| FM-CALM-SP | A | 127 | 22.0% | -35.55% | -37.00% | -1.49 | -4.59 | 1.0000 | 0.0000 |  |
| FM-CALM-SP | B | 63 | 14.3% | -29.71% | -30.19% | -2.86 | -9.01 | 1.0000 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| FM-CALM-SP | full | 190 | 19.5% | -54.70% | -55.72% | -1.89 | -7.61 | 1.0000 | 0.0000 |  |

## 2. Edge bar (information only; 1x Kraken taker; selected on the whole window; no path to CANDIDATE or paper)
| book | bar | Block A n | A t | Block B n | B t | reading |
|---|---|---:|---:|---:|---:|---|
| S1 | False | 1414 | -18.24 | 1052 | -22.58 | bar not met |
| S1-SP | False | 1082 | -19.63 | 1018 | -21.07 | bar not met |
| S2 | False | 296 | -0.72 | 469 | -1.57 | bar not met |
| S2-SP | False | 162 | 0.37 | 252 | -1.17 | bar not met |
| V3 | False | 1909 | -8.00 | 1188 | -15.04 | bar not met |
| V3-SP | False | 1225 | -12.49 | 1068 | -14.13 | bar not met |
| WC-PHI-FULL | False | 67 | -0.44 | 46 | -0.76 | bar not met; INSUFFICIENT SAMPLE (no verdict) where n under 100 |
| WC-PHI-FULL-SP | False | 36 | -1.09 | 21 | 0.12 | bar not met; INSUFFICIENT SAMPLE (no verdict) where n under 100 |
| PHI-NEST | False | 67 | -1.53 | 58 | -4.26 | bar not met; INSUFFICIENT SAMPLE (no verdict) where n under 100 |
| PHI-NEST-SP | False | 49 | -1.10 | 42 | -4.00 | bar not met; INSUFFICIENT SAMPLE (no verdict) where n under 100 |
| FM-CALM | False | 246 | -4.26 | 97 | -12.66 | bar not met; INSUFFICIENT SAMPLE (no verdict) where n under 100 |
| FM-CALM-SP | False | 127 | -4.59 | 63 | -9.01 | bar not met; INSUFFICIENT SAMPLE (no verdict) where n under 100 |

## 3. Cost rows: total return of each $1,000 book (KRK_TAKER basis; others sensitivity only)
| book | block | KRK_TAKER | BUS_TT (sens.) | KRK_MAKER (sens.) | GROSS | trades KRK / BUS / MAKER / GROSS |
|---|---|---:|---:|---:|---:|---|
| S1 | A | -99.01% | 206.20% | -98.72% | 1545.16% | 1414 / 11157 / 3162 / 11240 |
| S1 | B | -98.89% | -32.40% | -98.63% | 111.40% | 1052 / 6433 / 2348 / 6520 |
| S1 | full | -99.01% | 101.24% | -98.92% | 3182.90% | 1414 / 17644 / 3189 / 17822 |
| S1-SP | A | -98.75% | 16.78% | -98.15% | 167.07% | 1082 / 4598 / 2368 / 4609 |
| S1-SP | B | -98.59% | -53.79% | -98.29% | -10.90% | 1018 / 3630 / 2089 / 3654 |
| S1-SP | full | -98.95% | -45.54% | -98.54% | 138.82% | 1095 / 8243 / 2417 / 8290 |
| S2 | A | -9.34% | 10.61% | 0.40% | 11.80% | 296 / 296 / 296 / 296 |
| S2 | B | -22.98% | 4.62% | -9.87% | 6.43% | 469 / 469 / 469 / 469 |
| S2 | full | -31.66% | 13.34% | -11.40% | 16.55% | 768 / 768 / 768 / 768 |
| S2-SP | A | 2.49% | 14.81% | 8.64% | 15.52% | 162 / 162 / 162 / 162 |
| S2-SP | B | -16.05% | -0.94% | -8.61% | -0.03% | 252 / 252 / 252 / 252 |
| S2-SP | full | -15.19% | 12.21% | -2.09% | 13.94% | 418 / 418 / 418 / 418 |
| V3 | A | -98.96% | 4085.87% | -98.47% | 13923.34% | 1909 / 7356 / 5023 / 7378 |
| V3 | B | -98.80% | 70.75% | -98.50% | 260.38% | 1188 / 3889 / 2550 / 3918 |
| V3 | full | -99.00% | 6791.84% | -98.81% | 46408.70% | 1911 / 11324 / 5063 / 11348 |
| V3-SP | A | -98.25% | 63.00% | -96.63% | 159.43% | 1225 / 2670 / 2394 / 2683 |
| V3-SP | B | -98.21% | -8.33% | -95.89% | 30.79% | 1068 / 2056 / 1824 / 2073 |
| V3-SP | full | -98.72% | 48.41% | -98.11% | 240.22% | 1248 / 4742 / 2559 / 4769 |
| WC-PHI-FULL | A | -3.31% | 7.40% | 2.05% | 8.04% | 67 / 67 / 67 / 67 |
| WC-PHI-FULL | B | -9.62% | -2.88% | -6.22% | -2.56% | 46 / 46 / 46 / 46 |
| WC-PHI-FULL | full | -12.61% | 4.31% | -4.30% | 5.27% | 113 / 113 / 113 / 113 |
| WC-PHI-FULL-SP | A | -4.88% | 0.63% | -2.09% | 0.96% | 36 / 36 / 36 / 36 |
| WC-PHI-FULL-SP | B | 0.83% | 4.23% | 2.56% | 4.39% | 21 / 21 / 21 / 21 |
| WC-PHI-FULL-SP | full | -4.09% | 4.89% | 0.42% | 5.39% | 57 / 57 / 57 / 57 |
| PHI-NEST | A | -7.37% | 6.45% | -0.94% | 7.20% | 67 / 67 / 67 / 67 |
| PHI-NEST | B | -15.98% | -7.32% | -11.65% | -6.77% | 58 / 58 / 58 / 58 |
| PHI-NEST | full | -22.18% | -1.35% | -12.48% | -0.06% | 125 / 125 / 125 / 125 |
| PHI-NEST-SP | A | -4.70% | 4.91% | 0.12% | 5.44% | 49 / 49 / 49 / 49 |
| PHI-NEST-SP | B | -13.03% | -6.52% | -9.75% | -6.11% | 42 / 42 / 42 / 42 |
| PHI-NEST-SP | full | -17.11% | -1.94% | -9.64% | -1.00% | 91 / 91 / 91 / 91 |
| FM-CALM | A | -45.57% | 58.54% | -7.57% | 68.11% | 246 / 263 / 261 / 263 |
| FM-CALM | B | -43.30% | -11.78% | -30.87% | -9.39% | 97 / 118 / 112 / 119 |
| FM-CALM | full | -68.29% | 40.79% | -33.80% | 52.33% | 340 / 381 / 365 / 382 |
| FM-CALM-SP | A | -35.55% | 10.79% | -14.47% | 14.06% | 127 / 129 / 127 / 129 |
| FM-CALM-SP | B | -29.71% | -7.06% | -20.52% | -5.58% | 63 / 66 / 67 / 66 |
| FM-CALM-SP | full | -54.70% | 2.97% | -31.89% | 7.70% | 190 / 195 / 194 / 195 |

## 4. Controls on the $1,000 basis (total return; buys filled / scheduled in the KRK row)
| control | asset | block | KRK_TAKER | BUS_TT (sens.) | KRK_MAKER (sens.) | GROSS | max DD (KRK) | Sharpe (KRK) | buys | note |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| C3 | BTC | A | 4236.48% | 4304.66% | 4271.31% | 4308.93% | -83.57% | 1.08 | 1/1 |  |
| C3 | BTC | B | 18.16% | 20.02% | 19.11% | 20.13% | -59.31% | 0.36 | 1/1 |  |
| C3 | BTC | full | 5109.17% | 5191.07% | 5151.01% | 5196.19% | -83.57% | 0.92 | 1/1 |  |
| C3 | ETH | A | 26764.50% | 27186.89% | 26980.29% | 27204.85% | -93.87% | 1.29 | 1/1 |  |
| C3 | ETH | B | -33.87% | -32.83% | -33.34% | -32.78% | -67.80% | 0.12 | 1/1 |  |
| C3 | ETH | full | 17956.98% | 18240.88% | 18102.02% | 18252.96% | -93.87% | 1.03 | 1/1 |  |
| C3 | SOL | A | 159.12% | 163.20% | 161.21% | 163.38% | -96.34% | 0.55 | 1/1 | late start 2021-06-18; not period-matched |
| C3 | SOL | B | -37.63% | -36.65% | -37.13% | -36.61% | -77.23% | 0.19 | 1/1 |  |
| C3 | SOL | full | 64.26% | 66.85% | 65.58% | 66.96% | -96.34% | 0.44 | 1/1 | late start 2021-06-18; not period-matched |
| C3 | basket | A | 53.94% | 56.36% | 55.17% | 56.47% | -88.47% | 0.37 | 1/1 | late start 2021-06-18; not period-matched |
| C3 | basket | B | -17.78% | -16.49% | -17.12% | -16.42% | -65.19% | 0.17 | 1/1 |  |
| C3 | basket | full | 19.32% | 21.19% | 20.28% | 21.29% | -88.47% | 0.30 | 1/1 | late start 2021-06-18; not period-matched |
| C3 | basket_btceth | A | 15500.49% | 15745.77% | 15625.80% | 15756.89% | -92.50% | 1.24 | 1/1 |  |
| C3 | basket_btceth | B | -7.85% | -6.41% | -7.11% | -6.33% | -62.49% | 0.20 | 1/1 |  |
| C3 | basket_btceth | full | 11533.07% | 11715.98% | 11626.51% | 11724.57% | -92.50% | 0.99 | 1/1 |  |
| M1 | BTC | A | 519.17% | 528.90% | 524.14% | 529.51% | -75.20% | 0.76 | 85/85 |  |
| M1 | BTC | B | -33.17% | -32.12% | -32.64% | -32.06% | -51.45% | -0.42 | 35/35 |  |
| M1 | BTC | full | 446.33% | 454.92% | 450.72% | 455.46% | -72.07% | 0.60 | 120/120 |  |
| M1 | ETH | A | 1262.28% | 1283.70% | 1273.22% | 1284.61% | -82.42% | 0.88 | 85/85 |  |
| M1 | ETH | B | -40.60% | -39.67% | -40.12% | -39.63% | -57.33% | -0.35 | 35/35 |  |
| M1 | ETH | full | 565.92% | 576.39% | 571.27% | 576.83% | -78.56% | 0.62 | 120/120 |  |
| M1 | SOL | A | 220.54% | 225.58% | 223.11% | 225.81% | -64.35% | 0.66 | 31/31 | late start 2021-06-18; not period-matched |
| M1 | SOL | B | -46.38% | -45.53% | -45.95% | -45.50% | -59.92% | -0.38 | 35/35 |  |
| M1 | SOL | full | 23.88% | 25.82% | 24.87% | 25.91% | -74.24% | 0.26 | 66/66 | late start 2021-06-18; not period-matched |
| M1 | basket | A | 93.55% | 96.59% | 95.11% | 96.74% | -45.43% | 0.57 | 93/31 | late start 2021-06-18; not period-matched |
| M1 | basket | B | -40.05% | -39.11% | -39.57% | -39.06% | -55.53% | -0.43 | 105/35 |  |
| M1 | basket | full | 2.89% | 4.51% | 3.72% | 4.59% | -64.19% | 0.16 | 198/66 | late start 2021-06-18; not period-matched |
| M1 | basket_btceth | A | 890.72% | 906.30% | 898.68% | 907.06% | -77.64% | 0.84 | 170/85 |  |
| M1 | basket_btceth | B | -36.89% | -35.89% | -36.38% | -35.84% | -54.19% | -0.42 | 70/35 |  |
| M1 | basket_btceth | full | 506.12% | 515.65% | 510.99% | 516.14% | -75.98% | 0.61 | 240/120 |  |
| M2 | BTC | A | 519.66% | 529.40% | 524.64% | 530.01% | -75.20% | 0.76 | 169/169 |  |
| M2 | BTC | B | -33.33% | -32.28% | -32.79% | -32.21% | -51.77% | -0.41 | 70/70 |  |
| M2 | BTC | full | 445.88% | 454.46% | 450.26% | 455.00% | -72.06% | 0.60 | 239/239 |  |
| M2 | ETH | A | 1190.39% | 1210.68% | 1200.75% | 1211.54% | -81.46% | 0.87 | 169/169 |  |
| M2 | ETH | B | -41.00% | -40.08% | -40.53% | -40.04% | -57.74% | -0.35 | 70/70 |  |
| M2 | ETH | full | 530.58% | 540.50% | 535.65% | 540.92% | -78.45% | 0.61 | 239/239 |  |
| M2 | SOL | A | 221.50% | 226.56% | 224.08% | 226.78% | -63.80% | 0.66 | 61/61 | late start 2021-06-18; not period-matched |
| M2 | SOL | B | -46.47% | -45.63% | -46.04% | -45.59% | -60.16% | -0.37 | 70/70 |  |
| M2 | SOL | full | 23.51% | 25.45% | 24.50% | 25.54% | -74.31% | 0.25 | 131/131 | late start 2021-06-18; not period-matched |
| M2 | basket | A | 94.78% | 97.84% | 96.34% | 97.99% | -44.64% | 0.58 | 183/61 | late start 2021-06-18; not period-matched |
| M2 | basket | B | -40.27% | -39.33% | -39.79% | -39.28% | -55.81% | -0.43 | 210/70 |  |
| M2 | basket | full | 2.91% | 4.53% | 3.73% | 4.61% | -64.22% | 0.16 | 393/131 | late start 2021-06-18; not period-matched |
| M2 | basket_btceth | A | 855.03% | 870.04% | 862.70% | 870.78% | -77.53% | 0.83 | 338/169 |  |
| M2 | basket_btceth | B | -37.16% | -36.18% | -36.66% | -36.12% | -54.51% | -0.41 | 140/70 |  |
| M2 | basket_btceth | full | 488.23% | 497.48% | 492.96% | 497.96% | -75.79% | 0.60 | 478/239 |  |
| BEST-WEEKLY | BTC | A | 508.46% | 518.03% | 513.35% | 518.62% | -75.17% | 0.76 | 366/366 |  |
| BEST-WEEKLY | BTC | B | -33.26% | -32.21% | -32.72% | -32.14% | -51.98% | -0.41 | 152/152 |  |
| BEST-WEEKLY | BTC | full | 436.02% | 444.44% | 440.32% | 444.97% | -71.96% | 0.60 | 518/518 |  |
| BEST-WEEKLY | ETH | A | 1128.27% | 1147.59% | 1138.14% | 1148.41% | -80.62% | 0.86 | 366/366 |  |
| BEST-WEEKLY | ETH | B | -41.15% | -40.23% | -40.68% | -40.19% | -57.99% | -0.35 | 152/152 |  |
| BEST-WEEKLY | ETH | full | 500.60% | 510.04% | 505.42% | 510.44% | -78.35% | 0.60 | 518/518 |  |
| BEST-WEEKLY | SOL | A | 223.02% | 228.10% | 225.61% | 228.33% | -65.31% | 0.66 | 133/133 | late start 2021-06-18; not period-matched |
| BEST-WEEKLY | SOL | B | -46.72% | -45.89% | -46.30% | -45.85% | -60.46% | -0.37 | 152/152 |  |
| BEST-WEEKLY | SOL | full | 23.97% | 25.92% | 24.97% | 26.01% | -74.37% | 0.26 | 285/285 | late start 2021-06-18; not period-matched |
| BEST-WEEKLY | basket | A | 95.47% | 98.54% | 97.04% | 98.69% | -45.87% | 0.57 | 399/133 | late start 2021-06-18; not period-matched |
| BEST-WEEKLY | basket | B | -40.38% | -39.44% | -39.90% | -39.39% | -56.04% | -0.42 | 456/152 |  |
| BEST-WEEKLY | basket | full | 3.17% | 4.80% | 4.00% | 4.88% | -64.30% | 0.16 | 855/285 | late start 2021-06-18; not period-matched |
| BEST-WEEKLY | basket_btceth | A | 818.37% | 832.81% | 825.74% | 833.52% | -77.44% | 0.83 | 732/366 |  |
| BEST-WEEKLY | basket_btceth | B | -37.21% | -36.22% | -36.70% | -36.17% | -54.73% | -0.41 | 304/152 |  |
| BEST-WEEKLY | basket_btceth | full | 468.31% | 477.24% | 472.87% | 477.71% | -75.63% | 0.60 | 1036/518 |  |
| BEST-BIWEEKLY | BTC | A | 515.96% | 525.65% | 520.91% | 526.25% | -75.20% | 0.76 | 183/183 |  |
| BEST-BIWEEKLY | BTC | B | -33.08% | -32.02% | -32.54% | -31.96% | -52.11% | -0.40 | 76/76 |  |
| BEST-BIWEEKLY | BTC | full | 442.44% | 450.97% | 446.80% | 451.50% | -72.04% | 0.60 | 259/259 |  |
| BEST-BIWEEKLY | ETH | A | 1183.39% | 1203.56% | 1193.70% | 1204.42% | -81.48% | 0.87 | 183/183 |  |
| BEST-BIWEEKLY | ETH | B | -41.16% | -40.24% | -40.69% | -40.20% | -58.16% | -0.35 | 76/76 |  |
| BEST-BIWEEKLY | ETH | full | 526.77% | 536.62% | 531.80% | 537.04% | -78.44% | 0.61 | 259/259 |  |
| BEST-BIWEEKLY | SOL | A | 224.29% | 229.39% | 226.90% | 229.62% | -64.94% | 0.66 | 66/66 | late start 2021-06-18; not period-matched |
| BEST-BIWEEKLY | SOL | B | -46.82% | -45.98% | -46.39% | -45.94% | -60.73% | -0.36 | 76/76 |  |
| BEST-BIWEEKLY | SOL | full | 24.01% | 25.96% | 25.01% | 26.05% | -74.39% | 0.26 | 142/142 | late start 2021-06-18; not period-matched |
| BEST-BIWEEKLY | basket | A | 95.60% | 98.68% | 97.17% | 98.83% | -45.47% | 0.58 | 198/66 | late start 2021-06-18; not period-matched |
| BEST-BIWEEKLY | basket | B | -40.35% | -39.41% | -39.87% | -39.36% | -56.24% | -0.42 | 228/76 |  |
| BEST-BIWEEKLY | basket | full | 3.02% | 4.64% | 3.84% | 4.72% | -64.33% | 0.16 | 426/142 | late start 2021-06-18; not period-matched |
| BEST-BIWEEKLY | basket_btceth | A | 849.68% | 864.61% | 857.30% | 865.34% | -77.53% | 0.83 | 366/183 |  |
| BEST-BIWEEKLY | basket_btceth | B | -37.12% | -36.13% | -36.61% | -36.08% | -54.88% | -0.40 | 152/76 |  |
| BEST-BIWEEKLY | basket_btceth | full | 484.60% | 493.80% | 489.30% | 494.27% | -75.78% | 0.60 | 518/259 |  |

## 5.BTC.A Strategy minus control: end-equity difference in USD, KRK_TAKER row (strategy-minus-control is not exposure-matched; p uncorrected, descriptive: 120 comparisons per cost row per block; not a test result)

| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |
|---|---:|---:|---:|---:|---:|
| S1 | -43354.85 (p 0.3646) | -6181.73 (p 0.3172) | -6186.67 (p 0.3228) | -6074.65 (p 0.3206) | -6149.69 (p 0.3292) |
| S1-SP | -43352.26 (p 0.3582) | -6179.13 (p 0.3200) | -6184.07 (p 0.3149) | -6072.06 (p 0.3167) | -6147.10 (p 0.3199) |
| S2 | -42458.18 (p 0.3906) | -5285.06 (p 0.3907) | -5290.00 (p 0.3927) | -5177.98 (p 0.3995) | -5253.03 (p 0.4012) |
| S2-SP | -42339.85 (p 0.3735) | -5166.72 (p 0.3976) | -5171.66 (p 0.3995) | -5059.65 (p 0.3980) | -5134.69 (p 0.4005) |
| V3 | -43354.39 (p 0.3626) | -6181.26 (p 0.3182) | -6186.20 (p 0.3136) | -6074.18 (p 0.3203) | -6149.23 (p 0.3159) |
| V3-SP | -43347.32 (p 0.3592) | -6174.19 (p 0.3108) | -6179.13 (p 0.3130) | -6067.11 (p 0.3245) | -6142.16 (p 0.3218) |
| WC-PHI-FULL | -42397.87 (p 0.3800) | -5224.74 (p 0.4021) | -5229.68 (p 0.3925) | -5117.66 (p 0.4049) | -5192.71 (p 0.4039) |
| WC-PHI-FULL-SP | -42413.58 (p 0.3770) | -5240.46 (p 0.4019) | -5245.40 (p 0.4022) | -5133.38 (p 0.3957) | -5208.43 (p 0.3978) |
| PHI-NEST | -42438.48 (p 0.3761) | -5265.35 (p 0.4036) | -5270.29 (p 0.3909) | -5158.27 (p 0.4030) | -5233.32 (p 0.3964) |
| PHI-NEST-SP | -42411.76 (p 0.3752) | -5238.64 (p 0.4008) | -5243.58 (p 0.4034) | -5131.56 (p 0.4073) | -5206.61 (p 0.4054) |
| FM-CALM | -42820.54 (p 0.3658) | -5647.41 (p 0.3633) | -5652.35 (p 0.3632) | -5540.34 (p 0.3574) | -5615.38 (p 0.3669) |
| FM-CALM-SP | -42720.28 (p 0.3746) | -5547.15 (p 0.3671) | -5552.09 (p 0.3688) | -5440.07 (p 0.3735) | -5515.12 (p 0.3720) |

## 5.BTC.B Strategy minus control: end-equity difference in USD, KRK_TAKER row (strategy-minus-control is not exposure-matched; p uncorrected, descriptive: 120 comparisons per cost row per block; not a test result)

| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |
|---|---:|---:|---:|---:|---:|
| S1 | -1170.47 (p 0.4820) | -657.15 (p 0.3713) | -655.61 (p 0.3803) | -656.28 (p 0.3824) | -658.12 (p 0.3861) |
| S1-SP | -1167.52 (p 0.4754) | -654.20 (p 0.3262) | -652.66 (p 0.3245) | -653.33 (p 0.3335) | -655.17 (p 0.3281) |
| S2 | -411.40 (p 0.7618) | +101.92 (p 0.8033) | +103.46 (p 0.8031) | +102.79 (p 0.8084) | +100.95 (p 0.8143) |
| S2-SP | -342.14 (p 0.8071) | +171.18 (p 0.6902) | +172.71 (p 0.6963) | +172.05 (p 0.6902) | +170.21 (p 0.7054) |
| V3 | -1169.62 (p 0.4721) | -656.29 (p 0.3209) | -654.76 (p 0.3237) | -655.43 (p 0.3352) | -657.27 (p 0.3282) |
| V3-SP | -1163.66 (p 0.4632) | -650.34 (p 0.2814) | -648.81 (p 0.2837) | -649.47 (p 0.2904) | -651.31 (p 0.2857) |
| WC-PHI-FULL | -277.80 (p 0.8446) | +235.52 (p 0.6098) | +237.06 (p 0.6235) | +236.39 (p 0.6231) | +234.55 (p 0.6257) |
| WC-PHI-FULL-SP | -173.26 (p 0.9038) | +340.06 (p 0.4811) | +341.59 (p 0.4790) | +340.93 (p 0.4728) | +339.09 (p 0.4957) |
| PHI-NEST | -341.45 (p 0.8254) | +171.87 (p 0.7418) | +173.41 (p 0.7338) | +172.74 (p 0.7402) | +170.90 (p 0.7466) |
| PHI-NEST-SP | -311.89 (p 0.8445) | +201.44 (p 0.6893) | +202.97 (p 0.6919) | +202.30 (p 0.7090) | +200.46 (p 0.7049) |
| FM-CALM | -614.57 (p 0.6857) | -101.25 (p 0.8501) | -99.71 (p 0.8486) | -100.38 (p 0.8515) | -102.22 (p 0.8504) |
| FM-CALM-SP | -478.74 (p 0.7558) | +34.58 (p 0.9478) | +36.12 (p 0.9514) | +35.45 (p 0.9456) | +33.61 (p 0.9482) |

## 5.BTC.full Strategy minus control: end-equity difference in USD, KRK_TAKER row (strategy-minus-control is not exposure-matched; p uncorrected, descriptive: 120 comparisons per cost row per block; not a test result)

| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |
|---|---:|---:|---:|---:|---:|
| S1 | -52081.73 (p 0.5154) | -5453.34 (p 0.5000) | -5448.83 (p 0.5043) | -5350.23 (p 0.4963) | -5414.46 (p 0.5014) |
| S1-SP | -52081.22 (p 0.5220) | -5452.84 (p 0.4996) | -5448.32 (p 0.5020) | -5349.72 (p 0.5019) | -5413.95 (p 0.5089) |
| S2 | -51408.24 (p 0.5318) | -4779.86 (p 0.5494) | -4775.34 (p 0.5394) | -4676.74 (p 0.5434) | -4740.98 (p 0.5423) |
| S2-SP | -51243.60 (p 0.5279) | -4615.22 (p 0.5658) | -4610.70 (p 0.5617) | -4512.10 (p 0.5598) | -4576.34 (p 0.5627) |
| V3 | -52081.69 (p 0.5159) | -5453.31 (p 0.4928) | -5448.79 (p 0.4894) | -5350.19 (p 0.4999) | -5414.42 (p 0.4981) |
| V3-SP | -52078.82 (p 0.5252) | -5450.44 (p 0.4998) | -5445.92 (p 0.4935) | -5347.32 (p 0.5043) | -5411.56 (p 0.5085) |
| WC-PHI-FULL | -51217.76 (p 0.5354) | -4589.37 (p 0.5693) | -4584.86 (p 0.5586) | -4486.26 (p 0.5679) | -4550.49 (p 0.5659) |
| WC-PHI-FULL-SP | -51132.53 (p 0.5254) | -4504.14 (p 0.5758) | -4499.63 (p 0.5781) | -4401.03 (p 0.5821) | -4465.26 (p 0.5774) |
| PHI-NEST | -51313.42 (p 0.5320) | -4685.04 (p 0.5639) | -4680.52 (p 0.5607) | -4581.92 (p 0.5670) | -4646.16 (p 0.5611) |
| PHI-NEST-SP | -51262.80 (p 0.5300) | -4634.42 (p 0.5726) | -4629.91 (p 0.5650) | -4531.30 (p 0.5761) | -4595.54 (p 0.5723) |
| FM-CALM | -51774.61 (p 0.5230) | -5146.23 (p 0.5217) | -5141.72 (p 0.5263) | -5043.11 (p 0.5261) | -5107.35 (p 0.5298) |
| FM-CALM-SP | -51638.66 (p 0.5223) | -5010.28 (p 0.5283) | -5005.77 (p 0.5423) | -4907.16 (p 0.5434) | -4971.40 (p 0.5366) |

## 5.basket_btceth.A Strategy minus control: end-equity difference in USD, KRK_TAKER row (strategy-minus-control is not exposure-matched; p uncorrected, descriptive: 120 comparisons per cost row per block; not a test result)

| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |
|---|---:|---:|---:|---:|---:|
| S1 | not measured | not measured | not measured | not measured | not measured |
| S1-SP | not measured | not measured | not measured | not measured | not measured |
| S2 | not measured | not measured | not measured | not measured | not measured |
| S2-SP | not measured | not measured | not measured | not measured | not measured |
| V3 | not measured | not measured | not measured | not measured | not measured |
| V3-SP | not measured | not measured | not measured | not measured | not measured |
| WC-PHI-FULL | not measured | not measured | not measured | not measured | not measured |
| WC-PHI-FULL-SP | not measured | not measured | not measured | not measured | not measured |
| PHI-NEST | not measured | not measured | not measured | not measured | not measured |
| PHI-NEST-SP | not measured | not measured | not measured | not measured | not measured |
| FM-CALM | not measured | not measured | not measured | not measured | not measured |
| FM-CALM-SP | not measured | not measured | not measured | not measured | not measured |

## 5.basket_btceth.B Strategy minus control: end-equity difference in USD, KRK_TAKER row (strategy-minus-control is not exposure-matched; p uncorrected, descriptive: 120 comparisons per cost row per block; not a test result)

| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |
|---|---:|---:|---:|---:|---:|
| S1 | not measured | not measured | not measured | not measured | not measured |
| S1-SP | not measured | not measured | not measured | not measured | not measured |
| S2 | not measured | not measured | not measured | not measured | not measured |
| S2-SP | not measured | not measured | not measured | not measured | not measured |
| V3 | not measured | not measured | not measured | not measured | not measured |
| V3-SP | not measured | not measured | not measured | not measured | not measured |
| WC-PHI-FULL | not measured | not measured | not measured | not measured | not measured |
| WC-PHI-FULL-SP | not measured | not measured | not measured | not measured | not measured |
| PHI-NEST | not measured | not measured | not measured | not measured | not measured |
| PHI-NEST-SP | not measured | not measured | not measured | not measured | not measured |
| FM-CALM | not measured | not measured | not measured | not measured | not measured |
| FM-CALM-SP | not measured | not measured | not measured | not measured | not measured |

## 5.basket_btceth.full Strategy minus control: end-equity difference in USD, KRK_TAKER row (strategy-minus-control is not exposure-matched; p uncorrected, descriptive: 120 comparisons per cost row per block; not a test result)

| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |
|---|---:|---:|---:|---:|---:|
| S1 | not measured | not measured | not measured | not measured | not measured |
| S1-SP | not measured | not measured | not measured | not measured | not measured |
| S2 | not measured | not measured | not measured | not measured | not measured |
| S2-SP | not measured | not measured | not measured | not measured | not measured |
| V3 | not measured | not measured | not measured | not measured | not measured |
| V3-SP | not measured | not measured | not measured | not measured | not measured |
| WC-PHI-FULL | not measured | not measured | not measured | not measured | not measured |
| WC-PHI-FULL-SP | not measured | not measured | not measured | not measured | not measured |
| PHI-NEST | not measured | not measured | not measured | not measured | not measured |
| PHI-NEST-SP | not measured | not measured | not measured | not measured | not measured |
| FM-CALM | not measured | not measured | not measured | not measured | not measured |
| FM-CALM-SP | not measured | not measured | not measured | not measured | not measured |

## 5.basket.A Strategy minus control: end-equity difference in USD, KRK_TAKER row (strategy-minus-control is not exposure-matched; p uncorrected, descriptive: 120 comparisons per cost row per block; not a test result)
BASKET control rows in Block A and the full window: late start 2021-06-18; months before it count the control as 0 P&L; not period-matched; read BTC or basket_btceth for a period-matched view

| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |
|---|---:|---:|---:|---:|---:|
| S1 | -1529.42 (p 0.4258) | -1925.56 (p 0.0102) | -1937.86 (p 0.0086) | -1944.73 (p 0.0090) | -1946.08 (p 0.0099) |
| S1-SP | -1526.83 (p 0.4290) | -1922.97 (p 0.0049) | -1935.26 (p 0.0033) | -1942.14 (p 0.0051) | -1943.48 (p 0.0034) |
| S2 | -632.76 (p 0.7358) | -1028.89 (p 0.1317) | -1041.19 (p 0.1242) | -1048.06 (p 0.1269) | -1049.41 (p 0.1286) |
| S2-SP | -514.42 (p 0.7751) | -910.56 (p 0.1596) | -922.86 (p 0.1502) | -929.73 (p 0.1529) | -931.08 (p 0.1592) |
| V3 | -1528.96 (p 0.4260) | -1925.10 (p 0.0105) | -1937.39 (p 0.0110) | -1944.26 (p 0.0140) | -1945.61 (p 0.0124) |
| V3-SP | -1521.89 (p 0.4268) | -1918.03 (p 0.0040) | -1930.32 (p 0.0043) | -1937.20 (p 0.0044) | -1938.54 (p 0.0052) |
| WC-PHI-FULL | -572.44 (p 0.7670) | -968.58 (p 0.1907) | -980.87 (p 0.1889) | -987.74 (p 0.1948) | -989.09 (p 0.1864) |
| WC-PHI-FULL-SP | -588.16 (p 0.7549) | -984.30 (p 0.1780) | -996.59 (p 0.1833) | -1003.46 (p 0.1873) | -1004.81 (p 0.1739) |
| PHI-NEST | -613.05 (p 0.7539) | -1009.19 (p 0.1773) | -1021.48 (p 0.1738) | -1028.35 (p 0.1772) | -1029.70 (p 0.1712) |
| PHI-NEST-SP | -586.34 (p 0.7570) | -982.47 (p 0.1870) | -994.77 (p 0.1757) | -1001.64 (p 0.1888) | -1002.99 (p 0.1791) |
| FM-CALM | -995.11 (p 0.5944) | -1391.25 (p 0.0530) | -1403.55 (p 0.0492) | -1410.42 (p 0.0500) | -1411.77 (p 0.0558) |
| FM-CALM-SP | -894.85 (p 0.6419) | -1290.99 (p 0.0758) | -1303.28 (p 0.0716) | -1310.15 (p 0.0767) | -1311.50 (p 0.0741) |

## 5.basket.B Strategy minus control: end-equity difference in USD, KRK_TAKER row (strategy-minus-control is not exposure-matched; p uncorrected, descriptive: 120 comparisons per cost row per block; not a test result)

| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |
|---|---:|---:|---:|---:|---:|
| S1 | -811.06 (p 0.6329) | -588.37 (p 0.4437) | -586.21 (p 0.4492) | -585.09 (p 0.4437) | -585.37 (p 0.4500) |
| S1-SP | -808.11 (p 0.6218) | -585.42 (p 0.3743) | -583.26 (p 0.3939) | -582.13 (p 0.3913) | -582.41 (p 0.3934) |
| S2 | -51.99 (p 0.9690) | +170.70 (p 0.6761) | +172.86 (p 0.6858) | +173.98 (p 0.6740) | +173.70 (p 0.6864) |
| S2-SP | +17.27 (p 0.9892) | +239.96 (p 0.5781) | +242.12 (p 0.5788) | +243.24 (p 0.5758) | +242.96 (p 0.5724) |
| V3 | -810.21 (p 0.6254) | -587.52 (p 0.3901) | -585.36 (p 0.3875) | -584.23 (p 0.3952) | -584.51 (p 0.3960) |
| V3-SP | -804.25 (p 0.6165) | -581.56 (p 0.3494) | -579.40 (p 0.3531) | -578.28 (p 0.3532) | -578.56 (p 0.3651) |
| WC-PHI-FULL | +81.61 (p 0.9539) | +304.30 (p 0.5382) | +306.46 (p 0.5300) | +307.59 (p 0.5445) | +307.31 (p 0.5390) |
| WC-PHI-FULL-SP | +186.14 (p 0.9009) | +408.83 (p 0.4139) | +410.99 (p 0.4132) | +412.12 (p 0.4081) | +411.84 (p 0.4225) |
| PHI-NEST | +17.96 (p 0.9894) | +240.65 (p 0.6505) | +242.81 (p 0.6592) | +243.93 (p 0.6565) | +243.65 (p 0.6581) |
| PHI-NEST-SP | +47.52 (p 0.9751) | +270.21 (p 0.6162) | +272.37 (p 0.6016) | +273.50 (p 0.6108) | +273.22 (p 0.6234) |
| FM-CALM | -255.16 (p 0.8723) | -32.47 (p 0.9501) | -30.31 (p 0.9566) | -29.18 (p 0.9584) | -29.46 (p 0.9583) |
| FM-CALM-SP | -119.33 (p 0.9417) | +103.36 (p 0.8460) | +105.52 (p 0.8445) | +106.64 (p 0.8517) | +106.36 (p 0.8506) |

## 5.basket.full Strategy minus control: end-equity difference in USD, KRK_TAKER row (strategy-minus-control is not exposure-matched; p uncorrected, descriptive: 120 comparisons per cost row per block; not a test result)
BASKET control rows in Block A and the full window: late start 2021-06-18; months before it count the control as 0 P&L; not period-matched; read BTC or basket_btceth for a period-matched view

| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |
|---|---:|---:|---:|---:|---:|
| S1 | -1183.23 (p 0.7131) | -1018.99 (p 0.5711) | -1019.14 (p 0.5732) | -1021.79 (p 0.5665) | -1020.23 (p 0.5713) |
| S1-SP | -1182.72 (p 0.7078) | -1018.48 (p 0.5645) | -1018.63 (p 0.5596) | -1021.28 (p 0.5718) | -1019.72 (p 0.5708) |
| S2 | -509.75 (p 0.8633) | -345.51 (p 0.8245) | -345.65 (p 0.8235) | -348.30 (p 0.8340) | -346.75 (p 0.8365) |
| S2-SP | -345.11 (p 0.9041) | -180.87 (p 0.9092) | -181.01 (p 0.9153) | -183.66 (p 0.9109) | -182.11 (p 0.9130) |
| V3 | -1183.19 (p 0.7156) | -1018.95 (p 0.5698) | -1019.10 (p 0.5741) | -1021.75 (p 0.5702) | -1020.19 (p 0.5692) |
| V3-SP | -1180.33 (p 0.7120) | -1016.08 (p 0.5629) | -1016.23 (p 0.5574) | -1018.88 (p 0.5665) | -1017.33 (p 0.5720) |
| WC-PHI-FULL | -319.26 (p 0.9227) | -155.02 (p 0.9244) | -155.17 (p 0.9290) | -157.82 (p 0.9274) | -156.26 (p 0.9282) |
| WC-PHI-FULL-SP | -234.03 (p 0.9363) | -69.79 (p 0.9688) | -69.94 (p 0.9649) | -72.59 (p 0.9666) | -71.03 (p 0.9647) |
| PHI-NEST | -414.92 (p 0.9012) | -250.68 (p 0.8917) | -250.83 (p 0.8879) | -253.48 (p 0.8873) | -251.93 (p 0.8881) |
| PHI-NEST-SP | -364.31 (p 0.9096) | -200.07 (p 0.9115) | -200.22 (p 0.9082) | -202.86 (p 0.9061) | -201.31 (p 0.9074) |
| FM-CALM | -876.12 (p 0.7806) | -711.88 (p 0.6949) | -712.03 (p 0.6821) | -714.67 (p 0.6961) | -713.12 (p 0.6878) |
| FM-CALM-SP | -740.17 (p 0.8200) | -575.93 (p 0.7377) | -576.08 (p 0.7389) | -578.72 (p 0.7515) | -577.17 (p 0.7487) |

Other cost rows of every comparison and the bootstrap CIs are in results.json (comparisons); each carries the C8 label.

## 6. Market conditions (REGIME-RULE View 1: Rising R > +15%, Sideways within +-15%, Falling R < -15%; R = close(D-1)/close(D-91) - 1; trades of Blocks A and B pooled; per-trade file results/per-trade-KRK_TAKER-labeled.csv)

Mean return per trade (or per buy for controls) in % of its own size. before fees = GROSS; after Kraken taker is the basis; BUS_TT, maker and the REGIME-RULE 0.10% 'Binance.US-like' view are gross minus that round trip on the same trades (sensitivity). n under 30 = too few to judge. Descriptive only, no gate.

| book | mood | n | before fees | after Kraken taker | after BUS_TT | after Kraken maker | after 0.10% | win rate (Kraken) | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| S1 | Rising | 1440 | 0.133% | -1.509% | 0.053% | -0.707% | 0.033% | 41.0% |  |
| S1 | Sideways | 540 | -0.022% | -1.663% | -0.103% | -0.863% | -0.122% | 30.9% |  |
| S1 | Falling | 439 | 0.165% | -1.475% | 0.084% | -0.676% | 0.065% | 37.6% |  |
| S1 | buckets sum to total | 2466 | | | | | | | True |
| S1-SP | Rising | 794 | 0.148% | -1.493% | 0.066% | -0.694% | 0.048% | 40.1% |  |
| S1-SP | Sideways | 528 | 0.123% | -1.520% | 0.039% | -0.721% | 0.023% | 33.1% |  |
| S1-SP | Falling | 697 | 0.238% | -1.402% | 0.158% | -0.602% | 0.138% | 39.2% |  |
| S1-SP | buckets sum to total | 2100 | | | | | | | True |
| S2 | Rising | 267 | 0.906% | -0.745% | 0.823% | 0.063% | 0.806% | 36.0% |  |
| S2 | Sideways | 220 | 0.653% | -0.999% | 0.567% | -0.193% | 0.553% | 30.5% |  |
| S2 | Falling | 278 | 0.161% | -1.490% | 0.072% | -0.688% | 0.061% | 36.3% |  |
| S2 | buckets sum to total | 765 | | | | | | | True |
| S2-SP | Rising | 146 | 0.650% | -1.001% | 0.564% | -0.196% | 0.550% | 36.3% |  |
| S2-SP | Sideways | 122 | 1.810% | 0.153% | 1.728% | 0.968% | 1.710% | 34.4% |  |
| S2-SP | Falling | 146 | -0.746% | -2.389% | -0.835% | -1.595% | -0.846% | 32.9% |  |
| S2-SP | buckets sum to total | 414 | | | | | | | True |
| V3 | Rising | 1338 | 0.341% | -1.304% | 0.259% | -0.501% | 0.241% | 32.5% |  |
| V3 | Sideways | 684 | 0.290% | -1.353% | 0.207% | -0.553% | 0.190% | 30.3% |  |
| V3 | Falling | 958 | 0.499% | -1.142% | 0.418% | -0.342% | 0.399% | 32.5% |  |
| V3 | buckets sum to total | 3097 | | | | | | | True |
| V3-SP | Rising | 854 | 0.235% | -1.409% | 0.153% | -0.607% | 0.135% | 30.9% |  |
| V3-SP | Sideways | 610 | 0.024% | -1.616% | -0.057% | -0.817% | -0.076% | 27.9% |  |
| V3-SP | Falling | 738 | 0.088% | -1.551% | 0.008% | -0.752% | -0.012% | 26.4% |  |
| V3-SP | buckets sum to total | 2293 | | | | | | | True |
| WC-PHI-FULL | Rising | 23 | -1.332% | -2.948% | -1.399% | -2.159% | -1.432% | 21.7% | too few to judge |
| WC-PHI-FULL | Sideways | 31 | 4.423% | 2.724% | 4.320% | 3.560% | 4.323% | 35.5% |  |
| WC-PHI-FULL | Falling | 59 | -0.752% | -2.381% | -0.827% | -1.587% | -0.852% | 23.7% |  |
| WC-PHI-FULL | buckets sum to total | 113 | | | | | | | True |
| WC-PHI-FULL-SP | Rising | 11 | -0.194% | -1.817% | -0.259% | -1.019% | -0.294% | 27.3% | too few to judge |
| WC-PHI-FULL-SP | Sideways | 18 | 6.044% | 4.333% | 5.943% | 5.183% | 5.944% | 44.4% | too few to judge |
| WC-PHI-FULL-SP | Falling | 28 | -1.657% | -3.284% | -1.737% | -2.497% | -1.757% | 21.4% | too few to judge |
| WC-PHI-FULL-SP | buckets sum to total | 57 | | | | | | | True |
| PHI-NEST | Rising | 56 | 1.338% | -0.323% | 1.248% | 0.488% | 1.238% | 41.1% |  |
| PHI-NEST | Sideways | 33 | 0.673% | -0.981% | 0.584% | -0.176% | 0.573% | 36.4% |  |
| PHI-NEST | Falling | 36 | -0.979% | -2.623% | -1.070% | -1.830% | -1.079% | 27.8% |  |
| PHI-NEST | buckets sum to total | 125 | | | | | | | True |
| PHI-NEST-SP | Rising | 38 | 0.001% | -1.649% | -0.088% | -0.848% | -0.099% | 36.8% |  |
| PHI-NEST-SP | Sideways | 24 | 0.961% | -0.696% | 0.872% | 0.112% | 0.861% | 41.7% | too few to judge |
| PHI-NEST-SP | Falling | 29 | -0.694% | -2.340% | -0.785% | -1.545% | -0.794% | 31.0% | too few to judge |
| PHI-NEST-SP | buckets sum to total | 91 | | | | | | | True |
| FM-CALM | Rising | 183 | 0.523% | -1.122% | 0.442% | -0.318% | 0.423% | 26.2% |  |
| FM-CALM | Sideways | 93 | 0.359% | -1.287% | 0.276% | -0.484% | 0.259% | 19.4% |  |
| FM-CALM | Falling | 67 | 0.106% | -1.531% | 0.030% | -0.730% | 0.006% | 17.9% |  |
| FM-CALM | buckets sum to total | 343 | | | | | | | True |
| FM-CALM-SP | Rising | 96 | 0.364% | -1.280% | 0.283% | -0.477% | 0.264% | 24.0% |  |
| FM-CALM-SP | Sideways | 56 | 0.303% | -1.341% | 0.221% | -0.539% | 0.203% | 17.9% |  |
| FM-CALM-SP | Falling | 38 | -0.553% | -2.184% | -0.629% | -1.389% | -0.653% | 10.5% |  |
| FM-CALM-SP | buckets sum to total | 190 | | | | | | | True |
| C3 (BTC) buys | Rising | 2 | 2164.531% | 2144.943% | 2164.434% | 2163.674% | 2164.431% | 100.0% | too few to judge |
| C3 (BTC) buys | Sideways | 0 | | | | | | | |
| C3 (BTC) buys | Falling | 0 | | | | | | | |
| C3 (BTC) buys | buckets sum to total | 2 | | | | | | | True |
| C3 (basket) buys | Rising | 4 | -13.405% | -14.931% | -13.479% | -14.239% | -13.505% | 25.0% | too few to judge |
| C3 (basket) buys | Sideways | 0 | | | | | | | |
| C3 (basket) buys | Falling | 1 | 10.402% | 8.659% | 10.305% | 9.545% | 10.302% | 100.0% | too few to judge |
| C3 (basket) buys | buckets sum to total | 6 | | | | | | | True |
| M1 (BTC) buys | Rising | 52 | 505.284% | 499.442% | 505.187% | 504.427% | 505.184% | 63.5% |  |
| M1 (BTC) buys | Sideways | 43 | 262.093% | 258.265% | 261.997% | 261.237% | 261.993% | 58.1% |  |
| M1 (BTC) buys | Falling | 25 | 253.668% | 249.910% | 253.571% | 252.811% | 253.568% | 68.0% | too few to judge |
| M1 (BTC) buys | buckets sum to total | 120 | | | | | | | True |
| M1 (basket) buys | Rising | 73 | -11.785% | -13.326% | -11.862% | -12.622% | -11.885% | 24.7% |  |
| M1 (basket) buys | Sideways | 62 | 44.417% | 42.414% | 44.336% | 43.576% | 44.317% | 43.5% |  |
| M1 (basket) buys | Falling | 60 | 43.081% | 41.094% | 43.005% | 42.245% | 42.981% | 35.0% |  |
| M1 (basket) buys | buckets sum to total | 198 | | | | | | | True |
| M2 (BTC) buys | Rising | 106 | 542.085% | 535.938% | 541.988% | 541.228% | 541.985% | 64.2% |  |
| M2 (BTC) buys | Sideways | 79 | 191.393% | 188.151% | 191.297% | 190.537% | 191.293% | 54.4% |  |
| M2 (BTC) buys | Falling | 54 | 272.895% | 268.978% | 272.798% | 272.038% | 272.795% | 68.5% |  |
| M2 (BTC) buys | buckets sum to total | 239 | | | | | | | True |
| M2 (basket) buys | Rising | 141 | -5.812% | -7.402% | -5.889% | -6.649% | -5.912% | 26.2% |  |
| M2 (basket) buys | Sideways | 128 | 27.575% | 25.710% | 27.495% | 26.735% | 27.475% | 38.3% |  |
| M2 (basket) buys | Falling | 118 | 52.488% | 50.424% | 52.412% | 51.652% | 52.388% | 39.8% |  |
| M2 (basket) buys | buckets sum to total | 393 | | | | | | | True |
| BEST-WEEKLY (BTC) buys | Rising | 231 | 523.590% | 517.596% | 523.493% | 522.733% | 523.490% | 65.8% |  |
| BEST-WEEKLY (BTC) buys | Sideways | 157 | 189.112% | 185.889% | 189.015% | 188.255% | 189.012% | 52.9% |  |
| BEST-WEEKLY (BTC) buys | Falling | 130 | 263.775% | 259.933% | 263.678% | 262.918% | 263.675% | 72.3% |  |
| BEST-WEEKLY (BTC) buys | buckets sum to total | 518 | | | | | | | True |
| BEST-WEEKLY (basket) buys | Rising | 307 | -5.945% | -7.533% | -6.022% | -6.782% | -6.045% | 25.4% |  |
| BEST-WEEKLY (basket) buys | Sideways | 263 | 27.417% | 25.553% | 27.337% | 26.577% | 27.317% | 39.9% |  |
| BEST-WEEKLY (basket) buys | Falling | 272 | 51.680% | 49.622% | 51.604% | 50.844% | 51.580% | 41.9% |  |
| BEST-WEEKLY (basket) buys | buckets sum to total | 855 | | | | | | | True |
| BEST-BIWEEKLY (BTC) buys | Rising | 117 | 528.133% | 522.101% | 528.036% | 527.276% | 528.033% | 65.0% |  |
| BEST-BIWEEKLY (BTC) buys | Sideways | 80 | 200.345% | 197.029% | 200.249% | 199.489% | 200.245% | 53.8% |  |
| BEST-BIWEEKLY (BTC) buys | Falling | 62 | 258.979% | 255.176% | 258.882% | 258.122% | 258.879% | 74.2% |  |
| BEST-BIWEEKLY (BTC) buys | buckets sum to total | 259 | | | | | | | True |
| BEST-BIWEEKLY (basket) buys | Rising | 154 | -9.974% | -11.530% | -10.051% | -10.811% | -10.074% | 22.7% |  |
| BEST-BIWEEKLY (basket) buys | Sideways | 130 | 27.970% | 26.101% | 27.889% | 27.129% | 27.870% | 41.5% |  |
| BEST-BIWEEKLY (basket) buys | Falling | 136 | 55.401% | 53.313% | 55.325% | 54.565% | 55.301% | 43.4% |  |
| BEST-BIWEEKLY (basket) buys | buckets sum to total | 426 | | | | | | | True |

Per-block split (A and B separately) is in results.json regimes.view1_per_block; calendar eras (View 2) in regimes.view2_eras and the chart below.

## 7. Files
- results.md (locked-code report, unlabeled by C-conditions: read this addendum with it), results.json, results-train.json, results-holdout.json, results/<book>/trades-<row>-<block>.csv and equity-<row>-<block>.csv, results/controls/<control>/<asset>/, results/per-trade-KRK_TAKER-labeled.csv
- charts: <brain-root>/backtests/2026-12-05-gross-six/report/charts/equity_A_KRK_TAKER.png, <brain-root>/backtests/2026-12-05-gross-six/report/charts/equity_B_KRK_TAKER.png, <brain-root>/backtests/2026-12-05-gross-six/report/charts/equity_full_KRK_TAKER.png, <brain-root>/backtests/2026-12-05-gross-six/report/charts/cost_rows.png, <brain-root>/findings/market-regimes/charts/2026-12-05-gross-six-regimes.png, <brain-root>/findings/market-regimes/charts/2026-12-05-gross-six-eras.png

