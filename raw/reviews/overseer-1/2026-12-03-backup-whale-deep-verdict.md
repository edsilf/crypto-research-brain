---
date: 2026-12-03
reviewer: Crypto Overseer 1 (independent risk review for the Owner)
reviewed: backup batch, whale lineage deep dive (index 2026-12-03-backup-batch-whale-deep.md + 6 files 2026-12-03-backup-whale-*.md + scripts/data in <workspace>/backup-whale-deep/)
other overseers' verdicts read: none
authority: block or shrink only; nothing here loosens a limit
scope note: Lead Brain relayed that the Owner put DEX/Solana memecoins in scope. The Owner has not confirmed this in Overseer 1's chat. Solana-lineage items below are judged conditionally. The BTC/ETH items fit Binance.US regardless.
research files modified: none
---

# Overseer 1 verdict: backup whale deep dive

## Overall verdict: SHRINK (with several items REJECTED)

- Nothing in this batch is approved as a trading rule. Nothing moves to the 30-day paper stage.
- Allowed use: **veto and research only.** A hit may block or shrink. A clean result is "no information", never a pass.
- The batch's strongest parts are descriptive and checkable (traces, execution microstructure, pump-group measurements). Its "tradable" claims are untested.
- Two headline statements need correcting (see Errors): the Marino et al. result is mixed, not a clean contradiction, and the ETH exchange-netflow evidence is weaker than "moderate".
- **Joining or following pump groups: REJECT outright.** Pump-group data is acceptable only as an avoid-list signal.
- Unknown on a safety check means REJECT for trading. Funding trace accuracy, exchange-wallet label accuracy, fresh-wallet false-alarm rate, and legal review of person-level attribution are all unknown.

## Per-item table

Evidence class: (a) measured, (b) claim/vendor/anecdote, (c) simulated or screenshot.

