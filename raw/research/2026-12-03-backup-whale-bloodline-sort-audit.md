---
date: 2026-12-03
topic: Whale lineage, deeper. Audit of the "bloodline" sort and the Night Desk GUARD and WHALE rules from the mikoggez posts the Owner sent Lead Brain
author: Backup Crypto Researcher
status: backup revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: SHRINK. Bad-history (rug-linked funder) leg = veto only; a hit means skip, no hit means no information. The post's "buy" leg = REJECT. "Wait for 3 smart wallets" = REJECT. Profit figures = REJECT as evidence.
binance_us_execution: none. Solana launchpad tokens are not listed on Binance.US. No execution path; research and a DEX veto list only, and only if the Owner confirms DEX scope.
builds_on: 2026-12-03-whale-funding-source-tracing.md, 2026-12-03-whale-rug-deployer-graveyard.md, 2026-12-03-whale-smart-money-copy-following.md (batch 02). Not repeated here.
evidence_strength: bad-history veto moderate as a phenomenon, lift unmeasured; post's buy leg not supported (mixed, thin evidence); 3-wallet leg weak/adverse; profit figures simulated by the author's own label
---

# Change log (revision 2026-12-03)
- 22:20 MST (kept): Marino wording changed from "contradicted" to "not supported (mixed)"; no person names.
- Marino now gives both results, checked by me against the PDF (arxiv.org/pdf/2602.14860, read 2026-12-03 22:3x jurisdiction): (1) prolific-creator conditioning "does not improve predictive performance"; (2) a separate successful-creator test where the top 10 exceed the breakeven curve only at advanced bonding-curve stages, with "limited" statistical support. Outcome is graduation, not profit or rug. Added the paper's own definitions, table values, ex-ante construction claim and ex-post caution. Overseers 1, 2, 3.
- Dropped every CLEAN label. The post's leg is called "the post's buy leg"; any result of our own search reads "no hit found at depth N", never clean. Overseer 3 (strictest).
- Bai (2611.02616) is now cited once, in the execution file, and only cross-referenced here. Overseer 3.
- Unverified X anecdotes (reputation farming, front-running) relabelled as unverified claims. Template-genre note no longer infers a common operator or characterizes accounts. Overseers 2, 3.
- Test design: the creator-history test now uses rug/collapse outcomes as well as graduation, frozen time-consistent labels, costs, and nothing buys on it.
- Added binance_us_execution and overseer_verdict lines.

# The "bloodline" sort, leg by leg

## Where this came from (the Owner and Lead Brain)
- The Owner sent Lead Brain https://x.com/mikoggez/status/2127055985369928046 (posted 2026-11-29 15:04 UTC [08:04 MST], about 186K views when read on 2026-12-03). He said it "traces back coins to the original sort of rich people that have a track record of ... rug pulling" (Lead Brain transcript t57u/t58u). The post quotes the author's article https://x.com/mikoggez/status/2126679738848592364 (2026-11-28), which I read in full through the X API.
- The Owner also sent https://x.com/x_insider4/status/2125646538311455146 (2026-11-25), a "Whale Watch" agent that "copies the wallets that actually move size". Batch 02 covers the copy evidence.

## Plain-English summary
The post sorts each new memecoin by tracing the dev's SOL back three hops: funder linked to past rugs = kill; funders with a history of tokens that held = buy; fresh money = wait until 3 "smart wallets" buy. Batch 02 already supports the rug-linked leg as a veto. The buy leg has no supporting evidence: the one paper that tests creator history finds no gain for prolific creators and only a thin, small-sample signal for a hand-picked top 10, measured on graduation, not profit. A "nothing found in 3 hops" result is usually a trace that stopped at a service (worked-traces file), so the buy leg mostly relabels "unknown". The 3-wallet rule is a convergence version of copy-trading, which lost in measured tests. The post's own numbers are labelled simulated.

