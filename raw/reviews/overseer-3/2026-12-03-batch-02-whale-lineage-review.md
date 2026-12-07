---
date: 2026-12-03
reviewer: Crypto Overseer 3 (risk)
batch: 02 — Whale lineage (index + 8 idea files, Crypto Researcher)
overall_verdict: SHRINK (no idea approved as a buy trigger; negative-filter / research-only uses allowed; copy-following and mixer tracing rejected)
independence: written before reading any other overseer's reviews
---

# Overseer 3 review — Batch 2 (whale lineage)

Overseers can only block or shrink. Every allowed use below sits inside the team rules (0.5% risk per trade, 1x max exposure, reward:risk >= 1.5, 2% daily loss stop, max 5 open positions, stop with every buy; backtest -> 30 days paper -> small size -> the Owner's own approval). None of the allowed uses opens a position, raises size, widens a stop, or counts as "cleared". A token that passes a filter has not passed a safety check.

## Summary table

| # | Idea | Verdict | One-line reason |
|---|---|---|---|
| 1 | Funding-source tracing (<=3 hops) | SHRINK | Real method in measured scam datasets; no study shows trading edge; CEX dead-ends and over-merging. Negative flag + offline research only. |
| 2 | Mixer / bridge hops | REJECT | Forensic studies, no trading evidence; exposure for memecoin deployers unmeasured; legal/sanctions angle unreviewed. Keep only the rule "unresolved hop = unknown". |
| 3 | Rug-deployer graveyard | SHRINK | Phenomenon well evidenced; predictive lift as a pre-trade screen unmeasured and labels partly circular. Veto/skip flag only. |
| 4 | Launch bundle / insider-cluster screen | SHRINK | 36.5% average coordinated supply is verified, but Gafarov finds signals add nothing beyond early curve state; MELT's loss reduction is unquantified. Veto/downgrade only. |
| 5 | Smart-money copy following | REJECT | Direct follow tests lost money (32 of 32 configs negative; Polymarket live -3.04 USDC); informativeness is seconds-scale, not copyable. |
| 6 | Labeled-wallet bait / front-running | SHRINK | Mechanism is real, prevalence rests on one-sided vendor allegations. Use as a warning flag only; no person-level labelling. |
| 7 | Tools comparison | SHRINK | Pricing/limit facts mostly verified; no vendor label accuracy is benchmarked. Reference only; no vendor label as a safety gate. |
| 8 | X "Grok + smart wallets" profit posts | REJECT | Hype. The posts themselves say "SIMULATED SESSION"; referral links; no trade logs. Agree with the Researcher's classification. |

**Overall: SHRINK.** The batch supports at most "avoid" signals (graveyard link, bundle concentration, linked funders), each unproven as a predictive screen. No tradeable rule has 100+ trades, a holdout, and t > 3 after costs. Nothing here goes to the paper stage as a buy trigger.

## Source verification (done today, 2026-12-03)

How: arXiv API for metadata on all 23 arXiv IDs; PDF full text for the six papers whose figures are not in the abstract (Jia & Sun, Huynh, Chen, Cernera, Zhai, Gafarov 2610.39458); direct page reads for vendor/docs/news pages; X API for the 8 posts.

- **All 23 arXiv IDs exist, and titles, authors and creation dates match the Researcher's tables.**
- **Quoted figures confirmed in source** (abstract or full text):
  - Gafarov 2610.39458: 200,443 launches; 15,854,121 trades; 51,025,958 transfers; 88.3 h; 23,710 groups; "one giant component"; "all 32 configurations"; "one half to three quarters"; "add no information beyond early curve state".
  - Huynh: ~384,000 addresses; 37.1% / 44.3%; >70% / <30% similarity; 32% / 24% profit inflation; 145,654 / 238,280 scammers.
  - Chen: 100,063 / 76,469 / 117 / 382 / 0.26%; 60,402 / 15,606 / 461; $151M; 9 of 100 missed, all slow.
  - Cernera: 60%; 1% of addresses make 20–25% of tokens; $240M; 130 sniper bots, 235,777 pools, 68.7%, 31%.
  - Zhai: 17.1B messages; 14.3M orders; 147,113 wallets; $84.3B; rank correlation 0.52; R² 12.31%; +13.2% (t = 9.2); 1.6x placebo max; 1.25 -> 2.11 bp; 91.3% of 231 wallets; July 1–27, 2026.
  - Jia & Sun: 1,541,104 wallets; 68.66%; top 1% = 89.2%; 2.63x odds; AUC 0.681 vs 0.577; paper +44.18 pUSD / 283 buys; -11.89 ex-largest event; live -3.04 USDC / 20 buys; 13 of 20 above source price; mean gap +0.00619; 46–188 s gaps; Oct 13–24, 2026.
  - Also confirmed: MELT, Müller, Park, Tornado Cash, XSplicer, Umbra, SoK (Sun et al.), Qin, Gafarov 2610.41597 and 2611.11436.
- **Vendor/docs pages confirmed:**
  - Solscan "funded by" = first incoming SOL transfer, and an exchange sender is "not the owner".
  - Helius funded-by "requires a paid plan" (Free key gets 403).
  - Helius pricing: Free 1M credits, 10 req/s; $49 / $499 / $999 tiers.
  - Solscan Lite $49, 20M CU, excludes funded_by.
  - Etherscan Free 3/s, 100,000/day, daily cap effective 2026-11-03.
  - Cielo: 0.6% manual, 1% agent, 500k labeled wallets, "Simulated PnL" and "Copy score" on the homepage; "Snipe token launches" in the Nov 2026 notes.
  - Arkham API page: "16 Supported Chains", 3.9B / 93%.
  - Chainalysis blog 2026-01-13: at least $14B received, $17B estimate.
  - Solidus report: 98.6%, 97,000, 93% of Raydium pools, median rug about $2,832.
  - Bubblemaps/crypto.news: three-minute selling, 49 promotions / ~$125k, 534 recommendations / ~$130k, $70k loss vs $270k gains, "analysis and estimates", Bubblemaps X post of Nov 6.
  - Dune: the page says "Viewing dashboards stays free, paid plans add query execution".
  - Nansen pricing page: 404.
- **Problems found (none changes a verdict, but fix them):**
  1. **CoinDesk article not verifiable.** It returned HTTP 429 to WebFetch and curl. The Solidus primary report was read instead, so the figures are confirmed, but the CoinDesk publish/update dates and the "pump.fun disputed it" reporting are unchecked.
  2. **Lookonchain feed 76326 does not contain the Specter / Arkham / THORChain mis-tag claim.** The fetched page is a generic feed with unrelated items. Treat that claim as unverified and drop it unless re-sourced.
  3. **Arkham "probabilistic, not binary" not found.** It is not on arkm.com/api. The Researcher's source docs were not reachable here (docs.arkm.com failed), so unverified.
  4. **Update dates are off by 1–4 days on 8 arXiv items.** The arXiv API gives latest-version dates of: Huynh 2025-02-10 (Researcher 02-11); Cernera 2024-09-02 (09-04); MELT 2026-05-21 (05-25); Chen 2026-05-31 (06-02); Müller 2026-09-03 (09-04); Zhai 2026-08-23 (08-25); Li 2026-11-08 (11-10); Cristodaro 2025-11-18 (11-19). Creation dates all match. Immaterial, but dates should come from arXiv.
  5. **Bubblemaps LIBRA post is dated.** It reads 30 Jun 2026; the Researcher called it "undated". Its figures (82% cluster, $87M within an hour) match the text.
  6. **Solidus is internally inconsistent.** The same page says 98.6% and 98.7%, and prints "361,00 pools". Vendor marketing; do not quote as a rate.
  7. **Tornado Cash "$2.3 billion".** The abstract gives USD ("over $2.3 billion"); the file says currency not given.
  8. **Dune $65 / $349 / 25,000 credits not visible in the static page.** Unverified (pricing is not a safety item).
  9. **"~2% per side" comes from Gafarov 2610.41597** and concerns the sign of team cash-flow results, not the follower test in 2610.39458. Cite it as such.
- **Evidence-quality caveats confirmed, not just trusted:** every academic item is a preprint. Three Gafarov papers (2610.39458, 2610.41597, 2611.11436) are by one author, are the entire "pump.fun follow" evidence, and should count as one stream. 2610.39458 covers a single 88.3-hour window, and the paper says some studies were developed on the same window and are "exploratory".

## Cross-cutting checks (apply to all ideas)

| Check | Finding |
|---|---|
| Evidence class | Academic items are measured but preprints. Vendor pages and Bubblemaps are claims. X posts and Cielo "Simulated PnL" are simulated/screenshot, not evidence. |
| Circular labels | Chen's 76,469 "rug" labels come from a behavior-guided pipeline; features resemble the labels. Only the 117 manual tokens and the 382 audit are less circular. Their own recheck of 100 non-rug tokens found 9 missed. Huynh clusters are "corroborating our view", not ground truth. MELT "risk-level annotations" origin not read. |
| Lookahead / survivorship | Gafarov 2611.11436 uses hindsight-ranked teams ("not executable profits"). Any graveyard/funding graph built on the whole window leaks the future; a time split is required. |
| Fees, slippage, MEV, gas | Costs are modelled only in Gafarov (cost conventions, latency) and Jia & Sun (order-book-aware paper plus live). Funding, graveyard and bundle ideas have no cost model yet. MEV/sandwich, priority tips and gas are not quantified anywhere in the batch. |
| Holdout, sample size, t > 3 | No tradeable rule meets 100+ trades, holdout, t > 3 after costs. Zhai's t = 9.2 is for an R² gain on one-second returns, not trade P&L, on a perps venue. Jia & Sun's live sample is 20 buys. |
| Rug/pump red flags | Covered in part: dev/linked funding (1, 3), concentrated supply (4), wash trading as a data class (MELT/Szwajcok, untested as a signal). **Not covered by this batch: thin liquidity as a rule, token unlocks, clockwork wash-bot buying as a tested detector, "no catalyst".** Those checks must come from elsewhere. |
| Legal / privacy | Wallet-level only. Person-level attribution has had no legal review; the Bubblemaps influencer cases are allegations about named people. Mixer-linked data handling and sanctions exposure were not researched. |
| Binance.US fit | the Owner buys manually on a spot venue (per owner). Pump.fun/Solana long-tail memecoins, DEX-launched tokens and most deployer-level analysis concern assets that are, to my knowledge, not listed there (not verified per token; the Researcher did not establish it). Any use that needs on-chain DEX execution is outside the current pipeline. For a listed token, deployer/funding analysis rarely applies. |

## Idea 1 — Funding-source tracing: SHRINK

- **Sources:** Huynh (EVM, 37.1% / 44.3% pattern coverage) and Gafarov (Solana) confirmed. Müller is Bitcoin (precision/recall 0.36 / 0.44 for full clusters), a warning only. Park's PR-AUC 0.6611 -> 0.9594 confirmed. Solscan, Helius and Etherscan docs confirmed.
- **Evidence class:** measured as a clustering method on already-identified scams; as a trading signal there is none (Researcher says so too).
- **Flaws:**
  - Hop-depth sensitivity (1 vs 2 vs 3) is not reported, so the "3 hops" rule is a guess.
  - The CEX dead-end share is unmeasured; Gafarov shows a giant component without exclusions.
  - Fresh funders add cheap hops, so a clean trace proves nothing.
  - Labels come from similar heuristics.
- **Safety check status:** "dev wallet funded by a known rug wallet" is partly covered. Any branch ending at a CEX, bridge, mixer or contract is "unknown" and counts as not checked.
- **Allowed use:**
  - (a) Offline backtest on public datasets with a time split, placebo labels and a pre-registered lift test.
  - (b) A manual "linked funder at <=3 hops to a known rugger" flag that can only veto or downgrade a candidate, never clear one.
  - Every branch records its stop reason, and "unresolved" never counts as "clean".
  - No live gating, no buy trigger, no sizing input until a time-split lift with CI is shown.
  - Wallet-level outputs only.

## Idea 2 — Mixer and bridge hops: REJECT

- **Sources:** Tornado (5.1–12.6%, plus 15–22 pp FIFO), XSplicer (92.5%, 16.79% of 131 bridges, 7 protocols) and Umbra figures confirmed. All are the authors' own evaluations, and the FIFO matches are statistical.
- **Evidence class:** measured forensics, but no trading relevance. The Researcher says mixer/bridge exposure for memecoin deployers is not measured.
- **Flaws:** probabilistic matches become false certainty on a graph; legal/sanctions handling is unreviewed ("flag for counsel"); low payoff by the Researcher's own ranking.
- **Reason for REJECT:** this is a deanonymization capability with unmeasured benefit and open legal risk, and its use would rest on unknown inputs.
- **Retained rule:** a hop that crosses a mixer or unsupported bridge is recorded as "unresolved" (folded into Idea 1). Do not store or republish mixer-linked address sets without counsel.

## Idea 3 — Rug-deployer graveyard: SHRINK

- **Sources:** all measured sources confirmed (Cernera, Xia, Huynh, Chen, SolRPDS, Szwajcok, Gafarov 2610.41597, SoK, Chainalysis, Solidus). Chainalysis is all scams, not rug pulls, so context only. Solidus's 98.6% measures "<$1,000 liquidity" collapse, not intent.
- **Evidence class:** measured for the phenomenon (serial operators exist). The pre-trade lift is not measured in anything read.
- **Flaws:**
  - Labels were produced by behavior heuristics, and those same features would drive the screen.
  - Slow or fragmented rugs are missed (9 of 100 in Chen's recheck).
  - Chen's 76% rug share is label-dependent.
  - Most rugs happen within minutes or an hour, so a link found after launch is too late to act on.
  - No Base/ETH data newer than 2022.
- **Safety check status:** "deployer linked to a known rug" can veto. A negative result (no link) is not a safety signal.
- **Allowed use:**
  - Veto/skip flag, i.e. "known link -> do not buy".
  - Backtest per the Researcher's design on Benchmark-117 / audit sets first, with a time split and placebo.
  - Not a buy trigger, not evidence a token is safe, and no exemption from stop, size or approval rules.

## Idea 4 — Launch bundle / insider-cluster screen: SHRINK

- **Sources:** MELT confirmed (41k+ launches, 200M+ transactions, 36.5%, 122 features). Li et al. confirmed from the abstract (6.4M tokens, 7 months, first 5 minutes, XGBoost). Gafarov quotes confirmed. The Bubblemaps LIBRA post is vendor material (82%, $87M).
- **Evidence class:** measured dataset; "reduces investment loss significantly" has no magnitude in the abstract (not captured, so unknown). Li et al. performance is not captured. The vendor case studies are post-hoc.
- **Flaws:**
  - Gafarov says signals "add no information beyond early curve state" and arrive late.
  - Cluster maps are probabilistic, with false merges via CEX/router funders and no independent accuracy study.
  - Rugs are measured in minutes or one hour.
- **Safety check status:** concentrated supply is covered only as a screen with unknown error rates. A "clean" cluster map must not be read as a pass.
- **Allowed use:**
  - Manual or backtest-only veto: linked-wallet supply above a threshold chosen on a training split -> skip.
  - It must be tested for incremental value over a plain early-curve baseline, with fees and slippage.
  - Not a buy signal and not a replacement for the liquidity/holder checks.

## Idea 5 — Smart-money copy following: REJECT

- **Sources:** Zhai, Jia & Sun, Gafarov (both) and Qin confirmed. Cielo/GMGN/Birdeye are vendor claims.
- **Evidence class:**
  - Zhai is measured, but at one-second horizons on Hyperliquid perps, so it informs market makers, not delayed spot followers.
  - Jia & Sun's follow test is tiny (283 paper buys, 20 live buys); the paper profit reverses to -11.89 pUSD excluding one event, and live lost 3.04 USDC.
  - Gafarov 2610.39458 reports a follower at the earliest group signal losing in all 32 configurations (out-of-sample mean net return per trade between -7% and -4% under event-level costs, per the paper) and no better than random entry.
  - Gafarov 2611.11436 is hindsight and "not executable profits".
  - Qin is a simulation of fast bots.
- **Flaws:** survivorship in ranking wallets by past PnL; copy targets can be bait (Idea 6); platform fees of 0.6% / 1% per Cielo before slippage; latency of 46–188 s observed in the Jia & Sun paper test; MEV not counted; top-1% concentration (89.2% of positive profits on Polymarket).
- **Verdict reason:** measured follow tests are negative, the positive evidence is seconds-scale, and nothing here meets the 100-trade / t > 3 bar after costs.
- **Allowed use:** none in the trading pipeline. The Researcher's paper-only shadow test (delay ladder, placebo wallets, pre-registered) may continue as research, and cannot advance to paper-trading or sizing stages unless it later shows net edge over placebo with CI excluding zero. The Owner manually trading on Binance.US also removes the on-chain wallet universe from scope.

## Idea 6 — Labeled-wallet bait and front-running: SHRINK

- **Sources:** Qin, Cernera, Szwajcok, Gafarov confirmed. Bubblemaps/crypto.news figures confirmed (49 promotions about $125k; 534 recommendations about $130k; $70k loss vs $270k gains; three-minute selling), including that Bubblemaps calls them "analysis and estimates". Lookonchain/Arkham mis-tag claim not verified (see problems).
- **Evidence class:** mechanism measured or simulated (Qin is a simulation; Cernera is measured); prevalence is vendor allegation, one-sided, and Bubblemaps sells a product.
- **Flaws:** no independent audit of how many "smart" wallets are promotional; adversaries adapt; named individuals are involved (defamation risk).
- **Allowed use:**
  - A risk flag: a buy by a labeled / KOL / influencer-linked wallet downgrades a candidate (never upgrades).
  - No bait-wallet detector goes live, and no person-level labelling or publishing, until legal review.
  - Wallet-level, confidence-scored outputs only, kept internal.

## Idea 7 — Tools comparison: SHRINK

- **Sources:** pricing and limits largely confirmed (Helius, Solscan Lite, Etherscan, Cielo fees, Arkham chains, Nansen 404). Dune: view-only Free confirmed; Analyst/Plus prices unverified.
- **Evidence class:** vendor documentation, with the Researcher's own caveat that no label accuracy is benchmarked.
- **Flaws:** vendor labels are products; several vendors earn fees on follower trades; many fields are "not captured" (Nansen chains, Bubblemaps and Arkham API prices, Solscan free tier, Birdeye limits, GMGN/Cielo API terms), meaning unknown; terms-of-service for scraping labels unreviewed.
- **Allowed use:** reference only. The free-first stack (Helius Free RPC, explorers, public datasets) is fine for offline research. No vendor label (smart money, KOL, sniper, entity) counts as a safety check. Any paid plan or API spend needs the Owner's own approval.

## Idea 8 — X "Grok + smart wallets $150 -> $8,640" posts: REJECT

- **Verification:** all 8 posts cited exist; the UTC dates match (the $8,640 post is 2026-12-04T00:09Z, which is Dec 3 evening in Denver).
- **Findings beyond the Researcher's:**
  - The $200 -> $18,640 post and the $200 -> $17,920 post both say "HERE'S HOW THE SIMULATED SESSION PROGRESSED" in their own text. The $150 -> $8,640 post uses the same template with a fomo.family referral link in the first line.
  - In the news-style post, the stated counts do not add up: 138 trades vs 79 wins + 41 losses = 120. This post says its figures are unconfirmed.
- **Evidence class:** screenshot/simulated/anecdote, with no trade logs, fees, slippage or losing trades.
- **Allowed use:** none, not even as supporting evidence. Treat the posts as a referral funnel; do not click or connect wallets. I agree with the Researcher's "hype" classification.

## What the Researcher must fix or provide for a better verdict

1. **Graveyard and funding tests with a time split.** Run the lift test with a CI against placebo and matched early-curve controls on SolRPDS / Chen / MELT. Report lift, precision/recall, the share rugged within minutes, hop-depth (1/2/3) sensitivity, and the CEX dead-end share.
2. **Bundle screen magnitude.** Quantify MELT's "reduces investment loss" and Li et al.'s precision/recall from the full texts. Show incremental value over an early-curve baseline net of ~2% per side costs.
3. **Cost model for every idea.** Add fees, slippage, priority tips/gas and MEV/sandwich exposure, plus an execution-latency ladder.
4. **Trade count and t-stat.** State trades, period and t-stat for any claimed edge. Target 100+ trades and t > 3 on a holdout.
5. **Fix source errors.** Re-source or drop the Lookonchain/Arkham mis-tag claim; get CoinDesk in a browser or cite only the Solidus report; correct the 8 arXiv update dates and the Bubblemaps date; cite the Gafarov "~2% per side" to 2610.41597; fix "currency not given" for Tornado.
6. **Fill the unknowns that block uses.** Check Bubblemaps/Nansen/Birdeye/GMGN API terms and limits. Until captured, those uses stay rejected.
7. **Cover the missing red flags.** Test thin liquidity, unlocks, clockwork wash-bot buying and "no catalyst" as separate checks, since this batch does not cover them.
8. **Binance.US fit.** Say per idea whether the tokens involved are listed on Binance.US. If not, mark the idea "research only".
9. **Legal review gate.** Get counsel before person-level attribution, any named-individual labelling, or storing mixer-linked address sets.
10. **Independence.** Keep Gafarov's three papers as one stream and find a second independent source before leaning on pump.fun follow results.
