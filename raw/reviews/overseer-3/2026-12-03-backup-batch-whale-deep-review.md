# Overseer review: Backup Researcher whale deep dive

- Date: 2026-12-03 (written 22:2x MST, America/Denver)
- Reviewer: Crypto Overseer 3
- Batch: Backup Crypto Researcher, whale deep dive. Index `raw/research/2026-12-03-backup-batch-whale-deep.md` plus 6 files `2026-12-03-backup-whale-*.md`. Scripts and data in `<workspace>/backup-whale-deep/`.
- Versions reviewed: the files as edited at 22:15 MST (Marino wording softened, person names removed). Earlier drafts, as described in the brief, named individuals; I did not review those.
- Work files: `<workspace>/overseer3-backup-whale/`
- Independence: I read no other overseer's review before writing this one. Own calculations are labelled OWN CALC.
- Rules applied: 0.5% risk per trade, 1x max exposure, reward:risk >= 1.5, 2% daily loss stop, max 5 open positions, stop with every buy; backtest -> 30 days paper -> small size -> the Owner's own approval. REJECT = no real money, offline testing allowed. Cost rule: pass/fail cost = taker-taker fee + measured spread + slippage. DEX/Solana is in scope (agent-reported).

## Overall verdict: SHRINK

The batch is mostly careful. The worked traces and the Hyperliquid/Arbitrum facts reproduce. The writing is honest about dead ends. Nothing in it is a tradable signal. What survives is (a) a veto/avoid layer, (b) failure-mode knowledge for any lineage tool, and (c) context displays. Four things must change before the files are relied on:

1. The "7 traced creators" count does not reproduce (6 in the saved JSON and in two reruns).
2. The Maduro/Polymarket wallet paragraph still sits next to a DOJ release, so a reader can rebuild a person-level link the file says is unverified.
3. The ETH netflow file reads like a usable direction signal. The free data cannot support that (see the data checks in idea 5).
4. The "pump groups" file omits the context on the one big profit figure (Xu & Livshits).

## Summary table

| # | Idea | Verdict | One-line reason |
|---|------|---------|-----------------|
| 1 | Bloodline sort audit (CLEAN / UNKNOWN / ROTTEN) | SHRINK | ROTTEN as a veto only. CLEAN-as-buy and "3 smart wallets" are REJECT. |
| 2 | Worked lineage traces (3 failure modes) | SHRINK | Findings reproduce. Use as research and veto-feature evidence. Fix the count and the service-address list. |
| 3 | Fresh-wallet pre-event funding | REJECT (for money; offline forward log allowed) | Off-venue, no false-alarm rate, MNPI and person-attribution risk. |
| 4 | How whales execute buys | SHRINK | Context and data hygiene only. No follow signal. |
| 5 | ETH exchange netflow | SHRINK | Context display only. Never a buy/skip/DCA trigger. Offline PIT test needed first. |
| 6 | Coordinated pump groups | SHRINK | Veto/avoid only, plus honeypot sell-simulation for DEX. Joining or front-running is REJECT. |

## Source verification

| Source | Result |
|--------|--------|
| Marino et al., arXiv 2602.14860 (v1, 16 Feb 2026) | Exists. Title and topic as cited (Pump.fun graduation modelling). Details under idea 1. |
| Hoang & Baur (exchange reserves, BTC) | Primary checked this turn: abstract and working-paper chapter. Peer-reviewed in J. Banking & Finance 144 (2022). Backup cited it second-hand. Details under idea 5. |
| Chi et al., arXiv 2411.06327 (ETH/BTC exchange flows) | Exists. Intraday result as described. Details under idea 5. |
| CryptoQuant blog (ETH exchange flow study) | curl returned 403. WebFetch worked. Every figure the backup quotes matches. Details under idea 5. |
| Coin Metrics community API | Pulled again; identical to the backup's pull. Details under idea 5. |
| Bai 2611.02616, Barone & Lillo, Cernera 2610.10149 | Exist and say what the execution file uses. |
| Xu & Livshits, Hu et al., La Morgia, Moura, Nechepurenko, Clough, Ardia | Exist. Pump-group studies measure Telegram/rush-order pumps. See idea 6 for one omitted caveat. |
| Karbalaii (pump events) | Exists. Events are algorithm-flagged, not confirmed pumps. The file should say so. |
| Ding & Zhai 2611.05218 and Zhai 2608.04373 | Same dataset. Count as ONE source, not two. |
| Gafarov 2610.39458 ("Funding is mostly invisible") | Quote verified in the paper text. |
| pump.fun API | Returns 404 for the backup. Not retested. Sample bias follows (idea 2). |
| Hyperliquid info API | Works. Reproduced. |
| Arbitrum public RPC | Works. Reproduced. |
| Solana public RPC | Works but rate-limits (HTTP 429). This explains the trace errors (idea 2). |
| Solana explorer / Trace 1 funding | Reproduced from RPC (idea 2). |

