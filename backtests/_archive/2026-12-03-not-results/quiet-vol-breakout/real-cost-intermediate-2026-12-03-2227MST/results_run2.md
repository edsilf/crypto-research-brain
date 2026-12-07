# Results (v1): quiet-volatility 4h breakouts, BTC-USD and ETH-USD (RohOnChain question c)

Run 2026-12-04 05:27 UTC. Pre-registration `test_plan.md` + `test_plan-amendment-20261203-2225.md` (hashes in `../PREREG-LOG.md`). **Verdict = result against the bar, pending Overseer review (never self-approved). Research only; no trade, no funds.**

## Hypothesis and source
Breakouts that occur after the quietest 10% of volatility continue after costs and beat breakouts when volatility is not quiet. Source: RohOnChain pre-registered questions, `references/2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md`, batch 05.

## Data, venue, costs
Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{BTC-USD,ETH-USD}/candles?granularity=3600`, 2018-01-01..2026-12-03, resampled to 4h bars at 00/04/08/12/16/20 UTC (a bar needs 4 hourly bars); analysis from 2019-01-01 (17364 bars). No Binance data. Deviation: spec venue Binance.US not used for prices.
**venue**: Coinbase prices (proxy). **cost_model** measured 2026-12-03T22:18:27.479971-07:00. Pass/fail cost (COST AMENDMENT 2) = max(taker fee both legs + measured p90 spread + 2 x p90 slippage at $10k [Kraken book], 0.70% RT): BUS (Binance.US 0.04% RT fee) and KT1 (Kraken T1 1.60% RT fee); 2x hurdle on top; sensitivity rows never decide pass/fail.

| asset | row | fee RT bps | measured spread + 2 x slippage bps | pass/fail RT bps (after 70 floor) | 2x hurdle bps |
|---|---|---|---|---|---|
| BTC | BUS | 4.0 | 4.956 | 70.00 | 140.00 |
| BTC | KT1 | 160.0 | 4.956 | 164.96 | 329.91 |
| ETH | BUS | 4.0 | 2.596 | 70.00 | 140.00 |
| ETH | KT1 | 160.0 | 2.596 | 162.60 | 325.19 |

Rule: quiet = std of the last 20 4h log returns ranked (mid-rank) within the previous 2,190 bars' values (>= 500 prior values), rank <= 10%. Breakout at close of bar t: close above the max high (long) / below the min low (short) of the previous L bars. Entry at open of t+1; exit after 12 bars or at the open after an opposite raw breakout; one position at a time. L in {10,20,40} chosen on the first 70% by max net t (BUS, long-only, quiet, >= 30 trades); last 30% run once. Control = same rule on non-quiet bars. Placebo = random long entries over all holdout bars (same count, 12-bar hold, 5,000 draws). Sharpe = daily closed-trade equity x sqrt(365).

## BTC-USD
Development: 2019-01-01 to 2024-07-18 19:12 UTC; holdout 2024-07-18 19:12 UTC to 2026-12-04.

Tuning (BUS, long-only, quiet, development): L=10: n=48, net mean -1.3 bps, t -0.02; L=20: n=33, net mean 77.3 bps, t 0.86; L=40: n=19, net mean 120.0 bps, t not measured. **Chosen L = 20.**

| mode | group | row | segment | n | gross bps | net bps | net t | week-block CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| long-only (primary) | quiet | BUS | development | 33 | 147.3 | 77.3 | 0.86 | -85.3 to 263.2 | 51.5% | 23.8% | -18.3% | 0.37 |
| long-only (primary) | quiet | BUS | holdout | 18 | -58.0 | -128.0 | -2.09 | -241.5 to 6.1 | 27.8% | -21.2% | -21.9% | -1.24 |
| long-only (primary) | quiet | KT1 | development | 33 | 147.3 | -17.7 | -0.20 | -180.2 to 168.2 | 39.4% | -9.5% | -29.2% | -0.08 |
| long-only (primary) | quiet | KT1 | holdout | 18 | -58.0 | -223.0 | -3.63 | -336.4 to -88.9 | 11.1% | -33.8% | -33.8% | -1.83 |
| long-only (primary) | notquiet | BUS | development | 265 | 48.9 | -21.1 | -0.68 | -82.5 to 37.2 | 43.8% | -59.3% | -78.2% | -0.29 |
| long-only (primary) | notquiet | BUS | holdout | 111 | -15.6 | -85.6 | -2.77 | -139.0 to -29.1 | 36.0% | -63.7% | -68.6% | -1.75 |
| long-only (primary) | notquiet | KT1 | development | 265 | 48.9 | -116.1 | -3.72 | -177.5 to -57.7 | 34.3% | -96.8% | -96.9% | -1.55 |
| long-only (primary) | notquiet | KT1 | holdout | 111 | -15.6 | -180.5 | -5.85 | -233.9 to -124.1 | 23.4% | -87.5% | -87.5% | -3.38 |
| long+short (secondary) | quiet | BUS | development | 58 | 72.7 | 2.7 | 0.04 | -125.2 to 133.6 | 37.9% | -5.3% | -28.9% | 0.02 |
| long+short (secondary) | quiet | BUS | holdout | 31 | 18.5 | -51.5 | -1.02 | -142.8 to 57.6 | 38.7% | -15.8% | -24.4% | -0.66 |
| long+short (secondary) | quiet | KT1 | development | 58 | 72.7 | -92.3 | -1.39 | -220.2 to 38.7 | 29.3% | -45.6% | -52.4% | -0.58 |
| long+short (secondary) | quiet | KT1 | holdout | 31 | 18.5 | -146.4 | -2.89 | -237.8 to -37.3 | 22.6% | -37.5% | -40.4% | -1.69 |
| long+short (secondary) | notquiet | BUS | development | 458 | 16.3 | -53.7 | -2.13 | -106.7 to -1.8 | 41.9% | -95.7% | -96.2% | -0.90 |
| long+short (secondary) | notquiet | BUS | holdout | 206 | -11.8 | -81.8 | -3.55 | -128.2 to -37.4 | 35.9% | -83.6% | -85.0% | -2.26 |
| long+short (secondary) | notquiet | KT1 | development | 458 | 16.3 | -148.7 | -5.90 | -201.6 to -96.8 | 32.1% | -99.9% | -99.9% | -2.44 |
| long+short (secondary) | notquiet | KT1 | holdout | 206 | -11.8 | -176.8 | -7.67 | -223.1 to -132.3 | 24.8% | -97.7% | -97.7% | -4.51 |

Quiet minus not-quiet control, holdout, mean net bps per trade (week-block bootstrap 95% CI):
| mode | row | n quiet | n control | difference bps | 95% CI |
|---|---|---|---|---|---|
| long | BUS | 18 | 111 | -42.4 | -159.7 to 82.6 |
| long | KT1 | 18 | 111 | -42.4 | -156.6 to 76.9 |
| ls | BUS | 31 | 206 | 30.4 | -63.7 to 133.4 |
| ls | KT1 | 31 | 206 | 30.4 | -62.6 to 128.8 |

Buy-and-hold over the holdout (no cost): -16.99%. Holdout placebo p (random long entries): 0.782.

Hurdle and sensitivity rows (long-only quiet, chosen L):
| row | kind | RT bps | segment | n | net bps | net t |
|---|---|---|---|---|---|---|
| BUS2x | 2x hurdle | 140.00 | development | 33 | 7.3 | 0.08 |
| BUS2x | 2x hurdle | 140.00 | holdout | 18 | -198.0 | -3.23 |
| KT12x | 2x hurdle | 329.91 | development | 33 | -182.6 | -2.04 |
| KT12x | 2x hurdle | 329.91 | holdout | 18 | -387.9 | -6.32 |
| S_BA14 | sensitivity only | 14.00 | development | 33 | 133.3 | 1.49 |
| S_BA14 | sensitivity only | 14.00 | holdout | 18 | -72.0 | -1.17 |
| S_KT1_maker | sensitivity only | 84.96 | development | 33 | 62.3 | 0.70 |
| S_KT1_maker | sensitivity only | 84.96 | holdout | 18 | -143.0 | -2.33 |
| S_KT1_mixed | sensitivity only | 124.96 | development | 33 | 22.3 | 0.25 |
| S_KT1_mixed | sensitivity only | 124.96 | holdout | 18 | -183.0 | -2.98 |
| S_CBA_intro | sensitivity only | 181.52 | development | 33 | -34.2 | -0.38 |
| S_CBA_intro | sensitivity only | 181.52 | holdout | 18 | -239.5 | -3.90 |
| S_BCONV | sensitivity only | null (not measured) | development | 33 | not measured | not measured |
| S_BCONV | sensitivity only | null (not measured) | holdout | 18 | not measured | not measured |

## ETH-USD
Development: 2019-01-01 to 2024-07-18 19:12 UTC; holdout 2024-07-18 19:12 UTC to 2026-12-04.

Tuning (BUS, long-only, quiet, development): L=10: n=46, net mean 1.2 bps, t 0.02; L=20: n=29, net mean -28.7 bps, t not measured; L=40: n=12, net mean 207.9 bps, t not measured. **Chosen L = 10.**

| mode | group | row | segment | n | gross bps | net bps | net t | week-block CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| long-only (primary) | quiet | BUS | development | 46 | 71.2 | 1.2 | 0.02 | -147.2 to 160.2 | 37.0% | -5.5% | -39.4% | 0.01 |
| long-only (primary) | quiet | BUS | holdout | 22 | 53.6 | -16.4 | -0.25 | -148.0 to 113.5 | 36.4% | -4.5% | -10.7% | -0.17 |
| long-only (primary) | quiet | KT1 | development | 46 | 71.2 | -91.4 | -1.15 | -239.8 to 67.6 | 30.4% | -38.5% | -58.0% | -0.48 |
| long-only (primary) | quiet | KT1 | holdout | 22 | 53.6 | -109.0 | -1.67 | -240.6 to 20.9 | 31.8% | -22.2% | -22.2% | -1.04 |
| long-only (primary) | notquiet | BUS | development | 378 | 61.5 | -8.5 | -0.29 | -61.7 to 47.3 | 46.3% | -60.8% | -76.8% | -0.12 |
| long-only (primary) | notquiet | BUS | holdout | 157 | -35.9 | -105.9 | -2.79 | -179.2 to -27.8 | 33.8% | -84.2% | -84.2% | -1.78 |
| long-only (primary) | notquiet | KT1 | development | 378 | 61.5 | -101.1 | -3.40 | -154.3 to -45.3 | 39.2% | -98.9% | -98.9% | -1.43 |
| long-only (primary) | notquiet | KT1 | holdout | 157 | -35.9 | -198.4 | -5.24 | -271.8 to -120.4 | 26.8% | -96.4% | -96.4% | -3.18 |
| long+short (secondary) | quiet | BUS | development | 90 | 9.8 | -60.2 | -1.23 | -148.1 to 48.9 | 32.2% | -47.1% | -65.5% | -0.52 |
| long+short (secondary) | quiet | BUS | holdout | 38 | 36.2 | -33.8 | -0.58 | -144.5 to 79.9 | 34.2% | -14.1% | -21.7% | -0.38 |
| long+short (secondary) | quiet | KT1 | development | 90 | 9.8 | -152.8 | -3.12 | -240.7 to -43.7 | 25.6% | -77.2% | -83.9% | -1.27 |
| long+short (secondary) | quiet | KT1 | holdout | 38 | 36.2 | -126.4 | -2.17 | -237.1 to -12.7 | 26.3% | -39.8% | -39.8% | -1.35 |
| long+short (secondary) | notquiet | BUS | development | 685 | -3.4 | -73.4 | -3.21 | -115.5 to -29.8 | 40.7% | -99.8% | -99.8% | -1.36 |
| long+short (secondary) | notquiet | BUS | holdout | 298 | -4.7 | -74.7 | -2.67 | -127.4 to -23.2 | 37.9% | -92.4% | -93.8% | -1.72 |
| long+short (secondary) | notquiet | KT1 | development | 685 | -3.4 | -166.0 | -7.25 | -208.1 to -122.3 | 33.1% | -100.0% | -100.0% | -3.01 |
| long+short (secondary) | notquiet | KT1 | holdout | 298 | -4.7 | -167.3 | -5.98 | -220.0 to -115.8 | 30.5% | -99.5% | -99.6% | -3.74 |

Quiet minus not-quiet control, holdout, mean net bps per trade (week-block bootstrap 95% CI):
| mode | row | n quiet | n control | difference bps | 95% CI |
|---|---|---|---|---|---|
| long | BUS | 22 | 157 | 89.4 | -57.0 to 240.3 |
| long | KT1 | 22 | 157 | 89.4 | -57.8 to 233.8 |
| ls | BUS | 38 | 298 | 40.9 | -79.1 to 158.8 |
| ls | KT1 | 38 | 298 | 40.9 | -86.2 to 163.0 |

Buy-and-hold over the holdout (no cost): -52.67%. Holdout placebo p (random long entries): 0.292.

Hurdle and sensitivity rows (long-only quiet, chosen L):
| row | kind | RT bps | segment | n | net bps | net t |
|---|---|---|---|---|---|---|
| BUS2x | 2x hurdle | 140.00 | development | 46 | -68.8 | -0.86 |
| BUS2x | 2x hurdle | 140.00 | holdout | 22 | -86.4 | -1.32 |
| KT12x | 2x hurdle | 325.19 | development | 46 | -254.0 | -3.19 |
| KT12x | 2x hurdle | 325.19 | holdout | 22 | -271.6 | -4.15 |
| S_BA14 | sensitivity only | 14.00 | development | 46 | 57.2 | 0.72 |
| S_BA14 | sensitivity only | 14.00 | holdout | 22 | 39.6 | 0.60 |
| S_KT1_maker | sensitivity only | 82.60 | development | 46 | -11.4 | -0.14 |
| S_KT1_maker | sensitivity only | 82.60 | holdout | 22 | -29.0 | -0.44 |
| S_KT1_mixed | sensitivity only | 122.60 | development | 46 | -51.4 | -0.64 |
| S_KT1_mixed | sensitivity only | 122.60 | holdout | 22 | -69.0 | -1.05 |
| S_CBA_intro | sensitivity only | 183.02 | development | 46 | -111.8 | -1.40 |
| S_CBA_intro | sensitivity only | 183.02 | holdout | 22 | -129.4 | -1.98 |
| S_BCONV | sensitivity only | null (not measured) | development | 46 | not measured | not measured |
| S_BCONV | sensitivity only | null (not measured) | holdout | 22 | not measured | not measured |

## Gates, Holm, DSR, PBO, verdict
G1 = selection-aware permutation (quiet flag circularly shifted, L re-selected, 300) p<0.05; G2 = yearly expanding walk-forward 2022-2026 chained net mean > 0; G3 = walk-forward permutation (150) p<0.05; G4 = holdout bar (n >= 100, t > 3, net > 0, placebo p < 0.05, quiet-minus-control CI excludes 0, Holm over the 4 tests rejects); G5 = G4 at 2x cost. n_trials = 24 (3 L x 2 modes x 2 groups x 2 assets); DSR/PBO over the 12 variants of the asset.
| asset | row | holdout n | net bps | net t | placebo p | quiet-minus-control CI > 0 | Holm reject | G1 | G2 | G3 | G4 | G5 (2x) | DSR | PBO | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC | BUS | 18 | -128.0 | -2.09 | 0.782 | False | False | False | False | False | False | False | 0.0000 | 0.134 | **FAIL** (insufficient sample) |
| BTC | KT1 | 18 | -223.0 | -3.63 | 0.782 | False | False | False | False | False | False | False | 0.0000 | 0.000 | **FAIL** (insufficient sample) |
| ETH | BUS | 22 | -16.4 | -0.25 | 0.292 | False | False | False | False | False | False | False | 0.0037 | 0.286 | **FAIL** (insufficient sample) |
| ETH | KT1 | 22 | -109.0 | -1.67 | 0.292 | False | False | False | False | False | False | False | 0.0000 | 0.000 | **FAIL** (insufficient sample) |

Holm correction across the 4 pre-registered tests (placebo p-values; funding fade = Hyperliquid RohOnChain (a), best of long/short x2):
| test | p | Holm adjusted p | reject at 0.05 |
|---|---|---|---|
| quiet breakout ETH (long-only) | 0.2921 | 1.0000 | False |
| funding fade ETH (Hyperliquid, best side x2 Bonferroni) | 0.4928 | 1.0000 | False |
| quiet breakout BTC (long-only) | 0.7824 | 1.0000 | False |
| funding fade BTC (Hyperliquid, best side x2 Bonferroni) | 1.0000 | 1.0000 | False |
