# Results (v1): extreme funding -> next-24h spot return (spec Test 3) + RohOnChain (a) funding fade

Run 2026-12-04 05:23 UTC. Pre-registration: `test_plan.md` + `test_plan-amendment-20261203-2215.md` + `test_plan-amendment-20261203-2225.md` (hashes in `../PREREG-LOG.md`). Legacy v0 = `results_v0_legacy.md`. **Research only (cannot enter paper trading without a new Overseer review). Verdict = result against the bar, pending Overseer review (never self-approved).**

## Hypothesis and source
After extreme-negative perp funding the next-24h spot return is positive after costs (Memon et al. F6; spec Test 3), and a 24h fade after extreme funding works (RohOnChain (a), batch 05). Source note `raw/research/2026-12-03-timing-funding-rate-windows.md`; spec `raw/research/2026-12-03-timing-backtest-specs.md`.

## Data, venue, costs
- Funding A: Kraken Futures `GET https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD|PF_ETHUSD` (8770 hourly rows from 2025-12-03 09:00 UTC; endpoint serves ~365 days only). Funding B: Hyperliquid `POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":"BTC"|"ETH"}` (30678 hourly rows from 2023-05-12). Spot: Coinbase Exchange `GET /products/{BTC-USD,ETH-USD}/candles?granularity=3600`, 2023-05-01..2026-12-03. Deviation: spec prefers Binance USD-M funding / Binance.US spot; no Binance data used.
- **venue**: Coinbase spot prices (proxy), funding from Kraken Futures / Hyperliquid; pass/fail cost rows (COST AMENDMENT 2): BUS = max(Binance.US taker 0.04% RT + measured p90 spread + 2 x p90 slippage ($10k, live Kraken book), 0.70% RT) and KT1 = max(Kraken Pro T1 taker 1.60% RT + the same measurement, 0.70% RT); the result must also pass at 2x; sensitivity rows (Binance.US Advanced 0.14%, Kraken maker/mixed, Coinbase Advanced Intro, Buy/Convert null) are reported separately and never decide pass/fail. **cost_model** measured FAKE; Coinbase Advanced unknown. Shorts: same round-trip cost plus actual hourly funding received; no borrow.

| asset | row | pass/fail RT bps = max(fee + measured spread + 2 x slippage, 70) |
|---|---|---|
| BTC | BUS | 70.000 |
| BTC | KT1 | 161.300 |
| ETH | BUS | 70.000 |
| ETH | KT1 | 161.300 |

Method: percentile = mid-rank of the funding rate at T within the preceding L days of rates (strictly prior). Entry open of the bar T+2h, exit after the hold at that bar's open; non-overlapping blocks (first event kept). Net = gross - round-trip cost (+ funding for shorts). t = mean net / SE; CI = week-block bootstrap (1,000). Placebo = random entries from segment hours (2,000 draws). Fit = through 2025-12-31, holdout = 2026-01-01.., also 2026-09-01...

## Dataset B Hyperliquid funding (2023-05..2026-12)