| # | Item | Evidence class (my read) | Verdict | Reasons |
|---|---|---|---|---|
| 1a | Bloodline sort: ROTTEN leg (funder linked to past rugs = kill) | (a) phenomenon, from batch 02 sources | **SHRINK**: veto only | Same as my batch-2 items 1 and 3: hit = avoid, miss = no information. Launchpad stealth-deployer/relay tools (vendor claim) and the traces below mean misses will be common. |
| 1b | Bloodline sort: CLEAN leg (funder has history of tokens that held = buy) | (a) weak and mixed; (b) anecdote | **REJECT** as a buy signal | Marino et al. does not support it, but does not cleanly refute it either (see Source checks). The only creator test (graduation outcome, not profit) reports a suggestive positive for the top-10 successful creators with small counts, and its conclusion says no improvement. Reputation farming (0xwhippa story) and front-running of known devs (Shade post) are unverified claims. No test with costs, stops or a profit outcome. Unknown safety status of a "clean" label. |
| 1c | Bloodline sort: UNKNOWN + "3 smart wallets in 10 min" | (a) batch 02 follow-test negatives; Bai (a) on a different venue | **REJECT** | Convergence copy-trading. Gafarov's follower lost in all 32 configurations (batch 02). Bai's decomposition is on Uniswap v3 USDC-WETH and an on-chain order book, not memecoins (the file says its application here is inference). |
| 1d | mikoggez profit claims ($500 to $32,418.70, $300 to $41,286, 152 trades 108 green) | (c) | **REJECT** (no evidentiary weight) | Verified on X: the post is dated 2026-11-29 15:04 UTC, about 186K views, from an account created 2026-10-24 with 1,052 followers; its text presents "$500 → $32,418.70 overnight" as a result. The Researcher says the post and article label the numbers "simulated"; I did not confirm that wording (I read the tweet text, not the article body). No transaction hashes found by the Researcher. |
| 2 | Worked lineage traces (3 traces) and "throwaway chain" veto feature | (a) hops, verified; (a) none for predictive value | **SHRINK**: use only to build a service-address exclusion list and a candidate veto feature for testing. No gate until tested against outcome labels. | Traces 1 and 2 reproduce on-chain. Trace 3 is 6 recorded traces (not 7), biased sample, no outcome labels. A throwaway-chain flag is a hypothesis; it is not shown to predict a rug or collapse. Legitimate privacy-minded devs may do the same (the file says so). Solana-only; applies only if the Owner confirms DEX scope. |
| 3 | Fresh-wallet pre-event funding (Hyperliquid, Polymarket) | (a) timelines as published; (b) attributions; no (a) on predictive value | **REJECT** for trading. Research at wallet level only. | The false-alarm rate is "the key unknown" per the file, so it is unknown on a safety check. Informed entries are usually complete before an alert (the file says the final buys were about 3 hours before the event). Not on Binance.US; Hyperliquid/Polymarket. Legal flag: acting on suspected material non-public information. Person-level naming issues (see Errors 4-5). |
| 4 | How whales execute buys (TWAP, splitting, herding vs racing, fills vs orders) | (a) two 2026 preprints + one Researcher measurement | **SHRINK**: context for reading whale-alert posts only. Not a signal. | Barone & Lillo and Bai verified. The file itself calls it weak as a signal. Hyperliquid/Uniswap evidence, not memecoin or Binance.US. Overlaps backup-pulse whale-execution footprints. |
| 5a | ETH exchange net-inflow predicts lower ETH returns (Chi, Chu & Hao) | (a) in-sample regressions, 2017-2023, no costs | **SHRINK**: candidate for a pre-registered backtest only. Not approved as a trade rule or as a DCA skip/halve overlay. | See ETH netflow audit below. Evidence is weaker than "moderate". Intraday 1-6 h signal, and hourly flow data is not free. |
| 5b | BTC exchange net-inflow signal | (a) mixed | **REJECT** | Chi finds no BTC predictive power except a positive sign at 4 h. Hoang & Baur (abstract) report the opposite sign for BTC (negative), and say inflows are themselves triggered by large negative shocks. The two papers conflict. |
| 5c | "Accumulation" via outflow streaks (H3), and Glassnode accumulation score | (b)/(none) | **REJECT** | Chi: "no consistent relationship" for ETH net outflows. Glassnode score is vendor documentation with no test. |
| 5d | CryptoQuant exchange whale ratio backtest | (b) vendor | **REJECT** | Verified as described: 60 events, medians, 17-38 per split, no costs or significance tests, 15 of 60 events in 2022. Vendor's own words: "tendencies, not rules". |
| 6a | Coordinated pump groups as an avoid-list | (a) several measured datasets, mostly 2018-2023 CEX data plus 2026 Telegram/BSC studies | **SHRINK**: veto only. | Papers verified. The proposed Coinbase/Kraken minute-data veto is untested (X, Y, Z thresholds unset). It needs a "no catalyst" condition, since listings look similar. Not measured on Binance.US. |
| 6b | Joining, copying or front-running pump groups or "VIP" calls | (c) simulated returns in some papers | **REJECT outright** | Market manipulation exposure. Measured outcomes for late buyers are negative: about 30% relative price drop a year after (Clough & Edwards); honeypot variant where organizers gain in 99.3% of 3,677 events (Cernera et al.). The 60% return in Xu & Livshits is a 2018-19 model result. |

## Source checks

### Marino et al., arXiv 2602.14860: verified, claim partly confirmed
- Exists: "Predicting the success of new crypto-tokens: the Pump.fun case", Marino, Naviglio, Tarantelli, Lillo, submitted 2026-02-16.
- The Researcher's quote is accurate and appears in the conclusion: "conditioning on prolific token creators does not improve predictive performance relative to the baseline and is associated with patterns consistent with creator-specific incentives." The "modest uplift ... ex-post information" quote for successful traders also matches.
- **The body of the paper says something more mixed.** In the creator analysis, "successful" creators are defined on the first half of the month (at least 50 tokens, graduation ratio above 0.001) and tested out of sample on the following two weeks. For the top-10 creators, the paper says the conditional graduation probability "even exceeds the economic breakeven curve" at advanced bonding-curve stages, but that "the statistical support in this conditioning is limited" and the estimates should be read "with appropriate caution". Table II shows the ten creators with 2-11 graduated tokens each out of 51-268, ratios 0.023-0.084.
- The outcome is graduation, not profit or absence of a rug. Even the top-trader curves stay below the paper's "breakeven" curve for a naive buy-and-hold. The Researcher states it read the conclusion passages, not the tables.
- Net: "clean dev = buy" is **not supported**, but "contradicted" overstates it. The test is indirect (prolific plus graduated, not funder-clean).

