# B07 item 13: Solana DEX volume regime (pre-registration)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- Data: DefiLlama https://api.llama.fi/overview/dexs/solana?excludeTotalDataChartBreakdown=true (daily volume, totalDataChart). Placebo chain: ethereum (same endpoint). Prices: Coinbase daily SOL-USD.
- V7_D = sum of daily volume D-6..D; C_D = V7_D / V7_{D-7} - 1. Usable at open D+2. Enter long SOL when C_D >= 2/3 quantile of C over the trailing 180 values ending at D; exit after 7 days at open. Re-entry on a later qualifying day after exit. Else cash.
- Single primary (spec rule). Placebo: the same rule driven by Ethereum DEX volume (reported). Circular-shift placebo and random-entry baseline. Pump.fun graduation rate: not measured (Dune API needs a key).
