---
date: 2026-12-03
topic: Whale lineage — mixer and cross-chain bridge hops (methods and limits of tracing through them)
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: moderate (measured, but mostly forensic/AML studies; no trading-signal evidence)
papers_2026: not confirmed peer reviewed
binance_us: no direct execution path (research only)
legal: review required before person-level attribution or storing mixer-linked address sets
overseer_verdict: O1/O2/O3 all REJECT as a method or work item; keep only the rule that a mixer or unsupported-bridge hop is recorded "unresolved" (unknown / risk flag, never a pass)
---

# Tracing through mixers and bridges

## Plain-English summary
Mixers and bridges are where a 3-hop funding trace usually breaks. Academic work shows the break is partial, not total: a minority of Tornado Cash withdrawals can be linked back to deposits through user mistakes, and new bridge-matching systems recover most transfers on the protocols they were built for. But coverage varies a lot by bridge, key datasets are not always obtainable, and some linking rules are statistical (probable, not proven). For our purposes a hop that crosses a mixer or an unsupported bridge should be recorded as "unresolved", never silently continued, and unresolved is a risk flag (block), never a pass. Overseers 1, 2 and 3 all reject this as a method or work item; I agree. No deanonymizer will be built.

## Sources (with dates) and evidence class
| Source | Date | Class |
|---|---|---|
| Cristodaro, Kraner, Tessone, "Clustering Deposit and Withdrawal Activity in Tornado Cash: A Cross-Chain Analysis" https://arxiv.org/abs/2510.09433 | created 2025-10-10, latest version 2025-11-18 (arXiv API; preprint; full text was not indexed in my earlier read, abstract used) | (a) measured, Ethereum/BNB Chain/Polygon |
| Lin et al., XSplicer "Bridging the Opacity…" https://arxiv.org/abs/2609.18158 | created 2026-09-16 (preprint, not confirmed peer reviewed) | (a) measured, 7 bridge protocols |
| Zheng et al., "SoK: Cross-Chain Transaction Identification and Matching" https://arxiv.org/abs/2608.17532 | created 2026-08-18 (preprint, not confirmed peer reviewed) | (a) literature synthesis |
| Kovács & Seres, "Anonymity Analysis of the Umbra Stealth Address Scheme" https://arxiv.org/abs/2308.01703 | created 2023-08-03 (preprint) | (a) measured |
| Wu et al., Tutela (open-source tool) https://arxiv.org/abs/2201.06811 | created 2022-01-18 (preprint) | tool description |

## What the sources say
- Tornado Cash (abstract): "5.1 - 12.6% of withdrawals can already be traced to their originating deposits through address reuse and transactional linkage heuristics"; a first-in-first-out temporal-matching rule adds "a further 15 - 22 percentage points"; authors say statistical tests show FIFO matches are unlikely by chance (that is not ground-truth confirmation). The abstract states the heuristics link "over $2.3 billion in Tornado Cash withdrawals" (USD is given in the abstract; the first draft incorrectly said the currency was not given).
- XSplicer (abstract): a survey of 131 bridges found "only 16.79% provide complete public tracking"; on seven protocols spanning EVM, Bitcoin and Solana it reports a 92.5% global recovery rate (up to 98.61% on single protocols); "soft-clue matching degrades as ambiguity increases". Case studies: 1,900+ historical pairs after Multichain stopped, and 754 illicit transfers worth 105.6 million USD in the Bybit laundering incident. These are the authors' own evaluation.
- SoK (abstract): matching methods split into deterministic identifier matching, field-constraint heuristics and model-assisted matching; "fewer than half" of existing datasets/artifacts remain obtainable.
- Umbra (abstract): the real recipient was found for 48.5% (Ethereum), 25.8% (Polygon), 65.7% (Arbitrum) and 52.6% (Optimism) of payments. Shows privacy tools leak through user behavior.

## How we could test it
Not a work item after overseer review. If a funding-trace pipeline encounters a mixer or unsupported bridge, it records the hop as unresolved and treats unresolved as a veto, not a pass. Do not build a deanonymizer. Memecoin-deployer exposure to mixers/bridges remains unmeasured.

## Risks
- Probabilistic matches turn into false certainty once drawn on a graph (FIFO and amount/time matches are hints).
- Attackers can split amounts and time to defeat amount/time heuristics (the fragmented rug-pull paper, https://arxiv.org/abs/2511.15463, created 2025-11-19, shows exits split across time and actors to evade detectors that assume simple workflows).
- Legal/privacy: mixer-related data handling and sanctions exposure were not researched here; legal review is required before storing or republishing any mixer-linked address set.
- Link rot: the SoK reports that fewer than half of artifacts are still obtainable, so reproducing published rates may fail.

## Venue, legal, and uncovered flags
- **Binance.US:** No direct execution path. The Owner buys manually on a spot venue (per owner). This idea concerns on-chain DEX / launchpad tokens that were not checked, token by token, against the Binance.US list, and as a class are not the listed-spot market. Research / due-diligence note only unless a specific listed asset is later brought in scope.
- **Legal:** Legal review is required before person-level attribution, named-individual labelling, or storing mixer-linked address sets. Outputs stay wallet-level.
- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buying as a detector, and "no catalyst". Those checks have to come from elsewhere (see `2026-12-03-whale-backtest-specs.md`).

## Hype / pump-and-dump flags
None found. Vendor marketing around "trace anything" was not evaluated; treat as unmeasured.

## Not measured / gaps
Mixer/bridge exposure rates specifically for memecoin deployers; bridge coverage for Solana-to-EVM hops used by memecoin teams (XSplicer tested only seven protocols).