### Chi, Chu & Hao, arXiv 2411.06327: verified; see ETH netflow audit.
### Hoang & Baur: verified directly (not second-hand any more)
- Journal of Banking & Finance 144 (2022), article 106622. Abstract: exchange reserve changes are "negatively related to contemporaneous and future bitcoin returns"; flows onto exchanges "are triggered by large negative shocks and increased volatility". The Researcher's "(daily)" qualifier is not in the abstract; I did not read the full text. The reverse-causality sentence is not in the Researcher's file.

### DOJ indictment: verified as quoted
- DOJ Office of Public Affairs release, 2026-04-23: the quotes in the fresh-wallet file match (account created "on or about Dec. 26, 2025"; "approximately 13 bets"; "approximately $33,034"; "approximately $409,881"; proceeds to "a foreign cryptocurrency vault"). The release names no wallet address. The Researcher's file says the match to wallet 0x31a56e... is "consistent ... but not confirmed", which is how I read it too. Stated figures differ in kind (published wallet analysis: about $32.5K in, $436,759.61 cashout; DOJ: $33,034 wagered, $409,881 profit), so the match remains an inference.
- Does the file state person-level attribution as fact? **Not as fact.** The indictment is presented as allegations, and the wallet-to-defendant link and the "pointed at the wrong person" reading are conditional ("If the indicted account is the same trader..."). Still flagged: it places a named, charged individual next to a specific wallet, and re-states a third party's naming of a second individual (see Errors 4-5). Legal review has not been done.

### Other sources
- **Verified:** 14 further arXiv IDs matched on title, authors and date: 2411.06327, 2611.02616, 2606.15715, 1811.10109, 2105.00733, 2504.15790, 2309.06608, 2306.02148, 2610.10149, 2609.01176, 2605.09431, 2211.08281, 2605.02286, plus 2602.14860. Quoted figures matched in abstracts or full text for: Bai (0.65-0.86 herding share, 0.05-0.10 kappa on the small pool, 0.34-0.52 for swaps above $100k, "three quarters or more"), Barone & Lillo (465,000 vs 4.3 million, about 10 bp and 5 bp, little to no front-running), Cernera et al. (83 channels, 3,677 events, 99.3%, over $7 million), Karbalaii (70% within an hour, medians above 100%), Clough & Edwards (30% relative drop), Xu & Livshits (412, 60%), La Morgia (about 900 events, 25 seconds, 94.5% F1), Moura (14,499 channels, 47 events), PumpSense (F1 0.79/0.83, 2,246), Nechepurenko ("exactly zero" short-window pre-event drift).
- **Verified:** CryptoQuant whale-ratio post (2026-11-20; all table figures and caveats), Bubblemaps MELANIA post (2026-11-20; $2.4M sniper, CCTP to 0xcEA, FixedFloat in route 2), 108 Capital post (2026-01-05; wallet, funding time, $96 probe, ladder, sleeper and patient-sniper wallets), Lookonchain feed 42476 (2026-01-05; 252.39 vs 252.91 SOL claim; headline names a person as "linked"), Solscan label "FixedFloat Exchange" for 5ndLnE..., Coin Metrics community API (daily free, hourly forbidden).
- **Unverified (not retried, or not reachable this pass):** The Block article (Coffeezilla 20:49 GMT / ZachXBT quote), 4pillars research page, nothingevrhappens substack ($436,759.61), Specter thread, Shade and 0xwhippa X posts, Glassnode docs, Herremans & Low numbers beyond metadata, hourly-flow availability at other vendors. The BTC-wallet fills claim (last short 20:49 GMT) is a claim in the file and stays unverified.

## Trace and script audit

### Trace 1 (MELANIA sniper P5tb4): hop 0 and 1 verified live
- Solana public RPC: first funding tx 62UJzSGf... at 2025-01-16 15:43:31 UTC, 24.040819 SOL, from 5ndLnE... (system transfer after an advanceNonce instruction).
- Solscan page for 5ndLnE... shows public name "FixedFloat Exchange", SOL balance 6,846.396 (file: 6,849.35 at its read time; difference is live balance drift).
- The Bubblemaps link (profits out via CCTP to 0xcEA, FixedFloat in route 2) is verified as a vendor claim. **Dead end at a no-KYC swap: confirmed.**
- LIBRA creator full address string "DEfcyKc4yAj...": I queried it. The account does not exist on Solana mainnet (no signatures, no account info). The string is unverified and should not be used.

