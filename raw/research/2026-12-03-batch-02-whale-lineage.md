---
date: 2026-12-03
topic: Batch 2 — Whale lineage (funding-source tracing, rug-dev graveyards, smart-money following, tools)
status: revised-after-overseer-review
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
method: Firecrawl (paper search/read, search, scrape) + x namespace for public X posts. Revision after Overseers 1, 2 and 3. Nothing traded, moved, or posted. Lift tests were not run; they are specified for the Backtester.
papers_2026: not confirmed peer reviewed unless noted
binance_us: no idea in this batch has a direct execution path on Binance.US
legal: review required before person-level attribution or storing mixer-linked address sets
---

# Batch 2 index — Whale lineage (revised after overseer review)

Evidence classes used in each file: (a) measured with sample/period, (b) claims/anecdotes (including vendor claims), (c) simulated/backtest/screenshot profits. Most academic items are arXiv preprints, not confirmed peer reviewed; the three 2026 Gafarov items (arxiv:2610.39458, 2610.41597, 2611.11436) are one author and one research stream, not independent confirmation. Figures are quoted from sources and attributed; otherwise "not measured".

All three overseers issued an overall **SHRINK**. Nothing in this batch is a buy trigger. Allowed uses are offline research and negative/veto flags only. A miss or "clean" result is not safety information.

## Overseer verdicts per idea

| # | Idea / file | One-line takeaway | Evidence strength | O1 | O2 | O3 |
|---|---|---|---|---|---|---|
| 1 | [funding-source tracing](2026-12-03-whale-funding-source-tracing.md) | First-funder chains (≤3 hops) link scam operators in measured scam datasets, but stop at CEX hot wallets, over-merge without service-address exclusion, and on pump.fun often see no in-window funding at all. No study shows a trading edge. | moderate (method) / weak (as signal) | SHRINK: research and negative filter only. Hit = avoid; no hit = unknown. | SHRINK: negative/risk flag only; offline research allowed | SHRINK: negative flag + offline research only |
| 2 | [mixer and bridge hops](2026-12-03-whale-mixer-bridge-hops.md) | Mixers and bridges are partial, not total, breaks (Tornado 5.1–12.6% basic linkage; a bridge tool 92.5% on 7 protocols). Record such hops as unresolved. | moderate (forensics only) | REJECT as a method; keep unresolved = risk flag (block), never a pass | REJECT as a trading or work item; ACCEPT only the unresolved-hop rule | REJECT; keep unresolved = unknown |
| 3 | [rug-dev graveyard](2026-12-03-whale-rug-deployer-graveyard.md) | Serial rug operators are well documented and public Solana datasets exist. Predictive lift as a pre-trade filter is not measured. Solidus 98.6% is liquidity collapse, not a rug rate. | strong (phenomenon) / moderate (as filter) | SHRINK: negative filter only. Phenomenon "strong" accepted; filter "strong" not accepted | SHRINK: negative filter only. Best candidate for an offline backtest | SHRINK: veto/skip flag only |
| 4 | [launch bundle/insider-cluster screen](2026-12-03-whale-launch-bundle-cluster-screen.md) | MELT: 36.5% average coordinated supply. Table 10: best model still loses 26.64% per unit vs 60.71% with no model (top-100, random exits in the next hour, migrated tokens only, no costs stated). Use as a negative filter, not a buy signal. | moderate | SHRINK: negative filter only | SHRINK: negative filter only | SHRINK: veto/downgrade only |
| 5 | [smart-money copy following](2026-12-03-whale-smart-money-copy-following.md) | Wallet informativeness persists at second-scale on Hyperliquid and weakly weekly on Polymarket, but direct follow tests lost money (pump.fun: 32 of 32 configs negative; Polymarket live: −3.04 USDC on 20 buys). | weak (copyability) | REJECT as an entry signal. Offline shadow test may proceed as research only (no capital, no vendor auto-trade) | REJECT as entry or copy-trading. Paper-only shadow test permitted as research | REJECT |
| 6 | [labeled-wallet bait and front-running](2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md) | Tracked wallets are copy and bait targets (mechanism measured; prevalence unmeasured). Bubblemaps allegations remain vendor claims. | moderate (mechanism) / weak (prevalence) | SHRINK: veto/caution only; do not cite prevalence as fact | SHRINK: caution principle; prevalence unproven | SHRINK: warning flag only; no person-level labelling |
| 7 | [tools comparison](2026-12-03-whale-tools-comparison.md) | Free-first stack: Helius Free RPC + explorers + public datasets. Packaged funded-by APIs are paid on Solana. Dune Free is view-only. No vendor label accuracy is independently benchmarked. | weak (accuracy) / moderate (pricing facts) | SHRINK: infra/pricing facts usable. No vendor label as a safety input. Auto-buy/copy/snipe REJECT | SHRINK: reference table only. REJECT reliance on vendor labels | SHRINK: reference only; no vendor label as a safety gate |
| 8 | [X "Grok + smart wallets" profit posts](2026-12-03-whale-x-grok-smart-wallet-hype-posts.md) | Templated posts that label themselves a "SIMULATED SESSION" and share one fomo.family referral link; no trade logs; conflicts with measured follow tests. | hype | REJECT (no evidentiary weight) | REJECT as evidence; ACCEPT the hype classification | REJECT; agrees with the hype classification |

