# Results (v1): extreme funding -> next-24h spot return (spec Test 3) + RohOnChain (a) funding fade

Run 2026-12-04 05:27 UTC. Pre-registration: `test_plan.md` + `test_plan-amendment-20261203-2215.md` + `test_plan-amendment-20261203-2225.md` + `test_plan-amendment-20261203-2252.md` (Amendment 3) + `test_plan-amendment-20261203-2259.md` (Amendment 4: Overseer 1 and Overseer 3; hashes in `../PREREG-LOG.md`). Legacy v0 = `results_v0_legacy.md`. **Entry verdict: REJECT (status rejected-for-money). Info-only (the Owner has no perps); no paper promotion. Overseer 1 and Overseer 3. The FAIL against the bar stands.**


## Headline (Amendment 3)
Entry verdict: **REJECT** (status `rejected-for-money`). S_BA14 (Binance.US Advanced 14 bps RT) net mean and t are shown beside the pass/fail rows so the FAIL is visible at the adopted Advanced default, not only at the 70 bps floor. S_BA14 is sensitivity only and never decides pass/fail.

Kraken Futures history is about 365 days. After the locked 180-day lookback, **fit n=0**. The 2026 Kraken trades are the only post-warmup sample, not a holdout in the train/test sense (the table still uses the segment label “holdout 2026” for continuity with the locked window dates). This test is info-only. Any later retest uses post-2026-08 data only, with the 70 bps floor and the 2x hurdle, and a holdout that has not already been viewed. The 2026 window, including 2026-09+, has been seen in legacy v0, in the placeholder-cost v1 run, and in the reported Amendment-2 run. Placeholder outputs were moved to `_archive/2026-12-03-not-results/`. Cell-level tables and the stored equity curve are under `exports/`; trade-level series were not recomputed and are noted for the next rerun.

Test 3 locked rule, 24h long after extreme-negative funding, holdout 2026:

| dataset | asset | holdout n | holdout gross bps | BUS net bps | BUS t | S_BA14 net bps (sensitivity) | S_BA14 t (sensitivity) | KT1 net bps | KT1 t | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | 119 | 2.9 | -67.1 | -3.09 | -11.1 | -0.51 | -162.1 | -7.46 | REJECT |
| hyperliquid | ETH | 114 | 7.1 | -62.9 | -2.21 | -6.9 | -0.24 | -155.5 | -5.46 | REJECT |
| kraken | BTC | 106 | -2.1 | -72.1 | -3.07 | -16.1 | -0.68 | -167.0 | -7.12 | REJECT |
| kraken | ETH | 120 | 4.9 | -65.1 | -2.31 | -9.1 | -0.32 | -157.7 | -5.59 | REJECT |

## Hypothesis and source
After extreme-negative perp funding the next-24h spot return is positive after costs (Memon et al. F6; spec Test 3), and a 24h fade after extreme funding works (RohOnChain (a), batch 05). Source note `raw/research/2026-12-03-timing-funding-rate-windows.md`; spec `raw/research/2026-12-03-timing-backtest-specs.md`.

## Data, venue, costs
- Funding A: Kraken Futures `GET https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD|PF_ETHUSD` (8770 hourly rows from 2025-12-03 09:00 UTC; endpoint serves ~365 days only). Funding B: Hyperliquid `POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":"BTC"|"ETH"}` (30678 hourly rows from 2023-05-12). Spot: Coinbase Exchange `GET /products/{BTC-USD,ETH-USD}/candles?granularity=3600`, 2023-05-01..2026-12-03. Deviation: spec prefers Binance USD-M funding / Binance.US spot; no Binance data used.
- **venue**: Coinbase spot prices (proxy), funding from Kraken Futures / Hyperliquid; pass/fail cost rows (COST AMENDMENT 2): BUS = max(Binance.US taker 0.04% RT + measured p90 spread + 2 x p90 slippage ($10k, live Kraken book), 0.70% RT) and KT1 = max(Kraken Pro T1 taker 1.60% RT + the same measurement, 0.70% RT); the result must also pass at 2x; sensitivity rows (Binance.US Advanced 0.14%, Kraken maker/mixed, Coinbase Advanced Intro, Buy/Convert null) are reported separately and never decide pass/fail. **cost_model** measured 2026-12-03T22:18:27.479971-07:00; Coinbase Advanced Intro 0.50%/0.90% verified 2026-12-03 (snapshots `2026-12-03-2222MST-coinbase_fees.txt` sha256 10362695…3b91 and `2026-12-03-2258MST-coinbase-advanced-vip.html`); Buy/Convert remains not measured. Official Binance.US and Kraken Pro T1 fee pages were also snapped 22:58 MST (see `references/snapshots/2026-12-03-2258MST-fee-verification-note.md`). The 70 bps floor and 2x hurdle are unchanged. Shorts: same round-trip cost plus actual hourly funding received; no borrow.

