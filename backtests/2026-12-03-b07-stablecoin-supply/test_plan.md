# B07 item 1: stablecoin supply growth regime (pre-registration)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- Data: DefiLlama stablecoins API (free, no key): total circulating USD history (stablecoins.llama.fi/stablecoincharts/all) and per-asset (stablecoincharts/all?stablecoin=1 USDT, =2 USDC). Field: totalCirculatingUSD.peggedUSD (fallback totalCirculating.peggedUSD). Prices: Coinbase daily candles BTC-USD, ETH-USD, SOL-USD.
- Signal: S_D = supply(D)/supply(D-7) - 1. Usable at open of D+2. Entry when S_D >= the 2/3 quantile of S over the trailing 365 values ending at D (requires 365 prior values). Exit at the open of the first day E+2 where S_E < trailing-365 median, or after 14 days held, whichever first. Re-entry allowed on a later qualifying day. Long-only, else cash.
- Family: 3 supply series (total, USDT, USDC) x 3 assets (BTC, ETH, SOL) = 9 variants. Primary = highest fit gross t. Holm over 9 inside the item.
- Baselines: buy-and-hold; random-entry with matched holding lengths; circular-shift placebo of S.
- Risks to report: overlapping regimes, coincident signal.
