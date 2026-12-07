# PREREG FIB (CB-23): two Fibonacci retracement variants, FR-L0382 (ByStock 0.382) and FR-GP (golden pocket 0.618-0.65), BTC and ETH daily, long only. BACKTEST ONLY.

Written 2026-12-06 MST (America/Denver) by Crypto Backtester. Common rules: PREREG-CB23-COMMON.md sha256 d9710fe8afda4bffa450c1b40437d28eb8dce4901bc9271fa9b9d55d9d304df6. Source: references/2026-12-06-method-variants-block2.md, FR pool rows FR-L0382 (source #4, ByStock, read in full) and FR-GP (source #1, Hedonist, read in full), and the closing list of that file (items 1 and 2). Code at filing: code/cb23_sets.py (FIB_GRID, fib_a_trades, fib_gp_trades, _exit_walk).

## Primary 1 (fixed): FR-L0382 on daily bars
At each daily close t (flat): leg = the lowest low and the highest high of the last 110 daily bars (wicks, bars t-109..t), the low before the high; close > 50-day SMA of closes; leg >= 6 x ATR14; this leg (low bar, high bar) not traded before; close above the entry level. Limit buy E = H - 0.382 x leg, valid for the next daily bar only (re-placed the next day if the conditions still hold). Fill: if that bar opens at or below the stop, no trade; else if its low <= E, fill at min(open, E). Stop S = (H - 0.618 x leg) - 0.3 x ATR14 (checked on the fill bar first); target H (from the bar after the fill); time exit at the open 15 daily bars after the fill bar. One entry per leg.
Second config (descriptive sensitivity, counted in DSR): the same orders resolved on Coinbase 1h bars of the order day (fill on the first 1h bar with low <= E; an hour opening at or below S before a fill cancels), exits on 1h bars, time exit at the first 1h open 15 x 24 h after the fill.

## Primary 2 (fixed): FR-GP on daily bars, swing k = 5
Impulse = the latest confirmed fractal swing low (wick, k = 5) followed by the latest confirmed swing high H after it (L = that swing low); (H - L)/L >= 6%. Armed at the close of the swing-high confirmation bar (H's bar + 5). Ineligible if any low from the bar after H through the confirmation bar was <= the zone top. Zone top Z1 = H - 0.618 x leg, zone bottom H - 0.65 x leg, void level V = H - 0.786 x leg. Each later bar until filled: open <= V voids the setup; else low <= Z1 fills at min(open, Z1) (first touch); else high > H voids it. A newer confirmed swing high replaces the setup; setups that arise while in a trade are not taken. Stop V (checked on the fill bar first), target H, no time exit. One trade per impulse.
Grid: FR-GP with k = 3 and k = 8 (sensitivity). FIB grid total 5 configs (FR-L0382 daily, FR-L0382 1h-resolved, FR-GP k 5, 3, 8). Holm: FR-L0382 and FR-GP are two of the seven CB-23 primaries.

## Controls (all reported; T7 = random entry within 7 days)
1. Random entry (T7, source #4's control): for each real trade, a random entry time within the 7 days after it (same coin), the same stop and target distances as fractions of the entry, the same time exit (FR-L0382) or none (FR-GP); 1,000 draws; p on pooled net mean per trade.
2. Random-in-uptrend (source #1's control): the primary's trade count on random days with close > 50-day SMA, same stop and target distances; 1,000 draws.
3. Random-walk hit-rate benchmark (block-2 source #10): per trade p = d(stop) / (d(stop) + d(target)); observed win rate against the mean of p.
4. Random-level placebo (team round-2 style): the level replaced by a random fraction U(0.30, 0.70) of the leg, same stop and target geometry relative to it; 1,000 draws.

## How these differ from M-0035 to M-0037 (round-2 VARIANT-F, sha256 bec22fc426cc61ada124fde3ad5d9f376fe35540db258a2f7c3e7c801801d7bd)
| item | M-0035 / M-0036 / M-0037 (tested, failed) | FR-L0382 (new) | FR-GP (new) |
|---|---|---|---|
| bars | 4h / 1d / 1w | 1d (plus a 1h-resolved check) | 1d |
| swing / leg | ATR zigzag N = 3.0, confirmed swing low A to swing high B | lowest low and highest high of the last 110 days (wicks), low first | fractal swings k = 5 (3, 8 checked) |
| entry level | 0.618 limit | 0.382 limit | first touch of 0.618 to 0.65 |
| trend / size gate | none | close > 50-day SMA and leg >= 6 ATR14 | impulse >= 6% |
| stop | B - 0.806 leg | 0.3 ATR14 below the 0.618 level | the 0.786 level |
| target | B | leg high | prior high |
| cancel / expiry | new high, stop touched, 3 x D bars | order lives one day, re-placed while the conditions hold; time exit 15 days after the fill | void on new high or open below 0.786; no time exit |
| universe and window | 27 Coinbase coins, 2022-2026 (round 2) and ten-year lookback views | BTC and ETH, 2017-2026 | BTC and ETH, 2017-2026 |
| risk block | global cap 5 positions, cooldown, daily stop | one position per coin, 1x sleeve | same |
| controls | random-level placebo | random entry within 7 days, random-in-uptrend, random-walk benchmark, random-level | same |
| validation | round-2 gates | team gates T1-T7 plus the four-gate chain | same |
Contamination: FR-GP's zone is next to the 0.618 level that M-0036 tested on daily bars and that failed on data overlapping this window.

## Choices the sources did not make
| item | source state | fixed here |
|---|---|---|
| timeframe for FR-L0382 | measured on 4h, daily and 1h; the "15-day" exit was stated for 4h | daily primary, 1h-resolved check; 4h not registered |
| "50-day average" | type not stated | SMA of closes |
| order lifetime | not stated | one day, re-placed while the conditions hold; close must be above E |
| ATR for the stop offset and leg size | ATR (period not restated) | ATR14 Wilder, daily, at the order day |
| same-bar fill and stop/target | not stated | stop checked on the fill bar, target from the next bar |
| FR-GP swing method | not stated for daily bars (the confirm row uses fractal 5 on 15m) | fractal k = 5 on daily highs and lows |
| FR-GP "stop under 0.786" | offset not stated | at the 0.786 level |
| FR-GP time exit | none stated | none |
| "random-in-uptrend" definition | not stated | close > 50-day SMA |
| zone touched before the swing is known | not stated | setup ineligible |
