---
date: 2026-12-03
reviewer: Crypto Overseer 3 (risk)
batch: 03 — order-flow "pulse" theories (Researcher files: batch-03 index, pulse-inter-trade-gaps, pulse-hawkes-intensity, pulse-unique-wallets, pulse-8no0x8-demo-review)
overall_verdict: SHRINK (no idea accepted; the 8no0x8 demo and any buy-trigger use of any pulse metric rejected)
independence: written before reading any other overseer's review
---

# Overall verdict: SHRINK

No pulse metric is cleared as a buy signal, exit signal or safety pass. What survives is a negative-filter and research-diagnostic role:

- Clockwork buying, wallet-cluster concentration and millisecond burst regimes may be used only as reasons to SKIP a token. They can never be a reason to enter, size up or override another flag.
- The 8no0x8 "Pulse Desk" demo is rejected as evidence.
- The Researcher's headline survives my checks. I found no misquoted study figures. I found three corrections, listed under "Source verification failures and corrections".

All allowed uses stay inside team rules: 0.5% risk per trade, 1x max exposure, reward:risk ≥ 1.5, 2% daily loss stop, max 5 open positions, a stop with every buy, and the pipeline backtest → 30 days paper → small size → the Owner's own approval. Nothing here relaxes a rule.

## Summary table

| # | Idea | Verdict | One-line reason |
|---|---|---|---|
| 1a | Clockwork gaps = wash/bot | SHRINK | Advisory skip flag only (never a buy trigger). Published wash detection uses size, netting and structure, not cadence. Bots can add jitter, and clock-aligned legitimate algos look metronomic. |
| 1b | Ragged gaps = human = safe | REJECT | Contradicted by measured data (Ethereum actor study: timing carries little signal; Bitget anomaly looked noisier). An "irregular" reading must never pass a safety check. |
| 1c | Lengthening gaps = fading | REJECT | No study found, no test run. Untested, so unusable as an entry or exit rule. |
| 2 | Hawkes intensity / branching ratio | SHRINK | Research diagnostic and burst-regime skip flag only. Branching ratios are biased by regime shifts and timestamp batching. The only crypto profit claim is an abstract-level backtest on a USDT/USD book. |
| 3 | Unique-wallet / unique-buyer counts | SHRINK | Never a buy signal (the best controlled study lost money in 32 of 32 configurations). Allowed as a manipulation-risk screen using cluster-adjusted concentration. A raw count going up is never a positive. |
| 4 | 8no0x8 "Pulse Desk" demo | REJECT | Screen recording, no hashes, wallets or code. Dashboard dated NOV 30 against a Dec 3 "today's run" claim. Contradicts the author's own guide. Position sizing keyed to wallet count. |

Batch evidence strength (mine): ideas 1a, 1b, 1c weak. Idea 2 moderate as description, weak as prediction. Idea 3 weak as a signal, moderate as a flag (see idea 3). Idea 4 hype.

---

## Source verification (how I checked)

I pulled arXiv metadata for 36 cited arXiv IDs through the public arXiv API. I checked title, authors, posted date and journal reference against the Researcher's list.

I read full text (PDF to text) for 16 papers and compared the quoted figures: Meme Coin Factories, Fabre & Muni Toke, the leakage-aware Ethereum classifier, Mongardini & Mei, both Gafarov papers, the complexity-measure study, both Kamat papers, the Solana rug-pull paper, Victor & Weintraud, Filimonov & Sornette, Lallouache & Challet, the Chaos "Decomposing" paper, "Doge of Wall Street" and MELT. I checked web sources with WebFetch and WebSearch. I read the X post, its quoted article and part of its thread through the x namespace. I downloaded the post's video and viewed frames.

Result: all 36 arXiv IDs exist, and titles and dates match. Every figure I checked appears in the cited source, and the Researcher attributes them correctly. The exceptions are in the next section.

### Source verification failures and corrections (none dead, none misdated)