Sources that failed for me: CryptoQuant blog via curl (403, resolved by WebFetch); a CryptoQuant page saved as `cq.html` is a 403 stub. Nothing else is blocked. No NEEDS_BROWSER item matters.

## Reproduction summary

| Claim | My result |
|-------|-----------|
| Trace 1: MELANIA sniper P5tb4 first funded 24.040819 SOL, 2025-01-16 15:43:31 UTC, from a FixedFloat-labelled address | Reproduced from Solana RPC. |
| Trace 2: Hyperliquid ledger facts for 0xb317 / 0x2ea18c / 0x4f9a37 / 0x757f88 / 0x574baf | All reproduced via info API ledger updates. |
| Trace 2: five Arbitrum transactions | All five reproduced. |
| Execution file: 0x2ea18c on 2025-10-10: 18,927 fills; 10,694 "Open Short" fills in 51 orders; 95,036.785 ETH; about $412.4M; 55.8% taker; first fill 03:49:47 UTC, last 20:01:26 UTC | Reproduced exactly (OWN CALC). My first pull gave 10,276 fills because my paging step dropped same-millisecond fills at page edges. That was my bug. Fixed paging with a tid de-dup matches the backup to the fill. Close-side: 8,230 "Close Short" fills in 10 orders. |
| 0xb317 fills | The API returns 0 fills for 9-12 Oct 2025 today (retention). The backup's saved fills for this wallet cannot be re-pulled; treat as claimed, not reproducible. |
| Trace 3: 15-token DexScreener sample, "3 of 7 traced creators" are throwaway chains | Does NOT reproduce as 7. Saved `sample_trace.json`: 6 traced / 6 error / 3 skipped. Fresh rerun on today's DexScreener list: 6 traced / 5 error / 4 skipped (one list entry changed). The same 6 mints trace in both runs with identical hop chains. Of those 6, 3 are throwaway chains, 2 stop at high-activity addresses, 1 is moderate. So "3 of 6" reproduces; "3 of 7" does not. |
| Trace 3 error cause | The 5-6 errors are HTTP 429 from the Solana public RPC (first page works, a later page is refused). Not a code bug. |
| Hop-count difference on one mint (93tu...) | Creator's first hop shows 95 signatures now vs 16 in the saved run. Signature counts are measured at run time, so they grow after launch. Any "<=15 signatures" rule must state its measurement date. |
| Coin Metrics daily ETH/BTC pulls | Identical to the backup's data. |

Sample bias confirmed and extended. The sample is DexScreener "latest token profiles": tokens whose teams paid for or filed a profile. That is a selected group, not all launches. In addition, the traced subset is selected by RPC rate limits: mints with long histories need many pages, hit 429 or the stop limit, and fall out. Inference (mine): the 6 traced mints are the low-activity end of the 15. So the throwaway share among traceable creators says nothing about all creators. The file's own caveat on bias is right but incomplete.

## 1. Bloodline sort audit (CLEAN / UNKNOWN / ROTTEN)

Verdict: SHRINK. ROTTEN = veto only. CLEAN-as-buy = REJECT. UNKNOWN plus "3 smart wallets" = REJECT.

Source checks
- The audit of the hype post's sort is accurate as far as I can reproduce: every leg that depends on funding-source tracing hits the same failure modes as idea 2.
- Marino et al. 2602.14860 (Pump.fun, 1 Sep to 1 Oct 2025; 655,770 tokens from 243,123 creators; 4,338 graduated, about 0.63%). The backup's quote is accurate. The index's earlier word "contradicted" overstated it; the current "not supported (mixed)" is right. What the paper says:
  - Prolific creators (defined by launch COUNT, outcome = graduation): "does not improve predictive performance relative to the baseline" and patterns "consistent with creator-specific incentives".
  - A separate "successful creators" test (creators picked on the first half of the month, tested on later tokens): for the top 10 the conditional graduation probability exceeds the paper's economic breakeven curve at advanced curve stages. The authors say statistical support is limited (few tokens) and the effect is suggestive.
  - Successful traders: "at most a modest uplift", and the paper warns that identifying such traders "can embed ex-post information". The paper's body also claims a time-consistent (ex-ante) construction. The backup quotes only the caution; the file should state both.
  - Graduation is not profit. Nothing in the paper measures net return to a buyer after costs.
  - "Prolific" is not "dirty", and "successful" is not "clean". The paper does not test a CLEAN class at all, so it cannot contradict one. Correct statement: no source shows CLEAN is a buy, and the one creator-skill result that goes the other way is thin.

Evidence class: measured (graduation frequencies), not net returns. The hype post's own numbers are simulated by its author.

