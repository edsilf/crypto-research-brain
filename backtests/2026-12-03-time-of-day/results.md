# Results (v1, spec-locked): time-of-day / weekday direction, BTC-USD and ETH-USD

Run 2026-12-04 05:55 UTC. Pre-registration: `test_plan.md` + `test_plan-amendment-20261203-2215.md` + `test_plan-amendment-20261203-2225.md` + `test_plan-amendment-20261203-2252.md` (Amendment 3: Overseer 2 fixes; gross-t headline already pre-registered) + `test_plan-amendment-20261203-2259.md` (Amendment 4: Overseer 1 and Overseer 3; hashes in `../PREREG-LOG.md`). Legacy v0 (70/30, 10+5 bps) = `results_v0_legacy.md`. **Entry verdict: REJECT (status rejected-for-money). No paper promotion. Overseer 1 and Overseer 3: nothing here is a usable edge. The FAIL against the bar stands.**

## Hypothesis and source
After costs, a pre-declared UTC hour, New York hour, the Vojtko 21-23 UTC rule or a weekday has a directional edge. Source: `raw/research/2026-12-03-timing-time-of-day-sessions.md`, locked spec `raw/research/2026-12-03-timing-backtest-specs.md` Test 1, Overseer 1/3 reviews of Batch 01.