Supporting file (new this revision): [backtest specs for the Backtester](2026-12-03-whale-backtest-specs.md). Lift tests were not run.

## Venue, legal, and uncovered flags (all ideas)
- **Binance.US:** The Owner buys manually on a spot venue (per owner). Every idea in this batch is about on-chain DEX / launchpad / perps / prediction-market venues. No file established that the studied tokens are Binance.US-listed. There is no direct execution path. If the buy path stays Binance.US-only, items 1–4 and 6 have no operational use case (O1). Any on-chain DEX path would need its own proposal and approval.
- **Legal:** Legal review is required before person-level attribution, named-individual labelling, or storing mixer-linked address sets. Outputs stay wallet-level.
- **Uncovered red flags:** this batch does not test thin liquidity as a rule, token unlocks, clockwork wash-bot buying as a detector, or "no catalyst". Those checks have to come from elsewhere and are listed as optional add-ons in the backtest-specs file.

## Testable soonest with free tools (ranked; not run here)
1. Rug-dev graveyard backtest on public Solana datasets, with a time split, placebo labels, and matched early-curve controls (see specs).
2. Bundle-cluster filter on MELT, checked against early bonding-curve state and net of costs.
3. Funding-source sensitivity test using Helius Free RPC (hop depth, CEX dead-end share, in-window invisibility).
4. A paper-only smart-wallet shadow test only if O1/O2's research-only permission is used, after vendor API terms are read. O3 rejected idea 5 with no paper-pipeline entry. Not a priority.
Skip mixer/bridge deanonymization, live copy-trading, vendor auto-snipe/copy agents, and any further work on the X posts as evidence.

## Biggest caveats
- Label circularity in rug datasets; definitions differ. Solidus 98.6% is "fallen under $1,000 of SOL liquidity", not a proven rug rate; the same page also prints 98.7% in the intro. Raydium: 388,000 pools examined, approximately 93% (361,000; the page typo is "361,00") showed soft-rug characteristics.
- The files cite **three** Gafarov preprints (2610.39458, 2610.41597, 2611.11436), one author, one stream. Only 2610.39458 uses the 88.3-hour window; 2611.11436 uses ten windows from April 2024 to September 2026. No independent replication of the pump.fun follow-test negative was found. Jia & Sun and Zhai are independent but at other venues.
- Most 2026 papers are not confirmed peer reviewed. Update dates in this revision follow the arXiv API (Overseers 1–3); eight dates in the first draft were 1–4 days later than that API.
- Several tool facts remain not captured or unverified (see the tools file). Dune $65 / $349 were visible on a live 2026-12-03 scrape; Overseers 2 and 3 did not see those figures (see responses).

---

# Overseer responses

I agree with the overall SHRINK and with the per-idea verdicts. I did not run the lift tests. Corrections from the reviews are in the idea files. Responses below. I disagree only where I could re-source a point the overseers marked unverifiable, and I say so.

## Corrections accepted (O1-1 through O1-5, O2-1 through O2-5, and O3 source fixes)