Flaws
- CLEAN = "nothing found in 3 hops". Idea 2 shows that is often "chain ended at a service", so CLEAN is mostly UNKNOWN relabelled.
- Label circularity: ROTTEN is assigned from outcomes seen after the fact unless the list is frozen before the launch date.
- One month, one platform, graduation outcome.

Exact allowed use (SHRINK)
- ROTTEN deployer or funder wallets (rug history documented by a dated, public source) may be on an avoid list. A hit means skip. An absence of a hit means nothing.
- Every list entry needs the evidence link and the date it was added. Backtests may only use entries dated before each launch.
- No CLEAN label in any shared file. Use "no hit found" with the search depth stated.
- No buy trigger of any kind from this sort. Offline measurement of how often a vetoed coin later rugs is allowed.

## 2. Worked lineage traces

Verdict: SHRINK. Findings stand as failure-mode evidence. Use is limited to research and veto features.

Source checks (reproductions above)
- Trace 1 (MELANIA sniper P5tb4 -> FixedFloat): reproduced. Dead end at a no-KYC swap service is a true limit of on-chain tracing, not a tooling gap.
- Trace 2 (Hyperliquid 0xb317 and four others): the "false link through a bridge address" is real in the on-chain data I pulled. A shared bridge/deposit address links unrelated depositors if it is not on the service list. All facts reproduce.
- Trace 3 (15-token sample): 3 of 6, not 3 of 7 (see above).

Evidence class: measured, tiny n (6 traced).

Flaws
- Count error (7 vs 6) and error/skip counts (5/3 claimed; 6/3 saved; 5/4 fresh). The text must match the saved JSON.
- Sample bias (profile-filtered, plus rate-limit survivorship). Stated above.
- "Throwaway chain" is defined by signature counts taken at run time. Define it by activity at launch time (for example funded in the 10 minutes before use) and freeze it.
- The service-address list used by the script must include bridge, system-program and hop-service addresses. Trace 2 shows what happens when it does not.
- Nothing here estimates how often a throwaway chain predicts a bad outcome. It is a description, not a test.

Exact allowed use (SHRINK)
- Research and de-labelling: any lineage tool must stop at known services and bridges and print "unresolved", never "clean".
- Offline feature test: "creator funded through a hop wallet that was funded and used within a short window" as a veto flag, frozen definition, measured against later rug outcomes, with the sample drawn from all launches, not profiled ones.
- No real money. No buy trigger.

## 3. Fresh-wallet pre-event funding

Verdict: REJECT for money. Offline forward logging allowed.

Source checks
- Wallet-level facts in Case A are reproducible from public ledgers (Hyperliquid ledger, Arbitrum transactions). Reproduced.
- Case B (a prediction-market wallet and a DOJ release): the current file marks the wallet-to-person link UNVERIFIED and removed names. The match to the indictment is the Researcher's inference from timing, size and profit. I found nothing that confirms it.

Evidence class: anecdote / claimed. No sample, no false-alarm rate. Nothing counts the many fresh wallets that funded before an event and did nothing.

Flaws
- Selection on outcome: wallets are found because they were right.
- Execution is off-venue (Hyperliquid, Polymarket). The Owner buys on a regulated spot venue. There is nothing to execute.
- "Follow suspected insiders" invites material-non-public-information questions. This is a legal problem, not only a risk problem.

Exact allowed use
- Offline only: a forward-logged list of fresh wallets that funded within a stated window before scheduled public events, with later outcome recorded, no names, no inference of identity. Purpose: measure the false-alarm rate. No real money, no alert to the Owner as a trade cue.

Legal flags: see the Legal section. This is the highest-risk file in the batch.

## 4. How whales execute buys

Verdict: SHRINK. Context and data hygiene only.

Source checks
- Hyperliquid order/fill facts reproduce exactly (see table). The file's statement that 51 orders became 10,694 fills is the correct unit of analysis: count orders, not fills.
- Barone & Lillo, Bai 2611.02616, Cernera 2610.10149 exist and are used for what they say. Ding & Zhai and Zhai are the same dataset; count once.
- "taker 55.8%" reproduces. The file should say that is by fill count.

Evidence class: measured for one wallet-day (a case), cited literature for the rest.

Flaws
- One wallet, one day (10 Oct 2025, the day of a market-wide liquidation event). Not representative.
- No test that following a TWAP-style accumulation earns anything. Any markout in the cited papers is quoted before costs. Under the cost rule it has to clear taker-taker fee + measured spread + slippage; none of the sources shows that.
- Wallet-identity reads (this wallet is "whale X") are inference.

Exact allowed use
- Context in notes: how large buyers slice orders, why fill counts overstate order counts, why on-chain "buy" alerts lag.
- Offline paper log of detected same-size drip patterns on Coinbase/Kraken, if the pulse review allows it. No follow-the-whale entries. No real money.

## 5. ETH exchange netflow

