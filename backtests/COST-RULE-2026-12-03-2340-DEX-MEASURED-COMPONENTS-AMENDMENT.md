# DEX cost amendment: measured cost components for the paper fleet's Solana memecoin methods (Lead Brain follow-up, 2026-12-03 22:31 MST request)
- Written 2026-12-04T06:33:23Z UTC (2026-12-03 23:33 MST); chmod 444; sha256 logged in backtests/PREREG-LOG.md BEFORE any paper-fleet code was changed for it.
- Implements (does not change) the DEX line of `COST-RULE-2026-12-03-2220.md` (sha256 924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b): DEX pass/fail = max(measured all-in, 2% per side), plus the 2x hurdle. Until now the fleet logged DEX net P&L as null because priority/gas, tips and MEV were unmeasured. This amendment defines how each component is measured so net is computed where the costs are measured.
- Applies to the six DEX methods (trend_momentum_dex, pulse_veto_dex, pulse_fade_dex, lineage_graveyard, smart_money_shadow, launch_bundle_screen) with their baselines and random controls, going forward from the first fleet run after this entry is logged. Past results are archived, not rewritten (no DEX trade had been opened or closed before this amendment).
- PAPER ONLY. Read-only public endpoints only: no wallet, no signing, never `/swap`, `/execute` or any transaction submission, no Jito bundle POST. No messages.

## Rule (per leg; the fleet prices entry and exit legs separately)
all_in_leg = quote_cost + network_cost_usd / leg_notional_usd + mev_allowance
leg_cost   = max(all_in_leg, 2.00%)              (2% per side floor)
round-trip PASS/FAIL cost = leg_cost(entry) + leg_cost(exit); the 2x hurdle = 2 x that cost.
- If any component other than the stated MEV caveat cannot be measured in the run, that leg's cost is null, net P&L is null for that fill and the component is listed in blocked_reasons.

## Components, sources and how they are measured (all values written with timestamps to paper-fleet/dex_cost_model.json and data/dex_cost_measurements.csv)
1. Swap / LP fee and price impact: Jupiter public quote `https://lite-api.jup.ag/swap/v1/quote` (GET) at each paper fill size, both directions. quote_cost = 1 - (received value at the DexScreener mid) / (paid value), floored at 0; it contains the pool/LP and protocol fee and the price impact. The fee (sum of routePlan swapInfo.feeAmount) and priceImpactPct are logged separately for decomposition.
2. Base gas: Solana base fee 5,000 lamports per signature, measured as the `meta.fee` minimum over sampled real swap transactions (public RPC `getTransaction`, read-only, maxSupportedTransactionVersion 1).
3. Priority fee: the 75th percentile of (meta.fee minus 5,000 x signatures) over sampled real swap transactions on the fleet's tracked pools (public RPC getTransaction of signatures taken from the public GeckoTerminal trade tape), cross-checked with `getRecentPrioritizationFees` (public RPC) for the tracked pool accounts. Lamports are converted at the Kraken public SOLUSD mid.
4. Jito tip: public `https://bundles.jito.wtf/api/v1/bundles/tip_floor` (GET) landed-tip 75th percentile (SOL), converted at the Kraken SOLUSD mid; the share of sampled swaps that actually paid a tip to a Jito tip account is logged.
5. MEV / sandwich allowance: measured heuristically from the public trade tape the fleet archives (data/dex_trades): within the same pool and block, a wallet that buys and sells near-equal token amounts around another wallet's buy at a higher price is a sandwich candidate; allowance = sum of the candidates' gross price gain divided by the total scanned trade volume (bps), plus the observed victim share. This is a heuristic LOWER BOUND (order within a block is inferred from prices; recall is unknown). It is reported separately in the model file and in results `cost_caveats`. If fewer than 1,000 archived trades in at least 3 pools are available the component is unmeasured and listed in blocked_reasons.
6. Not included (stated plainly): ATA/token-account rent (refundable, logged as information), failed-transaction fees, wallet funding/withdrawal costs, and any cost of sniper/priority landing beyond the sampled tip distribution.

## Assumptions (kept separate, not in the cost formula)
- None used as cost inputs. Compute-unit usage is measured from the sampled transactions (meta.computeUnitsConsumed) and only logged.

## Sensitivity only (never pass/fail)
- `measured_allin_no_floor` = the same all-in with no 2% floor; `gross` = mid to mid.

## Verdict handling
DEX results become non-null where the components above are measured; the verdict is `pending` until the pre-registered bar (>= 100 closed trades, t > 3, beats baseline and random, passes at 2x, DSR >= 0.95, >= 30 days) is met. Stubs (launch_bundle_screen) stay BLOCKED. Paper results are never self-approved.