## Data, venue and costs
- Prices: Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{BTC-USD,ETH-USD}/candles?granularity=3600`, 2019-01-01 to 2026-12-03 (69456 hourly bars per asset, missing 0). Deviation from spec: spec names Binance.US prices; no Binance data is used.
- **venue**: Coinbase hourly prices (proxy); fee rows BUS (Binance.US taker 0.02%/leg, official page verified 2026-12-03 22:58 MST) and KT1 (Kraken Pro T1 taker 0.80%/leg, official page verified 2026-12-03 22:58 MST). Coinbase Advanced Intro 0.50% maker / 0.90% taker is verified (snapshots `2026-12-03-2222MST-coinbase_fees.txt` sha256 10362695…3b91 and `2026-12-03-2258MST-coinbase-advanced-vip.html`); that rate is sensitivity only. Buy/Convert remains not measured.
- **cost_model** (`cost_model.json`, measured 2026-12-03T22:18:27.479971-07:00): 20 snapshots 5s apart of public L2 books (Kraken GET /0/public/Depth count=500; Coinbase Exchange GET /products/<p>/book?level=2 (top 50 levels/side)); spread = (best ask - best bid)/mid (full, bps); slippage per side = (VWAP of walking the book for the notional - best touch)/mid (bps); notional $1,000 and $10,000

**Pass/fail cost (COST AMENDMENT 2, `COST-RULE-2026-12-03-2220.md`)** = max(taker fee both legs + measured full spread + size-aware slippage, 0.70% RT); result must also pass at 2x. Sensitivity rows (never pass/fail): Binance.US Advanced 0.14% RT, Kraken T1 maker/mixed, Coinbase Advanced Intro 1.80% RT + spread; Binance.US Buy/Convert = null (not measured).

| asset | row | fee RT bps | measured spread + 2 x slippage (p90, $10k, Kraken book) | fee + measured | pass/fail RT bps (after 70 bps floor) | 2x hurdle RT bps |
|---|---|---|---|---|---|---|
| BTC-USD | BUS | 4.0 | 4.956 | 8.96 | 70.00 | 140.00 |
| BTC-USD | KT1 | 160.0 | 4.956 | 164.96 | 164.96 | 329.91 |
| ETH-USD | BUS | 4.0 | 2.596 | 6.60 | 70.00 | 140.00 |
| ETH-USD | KT1 | 160.0 | 2.596 | 162.60 | 162.60 | 325.19 |

Hourly spread profile: not measured. The spread logger (`_shared/spread_logger.py`) has been running since 2026-12-03 22:10 MST and at Amendment 4 record time (23:04 MST) had 11 snapshots through 23:01 MST — too short for an hourly profile, and no event-minute prints exist yet. Those incomplete off-peak figures are recorded in `results.json` under `spread_logger` as documentation only and are not used for pass/fail; none of them may loosen the 70 bps floor. Per spec the test is incomplete on spread, so it can end FAIL or BLOCKED, not PASS. A finished hourly-spread log is a prerequisite for any future time-of-day rerun even to be eligible.

## Method
Fixed-clock cells, no parameters: A 24 UTC hours (1h, open to next open), B Vojtko 21:00-23:00 UTC (2h, one round trip per day), C 24 NY hours (DST-aware), D 7 weekdays (exploratory), X weekday-conditioned Vojtko (exploratory). Fit = 2019-01-01..2025-12-31; holdout = 2026-01-01..2026-12-03; windows 2023-07-01..2025-12-31 (sign check) and 2026-09-01.. (post-publication). Net = gross - round-trip cost (bps). t = mean net / SE of trade returns (trades are non-overlapping). Adjusted p: Bonferroni and Benjamini-Hochberg (5%) across the 24 cells of family A and of family C, separately, on the holdout. Placebo: random entries, same count and hold, from holdout bars (2,000 draws), permutation p on the mean.

## Primary-cell rule (Amendment 3)
Amendment 1 selected a family-A primary by highest fit net t on the BUS row. Under the flat 70 bps cost floor that rule reduces to picking the least-negative net t among cells that all fail, and the ranking flipped: the placeholder-cost (~4.3 bps) run selected `A_utc21`; the floor selected `A_utc14`. That switch is a ranking artifact, not a new edge. This file reports all 56 pre-declared cells with equal status. The gate table / DSR / equity curve use the cell with the highest **fit gross t** (cost-independent), which is `A_utc21` for both assets — an illustration, not a promoted rule. The pre-declared Vojtko 21–23 UTC rule (family B) and the retired-rule cell `A_utc14` are reported beside it. S_BA14 (Binance.US Advanced 14 bps RT) net mean and t appear in the headline rows; they are sensitivity only and never decide pass/fail.

G1 (max gross t, within-day label shuffle) and the walk-forward yearly selector (argmax of gross t) already use the same gross-t criterion as the `A_utc21` headline. G2 is the cost gate on the selected path's chained net mean, not a net-t selector. `A_utc14` came from the retired net-t selector under the 70 bps floor.

ETH `A_utc21` primary metrics (copied into `results.json` from already-published figures; no new holdout evaluation): fit n=2557, gross +5.70 bps, BUS net −64.30 bps, t −36.79; holdout n=337, gross +2.86 bps, BUS net −67.14 bps, t −19.19, S_BA14 net −11.14 bps, t −3.19; KT1 holdout net −159.74 bps, t −45.65. Family-A win rate was not in the published cell table and is noted for the next rerun.

Any later retest that could produce a PASS must use a holdout that has not already been viewed. The 2026 window has been seen in legacy v0, in the placeholder-cost v1 run, in a real-cost intermediate (`results_run3_premove`, 22:28:12 MST, now under `_archive/2026-12-03-not-results/`), in the reported Amendment-2 run, and in the Amendment-3 rewrite. Placeholder and intermediate outputs were moved out of this folder in Amendment 4. Cell-level tables and the stored equity curve are exported under `exports/`; trade-level series were not already saved and were not recomputed (that would re-view the holdout) and are noted for the next rerun. No paper promotion.

## BTC-USD
Round-trip cost used: BUS 70.000 bps, KT1 164.956 bps.

### BTC-USD family A: UTC hour cells (1h), cost row BUS
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_utc00 | 2557 | -68.69 | -46.43 | 337 | 1.95 | -68.05 | -33.36 | -12.05 | -5.91 | 0.000 | no | -71.51 | 0.178 | FAIL |
| A_utc01 | 2557 | -70.42 | -50.56 | 337 | -4.01 | -74.01 | -24.74 | -18.01 | -6.02 | 0.000 | no | -70.78 | 0.904 | FAIL |
| A_utc02 | 2557 | -70.93 | -49.85 | 337 | -2.79 | -72.79 | -27.70 | -16.79 | -6.39 | 0.000 | no | -68.00 | 0.808 | FAIL |
| A_utc03 | 2557 | -71.45 | -63.76 | 337 | 0.66 | -69.34 | -27.86 | -13.34 | -5.36 | 0.000 | no | -69.15 | 0.318 | FAIL |
| A_utc04 | 2557 | -71.20 | -59.41 | 337 | 0.73 | -69.27 | -37.69 | -13.27 | -7.22 | 0.000 | no | -69.72 | 0.324 | FAIL |
| A_utc05 | 2557 | -69.26 | -67.76 | 337 | -3.17 | -73.17 | -31.47 | -17.17 | -7.39 | 0.000 | no | -69.27 | 0.852 | FAIL |
| A_utc06 | 2557 | -69.09 | -61.09 | 337 | -1.80 | -71.80 | -28.47 | -15.80 | -6.27 | 0.000 | no | -68.65 | 0.701 | FAIL |
| A_utc07 | 2557 | -69.30 | -60.78 | 337 | 0.38 | -69.62 | -36.57 | -13.62 | -7.15 | 0.000 | no | -71.21 | 0.366 | FAIL |
| A_utc08 | 2557 | -69.16 | -52.28 | 337 | 3.30 | -66.70 | -24.45 | -10.70 | -3.92 | 0.000 | no | -66.88 | 0.077 | FAIL |
| A_utc09 | 2557 | -69.68 | -60.03 | 337 | -0.40 | -70.40 | -27.46 | -14.40 | -5.62 | 0.000 | no | -68.64 | 0.495 | FAIL |
| A_utc10 | 2557 | -69.06 | -49.59 | 337 | -3.07 | -73.07 | -40.32 | -17.07 | -9.42 | 0.000 | no | -69.48 | 0.829 | FAIL |
| A_utc11 | 2557 | -69.06 | -61.30 | 337 | 2.81 | -67.19 | -33.31 | -11.19 | -5.55 | 0.000 | no | -68.89 | 0.116 | FAIL |
| A_utc12 | 2557 | -68.65 | -45.19 | 337 | -0.85 | -70.85 | -28.25 | -14.85 | -5.92 | 0.000 | no | -70.17 | 0.578 | FAIL |
| A_utc13 | 2557 | -67.47 | -46.63 | 337 | -3.39 | -73.39 | -19.66 | -17.39 | -4.66 | 0.000 | no | -71.06 | 0.856 | FAIL |
| A_utc14 | 2557 | -71.12 | -40.21 | 337 | -0.06 | -70.06 | -18.58 | -14.06 | -3.73 | 0.000 | no | -70.05 | 0.436 | FAIL |
| A_utc15 | 2557 | -67.62 | -43.09 | 337 | 3.11 | -66.89 | -16.03 | -10.89 | -2.61 | 0.000 | no | -70.84 | 0.086 | FAIL |
| A_utc16 | 2557 | -69.92 | -46.16 | 337 | -2.38 | -72.38 | -28.43 | -16.38 | -6.43 | 0.000 | no | -71.09 | 0.772 | FAIL |
| A_utc17 | 2557 | -69.22 | -51.70 | 337 | -3.07 | -73.07 | -27.12 | -17.07 | -6.34 | 0.000 | no | -66.20 | 0.838 | FAIL |
| A_utc18 | 2557 | -69.28 | -51.56 | 337 | -4.64 | -74.64 | -30.12 | -18.64 | -7.52 | 0.000 | no | -68.66 | 0.952 | FAIL |
| A_utc19 | 2557 | -69.82 | -52.32 | 337 | 3.54 | -66.46 | -29.43 | -10.46 | -4.63 | 0.000 | no | -72.35 | 0.059 | FAIL |
| A_utc20 | 2557 | -68.24 | -46.61 | 337 | 3.16 | -66.84 | -28.12 | -10.84 | -4.56 | 0.000 | no | -69.35 | 0.073 | FAIL |
| A_utc21 | 2557 | -64.85 | -45.77 | 337 | 0.88 | -69.12 | -31.19 | -13.12 | -5.92 | 0.000 | no | -66.76 | 0.310 | FAIL |
| A_utc22 | 2557 | -65.97 | -51.07 | 337 | -2.04 | -72.04 | -29.27 | -16.04 | -6.52 | 0.000 | no | -64.40 | 0.725 | FAIL |
| A_utc23 | 2557 | -72.50 | -50.61 | 336 | -0.61 | -70.61 | -33.32 | -14.61 | -6.89 | 0.000 | no | -72.38 | 0.519 | FAIL |

### BTC-USD family A: UTC hour cells (1h), cost row KT1
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_utc00 | 2557 | -163.65 | -110.61 | 337 | 1.95 | -163.01 | -79.92 | -12.05 | -5.91 | 0.000 | no | -166.46 | 0.178 | FAIL |
| A_utc01 | 2557 | -165.38 | -118.72 | 337 | -4.01 | -168.96 | -56.48 | -18.01 | -6.02 | 0.000 | no | -165.74 | 0.904 | FAIL |
| A_utc02 | 2557 | -165.89 | -116.60 | 337 | -2.79 | -167.75 | -63.82 | -16.79 | -6.39 | 0.000 | no | -162.95 | 0.808 | FAIL |
| A_utc03 | 2557 | -166.40 | -148.51 | 337 | 0.66 | -164.30 | -66.02 | -13.34 | -5.36 | 0.000 | no | -164.10 | 0.318 | FAIL |
| A_utc04 | 2557 | -166.16 | -138.63 | 337 | 0.73 | -164.23 | -89.35 | -13.27 | -7.22 | 0.000 | no | -164.68 | 0.324 | FAIL |
| A_utc05 | 2557 | -164.21 | -160.66 | 337 | -3.17 | -168.13 | -72.31 | -17.17 | -7.39 | 0.000 | no | -164.22 | 0.852 | FAIL |
| A_utc06 | 2557 | -164.05 | -145.06 | 337 | -1.80 | -166.76 | -66.13 | -15.80 | -6.27 | 0.000 | no | -163.61 | 0.701 | FAIL |
| A_utc07 | 2557 | -164.26 | -144.06 | 337 | 0.38 | -164.58 | -86.45 | -13.62 | -7.15 | 0.000 | no | -166.16 | 0.366 | FAIL |
| A_utc08 | 2557 | -164.11 | -124.07 | 337 | 3.30 | -161.66 | -59.25 | -10.70 | -3.92 | 0.000 | no | -161.83 | 0.077 | FAIL |
| A_utc09 | 2557 | -164.64 | -141.83 | 337 | -0.40 | -165.36 | -64.49 | -14.40 | -5.62 | 0.000 | no | -163.59 | 0.495 | FAIL |
| A_utc10 | 2557 | -164.02 | -117.78 | 337 | -3.07 | -168.02 | -92.72 | -17.07 | -9.42 | 0.000 | no | -164.44 | 0.829 | FAIL |
| A_utc11 | 2557 | -164.02 | -145.58 | 337 | 2.81 | -162.14 | -80.38 | -11.19 | -5.55 | 0.000 | no | -163.84 | 0.116 | FAIL |
| A_utc12 | 2557 | -163.60 | -107.70 | 337 | -0.85 | -165.81 | -66.12 | -14.85 | -5.92 | 0.000 | no | -165.13 | 0.578 | FAIL |
| A_utc13 | 2557 | -162.42 | -112.26 | 337 | -3.39 | -168.34 | -45.11 | -17.39 | -4.66 | 0.000 | no | -166.02 | 0.856 | FAIL |
| A_utc14 | 2557 | -166.08 | -93.89 | 337 | -0.06 | -165.01 | -43.77 | -14.06 | -3.73 | 0.000 | no | -165.01 | 0.436 | FAIL |
| A_utc15 | 2557 | -162.58 | -103.60 | 337 | 3.11 | -161.84 | -38.79 | -10.89 | -2.61 | 0.000 | no | -165.80 | 0.086 | FAIL |
| A_utc16 | 2557 | -164.87 | -108.86 | 337 | -2.38 | -167.34 | -65.72 | -16.38 | -6.43 | 0.000 | no | -166.04 | 0.772 | FAIL |
| A_utc17 | 2557 | -164.18 | -122.62 | 337 | -3.07 | -168.02 | -62.37 | -17.07 | -6.34 | 0.000 | no | -161.16 | 0.838 | FAIL |
| A_utc18 | 2557 | -164.23 | -122.24 | 337 | -4.64 | -169.60 | -68.43 | -18.64 | -7.52 | 0.000 | no | -163.62 | 0.952 | FAIL |
| A_utc19 | 2557 | -164.77 | -123.49 | 337 | 3.54 | -161.42 | -71.48 | -10.46 | -4.63 | 0.000 | no | -167.31 | 0.059 | FAIL |
| A_utc20 | 2557 | -163.20 | -111.47 | 337 | 3.16 | -161.79 | -68.07 | -10.84 | -4.56 | 0.000 | no | -164.31 | 0.073 | FAIL |
| A_utc21 | 2557 | -159.81 | -112.79 | 337 | 0.88 | -164.08 | -74.05 | -13.12 | -5.92 | 0.000 | no | -161.71 | 0.310 | FAIL |
| A_utc22 | 2557 | -160.93 | -124.58 | 337 | -2.04 | -167.00 | -67.84 | -16.04 | -6.52 | 0.000 | no | -159.35 | 0.725 | FAIL |
| A_utc23 | 2557 | -167.45 | -116.91 | 336 | -0.61 | -165.57 | -78.13 | -14.61 | -6.89 | 0.000 | no | -167.34 | 0.519 | FAIL |

### BTC-USD family C: New York hour cells (1h), cost row BUS
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | winter gross bps | summer gross bps | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C_ny00 | 2557 | -71.03 | -58.23 | 337 | -0.78 | -70.78 | -32.78 | -14.78 | -6.84 | 0.000 | no | -69.62 | 0.555 | -2.6 | -1.5 | FAIL |
| C_ny01 | 2564 | -68.25 | -65.76 | 338 | -1.34 | -71.34 | -26.16 | -15.34 | -5.62 | 0.000 | no | -68.86 | 0.625 | 0.5 | 2.3 | FAIL |
| C_ny02 | 2550 | -69.68 | -62.36 | 336 | -0.89 | -70.89 | -39.74 | -14.89 | -8.35 | 0.000 | no | -70.42 | 0.571 | 1.4 | -1.5 | FAIL |
| C_ny03 | 2557 | -68.60 | -52.85 | 337 | 1.26 | -68.74 | -31.33 | -12.74 | -5.81 | 0.000 | no | -69.40 | 0.259 | 1.5 | 0.3 | FAIL |
| C_ny04 | 2557 | -70.71 | -59.96 | 337 | 2.54 | -67.46 | -22.30 | -11.46 | -3.79 | 0.000 | no | -67.13 | 0.120 | -1.2 | -1.0 | FAIL |
| C_ny05 | 2557 | -67.63 | -57.54 | 337 | -1.79 | -71.79 | -38.39 | -15.79 | -8.44 | 0.000 | no | -68.18 | 0.697 | 1.6 | 0.6 | FAIL |
| C_ny06 | 2557 | -69.70 | -50.08 | 337 | -1.38 | -71.38 | -37.35 | -15.38 | -8.05 | 0.000 | no | -70.12 | 0.635 | 0.3 | -2.5 | FAIL |
| C_ny07 | 2557 | -68.11 | -56.10 | 337 | 1.87 | -68.13 | -32.40 | -12.13 | -5.77 | 0.000 | no | -69.88 | 0.191 | 3.8 | 1.9 | FAIL |
| C_ny08 | 2557 | -68.24 | -43.63 | 337 | -0.15 | -70.15 | -22.84 | -14.15 | -4.61 | 0.000 | no | -68.78 | 0.453 | 3.9 | -2.1 | FAIL |
| C_ny09 | 2557 | -69.61 | -46.11 | 337 | -6.94 | -76.94 | -19.80 | -20.94 | -5.39 | 0.000 | no | -71.22 | 0.994 | -0.1 | -0.7 | FAIL |
| C_ny10 | 2557 | -70.99 | -39.94 | 337 | 5.33 | -64.67 | -15.63 | -8.67 | -2.09 | 0.000 | no | -71.17 | 0.013 | 3.0 | 0.5 | FAIL |
| C_ny11 | 2557 | -66.86 | -44.76 | 337 | -1.44 | -71.44 | -20.49 | -15.44 | -4.43 | 0.000 | no | -71.02 | 0.632 | -1.3 | 5.6 | FAIL |
| C_ny12 | 2557 | -69.97 | -46.83 | 337 | -3.10 | -73.10 | -28.15 | -17.10 | -6.59 | 0.000 | no | -68.56 | 0.847 | -0.3 | -1.4 | FAIL |
| C_ny13 | 2557 | -69.58 | -54.22 | 337 | -0.59 | -70.59 | -27.88 | -14.59 | -5.76 | 0.000 | no | -66.98 | 0.501 | 3.2 | 2.3 | FAIL |
| C_ny14 | 2557 | -69.52 | -51.88 | 337 | -3.60 | -73.60 | -32.19 | -17.60 | -7.70 | 0.000 | no | -70.08 | 0.896 | 2.1 | 0.9 | FAIL |
| C_ny15 | 2557 | -68.59 | -48.03 | 337 | 3.02 | -66.98 | -29.19 | -10.98 | -4.78 | 0.000 | no | -72.65 | 0.088 | 3.7 | -3.0 | FAIL |
| C_ny16 | 2557 | -69.93 | -49.50 | 337 | 3.75 | -66.25 | -28.82 | -10.25 | -4.46 | 0.000 | no | -68.05 | 0.055 | -1.2 | 2.9 | FAIL |
| C_ny17 | 2557 | -62.24 | -46.36 | 337 | 1.13 | -68.87 | -32.64 | -12.87 | -6.10 | 0.000 | no | -65.54 | 0.275 | 5.2 | 5.5 | FAIL |
| C_ny18 | 2557 | -67.72 | -52.53 | 336 | -3.04 | -73.04 | -29.59 | -17.04 | -6.90 | 0.000 | no | -66.96 | 0.843 | 0.9 | 3.7 | FAIL |
| C_ny19 | 2557 | -72.71 | -48.04 | 337 | 0.44 | -69.56 | -34.15 | -13.56 | -6.66 | 0.000 | no | -73.09 | 0.359 | 0.2 | -0.1 | FAIL |
| C_ny20 | 2557 | -69.87 | -48.85 | 337 | 0.50 | -69.50 | -25.97 | -13.50 | -5.05 | 0.000 | no | -70.29 | 0.340 | -2.4 | 0.0 | FAIL |
| C_ny21 | 2557 | -70.45 | -52.52 | 337 | -5.54 | -75.54 | -26.85 | -19.54 | -6.94 | 0.000 | no | -69.07 | 0.976 | -2.2 | -1.2 | FAIL |
| C_ny22 | 2557 | -70.32 | -48.88 | 337 | -1.13 | -71.13 | -28.29 | -15.13 | -6.02 | 0.000 | no | -68.49 | 0.598 | 0.1 | -2.2 | FAIL |
| C_ny23 | 2557 | -71.68 | -67.56 | 337 | 0.11 | -69.89 | -32.95 | -13.89 | -6.55 | 0.000 | no | -69.93 | 0.417 | -1.3 | -4.3 | FAIL |

### BTC-USD family C: New York hour cells (1h), cost row KT1
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | winter gross bps | summer gross bps | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C_ny00 | 2557 | -165.99 | -136.06 | 337 | -0.78 | -165.73 | -76.76 | -14.78 | -6.84 | 0.000 | no | -164.57 | 0.555 | -2.6 | -1.5 | FAIL |
| C_ny01 | 2564 | -163.20 | -157.25 | 338 | -1.34 | -166.29 | -60.97 | -15.34 | -5.62 | 0.000 | no | -163.82 | 0.625 | 0.5 | 2.3 | FAIL |
| C_ny02 | 2550 | -164.64 | -147.33 | 336 | -0.89 | -165.85 | -92.97 | -14.89 | -8.35 | 0.000 | no | -165.38 | 0.571 | 1.4 | -1.5 | FAIL |
| C_ny03 | 2557 | -163.55 | -126.01 | 337 | 1.26 | -163.70 | -74.61 | -12.74 | -5.81 | 0.000 | no | -164.36 | 0.259 | 1.5 | 0.3 | FAIL |
| C_ny04 | 2557 | -165.67 | -140.47 | 337 | 2.54 | -162.42 | -53.68 | -11.46 | -3.79 | 0.000 | no | -162.08 | 0.120 | -1.2 | -1.0 | FAIL |
| C_ny05 | 2557 | -162.59 | -138.32 | 337 | -1.79 | -166.74 | -89.18 | -15.79 | -8.44 | 0.000 | no | -163.14 | 0.697 | 1.6 | 0.6 | FAIL |
| C_ny06 | 2557 | -164.65 | -118.32 | 337 | -1.38 | -166.34 | -87.03 | -15.38 | -8.05 | 0.000 | no | -165.08 | 0.635 | 0.3 | -2.5 | FAIL |
| C_ny07 | 2557 | -163.07 | -134.31 | 337 | 1.87 | -163.09 | -77.55 | -12.13 | -5.77 | 0.000 | no | -164.83 | 0.191 | 3.8 | 1.9 | FAIL |
| C_ny08 | 2557 | -163.19 | -104.36 | 337 | -0.15 | -165.11 | -53.76 | -14.15 | -4.61 | 0.000 | no | -163.74 | 0.453 | 3.9 | -2.1 | FAIL |
| C_ny09 | 2557 | -164.56 | -109.00 | 337 | -6.94 | -171.89 | -44.24 | -20.94 | -5.39 | 0.000 | no | -166.17 | 0.994 | -0.1 | -0.7 | FAIL |
| C_ny10 | 2557 | -165.95 | -93.37 | 337 | 5.33 | -159.63 | -38.57 | -8.67 | -2.09 | 0.000 | no | -166.13 | 0.013 | 3.0 | 0.5 | FAIL |
| C_ny11 | 2557 | -161.81 | -108.33 | 337 | -1.44 | -166.40 | -47.72 | -15.44 | -4.43 | 0.000 | no | -165.97 | 0.632 | -1.3 | 5.6 | FAIL |
| C_ny12 | 2557 | -164.93 | -110.39 | 337 | -3.10 | -168.06 | -64.72 | -17.10 | -6.59 | 0.000 | no | -163.51 | 0.847 | -0.3 | -1.4 | FAIL |
| C_ny13 | 2557 | -164.53 | -128.21 | 337 | -0.59 | -165.54 | -65.37 | -14.59 | -5.76 | 0.000 | no | -161.94 | 0.501 | 3.2 | 2.3 | FAIL |
| C_ny14 | 2557 | -164.48 | -122.73 | 337 | -3.60 | -168.55 | -73.73 | -17.60 | -7.70 | 0.000 | no | -165.04 | 0.896 | 2.1 | 0.9 | FAIL |
| C_ny15 | 2557 | -163.54 | -114.54 | 337 | 3.02 | -161.93 | -70.58 | -10.98 | -4.78 | 0.000 | no | -167.61 | 0.088 | 3.7 | -3.0 | FAIL |
| C_ny16 | 2557 | -164.88 | -116.72 | 337 | 3.75 | -161.20 | -70.12 | -10.25 | -4.46 | 0.000 | no | -163.00 | 0.055 | -1.2 | 2.9 | FAIL |
| C_ny17 | 2557 | -157.19 | -117.10 | 337 | 1.13 | -163.83 | -77.63 | -12.87 | -6.10 | 0.000 | no | -160.50 | 0.275 | 5.2 | 5.5 | FAIL |
| C_ny18 | 2557 | -162.67 | -126.18 | 336 | -3.04 | -167.99 | -68.06 | -17.04 | -6.90 | 0.000 | no | -161.92 | 0.843 | 0.9 | 3.7 | FAIL |
| C_ny19 | 2557 | -167.66 | -110.79 | 337 | 0.44 | -164.51 | -80.77 | -13.56 | -6.66 | 0.000 | no | -168.04 | 0.359 | 0.2 | -0.1 | FAIL |
| C_ny20 | 2557 | -164.82 | -115.23 | 337 | 0.50 | -164.46 | -61.44 | -13.50 | -5.05 | 0.000 | no | -165.25 | 0.340 | -2.4 | 0.0 | FAIL |
| C_ny21 | 2557 | -165.40 | -123.31 | 337 | -5.54 | -170.50 | -60.59 | -19.54 | -6.94 | 0.000 | no | -164.02 | 0.976 | -2.2 | -1.2 | FAIL |
| C_ny22 | 2557 | -165.27 | -114.89 | 337 | -1.13 | -166.09 | -66.06 | -15.13 | -6.02 | 0.000 | no | -163.44 | 0.598 | 0.1 | -2.2 | FAIL |
| C_ny23 | 2557 | -166.63 | -157.07 | 337 | 0.11 | -164.85 | -77.71 | -13.89 | -6.55 | 0.000 | no | -164.88 | 0.417 | -1.3 | -4.3 | FAIL |

### BTC-USD rule B (Vojtko) and exploratory D/X cells (hit rate, drawdown, Calmar, annualized bps supplement)
| cell | row | status | fit n | fit net bps | fit t | holdout n | hit rate | gross bps/trade | net bps/trade | net t | total return | max DD | Sharpe | Calmar | annualized net bps (supplement) | 2026-09+ n | 2026-09+ net bps | placebo p | pass line (B: Bonferroni over 25) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B_vojtko_21-23 | BUS | pre-declared | 2557 | -60.89 | -34.40 | 337 | 7.7% | -1.16 | -71.16 | -21.80 | -91.0% | -91.2% | -22.71 | -1.02 | -25992 | 94 | -76.44 | 0.527 | FAIL |
| B_vojtko_21-23 | KT1 | pre-declared | 2557 | -155.85 | -88.05 | 337 | 2.1% | -1.16 | -166.12 | -50.88 | -99.6% | -99.6% | -52.96 | -1.00 | -60675 | 94 | -171.40 | 0.527 | FAIL |
| D_wdMon | BUS | exploratory | 365 | -26.50 | -1.30 | 48 | 41.7% | 52.27 | -17.73 | -0.55 | -9.2% | -21.4% | -0.58 | -0.47 | -922 | 13 | -73.18 | 0.028 | exploratory, cannot pass |
| D_wdMon | KT1 | exploratory | 365 | -121.45 | -5.97 | 48 | 25.0% | 52.27 | -112.68 | -3.51 | -42.6% | -43.2% | -3.34 | -1.05 | -5862 | 13 | -168.14 | 0.028 | exploratory, cannot pass |
| D_wdTue | BUS | exploratory | 366 | -61.84 | -3.70 | 48 | 27.1% | -39.25 | -109.25 | -3.53 | -41.6% | -43.3% | -3.35 | -1.02 | -5684 | 14 | -108.73 | 0.792 | exploratory, cannot pass |
| D_wdTue | KT1 | exploratory | 366 | -156.80 | -9.37 | 48 | 14.6% | -39.25 | -204.21 | -6.59 | -63.3% | -63.7% | -5.18 | -1.04 | -10624 | 14 | -203.69 | 0.792 | exploratory, cannot pass |
| D_wdWed | BUS | exploratory | 366 | -17.12 | -0.92 | 48 | 31.2% | -3.12 | -73.12 | -2.10 | -30.6% | -30.6% | -2.13 | -1.07 | -3804 | 14 | -93.20 | 0.406 | exploratory, cannot pass |
| D_wdWed | KT1 | exploratory | 366 | -112.07 | -6.04 | 48 | 12.5% | -3.12 | -168.07 | -4.83 | -56.3% | -56.3% | -4.25 | -1.05 | -8744 | 14 | -188.16 | 0.406 | exploratory, cannot pass |
| D_wdThu | BUS | exploratory | 365 | -94.36 | -4.57 | 48 | 27.1% | -73.14 | -143.14 | -3.31 | -51.1% | -51.4% | -3.18 | -1.05 | -7447 | 13 | -181.71 | 0.971 | exploratory, cannot pass |
| D_wdThu | KT1 | exploratory | 365 | -189.32 | -9.17 | 48 | 10.4% | -73.14 | -238.10 | -5.51 | -69.3% | -69.3% | -4.65 | -1.04 | -12387 | 13 | -276.67 | 0.971 | exploratory, cannot pass |
| D_wdFri | BUS | exploratory | 365 | -43.50 | -2.44 | 48 | 33.3% | 6.67 | -63.33 | -1.46 | -27.8% | -35.8% | -1.51 | -0.83 | -3295 | 13 | -127.17 | 0.280 | exploratory, cannot pass |
| D_wdFri | KT1 | exploratory | 365 | -138.45 | -7.77 | 48 | 16.7% | 6.67 | -158.29 | -3.65 | -54.5% | -56.4% | -3.44 | -1.02 | -8235 | 13 | -222.12 | 0.280 | exploratory, cannot pass |
| D_wdSat | BUS | exploratory | 365 | -57.33 | -5.39 | 48 | 18.8% | -15.39 | -85.39 | -3.74 | -34.1% | -34.2% | -3.51 | -1.07 | -4442 | 13 | -94.16 | 0.540 | exploratory, cannot pass |
| D_wdSat | KT1 | exploratory | 365 | -152.28 | -14.33 | 48 | 4.2% | -15.39 | -180.34 | -7.89 | -58.5% | -58.5% | -5.68 | -1.05 | -9382 | 13 | -189.11 | 0.540 | exploratory, cannot pass |
| D_wdSun | BUS | exploratory | 365 | -63.79 | -4.48 | 48 | 39.6% | 8.63 | -61.37 | -2.76 | -26.0% | -28.1% | -2.72 | -0.99 | -3193 | 13 | -13.80 | 0.273 | exploratory, cannot pass |
| D_wdSun | KT1 | exploratory | 365 | -158.75 | -11.16 | 48 | 16.7% | 8.63 | -156.32 | -7.02 | -53.3% | -53.3% | -5.36 | -1.05 | -8133 | 13 | -108.76 | 0.273 | exploratory, cannot pass |
| X_vojtko_Thu | BUS | exploratory | 365 | -62.57 | -12.57 | 49 | 4.1% | 5.28 | -64.72 | -9.51 | -27.3% | -28.2% | -6.14 | -1.04 | -3437 | 14 | -63.11 | 0.248 | exploratory, cannot pass |
| X_vojtko_Thu | KT1 | exploratory | 365 | -157.52 | -31.64 | 49 | 2.0% | 5.28 | -159.68 | -23.47 | -54.6% | -54.3% | -7.42 | -1.06 | -8480 | 14 | -158.07 | 0.248 | exploratory, cannot pass |
| X_vojtko_Fri | BUS | exploratory | 365 | -61.24 | -13.17 | 48 | 8.3% | 11.41 | -58.59 | -8.04 | -24.6% | -24.6% | -5.73 | -1.07 | -3048 | 13 | -71.57 | 0.112 | exploratory, cannot pass |
| X_vojtko_Fri | KT1 | exploratory | 365 | -156.20 | -33.59 | 48 | 2.1% | 11.41 | -153.54 | -21.08 | -52.4% | -52.4% | -7.35 | -1.05 | -7988 | 13 | -166.53 | 0.112 | exploratory, cannot pass |
| X_vojtko_Sat | BUS | exploratory | 365 | -63.40 | -14.04 | 48 | 0.0% | -6.21 | -76.21 | -14.06 | -30.8% | -30.8% | -6.89 | -1.07 | -3965 | 13 | -82.68 | 0.713 | exploratory, cannot pass |
| X_vojtko_Sat | KT1 | exploratory | 365 | -158.35 | -35.08 | 48 | 0.0% | -6.21 | -171.17 | -31.59 | -56.4% | -56.4% | -7.58 | -1.05 | -8905 | 13 | -177.64 | 0.713 | exploratory, cannot pass |
| X_vojtko_Sun | BUS | exploratory | 365 | -61.30 | -12.27 | 48 | 20.8% | 10.38 | -59.62 | -5.07 | -25.1% | -25.1% | -4.40 | -1.07 | -3102 | 13 | -85.35 | 0.102 | exploratory, cannot pass |
| X_vojtko_Sun | KT1 | exploratory | 365 | -156.26 | -31.29 | 48 | 4.2% | 10.38 | -154.58 | -13.16 | -52.7% | -52.7% | -6.79 | -1.05 | -8042 | 13 | -180.31 | 0.102 | exploratory, cannot pass |

### BTC-USD gates for the headline illustration `A_utc21` (highest fit gross t in family A; not a selected winner). Retired net-t primary under the 70 bps floor was `A_utc14`
| gate | BUS | KT1 | detail |
|---|---|---|---|
| G1 in-sample permutation (max gross t, within-day label shuffle, 2,000; cost-independent, cost enters via G2 and G4) | True | True | observed max t 3.63, p 0.0185 |
| G2 walk-forward chained net mean > 0 (2021-2026, yearly re-selection) | False | False | 2163 trades, gross 3.13 bps/trade; net BUS -66.87, KT1 -161.83 |
| G3 walk-forward permutation (500; chained gross mean, cost-independent) | True | True | p 0.0120 |
| G4 holdout bar (n>=100, t>3, net>0, placebo p<0.05, Bonferroni<0.05, same sign 2023-07..2025) | False | False | holdout n 337, net t BUS -31.19, KT1 -74.05, Bonferroni p BUS 0.000, placebo p 0.310 |
| G5 2x hurdle (G4 bar at 2 x pass/fail cost) | False | False | 2x cost: BUS 140.0 bps, KT1 329.9 bps |

Hurdle and sensitivity rows for `A_utc21` (re-costed from the gross mean and SD; sensitivity rows never decide pass/fail):
| row | kind | RT bps | segment | n | net bps/trade | net t |
|---|---|---|---|---|---|---|
| BUS2x | 2x hurdle (pass/fail companion) | 140.00 | fit | 2557 | -134.85 | -95.17 |
| BUS2x | 2x hurdle (pass/fail companion) | 140.00 | holdout | 337 | -139.12 | -62.78 |
| KT12x | 2x hurdle (pass/fail companion) | 329.91 | fit | 2557 | -324.77 | -229.20 |
| KT12x | 2x hurdle (pass/fail companion) | 329.91 | holdout | 337 | -329.03 | -148.49 |
| S_BA14 | sensitivity only | 14.00 | fit | 2557 | -8.85 | -6.25 |
| S_BA14 | sensitivity only | 14.00 | holdout | 337 | -13.12 | -5.92 |
| S_KT1_maker | sensitivity only | 84.96 | fit | 2557 | -79.81 | -56.33 |
| S_KT1_maker | sensitivity only | 84.96 | holdout | 337 | -84.08 | -37.94 |
| S_KT1_mixed | sensitivity only | 124.96 | fit | 2557 | -119.81 | -84.56 |
| S_KT1_mixed | sensitivity only | 124.96 | holdout | 337 | -124.08 | -55.99 |
| S_CBA_intro | sensitivity only | 181.52 | fit | 2557 | -176.37 | -124.47 |
| S_CBA_intro | sensitivity only | 181.52 | holdout | 337 | -180.63 | -81.52 |
| S_BCONV | sensitivity only | null (not measured) | fit | 2557 | not measured | not measured |
| S_BCONV | sensitivity only | null (not measured) | holdout | 337 | not measured | not measured |

Headline comparison (S_BA14 = Binance.US Advanced 14 bps RT, sensitivity only, never pass/fail):
| cell | role | holdout n | holdout gross bps | fit gross bps | holdout BUS net bps | holdout BUS t | holdout S_BA14 net bps | holdout S_BA14 t | fit S_BA14 net bps | fit S_BA14 t | holdout KT1 net bps | holdout KT1 t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_utc21 | headline illustration (highest fit gross t) | 337 | 0.88 | 5.15 | -69.12 | -31.19 | -13.12 | -5.92 | -8.85 | -6.25 | -164.08 | -74.05 |
| A_utc14 | retired net-t primary under the 70 bps floor | 337 | -0.06 | -1.12 | -70.06 | -18.58 | -14.06 | -3.73 | -15.12 | -8.55 | -165.01 | -43.77 |
| B_vojtko_21-23 | pre-declared Vojtko 21-23 UTC | 337 | -1.16 | 9.11 | -71.16 | -21.80 | -15.16 | -4.64 | -4.89 | -2.76 | -166.12 | -50.88 |

DSR / PBO (n_trials = 264: spec family 60 variants + legacy v0 examined statistics): BUS row DSR 0.0000, PBO 0.000; KT1 row DSR 0.0000, PBO 0.000. DSR uses the 2026 holdout daily net returns of the primary candidate; PBO uses CSCV (16 blocks, 12,870 splits) over the 2019-2026 daily net-return matrix of the 60 spec-family variants.

### BTC-USD activity calendar (side output, no pass/fail)
| sample | bars | peak volume hour (NY) | peak volume hour (UTC) | peak/trough volume |
|---|---|---|---|---|
| all | 69456 | 10:00 ET | 14:00 UTC | 2.81 |
| winter(Dec-Feb) | 16656 | 10:00 ET | 15:00 UTC | 2.84 |
| summer(Jun-Aug) | 17664 | 10:00 ET | 14:00 UTC | 2.58 |
| pre 2024-01-11 | 44064 | 10:00 ET | 14:00 UTC | 2.44 |
| post 2024-01-11 | 25392 | 10:00 ET | 14:00 UTC | 4.19 |
Winter vs summer volume-profile alignment: NY-hour aligned correlation 0.973 (sum sq diff 0.000352) vs UTC-aligned 0.900 (0.001036); weekend/weekday volume 0.504.

Weekend -> Monday NY-session volatility (OLS on logs, Newey-West t): all: slope 0.528, t 10.50, n 413; pre 2024: slope 0.597, t 9.53, n 260; post 2024: slope 0.571, t 5.66, n 153.

### BTC-USD verdict
BUS: **REJECT** (status rejected-for-money; bar FAIL); KT1: **REJECT** (status rejected-for-money; bar FAIL). Cells passing the pre-declared pass line: BUS 0 of 48, KT1 0 of 48. Overseer 2 confirmed the numbers.

## ETH-USD
Round-trip cost used: BUS 70.000 bps, KT1 162.596 bps.

### ETH-USD family A: UTC hour cells (1h), cost row BUS
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_utc00 | 2557 | -67.30 | -33.52 | 337 | 2.67 | -67.33 | -25.71 | -11.33 | -4.33 | 0.000 | no | -71.55 | 0.177 | FAIL |
| A_utc01 | 2557 | -71.47 | -39.39 | 337 | -3.80 | -73.80 | -20.47 | -17.80 | -4.94 | 0.000 | no | -72.12 | 0.823 | FAIL |
| A_utc02 | 2557 | -72.18 | -44.77 | 337 | -4.28 | -74.28 | -23.36 | -18.28 | -5.75 | 0.000 | no | -67.61 | 0.872 | FAIL |
| A_utc03 | 2557 | -71.23 | -46.80 | 337 | 1.32 | -68.68 | -22.66 | -12.68 | -4.18 | 0.000 | no | -66.65 | 0.310 | FAIL |
| A_utc04 | 2557 | -69.95 | -48.43 | 337 | 0.18 | -69.82 | -30.32 | -13.82 | -6.00 | 0.000 | no | -67.98 | 0.398 | FAIL |
| A_utc05 | 2557 | -68.60 | -51.20 | 337 | -3.35 | -73.35 | -23.34 | -17.35 | -5.52 | 0.000 | no | -68.79 | 0.797 | FAIL |
| A_utc06 | 2557 | -69.45 | -48.30 | 337 | -3.13 | -73.13 | -23.27 | -17.13 | -5.45 | 0.000 | no | -69.61 | 0.775 | FAIL |
| A_utc07 | 2557 | -68.81 | -46.51 | 337 | -0.30 | -70.30 | -32.36 | -14.30 | -6.58 | 0.000 | no | -70.06 | 0.479 | FAIL |
| A_utc08 | 2557 | -70.02 | -42.17 | 337 | 2.07 | -67.93 | -22.24 | -11.93 | -3.91 | 0.000 | no | -66.62 | 0.228 | FAIL |
| A_utc09 | 2557 | -70.46 | -47.02 | 337 | -0.23 | -70.23 | -25.70 | -14.23 | -5.21 | 0.000 | no | -67.71 | 0.469 | FAIL |
| A_utc10 | 2557 | -68.70 | -40.67 | 337 | -4.14 | -74.14 | -30.23 | -18.14 | -7.40 | 0.000 | no | -70.87 | 0.855 | FAIL |
| A_utc11 | 2557 | -69.58 | -47.61 | 337 | 5.04 | -64.96 | -24.18 | -8.96 | -3.33 | 0.000 | no | -68.91 | 0.038 | FAIL |
| A_utc12 | 2557 | -68.33 | -36.80 | 337 | -1.06 | -71.06 | -22.65 | -15.06 | -4.80 | 0.000 | no | -70.55 | 0.556 | FAIL |
| A_utc13 | 2557 | -67.64 | -36.70 | 337 | -2.33 | -72.33 | -15.37 | -16.33 | -3.47 | 0.000 | no | -74.90 | 0.699 | FAIL |
| A_utc14 | 2557 | -72.40 | -33.23 | 337 | -3.25 | -73.25 | -15.73 | -17.25 | -3.70 | 0.000 | no | -71.84 | 0.788 | FAIL |
| A_utc15 | 2557 | -66.44 | -33.62 | 337 | 0.72 | -69.28 | -12.76 | -13.28 | -2.45 | 0.000 | no | -72.91 | 0.345 | FAIL |
| A_utc16 | 2557 | -68.20 | -34.04 | 337 | -0.85 | -70.85 | -20.63 | -14.85 | -4.32 | 0.000 | no | -71.23 | 0.523 | FAIL |
| A_utc17 | 2557 | -69.59 | -40.00 | 337 | -0.30 | -70.30 | -20.31 | -14.30 | -4.13 | 0.000 | no | -66.92 | 0.477 | FAIL |
| A_utc18 | 2557 | -70.83 | -40.74 | 337 | -3.65 | -73.65 | -22.87 | -17.65 | -5.48 | 0.000 | no | -72.32 | 0.809 | FAIL |
| A_utc19 | 2557 | -69.26 | -41.66 | 337 | 7.50 | -62.50 | -19.73 | -6.50 | -2.05 | 0.000 | no | -71.84 | 0.007 | FAIL |
| A_utc20 | 2557 | -67.33 | -38.04 | 337 | 1.26 | -68.74 | -18.01 | -12.74 | -3.34 | 0.000 | no | -70.02 | 0.291 | FAIL |
| A_utc21 | 2557 | -64.30 | -36.79 | 337 | 2.86 | -67.14 | -19.19 | -11.14 | -3.19 | 0.000 | no | -63.99 | 0.155 | FAIL |
| A_utc22 | 2557 | -64.91 | -39.11 | 337 | -3.77 | -73.77 | -20.96 | -17.77 | -5.05 | 0.000 | no | -62.84 | 0.840 | FAIL |
| A_utc23 | 2557 | -71.75 | -41.78 | 336 | -2.36 | -72.36 | -25.66 | -16.36 | -5.80 | 0.000 | no | -71.90 | 0.704 | FAIL |

### ETH-USD family A: UTC hour cells (1h), cost row KT1
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_utc00 | 2557 | -159.89 | -79.63 | 337 | 2.67 | -159.92 | -61.08 | -11.33 | -4.33 | 0.000 | no | -164.14 | 0.177 | FAIL |
| A_utc01 | 2557 | -164.06 | -90.42 | 337 | -3.80 | -166.40 | -46.15 | -17.80 | -4.94 | 0.000 | no | -164.72 | 0.823 | FAIL |
| A_utc02 | 2557 | -164.78 | -102.21 | 337 | -4.28 | -166.87 | -52.49 | -18.28 | -5.75 | 0.000 | no | -160.21 | 0.872 | FAIL |
| A_utc03 | 2557 | -163.83 | -107.65 | 337 | 1.32 | -161.27 | -53.20 | -12.68 | -4.18 | 0.000 | no | -159.24 | 0.310 | FAIL |
| A_utc04 | 2557 | -162.55 | -112.54 | 337 | 0.18 | -162.41 | -70.53 | -13.82 | -6.00 | 0.000 | no | -160.58 | 0.398 | FAIL |
| A_utc05 | 2557 | -161.19 | -120.32 | 337 | -3.35 | -165.95 | -52.81 | -17.35 | -5.52 | 0.000 | no | -161.38 | 0.797 | FAIL |
| A_utc06 | 2557 | -162.04 | -112.70 | 337 | -3.13 | -165.73 | -52.73 | -17.13 | -5.45 | 0.000 | no | -162.20 | 0.775 | FAIL |
| A_utc07 | 2557 | -161.40 | -109.09 | 337 | -0.30 | -162.89 | -74.98 | -14.30 | -6.58 | 0.000 | no | -162.66 | 0.479 | FAIL |
| A_utc08 | 2557 | -162.62 | -97.93 | 337 | 2.07 | -160.52 | -52.56 | -11.93 | -3.91 | 0.000 | no | -159.21 | 0.228 | FAIL |
| A_utc09 | 2557 | -163.06 | -108.80 | 337 | -0.23 | -162.83 | -59.57 | -14.23 | -5.21 | 0.000 | no | -160.31 | 0.469 | FAIL |
| A_utc10 | 2557 | -161.29 | -95.49 | 337 | -4.14 | -166.74 | -67.98 | -18.14 | -7.40 | 0.000 | no | -163.47 | 0.855 | FAIL |
| A_utc11 | 2557 | -162.17 | -110.96 | 337 | 5.04 | -157.55 | -58.65 | -8.96 | -3.33 | 0.000 | no | -161.50 | 0.038 | FAIL |
| A_utc12 | 2557 | -160.93 | -86.67 | 337 | -1.06 | -163.65 | -52.17 | -15.06 | -4.80 | 0.000 | no | -163.14 | 0.556 | FAIL |
| A_utc13 | 2557 | -160.24 | -86.94 | 337 | -2.33 | -164.92 | -35.04 | -16.33 | -3.47 | 0.000 | no | -167.50 | 0.699 | FAIL |
| A_utc14 | 2557 | -165.00 | -75.73 | 337 | -3.25 | -165.85 | -35.60 | -17.25 | -3.70 | 0.000 | no | -164.43 | 0.788 | FAIL |
| A_utc15 | 2557 | -159.03 | -80.48 | 337 | 0.72 | -161.88 | -29.80 | -13.28 | -2.45 | 0.000 | no | -165.51 | 0.345 | FAIL |
| A_utc16 | 2557 | -160.80 | -80.25 | 337 | -0.85 | -163.44 | -47.59 | -14.85 | -4.32 | 0.000 | no | -163.82 | 0.523 | FAIL |
| A_utc17 | 2557 | -162.19 | -93.22 | 337 | -0.30 | -162.90 | -47.06 | -14.30 | -4.13 | 0.000 | no | -159.52 | 0.477 | FAIL |
| A_utc18 | 2557 | -163.43 | -94.00 | 337 | -3.65 | -166.24 | -51.63 | -17.65 | -5.48 | 0.000 | no | -164.92 | 0.809 | FAIL |
| A_utc19 | 2557 | -161.86 | -97.35 | 337 | 7.50 | -155.09 | -48.96 | -6.50 | -2.05 | 0.000 | no | -164.44 | 0.007 | FAIL |
| A_utc20 | 2557 | -159.92 | -90.36 | 337 | 1.26 | -161.34 | -42.27 | -12.74 | -3.34 | 0.000 | no | -162.62 | 0.291 | FAIL |
| A_utc21 | 2557 | -156.89 | -89.76 | 337 | 2.86 | -159.74 | -45.65 | -11.14 | -3.19 | 0.000 | no | -156.59 | 0.155 | FAIL |
| A_utc22 | 2557 | -157.51 | -94.90 | 337 | -3.77 | -166.37 | -47.27 | -17.77 | -5.05 | 0.000 | no | -155.44 | 0.840 | FAIL |
| A_utc23 | 2557 | -164.34 | -95.69 | 336 | -2.36 | -164.96 | -58.49 | -16.36 | -5.80 | 0.000 | no | -164.49 | 0.704 | FAIL |

### ETH-USD family C: New York hour cells (1h), cost row BUS
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | winter gross bps | summer gross bps | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C_ny00 | 2557 | -69.41 | -45.67 | 337 | -2.04 | -72.04 | -27.09 | -16.04 | -6.03 | 0.000 | no | -67.70 | 0.688 | -1.3 | 1.2 | FAIL |
| C_ny01 | 2564 | -68.36 | -51.22 | 338 | -3.52 | -73.52 | -20.21 | -17.52 | -4.82 | 0.000 | no | -69.03 | 0.821 | -0.6 | 2.1 | FAIL |
| C_ny02 | 2550 | -69.57 | -47.65 | 336 | -0.20 | -70.20 | -32.39 | -14.20 | -6.55 | 0.000 | no | -71.32 | 0.477 | 2.5 | -0.4 | FAIL |
| C_ny03 | 2557 | -68.66 | -43.75 | 337 | 0.15 | -69.85 | -26.39 | -13.85 | -5.23 | 0.000 | no | -68.01 | 0.404 | 0.2 | -0.0 | FAIL |
| C_ny04 | 2557 | -71.90 | -45.45 | 337 | 2.64 | -67.36 | -22.17 | -11.36 | -3.74 | 0.000 | no | -65.56 | 0.168 | -1.9 | -2.0 | FAIL |
| C_ny05 | 2557 | -66.75 | -44.27 | 337 | -2.78 | -72.78 | -30.54 | -16.78 | -7.04 | 0.000 | no | -69.30 | 0.745 | 3.8 | 0.2 | FAIL |
| C_ny06 | 2557 | -70.64 | -42.10 | 337 | -1.80 | -71.80 | -28.47 | -15.80 | -6.27 | 0.000 | no | -70.48 | 0.646 | 0.3 | -1.5 | FAIL |
| C_ny07 | 2557 | -68.46 | -45.32 | 337 | 3.77 | -66.23 | -24.56 | -10.23 | -3.79 | 0.000 | no | -70.43 | 0.101 | 2.5 | 3.6 | FAIL |
| C_ny08 | 2557 | -67.23 | -34.41 | 337 | -0.22 | -70.22 | -18.51 | -14.22 | -3.75 | 0.000 | no | -68.83 | 0.455 | 5.3 | -0.5 | FAIL |
| C_ny09 | 2557 | -70.65 | -36.60 | 337 | -6.64 | -76.64 | -15.16 | -20.64 | -4.08 | 0.000 | no | -75.31 | 0.962 | -1.2 | -3.2 | FAIL |
| C_ny10 | 2557 | -71.83 | -32.52 | 337 | -0.03 | -70.03 | -13.80 | -14.03 | -2.76 | 0.000 | no | -72.56 | 0.439 | 4.2 | -0.6 | FAIL |
| C_ny11 | 2557 | -64.23 | -33.21 | 337 | -1.16 | -71.16 | -15.21 | -15.16 | -3.24 | 0.000 | no | -72.58 | 0.571 | 2.9 | 8.0 | FAIL |
| C_ny12 | 2557 | -69.84 | -37.49 | 337 | -1.36 | -71.36 | -21.98 | -15.36 | -4.73 | 0.000 | no | -69.92 | 0.594 | 0.6 | -1.0 | FAIL |
| C_ny13 | 2557 | -70.93 | -41.45 | 337 | 3.73 | -66.27 | -19.75 | -10.27 | -3.06 | 0.000 | no | -67.86 | 0.095 | 0.5 | 3.7 | FAIL |
| C_ny14 | 2557 | -69.61 | -39.44 | 337 | -1.90 | -71.90 | -21.93 | -15.90 | -4.85 | 0.000 | no | -74.57 | 0.642 | 4.5 | 1.0 | FAIL |
| C_ny15 | 2557 | -69.03 | -40.71 | 337 | 2.92 | -67.08 | -20.07 | -11.08 | -3.32 | 0.000 | no | -69.76 | 0.155 | 2.5 | -3.7 | FAIL |
| C_ny16 | 2557 | -69.18 | -39.25 | 337 | 3.69 | -66.31 | -18.64 | -10.31 | -2.90 | 0.000 | no | -69.42 | 0.104 | -4.9 | 7.2 | FAIL |
| C_ny17 | 2557 | -60.37 | -36.14 | 337 | 2.49 | -67.51 | -19.90 | -11.51 | -3.39 | 0.000 | no | -62.14 | 0.183 | 6.2 | 7.9 | FAIL |
| C_ny18 | 2557 | -66.85 | -40.16 | 336 | -4.91 | -74.91 | -21.86 | -18.91 | -5.52 | 0.000 | no | -64.79 | 0.893 | 2.7 | 3.2 | FAIL |
| C_ny19 | 2557 | -70.81 | -37.86 | 337 | -0.92 | -70.92 | -25.47 | -14.92 | -5.36 | 0.000 | no | -72.36 | 0.525 | 3.8 | 0.4 | FAIL |
| C_ny20 | 2557 | -71.16 | -36.02 | 337 | 3.00 | -67.00 | -21.05 | -11.00 | -3.46 | 0.000 | no | -72.53 | 0.142 | -7.4 | -2.2 | FAIL |
| C_ny21 | 2557 | -71.19 | -43.01 | 337 | -6.12 | -76.12 | -22.08 | -20.12 | -5.84 | 0.000 | no | -70.42 | 0.950 | -5.0 | -2.7 | FAIL |
| C_ny22 | 2557 | -71.29 | -42.53 | 337 | -2.99 | -72.99 | -23.72 | -16.99 | -5.52 | 0.000 | no | -66.58 | 0.759 | -2.3 | -4.2 | FAIL |
| C_ny23 | 2557 | -70.75 | -52.27 | 337 | 1.02 | -68.98 | -27.15 | -12.98 | -5.11 | 0.000 | no | -68.32 | 0.317 | -1.4 | -2.9 | FAIL |

### ETH-USD family C: New York hour cells (1h), cost row KT1
| cell | fit n | fit net bps | fit t | holdout n | holdout gross bps | holdout net bps (pass/fail) | holdout net t (pass/fail) | holdout S_BA14 net bps (sensitivity) | holdout S_BA14 t (sensitivity) | Bonferroni p | BH reject | 2023-07..2025 net bps | placebo p | winter gross bps | summer gross bps | pass line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C_ny00 | 2557 | -162.01 | -106.60 | 337 | -2.04 | -164.63 | -61.92 | -16.04 | -6.03 | 0.000 | no | -160.30 | 0.688 | -1.3 | 1.2 | FAIL |
| C_ny01 | 2564 | -160.96 | -120.61 | 338 | -3.52 | -166.11 | -45.66 | -17.52 | -4.82 | 0.000 | no | -161.63 | 0.821 | -0.6 | 2.1 | FAIL |
| C_ny02 | 2550 | -162.17 | -111.06 | 336 | -0.20 | -162.79 | -75.13 | -14.20 | -6.55 | 0.000 | no | -163.92 | 0.477 | 2.5 | -0.4 | FAIL |
| C_ny03 | 2557 | -161.25 | -102.75 | 337 | 0.15 | -162.44 | -61.38 | -13.85 | -5.23 | 0.000 | no | -160.60 | 0.404 | 0.2 | -0.0 | FAIL |
| C_ny04 | 2557 | -164.50 | -103.97 | 337 | 2.64 | -159.96 | -52.63 | -11.36 | -3.74 | 0.000 | no | -158.16 | 0.168 | -1.9 | -2.0 | FAIL |
| C_ny05 | 2557 | -159.34 | -105.67 | 337 | -2.78 | -165.37 | -69.39 | -16.78 | -7.04 | 0.000 | no | -161.90 | 0.745 | 3.8 | 0.2 | FAIL |
| C_ny06 | 2557 | -163.24 | -97.28 | 337 | -1.80 | -164.40 | -65.18 | -15.80 | -6.27 | 0.000 | no | -163.08 | 0.646 | 0.3 | -1.5 | FAIL |
| C_ny07 | 2557 | -161.05 | -106.62 | 337 | 3.77 | -158.82 | -58.90 | -10.23 | -3.79 | 0.000 | no | -163.02 | 0.101 | 2.5 | 3.6 | FAIL |
| C_ny08 | 2557 | -159.83 | -81.79 | 337 | -0.22 | -162.82 | -42.91 | -14.22 | -3.75 | 0.000 | no | -161.42 | 0.455 | 5.3 | -0.5 | FAIL |
| C_ny09 | 2557 | -163.24 | -84.57 | 337 | -6.64 | -169.23 | -33.48 | -20.64 | -4.08 | 0.000 | no | -167.90 | 0.962 | -1.2 | -3.2 | FAIL |
| C_ny10 | 2557 | -164.42 | -74.44 | 337 | -0.03 | -162.62 | -32.05 | -14.03 | -2.76 | 0.000 | no | -165.15 | 0.439 | 4.2 | -0.6 | FAIL |
| C_ny11 | 2557 | -156.83 | -81.09 | 337 | -1.16 | -163.76 | -35.00 | -15.16 | -3.24 | 0.000 | no | -165.17 | 0.571 | 2.9 | 8.0 | FAIL |
| C_ny12 | 2557 | -162.44 | -87.20 | 337 | -1.36 | -163.95 | -50.50 | -15.36 | -4.73 | 0.000 | no | -162.51 | 0.594 | 0.6 | -1.0 | FAIL |
| C_ny13 | 2557 | -163.53 | -95.55 | 337 | 3.73 | -158.86 | -47.34 | -10.27 | -3.06 | 0.000 | no | -160.45 | 0.095 | 0.5 | 3.7 | FAIL |
| C_ny14 | 2557 | -162.21 | -91.90 | 337 | -1.90 | -164.50 | -50.18 | -15.90 | -4.85 | 0.000 | no | -167.16 | 0.642 | 4.5 | 1.0 | FAIL |
| C_ny15 | 2557 | -161.63 | -95.33 | 337 | 2.92 | -159.68 | -47.78 | -11.08 | -3.32 | 0.000 | no | -162.35 | 0.155 | 2.5 | -3.7 | FAIL |
| C_ny16 | 2557 | -161.78 | -91.78 | 337 | 3.69 | -158.91 | -44.66 | -10.31 | -2.90 | 0.000 | no | -162.01 | 0.104 | -4.9 | 7.2 | FAIL |
| C_ny17 | 2557 | -152.97 | -91.57 | 337 | 2.49 | -160.11 | -47.19 | -11.51 | -3.39 | 0.000 | no | -154.74 | 0.183 | 6.2 | 7.9 | FAIL |
| C_ny18 | 2557 | -159.45 | -95.78 | 336 | -4.91 | -167.51 | -48.89 | -18.91 | -5.52 | 0.000 | no | -157.39 | 0.893 | 2.7 | 3.2 | FAIL |
| C_ny19 | 2557 | -163.41 | -87.36 | 337 | -0.92 | -163.51 | -58.73 | -14.92 | -5.36 | 0.000 | no | -164.96 | 0.525 | 3.8 | 0.4 | FAIL |
| C_ny20 | 2557 | -163.76 | -82.89 | 337 | 3.00 | -159.60 | -50.13 | -11.00 | -3.46 | 0.000 | no | -165.12 | 0.142 | -7.4 | -2.2 | FAIL |
| C_ny21 | 2557 | -163.79 | -98.94 | 337 | -6.12 | -168.72 | -48.94 | -20.12 | -5.84 | 0.000 | no | -163.02 | 0.950 | -5.0 | -2.7 | FAIL |
| C_ny22 | 2557 | -163.89 | -97.77 | 337 | -2.99 | -165.59 | -53.82 | -16.99 | -5.52 | 0.000 | no | -159.17 | 0.759 | -2.3 | -4.2 | FAIL |
| C_ny23 | 2557 | -163.34 | -120.68 | 337 | 1.02 | -161.57 | -63.60 | -12.98 | -5.11 | 0.000 | no | -160.91 | 0.317 | -1.4 | -2.9 | FAIL |

### ETH-USD rule B (Vojtko) and exploratory D/X cells (hit rate, drawdown, Calmar, annualized bps supplement)
| cell | row | status | fit n | fit net bps | fit t | holdout n | hit rate | gross bps/trade | net bps/trade | net t | total return | max DD | Sharpe | Calmar | annualized net bps (supplement) | 2026-09+ n | 2026-09+ net bps | placebo p | pass line (B: Bonferroni over 25) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B_vojtko_21-23 | BUS | pre-declared | 2557 | -59.26 | -25.57 | 337 | 11.3% | -0.93 | -70.93 | -14.42 | -91.0% | -91.0% | -15.01 | -1.02 | -25905 | 94 | -86.98 | 0.501 | FAIL |
| B_vojtko_21-23 | KT1 | pre-declared | 2557 | -151.86 | -65.52 | 337 | 3.6% | -0.93 | -163.52 | -33.24 | -99.6% | -99.6% | -34.57 | -1.00 | -59726 | 94 | -179.57 | 0.501 | FAIL |
| D_wdMon | BUS | exploratory | 365 | -28.37 | -1.11 | 48 | 47.9% | 83.02 | 13.02 | 0.33 | 4.6% | -17.5% | 0.35 | 0.29 | 678 | 13 | -76.01 | 0.018 | exploratory, cannot pass |
| D_wdMon | KT1 | exploratory | 365 | -120.97 | -4.72 | 48 | 33.3% | 83.02 | -79.57 | -2.04 | -33.0% | -38.8% | -2.07 | -0.91 | -4140 | 13 | -168.61 | 0.018 | exploratory, cannot pass |
| D_wdTue | BUS | exploratory | 366 | -75.01 | -3.58 | 48 | 27.1% | -40.24 | -110.24 | -2.50 | -42.6% | -47.0% | -2.49 | -0.96 | -5735 | 14 | -127.30 | 0.719 | exploratory, cannot pass |
| D_wdTue | KT1 | exploratory | 366 | -167.60 | -8.00 | 48 | 18.8% | -40.24 | -202.84 | -4.60 | -63.4% | -65.7% | -4.11 | -1.01 | -10552 | 14 | -219.89 | 0.719 | exploratory, cannot pass |
| D_wdWed | BUS | exploratory | 366 | -3.09 | -0.13 | 48 | 37.5% | 23.41 | -46.59 | -0.83 | -22.8% | -24.3% | -0.86 | -1.01 | -2424 | 14 | -110.43 | 0.195 | exploratory, cannot pass |
| D_wdWed | KT1 | exploratory | 366 | -95.69 | -3.90 | 48 | 20.8% | 23.41 | -139.19 | -2.47 | -50.7% | -50.7% | -2.46 | -1.06 | -7241 | 14 | -203.03 | 0.195 | exploratory, cannot pass |
| D_wdThu | BUS | exploratory | 365 | -97.66 | -3.70 | 48 | 20.8% | -125.00 | -195.00 | -4.15 | -62.2% | -62.3% | -3.81 | -1.04 | -10145 | 13 | -193.84 | 0.995 | exploratory, cannot pass |
| D_wdThu | KT1 | exploratory | 365 | -190.25 | -7.21 | 48 | 8.3% | -125.00 | -287.60 | -6.13 | -76.0% | -76.0% | -4.96 | -1.04 | -14962 | 13 | -286.43 | 0.995 | exploratory, cannot pass |
| D_wdFri | BUS | exploratory | 365 | -43.47 | -1.93 | 48 | 29.2% | -4.91 | -74.91 | -1.36 | -32.7% | -40.0% | -1.40 | -0.87 | -3897 | 13 | -128.64 | 0.412 | exploratory, cannot pass |
| D_wdFri | KT1 | exploratory | 365 | -136.06 | -6.06 | 48 | 22.9% | -4.91 | -167.51 | -3.03 | -57.1% | -59.1% | -2.95 | -1.02 | -8714 | 13 | -221.24 | 0.412 | exploratory, cannot pass |
| D_wdSat | BUS | exploratory | 365 | -33.33 | -2.03 | 48 | 35.4% | -15.70 | -85.70 | -2.63 | -34.7% | -35.7% | -2.60 | -1.04 | -4459 | 13 | -93.59 | 0.520 | exploratory, cannot pass |
| D_wdSat | KT1 | exploratory | 365 | -125.92 | -7.69 | 48 | 12.5% | -15.70 | -178.30 | -5.46 | -58.4% | -58.4% | -4.62 | -1.05 | -9276 | 13 | -186.19 | 0.520 | exploratory, cannot pass |
| D_wdSun | BUS | exploratory | 365 | -56.89 | -2.75 | 48 | 35.4% | -8.22 | -78.22 | -2.01 | -32.6% | -35.8% | -2.04 | -0.97 | -4069 | 13 | -39.87 | 0.425 | exploratory, cannot pass |
| D_wdSun | KT1 | exploratory | 365 | -149.49 | -7.23 | 48 | 22.9% | -8.22 | -170.81 | -4.39 | -57.0% | -57.8% | -3.97 | -1.04 | -8886 | 13 | -132.47 | 0.425 | exploratory, cannot pass |
| X_vojtko_Thu | BUS | exploratory | 365 | -64.73 | -10.57 | 49 | 6.1% | -0.42 | -70.42 | -10.83 | -29.3% | -29.3% | -6.42 | -1.07 | -3740 | 14 | -75.82 | 0.482 | exploratory, cannot pass |
| X_vojtko_Thu | KT1 | exploratory | 365 | -157.32 | -25.70 | 49 | 0.0% | -0.42 | -163.01 | -25.07 | -55.3% | -54.8% | -7.46 | -1.06 | -8657 | 14 | -168.41 | 0.482 | exploratory, cannot pass |
| X_vojtko_Fri | BUS | exploratory | 365 | -63.21 | -10.17 | 48 | 10.4% | 11.31 | -58.69 | -5.56 | -24.7% | -24.7% | -4.68 | -1.07 | -3053 | 13 | -84.45 | 0.158 | exploratory, cannot pass |
| X_vojtko_Fri | KT1 | exploratory | 365 | -155.80 | -25.06 | 48 | 2.1% | 11.31 | -151.28 | -14.34 | -52.0% | -52.0% | -6.92 | -1.06 | -7870 | 13 | -177.05 | 0.158 | exploratory, cannot pass |
| X_vojtko_Sat | BUS | exploratory | 365 | -63.23 | -10.83 | 48 | 4.2% | -7.47 | -77.47 | -9.51 | -31.2% | -31.2% | -6.14 | -1.07 | -4030 | 13 | -91.96 | 0.679 | exploratory, cannot pass |
| X_vojtko_Sat | KT1 | exploratory | 365 | -155.83 | -26.68 | 48 | 0.0% | -7.47 | -170.07 | -20.87 | -56.1% | -56.1% | -7.34 | -1.05 | -8848 | 13 | -184.55 | 0.679 | exploratory, cannot pass |
| X_vojtko_Sun | BUS | exploratory | 365 | -54.78 | -8.47 | 48 | 22.9% | 10.93 | -59.07 | -3.35 | -25.0% | -25.0% | -3.21 | -1.07 | -3073 | 13 | -109.27 | 0.172 | exploratory, cannot pass |
| X_vojtko_Sun | KT1 | exploratory | 365 | -147.38 | -22.79 | 48 | 12.5% | 10.93 | -151.67 | -8.59 | -52.2% | -52.2% | -5.90 | -1.05 | -7890 | 13 | -201.86 | 0.172 | exploratory, cannot pass |

### ETH-USD gates for the headline illustration `A_utc21` (highest fit gross t in family A; not a selected winner). Retired net-t primary under the 70 bps floor was `A_utc14`
| gate | BUS | KT1 | detail |
|---|---|---|---|
| G1 in-sample permutation (max gross t, within-day label shuffle, 2,000; cost-independent, cost enters via G2 and G4) | False | False | observed max t 3.26, p 0.0555 |
| G2 walk-forward chained net mean > 0 (2021-2026, yearly re-selection) | False | False | 2163 trades, gross 1.39 bps/trade; net BUS -68.61, KT1 -161.21 |
| G3 walk-forward permutation (500; chained gross mean, cost-independent) | False | False | p 0.3074 |
| G4 holdout bar (n>=100, t>3, net>0, placebo p<0.05, Bonferroni<0.05, same sign 2023-07..2025) | False | False | holdout n 337, net t BUS -19.19, KT1 -45.65, Bonferroni p BUS 0.000, placebo p 0.155 |
| G5 2x hurdle (G4 bar at 2 x pass/fail cost) | False | False | 2x cost: BUS 140.0 bps, KT1 325.2 bps |

Hurdle and sensitivity rows for `A_utc21` (re-costed from the gross mean and SD; sensitivity rows never decide pass/fail):
| row | kind | RT bps | segment | n | net bps/trade | net t |
|---|---|---|---|---|---|---|
| BUS2x | 2x hurdle (pass/fail companion) | 140.00 | fit | 2557 | -134.30 | -76.84 |
| BUS2x | 2x hurdle (pass/fail companion) | 140.00 | holdout | 337 | -137.14 | -39.20 |
| KT12x | 2x hurdle (pass/fail companion) | 325.19 | fit | 2557 | -319.49 | -182.79 |
| KT12x | 2x hurdle (pass/fail companion) | 325.19 | holdout | 337 | -322.34 | -92.13 |
| S_BA14 | sensitivity only | 14.00 | fit | 2557 | -8.30 | -4.75 |
| S_BA14 | sensitivity only | 14.00 | holdout | 337 | -11.14 | -3.19 |
| S_KT1_maker | sensitivity only | 82.60 | fit | 2557 | -76.89 | -43.99 |
| S_KT1_maker | sensitivity only | 82.60 | holdout | 337 | -79.74 | -22.79 |
| S_KT1_mixed | sensitivity only | 122.60 | fit | 2557 | -116.89 | -66.88 |
| S_KT1_mixed | sensitivity only | 122.60 | holdout | 337 | -119.74 | -34.22 |
| S_CBA_intro | sensitivity only | 183.02 | fit | 2557 | -177.31 | -101.45 |
| S_CBA_intro | sensitivity only | 183.02 | holdout | 337 | -180.16 | -51.49 |
| S_BCONV | sensitivity only | null (not measured) | fit | 2557 | not measured | not measured |
| S_BCONV | sensitivity only | null (not measured) | holdout | 337 | not measured | not measured |

Headline comparison (S_BA14 = Binance.US Advanced 14 bps RT, sensitivity only, never pass/fail):
| cell | role | holdout n | holdout gross bps | fit gross bps | holdout BUS net bps | holdout BUS t | holdout S_BA14 net bps | holdout S_BA14 t | fit S_BA14 net bps | fit S_BA14 t | holdout KT1 net bps | holdout KT1 t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_utc21 | headline illustration (highest fit gross t) | 337 | 2.86 | 5.70 | -67.14 | -19.19 | -11.14 | -3.19 | -8.30 | -4.75 | -159.74 | -45.65 |
| A_utc14 | retired net-t primary under the 70 bps floor | 337 | -3.25 | -2.40 | -73.25 | -15.73 | -17.25 | -3.70 | -16.40 | -7.53 | -165.85 | -35.60 |
| B_vojtko_21-23 | pre-declared Vojtko 21-23 UTC | 337 | -0.93 | 10.74 | -70.93 | -14.42 | -14.93 | -3.03 | -3.26 | -1.41 | -163.52 | -33.24 |

DSR / PBO (n_trials = 264: spec family 60 variants + legacy v0 examined statistics): BUS row DSR 0.0000, PBO 0.000; KT1 row DSR 0.0000, PBO 0.000. DSR uses the 2026 holdout daily net returns of the primary candidate; PBO uses CSCV (16 blocks, 12,870 splits) over the 2019-2026 daily net-return matrix of the 60 spec-family variants.

### ETH-USD activity calendar (side output, no pass/fail)
| sample | bars | peak volume hour (NY) | peak volume hour (UTC) | peak/trough volume |
|---|---|---|---|---|
| all | 69456 | 10:00 ET | 14:00 UTC | 2.54 |
| winter(Dec-Feb) | 16656 | 11:00 ET | 16:00 UTC | 2.59 |
| summer(Jun-Aug) | 17664 | 10:00 ET | 14:00 UTC | 2.45 |
| pre 2024-01-11 | 44064 | 10:00 ET | 16:00 UTC | 2.27 |
| post 2024-01-11 | 25392 | 10:00 ET | 14:00 UTC | 3.41 |
Winter vs summer volume-profile alignment: NY-hour aligned correlation 0.961 (sum sq diff 0.000295) vs UTC-aligned 0.910 (0.000674); weekend/weekday volume 0.577.

Weekend -> Monday NY-session volatility (OLS on logs, Newey-West t): all: slope 0.591, t 12.23, n 413; pre 2024: slope 0.667, t 12.60, n 260; post 2024: slope 0.488, t 5.53, n 153.

### ETH-USD verdict
BUS: **REJECT** (status rejected-for-money; bar FAIL); KT1: **REJECT** (status rejected-for-money; bar FAIL). Cells passing the pre-declared pass line: BUS 0 of 48, KT1 0 of 48. No paper promotion. Overseer 1 and Overseer 3: nothing here is a usable edge.
