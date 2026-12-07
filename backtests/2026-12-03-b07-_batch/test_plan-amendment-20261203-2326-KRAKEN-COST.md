# Batch 07 Amendment 1 (all b07 items): Kraken Pro is the primary venue (binding cost change)
Logged 2026-12-03 (time in PREREG-LOG.md). Source: steering from the parent agent relaying the Owner at 23:22 MST: Kraken Pro is the primary venue; a team-level dated amendment is filed separately. This batch amendment adopts it for batch 07.
## State at the time of this amendment (disclosure)
- Holdouts ALREADY evaluated once under the old PF (70 bps) for items 1, 2, 4, 9, 10, 11, 12, 13. Item 3 and item 6 holdouts NOT yet evaluated.
- Primary selection is by fit GROSS t, which does not depend on cost, so primaries do not change. Re-running those items re-costs the same holdout trades (net = gross - cost); this is a second look at those holdouts, disclosed here, and cannot select anything.
## New binding pass/fail cost (CEX)
PF = max(Kraken Pro taker 0.80%/side x 2 (160 bps RT) + measured Kraken touch spread (p90) + 2 x p90 $10k slippage [_shared/cost_model.json, measured 2026-12-03 22:18 MST], 70). BTC 164.956 bps, ETH 162.596 bps. Assets with no measured Kraken book (SOL, alts): PF = 160 (fees only; measured spread/slippage NOT measured, so this is a lower bound) and any PASS is downgraded to BLOCKED. Item 3 portfolio uses 160 bps for every name (lower bound for alts; BTC/ETH true PF 2-5 bps higher, disclosed). 2x hurdle PF2x = 2 x PF.
## Sensitivity rows (never pass/fail)
S_FLOOR70 (old PF, 70), S_KT1_maker 80 (0.40%/side maker x2, needs fills, no spread), S_KT1_mixed 120 + measured, S_BA4 (Binance.US fee only), S_BA14 (14 BTC/ETH, 18 SOL), S_OKXUS_70 (~70, references/2026-12-03-venue-alternatives.md; spread on the US entity not measured), S_BITSTAMP_80 (~80, same reference; jurisdiction availability unverified), S_CBA_intro 180 + measured Coinbase book, S_BCONV null.
Everything else in the COMMON plan and item plans is unchanged.