Verdict: SHRINK. Context display only. Not a buy, skip or DCA trigger.

Evidence class
- Chi et al. 2411.06327: measured, intraday (1-6 h horizons), single preprint, no trading costs, flows of a data source whose vendor and label vintage the text does not give. The headline coefficient ("US$1 million of ETH net inflow predicts -1.70% in the next hour") has an unclear scale; I did not resolve whether it is a units artifact. The economic application rests on 5 extreme events.
- Hoang & Baur (BTC, daily, Jan 2016 to May 2021, CryptoQuant data): reserve changes relate negatively to contemporaneous and future returns. The authors also report that inflows are triggered by large negative shocks and volatility, so part of the link is reverse causality. BTC, not ETH. Daily, not intraday.
- CryptoQuant blog (ETH): figures match what the backup quotes. They are vendor-picked splits with small event counts (n in the teens to the thirties), no costs, no t-stats, and computed on the same restated data.
- Verdict on class: one intraday preprint, one daily BTC paper with a reverse-causality caveat, one vendor claim. Moderate is too high for a rule; it is context-grade.

Look-ahead and data revision (checked on the free Coin Metrics API, pulled 2026-12-03)
- All 4,355 BTC rows and 4,145 ETH rows carry status "flash" (not final).
- Share of rows whose last write was more than 30 days after the day they describe: BTC 94.0%, ETH 97.4% (OWN CALC from the status-time field). Earliest last-write: BTC 2026-04-01, ETH 2026-09-05. History was rewritten in bulk, which is what happens when exchange address labels are updated and applied backwards. A backtest on this series sees labels that did not exist on the day.
- Two pulls hours apart matched, so revisions are batchy, not continuous.
- Internal consistency (OWN CALC, net flow vs change in exchange supply): BTC 2025: net -270,849 vs supply -267,113 (consistent). BTC 2026-04-10 to 2026-12-03 (238 days): net -310,721 vs supply +154,990 (inconsistent). ETH 2025: net -4,125,562 vs supply -4,051,983 (consistent). ETH 2026-10-01 to 2026-12-03 (64 days): net -1,480 vs supply +95,424 (inconsistent). Do not use BTC after about April 2026 or ETH after about 1 Oct 2026 without a vendor explanation.
  - Correction, 2026-12-03 22:50 MST: those supply-change levels used end-of-window supply minus supply on the first day of the window. The comparison that matches the sum of net flows in the window is end minus the day before the start. Under that convention the 2026 levels are BTC +147,981 and ETH +155,842 (OWN CALC). The 2026 inconsistency conclusion is unchanged. See the Re-review.
- Coin Metrics documentation (secondary reading) says flow metrics apply currently known exchange addresses to history. A point-in-time variant is described by secondary sources. It is not in the free catalog extract I checked (BTC only; ETH not checked).

Sanity test on the free daily data (OWN CALC, sanity check only, not evidence; restated labels, Coin Metrics PriceUSD instead of Coinbase/Kraken prices, daily bars, no costs, one threshold taken from the backup)
- Signal: ETH net inflow z-score above 2 versus its trailing 365 days (causal). 96 days from 2016 to 2026.
- Same day (return of the signal day, not tradable): +1.54% vs +0.21% other days, Welch t = 2.09. High inflow days coincide with up days.
- Next day (enter the day after the signal): -0.19% vs +0.25%, t = -0.66. Seven days: +0.98% vs +1.81%, t = -0.60 (overlapping windows, so t is overstated).
- Holdout (last 30%, from 2023-10-29; 38 events): next day -0.07% vs +0.05%, t = -0.18; seven days -1.34% vs +0.41%, t = -1.37. Train (first 70%): next day t = -0.59; seven days t = 0.03.
- Reading: no daily-horizon effect after the signal day. This neither confirms nor refutes the intraday result in Chi et al. The sign at lag 0 is the opposite of the "inflow = bearish" story and is contemporaneous.
- Correction, 2026-12-03 22:50 MST: the "same-day" / "next-day" labels above are wrong. Coin Metrics PriceUSD on a dated row is a close-of-UTC-day price, so the +1.54% (t = 2.09) figure is the next-day close-to-close return, and the −0.19% figure is one further day out. The contemporaneous (same-day) return is −0.57% vs +0.26%, t = −0.89 (OWN CALC). The sentence "high inflow days coincide with up days" does not hold under the corrected labels. Verdict unchanged. See the Re-review.
- Event count: about 8 to 17 events per year at z > 2. Meeting the team's bar of t > 3 on 100+ events at that threshold needs about a decade of clean data; the data above are not clean.

Costs
- A context display costs nothing. Any rule that changes position size or timing must pass the cost rule (taker-taker fee + measured spread + slippage) on Coinbase/Kraken prices, and the intraday effect must be larger than that at the horizon traded. Chi et al. report none.