1. **Demo review red flag #4 is partly wrong.** The review says the $14.6M / 6-wallet "machine" example was not visible in the sampled frames. It is visible. In the frame at dashboard clock about 21:10, the verdict log reads "risk killed VELVET · $14.6M mcap · 24 s" and "X MACHINE · 4,000 ms ±2 · same $1,250 · 6 wallets". The "+212% in an hour" detail I could not find. The morgue rows I saw list 4 to 13 wallets (for example ZORP 4w, HUSKO 5w, VELVET 6w, and rows with 8, 10, 11 and 12 wallets). So "same 4–6 wallets" is true for some rows and false for others. Correct that part of the review.
2. **Solidus Labs figure is internally inconsistent in the vendor's own report.** The executive summary says "approximately 98.7%". The body and methodology say 98.6%, defined as tokens with at least 5 trades that fell under $1,000 of liquidity. Window: January 2024 to March 2025. The Researcher's 98.6% matches the methodology. The vendor definition is liquidity-based. CoinDesk shows pump.fun disputing the fraud framing.
3. **CoinDesk fetch returned 429 (blocked).** I confirmed the article and the pump.fun spokesperson dispute through a WebSearch result. Headline and text were updated May 9, 2025. Published May 8, 2025, which matches the Researcher's date.
4. **SSRN fetch timed out.** I confirmed Aloosh & Li through the INFORMS, RePEc and DCU listings: Management Science 70(12), Dec 2024. The DCU PDF states that the ground truth is leaked Mt. Gox records covering June 2011 to May 2013. The Researcher does not mention how old this ground truth is. The "SSRN 2022-12-18 version" date was not independently checked.
5. **Thread counts only partly verified.** The Researcher reported 55 replies, 26 by the author. A recent API read now shows 30 direct replies. The page of the conversation I pulled had 25 replies, 10 by the author, and the end of the thread is not covered. I did not recount all 55. Treat 55/26 as plausible but not re-verified.
6. **Abstract-only reads that overreach, or need a note** (details under each idea):
   - Catching the Rug (arXiv 2608.20271): the Researcher correctly says "no metrics read". The abstract claims "robust performance" with no figure. Do not use it as evidence of a working filter.
   - MELT: "reduces investment loss significantly" is the authors' claim, with no figure in the abstract.
   - Cestari et al. (arXiv 2312.16190): the abstract claims better "cumulative profit". No sample size, period, fees or slippage appear in it.

Researcher omissions that matter: Fabre & Muni Toke's sample period (Dec 8, 2023 to Mar 31, 2024, in the paper body) and exchange identity (named only as "a top centralized exchange"). Also the Gafarov abstract's own warning that naive co-buy clustering ranks tokens at least as well as the discovered groups.

The X post itself checked out. Text matches the Researcher's quote. Created 2026-12-03 19:30:01 UTC (12:30 PM Denver). Single edit-history id, so it was not edited. Quoted post 2110366846566183383 is the author's Oct 14, 2026 article. It contains the lines "Grok Bot never holds keys that can trade or withdraw" and "A single AI reasoning step takes seconds". Public metrics at my read: 3,222 impressions, 82 likes, 30 replies.

---

## Idea 1: Gaps between buys ("heartbeat")

### Source checks
- **Cong et al.** (arXiv 2108.10984, posted 2021-08-24, 29 exchanges): "over 70%" of reported volume wash-traded on unregulated exchanges appears in the abstract. The tests are on trade size, not timing. Confirmed.
- **Victor & Weintraud** (arXiv 2102.07001): $159 million lower-bound wash volume and "more than 30%" of traded tokens appear in the abstract. Confirmed. The detection is structural (self-trades, two-account structures).
- **Meme Coin Factories** (arXiv 2609.10246, posted 2026-09-09): I confirmed 152,171 coins in the 1% sample, 49,970,921 transactions, WT1 hits of 2,221,734 transactions across 8.26% of coins, and 66,636 SOL = 1.32% of volume. The WT2 window percentages (12.38% at 1 s, 44.05% at 5 s) are confirmed. The authors write that manipulators "appear to prioritize transaction count over volume to reduce the transaction fees". WT1 only catches same-transaction wash trades done outside the pump.fun UI, and the authors found no advanced atomic cases.
  - New fact for risk: the same paper reports graduation 2.0% for WT1-wash-traded coins against 0.90% for others. Wash-flagged coins graduate more often, so "machine" does not mean "dead".
