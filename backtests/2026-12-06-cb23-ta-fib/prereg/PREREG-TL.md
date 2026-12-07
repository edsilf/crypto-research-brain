# PREREG TL (CB-23, A1, M-0128): trendline break and bounce, BTC and ETH daily, long only. BACKTEST ONLY.

Written 2026-12-06 MST (America/Denver) by Crypto Backtester. Common rules: PREREG-CB23-COMMON.md sha256 d9710fe8afda4bffa450c1b40437d28eb8dce4901bc9271fa9b9d55d9d304df6. Source: references/2026-12-06-ta-strategies-code-ready-rules.md section A1 (rule table, grid, four placebos, 13 source variants TL-V1 to TL-V13). Code at filing: code/cb23_tl.py and code/cb23_sets.py (tl_grid, tl_signals, tl_trades); the CODE LOCK governs.

## Primary (fixed): TL-BREAK default
Daily bars, scale log, fractal pivots k = 5 on highs (line) and lows (stop, exit line), 2-point falling line through the two most recent confirmed pivot highs (later lower), break = a close above the line (m = 0, 1 confirming close), entry next open, stop = last confirmed pivot low - 0.25 x ATR14 (Wilder), exit = close below the line through the last two confirmed pivot lows (next open), or stop, or 60 bars held.

## Definitions
- Pivot high at i: high[i] strictly above the k later bars and at least the k earlier bars (ties: the earlier bar wins); known at the close of i + k. Pivot source "close" uses closes for both.
- 2-point line valid from the confirmation of the later pivot; dead if any close after the later pivot was above it before it became known; dead after a close above it that is not a break close (by margin m x ATR_y) or after a failed confirmation; one attempt per line. ATR_y = ATR14 in price units (arith) or ATR14 / price of the later anchor (log).
- 3-touch line (touches = 3): chosen at each pivot confirmation among pairs of confirmed pivot highs within 200 bars, falling, with at least 3 separate touches (|pivot - line| <= tol x ATR_y; touches under 3 bars apart merge), last touch at least 15 bars after the first anchor, at most 20% of closes between first anchor and last touch beyond line + tol x ATR_y, and no such close after the last touch; preference: latest last touch, then more touches, then earliest anchor. Closes within tol of the line are tolerated; a break close is above line + max(m, tol) x ATR_y.
- Exits: "line" (as primary), "cap60" (stop or 60 bars), "2R"/"3R" (target entry + R x (entry - stop), stop, 60 bars), "anchor" (target = price of the first anchor pivot; trade skipped unless reward/risk is in [1, 5] (S6); stop; 60 bars).
- Bounce arm: rising 3-touch support line through pivot lows (same selection rules, mirrored); trigger bar: low within tol x ATR_y of the line (or below it), close above the line and above the open; entry next open; stop = line price at the trigger - (tol + 0.5) x ATR14; target 2R; 60 bars; line dead after a close below it by more than 0.5 x ATR_y.

## Grid (1,479 configs, all counted in DSR)
Break arm: k {3, 5, 8} x pivot source {high/low, close} x line {2-point; 3-touch with tol {0.25, 0.5, 1.0} ATR} x m {0, 0.25, 0.5} ATR x confirm closes {1, 2} x exit {line, cap60, 2R, 3R, anchor} x scale {arith, log} = 360 + 1,080. The source's "2,160 cells" counts tol three times for 2-point lines, where tol has no role; 1,440 are distinct. Bounce arm: k {3, 5, 8} x source {high/low, close} x tol {0.25, 0.5, 1.0} x scale {arith, log} = 36. Swing-window sensitivity (placebo 4 of the source): the primary with k = 4, 6, 7 = 3 (k = 3, 5 are already in the grid).

## Controls (all reported; T7 = random-line placebo)
1. Random-line placebo (T7): pivot times replaced by random bars per coin (same number of pivots, at least k + 1 bars apart, prices taken at those bars from the same source), same break, stop and exit rules; 1,000 draws; p = (1 + #{placebo pooled net mean per trade >= real}) / 1,001.
2. Parallel-offset placebo: every real line shifted by a random U(0.5, 2) x ATR14 at the later anchor, sign random, same slope and anchors; 1,000 draws.
3. Random entry: the primary's trade count per coin, entries on random bars not within 5 bars of a real signal, same stop and exit rules; 1,000 draws; plus time-in-market-matched buy-and-hold (random holding stretches of the same lengths).
4. Swing-window table k = 3, 4, 5, 6, 7, side by side.

## Choices the sources did not make (proposals, fixed here)
| item | source state | fixed here |
|---|---|---|
| primary cell | defaults given for pivot and line only; m, confirm, exit have no stated default | m 0, 1 close, exit "line" (S1's exit), log, high/low pivots (table default; S1 itself uses closes, which is the "close" grid cell) |
| stop | structure vs 2 ATR named as a sweep but not in the 2,160 count | structure stop only |
| time cap | {20, 30, 60} not in the 2,160 count | 60 bars on every exit option (S1) |
| angle limit, body filter, depth filter, min_gap, span | listed but outside the 2,160 count; S6's max angle not read | no angle, body or depth filter; min_gap 3, span 15, lookback 200, max violation 20% (S7) |
| S6 "no close beyond the line since the first anchor" vs S7 "at most 20% of bars violate" | conflict | S7 between first anchor and last touch; no violation after the last touch |
| 3-touch line selection | not stated | latest last touch, then most touches, then earliest anchor |
| log-scale ATR conversion | "price at the anchor" | price of the later anchor |
| anchor target R:R | S6 min 1 max 5 | trades outside [1, 5] skipped |
| exit-line slope | S1 says the line through the last two swing lows | used whatever its slope |
| bounce repeats, bounce time cap | not stated | any trigger while the line lives and the coin is flat; 60 bars |
| parallel-offset sign | not stated | random sign |
| 4h timeframe | in the sweep | not registered (daily only) |
