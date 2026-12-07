# How results change with market conditions — rising, sideways and falling markets

Written Dec 5, 2026, ~12:55 PM MST, for the Owner. Descriptive analysis of finished backtests only. No backtest was re-run, nothing under `backtests/` was changed, and no trades were placed.

**Read this first.** The market-mood labels below come from trailing price data (the past 90 days) or from calendar eras picked with hindsight. They describe what happened. They are not a signal and can't tell you ahead of time which mood the market is in. Train and holdout trades are pooled to get bigger counts. Any cell with fewer than 30 trades is marked "too few to judge".

## The rule (written down before any results were looked at, at 12:47 PM MST; also in `REGIME-RULE.md`)

Descriptive analysis only. Not a signal, not a gate, no trades. No backtest was re-run; only existing outputs under backtests/ were read.

## View 1: trailing 90-day mood of the coin itself
- Price source: raw/history10y/1d/<COIN>.parquet (Coinbase daily closes, same 10-year set the backtests use). Placeholder bars dropped.
- For coin C on UTC day D: R = close(D-1) / close(D-91) - 1 (closes up to the day BEFORE D, so the label was knowable at the time).
- Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%.
- First 91 days of a coin's history: "Unlabeled" (left out of regime tables, counted separately).
- A trade gets the label of its own coin on its entry day. Weekly multi-coin books (xs-momentum, ETH/BTC rotation) use BTC's label for that week.
- Buy-and-hold comparison: each coin's own daily return on the days carrying each label.

## View 2: calendar eras (hindsight boundaries, by entry date, UTC)
- 2017 bull: 2017-01-01 .. 2017-12-17
- 2018 bear: 2017-12-18 .. 2018-12-15
- 2019-20 chop: 2018-12-16 .. 2020-09-30
- 2020-21 bull: 2020-10-01 .. 2021-11-10
- 2022 bear: 2021-11-11 .. 2022-11-21
- 2023-24 recovery: 2022-11-22 .. 2024-12-31
- 2025-26: 2025-01-01 .. end of data

## Cost views (per trade, on the trade's own size)
- Gross: no costs.
- Net (Kraken): the cost the backtest itself charged (Kraken taker + measured spread, ~1.6% round trip on the main row; Dec 3 screens use their own PF row).
- "Binance.US-like": gross minus 0.10% round trip (BUS_TT is ~0.07-0.10% for BTC/ETH/SOL per COST-RULE amendments; 0.10% used as a round upper figure).
- Zero fees: same as gross.

## Totals
- Per-trade mean = average of each trade's return on its own position size.
- Regime total = trades in that regime compounded on account equity (trade P&L / equity at entry), as if only those trades happened. Overlaps are ignored, so totals are a rough guide; per-trade means are the cleaner comparison.
- Cells with fewer than 30 trades are marked "too few to judge".
- Win rate = share of trades that made money after Kraken costs.


## Short answers to the Owner's questions

**1. Was it the crashes or the fees?** Mostly the fees. For the five families that ran a real $1,000 account (four-mood, phi, pulse, Winter cycle and S1/S2), the trades before fees added up to small positives in every mood: about +516 account-% in rising stretches, +122% in sideways and +173% in falling, all summed across strategies. Kraken costs on those same trades came to about 5,590%, roughly seven times the market result. Each round trip cost about 1.6%, while the typical trade only made 0.0% to +0.6% before fees. Of the 100 strategy-and-mood cells with enough trades, 44 were positive before fees and negative after them, and only 10 stayed positive after Kraken fees. At a Binance.US-like fee of about 0.10% per round trip, 45 of the 100 would be positive (chart 11, chart 12).

The Owner is partly right, though. The calendar view (chart 10) shows the real crash years hurt even before fees. In the 2022 bear, only 1 of 19 strategies was positive before fees, and in 2025–26 only 5 of 29 were. In the 2020–21 bull it was 14 of 17, and in the 2023–24 recovery 21 of 28. Even in those good years, the middle result after fees was still a loss: about −0.8% per trade in 2020–21 and −1.4% in 2023–24. So crashes made things worse, but fees alone would have sunk most of these ideas in any market.

**2. What did best in rising markets?** After Kraken fees, with at least 30 trades:
- Coinbase premium: +11.4% per trade (61 trades)
- Pulse volume-spike, daily: +4.1% (47)
- SOL DEX volume: +3.2% (37)
- Weekly cross-section momentum: +3.1% (288)
- Stablecoin supply growth: +1.9% (490)

Everything else lost money after fees in rising stretches. Several were positive before fees: phi-nest +1.3%, Winter strong-cycle +1.0%, Pulse quiet-loud 4h +1.0%, S1 wide/slow +0.8% and S2 weekly +0.7%.

One caution: the Dec 3 screens are long-only holds of 1–5 weeks, so in a rising market they mostly ride the market. Coinbase premium made +13.0% before fees, and a random entry held for the same length in the same mood made about +13.9%. For stablecoin supply it was +3.6% against +3.7% random, so neither added much beyond holding. SOL DEX volume, at +4.8% against +2.0% random, is the only one that looks better than holding, and it has just 37 trades. For reference, holding BTC through rising stretches gained about +39% per 90 days, and holding all 27 coins about +21%.

