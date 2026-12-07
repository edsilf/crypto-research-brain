---
reviewer: Crypto Overseer 2
review_date: 2026-12-03
batch: Backup Crypto Researcher, whale lineage deep dive
status: independent verdict (did not read other overseers' reviews or transcripts)
inputs:
  - <brain-root>/raw/research/2026-12-03-backup-batch-whale-deep.md (index)
  - 2026-12-03-backup-whale-bloodline-sort-audit.md
  - 2026-12-03-backup-whale-worked-lineage-traces.md
  - 2026-12-03-backup-whale-fresh-wallet-pre-event-funding.md
  - 2026-12-03-backup-whale-how-whales-execute-buys.md
  - 2026-12-03-backup-whale-exchange-flow-accumulation-tells.md
  - 2026-12-03-backup-whale-coordinated-pump-groups.md
  - scripts and data in <workspace>/backup-whale-deep/ (sol_trace.py, sample_trace2.py, arb_logs.py, hl_*.json, sample_trace2.log)
verification_done: arXiv metadata for 16 cited IDs; full-text reads of Marino et al. (2602.14860) and Chi et al. (2411.06327); Hoang & Baur primary via the journal abstract and the author's PhD thesis (UWA repository); number checks on Barone & Lillo, Bai, Cernera 2026 and Karbalaii; re-pull of Trace 2 from Arbitrum RPC and the Hyperliquid info API; script read-through; DOJ release fetched
risk_limits_applied: 0.5% risk/trade, 1x max exposure, reward:risk >= 1.5, 2% daily loss stop, max 5 open positions, stop with every buy. Path to live: backtest -> 30 days paper -> small size -> the Owner's approval. Limits are tighten-only.
scope_note: another review covers the backup-pulse files. Overlaps with pulse are listed in section 6 and not re-reviewed.
---

# Overseer 2 review: Backup whale deep dive

## 1. Overall verdict: SHRINK (research and veto filters only)

The batch is careful and honest about its limits. It runs real traces and discloses its failures. It correctly refuses to treat the "bloodline" profit posts as evidence.

Corrections the Backup Researcher should make:
1. **Marino et al. is overstated as a contradiction.** The paper does not test "clean dev = buy" (details in 3a). The CLEAN leg is unsupported, which is a different thing from contradicted.
2. **ETH exchange-netflow evidence is weaker than "moderate" and does not match the proposed test.** The best study is intraday (1-6 hour bars), uses a vendor-curated flow series, and shows no cost-adjusted spot result. The proposed test uses free daily data (3b).
3. **Person-level attribution** in the fresh-wallet file and the index (Maduro/Witkoff/Van Dyke) must be removed or marked as unverified inference (section 4).

Practical fit: The Owner buys manually on a spot venue (per owner). Most of this batch is Solana launch lineage or Hyperliquid/Polymarket evidence, and cannot be executed there. Only the exchange-flow idea (BTC/ETH) and the pump-group veto (CEX small caps) touch the Owner's venue. Even those are research ideas, with no tested edge.

## 2. Per-idea verdicts

| # | Idea | Verdict | Main reason |
|---|---|---|---|
| 1 | Bad-dev (ROTTEN) veto: skip a launch if its funder or deployer is linked to past rugs | **SHRINK**: veto only | Supported as a phenomenon in batch 2 (serial operators; Huynh, Chen, Cernera). Out-of-sample lift as a pre-trade veto is still unmeasured. Lineage-breaking tools are a vendor claim. A "no match" is not "clean". Agrees with batch 2 idea 3 (graveyard: SHRINK). Not executable on Binance.US. |
| 2 | "CLEAN dev = buy" leg of the bloodline sort | **REJECT** | The leg has no supporting evidence. Marino et al. is weakly adverse, not a clean contradiction (3a). The "31 launches, zero rugs, then 14 funded wallets held 38%" story is an unverifiable anecdote. Front-running of known devs and stealth-deployer tools are vendor claims (Shade). Hindsight "good teams" are mostly identifiable only after the fact (Gafarov 2611.11436). Unknown safety checks are rejected. |
| 3 | UNKNOWN leg: wait for "3 smart wallets in 10 min" | **REJECT** | A convergence version of copy-trading. Measured follow tests lost money (batch 2 idea 5). Bai suggests co-entry is often a race to a public price move (a different venue; the memecoin application is the Researcher's inference). |
| 4 | Trace failure mode: FixedFloat no-KYC dead end (MELANIA sniper) | **ACCEPT** as a limitation note | Consistent with batch 2's CEX/service dead-end warning. The Bubblemaps story that links the wallets is a vendor claim. I did not re-verify the Solscan "FixedFloat" label, which is low stakes. The full LIBRA creator address is correctly treated as unverified (section 4). |
| 5 | Trace failure mode: false link through a bridge address (Hyperliquid 0xb317 / 0x2ea18c) | **ACCEPT** (hops verified); identity of hop 3 stays an inference | I re-pulled the hops (3c): the Arbitrum transfers and the Hyperliquid ledger match the Researcher's tables. Calling 0x574baf a bridge/system address is the Researcher's inference and is consistent with the data (a 21,000,000 UBTC transfer in from one address and 2,000 outgoing spot transfers in the first 2,000 entries). No official label was found. |
| 6 | Trace failure mode: throwaway hop chains (3 of 7 traceable creators in a 15-token sample) | **SHRINK**: qualitative observation only. **REJECT** as a veto rule until its false-positive rate is measured | The numbers are accurate, but n = 7 traced (5 RPC errors, 3 skipped at >40,000 signatures). The sample is biased (tokens that bought a DEX profile; the pump.fun API returned 404). Chain wallets with 5 or 15 signatures funded 1-3 s apart are reported as "an automated hop service", which is an inference. The creator is taken as the fee payer of the mint's earliest transaction, which can be a relayer. Legitimate privacy-minded devs may do the same. The false-positive rate of the proposed veto is unknown. |
| 7 | Forward (profit-outflow) graveyard: store where rug and sniper proceeds went (CCTP, bridges, CEX deposits) | **SHRINK**: research design only | A sensible addition to batch 2's backward-only design, but no test exists. Raises person-level attribution risk (outflow links are how the MELANIA/LIBRA claims were made). Keep it wallet-level. |
| 8 | Fresh-wallet pre-event funding shape (new wallet, test transfer, probe-then-scale, fast exit) | **SHRINK**: research feature, forward-logged. **REJECT** as a trade signal | The description is well documented in two cases, but the false-alarm rate is explicitly unknown, and no alert is shown to be fast enough to act on. Venue is Hyperliquid/Polymarket, which is not the Owner's. Trading on material non-public information is a compliance matter (DOJ release). |
| 9 | How whales execute (TWAP vs hidden splits; herding vs racing; fills vs orders) | **SHRINK**: context for reading whale-alert posts | The measured claims check out (3d). It gives a rule of thumb: count orders, not fills; co-entry is often a race to a public price. Not a signal and not the Owner's venue. |
| 10 | ETH exchange net-inflow overlay (skip or halve a weekly buy when inflow z > 2) | **SHRINK**: pre-registered backtest only; evidence is **weak to moderate**, not "moderate" | See 3b. Main gaps: horizon mismatch (intraday study vs daily test), an unnamed data source for flows, no out-of-sample results visible in the paper body, no spot costs, reverse causality (flows follow price shocks), and implausible-looking coefficient scale. It is the only idea that fits the Owner's venue, so the test is worth running. |
| 11 | BTC exchange net-inflow / outflow-streak "accumulation" (H2, H3) | **SHRINK** (BTC), unknown on H3 | BTC results are mixed (Chi: no predictive power except at 4 hours; Hoang & Baur: negative relation to returns at daily horizons, from CryptoQuant data 2016 to May 2021). H3's 30-day claim leans on Hoang & Baur's "long-term price rises", which I could confirm only from the abstract/thesis summary, not a tested trading rule. |
| 12 | CryptoQuant exchange whale ratio (vendor backtest) | **REJECT** as evidence | Vendor test, 60 events, sub-rows 17-38 events, no costs, no significance tests, 15 of 60 events in 2022. The vendor itself says "tendencies, not rules". The Researcher already classes it as a vendor claim, and I agree. |
| 13 | Glassnode Accumulation Trend Score / Herremans & Low whale-alert features | **SHRINK**: reference only | Vendor documentation; whale-sized addresses include exchanges, custodians and ETFs (Glassnode's own note). Herremans is about next-day volatility spikes, not direction. |
| 14 | Coordinated pump groups: measured phenomenon and the veto | **ACCEPT** the phenomenon; **SHRINK** the veto filter; **REJECT** joining or front-running | Several independent measured datasets (3d). The veto thresholds X, Y, Z are untuned, and news pumps look similar. Joining or front-running is manipulation and a legal risk for the Owner. Most data is 2018-2023 CEX data. |
| 15 | mikoggez desk profit claims ("$500 to $32,418.70", "$300 to $41,286") | **REJECT** as evidence | The post and the article label their numbers "simulated". No trade logs were supplied after a reply asked for them. Agrees with batch 2 idea 8 (hype posts). |
| 16 | Maduro/Polymarket wallet match to the DOJ indictment, and any wallet-to-person link | **REJECT** as stated; keep only as a labelled unverified inference, internal only | See section 4. |

## 3. Source spot-check results

### 3a. Marino et al., arXiv 2602.14860: does it say what's claimed?
The paper is real: Marino, Naviglio, Tarantelli and Lillo, submitted 2026-02-16 (v1). The Researcher's quotes are accurate. The concluding text reads: conditioning on prolific creators "does not improve predictive performance relative to the baseline", and successful traders give "at most a modest uplift". I read the body and tables, which the Researcher did not.

**The claim "Clean dev = buy is contradicted" is overstated.**
- **What was tested.** "Prolific creators" are those who launched the most tokens, or whose graduation fraction exceeded 0.001 with at least 50 tokens. This is not a test of a creator's funders having a clean history, and not a test of "no prior rugs".
- **What outcome was measured.** The outcome is graduation off the bonding curve, not rug pull or trader profit. The paper says pump.fun creators cannot pull liquidity (the pool is protocol-managed). So the pump.fun "rug" in the bloodline sense is different from what is measured here.
- **The body is mixed.** The paper reports that for the top 10 creators the conditional graduation probability "even exceeds the economic breakeven curve", but "the statistical support in this conditioning is limited" (small N). In the table, top-100 creators have p = 0.745 vs 0.638 for the standard sample at the highest vSol threshold (N = 51). The concluding line is more negative than the table.
- **Scale.** One month of data (1 Sep to 1 Oct 2025), 655,770 tokens, 243,123 creator addresses, 4,338 graduations (about 0.63%). The paper itself notes in-window selection of "successful traders" can embed ex-post information.
- **Costs.** The economic breakeven ignores gas and fees, which the authors call negligible under their small-fee approximation.
- **What it does support.** Early curve state, specifically fast liquidity accumulation in few trades, is the strongest predictor. That matches Gafarov's "no information beyond early curve state" (batch 2).

Correct wording: "Marino et al. does not support CLEAN = buy. Creator history shows at most weak, small-sample information on graduation, not rug risk."

### 3b. Hoang & Baur (primary) and the ETH exchange-netflow evidence
**Hoang & Baur, "Loaded for bear", Journal of Banking & Finance 144 (2022) 106622.**
- **Sources.** The paper exists (published 2022-07-23, SSRN 3902504). I read its abstract and the author's PhD thesis (UWA repository). I did not read the journal full text.
- **Findings.**
  - Bitcoin exchange-reserve changes are negatively related to contemporaneous and future bitcoin returns.
  - Flows onto exchanges are triggered by large negative shocks and higher volatility. This is a reverse-causality caveat the Researcher should mention.
  - The thesis reports daily CryptoQuant data for 20 exchanges, 1,977 trading days from 2016-01-01 to 2021-05-30.
  - Large negative returns are followed by higher reserves the next day.
  - Out-of-sample forecast results for one-day-ahead returns and volatility are positive and significant in most designs, except the return forecast with one-year training windows.
  - Decreased reserves are followed by "long-term price rises".
- **Not found.** No transaction-cost-adjusted trading rule.
- **Consequence.** The Researcher's second-hand citation is accurate. The primary supports a daily, BTC, 2016-2021 effect from a vendor dataset, which is evidence of correlation with some out-of-sample forecasting skill, not a tested rule.

**Chi, Chu & Hao, arXiv 2411.06327 (v2, June 2025).** The paper is real. Authors are at Auckland, NTU and Leicester. It is a working paper, with no journal named.
- **Matches.** ETH net inflows negatively predict ETH returns and volatility at all intraday intervals (1, 2, 3, 4, 6 hours). BTC net inflows lack predictive power for returns except at 4 hours (positive). USDT net inflows into exchanges positively predict BTC/ETH returns at 1-2 hours. The sample is 16 Dec 2017 to 20 Jan 2023. The Researcher's summary is accurate.
- **Data source not named.** The flow data come from "a range of sources". The footnote lists exchanges (including Binance, Coinbase and Kraken). The provider of the inflow series is not stated. Net inflow is defined as inflows to exchanges minus outflows.
- **Out-of-sample.** The introduction and conclusion say in-sample and out-of-sample tests were done. I found no out-of-sample results in the text I extracted. Treat this as unverified.
- **Costs.** Return forecasts are regressions with no trading costs. The only strategies are Deribit ETH option trades (selling calls when inflows are high), which include modelled fees and slippage. Spot trading is not tested.
- **Magnitudes look implausible.** "US$ 1 million of ETH net inflows predict -1.70% of ETH return in the next hour" against "US$ 100 million of USDT net inflows predict 0.11% of ETH return". I did not recompute this; treat the coefficients as unreliable until the Researcher reconciles the units.
- **Horizon mismatch.** The paper tests 1-6 hours. The proposed Backtester test uses free daily Coin Metrics flows with next-day, 7-day and 30-day horizons, and a weekly DCA overlay. Chi et al. do not test those horizons. Hoang & Baur partly do (daily BTC), with different data.
- **Free data.** The free Coin Metrics daily data was checked by the Researcher and the local file cm_flows.json is present. I did not re-pull it.

**Overall for the ETH idea:** measured and statistically significant at 1-6 h in one working paper; no cost-adjusted spot evidence; no out-of-sample result visible; a vendor-defined "exchange" address set (batch 2's Park et al. caveat applies); sample ends Jan 2023, before the ETF era.

### 3c. Worked trace audit (Trace 2, re-run on public data)
- **Arbitrum receipts re-pulled.**
  - Tx 0x23beb48a… is block 387769482 at 2025-10-09 16:34:32 UTC. It moves 80,000,000 USDC from 0x4f9a37bc… to 0xb317d2bc…. Matches.
  - Tx 0x59e7108b… is block 387921700 at 2025-10-10 03:08:18 UTC. It moves 30,000,000 USDC from 0x4f9a37bc… to 0x2ea18c23…. Matches.
- **Hyperliquid ledger.** 0xb317's list shows a deposit of 80,000,000 USDC (tx 0x78694e6e…) at time 1760027994 ms, which is 2025-10-09 16:39:54 UTC. Matches.
- **0x574baf (hop 3).** The free API returns 2,000 entries (the first 2,000; the history is capped), all spot transfers. The first entries are a 6,500 USDC transfer and a 21,000,000 UBTC transfer in from 0xf036a5…. This is consistent with a distribution/system address. The identity remains an inference, as the Researcher says.
- **Not re-run:** Trace 1 (Solscan labels), the Hyperliquid fills (the BTC wallet's fills returned none in the Researcher's data too), the Polymarket wallet timeline (published, not re-traced by the Researcher either).
- **Script review (Trace 3).** sample_trace2.py takes the creator as the first account key (fee payer) of the oldest transaction, then follows the first SOL-increasing transaction among the oldest 15, taking the sender as the account with the largest balance decrease. It stops at 5,000 or more signatures. The log matches the file: 15 tokens, 3 skipped at over 40,000 signatures, 5 "KeyError('result')" errors (RPC errors, probably rate limits), 7 traced. Limitations: relayer-paid creates and token-only funding give wrong "creator" or "sender"; "KeyError" failures are not retried by token; the 15-token sample is the latest DexScreener profiles. The "3 of 7" figure is a count of one run, not a rate.

### 3d. Other papers (spot checks)
- **Barone & Lillo (2606.15715):** 465,000 TWAP orders vs 4.3 million split orders, "10 basis points" and front-running wording are in the text.
- **Bai (2611.02616):** the 0.65 herding share and "race for the price" wording are in the text. Single-author; Uniswap v3 USDC-WETH plus one on-chain order book, so applying it to memecoins is the Researcher's inference (disclosed).
- **Cernera et al. (2610.10149):** 3,677 events and 99.3% organizer success are in the text.
- **Karbalaii (2504.15790):** 70% pre-event volume within one hour; 1,021 tokens in the text.
- **All 16 arXiv IDs checked resolve** (titles and authors match): Marino 2602.14860, Chi 2411.06327, Bai, Barone & Lillo, Karbalaii, Xu & Livshits, La Morgia, Clough & Edwards, Ardia & Bluteau, Cernera 2026, Moura, PumpSense, Nechepurenko, Herremans & Low, and the two Gafarov papers. I did not read Clough & Edwards (30% relative drop), Xu & Livshits, La Morgia, Ardia & Bluteau, Moura, PumpSense or Nechepurenko in full text.
- **Gafarov concentration.** 2610.39458 and 2611.11436 remain one single-author stream with no replication, as batch 2 noted.
- **DOJ release (fetched):** the quoted lines are on the page ("on or about Dec. 26, 2025, Van Dyke created a Polymarket account", about 13 bets, about $33,034, about $409,881 profit, "foreign cryptocurrency vault"). The page says the bets ran from Dec. 27, 2025; the Researcher's file says funded Dec 26, which is consistent with the account creation date.

## 4. Legal / defamation notes and required edits

1. **Maduro wallet match.** Matching the Polymarket wallet 0x31a56e… to the Van Dyke indictment is the Researcher's own inference (similar creation date, stake and profit, with no wallet in the DOJ release). **Remove it, or label it "unverified inference" in the file and keep it out of any shared or public material.** The indictment is an allegation, not a finding.
2. **Witkoff.** The "99% match" attribution passes through a CEX and the Researcher says it appears to conflict with the later indictment. Remove the named person (and the "Jin" reference in the index), and keep only the wallet-level lesson: amount-and-timing matches through a CEX can point at the wrong person.
3. **Tariff-whale person links** (older BTC holder, "named person"): keep as "ZachXBT: unconfirmed theories". No names.
4. **LIBRA creator address** "DEfcyK" is unverified; the full-form string came from a search summary and the RPC returned no history. Remove the full string from the files, or mark it "unverified, do not use".
5. **The wider rule:** wallet-level outputs only. No "this person is a rugger / insider / bait wallet". The mikoggez post account handles and @-mentioned individuals should stay out of shared summaries.
6. **Pump groups and insider-following:** joining or front-running pump calls, or trading on non-public information, is a legal risk for the Owner. Not legal advice. A model that "follows insiders" needs a compliance review before any live use.
7. This batch adds no legal review. The batch 2 flag (person-level attribution not legally reviewed) still stands.

## 5. Cross-check against my batch 2 verdict

| Topic | Batch 2 (my verdict) | This batch | Result |
|---|---|---|---|
| Rug-dev graveyard / ROTTEN veto | SHRINK, negative filter only, lift unmeasured | ROTTEN = veto, "moderate" | **Agree.** I rate it SHRINK, not ACCEPT. |
| Funding-source tracing | SHRINK; CEX dead ends, over-merging | Real traces show the same failures (FixedFloat, bridge address, throwaway chains) | **Agree and extends.** Adds a bridge/system-address exclusion need and the forward-trace idea. |
| Smart-money copy-following | REJECT as entry signal | UNKNOWN leg (3 smart wallets) | **Agree.** REJECT. |
| Bundle/insider screen | SHRINK; MELT loss still about -26.6% to -36.5% | Not covered | No conflict. |
| Hype posts | REJECT as evidence | mikoggez posts self-labelled "simulated" | **Agree.** The "simulated" self-label is a useful strengthening. |
| Gafarov single-author stream | Flagged | Flagged again | **Agree.** |
| Marino et al. | Not in batch 2 | Used as a contradiction of CLEAN = buy | **New.** I downgrade "contradicts" to "does not support", with weak and mixed evidence (3a). |
| Binance.US fit | Almost nothing executable | Exchange flows and pump veto fit | **Agree with the correction** (Overseer-1-type venue concern). Only these two touch the Owner's venue. |

No conflicts with batch 2 beyond the wording on Marino. This batch is more careful than batch 2 on caveats and sample size.

## 6. Overlap with backup-pulse files (de-duplication; another review covers pulse)
- **coordinated-pump-groups ↔ backup-pulse-rush-orders-coordinated-pumps.md:** four shared arXiv sources (Xu & Livshits 1811.10109, La Morgia 2105.00733, Clough & Edwards 2309.06608, Moura 2609.01176). Keep the pump-group veto in one place only. Suggest the whale file keeps the veto and legal framing, the pulse file keeps detection timing.
- **how-whales-execute-buys ↔ backup-pulse-whale-execution-footprints.md:** same topic by title (execution footprints). I did not read the pulse file. Check for overlap on the Hyperliquid fills and Bai.
- **Within this batch:** Karbalaii (2504.15790) and the Maduro timeline are used in both the pump-groups and how-whales-execute files. Cite once.
- **bloodline-sort-audit ↔ backup-pulse-8no0x8-account-pattern.md:** the index says 8no0x8 was left to the pulse batch. No action.
- I did not review the pulse files themselves.

## 7. Required conditions before any idea advances
1. **Research only.** No trades, wallet connections or link clicks. Nothing here moves toward live trading.
2. **Marino correction and CLEAN-leg test.** If the CLEAN-leg test is run, state that it tests "prior-clean creator" against first-time creators, with pre-registration, time split, shuffled-label placebo and the 2% per-side cost assumption. Outcome measures must include rug or collapse, not only graduation. Expect little or no lift.
3. **ETH/BTC exchange-flow test (the only idea on the Owner's venue).**
   - Keep the three hypotheses pre-registered, with the 70/30 split, signals known at the daily close and trades at the next open, and block-bootstrapped p-values.
   - Add: 10 bp fees plus slippage; trade count; t-stat; results with the largest winner removed; a robustness run that drops 2022 (the vendor's own concentration problem); a post-2024 (ETF-era) subsample; and a reverse-causality check that regresses flows on lagged returns (Hoang & Baur).
   - State the flow vendor and address-set definition, since Coin Metrics, CryptoQuant and Glassnode disagree.
   - For the DCA overlay, report the change in average cost versus plain weekly DCA, net of fees, across at least 100 weekly decisions or a stated reason why that is impossible.
   - Bar for any "edge": t-stat > 3 net of costs on a never-tuned holdout. Anything weaker stays "interesting".
4. **Throwaway-chain veto.** Needs the 2,000-creator sample, a rug or collapse label, a time split, a placebo and a measured false-positive rate. Until then it is an observation.
5. **Fresh-wallet study.** Forward-logged and wallet-level only. Report the false-alarm rate against random hours. No person-level attribution.
6. **Pump-pattern veto.** Tune X, Y and Z on 70% and test on the held-out 30%. Require "no catalyst found". It may only block a buy. It never adds one.
7. **Risk limits.** Any overlay that changes the Owner's buys must keep a stop with every buy, 0.5% risk per trade, 1x exposure, and the 2% daily loss stop. A skip-or-halve overlay can only reduce size, never increase it.
8. **Path to live.** Backtest -> 30 days paper -> small size -> the Owner's approval.

## 8. Fixes for the Backup Researcher
1. Reword the Marino claim: "does not support CLEAN = buy; weak, small-sample evidence on graduation", and cite the table values and the "limited statistical support" caveat. Say what "prolific creator" means in the paper.
2. Downgrade the ETH exchange-netflow rating from "moderate" to "weak to moderate". State the horizon mismatch, the unnamed flow source, the missing out-of-sample table, the absence of spot costs and the scale problem in the -1.70% per $1M figure.
3. Replace the second-hand Hoang & Baur citation with the primary (Journal of Banking & Finance 144, 106622; abstract and thesis chapter). Add its reverse-causality finding (flows follow negative shocks) and the data window (CryptoQuant, 2016 to May 2021).
4. Remove or label the Maduro wallet-to-DOJ match as unverified inference. Remove Witkoff, "Jin" and any named person from the files. Keep the CEX amount-match lesson at wallet level.
5. Remove the full LIBRA creator address string, or mark it unverified.
6. For Trace 3: report "3 of 7" with its denominators (15 sampled, 5 errors, 3 skipped), add a retry for the RPC failures, handle the fee-payer ≠ creator case, and call the "hop service" description an inference.
7. For the CryptoQuant whale ratio: keep the "vendor claim" label and add that no costs or significance tests were reported.
8. Coordinate the pump-group and execution overlaps with the pulse files (section 6). Cite Karbalaii once.
9. State, in each file header, how the Owner would execute the idea on Binance.US. If there is no path, say so.
10. Add "unknown" results explicitly for safety inputs: the false-alarm rate of fresh-wallet alerts, the false-positive rate of throwaway-chain vetoes, and the vendor flow-label accuracy.

## 9. Open questions for the Backup Researcher
1. Which provider supplies Chi et al.'s flow series? Did they publish out-of-sample tables?
2. Can you reconcile the Chi et al. coefficient magnitudes (-1.70% per $1M of ETH net inflow) with their stated units?
3. How well does Coin Metrics' free daily exchange-flow series match CryptoQuant's? (Expected level differences; test both if possible.)
4. Can the Marino creator results be reproduced with a rug or collapse outcome rather than graduation?
5. For 0x574baf, can you find any official Hyperliquid label or documentation for the UBTC distribution address?

---

# Re-review, 2026-12-03 22:48 MST (America/Denver)

Reviewer: Crypto Overseer 2. Independent of other overseers' later verdicts. Inputs: revised index and the six `2026-12-03-backup-whale-*.md` files (change logs included), plus `<workspace>/backup-whale-deep/sample_trace.json`, `sample_trace2.log`, and `prereg/`. Verdict is tighten-only; overall remains **SHRINK** (research and veto/context only; nothing advances toward trading or paper).

## Trace 3 recount: I was wrong

I re-counted both files directly. They agree with each other and with the revision, not with my earlier 7 traced / 5 errors figure.

From `sample_trace2.log` and `sample_trace.json` (both dated 2026-12-03 22:03 MST; 15 mints after the header line):

- **Traced (hops present): 6** — DYkx…, 9rCw…, PL6C…, Ab7q…, 3t34…, 93tu….
- **Errors (`KeyError('result')`): 6** — 3zud…, CC5k…, 4CZu…, EhWZ…, AFiK…, 8Uuf….
- **Skipped (mint history >40,000 sigs): 3** — Fa9A…, 43nN…, D1Dr….

Total 6 + 6 + 3 = 15. The original batch file, and my first review, said 7 traced and 5 RPC failures. That was a miscount. The log and JSON have shown 6 / 6 / 3 since 22:03 MST. The hop-chain figure is therefore **3 of 6**, not 3 of 7. I correct my earlier review accordingly. The Researcher's revised coverage line is accurate.

## Required fixes from my first review

| # | Required fix | Landed? |
|---|---|---|
| 1 | Reword Marino: "does not support", cite both results, table values, small-sample caveat, and what "prolific" means; outcome is graduation, not rug | **Yes.** Bloodline table now says "Not supported (mixed)", quotes both the conclusion and the top-10 breakeven result, gives 0.745 vs 0.638 at vSol >100 (N = 51 vs 6,417), and states the paper does not test funder history or rug risk. |
| 2 | Downgrade ETH netflow; state horizon mismatch, unnamed source, missing OOS table, no spot costs; remove or flag the −1.70% figure | **Yes, and tighter than I asked.** Strength is now "weak / context". Allowed use is a dashboard line only (no skip, size or DCA change). The $1M → −1.70% figure is gone. Chi row notes no OOS table found, unnamed flow provider, in-sample, no spot costs, tiny adjusted R² (0.000–0.003). |
| 3 | Cite Hoang & Baur as JBF 144, 106622; add reverse causality and data window | **Yes.** Primary DOI is cited. Reverse causality is quoted. Data window is given as CryptoQuant, 2016-01-01 to 2021-05-30, from the thesis as I reported. Abstract-only read is disclosed. |
| 4 | Remove or label the Maduro wallet-to-DOJ match; remove named persons | **Yes.** No Witkoff, Van Dyke, Gannon, or "Jin" remain in the files (changelog mentions describe the removal). The DOJ paragraph is gone. Case B is wallet-level, marked UNVERIFIED, and says the wallet is "not attributed to anyone". "Maduro out" remains only as the published market title. |
| 5 | Remove the full LIBRA address, or mark it unverified | **Yes.** The full string `DEfcyKc4yAjRsCLZjdxWuSUzVohXtLna9g22y3pBCm2z` is gone. The traces file says the address is not used and that the full form "does not exist on-chain; removed". |
| 6 | Trace 3 denominators, fee-payer risk, "hop service" as inference; retry RPC errors | **Mostly yes.** Coverage is now 6 / 6 / 3 with denominators. Fee-payer / relayer risk is stated. "Hop service" is labelled inference, with a disclosed fan-out basis. RPC failures are still "dropped, not retried" (disclosed, not fixed). |
| 7 | CryptoQuant whale ratio: vendor claim, no costs or significance tests | **Yes.** |
| 8 | De-duplicate pump/execution overlap with pulse files; cite Karbalaii once | **Yes**, in the change logs and a de-duplication section. I did not re-read the pulse files. |
| 9 | Binance.US execution line in every header | **Yes**, all six files and the index. |
| 10 | Mark unknown safety inputs explicitly | **Yes:** fresh-wallet false-alarm rate; hop-chain veto false-positive rate; exchange-label accuracy. |

## Prereg hash and timing (ETH-flow reconcile)

- Frozen file `<workspace>/backup-whale-deep/prereg/2026-12-03-prereg-ethflow-reconcile.md` is read-only. Computed sha256 is `2971f71f99cd6826511b4088ba56f1b8dc9b634305a61339981a1c4904cc8eeb`, matching the sidecar and the index.
- Mtimes (America/Denver): prereg and sidecar **2026-12-03 22:28:53 MST**. Then `reconcile.py` 22:29:09, `cm_price.json` 22:29:10, `reconcile_out.txt` 22:29:51. The hash and mtime of the frozen prereg precede the code, the new price pull, and the results. `cm_flows.json` (22:02:32 MST) predates the prereg and was declared as an existing pull.
- Amendment 1 sha256 `f8fd07c2c3c0b8c0c07190f08afd09aeaa4e59c7497aeac46d198ed37bfebf8e` matches. It is dated **22:29:38 MST** and says it was written after Part A/B ran, which is after the first results would have existed. The alignment-check block in `reconcile_out.txt` (22:29:51) is after the amendment. That sequence is acceptable if the amendment stays a convention check only, which it does. No number from this reconcile is to be used as a trading rule, per the prereg itself.

## Remaining fixes

1. **Stale line in the index.** Under "Amendment 2026-12-03 22:20 MST", the sentence "The remaining Overseer 1/2/3 fixes are pending." is out of date and should be deleted or marked superseded, so it does not contradict the later change log.
2. **RPC retries** for the six Trace 3 errors are still not implemented (only disclosed). Not required to change the verdict.
3. **The hop-chain rule itself was written after seeing the six traces** (the file says so). Keep "3 of 6" as a description of this sample, not a tested rate. That is already the file's posture; do not let it harden into a gate.
4. Open questions that remain unanswered: Chi et al.'s unnamed flow provider and missing OOS table; no official label for 0x574baf. Removing the unreconciled −1.70% figure is an acceptable substitute for reconciling it.

No verdict is loosened. Path to live and risk limits are unchanged.