| asset | row | pass/fail RT bps = max(fee + measured spread + 2 x slippage, 70) |
|---|---|---|
| BTC | BUS | 70.000 |
| BTC | KT1 | 164.956 |
| ETH | BUS | 70.000 |
| ETH | KT1 | 162.596 |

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
| 1h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 1795 | 0.4 | -164.6 | -121.93 | -167.4 to -161.7 | 1.1% | -100.00% | -100.00% | -8.21 |
| 1h (supplement) | KT1 | holdout 2026 | 986 | 0.1 | -164.9 | -88.99 | -167.1 to -162.9 | 0.8% | -100.00% | -100.00% | -11.33 |
| 1h (supplement) | KT1 | 2026-09+ | 189 | -1.6 | -166.5 | -34.57 | -171.3 to -160.9 | 1.6% | -95.84% | -95.84% | -10.12 |
| 4h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 637 | 3.5 | -66.5 | -14.60 | -74.6 to -57.6 | 19.0% | -98.63% | -98.63% | -6.38 |
| 4h (supplement) | BUS | holdout 2026 | 360 | 2.7 | -67.3 | -11.00 | -76.7 to -59.7 | 19.2% | -91.43% | -91.47% | -9.10 |
| 4h (supplement) | BUS | 2026-09+ | 73 | -8.9 | -78.9 | -4.10 | -99.6 to -61.6 | 19.2% | -44.45% | -44.45% | -9.30 |
| 4h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 637 | 3.5 | -161.4 | -35.46 | -169.6 to -152.5 | 5.7% | -100.00% | -100.00% | -8.32 |
| 4h (supplement) | KT1 | holdout 2026 | 360 | 2.7 | -162.3 | -26.51 | -171.6 to -154.6 | 6.4% | -99.73% | -99.73% | -11.99 |
| 4h (supplement) | KT1 | 2026-09+ | 73 | -8.9 | -173.8 | -9.03 | -194.6 to -156.5 | 8.2% | -72.48% | -72.48% | -11.39 |
| 8h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 409 | 9.9 | -60.1 | -7.84 | -72.5 to -47.9 | 24.7% | -91.90% | -91.90% | -4.40 |
| 8h (supplement) | BUS | holdout 2026 | 228 | 6.9 | -63.1 | -7.07 | -78.0 to -50.7 | 23.2% | -76.87% | -76.90% | -6.55 |
| 8h (supplement) | BUS | 2026-09+ | 49 | -13.9 | -83.9 | -4.08 | -124.6 to -52.4 | 20.4% | -34.16% | -34.16% | -8.45 |
| 8h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 409 | 9.9 | -155.0 | -20.23 | -167.5 to -142.9 | 11.7% | -99.84% | -99.84% | -7.67 |
| 8h (supplement) | KT1 | holdout 2026 | 228 | 6.9 | -158.1 | -17.70 | -172.9 to -145.6 | 8.8% | -97.41% | -97.41% | -11.12 |
| 8h (supplement) | KT1 | 2026-09+ | 49 | -13.9 | -178.9 | -8.69 | -219.6 to -147.3 | 6.1% | -58.91% | -58.91% | -11.62 |
| 24h (primary) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 201 | 31.1 | -38.9 | -2.04 | -66.2 to -8.9 | 45.8% | -57.53% | -57.94% | -1.25 |
| 24h (primary) | BUS | holdout 2026 | 119 | 2.9 | -67.1 | -3.09 | -109.0 to -32.3 | 37.8% | -56.62% | -57.75% | -3.15 |
| 24h (primary) | BUS | 2026-09+ | 30 | -75.6 | -145.6 | -3.18 | -259.4 to -57.8 | 33.3% | -36.21% | -36.88% | -5.73 |
| 24h (primary) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 201 | 31.1 | -133.8 | -7.01 | -161.2 to -103.9 | 26.9% | -93.82% | -93.82% | -3.96 |
| 24h (primary) | KT1 | holdout 2026 | 119 | 2.9 | -162.1 | -7.46 | -204.0 to -127.3 | 19.3% | -86.18% | -86.18% | -6.83 |
| 24h (primary) | KT1 | 2026-09+ | 30 | -75.6 | -240.6 | -5.25 | -354.3 to -152.7 | 6.7% | -52.30% | -52.30% | -8.20 |

24h holdout placebo p (random entries): 0.244. Overlapping-hours robustness (excess bps vs other hours, NW t): fit 33.5 bps, t 1.78, 1795 extreme hours; holdout 23.1 bps, t 1.03, 982 extreme hours.

Exploratory only, direction splits known at the stamp (S1 = BTC prior completed UTC day sign; S2 = BTC return 00:00 UTC to the event hour; no F7 same-day label; no pass line):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| s1up | BUS | 117 | -42.1 | -1.89 | 66 | -84.9 | -3.55 |
| s1up | KT1 | 117 | -137.1 | -6.15 | 66 | -179.9 | -7.52 |
| s1down | BUS | 122 | -43.0 | -1.75 | 72 | -67.1 | -2.16 |
| s1down | KT1 | 122 | -138.0 | -5.60 | 72 | -162.1 | -5.21 |
| s2up | BUS | 133 | -33.2 | -1.62 | 81 | -72.3 | -2.84 |
| s2up | KT1 | 133 | -128.2 | -6.26 | 81 | -167.2 | -6.58 |
| s2down | BUS | 156 | -33.9 | -1.64 | 88 | -60.1 | -2.15 |
| s2down | KT1 | 156 | -128.8 | -6.25 | 88 | -155.1 | -5.55 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=213, mean -46.0 bps, t -2.70; q=5%: n=169, mean -42.1 bps, t -2.21; q=1%: n=57, mean -24.3 bps, t -0.69.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 57 | 45.7 | -24.3 | -0.69 | -88.3 to 44.6 | -14.69% | -14.69% |
| q=1% | BUS | holdout | 32 | -18.9 | -88.9 | -2.01 | -178.9 to 16.4 | -25.59% | -30.46% |
| q=1% | KT1 | fit | 57 | 45.7 | -119.3 | -3.39 | -183.2 to -50.4 | -50.56% | -50.56% |
| q=1% | KT1 | holdout | 32 | -18.9 | -183.8 | -4.15 | -273.9 to -78.6 | -45.33% | -46.44% |
Holdout placebo p 0.560; selection-aware in-sample permutation p 0.113.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=206, mean -79.1 bps, t -4.59; q=5%: n=149, mean -99.6 bps, t -4.59; q=1%: n=66, mean -109.3 bps, t -3.02.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 66 | -39.3 | -109.3 | -3.02 | -162.7 to -47.5 | -53.00% | -53.59% |
| q=1% | BUS | holdout | 6 | -4.2 | -74.2 | -1.14 | -179.1 to 54.1 | -4.43% | -5.61% |
| q=1% | KT1 | fit | 66 | -39.3 | -204.3 | -5.64 | -257.7 to -142.4 | -75.15% | -75.23% |
| q=1% | KT1 | holdout | 6 | -4.2 | -169.1 | -2.60 | -274.0 to -40.8 | -9.79% | -10.06% |
Holdout placebo p 0.570; selection-aware in-sample permutation p 0.636.