- **Complexity-measure study** (Entropy 2026, 28(7), 804; arXiv 2607.13916): BTC, ETH and XRP on Binance, Bitget, KuCoin and Kraken, April 1 to June 30, 2025. The Bitget anomaly after mid-May 2025 matches the Researcher's description. The authors say the features "do not provide direct proof of wash trading".
  - Overreach to flag: the Researcher reads it as "suspect activity was noisier than clockwork". The measures in that paper are autocorrelation and multifractal structure of return, volume and transaction-count series. They are not inter-trade-gap regularity. It is also a centralised-exchange anomaly, not a memecoin test. It argues against "clockwork = wash" only weakly.
- **Leakage-aware Ethereum classifier** (arXiv 2607.27350, 15,813 actors): table values (median timing entropy 3.33 organic vs 3.17 MEV vs 3.17 Sybil; shuffle MCCs 0.5485, 0.5512, 0.5657; ">95% of predictive power") are verbatim. Corrections to the framing:
  - Organic wallets had the highest timing entropy, and the authors say so. The gap between organic and bot medians is 0.16, with no effect size given for it. The "Cliff's δ ≈ −0.02" is for MEV vs Sybil only.
  - The scramble test is one Transformer on Ethereum actors. It does not test gap regularity on Solana buys.
  - "Timing is a weak discriminator" is a fair summary. "Barely separates bots from organic" is slightly stronger than the paper.
- **Quarter-Hour Effect** (Kim & Hansen, arXiv 2607.09426, posted 2026-07-10): six Binance perpetuals, bursts at 1-, 5- and 15-minute marks, trade-size roundness falls during bursts. Confirmed. It supports "regular does not mean wash".
- **Chaos 32, 083142** (inter-transaction times): journal reference and "disparate statistical properties" confirmed.
- **Doge of Wall Street** (ACM TOIT Feb 2023): "25 seconds", F1 94.5 and about 900 events confirmed. It is a different problem (Telegram-coordinated pumps on exchanges).
- **Demystifying Solana Bots** (arXiv 2607.28424): 586 repos, 200 addresses, ">250 million dollars" daily volume in January 2026 appear in the abstract. Confirmed.
- **Not-found claim ("lengthening gaps = fading")**: I did not run an independent literature search for it. None of the 36 papers' abstracts I read tests it. I treat it as "not found by the Researcher, not disproved".

### Evidence class
Measured evidence exists for wash prevalence, and it is strong: Cong, Victor & Weintraud, Meme Coin Factories, Mongardini & Mei. Measured evidence on **gap regularity as the detector** is thin: no direct test, and two indirect studies point toward weak or opposite results. The only profit-style claim is the 8no0x8 recording, which is a screenshot-class item.

### Flaws
- **Circular labels:** most memecoin wash labels are heuristics with no ground truth. Mongardini & Mei and the Researcher both say so. A gap metric validated against a heuristic that uses buy-sell timing windows will look good by construction. WT2's flagged share rises from 12.38% to 44.05% as the window widens from 1 s to 5 s, which the authors read as false positives.
- **Timestamp resolution:** Solana timestamps are slot-quantised. Same-block trades have a zero gap. The dashboard shows gaps such as 769 ms and 835 ms, so the resolution claim is unverified.
- **Aggregator bundling** reduces the number of distinct "buys".
- **Base rates:** most new tokens die. A filter that calls about 90% of tokens "skip" mostly restates the base rate.
- **Fees, slippage, MEV:** none counted anywhere in this idea. About 2% per side is the cost level quoted in Gafarov (arXiv 2610.41597), where results change sign around that cost.
- **Holdout and sample size:** nothing tested. Target is 100+ trades and t-stat above 3, with token-clustered, day-blocked splits.
- **Practicality:** it needs per-swap timestamps. For Solana pump.fun tokens that means RPC or an indexer (free-tier limits not verified). Freshly launched pump.fun tokens are not listed on Binance.US, so the Owner cannot trade them where he buys manually. I read Binance.US's public exchangeInfo on Dec 3, 2026. BONK, WIF, JUP, TRUMP, PUMP, PENGU, FARTCOIN, POPCAT, PEPE, DOGE, SHIB were listed as TRADING. CHILLGUY, PONKE and GOAT were not. Listing status can change. The Owner buys by hand, so he cannot act on sub-second gap signals either.