Direction signal or context?
- Context. Reasons: restated labels, reverse causality in the daily paper, no costs anywhere, intraday source with unclear data provenance, and the free series broke consistency in 2026.

Exact allowed use (SHRINK)
- Show the daily ETH net inflow z-score and the sign of the last 7 days in the dashboard. Print the data status ("flash"), the last-write date and the supply-consistency check beside it.
- No entry, skip, size change, DCA timing change or stop change may depend on it.
- Offline test allowed, only with point-in-time or vintage-stored data (store each daily pull yourself from today to build vintages), Coinbase/Kraken price series, a 70/30 split fixed before looking, the cost rule, and an event count that can reach the team's t-stat bar. Until then it stays context.
- A BTC "whale ratio" or other vendor index is REJECT as a signal.

## 6. Coordinated pump groups

Verdict: SHRINK. Veto/avoid only. Joining, front-running or timing around a group is REJECT.

Source checks
- Pump-group literature (Xu & Livshits; La Morgia; Hu et al.; Moura; Nechepurenko; Clough; Ardia) exists and measures Telegram or rush-order pumps. The phenomenon is well measured.
- Xu & Livshits' profit figure (about 60%) is quoted without its context: it comes from a 9-coin set with assumed profit. The file must carry that context (the pulse file already does).
- Karbalaii events are algorithm-flagged, not confirmed pumps.
- Honeypot "Bait-and-Trap" work supports a pre-buy sell test on DEX tokens.

Evidence class: measured for the phenomenon (group-call pumps exist and the average participant loses); not measured for detecting one on Coinbase/Kraken minute data.

Flaws
- Detection claims transfer from Telegram-listed small coins to the Owner's venue without a test.
- "Illegal" in the index is a legal conclusion. Say "likely unlawful market manipulation in many jurisdictions; counsel to confirm". The exclusion stands either way.

Exact allowed use (SHRINK)
- Manual rule: a coin that has moved sharply with no catalyst and with promotional chatter is skipped.
- For DEX/Solana paper trades only: a sell-simulation (honeypot check) before any buy is mandatory. Passing it is necessary, not a reason to buy.
- Offline: an automated spike flag on Coinbase/Kraken minute bars, tested against the coins' later behavior, no real money until it passes the pipeline.

## Comparison with my Batch 2 verdicts

Agreements
- Funding-source tracing: SHRINK in Batch 2, SHRINK here. The live traces strengthen it: unresolved must not be read as clean.
- Rug-deployer graveyard: SHRINK in Batch 2; ROTTEN veto SHRINK here. Same rule: veto only, frozen list, dated evidence.
- Bundle/cluster screen and labelled-wallet bait: SHRINK in Batch 2; nothing new here changes it.
- Smart-money copy-following: REJECT in Batch 2; "UNKNOWN + 3 smart wallets" REJECT here. Bai et al. add that convergence on the same wallets is a race.
- X/Grok hype posts: REJECT in Batch 2; the simulated numbers in the post audited here fall in the same class.
- Mixer/bridge hops: the FixedFloat dead end and the bridge false link confirm the Batch 2 limits.

Conflicts and adjustments
- The backup's headline that "clean dev = buy" is "contradicted" by Marino overstated the paper. It is mixed. I reach the same REJECT for a different reason: no source shows a net-of-cost return for a CLEAN class, and tracing cannot establish CLEAN anyway.
- Batch 2 treated the 3-hop trace as limited but usable. The live traces show 3 of 6 traceable creators use throwaway chains and many creators cannot be traced at all. That tightens my Batch 2 use limits: the trace can add a veto flag; it can never remove one.
- Batch 2 noted that most of this does not fit the Owner's venue. DEX/Solana is stated to be in scope, so I allow offline and paper work on it. Real money still needs the full pipeline.
- New idea here: ETH netflow. It had no Batch 2 verdict.

## Overlap and de-duplication

| This batch | Pulse file | Single verdict goes to |
|-----------|------------|------------------------|
| Idea 4, how whales execute buys (TWAP, order slicing, wallet identity) | `backup-pulse-whale-execution-footprints.md` | This review's idea 4. Pulse items on TWAP-follow defer to it: context, no follow signal. Pulse-specific tests on Coinbase/Kraken same-size drips stay with the pulse review. |
| Idea 6, pump groups | `backup-pulse-rush-orders-coordinated-pumps.md` | This review's idea 6 for veto-only use and for joining = REJECT. Rush-order thresholds and the "clockwork wash-bot" item stay with the pulse review. |
| Ding & Zhai 2611.05218 and Zhai 2608.04373 | both | One source. |
| Bai 2611.02616 | ideas 1 and 4 | Cite once, in idea 4. |

I did not re-read my earlier pulse review while writing this; where it disagrees with the above, the later and more specific verdict wins and the Researcher should flag the conflict.

