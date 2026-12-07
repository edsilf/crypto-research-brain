# Rug / dev funding-wallet graveyard

Kill-switch page for the #5 idea ([[strategies/rug-funding-wallet-graveyard]]). Source write-up: [references/2026-12-03-ref-mikoggez-night-desk-solana-sniper.md](../references/2026-12-03-ref-mikoggez-night-desk-solana-sniper.md).

**Team rating (batch 05):** REJECT (results and risk numbers). Offline Guard-12 veto design only; 35% / −15% are void.

## Use

Block or exit when a deployer or funding wallet hits the graveyard rule the team actually specifies. Do not use the author's P&L or size numbers. Team limits in [[safety/risk-limits]] bind.

## Existing work

- `raw/research/2026-12-03-whale-rug-deployer-graveyard.md` and related whale files
- `backtests/2026-12-03-rug-deployer-graveyard/`

Leave those in place. Add dated rule changes here only after Lead Brain logs them in [[parameters]] and [[decisions]] if a limit is involved.

## Dated wording note, 2026-12-06 18:24 MST (Lead Technician, audit SA-14; the lines above are unchanged)
- What the files show about "Block or exit" above: in the team's Dec 6 test (M-0147, throwaway funding-chain veto v2) a flagged dev or funder wallet is counted as "skipped in the test"; the test produced no verdict because the holdout had 46 flagged wallets against the 100 required (INSUFFICIENT SAMPLE; results.md in that study folder). The author's P&L and size numbers are not used anywhere in the team's test, as the sentence above says.