**3. What did best in sideways markets?**
- Winter cycle WC-1d-200-PHI-FULL: +2.7% per trade after fees, but on only 31 trades, which is borderline
- Pulse volume-spike, daily: +2.0% (38)
- S2 ranked every other Sunday (V5): +0.15% (122)

Stablecoin supply growth came out flat after fees (−0.04%, 240 trades). Before fees it made +1.6% per trade, while a random hold of the same length in sideways stretches made about 0%. That's one of the few places something seems to be doing better than just the market drift. Holding BTC through sideways stretches gained about +4.6% per 90 days.

**4. Which ideas were positive before fees and lost only because of costs?** Taking everything that was positive before fees across all moods, with at least 100 trades:

| idea | before fees | after Kraken fees | at ~0.10% fee |
|---|---:|---:|---:|
| S1 wide/slow (V3) | +0.63% (t 4.4) | −1.01% | +0.53% |
| S1 trend+momentum | +0.35% (t 3.4) | −1.29% | +0.25% |
| S1 + range filter | +0.23% (t 3.9) | −1.41% | +0.13% |
| S1 fee cap (V4) | +0.27% (t 2.9) | −1.37% | +0.17% |
| Four-mood calm leg | +0.40% (t 2.4) | −1.25% | +0.30% |
| S2 weekly momentum and S2 + range filter | +0.49% and +0.64% | about −1.0% to −1.2% | about +0.4% to +0.5% |
| Winter PHI-FULL | +0.55% | −1.10% | +0.45% |
| Phi-nest 4h | +0.49% | −1.16% | +0.39% |
| MSTR filing | +0.22% | −1.43% | +0.12% |
| Pulse volume-spike 4h | +0.18% | −1.46% | +0.08% |
| Phi time-rule 4h | +0.13% | −1.52% | +0.03% |
| Weekly cross-section momentum | +0.93% | about 0 at its 0.8% cost | +0.83% |

The ones with t above about 2 (the S1 family and the four-mood calm leg) look like more than noise before fees. Two things to keep in mind:
- The S1/V family was picked after the team had already seen 2025–26, so it isn't a clean test.
- Most of these gains are under half a percent per trade. That's thin enough that a slightly worse fill would erase it.