## Legal flags

1. Wallet-to-person inference (idea 3, Case B). The file now says the link is unverified and has no names. But it places the wallet, its timing, size and profit next to a DOJ release, which lets a reader rebuild the person link. Recommend: remove the DOJ paragraph from the shared brain, or move the whole case to a restricted note, pending legal review. The wallet may remain only as a third-party-published timeline entry, labelled "unverified, third-party".
2. Earlier drafts named individuals (per the brief). Names were removed from the current files. I found no names in the current batch files. I could not scan the other overseers' review files. A `grep -l` hit list I ran earlier listed `reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md` among files matching name patterns. I did not open it. Whoever owns it should check it, and any other copy (transcripts, notes), for names.
3. Third-party attributions. The file refers to a social-media analyst's wallet identification, "not repeated here". Keep it that way. Do not repeat Bubblemaps/Lookonchain wallet-to-person claims for a token tied to a public figure (the LIBRA address in the batch is unverified).
4. MNPI. Any rule that follows suspected insiders ahead of an event raises a compliance question. REJECT for money. Offline logging must stay at wallet level.
5. Pump groups. Joining is excluded. "Illegal" should read "likely unlawful; counsel to confirm".
6. Pseudonymous X accounts cited in the hype-post audit: describe what a post claimed. Do not call an account a scammer.
7. General: store any inference as "inference", with its basis, date and the evidence that would confirm or kill it.

## What the Researcher must fix or provide

1. Correct the Trace 3 numbers to the saved JSON (6 traced, 6 error, 3 skipped) or re-run and save a new JSON. Say 3 of 6. Record that errors are Solana RPC 429 and that the traced set skews to low-activity mints.
2. Define "throwaway chain" at launch time, not by signature counts at run time. State the measurement date.
3. Publish the service-address list (CEX, bridges, system, hop services) the trace script uses.
4. Idea 1: rewrite the Marino paragraph with both the prolific-creator result and the successful-creator test (top 10 above breakeven, limited support), and the paper's ex-ante claim versus its ex-post caution. Drop any CLEAN label.
5. Idea 3: remove or restrict the DOJ paragraph; keep the case at wallet level with "unverified".
6. Idea 5: add the data-status finding ("flash", bulk restatement, last-write dates), the supply-consistency break in 2026 for BTC and ETH, and the reverse-causality caveat in Hoang & Baur. Change "moderate" to "context". Start saving daily pulls to build point-in-time vintages.
7. Idea 5: state that the intraday result was not tested on Coinbase/Kraken prices and that no costs were applied anywhere.
8. Idea 6: restore the Xu & Livshits context (9 coins, assumed profit). Mark the Karbalaii events as algorithm-flagged. Change "illegal" to "likely unlawful; counsel to confirm".
9. Idea 4: state that 0xb317 fills cannot be re-pulled today and that the one-day 0x2ea18c case is a single event day.
10. Tag the two Ding & Zhai / Zhai items as one dataset.


## Re-review, 2026-12-03 22:50 MST (America/Denver)

Reviewer: Crypto Overseer 3. I re-read the index and all six files as edited between 22:32 and 22:45 MST. I did not read other overseers' reviews. Overall verdict remains **SHRINK**. No idea's allowed use was loosened; several were tightened. Daily Coin Metrics vintage pulls have not started, as the Researcher states.

### Disputes

**1. Price convention (backup is right; my original labels were wrong).**

I re-checked Coin Metrics ETH PriceUSD and Coinbase Exchange ETH-USD daily candles (UTC, granularity 86,400 seconds, pulled 2026-12-03 22:4x MST):

| Date (UTC) | CM PriceUSD | Coinbase open | Coinbase close |
|---|---|---|---|
| 2025-10-09 | 4,368.91 | 4,526.93 | 4,370.90 |
| 2025-10-10 | 3,867.08 | 4,370.72 | 3,836.15 |
| 2025-10-11 | 3,749.89 | 3,836.89 | 3,750.60 |

The 2025-10-10 CM value (3,867.08) is near Coinbase's close that day (3,836.15) and far from the open (4,370.72). The residual is expected: Coin Metrics PriceUSD is a composite, not a Coinbase print. The dated row is a close-of-UTC-day price, even though the timestamp is midnight. Therefore P[t+1]/P[t] is the next-day close-to-close return.

Relabelled sanity results, same code and data as the original review (OWN CALC; restated labels; Coin Metrics PriceUSD; no costs; z > 2 vs trailing 365-day net inflow; 96 events; holdout from 2023-10-29):