### ETH
Split for RohOnChain (a): first 70% of the funding span = 2023-05-12 to 2025-11-08; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 1841 | 0.0 | -70.0 | -35.35 | -72.6 to -67.1 | 11.7% | -100.00% | -100.00% | -7.90 |
| 1h (supplement) | BUS | holdout 2026 | 944 | 0.4 | -69.6 | -26.10 | -72.8 to -65.3 | 11.9% | -99.87% | -99.87% | -9.54 |
| 1h (supplement) | BUS | 2026-09+ | 212 | 2.1 | -67.9 | -10.43 | -76.9 to -58.6 | 12.3% | -76.62% | -76.62% | -8.78 |
| 1h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 1841 | 0.0 | -162.6 | -82.13 | -165.2 to -159.7 | 2.3% | -100.00% | -100.00% | -8.59 |
| 1h (supplement) | KT1 | holdout 2026 | 944 | 0.4 | -162.1 | -60.84 | -165.4 to -157.9 | 3.0% | -100.00% | -100.00% | -10.58 |
| 1h (supplement) | KT1 | 2026-09+ | 212 | 2.1 | -160.5 | -24.66 | -169.5 to -151.2 | 3.3% | -96.79% | -96.79% | -10.03 |
| 4h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 695 | -0.7 | -70.7 | -10.21 | -80.2 to -61.4 | 25.9% | -99.36% | -99.36% | -5.58 |
| 4h (supplement) | BUS | holdout 2026 | 350 | 5.9 | -64.1 | -8.16 | -74.1 to -52.9 | 23.4% | -89.85% | -90.06% | -6.99 |
| 4h (supplement) | BUS | 2026-09+ | 88 | 6.5 | -63.5 | -4.00 | -85.7 to -39.6 | 19.3% | -43.48% | -43.48% | -6.90 |
| 4h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 695 | -0.7 | -163.3 | -23.58 | -172.8 to -154.0 | 8.9% | -100.00% | -100.00% | -8.33 |
| 4h (supplement) | KT1 | holdout 2026 | 350 | 5.9 | -156.7 | -19.95 | -166.7 to -145.5 | 9.1% | -99.62% | -99.62% | -10.41 |
| 4h (supplement) | KT1 | 2026-09+ | 88 | 6.5 | -156.1 | -9.83 | -178.3 to -132.2 | 9.1% | -75.21% | -75.21% | -10.12 |
| 8h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 449 | -2.7 | -72.7 | -6.04 | -91.6 to -55.0 | 32.1% | -96.75% | -96.78% | -3.82 |
| 8h (supplement) | BUS | holdout 2026 | 232 | 12.1 | -57.9 | -4.91 | -81.2 to -36.1 | 25.9% | -74.93% | -75.66% | -4.58 |
| 8h (supplement) | BUS | 2026-09+ | 61 | 0.6 | -69.4 | -4.35 | -110.2 to -32.7 | 18.0% | -34.90% | -35.77% | -6.69 |
| 8h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 449 | -2.7 | -165.3 | -13.74 | -184.2 to -147.6 | 19.2% | -99.95% | -99.95% | -6.89 |
| 8h (supplement) | KT1 | holdout 2026 | 232 | 12.1 | -150.5 | -12.76 | -173.7 to -128.7 | 14.2% | -97.14% | -97.16% | -8.94 |
| 8h (supplement) | KT1 | 2026-09+ | 61 | 0.6 | -161.9 | -10.16 | -202.8 to -125.3 | 8.2% | -63.24% | -63.24% | -10.19 |
| 24h (primary) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 228 | -24.7 | -94.7 | -3.85 | -137.1 to -51.4 | 41.2% | -90.31% | -91.62% | -2.32 |
| 24h (primary) | BUS | holdout 2026 | 114 | 7.1 | -62.9 | -2.21 | -118.4 to -6.4 | 37.7% | -53.80% | -55.58% | -2.28 |
| 24h (primary) | BUS | 2026-09+ | 30 | -16.5 | -86.5 | -2.14 | -189.9 to -4.1 | 33.3% | -23.49% | -24.69% | -4.07 |
| 24h (primary) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 228 | -24.7 | -187.3 | -7.62 | -229.7 to -144.0 | 23.7% | -98.86% | -98.89% | -4.30 |
| 24h (primary) | KT1 | holdout 2026 | 114 | 7.1 | -155.5 | -5.46 | -211.0 to -99.0 | 27.2% | -84.13% | -84.31% | -5.26 |
| 24h (primary) | KT1 | 2026-09+ | 30 | -16.5 | -179.1 | -4.43 | -282.5 to -96.7 | 26.7% | -42.27% | -42.27% | -7.35 |

