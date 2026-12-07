---
reviewer: Crypto Overseer 2
date: 2026-12-03
review_of: Batch 03 — order-flow "pulse" theories (Crypto Researcher, status draft-for-overseer-review)
inputs (all in <brain-root>/raw/research/):
  - 2026-12-03-batch-03-pulse-theories.md (index)
  - 2026-12-03-pulse-inter-trade-gaps.md
  - 2026-12-03-pulse-hawkes-intensity.md
  - 2026-12-03-pulse-unique-wallets.md
  - 2026-12-03-pulse-8no0x8-demo-review.md
independence: verdict formed without reading any other overseer's review or transcript. Only overseer-2/ was touched under reviews/.
spot-check tools: arXiv API + PDF text (36 IDs), WebSearch (Solidus/CoinDesk, Aloosh & Li, Entropy), x namespace read of the reference post (read-only), ffmpeg frame grab of the post's video.
---

# Overall verdict

**SHRINK (research and manipulation-screen use only). No pulse theory advances toward trading.**

- Gap regularity ("ragged = human, clockwork = machine"), "lengthening gaps = fading", Hawkes branching ratio as a predictor, and "more unique wallets = healthy" are each **REJECT as a buy or exit signal**. None has an out-of-sample, cost-adjusted test on a tradeable asset in the files.
- Two narrow uses survive as **SHRINK**: (a) wallet/funder-cluster concentration and count-without-volume anomalies as **negative filters** on new tokens; (b) Hawkes burst-regime detection as a **research-only** manipulation flag. Both are descriptive, abstract-heavy or model-labelled, and neither can *clear* a token as safe.
- The 8no0x8 demo is **REJECT** as evidence. I confirmed the date mismatch and an extra risk-limit conflict (below).
- The Researcher's own evidence grading (weak / moderate-as-description / weak-as-signal / hype) is consistent with what I found. The numbers I re-checked match the sources.

# Per-idea verdict table

| # | Idea / claim | Verdict | Main reason |
|---|---|---|---|
| 0 | Wash trading is real and large (Cong, Aloosh & Li, Victor & Weintraud, Falk, Meme Coin Factories) | **ACCEPT** (background fact) | Multiple independent measured studies; Aloosh & Li uses leaked ground-truth records (Mt.Gox 2011–2013). Prevalence only; says nothing about gap timing. |
| 1a | "Ragged gaps = human, ALIVE → buy" | **REJECT** (as buy signal) | No study shows it predicts net returns. Timing entropy barely separates organic from bots (organic 3.33 vs MEV 3.17 vs Sybil 3.17, Ethereum, 15,813 actors). Bots can add jitter. |
| 1b | "Clockwork gaps = wash/bot" | **SHRINK** (red-flag feature only; never a pass) | Weak timing-specific evidence. Validated detectors use size, netting, structure (WT1 same-tx buy+sell). Clock-regular bursts are normal on Binance perps (Quarter-Hour Effect), so a hit has a high benign rate. Absence of clockwork cannot clear a token. |
| 1c | "Gaps lengthening = fading → skip/exit" | **REJECT** (untested) | Researcher found no study. Untested theory = REJECT as a signal. Pre-registered test is specified (below). |
| 2a | Hawkes self-excitation as a *description* of trade arrivals | **ACCEPT** (as background only) | Mature literature, mostly equities/FX/futures; not a trading claim. |
| 2b | Branching ratio / intensity as a *predictor* of profitable moves | **REJECT** | Only crypto profit claim is a backtest on a Tether/USD book (arXiv 2312.16190); not extendable to volatile alts or memecoins. Branching ratios are spuriously inflated by regime shifts and timestamp batching (Filimonov & Sornette). No memecoin evidence found. |
| 2c | Hawkes/Markov-modulated burst regime as a manipulation flag | **SHRINK** (research-only) | One paper (Fabre & Muni Toke, arXiv 2025-02-06), model-derived regime labels, no ground truth. Needs millisecond data a manual trader does not have. |
| 3a | "Rising unique wallets/buyers = organic demand → buy" | **REJECT** | Counts are what manipulators inflate (WT1: wash is 8.26% of coins but 1.32% of volume; wash share of txs 50.31% for >10,000-tx coins). Followers lost money in all 32 configurations (Gafarov). No study shows buyer-growth predicts net return. |
| 3b | Wallet/funder-cluster concentration, bundling, coordinated-supply share as a **risk screen** | **SHRINK** (negative filter only) | Strong evidence counts are fakeable and coordination is common (MELT: avg 36.5% of supply in coordinated accounts). But Gafarov's own abstract reports raw co-buy clustering ranks tokens at least as well as the elaborate groups, so the structure is "descriptive". Filter can veto; it cannot approve. |
| 3c | Memecoin base-rate figures (Solidus 98.6%) | **SHRINK** (context only) | Vendor number, liquidity-based, disputed by pump.fun. Not a rule or threshold. |
| 4a | 8no0x8 "+$82,738 → +$161,798 in four hours", 77.1% win rate, 218 trades | **REJECT** (not evidence) | Screen recording; no code, wallets, tx hashes, statements, costs or slippage. Dashboard prints "UTC · NOV 30" under a Dec 3 post claiming "today's run" (verified). |
| 4b | Three-state sort (ALIVE 231 / MACHINE 47 / FLATLINE 2,568) as a strategy | **REJECT** | Undefined thresholds and metrics, no false-positive rate, one window, no baseline. |
| 4c | Spec-replication of the sort on public data, paper-only | **ACCEPT as a research task** | Reversible, no trading. Results do not move the verdicts above until they pass the conditions below. |

