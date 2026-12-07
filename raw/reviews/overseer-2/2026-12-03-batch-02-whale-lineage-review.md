---
reviewer: Crypto Overseer 2
review_date: 2026-12-03
batch: 02 (whale lineage)
status: independent verdict (did not read other overseers' reviews or transcripts)
inputs:
  - <brain-root>/raw/research/2026-12-03-batch-02-whale-lineage.md (index)
  - 2026-12-03-whale-funding-source-tracing.md
  - 2026-12-03-whale-mixer-bridge-hops.md
  - 2026-12-03-whale-rug-deployer-graveyard.md
  - 2026-12-03-whale-launch-bundle-cluster-screen.md
  - 2026-12-03-whale-smart-money-copy-following.md
  - 2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md
  - 2026-12-03-whale-tools-comparison.md
  - 2026-12-03-whale-x-grok-smart-wallet-hype-posts.md
verification_done: arXiv metadata for all 23 cited IDs via the arXiv API; full-text number checks on 10 key papers; fetch of vendor/news pages; read-only fetch of 5 cited X posts
risk_limits_applied: 0.5% risk/trade, 1x max exposure, reward:risk >= 1.5, 2% daily loss stop, max 5 open positions, stop with every buy. Path to live: backtest -> 30 days paper -> small size -> the Owner's approval. (Limits only tightened, never loosened.)
---

# Overseer 2 review: Batch 2, Whale lineage

## 1. Overall verdict: SHRINK (research-only; nothing advances toward trading)

The batch is honest and well attributed. The Researcher's evidence classes and caveats hold up under spot-check. The sources are real, and the figures I checked match the papers.

What the evidence supports:
- Serial rug operators exist and are linkable.
- Launch-time linked-wallet supply and deployer history are plausible negative filters.
- Following labeled wallets does not produce a retail-executable edge in any measured test the Researcher found.

Nothing in the batch is a positive entry signal. No idea clears the bar of 100+ trades, t-stat > 3, fees and slippage counted, and a holdout.

Outcomes:
- 1 idea is REJECT as evidence (the X profit posts).
- 2 ideas are REJECT as trading signals (smart-money copy-following, mixer/bridge tracing).
- 5 ideas are SHRINK. Rug-dev graveyard and bundle screen are the two worth an offline backtest as negative filters only.

Practical fit: The Owner buys manually on a spot venue (per owner). The batch is almost entirely about Solana/pump.fun/DEX-launched tokens, with some Base and EVM material. Those tokens, deployers and launchpads are not available on Binance.US. Binance.US lists vetted spot assets, with no deployer wallets, bonding curves or launch-minute entries. The batch therefore has no direct execution path for the Owner. Its only possible use is as a due-diligence or avoidance filter if the Owner ever buys an on-chain token outside Binance.US. That would be a separate approval and outside the current path-to-live.

## 2. Per-idea verdicts

| # | Idea | Verdict | Main reasons |
|---|---|---|---|
| 1 | Funding-source tracing (<=3 hops) | **SHRINK**: negative/risk flag only; offline research allowed | Method is well documented for grouping scammers (Huynh et al. 37.1% / 44.3% of scammer addresses covered by funding patterns, on already-identified scams). Dead-ends at CEX hot wallets and over-merges (Gafarov: raw clustering "collapses into one giant component"). No source measures trace accuracy on EVM or Solana against independent ground truth. No trading edge shown. Labels partly circular (same heuristics). Packaged funded-by APIs are paid. Person-level attribution not legally reviewed. |
| 2 | Mixer and bridge hops | **REJECT** as a trading or work item. **ACCEPT** only the rule "record a mixer or unsupported-bridge hop as unresolved" | Forensic/AML evidence only (Tornado 5.1-12.6% basic linkage; XSplicer 92.5% on 7 self-chosen protocols, authors' own evaluation). No exposure rate for memecoin deployers is measured, which is an unknown safety input, so REJECT for that check. Added legal exposure (mixer/sanctions data handling, flagged by the Researcher as not researched). Low payoff. |
| 3 | Rug-dev graveyard | **SHRINK**: negative filter only. Best candidate for an offline backtest | Strongest evidence that the phenomenon exists (Cernera: 1% of addresses create 20-25% of tokens; Chen et al. Solana dataset with 0.26% audited false-positive rate). The pre-trade predictive lift is explicitly unmeasured. Labels are heuristic-derived (circular). Slow rugs are missed (9 of 100 sampled "non-rug" tokens were missed in Chen). Operators rotate funders. "Dev is clean" is not a buy reason. Vendor figures (Solidus 98.6%) are definition-dependent. Not executable on Binance.US. |
| 4 | Launch bundle / insider-cluster screen | **SHRINK**: negative filter only | Gap in the Researcher's file: I read MELT (2602.13480) in full. Its Table 10 shows model-guided selection still **loses** about 26.6-36.5% per unit invested, versus 60.7-64.8% for no model. It is a loss reducer, not a profitable strategy. The test buys at migration price and sells at random times within the next hour. Labels come from post-migration price movement, the same outcome used to score "loss", so the test is partly circular. It covers only tokens that reached migration (survivorship), and the Table 10 method text mentions no fees or slippage. Gafarov: group signals "add no information beyond early curve state". Linked-wallet share is probabilistic (Bubblemaps' own wording). Not executable on Binance.US. |
| 5 | Smart-money copy-following | **REJECT** as an entry signal or copy-trading. A paper-only shadow test is permitted as research | Direct follow tests lose: Gafarov, 32 of 32 configurations negative out of sample, -7% to -4% mean net return per trade under event-level costs, no better than random entry. Jia & Sun live test: 20 buys, -3.04 USDC. Paper +44.18 pUSD turns to -11.89 pUSD without the single largest event. 13 of 20 live fills were above source price. Zhai's informativeness is real but at 0.5-10 s horizons on Hyperliquid perps, so it is unusable by a delayed manual follower. Ranking wallets on past PnL is a hindsight trap. Follower fees: vendor-stated 1% / 0.6% (not independently verified by me). Cannot be done on Binance.US. |
| 6 | Labeled-wallet bait and front-running | **SHRINK**: use as a caution principle (labeled wallet buying = possible exit-liquidity bait). Prevalence claims are unproven | The mechanism is credible (Qin et al. simulation: 148.96M USD on Ethereum / 42.70M USD on BNB Smart Chain, a counterfactual, not realized profit; Cernera sniper bots in 68.7% of rug-pull pools). Prevalence of bait wallets rests on Bubblemaps allegations carried by crypto.news (verified in the article). Bubblemaps is a vendor and calls its output "analysis and estimates". Defamation risk: the article names individual influencers. The Researcher omitted names, and I recommend we do not store or republish them. |
| 7 | Tools comparison | **SHRINK**: reference table for pricing and API facts only. **REJECT** any reliance on vendor labels or "smart money" tags | No independent label-accuracy benchmark exists for any vendor. Several vendors earn fees on follower trades (conflict of interest). Pricing facts mostly verified (see section 3). Dune plan prices and the Cielo fee figures could not be confirmed by me. Terms of service for label use or scraping are not reviewed. |
| 8 | X "Grok + smart wallets $150 to $8,640" posts | **REJECT** as evidence. **ACCEPT** the Researcher's classification as hype | Verified from the live posts: they describe their own results as a "SIMULATED SESSION". They show no trade log, fees or losses. Each carries a referral/promo funnel (a fomo.family referral link, a "COMMENT 'GUIDE BOT'" lead-in, and a promo-code article). They conflict with the measured follow tests. See section 3 for details. |

## 3. Source spot-check results

### 3a. arXiv (all 23 cited IDs resolved via the arXiv API; title, authors and dates match)
All of these resolve and match the Researcher's titles and authors:
- 2412.10993, 2610.39458, 2602.13480, 2607.07414, 2610.41888, 2504.07132, 2603.24625, 2206.08202
- 2109.00229, 2609.10246, 2610.41597, 2403.16082, 2608.20271, 2608.04373, 2610.34754, 2611.11436
- 2303.17877, 2510.09433, 2609.18158, 2608.17532, 2308.01703, 2201.06811, 2511.15463

- **Minor date drift (immaterial, probably listing/time-zone):** the Researcher's "updated" dates differ from the arXiv API by 1-4 days. Examples: MELT 05-25 vs 05-21; Chen 06-02 vs 05-31; Zhai 08-25 vs 08-23; Li 11-10 vs 11-08; Cernera 2024-09-04 vs 09-02; Huynh v2 02-11 vs 02-10.
- **Single-author concentration confirmed:** 2610.39458, 2610.41597 and 2611.11436 are all by Fail Gafarov (Kazan Federal University). All were posted within about 10 days (2026-10-29, 2026-10-30, 2026-11-08), none peer reviewed, and they share data and an author. Treat them as one stream. Zhai (2608.04373) is also single-author. Jia & Sun and the Chen et al. papers are multi-author.
- **Preprints:** none of the 2026 items is confirmed peer reviewed.

### 3b. Quoted figures checked against full text (all matched)
- **Jia & Sun (2610.34754):**
  - 1,541,104 wallets; 68.66% with negative PnL; top 1% hold 89.2% of positive profits.
  - 2.63x odds; AUC 0.681 vs 0.577.
  - Paper +44.18 pUSD; -11.89 without the largest event.
  - 20 live purchases, -3.04 USDC; 13 of 20 above source price; mean gap +0.00619; confirmation gaps 46-188 s.
  - The authors say the gaps "cannot be attributed solely to execution delay".
- **Zhai (2608.04373):** 147,113 wallets; rank correlation 0.52; R² to 12.31%, "13.2% gain (t = 9.2)"; the 1.25 / 2.11 bp markouts and 91.3% of 231 wallets are present in the text.
- **Gafarov (2610.39458):** abstract quotes match exactly (32 configurations, giant component, "no information beyond early curve state", "evaluation errors"). Costs are modeled in the paper (event-level costs, plus a project convention using the larger of the event fee and 2% per side, with 1.5% slippage). Latency is modeled; each extra second costs about one percentage point per trade.
- **Gafarov (2610.41597):** the "fragile" sign and "cannot identify operator profit or fraud prevalence" quotes are present.
- **Gafarov (2611.11436):** 1.10-11.32 SOL; free cash above 1 SOL in only 5; "not executable profits"; 9 of 19 teams identifiable only after their last launch.
- **Chen et al. (2603.24625):** 76,469 labeled; 60,402 / 15,606 / 461 split; 0.26% false-positive rate (95% upper bound 1.45%); 9 of 100 non-rug tokens missed (all 3-7 days).
- **Cernera (2206.08202):** 130 sniper addresses; 235,777 pools = 68.7%; 31% same-block; $240M profit (their estimate).
- **Huynh (2412.10993):** 37.1% / 44.3% funding-pattern coverage; 32% / 24% profit inflation; >70% vs <30% code similarity.
- **MELT (2602.13480):** 36.5% average coordinated supply; 7:3 chronological split. The Researcher marked the loss-reduction magnitude as "not read". It is: no model 60.71% / 64.84% loss, best model 26.64% (MLP, top-100) and about 31-36% for the others.
- **Li et al. (2608.20271):** "first 5 minutes" and 6.4M-token scale are supported. I did not extract the precision/recall figures.

### 3c. Non-arXiv sources
- **Verified:**
  - Solidus report page: "over 7 million tokens", "only 97,000 above $1,000", 93% / 361,000 pools, median rug about $2,832. Period is Jan 2024 to Mar 2025. The same page says 98.6% in one place and 98.7% in another.
  - crypto.news / Bubblemaps: the "within three minutes" wording, 49 promotions and about $125,000, 534 recommendations and about $130,000 (40/60 split), the $70,000 / $270,000 figures, and "analysis and estimates" are all in the article.
  - Bubblemaps LIBRA post: 82% cluster concentration is stated.
  - Solscan "Funded by" docs: first incoming transfer; CEX appears as sender.
  - Helius funded-by: "requires a paid plan", free key returns 403, Beta. Helius pricing: Free 1M credits, 10 req/s.
  - Solscan Lite plan: $49/month, excludes Account/funded_by.
  - Etherscan limits: 3 calls/s and 100,000/day on Free.
  - Cielo release notes: the "Snipe token launches" wording.
  - Chainalysis scams page: loads.
  - git-disl/MELT GitHub: resolves.
- **Not verified, reported as such:**
  - **CoinDesk article:** blocked (HTTP 429 on both the fetch tool and curl). The Solidus report page itself supports the figures, so this does not change a verdict. Needs a browser to confirm the CoinDesk dates.
  - **Lookonchain feed 76326:** the URL loads, but it is a feed index. I did not find the Arkham mis-tag item, the analyst "Specter", or THORChain on the page. Treat the Arkham mis-tag claim as unverified (the Researcher already marked it "single claim, date not captured").
  - **Dune pricing page:** the live page confirms "Viewing dashboards stays free, paid plans add query execution". The $65 and $349 plan prices are not visible in what I could fetch, so they are unconfirmed.
  - **Cielo fees (1% / 0.6%), GMGN ~1%, Nansen, Birdeye, Bubblemaps and Arkham figures:** not checked by me.

### 3d. X posts (read-only fetch of the 5 cited posts)
- All 5 resolve. Dates match the Researcher's UTC dates. The 2026-12-04T00:09Z post was published at 17:09 on Dec 3 in Denver, so the date is not an error.
- **Self-described simulation:** the three "$X to $Y" template posts I read in full say "HERE'S HOW THE SIMULATED SESSION PROGRESSED" (the Nov 27 and Dec 4 posts) or "Here's how the session unfolded" (Dec 1). The balances shown are a simulated or claimed session, with no trade log.
- **Referral funnel, stronger than the Researcher's inference:** the same fomo.family referral link and a promo-code article appear in the posts, with calls to "COMMENT 'GUIDE BOT'" for a wallet list. The accounts quote the same article, which advertises "10-50% off fees" for people who register with the promo code. So at least three of the posts are linked to one referral stream. The Researcher said this was only an inference from template similarity.
- **"$65 to $4,380" item:** posted by an account created 2026-10-14 with 6 followers and 18 impressions. It says "not independently confirmed". Its own numbers (138 trades; 79 wins and 41 losses = 120) do not add up to 138.
- **"3 checks before you buy a memecoin" post (cited in the bundle-screen file):** posted by an account created 2026-11-23 with 6 followers and 4 impressions. It carries no evidence and should not be cited as support, even as marketing/education. Its LIBRA 82% figure matches Bubblemaps' own post. The LICK 40% and HAWK 16% figures are unverified.
- **Handles:** account handles appear in the post URLs and are not named here. I recommend that the Researcher's files keep wallet-level and post-level references only, with no person-level conclusions.

## 4. Check-by-check summary

| Check | Result |
|---|---|
| Sources real and dated | Pass. All arXiv items resolve. Minor date drift only. |
| Measured vs claimed vs simulated | Researcher's classes are correct. Correction: MELT's "strategy" result is a simulation with random exit times. |
| Lookahead / survivorship / circular labels | Concern on ideas 1, 3, 4: labels come from heuristics or post-migration price, the same outcome the filter is tested against. MELT's strategy covers only migrated tokens. Rankings by past PnL (idea 5) are a hindsight trap. |
| Single-author concentration | Confirmed: 3 Gafarov preprints, plus Zhai. Not independent. |
| Fees and slippage | Counted in Gafarov (costs and latency) and in the Jia & Sun live test. Not counted in MELT Table 10. No source in the batch gives a net-of-cost positive result. |
| Holdout / out-of-sample | Present in MELT (7:3 chronological split), Gafarov, Zhai and Jia & Sun, but none shows a profitable out-of-sample result for a follower. |
| Trade count (100+, t > 3) | Not met by any follow or filter strategy. Jia & Sun live = 20 trades. Zhai's t = 9.2 is a return-predictability statistic at seconds, not a trading result. |
| Rug/pump flags | Concentrated supply (MELT 36.5% average; LIBRA 82%, vendor claim), thin liquidity (Solidus <$1,000), clockwork bots (sniper bots), dev wallets funded by known rug wallets (the graveyard idea), no catalyst. All recorded as flags. |
| Unknown or "not captured" safety checks | REJECT for that check. Affected: mixer/bridge exposure of memecoin deployers; filter lift beyond early curve state; label accuracy of every vendor; false-merge rate of Bubblemaps; Li et al. precision/recall. |
| Legal/privacy | See section 6. |
| Practical fit | See section 1. |

## 5. Required conditions before any idea advances

Applies to ideas 1, 3, 4 and 6 (the only ones permitted to continue, as research and as negative filters).

1. **Offline only.** No trades, wallet connections, link clicks or tracking-vendor sign-ups with funds. Run the graveyard and bundle backtests on public datasets (SolRPDS, Chen et al., MELT). Verify dataset licenses before download.
2. **Pre-registration.** Fix the rule, threshold, time split and success criteria before looking at test results. Choose thresholds on the training half only.
3. **Baseline control.** Every filter must show incremental value over a simple baseline: early curve state / launch-minute liquidity, and a placebo (shuffled labels or matched random launches). A filter that does not beat the baseline is dropped, as the Researcher already proposes.
4. **Label hygiene.** Report results on the manually verified subsets (Benchmark-117 and the 382-sample audit) separately from heuristic-labeled data. State how the label was defined and whether the test outcome overlaps it.
5. **Costs and exits.** Any loss or return figure must include fees, slippage and a fixed exit rule, with a latency ladder. MELT-style "random exit within an hour" results are not accepted as a strategy result.
6. **Statistical bar for any claim of edge:** 100+ trades or launches in the test sample, t-stat > 3 net of costs, a holdout never used for tuning, and results with the single largest winner removed (the Jia & Sun check).
7. **Filters stay negative.** A "pass" result can only mean "not excluded by this check". It never creates a buy signal, a size increase or a looser stop.
8. **Stop and structure.** A strategy that cannot place a stop with every buy, or whose tokens can be un-sellable or drained in minutes, does not meet the risk limits and cannot advance to paper. This applies to launch-minute memecoin entries. Reward:risk >= 1.5 must be demonstrated from the backtest, not assumed.
9. **Path to live, unchanged:** backtest -> 30 days paper -> small size -> the Owner's approval. At every stage: 0.5% risk per trade, 1x max exposure, reward:risk >= 1.5, 2% daily loss stop, max 5 open positions, stop with every buy. Nothing in this batch is exempt, and nothing here earns an earlier stage.
10. **Venue gate.** Before any paper stage, the Researcher states how the Owner would execute it on Binance.US. If there is no path, the idea stays a research note.
11. **Idea 5.** If a paper-only shadow test is run, it needs a placebo set (activity-matched random wallets), delays of 60 s and longer, and vendor fees included. The Researcher's proposed criterion (positive net edge vs placebo at >= 60 s delay with CI excluding zero) is accepted, with the trade-count and t-stat bar from item 6 added. Check vendor API terms first.
12. **Idea 8.** No further research effort on it as evidence. Do not click or connect wallets to the promoted links.

## 6. Legal and privacy notes
- Person-level attribution of wallets was not legally reviewed (Researcher's own flag). Wrong clustering can mislabel an innocent deployer (false merges: Gafarov's giant component; Müller et al. cluster precision/recall 0.36 / 0.44 on Bitcoin).
- Keep all outputs wallet-level, evidence-linked and confidence-scored. Do not store, publish or forward any "this person is a rugger / bait wallet" conclusion.
- The crypto.news / Bubblemaps article names individuals and alleges conduct. The Researcher omitted the names, and we should keep omitting them.
- Mixer-linked address sets and sanctions exposure: counsel review before any storage or republication.
- Vendor labels and scraped lists may be restricted by terms of service (not reviewed).
- The X accounts behind the hype posts were not investigated by the Researcher, and I have kept them out of conclusions.

## 7. Open questions for the Researcher
1. For MELT Table 10, can you confirm the exit and fee assumptions from the code (git-disl/MELT)? Is there any cost or slippage handling? Please add the 26.6-36.5% loss figures to the bundle-screen file, so the "reduces loss significantly" wording is not read as profitable.
2. Do the Gafarov papers share a dataset window (88.3 hours)? Is there any independent replication of 2610.39458 or 2611.11436? If none, label the conclusions "single stream, unreplicated".
3. Can you obtain Li et al. (2608.20271) precision/recall and the cross-platform generalization numbers? They are currently "not captured".
4. What share of Solana launches in MELT reached migration? Any filter result is conditional on that subset, so we need to know how large it is.
5. For the graveyard backtest: how will you handle the label-vs-feature overlap in SolRPDS and Chen et al. (labels built from behavior similar to the linking features)? Please state the planned evaluation set.
6. The Lookonchain "Arkham mis-tag" item: please re-fetch it with the exact item URL and date, or drop it. I could not find it on the cited page.
7. Drop the "3 checks before you buy a memecoin" post as a source in the bundle-screen file. It adds no evidence.
8. In the hype-posts file, update the "coordinated by one operator" line. The posts themselves show a shared referral link and a self-described "simulated session". Keep it at the post level, with no attribution to a person.
9. What would the Owner's actual execution path be for each filter on Binance.US? If none, say so in each file's header.
10. Can you check the Dune plan prices and the Cielo, GMGN and Nansen fee and plan figures directly (a browser may be needed), or mark them "unverified" in the tools file?

## 8. Reviewer's note on tone and use
The only forward steps are offline, pre-registered backtests of the graveyard and bundle filters. They are research steps and do not move any idea toward live trading.
