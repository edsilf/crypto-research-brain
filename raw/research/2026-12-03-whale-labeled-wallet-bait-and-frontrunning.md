---
date: 2026-12-03
topic: Labeled-wallet bait, front-running of tracked wallets, and exit-liquidity traps
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: moderate (mechanism measured in several studies; scale of bait wallets rests on vendor claims)
papers_2026: not confirmed peer reviewed
binance_us: no direct execution path (research only)
legal: review required before person-level attribution
overseer_verdict: O1/O2/O3 all SHRINK — veto/caution/warning flag only; prevalence unproven; do not cite prevalence as fact; no person-level labelling
---

# Labeled-wallet bait and front-running

## Plain-English summary
Once a wallet is labeled "smart money", "KOL" or "whale" and tracked by thousands of followers, its trades become a signal others can trade against. Evidence from several angles: bots can copy or front-run visible profitable transactions (simulation), pump.fun studies find coordinated early-buyer groups and "factory" operations that profit while late buyers lose, and Bubblemaps alleges influencer-linked hidden wallets that sell within minutes of public callouts. Net effect for us: a labeled wallet buying is not a safe entry signal, and can be a reason to skip. The bait detector is unbuilt and unvalidated; prevalence is unmeasured. Allowed use after overseer review: a caution/veto only, never a new buy trigger.

## Sources (with dates) and evidence class
| Source | Date | Class |
|---|---|---|
| Qin et al., Blockchain Imitation Game https://arxiv.org/abs/2303.17877 | created 2023-03-31, upd. 2024-02-16 | (c) counterfactual simulation, 1 Aug 2021–31 Jul 2022 |
| Cernera et al., sniper bots in rug-pull pools https://arxiv.org/abs/2206.08202 | created 2022-06-16, latest version 2024-09-02 (arXiv API) | (a) measured |
| Szwajcok et al., Meme Coin Factories https://arxiv.org/abs/2609.10246 | created 2026-09-09 (preprint, not confirmed peer reviewed) | (a) measured, all 15M pump.fun coins in two years (random samples of transaction data analysed) |
| Gafarov, early-buyer groups https://arxiv.org/abs/2610.39458 | created 2026-10-29 (single-author preprint, not confirmed peer reviewed; one of three Gafarov papers in this batch) | (a) measured |
| crypto.news report on Bubblemaps posts https://crypto.news/bubblemaps-hidden-wallets-crypto-influencers/ | Bubblemaps X post 2026-11-06; article dated 2026-11-07 per Overseer 1 | (b) vendor allegations |
| Jia & Sun, Polymarket copy test https://arxiv.org/abs/2610.34754 | created 2026-10-26 (preprint, not confirmed peer reviewed) | (a) small live test |
| Arkham API Guide, Core Principles https://arkm.com/api/docs | page said "Last updated: January 2026" when scraped earlier this session | vendor documentation: "Attribution is probabilistic, not binary claims" |

The Lookonchain feed item previously cited (https://m.lookonchain.com/feeds/76326, "Specter" / Arkham / THORChain mis-tag) is dropped. Overseers 2 and 3 re-fetched that URL and found a generic feed with no such item, no "Specter", and no THORChain claim. I could not re-source it. Arkham's own wording on attribution remains the API Guide quote above (on `/api/docs`, not the marketing page `/api`; Overseer 3 looked at `/api` and correctly did not find the sentence there).

## What the sources say
- Qin et al.: Ape "could have yielded 148.96M USD in profit on Ethereum, and 42.70M USD on BNB Smart Chain" over one year (simulated), by copying/front-running pending profitable transactions. Mechanism proof, not realized profit.
- Cernera et al.: 130 flagged sniper-bot addresses swapped in 68.7% of rug-pull pools; 31% of their swaps land in the same block as the first liquidity add.
- Szwajcok et al.: strategic actors "often bypass the platform interface and implement these strategies in a highly automated and low-latency fashion"; classes: wash trading, creator address obfuscation, coordinated sell, copycat coins, social-media manipulation; third-party "Market-Manipulation-as-a-service" tools exist.
- Gafarov: late buyers' net cash flow is negative while group members extract more than placebo; a follower at the earliest group signal loses out of sample in all 32 configurations.
- Bubblemaps via crypto.news (allegations): for one influencer, wallets "typically began selling within three minutes of a callout" across 49 promotions (about $125,000 estimated earnings); for another, 534 recommendations in the first half of October with about $130,000 estimated, roughly 40% from trading and 60% from callout rewards, and Bubblemaps said the person acknowledged the methods; a public wallet showed a $70,000 loss while allegedly connected wallets showed $270,000 in gains. Bubblemaps itself called its conclusions "analysis and estimates". Individual names are omitted here and should stay omitted.
- Cielo release notes (Nov 2026): "copy a dev wallet with a Solana trading agent and turn on Snipe token launches to buy their next launch straight away, on any launchpad". Cielo homepage also lists 500k labeled wallets sourced from "fomo, Pump, Axiom, GMGN and more" (vendor claim), which suggests labels propagate across platforms and can be gamed once a wallet enters a leaderboard (my inference). Auto-snipe/copy agents are rejected as tools.

## How we could test it
A bait-detector backtest is not run here. If built later as research, it belongs in the Backtester specs: for tracked "smart" wallets, measure the share of buys followed within N minutes by a sell from a funding-linked wallet, versus placebo wallets. Keep outputs wallet-level with confidence and evidence links. No live capital. Do not cite a prevalence rate until that test exists.

## Risks
- Attribution error: calling a wallet "bait" or "insider" wrongly is both a modeling error and a reputational/legal risk; keep outputs wallet-level. Legal review required before person-level attribution.
- Vendor allegations are one-sided and may not be independently verifiable (Bubblemaps is also a product vendor).
- Adversarial adaptation: once bait filters exist, operators rotate wallets.
- Exit-liquidity trap: if our own tracking becomes popular it becomes a target; no operational use without latency and slippage proof.

## Venue, legal, and uncovered flags
- **Binance.US:** No direct execution path. The Owner buys manually on a spot venue (per owner). This idea concerns on-chain DEX / launchpad tokens that were not checked, token by token, against the Binance.US list, and as a class are not the listed-spot market. Research / due-diligence note only unless a specific listed asset is later brought in scope.
- **Legal:** Legal review is required before person-level attribution, named-individual labelling, or storing mixer-linked address sets. Outputs stay wallet-level.
- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buying as a detector, and "no catalyst". Those checks have to come from elsewhere (see `2026-12-03-whale-backtest-specs.md`).

## Hype / pump-and-dump flags
Callout-reward ecosystems (launchpad affiliate payments and rankings, per Bubblemaps' criticism) create direct incentives to pump. Treat any influencer-linked buy as potential promotion.

## Not measured / gaps
Share of "smart money" wallets that are promotional/bait: not measured. Bubblemaps's Nov 2026 influencer cases are allegations.
