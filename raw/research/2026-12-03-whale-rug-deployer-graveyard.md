---
date: 2026-12-03
topic: Whale lineage — rug-dev "graveyards": linking new token deployers to past rugged tokens (Solana/pump.fun, Base, ETH/BSC)
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: strong that serial rug operators exist and are linkable; moderate that a graveyard lookup works as a pre-trade filter (not directly measured out-of-sample in sources read)
papers_2026: not confirmed peer reviewed
binance_us: no direct execution path (research only)
legal: review required before person-level attribution
overseer_verdict: O1/O2/O3 all SHRINK — negative/veto filter only; best candidate for an offline backtest (not run in this revision)
---

# Serial-rugger "graveyard" (deployer-to-past-rug linkage)

## Plain-English summary
Multiple independent measurement studies find that a small set of operators launch a large share of tokens and rug repeatedly, using many throwaway addresses. That makes a "graveyard" (a table of known-rugged tokens and the wallets/funding groups behind them) a natural screen: when a new deployer is funded by, or shares contract code with, someone in the graveyard, treat the launch as high risk. Public datasets exist now (Solana especially), so this can be tested offline for free. Weak points: label definitions differ across studies, labels were produced by the same heuristics later used to "predict", slow or fragmented rugs evade detectors, and operators can launder identity with fresh funders. Allowed use after overseer review: a negative/veto flag only (linked to a graveyard wallet means avoid). A clean deployer is not a buy reason. The lift test is written as a pre-registered spec for the Backtester, not run here.

## Sources (with dates) and evidence class
| Source | Date | Class |
|---|---|---|
| Huynh et al., Serial Scammers (Uniswap/PancakeSwap) https://arxiv.org/abs/2412.10993 | created 2024-12-14, latest version 2025-02-10 (arXiv API) | (a) |
| Cernera et al., "Token Spammers, Rug Pulls, and SniperBots" (Ethereum, BNB Chain, to March 2022) https://arxiv.org/abs/2206.08202 | created 2022-06-16, latest version 2024-09-02 (arXiv API) | (a) |
| Xia et al., "Trade or Trick?" (Uniswap V2) https://arxiv.org/abs/2109.00229 | created 2021-09-01 (preprint) | (a) |
| Chen et al., "From Hype to Collapse: Rug Pull Scams on Solana" https://arxiv.org/abs/2603.24625 | created 2026-03-25, latest version 2026-05-31 (arXiv API; preprint, not confirmed peer reviewed) | (a) + released dataset |
| Alhaidari et al., SolRPDS https://arxiv.org/abs/2504.07132 | created 2025-04-06 (preprint) | (a) public Solana rug dataset |
| Szwajcok et al., "Meme Coin Factories" (pump.fun) https://arxiv.org/abs/2609.10246 | created 2026-09-09 (preprint, not confirmed peer reviewed) | (a) |
| Gafarov, "Serial Rug-Pull-Like Exits on Pump.fun" https://arxiv.org/abs/2610.41597 | created 2026-10-30 (single-author preprint, not confirmed peer reviewed). One of three Gafarov papers in this batch; treat as one stream. | (a), explicitly cautious |
| Sun et al., SoK on rug-pull datasets and tools https://arxiv.org/abs/2403.16082 | created 2024-03-24 (preprint) | (a) literature/dataset audit |
| Solidus Labs, 2025 Rug Pull Report https://www.soliduslabs.com/reports/solana-rug-pulls-pump-dumps-crypto-compliance | report page read 2026-12-03; period described as covering Pump.fun/Raydium activity (Jan 2024–Mar 2025 per Overseer 2's reading of the same page; the methodology sections I re-read confirm the 98.6% definition below) | (a) with a loose definition, vendor-produced. Same page is internally inconsistent (98.6% vs 98.7%). Secondary press: CoinDesk, published 2025-05-08, updated 2025-05-09, from a scrape earlier this session; Overseers 1 and 3 got HTTP 429 and could not re-fetch it. |
| Chainalysis, 2026 Crypto Crime Report scams blog https://www.chainalysis.com/blog/crypto-scams-2026/ | 2026-01-13 | (a) for scams overall; rug pulls not broken out in the text I read |