24h holdout placebo p (random entries): 0.242. Overlapping-hours robustness (excess bps vs other hours, NW t): fit -37.8 bps, t -1.31, 1841 extreme hours; holdout 13.0 bps, t 0.44, 944 extreme hours.

Exploratory only, direction splits known at the stamp (S1 = BTC prior completed UTC day sign; S2 = BTC return 00:00 UTC to the event hour; no F7 same-day label; no pass line):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| s1up | BUS | 114 | -45.2 | -1.65 | 63 | -62.7 | -1.65 |
| s1up | KT1 | 114 | -137.8 | -5.04 | 63 | -155.3 | -4.09 |
| s1down | BUS | 144 | -108.3 | -2.91 | 70 | -51.4 | -1.41 |
| s1down | KT1 | 144 | -200.9 | -5.39 | 70 | -144.0 | -3.95 |
| s2up | BUS | 144 | -86.8 | -2.67 | 70 | -22.2 | -0.62 |
| s2up | KT1 | 144 | -179.4 | -5.51 | 70 | -114.8 | -3.19 |
| s2down | BUS | 182 | -100.5 | -3.83 | 92 | -83.3 | -2.69 |
| s2down | KT1 | 182 | -193.1 | -7.36 | 92 | -175.9 | -5.68 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=245, mean -89.1 bps, t -4.06; q=5%: n=178, mean -75.6 bps, t -2.85; q=1%: n=82, mean -45.3 bps, t -0.97.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 82 | 24.7 | -45.3 | -0.97 | -109.8 to 24.3 | -36.09% | -49.19% |
| q=1% | BUS | holdout | 33 | 24.5 | -45.5 | -0.78 | -130.0 to 24.9 | -15.52% | -21.11% |
| q=1% | KT1 | fit | 82 | 24.7 | -137.9 | -2.94 | -202.3 to -68.3 | -70.34% | -71.86% |
| q=1% | KT1 | holdout | 33 | 24.5 | -138.1 | -2.37 | -222.6 to -67.7 | -37.96% | -39.17% |
Holdout placebo p 0.246; selection-aware in-sample permutation p 0.358.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=200, mean -139.7 bps, t -5.91; q=5%: n=148, mean -128.8 bps, t -4.49; q=1%: n=65, mean -132.7 bps, t -2.82.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 65 | -62.7 | -132.7 | -2.82 | -234.5 to -40.2 | -60.04% | -60.50% |
| q=1% | BUS | holdout | 7 | -20.6 | -90.6 | -0.92 | -222.3 to 146.4 | -6.37% | -9.35% |
| q=1% | KT1 | fit | 65 | -62.7 | -225.3 | -4.79 | -327.0 to -132.8 | -78.37% | -78.42% |
| q=1% | KT1 | holdout | 7 | -20.6 | -183.2 | -1.86 | -314.9 to 53.8 | -12.33% | -14.35% |
Holdout placebo p 0.641; selection-aware in-sample permutation p 0.921.

## Dataset A Kraken Futures funding (latest ~365 days)

Label (Amendment 4): **fit n=0**. After the locked 180-day lookback on ~365 days of history there are no fit-period (through 2025-12-31) signals. The 2026 rows below are the only post-warmup sample, not a train/test holdout.

### BTC
Split for RohOnChain (a): first 70% of the funding span = 2025-12-03 to 2026-08-16; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | BUS | holdout 2026 | 693 | 1.0 | -69.0 | -33.94 | -72.7 to -65.1 | 6.3% | -99.18% | -99.18% | -10.03 |
| 1h (supplement) | BUS | 2026-09+ | 89 | 4.6 | -65.4 | -7.55 | -79.2 to -50.8 | 9.0% | -44.38% | -44.38% | -9.60 |
| 1h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | KT1 | holdout 2026 | 693 | 1.0 | -163.9 | -80.65 | -167.6 to -160.0 | 2.0% | -100.00% | -100.00% | -10.44 |
| 1h (supplement) | KT1 | 2026-09+ | 89 | 4.6 | -160.3 | -18.50 | -174.2 to -145.8 | 4.5% | -76.34% | -76.34% | -10.26 |
| 4h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | BUS | holdout 2026 | 273 | 2.8 | -67.2 | -11.44 | -80.1 to -53.9 | 17.6% | -84.33% | -85.17% | -8.62 |
| 4h (supplement) | BUS | 2026-09+ | 47 | 12.2 | -57.8 | -3.04 | -98.9 to -7.6 | 14.9% | -24.15% | -28.21% | -5.04 |
| 4h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | KT1 | holdout 2026 | 273 | 2.8 | -162.1 | -27.60 | -175.0 to -148.9 | 4.8% | -98.86% | -98.89% | -11.12 |
| 4h (supplement) | KT1 | 2026-09+ | 47 | 12.2 | -152.8 | -8.04 | -193.8 to -102.5 | 10.6% | -51.69% | -52.95% | -9.37 |
| 8h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | BUS | holdout 2026 | 188 | 2.3 | -67.7 | -6.09 | -87.0 to -48.2 | 20.2% | -72.70% | -73.87% | -5.68 |
| 8h (supplement) | BUS | 2026-09+ | 38 | -2.9 | -72.9 | -2.11 | -105.5 to -42.0 | 15.8% | -24.91% | -24.92% | -4.16 |
| 8h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | KT1 | holdout 2026 | 188 | 2.3 | -162.6 | -14.64 | -182.0 to -143.1 | 9.0% | -95.52% | -95.58% | -9.82 |
| 8h (supplement) | KT1 | 2026-09+ | 38 | -2.9 | -167.9 | -4.85 | -200.5 to -136.9 | 13.2% | -47.89% | -47.89% | -8.13 |
| 24h (primary) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | BUS | holdout 2026 | 106 | -2.1 | -72.1 | -3.07 | -120.4 to -26.6 | 32.1% | -54.95% | -59.25% | -3.12 |
| 24h (primary) | BUS | 2026-09+ | 27 | -79.1 | -149.1 | -3.30 | -215.0 to -84.0 | 18.5% | -33.84% | -36.13% | -5.82 |
| 24h (primary) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | KT1 | holdout 2026 | 106 | -2.1 | -167.0 | -7.12 | -215.3 to -121.5 | 22.6% | -83.74% | -85.03% | -6.46 |
| 24h (primary) | KT1 | 2026-09+ | 27 | -79.1 | -244.1 | -5.41 | -309.9 to -179.0 | 11.1% | -49.07% | -50.38% | -8.10 |