### Trace 2 (Hyperliquid tariff shorts): hops verified
- Arbitrum receipts re-read: 0x4f9a37 to 0xb317 80,000,000 USDC (block 387769482, 2025-10-09 16:34:32 UTC); 0x4f9a37 to 0x2ea18c 30,000,000 USDC (block 387921700, 2025-10-10 03:08:18 UTC); 0xb317 to the Hyperliquid bridge 80,000,000 USDC (2025-10-09 16:39:41 UTC); 0x757f88 to 0x4f9a37 100 USDC test transfer (block 387219504, 2025-10-08 02:27:23 UTC).
- Hyperliquid info API re-read: 0xb317 has one ledger entry before 2025-10-10 (80,000,000 USDC deposit 16:39:54 UTC); 0x2ea18c has 86 entries before that date; 0x757f88 received 2,999.999981137 UBTC at 2025-10-07 17:06:31 UTC after a 0.0019766142 UBTC test at 16:39:58 UTC; 0x574baf sent UBTC to 0x757f88 and about 20 UBTC to 0x2ea18c on 2025-08-20, and received 21,000,000 UBTC from 0xf036a5 on 2025-02-01.
- **False-merge claim:** the data is consistent with 0x574baf being a distribution/system address (21,000,000 UBTC inflow, thousands of outgoing transfers). The label is the Researcher's inference; I found no official label either. Treat as a service address for exclusion.
- ETH-short fills recomputed from fills_all_0x2ea18c...json: 10,694 opening fills, 51 order IDs, 03:49:47 to 20:01:26 UTC, 95,036.785 ETH, $412.37M at fill prices, median fill 0.461 ETH, 55.8% taker, 3 auto-deleveraging fills (65,478.495 ETH, closedPnl field $52.86M), 8,230 close fills. **All match the file.** closedPnl is the API field, not net of funding.