### Allowed use
- **1a, clockwork gaps as a wash/bot flag: SHRINK.** Allowed use: one advisory reason among others to skip or avoid a token (clockwork gaps, identical sizes and a small wallet cluster together). It never initiates a buy, never counts as a safety pass, and never raises size. Apply it on paper and in research only until the baseline test on majors is done.
- **1b, ragged gaps = organic = safe: REJECT.** Unknown or ambiguous on a safety check means reject for that use.
- **1c, lengthening gaps = fading: REJECT** as an entry or exit rule. No evidence either way.

---

## Idea 2: Hawkes / trade-arrival intensity

### Source checks
- **Filimonov & Sornette** (arXiv 1308.6756v3, 2013-08-30 / 2014-07-03): abstract confirms the "spurious" n≈1 where the true n is 0, the upward bias from regime shifts, and the timestamp degradation from latency and exchange message grouping. Confirmed. The same abstract disputes the Hardiman et al. claim that markets run at or near criticality.
  - Hardiman & Bouchaud (Phys. Rev. E 90, 062807; arXiv 1403.5227): the "S&P futures is critical" result is the claim Filimonov & Sornette challenge. The Researcher lists it under "Measured" with no pointer to the dispute. Treat the S&P n≈1 result as contested.
- **Lallouache & Challet** (arXiv 1406.3967): confirmed. Two-exponential kernels for one hour at a time, endogeneity about 0.8 and sub-critical, longer periods not fittable because of non-stationarity. The abstract's headline is "most fits are not statistically significant".
- **Fabre & Muni Toke, Markov-modulated Hawkes** (arXiv 2502.04027): all quoted figures confirmed in the body. Time in each state: 90.31%, 9.55%, 0.14%. Suspicious volume 24.20% of buys and 21.39% of sells ($216M) against 25% and 24.30% ($233M) for the plain MMPP model. The sample period is Dec 8, 2023 to Mar 31, 2024, which the Researcher did not capture. The 2023-12-26 burst example is confirmed: tens to hundreds of orders at one price within milliseconds, followed by a price bump. The authors infer "suspicious" from the model. I found no ground truth in the paper.
- **Neural Hawkes** (Quantitative Finance 25(5), 2025; arXiv 2401.09361): confirmed. Descriptive (BTC-USD arrival rate and causality among 15 pairs). No trading result.
- **Rambaldi, Filimonov & Lillo** (Phys. Rev. E 97, 032318): bursts frequent, "only a relatively small fraction" tied to news. Confirmed (FX).
- **Decomposing crypto price dynamics** (Chaos 33, 083146; arXiv 2306.17095): BTC, ETH, DOGE and WINkLink, January 2020 to December 2022, 10-second sampling. Confirmed.
- **Cestari et al.** (arXiv 2312.16190): the abstract matches the Researcher's description (Tether/USD book, Monte Carlo over 50 scenarios, "surpasses benchmark models in … cumulative profit"). No sample size, period or costs in the abstract. Class: simulated/backtest, abstract only.
- **Not-found claims** (Solana memecoin branching ratios, out-of-sample predictive value): consistent with what I saw. I did not run a separate paper search for these.

### Evidence class
Measured, but mostly on equities, FX and futures. Crypto items are descriptive. The one profit claim is an abstract-level backtest on a stablecoin pair. No holdout, fee or slippage evidence for any crypto trading use.

### Flaws
- **Spurious criticality and regime shifts** are the dominant risk for tokens that go from launch to spike to dead.
- **Timestamp batching** inflates zero-lag clustering: exchange packets, Solana slots, aggregators.
- **Exogenous clock bursts** are read as self-excitation unless the baseline models the clock (Quarter-Hour Effect; macro releases in the Chaos paper).
- Fits need enough events per token. The Researcher notes many pump.fun tokens have 100 or fewer transactions.
- Hawkes on all trades hides direction, so buy-only intensity needs a bivariate model.
- Fees, slippage and MEV are not counted in any cited result. No t-stat or trade count exists.
- **Practicality:** needs tick-level data. For majors, Binance.US's public trade endpoints give millisecond timestamps, but the Owner trades by hand, so a millisecond-scale fit has no manual use. For fresh Solana tokens it needs RPC or indexer access that is untested, and those tokens are not on Binance.US.