24h holdout placebo p (random entries): 0.343. Overlapping-hours robustness (excess bps vs other hours, NW t): fit not measured; holdout 32.1 bps, t 1.65, 690 extreme hours.

Exploratory only, direction splits known at the stamp (S1 = BTC prior completed UTC day sign; S2 = BTC return 00:00 UTC to the event hour; no F7 same-day label; no pass line):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| s1up | BUS | 0 | not measured | not measured | 61 | -77.6 | -2.54 |
| s1up | KT1 | 0 | not measured | not measured | 61 | -172.5 | -5.66 |
| s1down | BUS | 0 | not measured | not measured | 62 | -60.3 | -2.09 |
| s1down | KT1 | 0 | not measured | not measured | 62 | -155.2 | -5.38 |
| s2up | BUS | 0 | not measured | not measured | 66 | -63.1 | -2.01 |
| s2up | KT1 | 0 | not measured | not measured | 66 | -158.0 | -5.04 |
| s2down | BUS | 0 | not measured | not measured | 68 | -55.0 | -1.95 |
| s2down | KT1 | 0 | not measured | not measured | 68 | -149.9 | -5.32 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=94, mean -93.7 bps, t -3.49; q=5%: n=61, mean -59.2 bps, t -1.85; q=1%: n=19, mean -125.4 bps, t -2.34.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 61 | 10.8 | -59.2 | -1.85 | -123.3 to -3.9 | -31.71% | -31.84% |
| q=5% | BUS | holdout | 26 | -44.9 | -114.9 | -2.31 | -195.7 to -14.4 | -26.57% | -32.38% |
| q=5% | KT1 | fit | 61 | 10.8 | -154.2 | -4.82 | -218.3 to -98.9 | -61.99% | -61.99% |
| q=5% | KT1 | holdout | 26 | -44.9 | -209.9 | -4.21 | -290.7 to -109.3 | -42.88% | -45.39% |
Holdout placebo p 0.772; selection-aware in-sample permutation p 0.519.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=76, mean -30.3 bps, t -1.07; q=5%: n=60, mean -17.2 bps, t -0.57; q=1%: n=25, mean -73.0 bps, t -1.76.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 60 | 52.8 | -17.2 | -0.57 | -65.8 to 49.9 | -11.25% | -25.47% |
| q=5% | BUS | holdout | 37 | -9.8 | -79.8 | -2.12 | -147.4 to -30.2 | -26.36% | -26.67% |
| q=5% | KT1 | fit | 60 | 52.8 | -112.2 | -3.71 | -160.8 to -45.0 | -50.00% | -52.15% |
| q=5% | KT1 | holdout | 37 | -9.8 | -174.7 | -4.64 | -242.3 to -125.2 | -48.42% | -48.42% |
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
| 1h (supplement) | KT1 | holdout 2026 | 777 | 1.7 | -160.9 | -69.92 | -163.7 to -157.7 | 1.7% | -100.00% | -100.00% | -10.30 |
| 1h (supplement) | KT1 | 2026-09+ | 237 | 5.1 | -157.5 | -32.35 | -162.2 to -153.0 | 2.1% | -97.69% | -97.69% | -11.39 |
| 4h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | BUS | holdout 2026 | 304 | 2.7 | -67.3 | -10.99 | -76.1 to -57.1 | 19.4% | -87.38% | -87.55% | -8.25 |
| 4h (supplement) | BUS | 2026-09+ | 96 | 3.8 | -66.2 | -5.53 | -85.7 to -44.6 | 18.8% | -47.49% | -47.49% | -9.22 |
| 4h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | KT1 | holdout 2026 | 304 | 2.7 | -159.9 | -26.11 | -168.7 to -149.7 | 6.9% | -99.27% | -99.27% | -11.08 |
| 4h (supplement) | KT1 | 2026-09+ | 96 | 3.8 | -158.8 | -13.27 | -178.3 to -137.2 | 9.4% | -78.63% | -78.63% | -12.32 |
| 8h (supplement) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | BUS | holdout 2026 | 213 | 4.9 | -65.1 | -6.00 | -81.6 to -48.1 | 26.8% | -75.79% | -76.47% | -5.32 |
| 8h (supplement) | BUS | 2026-09+ | 70 | -9.7 | -79.7 | -4.12 | -109.6 to -42.8 | 22.9% | -43.39% | -43.39% | -7.40 |
| 8h (supplement) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | KT1 | holdout 2026 | 213 | 4.9 | -157.7 | -14.52 | -174.1 to -140.7 | 11.3% | -96.71% | -96.74% | -9.57 |
| 8h (supplement) | KT1 | 2026-09+ | 70 | -9.7 | -172.2 | -8.91 | -202.2 to -135.4 | 11.4% | -70.64% | -70.64% | -11.57 |
| 24h (primary) | BUS | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | BUS | holdout 2026 | 120 | 4.9 | -65.1 | -2.31 | -119.0 to -11.8 | 34.2% | -56.87% | -62.35% | -2.38 |
| 24h (primary) | BUS | 2026-09+ | 38 | -61.1 | -131.1 | -3.35 | -196.4 to -64.2 | 23.7% | -40.10% | -40.20% | -6.16 |
| 24h (primary) | KT1 | fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | KT1 | holdout 2026 | 120 | 4.9 | -157.7 | -5.59 | -211.6 to -104.4 | 23.3% | -85.99% | -87.09% | -5.40 |
| 24h (primary) | KT1 | 2026-09+ | 38 | -61.1 | -223.6 | -5.72 | -289.0 to -156.8 | 13.2% | -58.14% | -58.14% | -9.25 |

