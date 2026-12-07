---
date: 2026-12-03
topic: Whale lineage — insider/bundle cluster screening at launch (supply held by linked wallets)
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: moderate (dataset + a simulated selection result; many vendor case studies are anecdotes)
papers_2026: not confirmed peer reviewed
binance_us: no direct execution path (research only)
legal: review required before person-level attribution
overseer_verdict: O1/O2/O3 all SHRINK — negative/veto filter only, not a buy screen
---

# Launch bundle / insider-cluster screen

## Plain-English summary
At a token's launch, a cluster of wallets that look independent (many small holders, similar timing, common funding) may actually belong to one party and hold a large share of supply. Tools like Bubblemaps draw these clusters; the MELT dataset measures them at scale on Solana. The practical use is as a negative filter (avoid launches with big linked-wallet supply), not a buy signal. MELT's own selection simulation cuts average loss but the filtered basket still loses money before costs: the best model loses 26.64% per unit invested vs 60.71% with no model (top-100, test set), buying at the migration price and selling at random times in the next hour, on migrated tokens only, with no fees or slippage stated. Allowed use after overseer review: veto/downgrade only.

## Sources (with dates) and evidence class
| Source | Date | Class |
|---|---|---|
| Hu et al., MELT: Behavioral Trace Dataset for High-Risk Memecoin Launch Detection https://arxiv.org/abs/2602.13480 | created 2026-02-13, latest version 2026-05-21 (arXiv API; preprint, not confirmed peer reviewed) | (a) measured dataset; (c) for the selection "strategy" (random exits, no costs) |
| Gafarov, early-buyer groups https://arxiv.org/abs/2610.39458 | created 2026-10-29 (single-author preprint, not confirmed peer reviewed; one of three Gafarov papers in this batch) | (a) measured; explicitly negative on following groups; signals "add no information beyond early curve state" |
| Li et al., "Catching the Rug: Early Prediction of Fraudulent Memecoins on Solana" https://arxiv.org/abs/2608.20271 | created 2026-08-20, latest version 2026-11-08 (arXiv API; preprint, not confirmed peer reviewed) | (a) ML on 6.4M tokens over 7 months, first 5 minutes of trading |
| Bubblemaps, "The $LIBRA Playbook" https://blog.bubblemaps.io/the-libra-playbook-how-one-cluster-drained-87-million-in-a-single-hour/ | published 2026-06-30T11:36:11Z (page metadata `article:published_time`; modified 2026-11-26) | (b) vendor case study |
| crypto.news on Bubblemaps hidden-wallet allegations https://crypto.news/bubblemaps-hidden-wallets-crypto-influencers/ | Bubblemaps X post of 2026-11-06; article dated 2026-11-07 per Overseer 1 | (b) claims; vendor describes its output as "analysis and estimates" |

## What the sources say
- MELT dataset: "on average, 36.5% of token supply is held by coordinated accounts" (bundle-trace linking). The paper's dataset table lists 41,470 launches and 218,530,716 transactions. Construction text describes identifying memecoins that completed migration from Pump.fun to a DEX, so the 41,470 figure is a migrated-token set. The paper cites an external source (Smithii, 2025) that "less than 2% ever reach the migration stage"; that <2% figure is not MELT's own census of all Solana launches. Any MELT filter result is therefore conditional on the migrated subset (survivorship).
- MELT Table 10 ("Performance of memecoin selection"), read from the full text this revision: tokens are ranked by predicted risk score and the top-k are selected on the test set. "For each selected memecoin, we use the price at migration as the purchase price and compute the average loss by randomly sampling 100 selling timestamps within the following hour." Precision is the share of non-high-risk tokens among those selected; loss is "the percentage loss incurred when investing one unit of capital." Results:

  | Model | Top-100 precision | Top-100 loss (%) | Top-200 precision | Top-200 loss (%) |
  |---|---|---|---|---|
  | w.o. model | 0.2540 | 60.71 | 0.2650 | 64.84 |
  | LR | 0.7000 | 34.06 | 0.6200 | 36.50 |
  | RF | 0.7600 | 30.34 | 0.7300 | 33.72 |
  | XGBoost | 0.7500 | 31.45 | 0.7400 | 33.15 |
  | LGBM | 0.7400 | 31.99 | 0.7250 | 34.15 |
  | MLP (best) | 0.8000 | 26.64 | 0.7550 | 31.47 |

  The authors write that MLP "reduc[es] financial loss by 34 percentage points." That is a loss reduction, not a profitable strategy: the best model still loses 26.64% per unit (top-100) versus 60.71% with no model. The method text around Table 10 does not mention fees or slippage. I did not inspect the git-disl/MELT code, so cost handling in code is unconfirmed; treat Table 10 as before costs. Labels use post-migration price movement, the same period used to score loss, so the test is partly circular (Overseer 2). The 7:3 chronological split is stated in the paper (Overseer 1). This is a 122-feature ML ranker, not the simple linked-supply-share rule proposed below.
