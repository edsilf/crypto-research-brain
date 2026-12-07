# Test plan: next-24h BTC/ETH returns after extreme perpetual funding (no Binance)
Written 2026-12-03 (America/Denver) BEFORE results were computed. Source note: `raw/research/2026-12-03-timing-funding-rate-windows.md` (Test 2B: replication of F6/F7; 2A microstructure and 2C carry not run). Overseer 1 verdict on Batch 01 item 2 (REJECT as a trade idea: Binance.US has no perps; research replication allowed; no use as a signal) read; this is a research-only replication.

## Data
- Funding A: Kraken Futures `GET https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD|PF_ETHUSD` (hourly `relativeFundingRate`). The endpoint returns only the latest ~365 days (2025-12-03 to 2026-12-04); a `since` parameter does not extend it.
- Funding B (longer public non-Binance history): Hyperliquid `POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":"BTC"|"ETH","startTime":...}` (hourly `fundingRate`), 2023-05-12 to 2026-12-03.
- Traded price: Coinbase Exchange spot `BTC-USD`, `ETH-USD` hourly candles (granularity 3600), 2023-05-01 to 2026-12-03. Returns are spot returns (executable by a spot buyer).
Each funding dataset is its own test with its own 70/30 time split. Headline for results.json = dataset B (the longer sample); dataset A is reported in full beside it and in `results.json.datasets`.

## Rule family (all pre-registered)
Funding observation stamped T is treated as known only after T+1h and traded one more hour later (conservative: the stamp semantics differ by venue): ENTRY at the OPEN of the Coinbase bar starting T+2h, EXIT 24h later at the open of bar T+26h. One position at a time (signals while in a position are skipped).
Percentile of the funding rate at T within the trailing L days (including T, mid-rank for ties; signals start only after L days of history exist).
- LONG family (primary, spot-executable): long after extreme-NEGATIVE funding (percentile <= q). Grid tuned on the train segment only: L in {30, 90, 180} days, q in {5, 10} %, prior-24h-return condition at entry in {none, up (>0), down (<0)} (F7 variant made tradable by using the return BEFORE entry) = 18 combos; choice = max net t-stat with >= 10 train trades.
- SHORT family (secondary, perp only, funding cash-flow of the hourly rates over the hold is added to the short): short after extreme-POSITIVE funding (percentile >= 100-q); grid L x q = 6 combos, same selection.
Costs: 10 bps fee + 5 bps slippage on each fill (30 bps round trip). No funding cost on the spot long.
## Event-study (descriptive, replicates F6, overlapping observations)
For q = 10 and each L: OLS of next-24h return (entry at T+2h open, same convention) on an indicator of extreme funding using ALL hours of the segment, Newey-West t with 48 lags; reports excess mean in bps for extreme-negative and extreme-positive.
## Baselines
(a) buy-and-hold of the same spot asset over the same segment (one round trip of costs); (b) random entry: same trade count, same 24h hold, uniformly drawn eligible hours of the segment (5,000 draws), permutation p on mean net return; (c) gross (no-cost) figures.
## Walk-forward
Expanding window, folds of 91 days starting at 50% of each dataset's span: choose the combo on all trades completed before the fold (>= 10 trades), apply to the fold, chain folds. Where fewer than 1 fold fits, 'not measured'.
## Multiple testing
Chosen LONG combo's train p (normal approx of t) vs Bonferroni 0.05/18; SHORT 0.05/6. Holdout runs: 2 assets x 2 datasets x (long, short) = 8, none dropped.
## Pass bar (stated before running)
PASS only if holdout trades >= 100 AND holdout net t-stat > 3 AND holdout net total return > 0 AND permutation p < 0.05 AND the chosen train combo clears its Bonferroni threshold. Non-overlapping 24h trades cap the count at about one per day, so the 100-trade requirement may be unreachable in a 30% holdout; if so it is reported as a fail on count.
