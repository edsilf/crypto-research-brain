# B07 item 10: ETH/BTC relative-strength rotation (pre-registration)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- Data: Coinbase daily BTC-USD, ETH-USD, SOL-USD. Ratio R = X close / BTC close.
- Each Sunday 00:00 UTC using closes through Saturday: hold X next week if R > SMA_a(R) and SMA_a(R) > SMA_b(R), else hold BTC. Always fully invested.
- Windows (a,b) in {(50,200), (20,100)} (spec gives 50/200; the second pair is fixed here); X in {ETH, SOL}. Family = 4 variants. Primary = highest fit gross t of weekly excess.
- Benchmark: 50/50 X-BTC rebalanced weekly (turnover charged). Switch cost = PF on full notional (sell one leg + buy other = one round trip).
- Trades = switches (and holding spells); weekly excess return t-stat is the test statistic; n = holdout switches for the bar (expected far below 100). Circular-shift placebo of the weekly signal.