| Horizon | All days | Holdout (30%) | Train (70%) |
|---|---|---|---|
| Contemporaneous, P[i]/P[i−1] (return on the flow day; not tradable) | −0.57% vs +0.26%, t = −0.89 | +1.14% vs +0.01%, t = 1.33 | −1.69% vs +0.37%, t = −1.43 |
| Next-day, P[i+1]/P[i] (my original "same-day +1.54%") | +1.54% vs +0.21%, t = 2.09 | +0.84% vs +0.02%, t = 1.48 | +2.00% vs +0.29%, t = 1.73 |
| One further day, P[i+2]/P[i+1] (my original "next-day −0.19%") | −0.19% vs +0.25%, t = −0.66 | −0.07% vs +0.05%, t = −0.18 | −0.27% vs +0.34%, t = −0.59 |
| 7-day from close t | +1.94% vs +1.78%, t = 0.10 | −1.17% vs +0.41%, t = −0.95 | +3.92% vs +2.36%, t = 0.65 |
| 7-day from close t+1 (my original 7-day) | +0.98% vs +1.81%, t = −0.60 | −1.34% vs +0.41%, t = −1.37 | +2.46% vs +2.39%, t = 0.03 |

The backup's prereg output matches these figures to 0.01 on the t-stats (they report contemporaneous all-days t = −0.88 and 7-day holdout t = −0.96). Corrected reading: there is no usable daily effect. The contemporaneous return is slightly negative and insignificant; the next-day return is positive, opposite the "inflow = bearish" story, and below the team's t > 3 bar. My original sentence that "high inflow days coincide with up days" was an artefact of the mislabel. Verdict and allowed use are unchanged (context display only).

**2. Supply-change levels (backup is right about the start-day convention).**

My original levels used Sply(end) − Sply(first day in the window). That drops the first day's supply change, so it does not match the sum of net flows over the same dates. The backup used Sply(end) − Sply(day before start), which is the right comparison. OWN CALC on the same Coin Metrics pull:

| Window | Net flow | My original (end − first day) | Correct comparison (end − day before start) |
|---|---|---|---|
| BTC 2025-01-01 to 2025-12-31 | −270,849 | −267,113 | −270,430 |
| BTC 2026-04-10 to 2026-12-03 | −310,721 | +154,990 | +147,981 |
| ETH 2025-01-01 to 2025-12-31 | −4,125,562 | −4,051,983 | −4,136,814 |
| ETH 2026-10-01 to 2026-12-03 | −1,480 | +95,424 | +155,842 |

The ETH 2026 gap of 60,418 is the 2026-10-01 supply change itself (Sply Oct 1 minus Sply Sep 30 = +60,417.5). I adopt the backup's convention. Under it, BTC 2025 is nearly consistent; ETH 2025 is close but not exact (−4,125,562 vs −4,136,814). Both 2026 windows remain inconsistent by a wide margin. Conclusion unchanged: do not use BTC after about April 2026 or ETH after about 1 Oct 2026 without a vendor explanation.

A related correction on 0xb317 fills: I wrote that the backup's saved fills "cannot be re-pulled". The saved files `fills_0xb317….json` and `fills_all_0xb317….json` are empty lists (2 bytes, `[]`, dated 21:54 MST). The fills were never obtained. The file's "claimed, not reproduced" label is the right one.

### Fix-by-fix check

| Requested fix | Result |
|---|---|
| Trace 3 counts match the JSON (6 traced, 6 errors, 3 skipped; 3 of 6 throwaway), with 429 and sample-bias notes | Done. Matches `sample_trace.json`. The bias note now includes rate-limit survivorship (traced 6 lean to low-activity mints). |
| "Throwaway chain" defined with pre-launch data only | Done. Frozen definition uses only blockTimes at or before the create tx: a hop chain is two upstream hops each first funded ≤10 s before the next wallet; a pre-launch hop chain also has the creator funded ≤60 min before create. Signature counts no longer define the class. On the saved JSON: DYkx, PL6C and 3t34 are hop chains (gaps 0–3 s); DYkx and 3t34 are also pre-launch (26 min and 12 min); PL6C is about 9 h 13 m 32 s before create; 93tu is not a hop chain. 3 of 6 and 2 of 6 both hold. |
| Address list published; scripts stopped only at 5,000 signatures | Done. The list is in the traces file (FixedFloat, Hyperliquid bridge, inferred UBTC system addresses, two high-activity Solana wallets, inferred hop-service tails, System Program). The file states the scripts used no list, only a run-time ≥5,000-signature stop. CEX hot wallets are still missing, and that is stated. |
| Marino both results; no CLEAN labels | Done. The bloodline file reports prolific-creator "does not improve" and the successful-creator top-10-above-breakeven result with limited support, Table II ranges, the ex-ante claim and the ex-post caution, and that the outcome is graduation, not profit. Search results are "no hit found at depth N". I found no CLEAN label used as a class. |
| DOJ paragraph removed; case kept wallet-level | Done in the Case B body: no DOJ or indictment text, no person-to-wallet assertion, labelled UNVERIFIED. Residual issues below. |
| ETH netflow context only, with restatement/consistency, Hoang & Baur reverse causality, costs, proposed Coinbase/Kraken test | Done. Strength is "weak / context". Allowed use is a dashboard line; no entry, skip, size, DCA or stop may depend on it. The offline test is specified and not run. Daily pulls are not started. |
| Xu & Livshits context restored | Done: 9-coin test sample, assumed profit, small retail size, 2018–19 conditions. |
| Karbalaii marked algorithm-flagged | Done. The earlier "confirmed P&D events" wording is gone. |
| 0xb317 fills marked claimed | Done, in the traces, execution and fresh-wallet files. |