### Trace 3 (15-token sample): arithmetic verified, counts wrong, sample biased
- Re-computed from sample_trace.json: creation times, funding times, gaps and amounts match the file's table; two first-funding transactions (DYkx, 93tu) re-read live and match exactly.
- **Counts do not match the data.** sample_trace.json has 6 traced records (DYkx, 9rCw, PL6C, Ab7q, 3t34, 93tu), 6 RPC errors (KeyError 'result') and 3 skips (history over 40,000 signatures). The file says 7 traced, 5 failed, 3 skipped, and "3 of 7". The data supports **3 of 6** (and the file's table lists 6 rows, not 7). Of the 6, one (Ab7q) is a creator with 5,000+ signatures, so no hop was traced.
- "Each hop wallet holding exactly 5 or 15 signatures" is true of the second and third hop wallets only. The creator wallets have 21, 929 and 152 signatures.
- The three throwaway chains are internally consistent: each hop funded 1-3 seconds after the next; hop 3's own funder was never reached within the 3-hop limit (senders EcMbG..., EvZt8..., 5bb2E... recorded in JSON).
- **Selection bias in the sample:**
  - Source is DexScreener "latest token profiles", i.e. tokens whose creators submitted a profile (likely promoted tokens); not a random draw of launches. Pump.fun's own list returned 404.
  - Window is about two hours (02:13 to 04:23 UTC, 2026-12-04).
  - The traced subset excludes the 3 busiest mints (over 40,000 signatures) and 6 RPC-error tokens (probably rate limits), so it leans toward low-activity tokens.
  - No outcome labels (rug, graduation, survival), so the sample cannot say whether any pattern predicts anything.
  - Heuristic limits (stated by the Researcher): first SOL-increasing transaction within the first 15 signatures, sender = largest SOL decrease; a relayer or fee payer can fool it.
  - n = 6 supports a description, not a prevalence estimate.
- **Rerun:** a fresh rerun is feasible with the stored scripts (sol_trace.py, sample_trace2.py), but DexScreener's "latest" list changes, so it would draw a different 15 and cannot reproduce the original. I did not rerun the sample trace; I re-verified recorded outputs instead.

## ETH exchange-netflow audit

| Question | Finding |
|---|---|
| Measured predictive evidence? | Yes, one preprint (Chi, Chu & Hao, Dec 2017 to Jan 2023, 1-6 h bars). Regression of next-interval ETH return on net inflow. Single-variable t-statistics for ETH: -5.81 (1 h), -1.99 (2 h), -1.84 (3 h), -2.49 (4 h), -3.75 (6 h). Adjusted R-squared 0.000 to 0.003. Only the 1 h and 6 h cells exceed |t| = 3. |
| Fees and slippage? | None in the regressions. The only "trading" illustrations are option-selling outcomes on five extreme events and win-rate tables; no spot strategy with costs. |
| Holdout? | The introduction says in-sample and out-of-sample tests were run; I found no out-of-sample table in the text I read. Not shown. |
| 100+ trades and t > 3 on a tradable rule? | No tradable rule is tested. |
| Do the free daily data reproduce it? | Not in my exploratory check (not a test of record; one threshold, no tuning, Coin Metrics PriceUSD, not Coinbase/Kraken). Coin Metrics daily ETH net inflow z-score above 2 (365-day trailing, past data only): next-day mean return +2.00% (n = 58, train) and +0.84% (n = 38, last 30%) vs +0.29% and +0.02% on other days, naive t about 1.7 and 1.5; 7-day, last 30%: -1.17% (n = 37) vs +0.41%, naive t about -0.97 (overlapping returns, not adjusted). Signs are positive at 1 day, opposite to Chi's intraday result, and nothing reaches t > 3. Counts are below 100. |
| Exchange-wallet labelling reliable? | Unknown. Flows depend on vendor-curated address sets that change over time. Chi lists exchanges as its source but I did not find which provider. Batch 02's Park et al. shows CEX address classification is workable but imperfect (macro PR-AUC 0.6611 to 0.9594). No accuracy test of Coin Metrics labels exists in the batch. Coin Metrics data are marked "flash" (preliminary) for recent days, so revision risk is real. |
| Data available to the Owner? | Daily BTC/ETH flows: yes, free (Coin Metrics community API, confirmed live). Hourly: no ("not available with supplied credentials", confirmed). The paper's horizon (1-6 h) cannot be tested or acted on with free data. The Owner buys manually and weekly, so intraday timing is not usable. |
| Verdict | **SHRINK**: pre-registered daily backtest only (Coinbase/Kraken closes, 10 bp fees plus slippage, 70/30 holdout, block-bootstrap, random-day baseline). Not a DCA skip/halve rule until it passes. |

## Errors and omissions found

1. Trace 3 counts: 6 traced, 6 errors, 3 skips per the JSON; the file and index say 7 traced, 5 failed, and "3 of 7". Correct ratio is 3 of 6.
2. "Each hop wallet holding exactly 5 or 15 signatures" overstates; true for hops 2 and 3 only.
3. Marino et al.: the index headline says "'clean dev = buy' is contradicted". The conclusion supports the Researcher's quote, but the body reports a suggestive positive for top-10 successful creators with small counts. The paper tests prolific/graduated creators with a graduation outcome, not funder cleanliness or profit. Correct label: "not supported; mixed".
4. The index says wallet-to-person matches (Witkoff, Van Dyke, Jin) "are quoted claims or allegations" and "this batch adds no person-level attribution". "Jin" appears in no file. The fresh-wallet file does name Van Dyke next to wallet 0x31a56e as "consistent" and repeats the third-party naming of Witkoff (from the Lookonchain headline). That is implicit person-level attribution without legal review, even though hedged.
5. The file's inference that the CEX amount-match "pointed at the wrong person" depends on the unconfirmed wallet-to-defendant match. It is stated conditionally, but it indirectly suggests a named person was wrongly linked; no source states that.
6. Index says ETH netflow evidence is "moderate". The paper's adjusted R-squared is at most 0.003, three of five single-variable horizons have |t| below 3, no costs, and no out-of-sample table found. I rate it weak.
7. Hoang & Baur "(daily)" is unsupported by the abstract; the abstract's reverse-causality statement is missing from the file. Chi's and Hoang & Baur's BTC results conflict; the file says only "BTC mixed".
8. Index describes the false bridge link as "Hyperliquid 0xb317". The false merge is at hop 3 (0x574baf), shared by both short wallets; 0xb317 is the BTC-short wallet. The false-merge reading itself is an inference.
9. LIBRA creator full address does not exist on-chain. The file correctly marks it unverified.
10. Coin Metrics flows carry "flash" status for recent days; the file does not mention revision risk.

## Overlap with the backup-pulse files (not reviewed twice)

Judge these in the backup-pulse verdict; this verdict stays consistent with it by treating them as veto/context only.
- **Coordinated pump groups (6a/6b)** duplicates backup-pulse-rush-orders-coordinated-pumps: shared sources Xu & Livshits (1811.10109), La Morgia et al. (2105.00733), Clough & Edwards (2309.06608), Moura et al. (2609.01176). Unique to the whale file: Karbalaii, Ardia & Bluteau, Cernera honeypot, PumpSense.
- **How whales execute buys (4)** overlaps backup-pulse-whale-execution-footprints (metaorders, Hyperliquid TWAP mechanics, wallet-identity flow). Different sources in the whale file: Barone & Lillo, Bai.
- The whale file also depends on batch 02 results (Gafarov 2610.39458, Jia & Sun, Zhai). I reviewed those there.
- Template-marketing posts ("Grok desk") overlap my batch-2 item 8.

## Agreement or conflict with my batch-2 verdict

- **Consistent:** ROTTEN as a veto only (batch-2 items 1, 3, 4); copy and convergence following rejected (item 5); labeled/clean wallets are not safe entries (item 6); X profit posts rejected (item 8); service-address exclusion and CEX dead ends confirmed with real traces (items 1, 2).
- **Strengthens batch 2:** the worked traces show a 3-hop walk reaching a recognisable graveyard-style origin in at most 1 of 6 traced cases, and a live false merge through a bridge/system address. This reinforces "funding tracing cannot serve as a pass gate".
- **New and not in batch 2:** an on-venue branch (BTC/ETH exchange flows). I do not accept it yet; it is a backtest candidate only. Batch 2 had no Binance.US-applicable item.
- **No conflict found.** The one place I go beyond the Researcher is correcting the "contradicted" and "moderate" labels downward in strength, not upward in permission.

## Conditions before anything moves to paper

1. The Owner confirms in his own words whether DEX/Solana memecoins are in scope. Until then Solana items stay research-only.
2. **ETH/BTC netflow:** pre-registered daily backtest on Coinbase/Kraken prices with costs, a 70/30 holdout, block-bootstrap p-values and a random-day baseline; a concrete rule with a stop, R:R of at least 1.5, 0.5% risk per trade, 1x maximum exposure, 2% daily loss stop and at most 5 open positions; 100+ trades and t above 3 net of costs on the holdout; and a documented accuracy check of the exchange-address labels used. Flow data revision (flash vs final) must be handled.
3. **Throwaway-chain/funded-just-before-create veto:** scale the trace with Helius Free RPC, join to rug or collapse labels, time-split with placebo, and report false vetoes; the sample must be unbiased by promotion status, and RPC-error tokens must be retried rather than dropped.
4. **CLEAN-leg test:** may run as research with time-consistent labels and costs; nothing buys on it. Pump-group veto on Coinbase/Kraken minute data: thresholds fixed on the training split only, "no catalyst" condition required.
5. **Legal and privacy:** no person-level names or wallet-to-person matches in stored files or outputs; remove or neutralize the named individuals in the fresh-wallet file before any wider circulation; legal review before any use of suspected-insider wallet data.
6. Pipeline order unchanged: backtest, 30 days paper, small size, the Owner's approval; the Owner places any buy manually on Binance.US.

# Re-review 2026-12-03

Reviewed the Backup Researcher's revision (change logs dated 2026-12-03) against this verdict. Other overseers' reviews were not read. Research files were not edited. Nothing here loosens a prior limit.

## Overall verdict: unchanged — SHRINK

Nothing is approved as a trading rule. Nothing moves to paper. A hit may block or shrink; a clean result is no information. Copy-following, the bloodline "buy" leg, the 3-wallet rule, joining pump groups, and fresh-wallet alerts stay REJECT. ETH/BTC exchange netflow stays context or a future backtest candidate only, never an entry, skip, size, DCA, or stop change.

## Hashes

Claimed index sha256 `bf437ba525ccfc43abe11ecfa8875a2bb38de98c06abc74a7bc9a97df7a82db7` matched when this re-review started. During the review the index and the traces file were rewritten (mtimes 2026-12-03 22:49 / footer 22:51 MST). The mid-review edits only tighten wording (stale "fixes pending" line removed; Trace 3 "3 of 6" labelled descriptive only). They do not loosen use.

Current hashes (sha256, after the 22:51 edits):

| File | sha256 |
|---|---|
| 2026-12-03-backup-batch-whale-deep.md | b85bb18fb4634387b38e0eceace68642e23bd4b0eb77d643e9c09559883272d1 |
| 2026-12-03-backup-whale-bloodline-sort-audit.md | 99576d53b334e79faf116c300d2475baadb616b1adf1d43b60baedb56b590d5b |
| 2026-12-03-backup-whale-worked-lineage-traces.md | c046cb91cc47926cbbf420303e4d7f41f84621d9e39e77f06d7f34a8fcb9ca17 |
| 2026-12-03-backup-whale-fresh-wallet-pre-event-funding.md | 75aa337cddf3399799ef4c573b2cb7422eb733874c284d8b4f0fd543b9103de3 |
| 2026-12-03-backup-whale-how-whales-execute-buys.md | 478dfb675a3619d70c67fc3c084ad11882fc840cddd7ee32d28737b70ed31cdd |
| 2026-12-03-backup-whale-exchange-flow-accumulation-tells.md | 713332e10124451c8dc5066d5114518ae197703f79eeffabbab864b1f039c4a6 |
| 2026-12-03-backup-whale-coordinated-pump-groups.md | d09f5fdcb8b86a824648a7c4379718232c45f565138b2c6cd655810df434c698 |
| prereg/2026-12-03-prereg-ethflow-reconcile.md | 2971f71f99cd6826511b4088ba56f1b8dc9b634305a61339981a1c4904cc8eeb |
| prereg/...-amendment-1.md | f8fd07c2c3c0b8c0c07190f08afd09aeaa4e59c7497aeac46d198ed37bfebf8e |

The two prereg hashes match the claimed values. The amendment has no companion frozen `.sha256` file and is writable; the main prereg is read-only and has a `.sha256` dated 22:28:53 MST.

## Earlier errors: all ten are fixed

1. Trace 3 counts are now 6 traced / 6 errors / 3 skipped, 3 of 6 (not 7 / 5 / 3 of 7).
2. "Exactly 5 or 15 signatures" is limited to hops 2–3; creator signature counts (21, 929, 152) are stated, and run-time growth is noted.
3. Marino et al. is "not supported (mixed)", with both results, Table II counts, the limited-support caution, and the outcome = graduation, not profit or funder-clean.
4. "Jin" is gone from the body (mentioned only as having been removed).
5. The DOJ paragraph, its quotes, and the "pointed at the wrong person" reading are removed from the fresh-wallet file. No person names remain in the body of any file. Attribution stays wallet-level.
6. ETH netflow is "weak / context", not "moderate".
7. Hoang & Baur is cited from the primary abstract (JBF 144, 106622), with reverse causality, and the unsupported "(daily)" qualifier is withdrawn.
8. The false merge is placed at hop 3 (0x574baf), not at 0xb317.
9. The non-existent LIBRA full address is removed.
10. Coin Metrics "flash" status, bulk restatement, and 2026 supply-consistency breaks are stated.

Other tightening that matches this verdict: CLEAN labels dropped; 0xb317 fills marked claimed, not reproduced; Karbalaii labelled algorithm-flagged; Xu & Livshits 60% restored as a 9-coin simulated backtest; TWAP-follow paper test removed; hop-chain definition uses pre-launch timestamps only and is labelled descriptive.

## Dispute: 0x574baf entry counts — conceded

The Researcher is right. I re-counted the saved pull `<workspace>/backup-whale-deep/hl_574baf.json` (2,000 ledger entries, all `spotTransfer`): **1,698 outgoing, 302 incoming**. My earlier wording ("thousands of outgoing transfers" next to "first 2,000 entries") was imprecise if read as "all 2,000 outgoing." I concede the 302 incoming. The service-address inference is unchanged: 21,000,000 UBTC in from 0xf036a5 on 2025-02-01, heavy outgoing flow, no official label. It remains an inference, not a labelled fact.

## Use compared with this verdict: not looser

- Bloodline: rug-linked funder = veto only; buy leg REJECT; 3-wallet / copy REJECT; profits REJECT.
- Traces: candidate veto and service-address list only; a trace cannot clear a flag.
- Fresh-wallet: REJECT for money; offline false-alarm log, wallet level only.
- Execution: context only; TWAP-follow and wallet copy REJECT.
- Exchange flow: "No entry, skip, size change, DCA timing change or stop change may depend on it." Dashboard context only. BTC netflow, outflow streaks, Glassnode score, and the CryptoQuant whale ratio stay REJECT as signals.
- Pump groups: phenomenon treated as real; veto/avoid only; joining REJECT. A manual Binance.US skip of a sharp no-catalyst move with promotional chatter is within the earlier veto, not an entry.

## Prereg assessment (ethflow reconcile, 2971f71f…; amendment 1, f8fd07c2…)

This prereg is a **reconciliation of two overseer sanity checks**, not a trading-rule prereg. It says so, and "No number from this check goes into any rule." That is the right scope.

- **Frozen before code, for Part A/B:** the main file is timestamped 2026-12-03 22:28:53 MST, read-only, with a `.sha256` from the same second. `reconcile_out.txt` is 22:29:51 MST. The recorded sequence is consistent with a freeze-then-run.
- **Holdout:** yes, last 30% of valid-z days by date (holdout starts 2023-10-27 in their run).
- **100+ events:** no. Signal-day counts are n=58 train and n=38 holdout (96 in total). Far below 100. This check cannot support a rule.
- **t > 3:** not met and not claimed. Their naive t for next-day (r1) is +1.73 train and +1.48 holdout (all-days +2.09).
- **Costs:** none, by design, because this is not a trading test. It therefore cannot stand in for the trading backtest.
- **Placebo:** comparison to non-signal days, not a shuffled-label placebo. Fine for a reconcile; not enough for a trading prereg.
- **Multiple testing:** nine cells (r0/r1/r7 × all/train/holdout), unadjusted. Acceptable for reproduction, not for discovery.
- **Headline numbers:** their train r1 +2.00% (n=58) and holdout r1 +0.84% (n=38) match the figures in this verdict. Other-day counts differ slightly from my earlier exploratory run (their train other n=2,588 vs my 2,581; holdout start 2023-10-27 vs my 2023-10-29). The signal means match.

**Amendment 1 was not hashed before the holdout was seen.** The amendment file is dated 22:29:38 MST and says "after Part A/B ran and before this check." Part A includes the holdout. The amendment only adds a Coinbase vs Coin Metrics close/open alignment check and does not change thresholds or Part A definitions. That is a documentation step, not a new trading test, but it was written after the holdout numbers were known. I did not re-fetch the Coinbase candles in this pass, so the amendment's 2025-10-10 open/close figures are unverified here.

A future **trading** backtest, if one is ever run, still has to meet the conditions in this verdict, including costs at or above the binding floor of **0.70% CEX round-trip** (max of the 0.14% BTC/ETH floor and 0.70% CEX RT). The exchange-flow file's sketched test uses "at least 10 bp per side" (0.20% RT), which is below that floor and is not accepted.

## Remaining or new issues (none of these change the SHRINK verdict)

1. The Lookonchain feed URL in the fresh-wallet file still points at a page that names a person in its headline. The file does not repeat the name, but a reader who opens the link can rebuild a person-level link. Legal review is still not done. Prefer a source that does not name anyone, or quote only the amount-match mechanic without the URL, before any wider circulation.
2. The hop-chain / "throwaway" definition was written after seeing the six traces. The 3-of-6 (and 2-of-6 pre-launch) counts are descriptive only, which the 22:51 edit now states. They are not evidence of predictive value.
3. The service-address list is incomplete (the file says so). High-activity unlabelled wallets and inferred hop-service addresses are not confirmed services. Unknown accuracy, so the list cannot be a pass gate.
4. Chi et al. still have no located out-of-sample table and no named flow provider (unchanged unknown).
5. 0x574baf still has no official label (unchanged).
6. Index and traces hashes moved after the claimed `bf437ba5…` snapshot. Any later citation should use the current hashes above.
7. Future netflow test costs in the exchange-flow file are below the 0.70% CEX RT floor (see prereg assessment).

Prior conditions 1–6 still stand, with the cost-floor clarification in (2): any ETH/BTC netflow trading backtest must use at least 0.70% CEX round-trip costs, Coinbase/Kraken prices, a 70/30 holdout, 100+ trades, and t > 3 net of costs on the holdout. Point-in-time vintages are required because of the flash/restatement problem. The reconcile prereg does not satisfy those bars and is not used to set a rule.