### BTC
Split for RohOnChain (a): first 70% of the funding span = 2023-05-12 to 2025-11-08; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 1795 | 0.4 | -69.6 | -51.57 | -72.4 to -66.7 | 6.2% | -100.00% | -100.00% | -7.82 |
| 1h (supplement) | BUS | holdout 2026 | 986 | 0.1 | -69.9 | -37.73 | -72.1 to -68.0 | 7.7% | -99.90% | -99.90% | -10.70 |
| 1h (supplement) | BUS | 2026-09+ | 189 | -1.6 | -71.6 | -14.86 | -76.3 to -65.9 | 7.4% | -74.39% | -74.39% | -9.56 |
| 1h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 1795 | 0.4 | -160.9 | -119.22 | -163.7 to -158.0 | 1.1% | -100.00% | -100.00% | -8.20 |
| 1h (supplement) | KT1 | holdout 2026 | 986 | 0.1 | -161.2 | -87.01 | -163.4 to -159.3 | 1.0% | -100.00% | -100.00% | -11.32 |
| 1h (supplement) | KT1 | 2026-09+ | 189 | -1.6 | -162.9 | -33.81 | -167.6 to -157.2 | 1.6% | -95.53% | -95.53% | -10.11 |
| 4h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 637 | 3.5 | -66.5 | -14.60 | -74.6 to -57.6 | 19.0% | -98.63% | -98.63% | -6.38 |
| 4h (supplement) | BUS | holdout 2026 | 360 | 2.7 | -67.3 | -11.00 | -76.7 to -59.7 | 19.2% | -91.43% | -91.47% | -9.10 |
| 4h (supplement) | BUS | 2026-09+ | 73 | -8.9 | -78.9 | -4.10 | -99.6 to -61.6 | 19.2% | -44.45% | -44.45% | -9.30 |
| 4h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 637 | 3.5 | -157.8 | -34.66 | -165.9 to -148.9 | 6.0% | -100.00% | -100.00% | -8.29 |
| 4h (supplement) | KT1 | holdout 2026 | 360 | 2.7 | -158.6 | -25.91 | -168.0 to -151.0 | 6.7% | -99.69% | -99.69% | -11.94 |
| 4h (supplement) | KT1 | 2026-09+ | 73 | -8.9 | -170.2 | -8.84 | -190.9 to -152.9 | 9.6% | -71.72% | -71.72% | -11.35 |
| 8h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 409 | 9.9 | -60.1 | -7.84 | -72.5 to -47.9 | 24.7% | -91.90% | -91.90% | -4.40 |
| 8h (supplement) | BUS | holdout 2026 | 228 | 6.9 | -63.1 | -7.07 | -78.0 to -50.7 | 23.2% | -76.87% | -76.90% | -6.55 |
| 8h (supplement) | BUS | 2026-09+ | 49 | -13.9 | -83.9 | -4.08 | -124.6 to -52.4 | 20.4% | -34.16% | -34.16% | -8.45 |
| 8h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 409 | 9.9 | -151.4 | -19.75 | -163.8 to -139.2 | 12.2% | -99.81% | -99.81% | -7.61 |
| 8h (supplement) | KT1 | holdout 2026 | 228 | 6.9 | -154.4 | -17.29 | -169.3 to -142.0 | 8.8% | -97.18% | -97.18% | -11.02 |
| 8h (supplement) | KT1 | 2026-09+ | 49 | -13.9 | -175.2 | -8.51 | -215.9 to -143.7 | 6.1% | -58.16% | -58.16% | -11.57 |
| 24h (primary) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 201 | 31.1 | -38.9 | -2.04 | -66.2 to -8.9 | 45.8% | -57.53% | -57.94% | -1.25 |
| 24h (primary) | BUS | holdout 2026 | 119 | 2.9 | -67.1 | -3.09 | -109.0 to -32.3 | 37.8% | -56.62% | -57.75% | -3.15 |
| 24h (primary) | BUS | 2026-09+ | 30 | -75.6 | -145.6 | -3.18 | -259.4 to -57.8 | 33.3% | -36.21% | -36.88% | -5.73 |
| 24h (primary) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 201 | 31.1 | -130.2 | -6.82 | -157.5 to -100.2 | 26.9% | -93.34% | -93.34% | -3.86 |
| 24h (primary) | KT1 | holdout 2026 | 119 | 2.9 | -158.4 | -7.29 | -200.3 to -123.6 | 21.0% | -85.55% | -85.55% | -6.71 |
| 24h (primary) | KT1 | 2026-09+ | 30 | -75.6 | -236.9 | -5.17 | -350.7 to -149.1 | 6.7% | -51.76% | -51.76% | -8.13 |

24h holdout placebo p (random entries): 0.244. Overlapping-hours robustness (excess bps vs other hours, NW t): fit 33.5 bps, t 1.78, 1795 extreme hours; holdout 23.1 bps, t 1.03, 982 extreme hours.

Exploratory only, direction splits known at the stamp (S1 = BTC prior completed UTC day sign; S2 = BTC return 00:00 UTC to the event hour; no F7 same-day label; no pass line):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| s1up | BUS | 117 | -42.1 | -1.89 | 66 | -84.9 | -3.55 |
| s1up | KT1 | 117 | -133.4 | -5.99 | 66 | -176.2 | -7.37 |
| s1down | BUS | 122 | -43.0 | -1.75 | 72 | -67.1 | -2.16 |
| s1down | KT1 | 122 | -134.3 | -5.45 | 72 | -158.4 | -5.10 |
| s2up | BUS | 133 | -33.2 | -1.62 | 81 | -72.3 | -2.84 |
| s2up | KT1 | 133 | -124.5 | -6.08 | 81 | -163.6 | -6.43 |
| s2down | BUS | 156 | -33.9 | -1.64 | 88 | -60.1 | -2.15 |
| s2down | KT1 | 156 | -125.2 | -6.07 | 88 | -151.4 | -5.42 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=213, mean -46.0 bps, t -2.70; q=5%: n=169, mean -42.1 bps, t -2.21; q=1%: n=57, mean -24.3 bps, t -0.69.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 57 | 45.7 | -24.3 | -0.69 | -88.3 to 44.6 | -14.69% | -14.69% |
| q=1% | BUS | holdout | 32 | -18.9 | -88.9 | -2.01 | -178.9 to 16.4 | -25.59% | -30.46% |
| q=1% | KT1 | fit | 57 | 45.7 | -115.6 | -3.28 | -179.6 to -46.7 | -49.51% | -49.51% |
| q=1% | KT1 | holdout | 32 | -18.9 | -180.2 | -4.07 | -270.2 to -74.9 | -44.67% | -45.90% |
Holdout placebo p 0.560; selection-aware in-sample permutation p 0.113.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=206, mean -79.1 bps, t -4.59; q=5%: n=149, mean -99.6 bps, t -4.59; q=1%: n=66, mean -109.3 bps, t -3.02.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 66 | -39.3 | -109.3 | -3.02 | -162.7 to -47.5 | -53.00% | -53.59% |
| q=1% | BUS | holdout | 6 | -4.2 | -74.2 | -1.14 | -179.1 to 54.1 | -4.43% | -5.61% |
| q=1% | KT1 | fit | 66 | -39.3 | -200.6 | -5.54 | -254.0 to -138.8 | -74.53% | -74.62% |
| q=1% | KT1 | holdout | 6 | -4.2 | -165.5 | -2.55 | -270.4 to -37.2 | -9.59% | -9.89% |
Holdout placebo p 0.570; selection-aware in-sample permutation p 0.636.

