# PREREG CH (CB-23, A2, M-0131): regression-channel break and bounce, BTC and ETH daily, long only. BACKTEST ONLY.

Written 2026-12-06 MST (America/Denver) by Crypto Backtester. Common rules: PREREG-CB23-COMMON.md sha256 d9710fe8afda4bffa450c1b40437d28eb8dce4901bc9271fa9b9d55d9d304df6. Source: references/2026-12-06-ta-strategies-code-ready-rules.md section A2 (rule table, four controls, variants CH-V1 to CH-V8). Code at filing: code/cb23_sets.py (ch_grid, ch_bands, ch_trades).

## Primary (fixed): CH-REG break default
Daily, scale log, OLS line through the last N = 20 closes, band = +/- k = 2.0 x population SD of the residuals at the fitted endpoint. Entry: a close above the previous bar's upper band (margin m = 0), next open. Exit: a close below the current middle line (fitted endpoint), next open. No stop.

## Definitions
- mid[t], sd[t] from the fit over closes t-N+1..t (y = log close or close); upper = mid + k sd, lower = mid - k sd. Break: y[t] > upper[t-1] + m x ATR_y[t] (ATR_y = ATR14 / close[t] on log scale).
- Break exits: "mid" (y[t] < mid[t]); "endpt" (S13: y[t] < upper[t-1] and y[t] < mid[t-1]); "R3" (stop entry - 2 ATR14, target 3R, i.e. entry + 6 ATR14). Stop options for mid and endpt: none or entry - 2 ATR14 (ATR at the signal bar).
- Bounce: the first close at or below the lower band after a close above it (y[t] <= lower[t] and y[t-1] > lower[t-1]); entry next open; exits: after 5, 10 or 20 bars held, or "mid20" (close above the middle line, 20-bar cap); stop none or 2 ATR14.

## Grid (272 configs)
Break: N {20, 50, 100} x k {1.5, 2.0, 2.3, 2.5} x m {0, 0.25} ATR x exit/stop {mid-none, mid-2ATR, endpt-none, endpt-2ATR, R3} x scale {arith, log} = 240. Bounce: N {50, 100} x k 2 x exit {t5, t10, t20, mid20} x stop {none, 2ATR} x scale = 32.

## Controls (all reported; T7 = block-shuffled placebo)
1. Block-shuffled placebo (T7): whole bars (gap and intra-bar tuple, as in the event permutation) resampled in blocks of 20 days with replacement, per coin, rule re-run; 1,000 draws; p on pooled net mean per trade.
2. Rotated-band placebo: real band width, entry bars replaced by random bars at the same fraction of bars (break arm) or with the same distance-to-band distribution (bounce arm: random bars drawn from the same deciles of distance-to-lower-band); 1,000 draws.
3. Active matched control: close-based Donchian breakout (long on a close above the highest close of the previous n bars, out on a close below the lowest close of the previous n bars) with n in 5..200 chosen so its Block A pooled trade count is nearest the primary's (ties: smaller n); same cost.
4. Buy-and-hold with the same time in market.

## Choices the sources did not make
| item | source state | fixed here |
|---|---|---|
| primary cell | no single default | N 20, k 2.0 (S1 and S14 use 20; S12/S13 use 2), m 0, exit mid (S1), no stop (S12 used none) |
| "previous bar's upper band" | not defined between endpoint and projection | fitted endpoint of the fit ending at t-1, no projection |
| standard error (S1) vs SD of residuals | S1 says "2 standard errors" | population SD of residuals (S12, S13) for every config |
| log ATR conversion | "price at the anchor" | close at the signal bar |
| R3 exit stop distance | 2 ATR + 3R named | stop 2 ATR14 below the fill |
| break-arm time cap | none stated | none |
| bounce "or close above middle line" cap | none stated | 20 bars |
| CH-PAR pivot channel | exits for trades (a) and (c) not stated; (b) is a short | NOT REGISTERED: it cannot be coded without invented exits |
| 8h/4h | in the sweep | not registered |
| block-shuffle unit | "daily returns" | whole OHLC bars (so stops and bands stay defined) |