24h holdout placebo p (random entries): 0.238. Overlapping-hours robustness (excess bps vs other hours, NW t): fit not measured; holdout 20.5 bps, t 0.85, 775 extreme hours.

Exploratory only, direction splits known at the stamp (S1 = BTC prior completed UTC day sign; S2 = BTC return 00:00 UTC to the event hour; no F7 same-day label; no pass line):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| s1up | BUS | 0 | not measured | not measured | 66 | -76.2 | -1.94 |
| s1up | KT1 | 0 | not measured | not measured | 66 | -168.8 | -4.29 |
| s1down | BUS | 0 | not measured | not measured | 70 | -56.8 | -1.86 |
| s1down | KT1 | 0 | not measured | not measured | 70 | -149.4 | -4.89 |
| s2up | BUS | 0 | not measured | not measured | 67 | -37.6 | -0.97 |
| s2up | KT1 | 0 | not measured | not measured | 67 | -130.2 | -3.36 |
| s2down | BUS | 0 | not measured | not measured | 85 | -59.5 | -1.98 |
| s2down | KT1 | 0 | not measured | not measured | 85 | -152.1 | -5.06 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=96, mean -97.3 bps, t -2.84; q=5%: n=66, mean -82.0 bps, t -1.88; q=1%: n=24, mean -69.7 bps, t -0.73.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 24 | 0.3 | -69.7 | -0.73 | -212.6 to 58.0 | -17.55% | -21.73% |
| q=1% | BUS | holdout | 13 | -49.6 | -119.6 | -1.34 | -246.0 to 9.7 | -15.03% | -15.29% |
| q=1% | KT1 | fit | 24 | 0.3 | -162.3 | -1.70 | -305.2 to -34.6 | -34.19% | -36.14% |
| q=1% | KT1 | holdout | 13 | -49.6 | -212.2 | -2.37 | -338.6 to -82.9 | -24.83% | -24.83% |
Holdout placebo p 0.668; selection-aware in-sample permutation p 0.417.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=95, mean -15.2 bps, t -0.51; q=5%: n=70, mean 27.1 bps, t 0.83; q=1%: n=36, mean 12.9 bps, t 0.27.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 70 | 97.1 | 27.1 | 0.83 | -44.0 to 119.1 | 17.86% | -24.47% |
| q=5% | BUS | holdout | 34 | -5.4 | -75.4 | -1.64 | -142.9 to -9.9 | -23.60% | -27.64% |
| q=5% | KT1 | fit | 70 | 97.1 | -65.5 | -2.01 | -136.5 to 26.5 | -38.46% | -48.38% |
| q=5% | KT1 | holdout | 34 | -5.4 | -168.0 | -3.65 | -235.5 to -102.5 | -44.47% | -44.47% |
Holdout placebo p 0.646; selection-aware in-sample permutation p 0.071.

## Gates, DSR, PBO and verdicts