### ETH
Split for RohOnChain (a): first 70% of the funding span = 2023-05-12 to 2025-11-08; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 1841 | 0.0 | -70.0 | -35.35 | -72.6 to -67.1 | 11.7% | -100.00% | -100.00% | -7.90 |
| 1h (supplement) | BUS | holdout 2026 | 944 | 0.4 | -69.6 | -26.10 | -72.8 to -65.3 | 11.9% | -99.87% | -99.87% | -9.54 |
| 1h (supplement) | BUS | 2026-09+ | 212 | 2.1 | -67.9 | -10.43 | -76.9 to -58.6 | 12.3% | -76.62% | -76.62% | -8.78 |
| 1h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 1841 | 0.0 | -161.3 | -81.47 | -163.9 to -158.4 | 2.4% | -100.00% | -100.00% | -8.59 |
| 1h (supplement) | KT1 | holdout 2026 | 944 | 0.4 | -160.9 | -60.36 | -164.1 to -156.6 | 3.0% | -100.00% | -100.00% | -10.57 |
| 1h (supplement) | KT1 | 2026-09+ | 212 | 2.1 | -159.2 | -24.46 | -168.2 to -149.9 | 3.3% | -96.70% | -96.70% | -10.02 |
| 4h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 695 | -0.7 | -70.7 | -10.21 | -80.2 to -61.4 | 25.9% | -99.36% | -99.36% | -5.58 |
| 4h (supplement) | BUS | holdout 2026 | 350 | 5.9 | -64.1 | -8.16 | -74.1 to -52.9 | 23.4% | -89.85% | -90.06% | -6.99 |
| 4h (supplement) | BUS | 2026-09+ | 88 | 6.5 | -63.5 | -4.00 | -85.7 to -39.6 | 19.3% | -43.48% | -43.48% | -6.90 |
| 4h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 695 | -0.7 | -162.0 | -23.40 | -171.5 to -152.7 | 9.4% | -100.00% | -100.00% | -8.31 |
| 4h (supplement) | KT1 | holdout 2026 | 350 | 5.9 | -155.4 | -19.78 | -165.4 to -144.2 | 9.1% | -99.60% | -99.60% | -10.38 |
| 4h (supplement) | KT1 | 2026-09+ | 88 | 6.5 | -154.8 | -9.75 | -177.0 to -130.9 | 9.1% | -74.92% | -74.92% | -10.10 |
| 8h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 449 | -2.7 | -72.7 | -6.04 | -91.6 to -55.0 | 32.1% | -96.75% | -96.78% | -3.82 |
| 8h (supplement) | BUS | holdout 2026 | 232 | 12.1 | -57.9 | -4.91 | -81.2 to -36.1 | 25.9% | -74.93% | -75.66% | -4.58 |
| 8h (supplement) | BUS | 2026-09+ | 61 | 0.6 | -69.4 | -4.35 | -110.2 to -32.7 | 18.0% | -34.90% | -35.77% | -6.69 |
| 8h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 449 | -2.7 | -164.0 | -13.63 | -182.9 to -146.3 | 19.2% | -99.95% | -99.95% | -6.86 |
| 8h (supplement) | KT1 | holdout 2026 | 232 | 12.1 | -149.2 | -12.65 | -172.5 to -127.4 | 14.2% | -97.05% | -97.07% | -8.90 |
| 8h (supplement) | KT1 | 2026-09+ | 61 | 0.6 | -160.7 | -10.07 | -201.5 to -124.0 | 8.2% | -62.94% | -62.94% | -10.16 |
| 24h (primary) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 228 | -24.7 | -94.7 | -3.85 | -137.1 to -51.4 | 41.2% | -90.31% | -91.62% | -2.32 |
| 24h (primary) | BUS | holdout 2026 | 114 | 7.1 | -62.9 | -2.21 | -118.4 to -6.4 | 37.7% | -53.80% | -55.58% | -2.28 |
| 24h (primary) | BUS | 2026-09+ | 30 | -16.5 | -86.5 | -2.14 | -189.9 to -4.1 | 33.3% | -23.49% | -24.69% | -4.07 |
| 24h (primary) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 228 | -24.7 | -186.0 | -7.57 | -228.4 to -142.7 | 23.7% | -98.83% | -98.85% | -4.27 |
| 24h (primary) | KT1 | holdout 2026 | 114 | 7.1 | -154.2 | -5.41 | -209.7 to -97.7 | 27.2% | -83.89% | -84.08% | -5.23 |
| 24h (primary) | KT1 | 2026-09+ | 30 | -16.5 | -177.8 | -4.39 | -281.2 to -95.4 | 26.7% | -42.04% | -42.04% | -7.31 |

24h holdout placebo p (random entries): 0.242. Overlapping-hours robustness (excess bps vs other hours, NW t): fit -37.8 bps, t -1.31, 1841 extreme hours; holdout 13.0 bps, t 0.44, 944 extreme hours.

