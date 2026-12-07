# Rug checks

Defensive checks for thin tokens and launch flow. This is a veto / no-trade page, not an entry recipe. Team research already lives in `raw/research/` (whale and rug-deployer files). Leave those files in place.

Related: [[safety/rug-dev-graveyard]], [[strategies/rug-funding-wallet-graveyard]].

## Standing points from existing team work

- Unknown unlock data on a thin token = no trade (Lead Brain written approvals).
- Author risk numbers from X posts (for example 35% size / −15% daily) are void; [[safety/risk-limits]] bind.
- Use this as a kill switch or block, not as a reason to buy.

Add dated, sourced checks here as the team writes them. Do not invent addresses, traces, or results.

## Dated wording note, 2026-12-06 18:24 MST (Lead Technician, audit SA-14; the lines above are unchanged)
- What the files show about the "kill switch or block" line above: the team's rug-wallet work is a skip-or-not classification run in a backtest, not a trading rule. Throwaway funding-chain veto v2 (M-0147): 565 dev wallets traced, flagged by F1 147, by F2 at launch 9, by either 152; holdout flagged 46, below the 100 needed, so the result is INSUFFICIENT SAMPLE with no verdict (backtests/2026-12-06-throwaway-funding-veto/results.md). Overseer 3's wording on documented rug wallets: a hit means "skipped in the test", and an absence of a hit means nothing (raw/reviews/overseer-3/2026-12-03-backup-batch-whale-deep-review.md, line 90).
