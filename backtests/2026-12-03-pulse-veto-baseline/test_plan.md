# Test plan (PRE-REGISTERED, written 2026-12-03 (file mtime is authoritative; clock-time typed in error and corrected, see deviations.md) before any outcome was computed; do not edit — log deviations in deviations.md)

## Question
Per CFO/the Owner scope: pulse signals are VETO-ONLY flags, never entries. Do burst / clockwork-gap / Hawkes-intensity / concentration conditions in public BTC and ETH trade flow precede WORSE short-term outcomes (larger adverse moves, higher volatility) than matched random windows? If yes, vetoing entries during those conditions would help. No long-entry strategy is built or reported; the "baseline entry" below exists only to price a veto.

## Source notes
2026-12-03-batch-03-pulse-theories.md, pulse-inter-trade-gaps.md, pulse-hawkes-intensity.md (Researcher, 2026-12-03).

## Data
Kraken spot public trades (never Binance): XBTUSD (XXBTZUSD) and ETHUSD (XETHZUSD), `GET https://api.kraken.com/0/public/Trades?pair=<P>&since=<ns>&count=1000`, fields price, volume, time(s), side b/s = TAKER (aggressor) side. Range requested: 2026-10-30 00:00 UTC to 2026-12-03 23:59:59 UTC (35 UTC days; shorter if a day fails to fetch—stated in results). Rerun: `./run.sh` (fetches missing days, runs everything).
Pre-processing: trades with identical (timestamp, side) are merged into one "aggressor order" (a sweep through several resting orders is one decision by one taker); size = summed volume; price = volume-weighted. This reduces the Kraken timestamp-batching artifact (zero gaps).

## Split
Chronological by time: first 70% of the time span = in-sample (all thresholds/parameters chosen here); last 30% = holdout, run once with frozen parameters after the in-sample run is saved. Walk-forward check inside in-sample: thresholds fit on first 50% of the span, tested on the 50-70% segment (reported, not used for choice).

## Decision grid, fills, no lookahead
Decision times every 10 s. Condition features use only aggressor orders with time <= t (trailing windows). Hypothetical entry fill = price of the first aggressor order at or after t+1 s (1 s latency). Forward outcomes are measured from that fill.

## Conditions (flags) and parameter grid (tuned in-sample only)
Common: rate-type features are divided by the trailing-24h mean rate of the same quantity (clock/regime normaliser; needs >=24h of history, so the first UTC day is warm-up and excluded from all stats).
1. BUY_BURST(W,q): count of BUY-aggressor orders in last W s, normalised, >= in-sample quantile q AND buy share of orders in the window >= 0.65. W in {30,60,300} s; q in {0.90,0.95,0.99}.
2. SELL_BURST(W,q): mirror image (sell share >= 0.65). Control for "is it the buy side or just a burst".
3. ANY_BURST(W,q): total order count normalised >= quantile q (no side condition). The "random-side burst" control.
4. CLOCKWORK(N,q): coefficient of variation of the gaps between the last N aggressor orders (N in {50,100,200}), requires >= N orders in the last 600 s; flag if CV <= in-sample (1-q) quantile, q in {0.90,0.95,0.99}.
5. HAWKES_INTENSITY(tau,q): exponential-kernel self-excitation intensity  lam(t)=sum_i exp(-(t-t_i)/tau) over all aggressor orders, tau in {10,30} s, normalised by the trailing-24h mean order rate times tau; flag if >= quantile q. (Fixed kernel, no per-window fit; descriptive branching ratio is reported separately, see below.)
6. CONCENTRATION(W,q): largest single aggressor order's share of volume in the last W s (W in {60,300}), computed only when >= 20 orders in the window; flag if >= in-sample quantile q.
Selection rule per condition and asset: the configuration with the highest in-sample Welch t-stat for "flagged MAE5 worse than matched random" among configurations with >= 100 declustered flagged events. Chosen configuration is frozen for holdout.

## Outcomes
From fill price p0: forward 5-min and 15-min horizon (H=300 s, 900 s) metrics from aggressor-order prices:
- MAE_H = min(price in (fill, fill+H]) / p0 - 1  (gross; more negative = worse for a long). PRIMARY: MAE_5min.
- RANGE_H = (max-min)/p0 over the same window (volatility proxy). SECONDARY.
- RET_H = price at fill+H / p0 - 1, NET of costs (below). SECONDARY.

## Costs
10 bps fee + 5 bps slippage on every fill = 15 bps per side, 30 bps round trip, applied to all RET (net) figures. MAE/RANGE are gross price moves.

## Declustering
Flagged decisions are declustered: after a flagged event is taken, the next flagged event must be >= 15 min later. The unflagged comparison pool is the 15-min grid of decision times that are not flagged.

## Baselines / tests
(a) Matched-random baseline: for each declustered flagged event draw one random unflagged decision from the same UTC hour-of-day (matched count); 2000 repetitions; p = share of repetitions whose mean outcome is as bad or worse than flagged (permutation p, one-sided toward "worse").
(b) Vol-matched baseline: same, additionally matched on trailing-5-min realised range decile.
(c) Welch t-stat of flagged vs unflagged-grid outcomes (per-event).
(d) Buy-and-hold over the same period reported for context (net of one round trip) - not a comparator for veto outcomes.
(e) Descriptive Hawkes check: per UTC day, count-statistics branching-ratio estimator (Hardiman-Bouchaud) n_hat = 1 - 1/sqrt(Fano factor) of order counts in 60-s bins (plus 10-s bins), BUY and SELL separately; reported as descriptive only, with the Filimonov-Sornette spurious-criticality caveat.

## Veto evaluation (not a strategy)
Reference set: every declustered 15-min-grid decision as a hypothetical long, 15-min hold, net of 30 bps. Report mean net RET_15 of all, of kept (unflagged), of vetoed (flagged), and the difference, with bootstrap 95% CI.

## Pass criteria (edge bar, applied in-sample AND holdout, per condition x asset)
A flag "passes as a veto" only if: >= 100 declustered flagged events AND Welch t-stat > 3 for worse MAE_5min than unflagged AND matched-random permutation p < 0.01 (and vol-matched p < 0.05) in the HOLDOUT. Otherwise FAIL. 12 holdout tests (6 conditions x 2 assets): Bonferroni-adjusted p also reported. Anything with <100 events is "insufficient sample".

## Known risks stated up front
Volatility clustering (high activity precedes high volatility mechanically) - this is why the vol-matched baseline exists. Kraken timestamp resolution; single venue; 35 days is short and one regime; thresholds are in-sample-selected.