Test 3 locked rule, 24h, per dataset / asset / cost row (G1 = signal-shift permutation on the fit period [no selection in the locked rule], G2 = net mean over the whole out-of-sample post-warm-up sample > 0, G3 = signal-shift permutation on the whole post-warm-up sample, G4 = holdout bar; n_trials = 128):
| dataset | asset | row | holdout n | net bps | net t | placebo p | G1 | G2 | G3 | G4 | G5 (2x) | DSR | PBO | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | BUS | 119 | -67.1 | -3.09 | 0.244 | False | False | False | False | False | 0.0000 | 0.398 | **FAIL** |
| hyperliquid | BTC | KT1 | 119 | -162.1 | -7.46 | 0.244 | False | False | False | False | False | 0.0000 | 0.047 | **FAIL** |
| hyperliquid | ETH | BUS | 114 | -62.9 | -2.21 | 0.242 | False | False | False | False | False | 0.0001 | 0.132 | **FAIL** |
| hyperliquid | ETH | KT1 | 114 | -155.5 | -5.46 | 0.242 | False | False | False | False | False | 0.0000 | 0.023 | **FAIL** |
| kraken | BTC | BUS | 106 | -72.1 | -3.07 | 0.343 | None | False | False | False | False | 0.0000 | 0.718 | **FAIL** |
| kraken | BTC | KT1 | 106 | -167.0 | -7.12 | 0.343 | None | False | False | False | False | 0.0000 | 0.282 | **FAIL** |
| kraken | ETH | BUS | 120 | -65.1 | -2.31 | 0.238 | None | False | False | False | False | 0.0000 | 0.536 | **FAIL** |
| kraken | ETH | KT1 | 120 | -157.7 | -5.59 | 0.238 | None | False | False | False | False | 0.0000 | 0.208 | **FAIL** |

Hurdle (2 x pass/fail cost) and sensitivity rows, Test 3 locked rule 24h (re-costed from gross mean and SD):
| dataset | asset | row | kind | RT bps | segment | n | net bps | net t |
|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | BUS2x | 2x hurdle | 140.00 | fit | 201 | -108.9 | -5.70 |
| hyperliquid | BTC | BUS2x | 2x hurdle | 140.00 | holdout | 119 | -137.1 | -6.31 |
| hyperliquid | BTC | KT12x | 2x hurdle | 329.91 | fit | 201 | -298.8 | -15.66 |
| hyperliquid | BTC | KT12x | 2x hurdle | 329.91 | holdout | 119 | -327.0 | -15.05 |
| hyperliquid | BTC | S_BA14 | sensitivity only | 14.00 | fit | 201 | 17.1 | 0.90 |
| hyperliquid | BTC | S_BA14 | sensitivity only | 14.00 | holdout | 119 | -11.1 | -0.51 |
| hyperliquid | BTC | S_KT1_maker | sensitivity only | 84.96 | fit | 201 | -53.8 | -2.82 |
| hyperliquid | BTC | S_KT1_maker | sensitivity only | 84.96 | holdout | 119 | -82.1 | -3.78 |
| hyperliquid | BTC | S_KT1_mixed | sensitivity only | 124.96 | fit | 201 | -93.8 | -4.92 |
| hyperliquid | BTC | S_KT1_mixed | sensitivity only | 124.96 | holdout | 119 | -122.1 | -5.62 |
| hyperliquid | BTC | S_CBA_intro | sensitivity only | 181.52 | fit | 201 | -150.4 | -7.88 |
| hyperliquid | BTC | S_CBA_intro | sensitivity only | 181.52 | holdout | 119 | -178.6 | -8.22 |
| hyperliquid | BTC | S_BCONV | sensitivity only | null (not measured) | fit | 201 | not measured | not measured |
| hyperliquid | BTC | S_BCONV | sensitivity only | null (not measured) | holdout | 119 | not measured | not measured |
| hyperliquid | ETH | BUS2x | 2x hurdle | 140.00 | fit | 228 | -164.7 | -6.70 |
| hyperliquid | ETH | BUS2x | 2x hurdle | 140.00 | holdout | 114 | -132.9 | -4.66 |
| hyperliquid | ETH | KT12x | 2x hurdle | 325.19 | fit | 228 | -349.9 | -14.23 |
| hyperliquid | ETH | KT12x | 2x hurdle | 325.19 | holdout | 114 | -318.1 | -11.16 |
| hyperliquid | ETH | S_BA14 | sensitivity only | 14.00 | fit | 228 | -38.7 | -1.57 |
| hyperliquid | ETH | S_BA14 | sensitivity only | 14.00 | holdout | 114 | -6.9 | -0.24 |
| hyperliquid | ETH | S_KT1_maker | sensitivity only | 82.60 | fit | 228 | -107.3 | -4.36 |
| hyperliquid | ETH | S_KT1_maker | sensitivity only | 82.60 | holdout | 114 | -75.5 | -2.65 |
| hyperliquid | ETH | S_KT1_mixed | sensitivity only | 122.60 | fit | 228 | -147.3 | -5.99 |
| hyperliquid | ETH | S_KT1_mixed | sensitivity only | 122.60 | holdout | 114 | -115.5 | -4.05 |
| hyperliquid | ETH | S_CBA_intro | sensitivity only | 183.02 | fit | 228 | -207.7 | -8.45 |
| hyperliquid | ETH | S_CBA_intro | sensitivity only | 183.02 | holdout | 114 | -175.9 | -6.17 |
| hyperliquid | ETH | S_BCONV | sensitivity only | null (not measured) | fit | 228 | not measured | not measured |
| hyperliquid | ETH | S_BCONV | sensitivity only | null (not measured) | holdout | 114 | not measured | not measured |
| kraken | BTC | BUS2x | 2x hurdle | 140.00 | fit | 0 | not measured | not measured |
| kraken | BTC | BUS2x | 2x hurdle | 140.00 | holdout | 106 | -142.1 | -6.06 |
| kraken | BTC | KT12x | 2x hurdle | 329.91 | fit | 0 | not measured | not measured |
| kraken | BTC | KT12x | 2x hurdle | 329.91 | holdout | 106 | -332.0 | -14.16 |
| kraken | BTC | S_BA14 | sensitivity only | 14.00 | fit | 0 | not measured | not measured |
| kraken | BTC | S_BA14 | sensitivity only | 14.00 | holdout | 106 | -16.1 | -0.68 |
| kraken | BTC | S_KT1_maker | sensitivity only | 84.96 | fit | 0 | not measured | not measured |
| kraken | BTC | S_KT1_maker | sensitivity only | 84.96 | holdout | 106 | -87.0 | -3.71 |
| kraken | BTC | S_KT1_mixed | sensitivity only | 124.96 | fit | 0 | not measured | not measured |
| kraken | BTC | S_KT1_mixed | sensitivity only | 124.96 | holdout | 106 | -127.0 | -5.42 |
| kraken | BTC | S_CBA_intro | sensitivity only | 181.52 | fit | 0 | not measured | not measured |
| kraken | BTC | S_CBA_intro | sensitivity only | 181.52 | holdout | 106 | -183.6 | -7.83 |
| kraken | BTC | S_BCONV | sensitivity only | null (not measured) | fit | 0 | not measured | not measured |
| kraken | BTC | S_BCONV | sensitivity only | null (not measured) | holdout | 106 | not measured | not measured |
| kraken | ETH | BUS2x | 2x hurdle | 140.00 | fit | 0 | not measured | not measured |
| kraken | ETH | BUS2x | 2x hurdle | 140.00 | holdout | 120 | -135.1 | -4.79 |
| kraken | ETH | KT12x | 2x hurdle | 325.19 | fit | 0 | not measured | not measured |
| kraken | ETH | KT12x | 2x hurdle | 325.19 | holdout | 120 | -320.3 | -11.35 |
| kraken | ETH | S_BA14 | sensitivity only | 14.00 | fit | 0 | not measured | not measured |
| kraken | ETH | S_BA14 | sensitivity only | 14.00 | holdout | 120 | -9.1 | -0.32 |
| kraken | ETH | S_KT1_maker | sensitivity only | 82.60 | fit | 0 | not measured | not measured |
| kraken | ETH | S_KT1_maker | sensitivity only | 82.60 | holdout | 120 | -77.7 | -2.75 |
| kraken | ETH | S_KT1_mixed | sensitivity only | 122.60 | fit | 0 | not measured | not measured |
| kraken | ETH | S_KT1_mixed | sensitivity only | 122.60 | holdout | 120 | -117.7 | -4.17 |
| kraken | ETH | S_CBA_intro | sensitivity only | 183.02 | fit | 0 | not measured | not measured |
| kraken | ETH | S_CBA_intro | sensitivity only | 183.02 | holdout | 120 | -178.1 | -6.31 |
| kraken | ETH | S_BCONV | sensitivity only | null (not measured) | fit | 0 | not measured | not measured |
| kraken | ETH | S_BCONV | sensitivity only | null (not measured) | holdout | 120 | not measured | not measured |