## Each leg, with evidence class
| Leg / rule (quoted from the post or article) | Best evidence | Class | What it says |
|---|---|---|---|
| Rug-linked funder: "Funder already linked to past rugs ... kills it on sight" | Batch 02 sources (Huynh et al. 2412.10993; Chen et al. 2603.24625; Gafarov 2610.41597) | measured (phenomenon) | Serial operators reuse funders. Usable as a veto. A miss is not a pass. Out-of-sample lift as a pre-trade veto is unmeasured. |
| GUARD: "dev wallet age and the dev's funding source vs the graveyard" | Same, plus Gafarov 2610.39458 ("Funding is mostly invisible", batch 02) | measured | Wallet age is cheap. A funding match only catches sloppy operators. |
| Buy leg: "Dev funded by wallets with a history of tokens that held. Grok buys" | Marino, Naviglio, Tarantelli, Lillo, "Predicting the success of new crypto-tokens: the Pump.fun case", https://arxiv.org/abs/2602.14860 (2026-02-16, preprint) | measured (graduation frequencies, not returns) | **Not supported (mixed).** Data: Pump.fun, 1 Sep–1 Oct 2025. Two results: (1) Conclusion: "conditioning on prolific token creators does not improve predictive performance relative to the baseline and is associated with patterns consistent with creator-specific incentives." (2) Separate "successful creator" test: creators picked on the first two weeks (≥50 tokens, each with ≥10 trades, graduation ratio >0.001), tested on the next two weeks. For the top 10, "the conditional probability even exceeds the economic breakeven curve" at advanced curve stages, but "the statistical support in this conditioning is limited" and estimates "should be interpreted with appropriate caution". Table II's top 10 had 2–11 graduated tokens out of 51–268 (ratios 0.023–0.084). At vSol >100 the top-100-creator probability is 0.745 on 51 eligible tokens vs 0.638 for the standard sample (6,417). The paper claims a time-consistent (ex-ante) construction, yet also warns trader selection "can embed ex-post information". The outcome is graduation, the breakeven is for naive buy-and-hold, and the paper notes Pump.fun creators cannot pull pool liquidity, so its "creator" result says nothing about rug risk. It tests prolific/successful creators, not funder history. |
| Buy leg, tested on following | Gafarov, https://arxiv.org/abs/2611.11436 (2026-11-08, single-author preprint; batch 02) | simulated (hindsight) | 9 of 19 hindsight-good teams were identifiable only after their last launch. "Not executable profits". |
| Buy leg vs reputation farming | X post https://x.com/0xwhippa/status/2102161190373966025 (2026-09-21) | unverified claim (no tx hashes) | Story of a dev with "31 launches. 31 migrated. Zero rugs" whose next launch had "14 wallets ... funded by the dev ... 38% of the supply". Shows a failure mode only. |
| Buy leg vs front-running; lineage-breaking tools | Shade launchpad post https://x.com/_shadesol/status/2122177849113121169 (2026-11-16) | vendor claim | "Bots follow known dev wallets and buy the next token the second it's created"; "Every launch has its own stealth deployer ... The relay pays for each launch". If true, funding-graph lineage decays and known-good devs get front-run. |
| Fresh-money leg: "waits for 3 smart wallets"; WHALE seat "50 best wallets by 30-day realized PnL. 3 in the same token within 10 min = CLUSTER" | Batch 02 copy tests (Gafarov 2610.39458: follower "loses money out of sample in all 32 configurations"); Bai 2611.02616, see the execution file | measured | Convergence copying lost in tests. Co-entry is often a race to the same public price (execution file; applying Bai to memecoins is my inference). |
| "30-day realized PnL" ranking | Marino ("can embed ex-post information"); batch 02 Jia & Sun | measured | Look-ahead prone; weak edge. |
| Profit claims: "$500 → $32,418.70 overnight", "152 trades. 108 green, 44 red", "$300 → $41,286.40" | Post and article both say "(illustrative build, numbers are simulated)" (my read of the full article text, 2026-12-03) | simulated, by the author's own label | A reply asked for token, dev wallet and tx hashes (https://x.com/Roland10kdotcom/status/2127358078953857219, 2026-11-30). I found no reply with them on 2026-12-03. |
| "6 fresh wallets holding 41% of supply ... That happened 41 times" | none | claim, unverifiable | Narrative. |

## Hype and pump flags (plain)
- Numbers labelled simulated, but the headline presents them as results.
- Follow/bookmark funnel ("follow ..., I post the ledger every morning", "Save this before tonight").
- Many same-format posts exist ("MY GROK BOT ...", "desk", overnight PnL ladders), for example https://x.com/membergodflip/status/2125993938318201207 (2026-11-26), https://x.com/hochulambo/status/2117336207944532418 (2026-11-02), https://x.com/maraaiai/status/2123901141771571666 (2026-11-20). This describes the format only; no common operator is shown and no account is characterized.
- The article allows "max per trade: 35% of current equity" and a "-15%" daily loss limit, far outside the team's 0.5% risk per trade and 2% daily stop.

## Useful parts (veto side only)
The article's safety structure matches team rules: a separate veto seat, "unknown = KILL", "a timeout is a fail, not a pass", lessons that "can only block". Its graveyard stores "the dev wallet, the wallet that funded it, the top holders" per rug: a reasonable schema, provided each entry carries a dated public evidence link and backtests use only entries dated before each launch (avoids label circularity).

## Test design (free data, offline, nothing buys on it)
1. **Creator-history test.** Public Solana datasets from batch 02 (SolRPDS, Chen et al., MELT) or pump.fun creates via Helius Free RPC.
   - Group creators as "≥3 earlier launches, no rug flag found at the stated search depth" vs first-time vs prior-rug, using only data dated before each launch, with labels frozen first.
   - Outcomes: rug/reserve collapse, 24 h survival, max drawdown, and graduation; plus a paper return at T+60 s after 2% per side costs.
   - Prereg (hash and log before code), last 30% held out, label shuffle within week as placebo. Expected: little or no lift.
2. **Reputation-farming check.** In the "no rug flag found" group, share of next launches with ≥20% supply in wallets funded by the creator within 60 min before launch.
3. The 3-wallet convergence test is REJECTED by all three Overseers as a trading idea; it stays only as the race-vs-information measurement in the execution file.

## Risks
- **False clustering:** shared CEX, no-KYC swap and bridge funders merge strangers (worked-traces file, hop 3).
- **Bait wallets:** a good-looking history can be built on purpose.
- **Exit liquidity:** publicly "good" devs attract snipers who buy first.
- **Lineage-breaking tools:** rug-linked misses grow over time.
- **Label circularity:** rug labels assigned after the fact leak the future unless frozen with dates.
- **Privacy/legal:** wallet level only. No one is labelled a rugger.
- **Unknowns:** veto false-positive rate and miss rate: unknown.

## Not measured
- Any real fill from the mikoggez desk.
- Creator history against rug or profit outcomes (Marino measures graduation only).
- "≥3 smart wallets in 10 minutes" on memecoins specifically.