Exploratory only, direction splits known at the stamp (S1 = BTC prior completed UTC day sign; S2 = BTC return 00:00 UTC to the event hour; no F7 same-day label; no pass line):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| s1up | BUS | 114 | -45.2 | -1.65 | 63 | -62.7 | -1.65 |
| s1up | KT1 | 114 | -136.5 | -4.99 | 63 | -154.0 | -4.05 |
| s1down | BUS | 144 | -108.3 | -2.91 | 70 | -51.4 | -1.41 |
| s1down | KT1 | 144 | -199.6 | -5.36 | 70 | -142.7 | -3.91 |
| s2up | BUS | 144 | -86.8 | -2.67 | 70 | -22.2 | -0.62 |
| s2up | KT1 | 144 | -178.1 | -5.47 | 70 | -113.5 | -3.16 |
| s2down | BUS | 182 | -100.5 | -3.83 | 92 | -83.3 | -2.69 |
| s2down | KT1 | 182 | -191.8 | -7.31 | 92 | -174.6 | -5.64 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=245, mean -89.1 bps, t -4.06; q=5%: n=178, mean -75.6 bps, t -2.85; q=1%: n=82, mean -45.3 bps, t -0.97.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 82 | 24.7 | -45.3 | -0.97 | -109.8 to 24.3 | -36.09% | -49.19% |
| q=1% | BUS | holdout | 33 | 24.5 | -45.5 | -0.78 | -130.0 to 24.9 | -15.52% | -21.11% |
| q=1% | KT1 | fit | 82 | 24.7 | -136.6 | -2.92 | -201.1 to -67.0 | -70.02% | -71.56% |
| q=1% | KT1 | holdout | 33 | 24.5 | -136.8 | -2.35 | -221.3 to -66.4 | -37.69% | -38.91% |
Holdout placebo p 0.246; selection-aware in-sample permutation p 0.358.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=200, mean -139.7 bps, t -5.91; q=5%: n=148, mean -128.8 bps, t -4.49; q=1%: n=65, mean -132.7 bps, t -2.82.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 65 | -62.7 | -132.7 | -2.82 | -234.5 to -40.2 | -60.04% | -60.50% |
| q=1% | BUS | holdout | 7 | -20.6 | -90.6 | -0.92 | -222.3 to 146.4 | -6.37% | -9.35% |
| q=1% | KT1 | fit | 65 | -62.7 | -224.0 | -4.76 | -325.8 to -131.5 | -78.18% | -78.23% |
| q=1% | KT1 | holdout | 7 | -20.6 | -181.9 | -1.85 | -313.6 to 55.1 | -12.25% | -14.28% |
Holdout placebo p 0.641; selection-aware in-sample permutation p 0.921.

## Dataset A Kraken Futures funding (latest ~365 days)

### BTC
Split for RohOnChain (a): first 70% of the funding span = 2025-12-03 to 2026-08-16; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | BUS | holdout 2026 | 693 | 1.0 | -69.0 | -33.94 | -72.7 to -65.1 | 6.3% | -99.18% | -99.18% | -10.03 |
| 1h (supplement) | BUS | 2026-09+ | 89 | 4.6 | -65.4 | -7.55 | -79.2 to -50.8 | 9.0% | -44.38% | -44.38% | -9.60 |
| 1h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | KT1 | holdout 2026 | 693 | 1.0 | -160.3 | -78.85 | -164.0 to -156.4 | 2.0% | -100.00% | -100.00% | -10.43 |
| 1h (supplement) | KT1 | 2026-09+ | 89 | 4.6 | -156.7 | -18.08 | -170.5 to -142.1 | 4.5% | -75.55% | -75.55% | -10.25 |
| 4h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | BUS | holdout 2026 | 273 | 2.8 | -67.2 | -11.44 | -80.1 to -53.9 | 17.6% | -84.33% | -85.17% | -8.62 |
| 4h (supplement) | BUS | 2026-09+ | 47 | 12.2 | -57.8 | -3.04 | -98.9 to -7.6 | 14.9% | -24.15% | -28.21% | -5.04 |
| 4h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | KT1 | holdout 2026 | 273 | 2.8 | -158.5 | -26.98 | -171.4 to -145.2 | 4.8% | -98.74% | -98.77% | -11.08 |
| 4h (supplement) | KT1 | 2026-09+ | 47 | 12.2 | -149.1 | -7.85 | -190.2 to -98.9 | 10.6% | -50.84% | -52.15% | -9.28 |
| 8h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | BUS | holdout 2026 | 188 | 2.3 | -67.7 | -6.09 | -87.0 to -48.2 | 20.2% | -72.70% | -73.87% | -5.68 |
| 8h (supplement) | BUS | 2026-09+ | 38 | -2.9 | -72.9 | -2.11 | -105.5 to -42.0 | 15.8% | -24.91% | -24.92% | -4.16 |
| 8h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | KT1 | holdout 2026 | 188 | 2.3 | -159.0 | -14.31 | -178.3 to -139.5 | 9.0% | -95.19% | -95.27% | -9.73 |
| 8h (supplement) | KT1 | 2026-09+ | 38 | -2.9 | -164.2 | -4.74 | -196.8 to -133.3 | 13.2% | -47.15% | -47.15% | -8.01 |
| 24h (primary) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | BUS | holdout 2026 | 106 | -2.1 | -72.1 | -3.07 | -120.4 to -26.6 | 32.1% | -54.95% | -59.25% | -3.12 |
| 24h (primary) | BUS | 2026-09+ | 27 | -79.1 | -149.1 | -3.30 | -215.0 to -84.0 | 18.5% | -33.84% | -36.13% | -5.82 |
| 24h (primary) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | KT1 | holdout 2026 | 106 | -2.1 | -163.4 | -6.97 | -211.7 to -117.9 | 23.6% | -83.09% | -84.43% | -6.35 |
| 24h (primary) | KT1 | 2026-09+ | 27 | -79.1 | -240.4 | -5.33 | -306.3 to -175.3 | 11.1% | -48.55% | -49.89% | -8.03 |