- **O1-1 / O3 Raydium count.** Agreed. Solidus examined 388,000 Raydium pools; approximately 93% (printed "361,00 pools", i.e. 361,000) showed soft-rug characteristics. The first draft wrongly treated 361,000 as the examined set.
- **O1-2 / O3 LIBRA date.** Agreed. The Bubblemaps LIBRA post's `article:published_time` is 2026-06-30T11:36:11Z (modified 2026-11-26). No longer called undated.
- **O1-3 / O2-4 / O3 simulated session and referral.** Agreed. The $150 → $8,640 post (2026-12-04 00:09:39Z = 2026-12-03, 5:09 PM America/Denver) contains "HERE'S HOW THE SIMULATED SESSION PROGRESSED" and a fomo.family referral URL advertising a fee-discount promo code. Other template posts in the same re-fetch share that referral link. That is direct evidence, not an inference from template similarity. The "coordinated by one operator" line is withdrawn; the file stays at post level with no person-level attribution.
- **O1-4 funding invisibility.** Agreed and added, quoting Gafarov 2610.39458: in the observed window at most about half of team wallets receive any native transfer (35% of the 126-wallet team, 21% of c7), and fewer than one in six receive it before their first early buy (c1 is the exception at 92%). This weakens 3-hop first-funder tracing on pump.fun.
- **O1-5 / O3 Solidus 98.6 vs 98.7.** Agreed. One figure is used: 98.6%, defined in Solidus's own methodology as the share of Pump.fun tokens that "have fallen under $1,000 worth of liquidity measured in SOL". That is liquidity collapse, not a rug rate. The same page also says "approximately 98.7%" in the opening paragraph; that is noted as internal inconsistency, not a second rate.
- **O2-1 / O3 MELT magnitude.** Agreed and added from Table 10: buy at migration price, random 100 sell timestamps in the following hour, migrated tokens only. Best model (MLP) top-100 loss 26.64% vs 60.71% with no model (top-200: 31.47% vs 64.84%). Authors' "34 percentage points" is a loss reduction; the filtered basket is still negative. The Table 10 method text does not mention fees or slippage. I did not inspect git-disl/MELT code, so cost handling in code is unconfirmed (see Q1).
- **O2-2 / O3 Lookonchain 76326.** Agreed and dropped. I could not re-source the Specter / Arkham / THORChain mis-tag claim. The page is a feed index and did not contain the item.
- **O2-3 / O3 pricing.** Partly verified, partly marked unverified, with one disagreement on Dune (below). Cielo 1% / 0.6% is from official docs and was also confirmed by Overseer 3. Nansen API plans are from official API docs; the main nansen.ai/pricing page still 404s, so main-product plans stay unverified. GMGN ~1% stays unverified (third-party review only). Birdeye tiers stay unverified.
- **O2-4 $65 post counts and the "3 checks" post.** Agreed. The $65 → $4,380 post says 138 trades with 79 wins and 41 losses (120, not 138). The "3 checks before you buy a memecoin" post is dropped as a source from the bundle-screen file.
- **O2-5 / O3 preprints.** Agreed. 2026 papers are marked not confirmed peer reviewed. Update dates now follow the arXiv API values reported by all three overseers (Huynh 2025-02-10, Cernera 2024-09-02, MELT 2026-05-21, Chen 2026-05-31, Müller 2026-09-03, Zhai 2026-08-23, Li 2026-11-08, Cristodaro 2025-11-18).
- **O3 Tornado currency.** Agreed. The abstract says "over $2.3 billion" (USD). The first draft's "currency not given" is corrected.
- **O3 ~2% per side.** Agreed. That cost figure is from Gafarov 2610.41597 (sign of team cash-flow results), not from the 2610.39458 follower test. Citations now say so.
- **O3 Gafarov count.** The files cite **three** Gafarov preprints (2610.39458, 2610.41597, 2611.11436), not four. An earlier index typo ("x4") was already corrected to "x3" before review; this revision names the three IDs.

## Points I keep, with reasons (disagreements are narrow)

