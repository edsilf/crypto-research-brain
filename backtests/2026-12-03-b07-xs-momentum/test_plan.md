# B07 item 3: cross-sectional momentum, long-only weekly (pre-registration)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- Data: Coinbase Exchange /products (all USD-quoted spot products, any status, to limit survivorship) and their daily candles. Stablecoins (USDT, USDC, DAI, PYUSD, EURC, GUSD, PAX, BUSD, USDS, other pegged-USD symbols) and wrapped BTC/ETH (WBTC, CBETH, CBBTC, WETH, STETH) are excluded.
- Rank date: every Sunday 00:00 UTC (rebalance at Sunday open using bars closed before it). Eligible: >= 365 daily bars before the rank date and a bar on the rank-eve day; top 20 by trailing 30-day quote volume (sum volume x close). Week needs >= 10 eligible names; else no trade that week.
- Signal: prior J-week return (close of the day before rank date vs close 7J days earlier). Long top quintile (ceil(N/5) names) equal-weight, long-only. PRE-COMMITTED J/K = (1,1) and (2,2) ONLY (co-primaries, no selection). K=2 uses two staggered half-capital sleeves (Jegadeesh-Titman).
- Benchmark: equal-weight all eligible names, rebalanced weekly (also charged its turnover). Rule success = weekly net excess (strategy net - benchmark net) > 0, t > 3 on holdout weekly excess series; n for the bar = position-entries in holdout, also reported: number of holdout weeks.
- Delisted/missing bars: a held name with no further bar exits at its last available close.
- Secondary (reported, not primary): reversal = bottom quintile for J/K (1,1),(2,2); 7-phase start-day sensitivity (rank on each weekday). Counted in n_trials.
- Cost: half PF per unit one-way turnover; alts use the 70 floor (measured book not measured).