24h holdout placebo p (random entries): 0.343. Overlapping-hours robustness (excess bps vs other hours, NW t): fit not measured; holdout 32.1 bps, t 1.65, 690 extreme hours.

Exploratory only, direction splits known at the stamp (S1 = BTC prior completed UTC day sign; S2 = BTC return 00:00 UTC to the event hour; no F7 same-day label; no pass line):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| s1up | BUS | 0 | not measured | not measured | 61 | -77.6 | -2.54 |
| s1up | KT1 | 0 | not measured | not measured | 61 | -168.9 | -5.54 |
| s1down | BUS | 0 | not measured | not measured | 62 | -60.3 | -2.09 |
| s1down | KT1 | 0 | not measured | not measured | 62 | -151.6 | -5.25 |
| s2up | BUS | 0 | not measured | not measured | 66 | -63.1 | -2.01 |
| s2up | KT1 | 0 | not measured | not measured | 66 | -154.4 | -4.93 |
| s2down | BUS | 0 | not measured | not measured | 68 | -55.0 | -1.95 |
| s2down | KT1 | 0 | not measured | not measured | 68 | -146.3 | -5.19 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=94, mean -93.7 bps, t -3.49; q=5%: n=61, mean -59.2 bps, t -1.85; q=1%: n=19, mean -125.4 bps, t -2.34.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 61 | 10.8 | -59.2 | -1.85 | -123.3 to -3.9 | -31.71% | -31.84% |
| q=5% | BUS | holdout | 26 | -44.9 | -114.9 | -2.31 | -195.7 to -14.4 | -26.57% | -32.38% |
| q=5% | KT1 | fit | 61 | 10.8 | -150.5 | -4.71 | -214.6 to -95.2 | -61.12% | -61.12% |
| q=5% | KT1 | holdout | 26 | -44.9 | -206.2 | -4.14 | -287.0 to -105.7 | -42.32% | -44.94% |
Holdout placebo p 0.772; selection-aware in-sample permutation p 0.519.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=76, mean -30.3 bps, t -1.07; q=5%: n=60, mean -17.2 bps, t -0.57; q=1%: n=25, mean -73.0 bps, t -1.76.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 60 | 52.8 | -17.2 | -0.57 | -65.8 to 49.9 | -11.25% | -25.47% |
| q=5% | BUS | holdout | 37 | -9.8 | -79.8 | -2.12 | -147.4 to -30.2 | -26.36% | -26.67% |
| q=5% | KT1 | fit | 60 | 52.8 | -108.5 | -3.59 | -157.1 to -41.4 | -48.88% | -51.17% |
| q=5% | KT1 | holdout | 37 | -9.8 | -171.1 | -4.55 | -238.7 to -121.5 | -47.71% | -47.71% |
Holdout placebo p 0.683; selection-aware in-sample permutation p 0.297.

### ETH
Split for RohOnChain (a): first 70% of the funding span = 2025-12-03 to 2026-08-16; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | BUS | holdout 2026 | 777 | 1.7 | -68.3 | -29.69 | -71.2 to -65.1 | 9.3% | -99.52% | -99.52% | -9.59 |
| 1h (supplement) | BUS | 2026-09+ | 237 | 5.1 | -64.9 | -13.33 | -69.6 to -60.4 | 11.0% | -78.78% | -78.78% | -10.48 |
| 1h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | KT1 | holdout 2026 | 777 | 1.7 | -159.6 | -69.36 | -162.5 to -156.4 | 1.7% | -100.00% | -100.00% | -10.30 |
| 1h (supplement) | KT1 | 2026-09+ | 237 | 5.1 | -156.2 | -32.08 | -160.9 to -151.7 | 2.1% | -97.62% | -97.62% | -11.39 |
| 4h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | BUS | holdout 2026 | 304 | 2.7 | -67.3 | -10.99 | -76.1 to -57.1 | 19.4% | -87.38% | -87.55% | -8.25 |
| 4h (supplement) | BUS | 2026-09+ | 96 | 3.8 | -66.2 | -5.53 | -85.7 to -44.6 | 18.8% | -47.49% | -47.49% | -9.22 |
| 4h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | KT1 | holdout 2026 | 304 | 2.7 | -158.6 | -25.90 | -167.4 to -148.4 | 6.9% | -99.24% | -99.24% | -11.07 |
| 4h (supplement) | KT1 | 2026-09+ | 96 | 3.8 | -157.5 | -13.16 | -177.0 to -135.9 | 9.4% | -78.36% | -78.36% | -12.30 |
| 8h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | BUS | holdout 2026 | 213 | 4.9 | -65.1 | -6.00 | -81.6 to -48.1 | 26.8% | -75.79% | -76.47% | -5.32 |
| 8h (supplement) | BUS | 2026-09+ | 70 | -9.7 | -79.7 | -4.12 | -109.6 to -42.8 | 22.9% | -43.39% | -43.39% | -7.40 |
| 8h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | KT1 | holdout 2026 | 213 | 4.9 | -156.4 | -14.40 | -172.9 to -139.4 | 12.2% | -96.61% | -96.65% | -9.53 |
| 8h (supplement) | KT1 | 2026-09+ | 70 | -9.7 | -171.0 | -8.84 | -200.9 to -134.1 | 14.3% | -70.37% | -70.37% | -11.54 |
| 24h (primary) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | BUS | holdout 2026 | 120 | 4.9 | -65.1 | -2.31 | -119.0 to -11.8 | 34.2% | -56.87% | -62.35% | -2.38 |
| 24h (primary) | BUS | 2026-09+ | 38 | -61.1 | -131.1 | -3.35 | -196.4 to -64.2 | 23.7% | -40.10% | -40.20% | -6.16 |
| 24h (primary) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | KT1 | holdout 2026 | 120 | 4.9 | -156.4 | -5.54 | -210.3 to -103.1 | 23.3% | -85.77% | -86.89% | -5.36 |
| 24h (primary) | KT1 | 2026-09+ | 38 | -61.1 | -222.4 | -5.69 | -287.7 to -155.5 | 13.2% | -57.93% | -57.93% | -9.22 |

