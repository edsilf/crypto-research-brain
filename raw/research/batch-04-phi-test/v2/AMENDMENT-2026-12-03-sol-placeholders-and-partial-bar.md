# Amendment to prereg-v2.md (do not edit the original)

- Written: 2026-12-03, America/Denver
- Amends: `v2/prereg-v2.md` (sha256 c24b25b27c93d5888aac8fb5fb9a0ff949c3842af3c4a2c7bf530eb88d8dfbe9, hashed 22:00:56 MST, before the v2 run)
- Reason: Overseer 2 asked that 413 flat zero-volume SOL hourly bars be dropped and that the partial last daily bar be trimmed or flagged. This amendment is written and will be hashed and logged in PREREG-LOG.md before any amendment-run code executes.
- Scope: a sensitivity rerun only. v2 results stay frozen in `v2/results.*`. Phi remains closed for trading; this is evidence cleanup.

## Changes (frozen)
1. Drop every hourly bar with volume = 0 and high = low, on all three Coinbase pairs (SOL has 413 such bars, of which 382 fall before the first SOL daily bar on 2021-06-17 and are placeholder prints at 40.5; BTC has 18, ETH has 18). Do not drop zero-volume bars that are not flat, if any.
2. Drop the last Coinbase daily bar if it is the partial UTC day 2026-12-04 (the v1 fetch finished on 2026-12-03 evening America/Denver, when 2026-12-04 UTC had already begun).
3. Rerun only Coinbase, all grid X values, same code path and seed as v2, and write outputs under `v2/amendment-2026-12-03-sol-placeholders/`. Compare holdout headline numbers at the canonical X (1d 20%, 1h 5%) to frozen v2. No change to the Holm family or success criterion.
4. Kraken data are not rerun (already short; the 720-candle cap is unchanged).
Thu Dec  3 22:06:36 MST 2026