- Li et al.: "a vast majority of these memecoins exhibit rug pull characteristics within one hour of launch"; models use the first 5 minutes of trading. Table VI (full text, this revision): same-domain training (Raydium or PumpFun) is "stable", with MCC scores around 0.25–0.36 across most models; cross-DEX prediction (e.g. Raydium→PumpFun) drops MCC to near zero or negative for nearly all models. Tree models (Random Forest, XGBoost) are more robust. Training on a fused Raydium∪PumpFun set and testing on PumpFun: XGBoost MCC 0.3947, Random Forest MCC 0.3942, better than PumpFun→PumpFun (0.3562 and 0.3558). The authors report AUCPRC "exceeding 0.8 in certain settings" and also say "these results are not yet sufficient for real-world deployment." A 5-minute prediction window and a 1-hour alert window are used. Exact per-cell precision and recall were not isolated as standalone columns in the passages I read (F1 and AUCPRC/MCC are what Table VI reports).
- Gafarov: raw co-buy clustering "collapses into one giant component" and "ranks tokens at least as well as the groups, so the value of the structure is descriptive"; group "rules keep a precision of about one half to three quarters" on a hold-out, but signals often "arrive when the curve already holds 20 SOL" and "add no information beyond early curve state".
- Bubblemaps (vendor, dated 30 Jun 2026): says 82% of LIBRA supply sat in one wallet cluster and the team extracted roughly $87 million in an hour. Treat as vendor claim; I did not re-derive it.
- crypto.news summary of Bubblemaps's Nov 2026 posts: examples where public influencer wallets lost while allegedly connected wallets gained; "dozens of newly created wallets" each holding 0.5%–1% of supply (claims). Names omitted.

## How we could test it
The simple linked-supply filter test is not run here. The pre-registered design is in `2026-12-03-whale-backtest-specs.md`. It must show incremental value over early curve state (the failure Gafarov documents) and include costs (at least ~2% per side from Gafarov 2610.41597 as a floor, plus slippage). MELT-style random exits within an hour are not accepted as a strategy result (Overseer 2).

## Risks
- False clustering (common CEX/bridge/router funder) flags legit tokens; false negatives when bundles use clean funders.
- Cluster maps are probabilistic ("wallets likely controlled by the same entity" per Bubblemaps' own blog); a visible cluster can be sold before you can act (rugs measured within minutes/1 hour).
- Using the filter as a buy signal is a trap: a clean-looking cluster map does not mean no pump-and-dump by others. The MELT selected basket still loses ~27% before costs.
- Vendor incentive: Bubblemaps promotes its own tool in case studies.
- Survivorship: MELT results apply to migrated tokens only.

## Venue, legal, and uncovered flags
- **Binance.US:** No direct execution path. The Owner buys manually on a spot venue (per owner). This idea concerns on-chain DEX / launchpad tokens that were not checked, token by token, against the Binance.US list, and as a class are not the listed-spot market. Research / due-diligence note only unless a specific listed asset is later brought in scope.
- **Legal:** Legal review is required before person-level attribution, named-individual labelling, or storing mixer-linked address sets. Outputs stay wallet-level.
- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buying as a detector, and "no catalyst". Those checks have to come from elsewhere (see `2026-12-03-whale-backtest-specs.md`).

## Hype / pump-and-dump flags
The earlier draft cited an X post ("3 checks before you buy a memecoin", https://x.com/i/status/2127841705118363672) as marketing/education. Overseers 2 and 3 asked that it be dropped: it is a 6-follower account with no independent evidence (LICK 40% and HAWK 16% unverified; the LIBRA 82% figure only repeats Bubblemaps). It is no longer used as a source.

## Not measured / gaps
Whether a simple linked-supply-share rule (as opposed to MELT's 122-feature model) adds information beyond early curve state, net of costs. Independent false-merge rates for Bubblemaps. Per-cell precision/recall for Li et al. (F1/MCC/AUCPRC quoted instead).