24h holdout placebo p (random entries): 0.238. Overlapping-hours robustness (excess bps vs other hours, NW t): fit not measured; holdout 20.5 bps, t 0.85, 775 extreme hours.

Exploratory only, direction splits known at the stamp (S1 = BTC prior completed UTC day sign; S2 = BTC return 00:00 UTC to the event hour; no F7 same-day label; no pass line):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| s1up | BUS | 0 | not measured | not measured | 66 | -76.2 | -1.94 |
| s1up | KT1 | 0 | not measured | not measured | 66 | -167.5 | -4.25 |
| s1down | BUS | 0 | not measured | not measured | 70 | -56.8 | -1.86 |
| s1down | KT1 | 0 | not measured | not measured | 70 | -148.1 | -4.85 |
| s2up | BUS | 0 | not measured | not measured | 67 | -37.6 | -0.97 |
| s2up | KT1 | 0 | not measured | not measured | 67 | -128.9 | -3.33 |
| s2down | BUS | 0 | not measured | not measured | 85 | -59.5 | -1.98 |
| s2down | KT1 | 0 | not measured | not measured | 85 | -150.8 | -5.02 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=96, mean -97.3 bps, t -2.84; q=5%: n=66, mean -82.0 bps, t -1.88; q=1%: n=24, mean -69.7 bps, t -0.73.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 24 | 0.3 | -69.7 | -0.73 | -212.6 to 58.0 | -17.55% | -21.73% |
| q=1% | BUS | holdout | 13 | -49.6 | -119.6 | -1.34 | -246.0 to 9.7 | -15.03% | -15.29% |
| q=1% | KT1 | fit | 24 | 0.3 | -161.0 | -1.69 | -303.9 to -33.3 | -33.98% | -35.95% |
| q=1% | KT1 | holdout | 13 | -49.6 | -210.9 | -2.36 | -337.3 to -81.6 | -24.70% | -24.70% |
Holdout placebo p 0.668; selection-aware in-sample permutation p 0.417.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=95, mean -15.2 bps, t -0.51; q=5%: n=70, mean 27.1 bps, t 0.83; q=1%: n=36, mean 12.9 bps, t 0.27.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 70 | 97.1 | 27.1 | 0.83 | -44.0 to 119.1 | 17.86% | -24.47% |
| q=5% | BUS | holdout | 34 | -5.4 | -75.4 | -1.64 | -142.9 to -9.9 | -23.60% | -27.64% |
| q=5% | KT1 | fit | 70 | 97.1 | -64.2 | -1.97 | -135.3 to 27.8 | -37.90% | -47.96% |
| q=5% | KT1 | holdout | 34 | -5.4 | -166.7 | -3.62 | -234.2 to -101.2 | -44.22% | -44.23% |
Holdout placebo p 0.646; selection-aware in-sample permutation p 0.071.

## Gates, DSR, PBO and verdicts