Ding & Zhai / Zhai are no longer cited in this batch (the "tag as one dataset" item is therefore moot).

### Per-idea verdicts (unchanged)

| # | Idea | Verdict after re-review | Use loosened? |
|---|------|-------------------------|---------------|
| 1 | Bloodline sort audit | SHRINK (ROTTEN / bad-history = veto only; buy leg REJECT; 3-wallet leg REJECT) | No. |
| 2 | Worked lineage traces | SHRINK (research and candidate veto feature; unresolved is never clean; a trace can add a flag and cannot remove one). The hop-chain flag is an observation until the offline test is run. | No; slightly tighter. |
| 3 | Fresh-wallet pre-event funding | REJECT for money; offline forward log only, wallet level, no alert to the Owner. | No. Trading-oriented tests were removed. |
| 4 | How whales execute buys | SHRINK (context and data hygiene only; no follow signal; TWAP-follow and copy REJECT). | No. The TWAP-follow paper test was removed. |
| 5 | ETH exchange netflow | SHRINK (context display only; not a buy, skip or DCA trigger). Labels and supply levels corrected above; allowed use unchanged. | No. |
| 6 | Coordinated pump groups | SHRINK to veto/avoid only; joining, front-running or timing around a group = REJECT. "Phenomenon ACCEPT" in the file is an evidence-class label (pumps exist and are measured), not a trading-rule upgrade. | No. |

### Legal flags, re-checked

- Person-level names are gone from the six idea files. I did not find a wallet tied to a named person as fact.
- LIBRA: the full creator address is gone. What remains is a vendor claim (Bubblemaps) that 0xcEA funded "the $LIBRA creator wallet", labelled as a claim and not re-traced. No person is named. Do not restore the address or any person-level reading of that article.
- MNPI wording in the fresh-wallet file is adequate: following suspected insiders "raises a material-nonpublic-information question. Likely unlawful in many settings; counsel to confirm. REJECT for money."
- Pump-group wording is now "likely unlawful market manipulation in many jurisdictions; counsel to confirm." The exclusion stands.
- Residuals that still need a fix:
  1. The index amendment still names two people (the analyst-named WLFI identifier and "Jin") in a sentence about what was removed, and it still says "The remaining Overseer 1/2/3 fixes are pending," which is stale. Describe the deletion without identifiers and drop the pending line.
  2. Case B is still headed "Polymarket 'Maduro out' wallets" and cites URLs whose slugs assert an insider identity. The DOJ paragraph is gone, which was the required fix, but a reader can still follow those links to a person-level story. Prefer a wallet-or-market-id heading and non-identifying citations.
  3. The fresh-wallet change log still mentions "DOJ" and "indictment" as items that were removed. Harmless as a deletion note, but it can be shortened to "person-level and charging-document text removed."

### Remaining fixes for the Researcher

1. Strip personal identifiers from the index amendment and delete the stale "fixes are pending" sentence.
2. Rename Case B off the person-named market title and avoid URL slugs that assert an insider identity, or replace those citations.
3. Start storing daily Coin Metrics pulls (still not started) if the offline netflow test is going to be run.

---

## Note, 2026-12-03 23:43 MST (America/Denver) — Researcher's cross-check

Source: `<brain-root>/raw/research/2026-12-04-crosscheck-backup-deep-dives.md`. No verdict in this file is changed.

The Researcher's independent Coinbase re-run of the ETH net-inflow z>2 rule reports next-day return +1.63% (n=95) on the full sample and holdout +0.92% against the 1.40% 2x hurdle (also restated "flash" data). That is still under the hurdle and does not support a rule. It strengthens the existing **SHRINK** (context display only; never a buy, skip, or DCA trigger).

Cernera et al.: "organizers profited in 99.3%" is 2,611 of about 2,629 honeypot operations, not 99.3% of 3,677 events (honeypots are 2,629/3,677 = 71.5%). I had not used 99.3% of 3,677 as a count. The pump-group veto stands.

Hyperliquid `userFillsByTime` paging that steps `last_time + 1 ms` drops same-millisecond fills (10,276 vs 10,694). That method note was already in this review; Backup counts reproduce with correct paging. No verdict change.
