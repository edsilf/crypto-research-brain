# Test plan (PRE-REGISTERED, written 2026-12-03 21:56 MST, before any phi-coherence or FFT statistic was computed; do not edit — log deviations in deviations.md)

## Question
Does D. Winter's "phi coherence" idea — a golden-ratio relationship between the top two frequencies in a rolling power spectrum — identify windows after which BTC, ETH, or SOL returns are more predictable than after unflagged windows, or after the same flag at a random (non-phi) ratio? Design follows `2026-12-03-phi-d-winter-golden-ratio-markets.md` section "How to test his specific idea". No live or paper order is placed.

## Data
The same official Kraken XBTUSD, ETHUSD, and SOLUSD daily and hourly OHLC used in `../2026-12-03-fib-kraken-alt-swings/` (archive through 2026-09-30, public API / public trades to the last fully closed bar on or before 2026-12-03 23:59 UTC; calendar-fill of no-trade bars; no Binance; no wick clipping). Volume is used only in a pre-registered secondary variant. Fetch/cache: `./run.sh` (reuses `_shared/kraken_ohlc/` when present).

## Split and causality
First 70% of bars per pair and timeframe = train; last 30% = holdout, run once with frozen parameters. Features at bar t use only bars with index <= t. The signal is known at the close of t. Any trade fills at the open of t+1. Forecast outcomes use only bars after t. Train outcomes are right-censored at the cut (a forecast or trade that would need holdout bars is excluded from train).

## Phi-coherence flag (primary)
- Window length W, ending at t inclusive. Grid, chosen on train only (see selection): 1d {64, 128, 256} bars; 1h {128, 256, 512} bars.
- Series: log returns r_i = log(close_i / close_{i-1}) on the W close prices (W-1 returns). If any close <= 0 in the window, no flag.
- Hann window, real FFT, one-sided power spectrum P[k], k = 1..floor((W-1)/2) (DC bin k=0 dropped).
- A bin k is a peak if P[k] > P[k-1], P[k] > P[k+1] (edges: only the inward neighbor), and P[k] is at least the 75th percentile of {P[1], …, P[K]} in that window.
- Need at least two such peaks. Take the two with the largest power. Frequency is the bin index k (proportional to cycles per bar; the ratio is invariant to that scale). Ratio rho_hat = k_high / k_low > 1.
- Flag if |rho_hat - phi| / phi <= 0.03, where phi = 1.6180339887 (i.e. rho_hat in about [1.56949, 1.66657]).
- Declustering: after a flag is taken, the next flag on that pair must be at least H bars later (H defined below).

## Forecast and the tradable rule
Horizon H grid, chosen on train with W: 1d {5, 10, 20} bars; 1h {12, 24, 48} bars.

Sine-extrapolation (primary forecast): from the FFT of the Hann-windowed log returns, take the single largest-power non-DC bin, convert its coefficient to amplitude and phase, and extrapolate that sinusoid H steps ahead. The predicted H-bar return is the sum of the extrapolated log returns; predicted direction is the sign of that sum (0 if exactly 0, treated as no trade and as a directional miss).

AR(1) (secondary forecast): AR(1) with intercept, OLS on the same window's log returns, iterated H steps; same directional and RMSE summaries. Not used to choose W or H.

Metrics after each declustered flag (and, separately, after each declustered unflagged time on an H-bar grid):
- Directional accuracy: fraction of windows where sign(predicted H-bar log return) equals sign(realized H-bar log return). Realized 0 is a miss.
- RMSE of the H-bar log return.

Tradable rule (for trade_count, win rate, total return, max drawdown, Sharpe, t-stat): if the window is flagged and the sine forecast direction is non-zero, enter at the open of t+1 in that direction (long or short). Exit at the close of bar t+H, or earlier if the low (long) or high (short) reaches a stop 5% from the entry fill (fill at the stop price, or at the open if the open is through the stop). Costs: 10 bps fee + 10 bps stated slippage = 20 bps per fill, 40 bps round trip. Risk 0.5% of equity to the 5% stop (notional = 10% of equity). One position per pair; overlapping signals skipped. Starting equity 100. Equity marked at daily closes; Sharpe = mean daily simple return / sample SD, times sqrt(365), rf = 0; null if fewer than 10 daily returns or zero variance.

## Parameter selection (train only)
Among (W, H) pairs that produce at least 50 declustered train flags pooled across the three pairs (else the maximum available), choose the pair that maximizes train directional accuracy of the sine forecast on flagged windows minus the same accuracy on declustered unflagged windows. Ties: larger number of flags, then smaller W. Frozen for holdout. The same (W, H) is used for the tradable rule and for all placebos.

## Controls and tests
1. Unflagged baseline: directional accuracy and RMSE on a declustered H-bar grid of unflagged windows, same sine model. Permutation p (one-sided, flagged more accurate): 2,000 shuffles of the flagged/unflagged label among eligible windows in the period, preserving the flagged count; p = (1 + count of shuffles with acc_flagged - acc_unflagged >= observed) / (1 + 2000).
2. Placebo-ratio control: the same flag with threshold |rho_hat - rho| / rho <= 0.03, where rho is drawn from Uniform[1.3, 2.0] excluding [phi·0.97, phi·1.03], 2,000 draws, same (W, H), same declustering. One-sided p = (1 + count of draws whose flagged directional accuracy >= phi's) / (1 + draws). This is the primary p-value for Holm.
3. Return-shuffle control: 500 permutations of the full-sample log-return series (prices rebuilt from the first close), recompute flags and flagged sine directional accuracy with frozen (W, H); p = (1 + count of shuffles with accuracy >= observed) / (1 + 500). Secondary.
4. Buy-and-hold: equal 1/3 notionals in the three pairs over the period, 40 bps round trip. This is the equity-curve baseline.
5. Random-entry control: the same number of trades as the phi rule, at random t+1 opens in the period (random direction with the empirical long/short split, same 5% stop and H-bar time exit and costs); 2,000 draws; p = share of draws whose mean net trade return >= phi's.
6. Walk-forward inside train only, not used for holdout parameters: three expanding folds with prefixes ending at 40%, 55%, and 70% of the full series (test = the next train segment). Re-choose (W, H) on each prefix; report fold and mean directional-accuracy edges and T4-style net means.
7. Secondary variant, not in the primary Holm family and not used for selection: the same flag on the power spectrum of log(1+volume) (zero-volume bars: log(1+0)=0) instead of log returns; report holdout directional accuracy and p vs placebo ratios, no parameter re-search (use the frozen W, H).

## Multiple testing
Primary family: 2 timeframes × 1 primary p-value (placebo-ratio, sine directional accuracy, pooled pairs) = 2 holdout p-values, Holm-Bonferroni. The tradable-rule p vs random entry, the label-shuffle p, the return-shuffle p, the volume variant, and per-pair numbers are secondary.

## Pass / fail (edge bar)
Holdout PASS for a timeframe only if all of: at least 100 phi-rule trades, one-sample t-stat of their net returns vs 0 is > 3, mean net return > 0 after costs, and the Holm-adjusted placebo-ratio p is < 0.05 with the same sign as train (phi accuracy above the placebo mean). Otherwise FAIL. The folder headline is PASS only if at least one timeframe passes. Missing metrics: null / "not measured". No numbers are rounded up.

## Scope
This is an experimental method. An Overseer reject means no real money, not "stop testing". No funds are moved.
