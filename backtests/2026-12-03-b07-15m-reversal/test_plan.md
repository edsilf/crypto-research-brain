# B07 item 6: 15-minute reversal after taker-aggressive candles (pre-registration; known-negative cost control)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- BINANCE SUBSTITUTION: no Binance klines. Two data arms:
  - Arm T (spec rule, taker filter): 15-minute bars built from Kraken public trades (GET /0/public/Trades, side b/s = taker side) for XBTUSD, ETHUSD, SOLUSD over 2026-11-02 00:00 to 2026-12-02 00:00 UTC (30 days, fixed now). Taker-buy share = buy-side base volume / total base volume of the bar. Trigger: bar return (close/open-1) < 0 AND taker-buy share < median share of the previous 96 bars. Long at next bar open, exit at that bar close. If the trades fetch cannot complete the window, the shortened window is disclosed and used.
  - Arm U (no taker data): Coinbase 15m candles (granularity 900) BTC-USD, ETH-USD, SOL-USD 2023-01-01 to the last closed bar; trigger = bar return < 0; long next bar open to close.
- Family: 2 arms x 3 assets = 6 variants. Primary = highest fit gross t. Bars with zero volume are not triggers.
- PREDICTION TO FALSIFY (spec): net PnL <= 0 at the cost. Reported explicitly at PF (70), PF2x, S_BA4 (4 bps) and S_BA14.
- Maker-limit variant: fill probability needs order-book replay; not measured.
- Baselines: buy-and-hold over segment; random-entry same count; walk-forward by month for Arm T (only 30 days), by year for Arm U.
