---
date: 2026-12-03
topic: Smart-money / whale accumulation tracking — does following labeled wallets work? (measured vs claims, copy-trading decay)
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: weak for copyability by a retail-latency follower; moderate that some wallet skill/informativeness persists over short horizons
papers_2026: not confirmed peer reviewed
binance_us: no direct execution path (research only)
legal: review required before person-level attribution
overseer_verdict: O1/O2/O3 all REJECT as an entry signal. O1 and O2 allow a paper-only shadow test as research (no capital, no vendor auto-trade). O3 REJECT with no paper-pipeline entry stated.
---

# Following smart money

## Plain-English summary
Two different questions get blurred. (1) Do some wallets carry real, persistent information? The best measured evidence says yes, at very short horizons on a venue that publishes wallet IDs (Hyperliquid perps, one-second returns) and weakly week-to-week on Polymarket. (2) Can a follower copy them profitably after delay, fees and slippage? The direct tests I found say no or not shown: a pump.fun follower entering at the earliest group signal lost money in all 32 configurations out of sample; a Polymarket live copier lost money and bought above the source price in 13 of 20 trades. Marketing claims (copy scores, simulated PnL, "$150 → $8,640" posts) are not evidence. After overseer review this is rejected as an entry signal. A paper-only shadow test, if run later, is research only (O1/O2); it is specified, not run, in `2026-12-03-whale-backtest-specs.md`.

## Sources (with dates) and evidence class
| Source | Date | Class |
|---|---|---|
| Zhai, "Public Trader Identity: Adverse Selection and Return Predictability" (Hyperliquid) https://arxiv.org/abs/2608.04373 | created 2026-08-05, latest version 2026-08-23 (arXiv API; single-author preprint, not confirmed peer reviewed) | (a) measured, July 1–27, 2026 |
| Jia & Sun, "Beyond Profit Rankings: Smart Money in Prediction Markets" (Polymarket) https://arxiv.org/abs/2610.34754 | created 2026-10-26 (preprint, not confirmed peer reviewed; Overseer 1 notes a listing for The ACM Web Conference 2027, not re-checked as a published proceeding) | (a) measured + small live test (20 live buys) |
| Gafarov, early-buyer groups https://arxiv.org/abs/2610.39458 | created 2026-10-29 (single-author preprint, not confirmed peer reviewed) | (a) measured, one 88.3-hour pump.fun window |
| Gafarov, "Retrospective Analysis of Team-Following Trading Profitability in Pumpfun" https://arxiv.org/abs/2611.11436 | created 2026-11-08 (single-author preprint, not confirmed peer reviewed) | (c) hindsight model accounts, authors say "not executable profits"; ten windows April 2024–September 2026, not the 88.3-hour window |
| Qin et al., "The Blockchain Imitation Game" https://arxiv.org/abs/2303.17877 | created 2023-03-31, upd. 2024-02-16 (preprint) | (c) counterfactual simulation of copy/front-run attack |
| Cielo, GMGN, Birdeye product pages (see tools file) | Dec 2026 captures | (b)/(c) vendor claims, simulated PnL |

The three Gafarov papers cited in this batch (2610.39458, 2610.41597, 2611.11436) are one author and one research stream, unreplicated for pump.fun follow tests. They do not all share the 88.3-hour window (only 2610.39458 uses that window). No independent replication of 2610.39458 or 2611.11436 was found in this revision. Jia & Sun (Polymarket) and Zhai (Hyperliquid perps) are independent studies at other venues, not replications of the pump.fun follow result.