Test 3 locked rule, 24h, per dataset / asset / cost row (G1 = signal-shift permutation on the fit period [no selection in the locked rule], G2 = net mean over the whole out-of-sample post-warm-up sample > 0, G3 = signal-shift permutation on the whole post-warm-up sample, G4 = holdout bar; n_trials = 128):
| dataset | asset | row | holdout n | net bps | net t | placebo p | G1 | G2 | G3 | G4 | G5 (2x) | DSR | PBO | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | BUS | 119 | -67.1 | -3.09 | 0.244 | False | False | False | False | False | 0.0000 | 0.398 | **FAIL** |
| hyperliquid | BTC | KT1 | 119 | -158.4 | -7.29 | 0.244 | False | False | False | False | False | 0.0000 | 0.050 | **FAIL** |
| hyperliquid | ETH | BUS | 114 | -62.9 | -2.21 | 0.242 | False | False | False | False | False | 0.0001 | 0.132 | **FAIL** |
| hyperliquid | ETH | KT1 | 114 | -154.2 | -5.41 | 0.242 | False | False | False | False | False | 0.0000 | 0.024 | **FAIL** |
| kraken | BTC | BUS | 106 | -72.1 | -3.07 | 0.343 | None | False | False | False | False | 0.0000 | 0.718 | **FAIL** |
| kraken | BTC | KT1 | 106 | -163.4 | -6.97 | 0.343 | None | False | False | False | False | 0.0000 | 0.295 | **FAIL** |
| kraken | ETH | BUS | 120 | -65.1 | -2.31 | 0.238 | None | False | False | False | False | 0.0000 | 0.536 | **FAIL** |
| kraken | ETH | KT1 | 120 | -156.4 | -5.54 | 0.238 | None | False | False | False | False | 0.0000 | 0.246 | **FAIL** |

Hurdle (2 x pass/fail cost) and sensitivity rows, Test 3 locked rule 24h (re-costed from gross mean and SD):
| dataset | asset | row | kind | RT bps | segment | n | net bps | net t |
|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | BUS2x | 2x hurdle | 140.00 | fit | 201 | -108.9 | -5.70 |
| hyperliquid | BTC | BUS2x | 2x hurdle | 140.00 | holdout | 119 | -137.1 | -6.31 |
| hyperliquid | BTC | KT12x | 2x hurdle | 322.60 | fit | 201 | -291.5 | -15.27 |
| hyperliquid | BTC | KT12x | 2x hurdle | 322.60 | holdout | 119 | -319.7 | -14.72 |
| hyperliquid | BTC | S_BA14 | sensitivity only | 14.00 | fit | 201 | 17.1 | 0.90 |
| hyperliquid | BTC | S_BA14 | sensitivity only | 14.00 | holdout | 119 | -11.1 | -0.51 |
| hyperliquid | BTC | S_KT1_maker | sensitivity only | 81.30 | fit | 201 | -50.2 | -2.63 |
| hyperliquid | BTC | S_KT1_maker | sensitivity only | 81.30 | holdout | 119 | -78.4 | -3.61 |
| hyperliquid | BTC | S_KT1_mixed | sensitivity only | 121.30 | fit | 201 | -90.2 | -4.72 |
| hyperliquid | BTC | S_KT1_mixed | sensitivity only | 121.30 | holdout | 119 | -118.4 | -5.45 |
| hyperliquid | BTC | S_CBA_intro | sensitivity only | 181.30 | fit | 201 | -150.2 | -7.87 |
| hyperliquid | BTC | S_CBA_intro | sensitivity only | 181.30 | holdout | 119 | -178.4 | -8.21 |
| hyperliquid | BTC | S_BCONV | sensitivity only | null (not measured) | fit | 201 | not measured | not measured |
| hyperliquid | BTC | S_BCONV | sensitivity only | null (not measured) | holdout | 119 | not measured | not measured |
| hyperliquid | ETH | BUS2x | 2x hurdle | 140.00 | fit | 228 | -164.7 | -6.70 |
| hyperliquid | ETH | BUS2x | 2x hurdle | 140.00 | holdout | 114 | -132.9 | -4.66 |
| hyperliquid | ETH | KT12x | 2x hurdle | 322.60 | fit | 228 | -347.3 | -14.13 |
| hyperliquid | ETH | KT12x | 2x hurdle | 322.60 | holdout | 114 | -315.5 | -11.07 |
| hyperliquid | ETH | S_BA14 | sensitivity only | 14.00 | fit | 228 | -38.7 | -1.57 |
| hyperliquid | ETH | S_BA14 | sensitivity only | 14.00 | holdout | 114 | -6.9 | -0.24 |
| hyperliquid | ETH | S_KT1_maker | sensitivity only | 81.30 | fit | 228 | -106.0 | -4.31 |
| hyperliquid | ETH | S_KT1_maker | sensitivity only | 81.30 | holdout | 114 | -74.2 | -2.60 |
| hyperliquid | ETH | S_KT1_mixed | sensitivity only | 121.30 | fit | 228 | -146.0 | -5.94 |
| hyperliquid | ETH | S_KT1_mixed | sensitivity only | 121.30 | holdout | 114 | -114.2 | -4.01 |
| hyperliquid | ETH | S_CBA_intro | sensitivity only | 181.30 | fit | 228 | -206.0 | -8.38 |
| hyperliquid | ETH | S_CBA_intro | sensitivity only | 181.30 | holdout | 114 | -174.2 | -6.11 |
| hyperliquid | ETH | S_BCONV | sensitivity only | null (not measured) | fit | 228 | not measured | not measured |
| hyperliquid | ETH | S_BCONV | sensitivity only | null (not measured) | holdout | 114 | not measured | not measured |
| kraken | BTC | BUS2x | 2x hurdle | 140.00 | fit | 0 | not measured | not measured |
| kraken | BTC | BUS2x | 2x hurdle | 140.00 | holdout | 106 | -142.1 | -6.06 |
| kraken | BTC | KT12x | 2x hurdle | 322.60 | fit | 0 | not measured | not measured |
| kraken | BTC | KT12x | 2x hurdle | 322.60 | holdout | 106 | -324.7 | -13.85 |
| kraken | BTC | S_BA14 | sensitivity only | 14.00 | fit | 0 | not measured | not measured |
| kraken | BTC | S_BA14 | sensitivity only | 14.00 | holdout | 106 | -16.1 | -0.68 |
| kraken | BTC | S_KT1_maker | sensitivity only | 81.30 | fit | 0 | not measured | not measured |
| kraken | BTC | S_KT1_maker | sensitivity only | 81.30 | holdout | 106 | -83.4 | -3.56 |
| kraken | BTC | S_KT1_mixed | sensitivity only | 121.30 | fit | 0 | not measured | not measured |
| kraken | BTC | S_KT1_mixed | sensitivity only | 121.30 | holdout | 106 | -123.4 | -5.26 |
| kraken | BTC | S_CBA_intro | sensitivity only | 181.30 | fit | 0 | not measured | not measured |
| kraken | BTC | S_CBA_intro | sensitivity only | 181.30 | holdout | 106 | -183.4 | -7.82 |
| kraken | BTC | S_BCONV | sensitivity only | null (not measured) | fit | 0 | not measured | not measured |
| kraken | BTC | S_BCONV | sensitivity only | null (not measured) | holdout | 106 | not measured | not measured |
| kraken | ETH | BUS2x | 2x hurdle | 140.00 | fit | 0 | not measured | not measured |
| kraken | ETH | BUS2x | 2x hurdle | 140.00 | holdout | 120 | -135.1 | -4.79 |
| kraken | ETH | KT12x | 2x hurdle | 322.60 | fit | 0 | not measured | not measured |
| kraken | ETH | KT12x | 2x hurdle | 322.60 | holdout | 120 | -317.7 | -11.25 |
| kraken | ETH | S_BA14 | sensitivity only | 14.00 | fit | 0 | not measured | not measured |
| kraken | ETH | S_BA14 | sensitivity only | 14.00 | holdout | 120 | -9.1 | -0.32 |
| kraken | ETH | S_KT1_maker | sensitivity only | 81.30 | fit | 0 | not measured | not measured |
| kraken | ETH | S_KT1_maker | sensitivity only | 81.30 | holdout | 120 | -76.4 | -2.71 |
| kraken | ETH | S_KT1_mixed | sensitivity only | 121.30 | fit | 0 | not measured | not measured |
| kraken | ETH | S_KT1_mixed | sensitivity only | 121.30 | holdout | 120 | -116.4 | -4.12 |
| kraken | ETH | S_CBA_intro | sensitivity only | 181.30 | fit | 0 | not measured | not measured |
| kraken | ETH | S_CBA_intro | sensitivity only | 181.30 | holdout | 120 | -176.4 | -6.25 |
| kraken | ETH | S_BCONV | sensitivity only | null (not measured) | fit | 0 | not measured | not measured |
| kraken | ETH | S_BCONV | sensitivity only | null (not measured) | holdout | 120 | not measured | not measured |