RohOnChain (a) bar (holdout net mean > 0, t > 3, n >= 100, placebo p < 0.05; Holm across 4 tests recorded in results.json):
| dataset | asset | side | tail | row | holdout n | net bps | net t | placebo p | bar incl. 2x hurdle |
|---|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | long | q=1% | BUS | 32 | -88.9 | -2.01 | 0.560 | FAIL |
| hyperliquid | BTC | long | q=1% | KT1 | 32 | -183.8 | -4.15 | 0.560 | FAIL |
| hyperliquid | BTC | short | q=1% | BUS | 6 | -74.2 | -1.14 | 0.570 | FAIL |
| hyperliquid | BTC | short | q=1% | KT1 | 6 | -169.1 | -2.60 | 0.570 | FAIL |
| hyperliquid | ETH | long | q=1% | BUS | 33 | -45.5 | -0.78 | 0.246 | FAIL |
| hyperliquid | ETH | long | q=1% | KT1 | 33 | -138.1 | -2.37 | 0.246 | FAIL |
| hyperliquid | ETH | short | q=1% | BUS | 7 | -90.6 | -0.92 | 0.641 | FAIL |
| hyperliquid | ETH | short | q=1% | KT1 | 7 | -183.2 | -1.86 | 0.641 | FAIL |
| kraken | BTC | long | q=5% | BUS | 26 | -114.9 | -2.31 | 0.772 | FAIL |
| kraken | BTC | long | q=5% | KT1 | 26 | -209.9 | -4.21 | 0.772 | FAIL |
| kraken | BTC | short | q=5% | BUS | 37 | -79.8 | -2.12 | 0.683 | FAIL |
| kraken | BTC | short | q=5% | KT1 | 37 | -174.7 | -4.64 | 0.683 | FAIL |
| kraken | ETH | long | q=1% | BUS | 13 | -119.6 | -1.34 | 0.668 | FAIL |
| kraken | ETH | long | q=1% | KT1 | 13 | -212.2 | -2.37 | 0.668 | FAIL |
| kraken | ETH | short | q=5% | BUS | 34 | -75.4 | -1.64 | 0.646 | FAIL |
| kraken | ETH | short | q=5% | KT1 | 34 | -168.0 | -3.65 | 0.646 | FAIL |

## Amendment 4 note
Info-only; no paper promotion. Kraken fit n=0 (2026 is the only post-warmup sample). Any retest uses post-2026-08 data with the floor and 2x hurdle. Spread logger: running since 22:10 MST; at 23:04 MST it had 11 snapshots through 23:01 MST — not an hourly profile; event-minute spreads not measured; those figures are not used for pass/fail and must not loosen the 70 bps floor.