### Allowed use: SHRINK
- Descriptive research diagnostic on majors (time-of-day-aware baseline, n and decay time) to calibrate what "normal" looks like.
- A burst-regime or anomaly flag may be used only to skip or avoid a token or window, and only after the Researcher's paper test on labelled data. It never initiates a buy or exit, never sets size, and never counts as a safety pass.
- REJECT a single "pulse" or branching-ratio number as a predictor of returns until it beats a trailing-count baseline out of sample, net of costs, with a t-stat above 3 on 100+ trades.

---

## Idea 3: Unique-wallet / unique-buyer counts

### Source checks
- **Gafarov, Early-Buyer Groups** (arXiv 2610.39458, 2026-10-29, single author, peer review not verified): abstract and body confirm 200,443 launches, 15,854,121 curve trades, 51,025,958 SOL transfers over 88.3 hours, 23,710 wallet groups, and "loses money out of sample in all 32 configurations and does no better than random entry". Also confirmed: "none for graduation" and "no information beyond early curve state". The 53%-never-above-1-SOL figure is in the body's introduction.
  - Not mentioned by the Researcher: the abstract says raw co-buy clustering "ranks tokens at least as well as the groups, so the value of the structure is descriptive". It also says the pump-like price contrast "vanishes when controls are restricted to comparable tokens", reported as an association only. The window is 3.7 days on one launchpad, so regime dependence is a real limit.
- **Gafarov, Serial Rug-Pull-Like Exits** (arXiv 2610.41597): "sign of the negative results is fragile", about 2% per side, confirmed. It says outright that it cannot identify operator profit or fraud prevalence.
- **Meme Coin Factories:** wash share of transactions 21.65% (1,000 to 10,000 transactions, n=2,295) and 50.31% (above 10,000 transactions, n=27), confirmed. The n=27 group is tiny. Count-based popularity is the metric manipulators inflate.
- **MELT** (arXiv 2602.13480): "41k+ launches, 200M+ transactions, 122 features, 36.5% of supply held by coordinated accounts on average" confirmed in the abstract. The selection-strategy result has no figures in the abstract. Treat as an unreplicated backtest.
- **Mongardini & Mei** (arXiv 2507.01963): 34,988 tokens, 707 high-return tokens, 82.8% with evidence of artificial growth, 17,000+ victims and over $9.3M realised losses, confirmed. The Researcher also quotes a $3.27M (pump-and-dump) and $6.04M (rug pull) split; both numbers appear in the text. No ground-truth labels.
- **Solana rug pulls** (arXiv 2603.24625): 117 benchmark tokens, 100,063 tokens, 76,469 labelled, 382 audited, 0.26% false-positive rate, confirmed. The 0.26% applies to labelling quality for tokens already labelled, not to prediction.
- **Catching the Rug** and **Early Rug Pull Detection** (arXiv 2608.20271, 2611.13342): both confirmed as abstract-only claims. The Early Rug paper defines a rug pull by a 24-hour liquidity drain, price collapse and persistent depletion, sampled from SolRPDS. The "robust performance" claim has no metric.
- **Kamat** (arXiv 2607.02795v4): the CORRECTION banner and "all numerical results … withdrawn" are confirmed. Excluding it was correct. **Kamat** (arXiv 2607.02823v4): 749,816 mints and AUROC 0.8594 in development against 0.4642 on the later hold-out, 95% interval [0.4112, 0.5196], confirmed. Good cautionary evidence on overfitting and label error.
- **Memecoin Phenomenon** (ISCC 2025) and the airdrop-sybil papers: abstract figures confirmed.
- **Bubblemaps blog** (published 25 Mar 2026): confirmed to exist and to be vendor guidance. It gives cluster-concentration thresholds (under 15% in one cluster "reasonably healthy", over 30% "high risk", over 50% "extreme risk"). Those thresholds are the vendor's heuristic, with no measured backing seen.

### Evidence class
Measured, strong that counts are cheap to inflate and coordination is common. Measured against unique-buyer growth as an entry signal: Gafarov's 32 of 32 losing configurations. No study found where buyer-count growth predicts net returns after costs. Class: measured, not a profit claim.