## What the sources say
- Zhai (Hyperliquid, perpetuals): 17.1 billion Level-4 messages, 14.3 million aggressive orders from 147,113 wallets, 84.3 billion taker notional. Wallets ranked by post-trade price movement "retain that ordering across adjacent ten-day windows, with a rank correlation of 0.52". Adding top wallets' live activity raises out-of-sample R² for one-second returns to 12.31%, "a 13.2% gain (t = 9.2)" that is "1.6 times the largest of 200 activity-matched placebo cohorts". Top-decile markout rises from 1.25 basis points at 0.5 s to 2.11 bp at 10 s; 91.3% of the 231 top-decile wallets trade again in the validation window. Horizon is seconds, so it informs market makers, not delayed followers; venue is perps, not memecoin spot. Overseer 1 notes an appendix remark that a frictionless payoff would not cover the venue fee (sentence cut off in that fetch); I did not re-open that appendix this revision.
- Jia & Sun (Polymarket): 1,541,104 evaluable wallets in 2026 through Oct 17: 68.66% have negative PnL, the top 1% hold 89.2% of total positive profits. Previously profitable wallets had "2.63 times higher odds of remaining profitable in the following week", but the advantage weakens after excluding zero-PnL observations (AUC 0.681 full sample vs 0.577 excluding them; they call robustness limited). Copy test Oct 13–24, 2026: paper account +44.18 pUSD over 283 buys, but excluding the single largest event it is −11.89 pUSD; live: 20 purchases, −3.04 USDC; 13 of 20 executed above source price, mean gap +0.00619 per share; confirmation gaps of 46–188 seconds in ten sampled trades. The authors say the gaps "cannot be attributed solely to execution delay". Their conclusion: "historical profitability does not necessarily translate into persistent trading advantages or profitable copy trading". The live test is only 20 trades, too few for statistical inference (my assessment).
- Gafarov (2610.39458): members "buy earlier than other buyers of the same token and extract more cash than an activity-matched placebo set, while late buyers' net cash flow is negative"; "A follower entering at the earliest group signal loses money out of sample in all 32 configurations and does no better than random entry"; "We also document evaluation errors that turn the same data into apparent profit." Overseer 1, reading the full text, reports mean net return per trade of −7% to −4% under event-level costs and −11% to −8% conservative, with group-bootstrap intervals below zero (I did not re-extract those interval figures this revision; they are consistent with the abstract's all-32-negative result).
- Gafarov (2611.11436): in hindsight-ranked teams, accounts end above 1 SOL in 8 windows (1.10–11.32 SOL), but "free cash exceeds one SOL in only 5"; positions never reaching threshold are 17–94% of equity; online recognition: 9 of 19 teams identifiable only after their last launch; "not executable profits".
- Qin et al.: over 1 Aug 2021–31 Jul 2022 the Ape imitation attack "could have yielded 148.96M USD in profit on Ethereum, and 42.70M USD on BNB Smart Chain" (simulation). Shows copying visible profitable transactions is mechanically easy for fast bots, which means followers of public wallets are copy targets too.

## How we could test it (design, paper only, no trades)
Rejected as an entry signal. If a research-only shadow test is run later (O1/O2), use the pre-registered design in `2026-12-03-whale-backtest-specs.md`: placebo wallets, delay ladder including ≥60 s, vendor fees included, 100+ trades and t > 3 net of costs on a holdout, and the largest-winner-removed check (Jia & Sun). Check vendor API terms first. No vendor auto-buy, snipe, or copy agent. No live capital.

The ~2% per-side cost floor used elsewhere in this batch is from Gafarov 2610.41597 (team cash-flow sign), not from the 2610.39458 follower test. Cite it as such if used as a cost convention.

## Risks
- Survivorship/hindsight: ranking wallets by past PnL then "testing" on that window is the classic error (Gafarov documents it).
- Labeled-wallet bait: wallets known to be tracked can be run as marketing wallets (Bubblemaps claims, see bait/front-running file); copy-following them makes you exit liquidity.
- Latency and fees: tracking vendors charge per trade (Cielo official docs: 1% agent / 0.6% manual, confirmed on re-read and by Overseer 3). GMGN fee figures from third-party reviews remain unverified.
- Concentration: top 1% captured 89.2% of positive profits (Polymarket), so the "smart" set is tiny and crowded.
- Privacy: following named individuals' wallets is public-data analysis but publishing person-level labels is a separate legal question (legal review required).

## Venue, legal, and uncovered flags
- **Binance.US:** No direct execution path. The Owner buys manually on a spot venue (per owner). This idea concerns on-chain DEX / launchpad tokens that were not checked, token by token, against the Binance.US list, and as a class are not the listed-spot market. Research / due-diligence note only unless a specific listed asset is later brought in scope.
- **Legal:** Legal review is required before person-level attribution, named-individual labelling, or storing mixer-linked address sets. Outputs stay wallet-level.
- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buying as a detector, and "no catalyst". Those checks have to come from elsewhere (see `2026-12-03-whale-backtest-specs.md`).

## Hype / pump-and-dump flags
See 2026-12-03-whale-x-grok-smart-wallet-hype-posts.md. Those posts label themselves a "SIMULATED SESSION" and share a fomo.family referral link. Cielo's homepage shows "Simulated PnL" and a "Copy score"; these are vendor-computed/simulated (class c). Cielo's "Snipe token launches" feature (Nov 2026 release notes, https://docs.cielo.finance/whats-new) lets users auto-buy a followed dev wallet's next launch; that is an explicit dev-wallet-bait vector and is rejected as a tool (O1/O2/O3).

## Not measured / gaps
No independent replication of the pump.fun follow-test negative. Zhai's result is perps/seconds; Jia & Sun's live test is 20 trades.