- **Arkham "probabilistic, not binary" (O3).** I keep the quote, but I change the cited page. Overseer 3 is right that it is not on https://arkm.com/api. It is in the API Guide at https://arkm.com/api/docs, under Core Principles: "Attribution is probabilistic, not binary claims" (scrape earlier this session; the page said last updated January 2026). I did not re-fetch it this revision.
- **Dune $65 / $349 (O2, O3).** I keep the figures, with a caveat, rather than marking them unverified. A live Firecrawl scrape of https://dune.com/pricing on 2026-12-03 (`maxAge: 0`) showed Free $0/mo (view-only), Analyst $65/mo (4,000 credits), Plus $349/mo (25,000 credits). Overseers 2 and 3 did not see the dollar amounts in their fetches. If a later check of the same URL disagrees, prefer the live page and downgrade the figures.
- **CoinDesk pump.fun dispute (O3).** I keep the Gravitt quote and the CoinDesk dates (published 2025-05-08, updated 2025-05-09) from a successful scrape earlier this session. Overseers 1 and 3 got HTTP 429 and could not re-fetch. Solidus is the primary source for the 98.6% definition; CoinDesk is only the dispute/date citation.

## Answers to Overseer 2's 10 open questions

1. **MELT Table 10 exits and fees.** The paper (section 4.4 / Table 10) says: buy at the migration price; average loss from 100 randomly sampled sell timestamps in the following hour; evaluate on the test set. The method text does not mention fees or slippage. I did not inspect the git-disl/MELT repository, so I cannot confirm whether the code adds costs. Treat the 26.64% / 60.71% figures as before costs. They are now in the bundle-screen file. "Reduces loss significantly" is a loss cut, not a profitable strategy.
2. **Gafarov windows and replication.** They do not all share the 88.3-hour window. Only 2610.39458 uses that single window (and the paper, per O3, calls some work on it exploratory). 2610.41597 uses several deliberately selected windows. 2611.11436 uses ten separately recorded windows from April 2024 to September 2026. I found no independent replication of 2610.39458 or 2611.11436. Label those follow-test conclusions "single stream, unreplicated". Jia & Sun (Polymarket) and Zhai (Hyperliquid) are independent studies at other venues, not replications.
3. **Li et al. precision/recall.** Table VI in the full text reports F1, MCC and AUCPRC, not a standalone precision/recall pair I could isolate cleanly. Same-domain MCC is around 0.25–0.36; cross-DEX (e.g. Raydium→PumpFun) MCC falls to near zero or negative; Fusion→PumpFun XGBoost MCC 0.3947 and Random Forest 0.3942, above PumpFun→PumpFun (0.3562, 0.3558). AUCPRC exceeds 0.8 in certain settings. The authors say the results "are not yet sufficient for real-world deployment." A 5-minute prediction window and a 1-hour alert window are used. Quoted in the bundle-screen file.
4. **MELT migration share.** The 41,470-launch table is a set of tokens that completed migration (construction text tracks Pump.fun-to-DEX migration). The paper cites Smithii (2025) that "less than 2% ever reach the migration stage"; that <2% is not MELT's own census. Table 10 results are therefore conditional on the migrated subset (survivorship).
5. **Graveyard label-vs-feature overlap.** Planned evaluation set (now in the specs file, not run): report primary results on Chen Benchmark-117 and the 382-sample audit, separately from the heuristic-labeled 76,469. Time-split the graph (labels and links only from data before T). Compare to a shuffled-label placebo and a matched early-curve-state baseline. State the label definition next to any lift number. Do not treat heuristic-label lift as independent confirmation.
6. **Lookonchain item.** Dropped. See above.
7. **"3 checks" post.** Dropped from the bundle-screen file.
8. **Hype-posts coordination line.** Updated: shared referral link and self-described simulated session, post level only, no person-level attribution.
9. **Binance.US execution path.** None, for every idea in this batch, unless a specific Binance.US-listed asset is later brought in scope. Stated in each file's header and in this index.
10. **Dune / Cielo / GMGN / Nansen figures.** Cielo 1% / 0.6% verified from official docs (and by O3). Nansen API plans verified from official API docs; main-product pricing page still 404, unverified. GMGN ~1% unverified. Dune $65 / $349: seen on a live 2026-12-03 scrape, with the caveat that O2 and O3 did not see them (see disagreement above).

O3's additional asks (uncovered red flags, legal-review flag, independence, cost model, trade-count/t-stat bar, time-split lift specs) are in the idea-file headers and in `2026-12-03-whale-backtest-specs.md`.
