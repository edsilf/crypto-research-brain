# B07 item 2: Coinbase premium regime filter (pre-registration)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- BINANCE SUBSTITUTION: the spec's Binance BTC-USDT reference is forbidden. Reference = OKX public BTC-USDT daily candles (https://www.okx.com/api/v5/market/history-candles, bar=1Dutc, close at 00:00 UTC). If OKX is unreachable or starts after 2020-01-01, fallback = Kraken XBTUSDT (public OHLCVT/trades); if neither, item is BLOCKED. Result is labelled 'Coinbase vs OKX premium (CryptoQuant uses Binance; not identical)'.
- P_D = Coinbase BTC-USD daily close / OKX BTC-USDT daily close - 1 (both 1Dutc bars dated D). Pbar_W = W-day mean of P ending D. SMA200 = 200-day mean of Coinbase close ending D. Signal known at D close -> position held from open D+1.
- Rule A (trend): long while Pbar_W > 0 and close_D > SMA200_D; cash otherwise.
- Rule B (contrarian): long while z_D < -2 and close_D < SMA200_D, z_D = (Pbar_W - mean)/sd of Pbar_W over the trailing 365 days ending D; cash otherwise.
- Windows W in {7, 14, 30}: family = 2 rules x 3 windows = 6 variants. Primary = highest fit gross t. A trade = one contiguous holding spell (entry open to exit open).
- Baselines: buy-and-hold BTC; random-entry with matched spell lengths; circular-shift placebo of P.
