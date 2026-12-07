# PREREG WT (CB-23, A3, M-0139): weekly-trend filter on the TL and CH primaries, BTC and ETH daily, long only. BACKTEST ONLY.

Written 2026-12-06 MST (America/Denver) by Crypto Backtester. Common rules: PREREG-CB23-COMMON.md sha256 d9710fe8afda4bffa450c1b40437d28eb8dce4901bc9271fa9b9d55d9d304df6. Base rules: the primaries of PREREG-TL.md and PREREG-CH.md (unchanged). Source: references/2026-12-06-ta-strategies-code-ready-rules.md section A3 (rule table, five controls, variants WT-V1 to WT-V11). Code at filing: code/cb23_sets.py (wt_grid, weekly, wt_state_daily, wt_trades).

## Primary (fixed): WT-FILTER default on the TL primary
Weekly bars from daily UTC bars, week Monday 00:00 to Sunday 24:00 UTC, complete 7-day weeks only. Weekly state long when the last closed weekly close is above its 20-week SMA. On any day the state is that of the last week closed at or before that day's close (a Sunday close sees its own week). The TL primary may open a long only on days with state long; exits are the base rule's own (exit option a). No extra lag.

## Definitions
- States: SMA or EMA of weekly closes, length {10, 20, 30, 50}: long if close > average. "combo" (S3/S19 bull-market support band): in after a weekly close above both the 20-week SMA and the 21-week EMA, out after a weekly close below both, otherwise unchanged. "struct": weekly fractal pivots (k = 2) on weekly highs and lows; long while the last two confirmed pivot highs rise and the last two confirmed pivot lows rise. "slope": 20-week EMA above its prior value.
- Exit (b): also exit at the next open after a weekly close that turns the state off. Lag 1: use the week before the last closed week.
- Sunday anchor (check): weeks Sunday 00:00 to Saturday 24:00 UTC.

## Grid (90 configs)
base {TL primary, CH primary} x state {sma10, sma20, sma30, sma50, ema10, ema20, ema30, ema50, combo, struct, slope} x exit {a, b} x lag {0, 1} = 88, plus the default state on each base with the Sunday anchor = 2.

## Controls (all reported; T7 = placebo filter)
1. Placebo filter (T7): the weekly on/off sequence block-permuted by shuffling its runs (same duty cycle and same run-length distribution), 1,000 draws, same base rule and cost; p on pooled net mean per trade.
2. Filter-only benchmark: hold while the state is long, cash otherwise, same cost.
3. Base rule without the filter (the TL and CH primaries): the filter must beat it on Block A and is reported on Block B.
4. Neutral entry: random entries under the filter with the filtered rule's trade count and the base rule's stop and exits; 1,000 draws.
5. Trade-collapse check: filtered trade count against T1 (n >= 100), stated before any return.

## Choices the sources did not make
| item | source state | fixed here |
|---|---|---|
| M-0011 as a third base | named in the source | NOT REGISTERED: M-0011 is hourly, long and short, with its own engine; the source gives a weekly state only for longs |
| "slope" EMA length | not stated | 20 weeks |
| struct state rule | "higher-high / higher-low" | both the last two pivot highs and the last two pivot lows rising |
| partial weeks | "no partial weeks" | dropped at series start and end |
| neutral-entry stop and exit | not stated | the base rule's own |
| "1,000 draws" placebo blocks | "same duty cycle and same average run length" | run shuffle (keeps every run length) |