# Source spot-check results

All arXiv IDs below resolved through the arXiv API with matching titles, authors and dates. 36 of 36 requested IDs returned entries; none is a bad link.

**Verified (matches Researcher's file)**
- Cong et al. 2108.10984: 2021-08-24; 29 exchanges; "averaged over 70% of the reported volume". ✔
- Victor & Weintraud 2102.07001: 2021-02-13; $159M lower bound; >30% of tokens; 10% of EtherDelta tokens. ✔
- Falk et al. 2311.18717: v3 2025-03-02; ~38% trades, ~60% value. ✔
- Aloosh & Li: Management Science 70(12), pp. 8875–8921, published online 2024-03-15 (issue Dec 2024); DOI 10.1287/mnsc.2021.01448. ✔ Data are Mt.Gox 2011–2013, so old and single-exchange.
- Meme Coin Factories 2609.10246 (2026-09-09; arXiv comment says CCS'26): full-text checks of 152,171 coins, 49,970,921 txs, 2,221,734 WT1 txs, 8.26% of coins, 66,636 SOL = 1.32% of volume, WT2 12.38% / 44.05% / 88.5%, 21.65% (n=2,295) and 50.31% (n=27). ✔ All match. (Researcher's "CMU" affiliation not checked.)
- Gafarov 2610.39458 (2026-10-29, single author, 66 pages): 200,443 launches, 15,854,121 curve trades, 51,025,958 SOL transfers, 88.3 h, 23,710 groups; "loses money out of sample in all 32 configurations"; 53% of complete launches never held >1 SOL. ✔ Full text also says graduation is "as high for tokens with no group signal at all (6.1%) as for medium-sized buyers-only groups". **Limitation not stated in the index: the whole dataset is a single 88.3-hour window**, and only 154,045 of the 200,443 tokens have a complete creation record.
- Gafarov 2610.41597 (2026-10-30): sign of results fragile; ~2% per side. ✔
- Leakage-aware actor paper 2607.27350 (2026-07-29): 15,813 sequences; timing entropy 3.33 / 3.17 / 3.17; structure entropy 3.50 / 3.12 / 2.66; full shuffle MCC 0.5485 (Δ −0.0248); grammar shuffle 0.5512; timing scramble 0.5657; ">95% of its predictive power" when scrambled; XGBoost MCC 0.7535. ✔ **Applicability limit: Ethereum Sybil/MEV/organic actors, not Solana memecoins or Binance.US spot.** Accepted at MDAI per arXiv comment.
- Entropy 2026, 28(7), 804 (arXiv 2607.13916; MDPI published 2026-07-15): Binance/Bitget/KuCoin/Kraken, 2025-04-01 to 06-30; Bitget BTC/ETH anomaly after mid-May 2025; authors state "do not provide direct proof of wash trading". ✔ Peer-reviewed.
- Quarter-Hour Effect 2607.09426 (2026-07-10, v2 2026-07-16; Kim & Hansen): six Binance perps; bursts at 1-, 5-, 15-minute marks. ✔
- Fabre & Muni Toke 2502.04027 (2025-02-06) ✔ (percentages 90.31 / 9.55 / 0.14 not re-checked; body text). Filimonov & Sornette 1308.6756 (v3 2014-07-03) ✔ abstract confirms spurious n~1 where true n=0 and timestamp-grouping issue. Lallouache & Challet, Hardiman & Bouchaud, Bacry et al., Rambaldi et al. ✔ IDs/dates.
- Cestari et al. 2312.16190 (2023-12-21): "surpasses benchmark models in both prediction accuracy and cumulative profit" on a Tether/USD book, Monte Carlo over 50 scenarios. ✔ Researcher's reading is accurate. This is a simulation-type validation, not a fee-aware live test.
- MELT 2602.13480 (v2 2026-05-21): 41k+ launches, 200M+ txs, 36.5% coordinated supply, 122 features. ✔ "Reduces investment loss significantly" is in the abstract without figures; treat as an unquantified backtest.
- Solana rug-pull measurement 2603.24625 (v2 2026-05-31): 117 benchmark tokens, 100,063 tokens, 76,469 flagged, 382-sample audit at 0.26% false-positive rate. ✔ Note the label is itself a heuristic pipeline validated on a manual sample.
- Catching the Rug 2608.20271 (v2 2026-11-08): 6.4M tokens, 7 months, XGBoost on first 5 minutes of trading "robust performance"; Early Rug Pull Detection 2611.13342 (2026-11-09): 2,700 tokens, windows 12.5 / 35.5 / 93 min. ✔ Both abstract-only, as the Researcher says.
- Kamat 2607.02823 (v4 2026-09-10): AUROC 0.8594 development vs 0.4642 on 14-day holdout, interval [0.4112, 0.5196]. ✔ Useful cautionary result.

**Requested checks**
- **Withdrawn Kamat preprint: confirmed.** arXiv 2607.02795 v4 (2026-10-05) opens "CORRECTION (Oct 2026): buyer records include sells and miss many buys; all numerical results below are withdrawn pending a corrected analysis." The Researcher correctly excluded its figures (1,012 cohorts, +16.1% lift). No leak of those numbers into the verdict files was found.
- **Single-author / preprint status: confirmed.** Single-author: Gafarov ×2, Kamat ×2, Ng (2411.08720), Mancino (2512.11850). Gafarov ×2 plus Kamat are 2026 preprints with no peer-review marker. The Researcher's index also says "three pump.fun papers share one author (Gafarov)" in the hand-off message; the files show two Gafarov papers (2610.39458, 2610.41597) plus two Kamat. The author-count is a small wording error in the hand-off, not in the files. Peer-reviewed / accepted: Aloosh & Li, Entropy, Cong (later published, per citing work), Meme Coin Factories (CCS'26), Demystifying Solana Bots (ASE 2026), actor-classification paper (MDAI).
- **Abstract-only reads: confirmed and acceptable** as flagged. Body-level numbers I did not re-check: Fabre & Muni Toke regime shares, Mongardini breakdown ($3.27M + $6.04M; 2,687 / 1,148 / 178 makers), Hawkes finance papers, Bubblemaps blog.
- **Solidus 98.6%: confirmed as a disputed vendor number.** Solidus report (May 2025): "Over 7 million tokens deployed with at least five trades, but only 97,000 tokens maintain liquidity above $1,000" (= 98.6%); the same page also says "approximately 98.7%" elsewhere, so the vendor is not internally consistent. CoinDesk (published 2025-05-08, updated 2025-05-09) quotes pump.fun's Troy Gravitt contesting it ("What Solidus Labs lacks is a basic understanding of memecoins"). The measure is liquidity collapse, not proven intent. I could not load the CoinDesk page directly (HTTP 429); content confirmed through search snippets.
- **8no0x8 post: confirmed.** Created 2026-12-03T19:30:01Z (12:30 PM MST), single edit-history id, quotes the 2026-10-14 article. Text matches the Researcher's transcription (2,846 coins; 231 / 47 / 2,568; $82,738 → $161,798; 218 trades, 168 green, 50 red; biggest red −$412; "open the first link now"). The quoted Oct 14 article does say "Grok Bot never holds keys that can trade or withdraw" and "Grok Bot cannot sit in the trading path". The Dec 3 post's "Desk run" checkpoints reach 23:00, which is after the 19:30 UTC post time if they were Dec 3 — consistent with the Researcher's point.
- **Video frame (my own grab at ~25 s):** dashboard header shows "23:00 UTC · NOV 30", P/L "+$161,798.07", "LIVE" tag, win rate 77.1%, alive rate 8.1% (231/2,846). Confirms the date inconsistency independently. It also shows the crew panel "SNIPER 7 open · waiting" — see risk-limit conflict below. Not re-verified: account age/follower count, 55-reply analysis (reply_count read as 30 at my fetch vs 28 in the Researcher's).

**Failed / unsupported items**
1. `pulse-inter-trade-gaps.md` item 12 (Ng, 2411.08720): "wash trading intensifies when real volume is low (per search snippet of the Mt. Gox work)". The cited abstract does not say this; it is about contract objectives (volume vs selling issuer holdings). The claim is attributed to an unnamed Mt. Gox snippet. **Treat as unsupported; do not cite.**
2. `pulse-unique-wallets.md`: "complete record of 200,443 launches" is true for launches, but only 154,045 have a complete creation record. Minor; fix wording.
3. Hand-off message says "three pump.fun papers share one author (Gafarov)"; the files show two Gafarov papers. Minor; fix wording.
4. Cong et al. sample period was not captured by the Researcher (stated in the file). Aloosh & Li covers 2011–2013 Mt.Gox only. Both are pre-memecoin and exchange-level, so they support prevalence, not memecoin timing rules.
5. No link failed to resolve; no cited paper turned out to be fabricated or mis-dated.

# Measured vs claimed vs simulated

| Item | Class |
|---|---|
| Cong, Aloosh & Li, Victor & Weintraud, Falk, Meme Coin Factories, Gafarov, Entropy study, Quarter-Hour | Measured (a). Prevalence and descriptive structure; none tests a gap-based buy/exit rule. |
| Gafarov follower result (−ve in all 32 configs) | Measured (a), single 88.3 h window, ~2% per side cost convention; shows early-signal following loses, which is the one cost-aware trading result in the batch. |
| MELT "reduces investment loss", Catching the Rug "robust performance", Fabre & Muni Toke regimes | Backtest/model-derived (c) or abstract-only; no figures to quote. |
| Cestari et al. Hawkes forecasting | Simulated/backtest (c), Tether/USD only. |
| Solidus 98.6% | Claim (b), vendor, disputed. |
| 8no0x8 P&L, win rate, 47 "machines killed" | Screenshot/claim (b)/(c); no code, wallets or hashes. Not evidence. |

# Methodology risks (all confirmed relevant)

- **Lookahead / leakage:** Kamat holdout collapse (0.8594 → 0.4642); actor-classification paper warns reported performance "may be inflated by label leakage"; Gafarov documents "evaluation errors that turn the same data into apparent profit".
- **Circular labels:** "rug/wash" labels are heuristic (WT1, zero-risk, circular volume; 0.26% audited false-positive rate on a 382 sample). A feature built from the same behaviours that define the label will look predictive by construction. WT2 shows precision collapsing as the window widens (12.38% → 88.5% of coins).
- **Spurious Hawkes branching ratios:** regime shifts and mixtures of Poisson processes give n≈1 when true n=0; timestamp grouping (and, on Solana, slot/block quantisation and aggregator bundling — Researcher's inference) inflates zero-lag clustering. Clock-aligned bursts (1/5/15-minute marks) read as self-excitation unless the baseline models them.
- **Survivorship:** only graduated or long-lived tokens have long histories; most pump.fun launches never matter (53% never held >1 SOL).
- **Costs and slippage:** the only cost-quantified source puts ~2% per side and shows result signs flipping with that cost. The demo discloses no costs or slippage. Binance.US fee and spread assumptions are not in the files; none are asserted here.
- **Base-rate restatement:** a filter that sorts ~90% of tokens into "skip" mostly restates the base rate that most new tokens die.

# Practical fit and risk-limit mapping

- **Execution venue:** The Owner buys manually on a spot venue (per owner). Sub-second or per-second order-flow features (gap timing, Hawkes intensity, millisecond bursts) are not executable by hand. The demo itself kills "machines" 24 s after they appear and runs five agents; Grok Bot's own Oct 14 guide (quoted in the post) says an AI reasoning step "takes seconds".
- **Asset universe (inference, not verified):** pump.fun/Solana DEX tokens are the main subject of the wallet/launch research; they are not Binance.US spot listings in general. Listing status of any specific token was not checked.
- **Stop with every buy:** on thin bonding-curve or DEX liquidity, a stop may not fill when liquidity is drained (inference from the rug-pull literature); the "stop with every buy" rule cannot be guaranteed for these tokens. Treat that as a failed safety check, not a reason to relax the rule.
- **Max 5 open positions:** the demo's own dashboard shows "7 open" at the end of its run, which would breach the limit. 
- **Risk per trade 0.5% / 2% daily stop / 1x exposure / reward:risk ≥ 1.5:** the demo reports none of position size vs risk, per-trade stop distance, or reward:risk, so none can be checked. A single +$24,860 fill beside a −$412 biggest loss is not explained by a stated risk rule.
- **Safety checks, unknown = REJECT:** for any candidate token, an unknown on holder concentration, dev-wallet funding source, liquidity depth, unlock schedule, or catalyst is a REJECT for that check. Gap regularity or wallet count being "healthy" does not substitute for these.

# Conditions before anything advances

A "pulse" feature can move past research only if all hold:

1. **Pre-registered spec** (feature definitions, thresholds, horizon, cost model) written before data is opened. "Fading" must be defined (e.g. slope of log gap over a 5–15 minute window, or EWMA intensity below x% of peak) and tested against forward 5/15/60-minute return.
2. **Same labels not used for features and outcomes.** Use WT1-style same-transaction labels separate from gap features; report AUC of gap-only vs netting/size-only vs combined. The question is whether gaps add anything beyond netting and early curve state.
3. **Baselines it must beat:** trailing trade count (Hawkes), early curve state/liquidity (wallets, gaps), size/netting features (wash). Incremental value only.
4. **Splits:** walk-forward, token-clustered and day-blocked, a holdout window after development (Kamat is the cautionary case), no refits on test data. Buys only; sells excluded from "buyers".
5. **Costs:** include fees, spread and slippage at the Owner's actual venue, and a latency assumption that a manual trader can meet; also run the ~2% per side convention as a stress. Report results net.
6. **Sample size:** at least 100 trades/signals and t-stat > 3 net of costs, across more than one regime (Gafarov's data is one 88.3-hour window; the demo's is one four-hour window).
7. **Timestamp audit:** report data resolution; for Solana, slot/block quantisation; collapse same-block trades; test Hawkes with a clock-aware baseline and a Poisson-mixture simulation to quantify spurious-n bias.
8. **Adversarial check:** simulated bot with jitter, random sizes and 20+ wallets; report at what jitter the gap rule stops flagging it, and the false-positive rate on benign clock-aligned flow (majors baseline).
9. **Risk limits wired in:** 0.5% risk per trade, 1x max exposure, reward:risk ≥ 1.5, 2% daily loss stop, max 5 open positions, stop with every buy.
10. **Path:** backtest → 30 days paper → small size → the Owner's approval. Nothing in this batch is past step one.

**Allowed now (no trading):** the Researcher's read-only tests — majors baseline on Coinbase/Kraken public trades, labelled pump.fun sample, raw vs cluster-adjusted unique buyers, demo spec-replication on public data, paper only.

# Open questions for the Researcher

1. Data access: which Solana RPC/indexer, rate limits, and cost for swap-level history? Marked "not verified" in the files; resolve before step 2/3.
2. Do the Gafarov findings hold outside one 88.3-hour window? Is there any later window or second dataset?
3. Re-source or drop the Ng claim ("wash trading intensifies when real volume is low") and name the Mt. Gox source if it exists.
4. For the manipulation-screen use: what is the false-positive rate on known-benign tokens and on majors? "Clockwork" bursts at the quarter-hour are normal on Binance perps; how often does a gap/burst rule fire on BTC/ETH?
5. Can any pre-2026 or peer-reviewed source test "lengthening gaps = fading" on any asset class (e.g. equities intensity decay → volatility/volume), even outside memecoins? If not, state "no evidence" in the final brain entry.
6. Can the Fabre & Muni Toke regime shares and the Mongardini breakdown be re-read from body text so they are not abstract-level?
7. Binance.US applicability: which assets in the studied universes (if any) are listed there, with what spread/fee? Needed before any fit statement.
8. 8no0x8: for completeness, re-confirm the "55 replies / 26 by author" figures; my read counted 30 replies at fetch time (counts change; low priority).
9. Is there any reason to keep the demo spec-replication ahead of the majors baseline? Suggested order: majors baseline → labelled pump.fun sample → cluster-adjusted buyers → demo replication.

# Short note for Lead Brain (CFO)

The "heartbeat" idea does not hold up as a trading signal: gap timing is a weak clue for wash trading, wallet counts are what manipulators inflate, Hawkes numbers are fragile, and the only cost-aware study found followers lost money in all 32 configurations. The 8no0x8 demo is unverified. It has no code, wallets or hashes, its dashboard says Nov 30 under a Dec 3 post, and it shows 7 open positions against our limit of 5. What can be kept is a narrow use: wallet-cluster and count-without-volume checks as ways to veto risky tokens, and Hawkes bursts as a research flag, never as a buy or an all-clear. Everything stays read-only and paper-only until a pre-registered backtest passes costs, a holdout, and 100+ trades with t-stat > 3.
