# PREREG VR (CB-23, A5, M-0136): volume-confirmed reversal days, BTC and ETH daily, Coinbase volume, long only. BACKTEST ONLY.

Written 2026-12-06 MST (America/Denver) by Crypto Backtester. Common rules: PREREG-CB23-COMMON.md sha256 d9710fe8afda4bffa450c1b40437d28eb8dce4901bc9271fa9b9d55d9d304df6. Source: references/2026-12-06-ta-strategies-code-ready-rules.md section A5 (rule table, five controls, variants VR-V1 to VR-V9). Code at filing: code/cb23_sets.py (vr_grid, ny_days, vr_trades). Volume: Coinbase only; no other venue's volume and no taker volume.

## Primary (fixed): VR-SC default
Daily UTC bars. Climax bar: low equal to the lowest low of the last 20 days (including the bar), range > 0, close in the top third of the range, volume >= 2 x the average volume of the previous 20 days (bars t-20..t-1). No RSI filter. Entry next open; stop at the signal bar's low; exit at the open after 5 bars held (S28).

## Grid (481 configs)
VR-SC: N {10, 20, 60} x close position {upper half, top third} x m {1.5, 2, 3} x RSI {off, RSI14 < 32 (S27), RSI14 < 35 with close below open (S28)} x exit {hold 5, 10, 20; rsi = next open after RSI14 > 50, 20-bar cap} x stop {signal low, 2 x ATR14 below the fill} = 432. VR-RD: {key reversal: low below the previous low, close above the previous close and above the open; outside day: low below the previous low, high above the previous high, close above the previous high} x m {1.5, 2, 3} x exit (4) x stop (2) = 48. NY-close check: the primary on day bars closing at 17:00 America/New_York built from Coinbase 1h bars (days with a placeholder hour or under 23 hours cannot be signal days) = 1.

## Controls (all reported; T7 = shuffled-volume placebo)
1. Shuffled-volume placebo (T7): volume permuted within consecutive non-overlapping 60-day blocks per coin, rule re-run; 1,000 draws; p on pooled net mean per trade.
2. Volume-less version: the same price pattern with no volume condition; and a matched-count version (volume-less signals randomly thinned to the real count, 1,000 draws).
3. Random-entry baseline: the primary's count, hold and stop on random bars (1,000 draws); unconditional forward-return base rates at 5, 10 and 20 days (difference from the all-days average with a bootstrap interval, as S55 reports).
4. Placebo trigger: RSI14 crossing up through 30, same exits and stop.
5. VR-CONT opposite-direction control: buy high-volume wide-range up days (close > open, range >= 1.5 x ATR14, volume >= 2 x 20-day average), same exits and stop.
6. UTC close versus New York close (the "ny" grid config), reported side by side.

## Choices the sources did not make
| item | source state | fixed here |
|---|---|---|
| primary N and m | sweep only | N 20, m 2 |
| 20-day average window | not stated | the previous 20 bars, not including the signal bar |
| stop "below the signal bar's low" | no offset stated | at the low |
| rsi exit | "RSI > 50 / break of the signal bar's low" | RSI14 > 50 at a close, next open, 20-bar cap; the low break is the stop option |
| VR-RD volume and washout | the RD row names no volume or N-day low | volume m applied; no N-day low |
| "rolling 60-day windows" for the shuffle | ambiguous | consecutive non-overlapping 60-day blocks |
| VR-CONT "wide-range" | not stated | range >= 1.5 x ATR14 |
| NY day bars | rolling 24h with a 17:00 New York close | built from 1h bars with daylight-saving time; flagged days excluded as signal days |
| absorption proxy (S31) | proprietary, excerpt-only 5 ATR, 4h | NOT REGISTERED |
| short side (blow-off highs) | second report | not registered |