## What the sources say (attributed)
- Cernera et al.: "about 60% of tokens are active for less than one day"; "1% of addresses create an anomalous number of tokens (between 20% and 25%)"; "1-day rug pulls generated 240 million in profits" (their estimate). They flag 130 addresses as possible sniper bots, "only 0.03% of all the addresses" in rug-pull pools yet swapping in 235,777 pools = 68.7% of rug-pull pools; 31% of those swaps are in the block the liquidity is added.
- Xia et al.: over 10K scam tokens identified on Uniswap, "roughly 50% of the tokens listed" are scam by their method; at least $16 million profit from 39,762 potential victims; thousands of collusion addresses.
- Huynh et al.: 145,654 unique scammers on Uniswap and 238,280 on PancakeSwap in their datasets; clusters of linked scammer addresses; code-similarity (AST-Jaccard) supports same-operator clusters.
- Chen et al. (Solana): 100,063 tokens newly issued on Orca, Raydium and Meteora in H1 2025; 76,469 labeled rug-pull (60,402 pump-and-dump, 15,606 liquidity withdrawal, 461 freeze-authority abuse); benchmark of 117 manually confirmed tokens; random audit of 382 samples estimates a 0.26% labeling false-positive rate; in a check of 100 tokens labeled non-rug, 9 were missed cases (all slow, 3–7 days). Attackers "cashed out at least $151 million". Note: the 76% rug share depends on their labeling rules, not an independent census.
- Szwajcok et al.: covers "all 15 million coins launched in the last two years" on pump.fun; five manipulation classes including wash trading, creator address obfuscation, coordinated sell, copycat coins and social-media manipulation; also finds "Market-Manipulation-as-a-service" tools.
- Gafarov (2610.41597): repeated team-associated selling around collapses; the sign of team profit "is fragile" and changes with screen, group definition, window length and trading costs of about two per cent per side (this ~2% per-side figure is from 2610.41597 and concerns the sign of team cash-flow results, not the follower test in 2610.39458). The author states the data cannot identify "operator profit or fraud prevalence".
- SoK (Sun et al.): existing datasets "document 2,448 instances" covering 7 of 34 root causes (about 20%); their own dataset has 2,360 instances at 54% coverage; 14 tools examined cover 25 of 34 (73.5%).
- Solidus Labs (primary report page, re-read 2026-12-03): the methodology section defines **one** figure, 98.6%, as "the percentage of tokens on Pump.fun that have fallen under $1,000 worth of liquidity measured in SOL, and are thus, essentially worthless." That is a liquidity-collapse measure, not a proven rug or fraud rate. The same page also says in the opening paragraph "approximately 98.7%" and in a bullet that "over 7 million tokens" were deployed with at least five trades and "only 97,000 tokens maintain liquidity above $1,000." Use 98.6% with the methodology definition; do not treat 98.6 and 98.7 as two rates. For Raydium, the page says "We examined 388,000 pools" and "Approximately 93% (361,00 pools) exhibited soft rug pull characteristics," with "Median rug pull involved about $2,832." The printed "361,00" is a typo for 361,000 (361,000 / 388,000 ≈ 93%). The first draft wrongly wrote "93% of 361,000 Raydium pools"; 361,000 is the 93% subset, and 388,000 is the examined set. Pump.fun's spokesperson disputed the framing in the CoinDesk piece (Gravitt quote, from my earlier scrape). Headline "98% are rugs" is definition-dependent and contested.
- Chainalysis: scams received at least $14 billion on-chain in 2025, estimate could exceed $17 billion; this covers all scams (HYIP, pig butchering, impersonation), so it is context, not a rug-pull rate.

## How we could test it
The graveyard backtest is not run here. The pre-registered design is in `2026-12-03-whale-backtest-specs.md`. In short: time-split graph G(T) from labels before T; link later launches by same deployer, shared funder ≤3 hops, bundle overlap, and code/metadata similarity; evaluate lift vs shuffled-label placebo and a matched early-curve-state baseline; report results on Chen Benchmark-117 and the 382-sample audit separately from heuristic-labeled data; include fees/slippage (at least the ~2% per side from Gafarov 2610.41597 as a cost floor), a fixed exit rule, and the share of hits that already rugged before an actor could respond.

## Risks
- Label circularity: ground truth was generated with behavioral heuristics that resemble the features you would use.
- Slow/fragmented rugs and multi-actor exits evade detectors (Chen et al. 9/100 misses; fragmented rug pull paper https://arxiv.org/abs/2511.15463).
- Identity laundering: new operators, fresh funders, bought wallets; also innocent deployers wrongly pulled into a cluster.
- Defamation/privacy risk if clusters are labeled as "ruggers" with person-level naming; keep wallet-level, evidence-linked, confidence-scored. Legal review required before person-level attribution.
- Exit-liquidity trap: "dev is clean" is not a reason to buy; the same tokens can still be pump-and-dump by early buyers.

## Venue, legal, and uncovered flags
- **Binance.US:** No direct execution path. The Owner buys manually on a spot venue (per owner). This idea concerns on-chain DEX / launchpad tokens that were not checked, token by token, against the Binance.US list, and as a class are not the listed-spot market. Research / due-diligence note only unless a specific listed asset is later brought in scope.
- **Legal:** Legal review is required before person-level attribution, named-individual labelling, or storing mixer-linked address sets. Outputs stay wallet-level.
- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buying as a detector, and "no catalyst". Those checks have to come from elsewhere (see `2026-12-03-whale-backtest-specs.md`).

## Hype / pump-and-dump flags
Headline numbers like "98% of pump.fun tokens are rugs" are definition-dependent (liquidity under $1,000) and contested by the platform. Vendor reports are marketing for compliance products.

## Not measured / gaps
Out-of-sample predictive value of a deployer graveyard as a pre-trade screen (abstracts read describe detection ML and clustering, not a graveyard rule's lift). Base-specific measurement not found in this pass.