RohOnChain (a) bar (holdout net mean > 0, t > 3, n >= 100, placebo p < 0.05; Holm across 4 tests recorded in results.json):
| dataset | asset | side | tail | row | holdout n | net bps | net t | placebo p | bar incl. 2x hurdle |
|---|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | long | q=1% | BUS | 32 | -88.9 | -2.01 | 0.560 | FAIL |
| hyperliquid | BTC | long | q=1% | KT1 | 32 | -180.2 | -4.07 | 0.560 | FAIL |
| hyperliquid | BTC | short | q=1% | BUS | 6 | -74.2 | -1.14 | 0.570 | FAIL |
| hyperliquid | BTC | short | q=1% | KT1 | 6 | -165.5 | -2.55 | 0.570 | FAIL |
| hyperliquid | ETH | long | q=1% | BUS | 33 | -45.5 | -0.78 | 0.246 | FAIL |
| hyperliquid | ETH | long | q=1% | KT1 | 33 | -136.8 | -2.35 | 0.246 | FAIL |
| hyperliquid | ETH | short | q=1% | BUS | 7 | -90.6 | -0.92 | 0.641 | FAIL |
| hyperliquid | ETH | short | q=1% | KT1 | 7 | -181.9 | -1.85 | 0.641 | FAIL |
| kraken | BTC | long | q=5% | BUS | 26 | -114.9 | -2.31 | 0.772 | FAIL |
| kraken | BTC | long | q=5% | KT1 | 26 | -206.2 | -4.14 | 0.772 | FAIL |
| kraken | BTC | short | q=5% | BUS | 37 | -79.8 | -2.12 | 0.683 | FAIL |
| kraken | BTC | short | q=5% | KT1 | 37 | -171.1 | -4.55 | 0.683 | FAIL |
| kraken | ETH | long | q=1% | BUS | 13 | -119.6 | -1.34 | 0.668 | FAIL |
| kraken | ETH | long | q=1% | KT1 | 13 | -210.9 | -2.36 | 0.668 | FAIL |
| kraken | ETH | short | q=5% | BUS | 34 | -75.4 | -1.64 | 0.646 | FAIL |
| kraken | ETH | short | q=5% | KT1 | 34 | -166.7 | -3.62 | 0.646 | FAIL |
