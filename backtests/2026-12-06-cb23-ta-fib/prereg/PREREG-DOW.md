# PREREG DOW (CB-23, A4, M-0125): BTC/ETH Dow-style confirmation, daily and weekly, long only. BACKTEST ONLY.

Written 2026-12-06 MST (America/Denver) by Crypto Backtester. Common rules: PREREG-CB23-COMMON.md sha256 d9710fe8afda4bffa450c1b40437d28eb8dce4901bc9271fa9b9d55d9d304df6. Source: references/2026-12-06-ta-strategies-code-ready-rules.md section A4 (rule table, five controls, variants DW-V1 to DW-V6). Code at filing: code/cb23_sets.py (dow_grid, _dow_refs, dow_signals, dow_trades_both).

## Primary (fixed): DOW-CONF default
Daily closes of BTC and ETH aligned on common UTC days (from 2016-05-21). Swings: closing-price fractal pivots, k = 5. Bull reference of a coin = the price of its latest pivot high whose first later pivot low came at least 2 bars later (minimum size 0 ATR), known from that pivot low's confirmation. Bull signal (state not bull): both coins have closed above their own bull reference since the last state change, and at least one does so on this bar (the second break fires it); no time limit between the two breaks. Bear signal mirrored with bear references (latest pivot low whose first later pivot high came at least 2 bars later). Trade: long BTC and long ETH, each in its own sleeve, at the next open after a bull signal; exit both at the next open after a bear signal. No stop.

## Grid (576 configs)
swing {k3, k5, k8 closing fractals; zz3 = the round-2 VARIANT-F ATR zigzag on highs and lows with N = 3.0, sha256 bec22fc426cc61ada124fde3ad5d9f376fe35540db258a2f7c3e7c801801d7bd} x minimum retrace bars {2, 3, 5} x minimum retrace size {0, 1, 2} x ATR14 x confirmation window {none, 10, 30, 60 days} x stop {none, 3 x ATR14 below the fill} x timeframe {1d, 1w} = 576. Weekly: Monday-anchored weekly bars built from the aligned daily bars, ATR14 on weekly bars, windows converted to weeks by rounding up (2, 5, 9), fills at the next weekly open.

## Controls (all reported; T7 = shifted-ETH placebo)
1. Shifted-ETH placebo (T7): the ETH series replaced by itself shifted by a random 100 to 300 days (days outside the overlap dropped), the confirmation rule applied, BTC sleeve traded; 1,000 draws; p on the BTC sleeve's net mean per trade against the real BTC sleeve.
2. BTC-only and ETH-only versions of the same swing and signal rules (no confirmation).
3. Buy-and-hold, and a 200-day moving-average rule (long while the close is above its 200-day SMA, next-open fills) at the same cost.
4. Signals per year against T1; fewer than 100 complete trades is reported as INSUFFICIENT SAMPLE before any return.

## Choices the sources did not make
| item | source state | fixed here |
|---|---|---|
| "followed by a retrace of at least 2 days" | wording only | the first pivot low after the pivot high, at least d bars later |
| which secondary-reaction high | "most recent" | the latest qualifying pivot high, by pivot index, known from the confirming low |
| a stopped trade | sources have no stop | no re-entry until the next bull signal |
| which coin is traded | sources discuss BTC with ETH | both sleeves on the joint signal |
| start state | not stated | unknown: the first signal of either kind may fire |
| "no limit" window | the sources state none | since the last state change |
| does the first break have to hold | not stated | no |
| weekly window units | days | weeks, rounded up |