Two ideas stayed positive even after Kraken fees: Pulse volume-spike daily (+1.8% per trade, 130 trades, but it didn't hold up in the holdout) and stablecoin supply growth (+1.1%, 880 trades).

Phi swing designs, Pulse divergence, Fear & Greed, the 15-minute reversal and the four-mood range/nervous legs were flat or negative even before fees, in every mood. Those don't seem to have worked whatever the market did.

## Recurring buys and buy-and-hold by mood (chart 16, `tables/dca_by_regime.csv`)
Monthly buys (M1), twice-monthly (M2), every-other-Friday (B1) and a lump sum (C3) all made essentially all their money in rising stretches. They gave some back in sideways and falling stretches, and fees barely matter for them. Over ten years, M1 on BTC gained about +$15.0k in rising stretches, −$1.6k in sideways and −$8.2k in falling. Lump sum on BTC did the same with bigger swings: +$160k, −$17k and −$86k.

One thing to know about the trailing label: "Falling" days come right after a big 90-day drop, and coins were roughly flat on average after that point. Across all 27 coins it averaged +1.7% per 90 days, BTC −2.5% and SOL −8.2%. So a trailing "falling" label isn't the same as being in the middle of a crash. The calendar eras capture the crashes better.

## Charts (`findings/market-regimes/charts/`)
1. `01_regime_timeline_btc.png`: BTC price with mood shading and era lines
2. `02`–`07_bars_*.png`: one chart per family, before vs after fees per trade, by mood
3. `08_heatmap_net_by_mood.png` and `09_heatmap_gross_by_mood.png`: strategies × moods, after and before fees
4. `10_heatmap_gross_by_era.png`: strategies × calendar eras, before fees
5. `11_fee_drag_all_strategies.png`: before fees vs ~0.10% fee vs Kraken fee, per strategy
6. `12_fees_vs_market_by_family.png`: market result in each mood vs fees paid, per family
7. `13`–`15_equity_best_*.png`: $1,000 in the strongest-before-fees books, one chart per mood, against BTC held on the same days
8. `16_buyhold_and_dca_by_mood.png`: buy-and-hold and recurring buys by mood

## Calendar eras, per trade before fees / after Kraken fees (% per trade, cells with at least 30 trades)
| strategy | 2017 bull | 2018 bear | 2019-20 chop | 2020-21 bull | 2022 bear | 2023-24 recovery | 2025-26 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 15-min reversal | — | — | — | — | — | +0.00 / -1.62 | +0.00 / -1.62 |
| Coinbase premium | — | — | +18.73 / +17.08 | — | — | +7.08 / +5.43 | -3.26 / -4.91 |
| Cross-section momentum (weekly) | — | — | +1.37 / +0.51 | +5.46 / +4.54 | -3.46 / -4.42 | +2.14 / +1.19 | -0.80 / -1.73 |
| Fear & Greed extreme fear | — | — | -1.20 / -2.84 | — | -11.63 / -13.26 | — | -4.37 / -6.00 |
| Four-mood calm leg | +1.64 / -0.02 | — | +1.02 / -0.64 | +0.15 / -1.49 | -0.54 / -2.17 | +0.28 / -1.36 | -0.41 / -2.05 |
| Four-mood full switcher | +1.03 / -0.62 | +0.38 / -1.26 | +0.05 / -1.60 | -0.16 / -1.80 | -0.65 / -2.28 | -0.25 / -1.89 | -0.15 / -1.79 |
| Four-mood range leg | — | -0.03 / -1.66 | -0.31 / -1.95 | +0.16 / -1.49 | -0.26 / -1.90 | -0.40 / -2.03 | -0.27 / -1.90 |
| Liquidation proxy | — | -1.17 / -2.81 | -0.47 / -2.11 | +1.48 / -0.16 | -1.28 / -2.91 | +0.39 / -1.24 | -0.30 / -1.93 |
| MSTR purchase filing | — | — | — | — | — | +1.81 / +0.16 | -0.10 / -1.75 |
| PHI-CONF-4h | — | — | — | — | — | -0.57 / -2.21 | +0.38 / -1.27 |
| PHI-NEST-4h | — | — | — | — | — | +0.12 / -1.53 | -1.37 / -3.01 |
| PHI-SWING-4h-S | — | — | +0.13 / -1.50 | +0.07 / -1.57 | -0.28 / -1.92 | -0.27 / -1.91 | -0.83 / -2.48 |
| PHI-SWING-4h-T | — | -2.09 / -3.72 | +0.83 / -0.81 | -1.07 / -2.70 | -1.56 / -3.19 | +0.80 / -0.85 | -0.19 / -1.85 |
| PHI-TIME-1d | — | — | -5.49 / -7.07 | +8.99 / +7.28 | -5.97 / -7.57 | +0.27 / -1.39 | -3.82 / -5.44 |
| PHI-TIME-4h | +1.49 / -0.15 | -0.17 / -1.81 | +0.80 / -0.85 | +0.74 / -0.91 | -0.47 / -2.11 | +0.24 / -1.41 | -0.01 / -1.67 |
| PULSE-DV-1d | — | — | — | — | -3.85 / -5.46 | -1.42 / -3.05 | -2.22 / -3.86 |
| PULSE-DV-4h | — | — | +1.65 / +0.01 | +1.09 / -0.56 | -0.94 / -2.58 | +0.23 / -1.41 | -0.94 / -2.58 |
| PULSE-QL-4h | — | — | -0.69 / -2.33 | — | — | +0.66 / -0.98 | -1.61 / -3.26 |
| PULSE-VS-1d | — | — | — | — | — | +9.45 / +7.74 | -1.71 / -3.36 |
| PULSE-VS-4h | +3.56 / +1.90 | — | +0.51 / -1.13 | +0.82 / -0.82 | -1.53 / -3.15 | +0.61 / -1.03 | -0.17 / -1.82 |
| S1 + range filter | +0.34 / -1.31 | +0.70 / -0.93 | +0.30 / -1.34 | +0.27 / -1.38 | -0.10 / -1.74 | +0.03 / -1.60 | +0.11 / -1.53 |
| S1 trend+momentum | +0.28 / -1.36 | +0.47 / -1.18 | +0.30 / -1.35 | — | — | — | — |
| S2 + range filter | — | — | — | — | -0.78 / -2.42 | +1.90 / +0.24 | -0.35 / -2.00 |
| S2 weekly momentum | — | — | — | — | -1.02 / -2.65 | +2.30 / +0.64 | -0.86 / -2.51 |
| SOL DEX volume | — | — | — | — | — | +7.14 / +5.54 | +0.07 / -1.53 |
| Stablecoin supply growth | — | — | +4.15 / +2.52 | +7.64 / +6.01 | -6.60 / -8.22 | +3.34 / +1.71 | +0.03 / -1.60 |
| V1 S1 short-only | -0.51 / -2.15 | +0.45 / -1.19 | +0.06 / -1.58 | — | — | +0.08 / -1.57 | — |
| V2 S1 skip small targets | -0.08 / -1.72 | -0.47 / -2.11 | -0.21 / -1.85 | — | — | — | — |
| V3 S1 wide/slow | +0.94 / -0.71 | +0.43 / -1.21 | +0.40 / -1.24 | — | — | -0.10 / -1.75 | — |
| V4 S1 fee cap | +0.32 / -1.32 | +0.24 / -1.40 | +0.04 / -1.60 | — | — | — | — |
| V5 S2 biweekly | — | — | — | — | -2.56 / -4.18 | +3.80 / +2.13 | -2.55 / -4.18 |
| V6 short-only + skip small | -1.45 / -3.10 | -0.23 / -1.88 | -0.60 / -2.25 | -0.15 / -1.79 | — | — | — |
| WC-1d-200-PHI-FULL | — | — | — | +1.93 / +0.26 | — | — | -3.21 / -4.81 |
| WC-1d-200-PHI-HALF | — | — | — | +2.39 / +0.71 | — | — | -2.81 / -4.41 |
| WC-1d-200-STRONG-HALF | — | -0.29 / -1.93 | +3.06 / +1.39 | +3.65 / +1.98 | +0.16 / -1.48 | -0.30 / -1.95 | -1.16 / -2.81 |

## Full tables by mood

### Rising stretches — every strategy, best to worst after Kraken fees

| strategy | family | trades | before fees, avg/trade | after Kraken fees, avg/trade | at ~0.10% fee, avg/trade | win rate after fees | account total before → after fees | fees as share of gross profit | note |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| Coinbase premium | Dec 3 screens | 61 | +13.05% | +11.40% | +12.95% | 36% | n/a (unsized screen) | 13% |  |
| PULSE-VS-1d | Pulse / volume ideas | 47 | +5.82% | +4.13% | +5.72% | 51% | +7.3% → +4.9% | 33% |  |
| SOL DEX volume | Dec 3 screens | 37 | +4.80% | +3.21% | +4.71% | 54% | n/a (unsized screen) | 33% |  |
| Cross-section momentum (weekly) | Dec 3 screens | 288 | +4.01% | +3.10% | +3.91% | 52% | n/a (unsized screen) | 23% |  |
| Stablecoin supply growth | Dec 3 screens | 490 | +3.57% | +1.95% | +3.47% | 43% | n/a (unsized screen) | 46% |  |
| PHI-NEST-4h | Golden-ratio (phi) designs | 56 | +1.34% | -0.32% | +1.24% | 41% | +2.1% → -6.5% | 412% |  |
| PULSE-QL-4h | Pulse / volume ideas | 57 | +0.98% | -0.67% | +0.88% | 47% | +4.8% → -4.7% | 198% |  |
| WC-1d-200-STRONG-HALF | D. Winter cycle rules (interim) | 341 | +0.98% | -0.68% | +0.88% | 24% | +33.3% → -23.1% | 169% |  |
| MSTR purchase filing | Dec 3 screens | 108 | +0.82% | -0.82% | +0.72% | 24% | n/a (unsized screen) | 200% |  |
| V3 S1 wide/slow | S1/S2 lookback (ten-year) | 827 | +0.81% | -0.84% | +0.71% | 37% | +219.6% → -85.7% | 139% |  |
| S2 weekly momentum | S1/S2 lookback (ten-year) | 269 | +0.74% | -0.91% | +0.64% | 35% | +7.5% → -9.9% | 232% |  |
| Four-mood calm leg | Four-mood (regime switching) | 183 | +0.52% | -1.12% | +0.42% | 26% | +28.9% → -54.1% | 287% |  |
| PULSE-VS-4h | Pulse / volume ideas | 277 | +0.45% | -1.19% | +0.35% | 42% | +5.9% → -29.8% | 602% |  |
| S1 trend+momentum | S1/S2 lookback (ten-year) | 841 | +0.40% | -1.24% | +0.30% | 45% | +107.0% → -201.5% | 288% |  |
| V4 S1 fee cap | S1/S2 lookback (ten-year) | 968 | +0.34% | -1.30% | +0.24% | 46% | +25.8% → -69.9% | 371% |  |
| V5 S2 biweekly | S1/S2 lookback (ten-year) | 150 | +0.24% | -1.41% | +0.14% | 35% | +4.6% → -5.4% | 217% |  |
| S1 + range filter | Four-mood (regime switching) | 880 | +0.23% | -1.41% | +0.13% | 40% | +62.7% → -330.2% | 627% |  |
| Liquidation proxy | Dec 3 screens | 418 | +0.04% | -1.59% | -0.06% | 29% | n/a (unsized screen) | >10× gross |  |
| Four-mood full switcher | Four-mood (regime switching) | 335 | +0.03% | -1.61% | -0.07% | 23% | +17.1% → -134.0% | 883% |  |
| 15-min reversal | Dec 3 screens | 58084 | -0.00% | -1.63% | -0.10% | 0% | n/a (unsized screen) | gross ≤ 0 |  |
| PHI-TIME-4h | Golden-ratio (phi) designs | 706 | -0.03% | -1.67% | -0.12% | 37% | -2.9% → -102.4% | gross ≤ 0 |  |
| V2 S1 skip small targets | S1/S2 lookback (ten-year) | 681 | -0.15% | -1.79% | -0.25% | 40% | +6.5% → -118.4% | >10× gross |  |
| V1 S1 short-only | S1/S2 lookback (ten-year) | 433 | -0.19% | -1.83% | -0.29% | 43% | +27.6% → -109.9% | 498% |  |
| PHI-CONF-4h | Golden-ratio (phi) designs | 49 | -0.22% | -1.87% | -0.32% | 41% | +0.8% → -6.3% | 915% |  |
| PHI-SWING-4h-T | Golden-ratio (phi) designs | 297 | -0.22% | -1.87% | -0.32% | 38% | +3.0% → -44.0% | >10× gross |  |
| S2 + range filter | Four-mood (regime switching) | 84 | -0.24% | -1.88% | -0.34% | 37% | +0.0% → -5.5% | >10× gross |  |
| Four-mood range leg | Four-mood (regime switching) | 156 | -0.32% | -1.96% | -0.42% | 15% | -13.8% → -95.5% | gross ≤ 0 |  |
| V6 short-only + skip small | S1/S2 lookback (ten-year) | 659 | -0.35% | -1.99% | -0.45% | 39% | +0.1% → -119.5% | >10× gross |  |
| PULSE-DV-4h | Pulse / volume ideas | 276 | -0.44% | -2.08% | -0.54% | 32% | -15.4% → -55.5% | gross ≤ 0 |  |
| PULSE-DV-1d | Pulse / volume ideas | 53 | -0.55% | -2.19% | -0.65% | 42% | -1.2% → -3.9% | gross ≤ 0 |  |
| PHI-SWING-4h-S | Golden-ratio (phi) designs | 160 | -0.56% | -2.20% | -0.66% | 38% | -3.7% → -31.1% | gross ≤ 0 |  |
| Four-mood nervous leg | Four-mood (regime switching) | 56 | -0.62% | -2.26% | -0.72% | 27% | -2.8% → -13.7% | gross ≤ 0 |  |
| PHI-TIME-1d | Golden-ratio (phi) designs | 145 | -2.55% | -4.17% | -2.65% | 34% | -6.9% → -14.1% | gross ≤ 0 |  |
| Fear & Greed extreme fear | Dec 3 screens | 33 | -5.03% | -6.65% | -5.13% | 24% | n/a (unsized screen) | gross ≤ 0 |  |
| Hash ribbons | Dec 3 screens | 5 | +26.45% | +24.80% | +26.34% | 40% | n/a (unsized screen) | 6% | too few to judge |
| WC-1d-200-AMP-HALF | D. Winter cycle rules (interim) | 13 | +2.67% | +1.01% | +2.57% | 54% | +3.5% → +1.3% | 62% | too few to judge |
| PHI-SWING-4h-ST | Golden-ratio (phi) designs | 22 | +0.47% | -1.18% | +0.37% | 41% | +0.9% → -3.0% | 438% | too few to judge |
| WC-1d-200-PHI-HALF | D. Winter cycle rules (interim) | 23 | -0.17% | -1.79% | -0.27% | 26% | -0.4% → -4.1% | gross ≤ 0 | too few to judge |
| WC-1d-200-PHI-FULL | D. Winter cycle rules (interim) | 23 | -1.33% | -2.95% | -1.43% | 22% | -3.1% → -6.8% | gross ≤ 0 | too few to judge |
| WC-1d-200-PV-HALF | D. Winter cycle rules (interim) | 2 | -3.63% | -5.26% | -3.73% | 0% | -0.7% → -1.1% | gross ≤ 0 | too few to judge |
| PULSE-QL-1d | Pulse / volume ideas | 7 | -8.21% | -9.79% | -8.31% | 29% | -1.0% → -1.4% | gross ≤ 0 | too few to judge |

### Sideways stretches — every strategy, best to worst after Kraken fees

| strategy | family | trades | before fees, avg/trade | after Kraken fees, avg/trade | at ~0.10% fee, avg/trade | win rate after fees | account total before → after fees | fees as share of gross profit | note |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| WC-1d-200-PHI-FULL | D. Winter cycle rules (interim) | 31 | +4.42% | +2.72% | +4.32% | 35% | +13.7% → +8.4% | 38% |  |
| PULSE-VS-1d | Pulse / volume ideas | 38 | +3.65% | +1.97% | +3.55% | 53% | +7.4% → +4.7% | 37% |  |
| V5 S2 biweekly | S1/S2 lookback (ten-year) | 122 | +1.81% | +0.15% | +1.71% | 34% | +14.1% → +4.0% | 72% |  |
| Stablecoin supply growth | Dec 3 screens | 240 | +1.58% | -0.04% | +1.49% | 41% | n/a (unsized screen) | 103% |  |
| Coinbase premium | Dec 3 screens | 71 | +0.91% | -0.74% | +0.81% | 24% | n/a (unsized screen) | 181% |  |
| PHI-NEST-4h | Golden-ratio (phi) designs | 33 | +0.67% | -0.98% | +0.57% | 36% | -0.1% → -7.9% | gross ≤ 0 |  |
| S2 weekly momentum | S1/S2 lookback (ten-year) | 221 | +0.60% | -1.05% | +0.50% | 30% | +9.6% → -8.7% | 191% |  |
| V3 S1 wide/slow | S1/S2 lookback (ten-year) | 331 | +0.45% | -1.19% | +0.35% | 32% | +43.4% → -146.8% | 438% |  |
| PHI-TIME-4h | Golden-ratio (phi) designs | 603 | +0.40% | -1.25% | +0.30% | 38% | +15.2% → -104.3% | 785% |  |
| Four-mood calm leg | Four-mood (regime switching) | 93 | +0.36% | -1.29% | +0.26% | 19% | +10.4% → -35.3% | 441% |  |
| S1 trend+momentum | S1/S2 lookback (ten-year) | 235 | +0.24% | -1.40% | +0.14% | 36% | +26.6% → -120.3% | 553% |  |
| PULSE-VS-4h | Pulse / volume ideas | 284 | +0.18% | -1.46% | +0.08% | 40% | +12.6% → -36.8% | 393% |  |
| S1 + range filter | Four-mood (regime switching) | 485 | +0.18% | -1.47% | +0.08% | 30% | +30.8% → -253.2% | 922% |  |
| V1 S1 short-only | S1/S2 lookback (ten-year) | 244 | +0.17% | -1.47% | +0.07% | 32% | +10.9% → -132.7% | >10× gross |  |
| V4 S1 fee cap | S1/S2 lookback (ten-year) | 320 | +0.17% | -1.47% | +0.07% | 41% | +3.5% → -28.3% | 915% |  |
| S2 + range filter | Four-mood (regime switching) | 82 | +0.04% | -1.61% | -0.06% | 34% | -0.2% → -6.8% | gross ≤ 0 |  |
| 15-min reversal | Dec 3 screens | 44751 | +0.01% | -1.62% | -0.10% | 0% | n/a (unsized screen) | >10× gross |  |
| Four-mood full switcher | Four-mood (regime switching) | 183 | +0.00% | -1.64% | -0.10% | 15% | -2.8% → -92.5% | gross ≤ 0 |  |
| PULSE-QL-4h | Pulse / volume ideas | 55 | -0.04% | -1.69% | -0.14% | 38% | -1.2% → -12.3% | gross ≤ 0 |  |
| PULSE-DV-4h | Pulse / volume ideas | 304 | -0.13% | -1.77% | -0.23% | 34% | -11.0% → -71.9% | gross ≤ 0 |  |
| Four-mood range leg | Four-mood (regime switching) | 121 | -0.15% | -1.79% | -0.25% | 13% | -6.9% → -71.7% | gross ≤ 0 |  |
| Liquidation proxy | Dec 3 screens | 249 | -0.28% | -1.91% | -0.38% | 29% | n/a (unsized screen) | gross ≤ 0 |  |
| WC-1d-200-STRONG-HALF | D. Winter cycle rules (interim) | 239 | -0.28% | -1.93% | -0.38% | 23% | -6.7% → -46.0% | gross ≤ 0 |  |
| PHI-SWING-4h-T | Golden-ratio (phi) designs | 255 | -0.34% | -1.98% | -0.44% | 36% | -7.0% → -60.9% | gross ≤ 0 |  |
| SOL DEX volume | Dec 3 screens | 31 | -0.50% | -2.10% | -0.60% | 45% | n/a (unsized screen) | gross ≤ 0 |  |
| MSTR purchase filing | Dec 3 screens | 90 | -0.52% | -2.17% | -0.62% | 10% | n/a (unsized screen) | gross ≤ 0 |  |
| V6 short-only + skip small | S1/S2 lookback (ten-year) | 162 | -0.59% | -2.24% | -0.69% | 36% | -4.2% → -36.7% | gross ≤ 0 |  |
| Cross-section momentum (weekly) | Dec 3 screens | 244 | -1.52% | -2.47% | -1.62% | 39% | n/a (unsized screen) | gross ≤ 0 |  |
| PHI-SWING-4h-S | Golden-ratio (phi) designs | 136 | -0.86% | -2.50% | -0.96% | 27% | -16.0% → -46.9% | gross ≤ 0 |  |
| V2 S1 skip small targets | S1/S2 lookback (ten-year) | 179 | -0.97% | -2.60% | -1.07% | 32% | -16.6% → -52.9% | gross ≤ 0 |  |
| PHI-TIME-1d | Golden-ratio (phi) designs | 95 | -3.54% | -5.16% | -3.64% | 28% | -12.1% → -18.6% | gross ≤ 0 |  |
| PULSE-DV-1d | Pulse / volume ideas | 68 | -3.90% | -5.52% | -4.00% | 26% | -12.3% → -16.7% | gross ≤ 0 |  |
| Fear & Greed extreme fear | Dec 3 screens | 57 | -9.60% | -11.24% | -9.70% | 25% | n/a (unsized screen) | gross ≤ 0 |  |
| Hash ribbons | Dec 3 screens | 9 | +12.38% | +10.73% | +12.28% | 56% | n/a (unsized screen) | 13% | too few to judge |
| WC-1d-200-PV-HALF | D. Winter cycle rules (interim) | 4 | +4.23% | +2.52% | +4.13% | 25% | +1.7% → +1.0% | 40% | too few to judge |
| PULSE-QL-1d | Pulse / volume ideas | 6 | +3.45% | +1.79% | +3.35% | 50% | +0.8% → +0.3% | 59% | too few to judge |
| WC-1d-200-PHI-HALF | D. Winter cycle rules (interim) | 28 | +3.05% | +1.36% | +2.95% | 39% | +8.5% → +3.8% | 55% | too few to judge |
| Four-mood nervous leg | Four-mood (regime switching) | 25 | +1.71% | +0.05% | +1.61% | 44% | +6.3% → +0.0% | 100% | too few to judge |
| PHI-CONF-4h | Golden-ratio (phi) designs | 29 | -0.37% | -2.02% | -0.47% | 38% | +0.4% → -4.9% | >10× gross | too few to judge |
| WC-1d-200-AMP-HALF | D. Winter cycle rules (interim) | 10 | -0.44% | -2.11% | -0.54% | 30% | -0.4% → -2.1% | gross ≤ 0 | too few to judge |
| PHI-SWING-4h-ST | Golden-ratio (phi) designs | 19 | -1.64% | -3.27% | -1.74% | 21% | -4.5% → -9.1% | gross ≤ 0 | too few to judge |

### Falling stretches — every strategy, best to worst after Kraken fees

| strategy | family | trades | before fees, avg/trade | after Kraken fees, avg/trade | at ~0.10% fee, avg/trade | win rate after fees | account total before → after fees | fees as share of gross profit | note |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| S2 + range filter | Four-mood (regime switching) | 89 | +2.01% | +0.35% | +1.91% | 39% | +6.2% → -0.0% | 101% |  |
| Stablecoin supply growth | Dec 3 screens | 150 | +1.95% | +0.32% | +1.84% | 46% | n/a (unsized screen) | 84% |  |
| PULSE-VS-1d | Pulse / volume ideas | 45 | +0.97% | -0.69% | +0.88% | 51% | +2.4% → +0.1% | 97% |  |
| PHI-CONF-4h | Golden-ratio (phi) designs | 54 | +0.76% | -0.89% | +0.66% | 46% | +4.8% → -5.1% | 205% |  |
| V3 S1 wide/slow | S1/S2 lookback (ten-year) | 647 | +0.51% | -1.13% | +0.41% | 33% | +97.7% → -170.4% | 274% |  |
| V1 S1 short-only | S1/S2 lookback (ten-year) | 527 | +0.36% | -1.27% | +0.26% | 43% | +49.8% → -166.1% | 434% |  |
| S1 trend+momentum | S1/S2 lookback (ten-year) | 296 | +0.32% | -1.32% | +0.22% | 42% | +30.5% → -119.1% | 491% |  |
| S1 + range filter | Four-mood (regime switching) | 511 | +0.29% | -1.34% | +0.19% | 39% | +26.6% → -220.9% | 931% |  |
| V4 S1 fee cap | S1/S2 lookback (ten-year) | 842 | +0.24% | -1.40% | +0.14% | 42% | +12.3% → -71.8% | 682% |  |
| MSTR purchase filing | Dec 3 screens | 75 | +0.22% | -1.43% | +0.12% | 25% | n/a (unsized screen) | 753% |  |
| PHI-SWING-4h-T | Golden-ratio (phi) designs | 433 | +0.21% | -1.44% | +0.12% | 41% | +16.0% → -63.6% | 497% |  |
| S2 weekly momentum | S1/S2 lookback (ten-year) | 278 | +0.16% | -1.49% | +0.06% | 36% | +2.1% → -15.5% | 836% |  |
| Four-mood calm leg | Four-mood (regime switching) | 67 | +0.11% | -1.53% | +0.01% | 18% | +2.0% → -27.0% | >10× gross |  |
| PHI-TIME-4h | Golden-ratio (phi) designs | 998 | +0.07% | -1.58% | -0.03% | 35% | -8.5% → -184.4% | gross ≤ 0 |  |
| PULSE-DV-1d | Pulse / volume ideas | 163 | +0.04% | -1.61% | -0.06% | 37% | -1.6% → -11.1% | gross ≤ 0 |  |
| 15-min reversal | Dec 3 screens | 35280 | +0.01% | -1.62% | -0.10% | 0% | n/a (unsized screen) | >10× gross |  |
| PULSE-VS-4h | Pulse / volume ideas | 448 | +0.02% | -1.63% | -0.08% | 41% | +11.1% → -62.5% | 662% |  |
| WC-1d-200-STRONG-HALF | D. Winter cycle rules (interim) | 500 | -0.05% | -1.70% | -0.15% | 27% | -2.5% → -84.9% | gross ≤ 0 |  |
| V2 S1 skip small targets | S1/S2 lookback (ten-year) | 371 | -0.10% | -1.75% | -0.20% | 40% | +1.0% → -73.5% | >10× gross |  |
| Four-mood full switcher | Four-mood (regime switching) | 224 | -0.15% | -1.79% | -0.25% | 17% | -4.6% → -114.7% | gross ≤ 0 |  |
| PULSE-DV-4h | Pulse / volume ideas | 507 | -0.20% | -1.84% | -0.30% | 36% | -13.0% → -103.6% | gross ≤ 0 |  |
| Four-mood range leg | Four-mood (regime switching) | 142 | -0.22% | -1.85% | -0.32% | 15% | -9.3% → -84.4% | gross ≤ 0 |  |
| Cross-section momentum (weekly) | Dec 3 screens | 160 | -0.90% | -1.86% | -1.00% | 41% | n/a (unsized screen) | gross ≤ 0 |  |
| PHI-SWING-4h-S | Golden-ratio (phi) designs | 190 | -0.30% | -1.94% | -0.40% | 36% | -4.9% → -40.4% | gross ≤ 0 |  |
| Liquidation proxy | Dec 3 screens | 283 | -0.33% | -1.95% | -0.42% | 31% | n/a (unsized screen) | gross ≤ 0 |  |
| V6 short-only + skip small | S1/S2 lookback (ten-year) | 315 | -0.41% | -2.05% | -0.51% | 37% | -10.8% → -73.6% | gross ≤ 0 |  |
| WC-1d-200-PHI-FULL | D. Winter cycle rules (interim) | 59 | -0.75% | -2.38% | -0.85% | 24% | -4.4% → -14.0% | gross ≤ 0 |  |
| V5 S2 biweekly | S1/S2 lookback (ten-year) | 146 | -0.75% | -2.39% | -0.85% | 33% | -1.4% → -10.8% | gross ≤ 0 |  |
| PHI-NEST-4h | Golden-ratio (phi) designs | 36 | -0.98% | -2.62% | -1.08% | 28% | -2.6% → -10.3% | gross ≤ 0 |  |
| PULSE-QL-4h | Pulse / volume ideas | 71 | -1.03% | -2.66% | -1.13% | 35% | -3.5% → -18.3% | gross ≤ 0 |  |
| WC-1d-200-PHI-HALF | D. Winter cycle rules (interim) | 52 | -1.37% | -2.99% | -1.47% | 19% | -7.1% → -15.6% | gross ≤ 0 |  |
| PHI-TIME-1d | Golden-ratio (phi) designs | 180 | -1.50% | -3.14% | -1.60% | 36% | -7.4% → -17.5% | gross ≤ 0 |  |
| Fear & Greed extreme fear | Dec 3 screens | 100 | -2.73% | -4.36% | -2.83% | 46% | n/a (unsized screen) | gross ≤ 0 |  |
| PULSE-QL-1d | Pulse / volume ideas | 7 | +9.85% | +8.11% | +9.75% | 71% | +2.8% → +2.3% | 18% | too few to judge |
| Hash ribbons | Dec 3 screens | 3 | +4.49% | +2.84% | +4.39% | 33% | n/a (unsized screen) | 37% | too few to judge |
| SOL DEX volume | Dec 3 screens | 28 | +3.36% | +1.76% | +3.26% | 36% | n/a (unsized screen) | 48% | too few to judge |
| PHI-SWING-4h-ST | Golden-ratio (phi) designs | 27 | -0.30% | -1.95% | -0.40% | 33% | -1.2% → -6.5% | gross ≤ 0 | too few to judge |
| WC-1d-MULTI-HALF | D. Winter cycle rules (interim) | 1 | -0.64% | -2.32% | -0.74% | 0% | -0.1% → -0.2% | gross ≤ 0 | too few to judge |
| WC-1d-200-PV-HALF | D. Winter cycle rules (interim) | 3 | -1.01% | -2.64% | -1.11% | 33% | -0.3% → -0.8% | gross ≤ 0 | too few to judge |
| Four-mood nervous leg | Four-mood (regime switching) | 10 | -2.22% | -3.83% | -2.32% | 20% | -2.0% → -3.9% | gross ≤ 0 | too few to judge |
| WC-1d-200-AMP-HALF | D. Winter cycle rules (interim) | 21 | -2.38% | -3.98% | -2.48% | 10% | -5.0% → -8.4% | gross ≤ 0 | too few to judge |
| Coinbase premium | Dec 3 screens | 25 | -8.48% | -10.13% | -8.59% | 16% | n/a (unsized screen) | gross ≤ 0 | too few to judge |

## What was included and what wasn't
**Included (per-trade data):**
- Four-mood: BASKET members, train and holdout
- Phi designs: all 7 variants, train and holdout
- Pulse set: VS, QL and DV at 4h and 1d, train and holdout (TK wasn't measured)
- Winter cycle WC-*: interim; the final report isn't filed yet, WC-1d-MULTI-HALF's holdout was still running, and the CX twins were left out because they share entries with phi designs
- Ten-year S1/S2/V1–V6 Kraken books
- Dec 3 screens: 15-minute reversal, Coinbase premium, Fear & Greed, hash ribbons, liquidation proxy, MSTR filing, SOL DEX volume, stablecoin supply and weekly cross-section momentum
- DCA controls M1, M2, B1 and C3 from their daily equity files

**No per-trade data (summary stats only), listed and skipped:**
- Round 2 (W/F/P at 4h/1d/1w, P-veto): summary JSON and signal counts only
- Low-fee scalping (126 variants): summary rows only. The summary still shows the fee story, for example a1-x1 on BTC at about +0.008% per trade before fees and −0.08% after.
- Four-mood RF-HOLD: net-only log with no coin or prices
- ETH/BTC rotation: weekly net and excess only, with no clean before-fee split
- Quiet-vol breakout, funding-rate windows and FOMC/CPI/NFP: equity curve only
- Time-of-day: hour-cell tables only
- Other Dec 3 folders (pulse-*, rug-deployer, launch-bundle, round-number, fib-kraken, phi-coherence, clean-creator, pump-pattern, throwaway-funding): no trade exports
- Shorts-futures and Winter-2: not run yet

**How the numbers were made:**
- Dec 3 screens are unsized (one full unit per trade), so they get per-trade figures only, with no account totals.
- Account totals for the sized books are simple sums of each trade's profit or loss divided by equity at entry. Overlapping trades are not compounded.
- Some books (S1, V1, V3) shrank to almost nothing partway through, so their later trades were tiny in dollars. They still count equally in the per-trade averages.
- t-values are simple per-trade t statistics, with no clustering.

**Files:**
- Code: `code/build_trades.py`, `code/analyze.py`, `code/tables_md.py`
- Tables: `tables/by_regime.csv`, `tables/by_era.csv`, `tables/overall.csv`, `tables/buyhold_by_regime.csv`, `tables/buyhold_allcoins_by_regime.csv`, `tables/dca_by_regime.csv`, `tables/where_money_went_by_family.csv`, `tables/trades_labeled.parquet`
