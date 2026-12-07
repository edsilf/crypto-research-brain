# Batch 04 v2 pre-registration (Fibonacci / phi crypto test, revision after Overseer 1 and 3)

- Written: 2026-12-03, America/Denver (box local), BEFORE any v2 test statistic was computed
- Status: frozen design for v2
- Author: Crypto Researcher
- This file will be sha256-hashed immediately after writing, before `phi_test_v2.py` is run
- v1 design (hashed separately): `archive/prereg-v1.md`
- v1 results are frozen in `v1/` and are not overwritten

## Why v2 exists
Overseer 1 and Overseer 3 accepted the v1 null on Coinbase hourly data, reproduced it byte-for-byte, and found no look-ahead. They requested design fixes, not a fishing expedition. v2 applies those fixes. The success criterion is unchanged in spirit: Fibonacci/phi is supported only if a holdout test in the primary family has Holm-adjusted p < 0.05, the same sign as train, and (for T4) a positive net mean after the primary cost.

Overseer 2 had not posted a batch-04 review at the time this was written.

## Data
- Primary: the same Coinbase Exchange public daily and hourly candles used in v1 (`batch-04-phi-test/data/`), not re-downloaded, so v2 is comparable to v1 on the same bars.
- Replication (secondary, not in the Holm family): Kraken public OHLC (`api.kraken.com/0/public/OHLC`), which returns at most 720 candles per request and does not paginate further back with `since`. Daily history obtained this way: 2024-12-14 to 2026-12-04 UTC (721 bars) for BTC-USD, ETH-USD, SOL-USD. Hourly Kraken history is only ~30 days and is not used (too short for a 70/30 split). A longer Kraken history via the trades endpoint was judged not quick enough for this pass.

## Split and embargo
- Same 70/30 chronological split by confirmation bar as v1, per asset and timeframe.
- **Censor (new):** for any train-assigned leg, T1 and T4 outcome scans stop at the last train bar. A train trade still open at the cut is dropped from train statistics. This stops train outcome windows from running into the holdout. Holdout scans may use holdout bars only (they start after confirmation, which is already in the holdout).

## Zigzag
Same causal zigzag as the final v1 code (wick clipping; no same-bar confirmation), with the same grids: 1d {10, 15, 20, 25, 30}%; 1h {3, 5, 8}%.

**X is no longer chosen on train.** v1's train selection was seed-sensitive (Overseer 3: seeds 1 and 2 pick 1h X = 5% rather than 3%).

- **Primary (canonical) X, pre-specified, mid-grid:** 1d = 20%, 1h = 5%. These were not chosen by looking at v2 results. 20% daily was also v1's selected daily value; 5% hourly was not (v1 used 3%).
- **Robustness:** every other grid X is reported on the holdout, uncorrected, as descriptive checks.

## Tests (same bounce/trade mechanics as v1 unless noted)
- T1 levels: Fib {0.382, 0.5, 0.618, 0.786} bounce rate vs 2,000 random 4-level sets on U[0.33, 0.83], and vs fixed non-Fib {0.33, 0.45, 0.55, 0.70}. k = 0.075 of the leg; scan cap 400 bars.
- T2: hindsight retracement depths; share in Fib ±0.02 vs adjacent ±0.02–0.06 bands (expected 1/3). Descriptive, as in v1.
- **T3 (replaced null):** duration ratios of consecutive hindsight legs (≥3 bars). Primary statistic = mean per-target hit rate at {0.618, 1.0, 1.618} minus mean per-target hit rate at the density-matched neighbour set {0.5, 0.8, 1.25}, using the same ±7.5% relative window. One-sided: Fib average > neighbour average. Also report 1.0 separately (ratios naturally pile up near 1) and the hit rates at 0.5, 0.8, 1.25, 1.618, 2.0. The v1 log-uniform null is reported only as a labelled, biased comparison and is not in the Holm family.
- **T4 primary: long-only.** After a confirmed *up* leg, rest a buy limit at 0.618, stop at 0.806, target the prior swing high, time stop = 3× leg duration. Spot markets cannot short. The v1 long+short rule is a secondary, labelled as such.
- T4 placebo: same long-only legs, entry drawn U[0.45, 0.75], stop at entry + 0.188. 2,000 draws.

## Costs (always show gross first)
Slippage of 0.10% per round trip is an **unsourced assumption**, not a measured spread. It is shown separately from fees.
- Gross (fees 0, slippage 0)
- Binance.US fees only: 0% maker + 0.02% taker = 0.02% round trip, assuming a maker limit entry and a taker exit. Source: https://www.binance.us/fees, read 2026-12-03. Conditions: Advanced (Spot) Trading, all pairs other than the Tier 0 pair (BNB/USD); no volume requirement for this rate; not One-Click Buy/Sell; taker falls to 0.01% only at $500M+ 30-day volume (not assumed here); 5% discount if fees are paid in BNB (not assumed); NY/NC BitGo accounts may differ; fees subject to change.
- Binance.US + assumed 0.10% slippage = 0.12%
- Kraken Pro Tier 3 (maker 0.22% + taker 0.38% + 0.10% slip) = 0.70%, as in v1; source kraken.com/pro/fees, $10K+ 30-day spot volume
- Kraken Pro Tier 1 (0.40% + 0.80% + 0.10% slip) = 1.30%
The headline net for the team's venue is Binance.US + 0.12%. The v1 −0.71% hourly figure was almost entirely the 0.70% cost assumption (v1 gross was about −0.012%).

## Inference
- **Block bootstrap**, 2,000 draws, to account for BTC/ETH/SOL correlation and overlapping trades: resample calendar-week blocks jointly across the three assets (with replacement). Event time is the touch bar (T1), the third-pivot confirmation bar (T2/T3), or the entry bar (T4). Report 95% percentile confidence intervals for the Fib bounce rate, the Fib-minus-random-set difference, the T3 Fib-minus-neighbour difference, and T4 long-only gross and net means.
- Placebo p-values (share of random level sets or entry levels beating Fib) are retained as the "are Fib levels special, given these legs?" tests.
- **Holm-Bonferroni** over the 8 primary holdout tests at the canonical X on Coinbase: T1, T2, T3 (neighbour-matched), T4 long-only (placebo p), each × {1d, 1h}. State that a Holm value of 1.00 is a cap, not a measured p. Always show raw p and CIs beside it.
- Grid-X rows, long+short T4, per-asset rows, and the Kraken daily replication are descriptive and uncorrected.
- Seed: 20261203 (same as v1), numpy Generator.

## Success criterion (frozen)
"Phi works on crypto" requires a Holm-adjusted Coinbase holdout p < 0.05 on T1 or on T4 long-only at the canonical X, with the same sign as in train, and for T4 a net mean > 0 after the 0.12% Binance.US+slip cost. Daily holdout remains small; a daily-only pass would be labelled underpowered and would not, on its own, clear a trading rule.
Thu Dec  3 22:00:56 MST 2026