On "strong as a manipulation flag": the studies establish that coordination is prevalent. None of the abstracts or passages I read reports the precision or recall of a wallet-count or wallet-cluster flag on a holdout. I rate the flag **moderate and unvalidated**, not strong. It may still be used as a skip filter, because that can only reduce trading.

### Flaws
- **Look-ahead and label leakage:** Kamat's withdrawn analysis counted sells as buyers. The Researcher already flags buy-only data.
- **Survivorship:** long histories exist only for tokens that lived.
- **Cluster-construction sensitivity:** results change with group definition and window (Gafarov 2610.41597).
- **Costs:** about 2% per side flips signs of some results. Neither wash nor team flags count fees, slippage or MEV in their pump.fun trading simulations.
- **Fast launch-bundle snipers** buy first and sell into followers (Gafarov: late buyers' net cash flow negative).
- **Holdout and sample size:** the one large-scale test (Gafarov) is negative. No positive test exists.
- **Practicality:** needs swap-level and funder-graph data (RPC or indexer, address labels such as Arkham; availability and cost not verified). Fresh pump.fun tokens are not on Binance.US. For Binance.US-listed tokens, the Owner can check holder concentration manually on a holder-map tool.

### Allowed use: SHRINK
- **Negative filter and manipulation-risk screen only.** Skip a token if bundled or coordinated wallets hold a large share of supply, if holders share a funder, or if transaction count surges without volume (the pattern in Meme Coin Factories and the complexity-measure study).
- If the concentration or bundle check cannot be run, treat it as unknown and **REJECT** the token. Unknown on a safety check is a reject.
- A raw unique-wallet count rising is never evidence of health. Never use it to enter, add, or size up. Do not adopt the demo's "size up anything over 500 wallets" rule.
- Do not hard-code vendor thresholds (such as 15%, 30%, 50%) as rules until the Researcher tests them on labelled data.

---

## Idea 4: 8no0x8 "Pulse Desk" demo

### Source checks (first-hand)
- Post text, date, single edit-history id and quoted article all match the Researcher's file. The author handle, account age and follower count were not independently re-read beyond the fields I requested.
- Video, 26 s, 1080x1440. Frames I viewed show the header "GROK BOT // PULSE DESK" and the footer "pulse desk v1". The clock runs 19:10 → 23:00 "UTC · NOV 30".
- The video's counters match the post (final frame: +$161,798.07, win rate 77.1% = 168/218, rhythm sort 231 / 47 / 2,568 of 2,846, morgue 47/47).

### Evidence class
Screen recording of a dashboard. Class (c), screenshot profits, which is not evidence. It is undisclosed whether the numbers come from live fills, paper trading or a scripted replay. The Researcher's phrasing is right: it cannot be proven or refuted from the material.

### Red flags (confirmed and added)
1. **Date mismatch (confirmed).** Dashboard says NOV 30 UTC. The post is dated 2026-12-03 19:30 UTC and the author says "today's run" in a reply. The dashboard clock window 19:00 to 23:00 UTC would also end after the post time if it were Dec 3. Either old footage or not a live record.
2. **Contradicts the author's own guide (confirmed).** The Oct 14 article says Grok Bot "never holds keys that can trade or withdraw" and that "a single AI reasoning step takes seconds". The demo has an agent sniping with a "0.3s fill".
3. **"Open the first link" is the unrelated Oct 14 article.** No code, hashes or wallets in what I read.
4. **The demo's own numbers (my arithmetic from visible frames):**
   - The trade counter shows 184 trades at 19:10 and 218 at 23:00. So "218 trades" is the whole-day count, not a four-hour count. Only 34 trades fall inside the four-hour window, yet P&L rose from +$86,057.61 to +$161,798.07 in it (+$75,740.46).
   - The verdict log reads "sniper in WIF · $92K · 0.3s fill" for the PULSE LOCK trade. The fill tape shows entry 2.4555 → exit 3.1171 with a 10 minute hold, for +$24,860.00. Other visible positions are labelled "IN $8K" to "IN $18K". At 22:10 the displayed balance is $562,319.28, so $92K is about 16% of the displayed balance in one position. That would break the team's 0.5% risk-per-trade rule unless a very tight stop is assumed. No stop is shown in the frames I viewed.
   - The monitored "ALIVE" names are large and established: BONK $2.63B, WIF $2.41B and PUMP $2.1B market cap in frames, GTA6 $82.1M. This is not the "new coin on pump.fun" population described in the post.
   - The sizing rule shown in the log ("you size up anything over 500 wallets") keys position size to wallet count, which is the metric manipulators inflate (Meme Coin Factories).
   - Starting balance back-computes to exactly $412,800.00 at both 19:10 and 23:00. That shows internal consistency, which a scripted dashboard also has.
5. **Biggest loss −$412** against one +$24,860 fill. P&L about +39% of start balance in one UTC day with a 77% win rate. No slippage, fee or MEV discussion. Unusually tidy.
6. **Author replies** appear heavily templated in the page I read (10 of 25 are by the author). Inference only.
7. **Branding.** The dashboard is labelled "Grok Bot". I found no evidence of any affiliation. The author's own Oct 14 article says the opposite of what the dashboard shows.
8. **Unanswered sceptic replies** asked for months of results, not one four-hour window.

### Verdict: REJECT
As evidence of edge, as a template to copy, and as a rule source. No part of it, including "ALIVE / MACHINE / FLATLINE", the 2,846-coin scan or the P&L, enters the team's idea pipeline as data. The Researcher's plan to replicate the spec on public data under paper-only conditions is allowed as research, with a strict adversary test (jittered bot) and cost-adjusted splits.

---

## Cross-cutting findings
- **Fees and slippage:** about 2% per side appears in Gafarov as the cost level where signs flip. None of the idea files has a cost-adjusted result of its own.
- **Holdout:** only Kamat tests a hold-out (AUROC fell from 0.8594 to 0.4642). It is a warning rather than support for any idea.
- **Sample size and t-stat:** no idea in this batch has a trade count or t-stat. None meets the 100+ trades, t > 3 bar.
- **Rug/pump flags:** the Researcher flags count-based pulse metrics and rising unique-wallet counts as pump-and-dump signs. I agree. I would add that dashboards sizing up on wallet count raise the same risk.
- **Practicality:** most pulse features need swap-level data and sub-second execution. The Owner buys by hand on a spot venue (per owner), so he cannot act on sub-second signals. Fresh pump.fun tokens are not listed there.

## What the Researcher must fix or provide for a better verdict
1. **Correct the demo review** on the VELVET example (visible in the video, dashboard clock about 21:10) and on the wallet range (4 to 13 in morgue rows). Add the 184-trades-at-19:10 observation, the $92K WIF position, and the wallet-count sizing rule.
2. **Majors baseline first.** Use public BTC and ETH trades (Binance.US, Coinbase, Kraken) to show how often "clockwork" and "high Hawkes n" are benign. Report inter-arrival CV, clock-phase histogram and a clock-aware Hawkes fit with a goodness-of-fit test against an inhomogeneous Poisson null.
3. **Labelled test on fresh tokens** (WT1 plus rug labels): AUC of gap-only vs netting/size-only vs combined. State whether gap features add anything beyond netting. Use token-clustered, day-blocked splits and report trades, t-stat and cost-adjusted returns.
4. **Adversary simulation:** jittered bot with 20+ wallets and random sizes, with false-positive rates against Poisson and Hawkes "human" crowds.
5. **Cluster-adjusted vs raw unique buyers**, with the share of wallet growth that disappears after clustering, and the forward net return against an early-curve-state baseline.
6. **Fix evidence labelling:** call the unique-wallet flag "moderate, unvalidated". Note that Hardiman's n≈1 result is disputed by Filimonov & Sornette. Note that the complexity-measure study is not a gap-regularity test. Note the Mt. Gox 2011 to 2013 age of the Aloosh & Li ground truth.
7. **Fill the "not captured" fields:** Cong sample period, Cestari sample size and period, Fabre & Muni Toke exchange, peer-review status of the single-author 2026 preprints (Gafarov, Kamat).
8. **Binance.US listing check** for any token a test would apply to, and data-access limits and cost for Solana RPC or indexer and for address labels.
9. **Pre-register the "fading" definition** (slope of log gap, or intensity falling below x% of its peak) before any test. Until then 1c stays rejected.

Working files (not part of the brain): <workspace>/overseer3-batch3/ (arXiv metadata, PDFs as text, video frames).
