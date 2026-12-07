---
date: 2026-12-03
reviewer: Crypto Overseer 1 (independent risk review; other overseers' verdicts not read)
subject: Batch 03 — order-flow "pulse" theories (Researcher files dated 2026-12-03)
inputs: 2026-12-03-batch-03-pulse-theories.md, 2026-12-03-pulse-inter-trade-gaps.md, 2026-12-03-pulse-hawkes-intensity.md, 2026-12-03-pulse-unique-wallets.md, 2026-12-03-pulse-8no0x8-demo-review.md; <workspace>/pulsef/f01.png and f09.png (frames only; the video itself was not watched)
authority: may block or shrink, never loosen
---

# Overall verdict: SHRINK (veto-only)

No pulse theory is accepted as a buy signal, exit signal, or sizing input. Two ingredients survive in a reduced form, as **skip-only flags**: (a) clockwork/identical-size buying, which is already one of our rug/pump red flags, and (b) wallet-concentration / transaction-count-without-volume patterns as manipulation indicators. The Hawkes approach and the 8no0x8 demo are rejected for trading use. Nothing in this batch qualifies to enter the 30-day paper stage as a signal.

Reasons in one paragraph: the Researcher's classification holds up on checking. Every measured result that touches timing or wallet counts either says the signal is weak (timing entropy barely separates bots from organic wallets; follower strategies lose money out of sample) or says the metric is what manipulators inflate (count without volume). No measured study supports "lengthening gaps = fading", Hawkes branching ratios predicting memecoin returns, or unique-buyer growth predicting net returns. The one demo has no code, wallets or hashes, and a date that does not match its post. Unknown on a safety check = REJECT, so none of these can be used to permit a trade.

# Per-item table

| # | Item | Evidence class | Verdict | Reasons |
|---|---|---|---|---|
| 1a | Gap regularity as wash/bot detector ("ragged = human, clockwork = wash") | Weak for timing specifically; wash trading prevalence itself strong (measured) | **SHRINK**: veto-only | Validated detectors use size, netting and account structure (Cong, Aloosh & Li, Victor & Weintraud, Meme Coin Factories WT1), not cadence. Timing entropy organic 3.33 vs MEV 3.17 vs Sybil 3.17 (arXiv 2607.27350, 15,813 actors) and a 2026 exchange-anomaly study found the suspect regime *more* irregular (arXiv 2607.13916). Clock-aligned bursts are normal on Binance perps (arXiv 2607.09426), so regular ≠ wash. Bots can add jitter. Allowed use: the existing "clockwork, identical-size buys" red flag may keep blocking/skipping a token. A ragged/"human" gap pattern gives **no** positive credit and never offsets another red flag. No automated threshold (CV, jitter %) is approved. |
| 1b | "Lengthening gaps = fading" as exit/skip signal | Not found: no study | **REJECT** | No measured test, no sample, no holdout, no costs. In a Hawkes model longer gaps are mechanical decay (theory), not evidence of predictive value. It also cannot replace the stop that goes with every buy, and cannot define the R:R ≥ 1.5 target. |
| 2 | Hawkes intensity / branching ratio | Moderate as description (equities/FX/futures, some BTC); weak as predictor | **REJECT** for any entry, exit, sizing or regime use | Branching-ratio estimates are biased by regime shifts and timestamp batching (Filimonov & Sornette 1308.6756: Poisson mixtures give spurious n≈1 when true n=0), many fits are not statistically significant (Lallouache & Challet), and clock effects get read as self-excitation. The only crypto profit claim (arXiv 2312.16190) is a backtest on a Tether/USD book, with sample and period not captured; it cannot be extended to volatile coins. No Solana/memecoin branching-ratio or predictive study exists. Burst-regime manipulation flags (Fabre & Muni Toke) rest on model-derived labels with no ground truth. Offline descriptive work on majors may continue as research; it is not a paper-stage candidate. |
| 3a | Unique-wallet / unique-buyer growth as buy signal | Weak; no controlled study found | **REJECT** | Counts are cheap to inflate and often coordinated (MELT: 36.5% of supply in coordinated accounts on average; Meme Coin Factories: wash share of transactions 21.65% for 1,000–10,000-tx coins, 50.31% above 10,000). Best controlled study (Gafarov 2610.39458): early-signal followers lose money out of sample in all 32 configurations, no better than random entry; signals add nothing beyond early curve state. |
| 3b | Wallet counts / concentration / count-without-volume as manipulation flag | Strong that counts are manipulated; flag's own predictive value is weak-to-moderate, label-circular in places | **SHRINK**: veto-only | Allowed use: skip or downgrade a token when holder clusters/bundles, shared funders, or a transaction-count jump without volume are visible. Block only; never a reason to buy or to enlarge size. Applicability is narrow (see Binance.US data note). Labels are partly heuristic and the group constructions are sensitive to definitions (Gafarov 2610.41597), so false positives are expected and acceptable for a veto. |
| 4 | 8no0x8 "Pulse Desk" demo (+$82,738 → +$161,798) | Hype / unverified (screen-recording profits) | **REJECT** | See demo section below. Zero verifiable data; not evidence of edge in any form. |

# Evidence checks

## Measured vs claimed
- Measured, with samples: wash trading prevalence (Cong 29 exchanges; Victor & Weintraud DEXs; Meme Coin Factories 152,171-coin sample), launchpad group behavior (Gafarov 200,443 launches over 88.3 hours), rug-pull labelling (arXiv 2603.24625).
- Claimed / vendor: Solidus 98.6% (liquidity-threshold definition, disputed by pump.fun), Bubblemaps guidance, all 8no0x8 numbers.
- Simulated / backtest only: Hawkes forecasting on Tether/USD, MELT's "reduces investment loss significantly" (no figures in abstract), 8no0x8 P&L.
- Nothing in the batch meets the pipeline bar: no study reports 100+ independent trades, net of Binance.US-relevant costs, with t > 3 on a holdout, for any of these signals.

## Lookahead / overfitting / circular labels
- Gafarov: single 88.3-hour window; the author says claims are limited to that window; he documents "evaluation errors that turn the same data into apparent profit". The 32-configuration follower test used an exit rule chosen on the first 70% of signals (found in the paper text), so it does have a holdout, but only one window.
- Kamat (2607.02823): development AUROC 0.8594 vs held-out 0.4642 (95% interval [0.4112, 0.5196]). This is a clean overfitting/label-error warning and is used by the Researcher only as a caution, which is correct.
- Rug labels (2603.24625, Catching the Rug, Early Rug Pull Detection) are rule-derived; the 76,469-of-100,063 labelling has a 0.26% manual-audit false-positive estimate on 382 samples (paper abstract) but still depends on the label rule. Wash labels in the memecoin papers are heuristic with no ground truth (the Researcher says so). Treat detector AUCs trained on these labels as circular until tested against an independent outcome.
- Base-rate trap: a three-way sort that puts ~90% in "skip" partly restates the base rate that most new tokens die.

## Fees and slippage
- The ~2% per side figure comes from Gafarov 2610.41597 and is a pump.fun figure. It does not transfer to Binance.US. Binance.US fees and spread/slippage at the Owner's order size are not captured anywhere in the batch; any future test must use measured Binance.US costs, not this number.
- The demo shows no slippage model on thin memecoins.

## Holdout and sample size
- None of the pulse signals has a pre-registered holdout test with 100+ trades and t > 3. The 8no0x8 sample (218 trades, 168 green, 77.1%) has no per-trade returns, so no t-stat can be computed, and the trades are unverified.

# Source spot-check results (done the evening of 2026-12-03, Denver time)

**Existence/title/author/date (arXiv API): 36 of 36 arXiv IDs cited across the five files resolve, and titles, authors and submission dates match the Researcher's dates.** IDs checked: 2609.10246, 2610.39458, 2610.41597, 2607.09426, 2607.02795, 2607.02823, 2607.13916, 2607.27350, 2607.28424, 2603.24625, 2602.13480, 2507.01963, 2502.04027, 1308.6756, 2108.10984, 2102.07001, 2312.16190, 2611.20839, 2608.20271, 2611.13342, 2311.18717, 2105.00733, 2206.07831, 2411.08720, 2401.09361, 1502.04592, 1403.5227, 1406.3967, 1602.07663, 1610.05383, 2306.17095, 2512.11850, 2312.02752, 2209.04603, 1904.05234, 2405.17944. Authors: the two Gafarov papers (2610.39458, 2610.41597) are by the same single author, and both Kamat papers (2607.02795, 2607.02823) by one author; 2607.02823 is not withdrawn.

**Quoted numbers found in the source text (abstract or full PDF text):**
- Meme Coin Factories 2609.10246: 152,171 coins, 49,970,921 transactions, WT1 2,221,734 wash transactions across 8.26% of coins, 66,636 SOL = 1.32% of volume, WT2 12.38% / 44.05% / 88.5% by window, 21.65% (n=2,295) and 50.31% (n=27) wash shares. All match.
- Gafarov 2610.39458: 200,443 launches, 15,854,121 curve trades, 51,025,958 SOL transfers, 88.3 hours, 23,710 groups, "loses money out of sample in all 32 configurations", "none for graduation", "no information beyond early curve state", 53% of complete launches never hold more than 1 SOL. All match. Gafarov 2610.41597: "about two per cent per side" match.
- Fabre & Muni Toke 2502.04027: 90.31% / 9.55% / 0.14% state shares; 24.20% / 21.39% suspicious buy/sell volume, 216M USD vs 25% / 24.30%, 233M USD; burst on 2023-12-26. All match. Labels are model-derived (consistent with the Researcher's note).
- Leakage-aware classifier 2607.27350: 15,813 actors; structure entropy 3.50 / 3.12 / 2.66; timing entropy 3.33 / 3.17 / 3.17; Cliff's δ ≈ −0.02; shuffle MCC 0.5485, grammar 0.5512, timing scramble 0.5657; XGBoost MCC 0.7535. All match.
- Complexity study 2607.13916: Bitget BTC/ETH anomaly after mid-May 2025, transaction count up without proportional volume, "higher short-pattern irregularity", "do not provide direct proof of wash trading"; period 2025-04-01 to 2025-06-30. Match.
- Kamat 2607.02795: **withdrawal confirmed**. arXiv comment field: "Correction notice added on page 1: the buyer records include sell transactions and miss many buys, so all numerical results are withdrawn pending a corrected analysis." Researcher's exclusion is correct. Kamat 2607.02823: AUROC 0.8594 vs 0.4642, interval [0.4112, 0.5196] match.
- Rug-pull paper 2603.24625: 117 benchmark tokens, 100,063 tokens, 76,469 rug pulls, 382-sample audit match.
- Cong 2108.10984: "averaged over 70% of the reported volume" on unregulated exchanges, match. Victor & Weintraud: 159 million USD match. MELT: 36.5% match. Quarter-Hour Effect: six Binance perpetuals, roundness declines during bursts, match. Filimonov & Sornette: spurious n~1 vs true n=0 and packet-grouping timestamp language match. Lallouache & Challet: endogeneity about 0.8, sub-critical, match. 2312.16190: Tether/USD, 50 Monte Carlo scenarios, "cumulative profit" claim match.
- Solidus (via web search results of the Solidus page, CoinDesk and secondary summaries; direct CoinDesk fetch was refused with 429): 7M+ pump.fun tokens with at least five trades, 97,000 above $1,000, 98.6% below; pump.fun disputed the fraud framing. Matches the Researcher's note (the Solidus page itself also says 98.7% elsewhere in its intro, a small internal inconsistency in the vendor report).
- 8no0x8 post, re-read via the X API: created 2026-12-03T19:30:01Z (12:30 PM Denver time), single edit-history id (never edited), account created 2022-03-09, 2,817 followers, quoted post is the 2026-10-14 article. Match.

**Not verified by me (so unconfirmed, not failed):**
- Journal references (Management Science 70(12), Phys. Rev. E, Chaos, Quantitative Finance 25(5), Entropy 28(7) 804) and SSRN 3362153 content; peer-review status of the 2026 preprints.
- Quoted numbers that exist only in papers not fetched in full (Aloosh & Li, Falk et al., Mongardini & Mei figures such as 707 tokens / 82.8% / $9.3M, Catching the Rug and Early Rug Pull Detection details, Doge of Wall Street 25 seconds / 94.5% F1, Demystifying Solana Bots figures). The Researcher flagged most of these as abstract-only.
- The text of the author's Oct 14 article and the reply-thread statistics (55 replies, 26 by the author); the X API call returned a truncated post text and no article body.

**Sources that failed verification: none.** No fabricated or mismatched arXiv ID, title, author or date was found. Two cosmetic differences: Gafarov's PDF is dated October 30, 2026 inside while arXiv lists submission on 2026-10-29 (time-zone level); reply count on the post moved from 28 to 30 since the Researcher's read (live metric).

**Caveats on the evidence base that stay in force:** much of the 2026 literature is recent single-author or small-team preprints; three pump.fun papers in the wider crypto batch share one author (Gafarov, two of them in this batch); rug and wash labels are partly circular; the Solidus figure is a disputed vendor number; the Researcher's "not captured/not found" items are unknowns and are treated as such.

# Demo review (8no0x8 "Pulse Desk")

Frames f01 (19:10 on the dashboard clock) and f09 (23:00) viewed; I did not watch the video and make no claim about frames in between.
- Dashboard clock reads "UTC · NOV 30" in both frames; the post is dated 2026-12-03 19:30 UTC and the author says "today's run". The dashboard window ends at 23:00, which is after the post was published if it were Dec 3. Confirmed by me.
- f09 values match the post: win rate 77.1% (168/218), 2,846 scanned, 231 alive / 47 machine / 2,568 flatline, P/L +$161,798.07, balance $574,598.07, morgue 47/47.
- f01 shows 184 trades (138 green, 46 red, 75.0%) and P/L +$86,057.61 at 19:10, with fill-tape rows timed 18:24 to 19:02, so the "today" P/L includes trades from before the 19:00 start of the run curve. The headline "+$82,738 → +$161,798 in four hours" therefore compares a mid-day figure to an end-of-day total; the increment shown is $161,798.07 − $82,738 = $79,060 over the checkpoints (my arithmetic), and trade count rises from 184 at 19:10 to 218 at 23:00, i.e. 34 trades in the later period (my arithmetic from the two frames).
- Per the Researcher (not re-verified by me): no code, repo, wallets or transaction hashes in the thread; the "first link" is the unrelated Oct 14 article; the article says the agent never holds trading keys and should not sit in the trading path; skeptical replies were left without data; many author replies look templated.
- The dashboard's own panels show "chart 1h" percentages and market caps, against the "zero charts" slogan; "jitter", "alive", "wallets" are undefined.
- Whether the numbers are live fills, paper trades or a scripted replay is not disclosed. In every case the screen recording is not evidence.

# Binance.US applicability (data availability)

- Binance.US public trades (`/api/v3/trades`, called today) return only: trade id, price, qty, quoteQty, time, isBuyerMaker, isBestMatch. There is **no account or wallet identifier**. The demo's "same 4–6 wallets", "wallets exploded 1,140 → 3,912" and wallet-HHI/funder-cluster features cannot be computed from Binance.US order-book data. Gap statistics from that feed describe aggregate order flow from many accounts and are exposed to the clock-aligned algorithmic bursts documented on Binance perps.
- Per-wallet data exists only on-chain for Solana-native tokens. Binance.US `exchangeInfo` today shows these symbols in TRADING status: BONKUSD, BONKUSDT, TRUMPUSD, JUPUSD, WIFUSDT (WIFUSD returned "Invalid symbol"; PUMPUSD returned "Invalid symbol", other PUMP quote pairs not checked). On-chain holder/cluster data for those tokens would describe DEX/wallet activity, not the Binance.US venue where the Owner's fill happens, and the batch has no study linking on-chain wallet counts to later Binance.US returns.
- Fresh pump.fun launches, where nearly all the wallet-lineage and wallet-count evidence sits, are not Binance.US-listed and cannot be bought there. That body of evidence is therefore useful, at most, as a manipulation-pattern reference, not as a screen for anything the Owner can buy.
- The Owner buys manually. The demo's seconds-scale logic (machines "killed" within 8–36 s, sniper entries) cannot be actioned by a manual buyer, and it conflicts with the risk rules on a stop with every buy and R:R ≥ 1.5 defined at entry.

# Fit to risk limits (allowed use only)

- Veto-only flags (1a, 3b) reduce or block trades. They do not change risk per trade (0.5%), exposure (1x max), R:R (≥ 1.5), the 2% daily loss stop, the 5-position cap, or the stop-with-every-buy rule. They may not be used to raise size, relax a stop, or add a position.
- Any flag that fires blocks; a flag that does not fire is silent, not a green light.
- Gap-fading and Hawkes-intensity exits (1b, 2) are rejected, so no exit may be tied to them in place of the stop.

# Conditions before anything moves to paper

Nothing from this batch currently moves to the 30-day paper stage. For any pulse-derived signal to be resubmitted for review, all of the following are needed, with unknown = REJECT:
1. Pre-registered definition (thresholds, windows, what counts as a "buy" and a "wallet") written before data is touched, and a data source that actually exists for the instrument the Owner buys on a spot venue (per owner) (state which feed, with timestamp resolution).
2. Backtest with 100+ independent trades (distinct tokens/days, not overlapping windows), net of measured Binance.US fees and spread/slippage at the Owner's size, t-stat > 3, with a day-blocked / token-clustered holdout that was untouched during tuning.
3. Incremental value over simple baselines (trailing trade count and volume, early curve state/liquidity, plain volume/age filters), not over zero. A signal that only restates the base rate that most new tokens die does not count.
4. Label hygiene: buys separated from sells; no wallet/cluster data from after the decision time; no labels derived from the same feature; independent outcome (forward net return after costs), not a wash/rug label built from related heuristics.
5. Adversary test: a jittered, randomized-size, multi-wallet bot must be shown not to pass the filter; false-positive rate on benign clock-aligned flow on majors reported.
6. Risk-rule fit shown explicitly: stop at entry, R:R ≥ 1.5, 0.5% risk, 1x, ≤ 5 positions, 2% daily stop, and an action latency a manual buyer can meet.
7. Then 30 days paper, then small size, then the Owner's approval. The 8no0x8 demo's numbers play no part in any of these steps.

Researcher's own proposed tests (majors baseline, WT1-labelled pump.fun sample, raw vs cluster-adjusted buyers, spec replication of the three-state sort) are fine as read-only research. Note that tests 2 and 3 use data from venues the Owner cannot trade on; results from them do not satisfy condition 1 for a Binance.US buy.
