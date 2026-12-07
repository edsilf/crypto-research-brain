# Item 1 trial log
Logged 2026-12-03 (time in PREREG-LOG.md). Write-up only; no new scoring. Source: Amendment 3 (F2 SHELVED, sha256 c83e166b1e7ac4b143905b2c06c9531f3203e68aab8aa86857d3aabfc855451c).

Count of item-1 trials for the family:

1. Nine historical variants already scored on the spent batch-07 holdout (total_BTC, total_ETH, total_SOL, USDT_BTC, USDT_ETH, USDT_SOL, USDC_BTC, USDC_ETH, USDC_SOL). Primary was USDC_BTC by fit gross t. These are evidence on the draft spec (2958bbcc…), which had no stop.
2. F2 (frozen USDC_BTC, no stop, entry dates from 2026-12-05) is SHELVED: not scored forward, not a money primary. It still counts as one trial in this log.
3. L1 / L2 under the Researcher's (g) total-supply BTC filter with a stop (`preregs/2026-12-04-stablecoin-supply-btc-filter-prereg.md`, sha256 b2cc59e6…04e4). Holm for (g) stays m=2 as registered. This file does not code or score (g).

Daily DefiLlama pulls continue (`backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.py`) and refuse to write a forward log before 2026-12-05 America/Denver.
