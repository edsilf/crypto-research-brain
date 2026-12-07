---
reviewer: Crypto Overseer 2
date: 2026-12-03 (America/Denver, MST)
subject: Batch 07 broad free-source sweep (19 candidates, status draft)
input: <brain-root>/raw/research/2026-12-03-batch-07-broad-sweep.md + batch-07-sweep-data/
independence: written before reading any other overseer's verdict on this batch
meaning of ACCEPT here: OK to pre-register and backtest. Never trade. Tighten-only.
audit scripts and outputs: batch-07-audit-scripts/ (fetch.py, fng.py, prem.py, recon.py, recon-output.txt)
---

# Overall

Headline: 1 ACCEPT (item 17, a veto only), 7 SHRINK (1, 2, 3, 5, 8, 9, 19), 9 REJECT (4, 6, 7, 10, 11, 12, 13, 16, 18), 2 not testable on data (14, 15). No item moves toward trading.

I checked sources with WebFetch/curl, compared the Researcher's quoted numbers to the saved pages, and pulled the free data myself (Coinbase daily candles, Binance public BTCUSDT daily zips, alternative.me F&G, DefiLlama stablecoin chart) to count events. The counts and the recon numbers below are my own reconnaissance. They are not backtests, not pre-registered, have no costs, and carry no Holm correction. They are there to size feasibility and to catch rule-direction errors. Where I could not verify something I say "not found" or "not verified".

## Cost basis (applies to every item)

The sweep header and every Test line use "0.04% round trip" (taker fee only). That is a fee-only figure with no spread or slippage. The binding rule is `COST-RULE-2026-12-03-2220.md`: pass/fail = max(taker both legs + measured full spread + size-aware slippage, 0.70% RT), then the result must also pass at 2x. So the effective hurdle is 1.40% RT. The Advanced 0.14% (BTC/ETH) and 0.18% (SOL) RT numbers are sensitivity rows only. Every Test line must be rewritten to this rule. Any coin other than BTC/ETH/SOL needs a depth walk on Binance.US or counts as not executable. That affects items 3, 7, 10 (SOL variant), 13.

## Top 8

### 1. Stablecoin supply growth regime: SHRINK
- Sources. Saggu (arXiv 2501.05232, FRL 2022) is real: USDT mint/burn events 2014-2021, positive BTC response over 5-30 minute windows, fading after 60 minutes. It is a minutes-horizon event study, not a supply-regime test. Drpress (AJMSS 32611, published 2025-12-30, Jan 2020-Aug 2025 daily data) is about USDT/USDC peg deviations, not supply growth. Block Research Lab (2020-06-24, Ante, Fiedler, Strehle, 565 issuance events) is real, and the sweep omits its main finding: "issuance of stablecoins follows cryptocurrency market downturns", with the negative trend stopping the day before issuance. That says supply responds to price, which is the coincident-or-lagging risk the Researcher already flags, and it points the other way from the "new dollars arrive, then crypto rises" story. Kaiko/whale-alert, preprints.org and yellow.com were not fetched by me.
- Evidence class. "measured (indirect)" overstates it. Nothing read measures supply growth as a return predictor. This is claim/indirect, with the one event-study source saying causality runs from price to issuance.
- Mechanics. The rule is specified enough to code (7-day % change at 00:00 UTC, top tercile of trailing 365 days, exit below trailing median or at 14 days). Gaps:
  - DefiLlama gives no vintages. Back-filled coverage (assets and chains added later) means the series as known at time t differs from what is served today. This is lookahead I cannot size. Needed: add a 1 extra day lag, state it, and start snapshotting the endpoint daily now.
  - Whether the 00:00 UTC point is the start or end of day is not stated. Pre-register a conservative lag.
  - A rule that selects the top tercile of its own trailing window fires about 30% of days by construction.
- My reconnaissance (DefiLlama `stablecoincharts/all`, data from 2017-11-29, last point 2026-12-04, no gaps; Coinbase BTC-USD):
  - Rule as written, first entry 2018-12-05. State machine gives **114 entries** in 126 top-tercile episodes (2018:2, 2019:13, 2020:15, 2021:13, 2022:2, 2023:25, 2024:19, 2025:18, 2026:7).
  - Mean 14d-capped hold return per entry, lag 0: +2.19%, sd 9.9%, t 2.37, n 114 (pre-2024-06 n 81 mean 2.75%, post n 33 mean 0.82%, t 0.78). With 1 extra day lag: +2.64%, t 2.89.
  - **The unconditional 14-day BTC mean over the same period is +2.11%.** So essentially no excess over always-long; the t-stat against zero is drift. A test against zero would pass t about 2.4-2.9 and mean nothing.
- 100+ trades and t>3. The raw trade count is reachable (114) but not independent: entries sit in 126 regime episodes, share the same BTC path, and holds are up to 14 days. Effective n is nearer the number of distinct supply waves. The t>3 gate must be tested as excess over matched always-long and random-entry controls. On what I see, excess is about zero, so t>3 is not reachable. I did not run a block bootstrap.
- Costs. Holds are multi-day, so 1.40% RT is a hurdle against about 2% gross. It is the binding problem even before the null excess.
- Spot long-only feasible, yes (BTC). Stop with every buy needed.
- Required fixes: restate the claim as "price leads issuance" vs "issuance leads price" with a lead-lag test first (a null placebo is the real test); benchmark vs matched random entries, never vs zero; cost rule; lag/vintage note; correct the evidence class. OK to pre-register as a lead-lag + matched-control test only.

### 2. Coinbase premium regime: SHRINK (Variant A as a long filter; Variant B REJECT as written)
- Source: CryptoQuant explainer is real (data through 2026-11-22), and I read it. Number errors in the sweep:
  - The sweep says "positive on 51.9% of days" for 2020-01-01 to 2026-11-22. The page says 60.7% of days since 2020. 51.9% is the 2024 share. Fix.
  - 286/326 negative days in 2026 is the vendor's chart caption (14-day average bars); the text also says 12.3% positive days in 2026. Consistent.
  - 22-negative-days flip on 2026-01-05, 22.2% lower at 30 days: correct. -0.1889% on 2026-02-05, +7.1%/+29.7%: correct.
- **Rule direction error in Variant B.** The sweep calls "long when P below -2 sigma and BTC < 200d mean" "the case CryptoQuant cites". CryptoQuant's table says the opposite: below -2 sigma with price under the 200-day average, n=20, median 30-day -6.3%, 90-day -14.1%, win 42%, and "not a contrarian buy signal by itself". The cited Feb 5 rebound is the exception the vendor flags. The same table has an above +2 sigma row (n=15, median 30-day +9.5%) that the sweep ignores.
- My reconstruction from free data (Coinbase BTC-USD daily close / Binance BTCUSDT daily close, 2017-08-17 to 2026-10-31, 3,363 days; Binance monthly zips end at Oct 2026, so Nov needs daily zips): share positive days by year 2021 88.5%, 2024 51.9%, 2026 13.2% (vendor: 88.5, 51.9, 12.3). So the free proxy reproduces the vendor index well. Good.
  - Rule A (14-day mean > 0 and BTC > 200d mean): 39 entry episodes since 2019 (2019:5, 2020:7, 2021:9, 2023:4, 2024:7, 2025:7). **It fires 0 days in 2026.** Whole regime is "off" now.
  - Variant B events (z < -2 vs trailing 365d, price < 200d, 7-day dedupe): 24 events (2018:4, 2022:10, 2025:2, 2026:8). Mean 30-day forward return -8.3% (median -4.2%, win 46%) on daily readings; -12.6% on the 14-day-mean version. Long B loses. Unconditional 30d median is +1.6%.
  - Above +2 sigma (daily def, 7d dedupe): 16 events, 30d mean +12.5%, median +10.1%. Overlapping, clustered, no costs, no test.
- 100+ trades and t>3: **not reachable.** Rule A has 39 episodes in nine years. Event rows (above +2 sigma, below -2 sigma) have 15 and 29 events at the vendor and 16 and 24 in my rebuild. The vendor itself says every signal row has under 35 events. Holdout (30%) would have about 12 Rule A episodes and no activity in 2026.
- Lookahead and timing: premium uses same-day closes from two venues with different quote currencies (USD vs USDT); USDT depegs add noise. Daily candle close is 23:59:59 UTC; enter no earlier than the next close or open after the computed signal. Vendor index uses CryptoQuant's own price feeds; the free proxy is close but not identical. fees.md notes a $35 Binance.US-over-Coinbase gap in one snapshot, so trade on Binance.US, not Coinbase.
- Spot long-only OK for Rule A (BTC). It is a filter that can only reduce exposure, which is tighten-compatible.
- Required fixes: drop or invert Variant B (use as avoid/veto, which matches the vendor table); fix 51.9% figure; treat the above +2 sigma row as a descriptive event study (n 15-16) not a trade rule; state the expected trade count (39 episodes) in the prereg; Rule A benchmark = always-long and 200d-only filter (the premium condition must add something over the 200d filter alone).

### 3. Long-only cross-sectional momentum (weekly): SHRINK (low prior, expected to fail cost floor)
- Source: Arefev, SSRN 7404139, posted 2026-09-10, written 2026-09-03, 8 pages, independent, not peer reviewed. Verified from the saved page: 832 archived Binance USD-M perpetual symbols, J=1/K=1 gross spread +0.573%/week vs cost 0.40 pp/week, no net spread distinguishable from zero under three tests, J=2/K=2 flips sign with rebalancing phase. The sweep's quote is accurate. Not fetched by me: ACFR/AUT table and arXiv 2606.00060.
- What the paper tested is a long-short spread on perpetuals. The Researcher's rule is a different object: long-only top quintile (4 of 20 coins) on Coinbase USD pairs, traded on Binance.US. Binance.US availability of each of the 20 coins is not checked. Paper's evidence does not transfer; this is a replication on a new universe.
- Survivorship. "Coinbase USD pairs listed for at least 365 days" read from today's product list drops delisted coins. Needs a point-in-time universe (Binance public data lists all symbols incl. dead ones, but Binance.com is not Binance.US). The sweep says "needs explicit delisting handling" but gives no method. Top-20 by 30-day volume needs a volume history per coin.
- Costs. Only BTC/ETH/SOL have adopted defaults. The other 17 coins need depth walks on Binance.US, otherwise they are not executable. Under the 0.70% RT floor (1.40% at 2x), weekly rotation of even half the book costs about 0.35% per week at the floor. Gross long-short spread was 0.573%/week. Long-only excess over the equal-weight 20 is a fraction of that. Expect FAIL.
- 100+ trades and t>3. The sweep counts "weeks x quintile names" as 100+ position-weeks. Names in the same week are cross-correlated; the independent unit is the weekly portfolio excess return. Coinbase history of a 20-coin set listed 365+ days gives a few hundred weeks at most; I did not count. t>3 needs mean excess above 3 x sd / sqrt(weeks), and the paper's gross spread is already near cost.
- Risk limits: 4 concurrent coin positions plus stops (max 5 open) is fine; 0.5% risk per trade and a stop with each buy needs a stop width, which the rule lacks.
- Required fixes: restrict universe to Coinbase ∩ Binance.US tradable coins with a depth walk each; point-in-time listings; stops and sizing; cost rule; report the paper's 7 phases. OK to pre-register only as a cost-floor replication with a pre-stated expectation of fail.

### 4. Fear & Greed extreme-fear entries: REJECT as an entry rule (SHRINK to descriptive control only if the Backtester wants it)
- Sources. Code Meets Capital, Kraken Learn, and the r/CryptoCurrency DCA post are excerpt-only (the sweep says so); the Reddit post is anecdotal ("152% vs 124.81%", no period or fees) and the Kraken page calls its own examples cherry-picked. SSRN 4407405 timed out for me. arXiv 2602.07018 was fetched; see item 19: the Researcher read v2 and the current version v4 changes the conclusions.
- My count (alternative.me full history from 2018-02-01 to 2026-12-04, 3,225 daily values, 2 gaps): fresh entries (first day <=24 after 7 days >24) = **33**. Non-overlapping: 33 at 7d, 28 at 30d, 17 at 90d. By year 2018:7, 2019:7, 2020:1, 2021:5, 2022:4, 2024:2, 2025:4, 2026:3. 110 separate episodes of <=24 over 701 days. The 30% holdout contains roughly 9-10 entries.
- My recon on returns (Coinbase BTC-USD, entry at the close after the signal day): mean forward return after an entry vs the unconditional mean: 7d -3.1% (n 33, t -1.65) vs +0.8%; 30d -2.0% (n 27, t -0.58) vs +3.7%; 90d -5.3% (n 16, t -0.95) vs +13.8%. The direction is opposite to the claim at every horizon. None is significant, none has costs. It is not a pre-registered test.
- 100+ trades and t>3: **not reachable.** 33 is the ceiling for BTC. ETH/SOL entries fall on the same dates, so pooling does not add independent trades.
- Lookahead and revisions: index history is not versioned. The arXiv paper says components are not published and the formula is not reconstructible; surveys are paused. If the value dated d is published at 00:00 UTC on d, entry at "next 00:00 UTC" is a safe lag. The Backtester should confirm by snapshotting the endpoint daily. The index includes volatility, momentum and Google Trends inputs, so it overlaps items 5 and 11.
- Spot long-only OK; it is also a falling-knife entry (index is at 6 today, extreme fear for more than 20 days): a stop is mandatory and the 2% daily stop will fire.
- Required fixes: if kept, treat as a control for item 19 (cost-regime), not as an entry. Do not spend Holm budget on it.

### 5. Google Trends attention shock: SHRINK to descriptive permutation test only (no trading rule); data route must be proven first
- Sources. Nasir et al., Financial Innovation 2019 (White Rose page fetched): weekly data 2013-2017, searches lead positive returns and a volume surge, shocks persist at least a week. The sweep does not give that sample period; it predates the retail/ETF era and 2018+ evidence. Urquhart (ScienceDirect S016517651830065X) and the CoinDesk 2015 piece: not fetched (timeout / not tried). arXiv 2106.07104: not fetched. The Researcher's "reverse causality" description of Urquhart is from an excerpt only.
- Retrieval: the trends.google.com page returned nothing to Firecrawl; pytrends availability and rate limits are unverified. Unknown on the data route = not testable today. The Researcher's note that values are re-scaled per pull is correct, and a different pull of the same week gives different integers. Averaging pulls helps but does not fix revisions of the most recent weeks. A forward snapshot archive is the only clean lookahead control.
- Mechanics: weekly series, z-score of the WoW change over 52 weeks, long after z > +1.5. The week must be fully closed before the Monday entry, with a stated week boundary. The "weather" placebo is good.
- 100+ trades and t>3: **not reachable.** A 5-year window is about 260 weeks, about 208 after a 52-week z warm-up. If the z-scores were roughly normal, z > 1.5 fires about 6.7% of weeks, which is about 14 events (my arithmetic, assumption-based, not measured). Heavier tails give somewhat more but cluster in the same weeks. The 30% holdout is under 5 events. Longer histories need stitching overlapping windows, which adds noise.
- Costs: weekly BTC; 1.40% RT hurdle against one-week gains.
- Spot long-only OK.
- Required fixes: prove a retrieval route and archive it with timestamps; label as descriptive; state expected event count; do not pre-register a t>3 gate that cannot be met.

### 6. 15-minute reversal after taker flow: REJECT
- Source verified: arXiv 2608.21888v1, 2026-08-22, independent authors. Abstract numbers match (90% of 183 Binance pairs, 2.7% of 187 US stocks/ETFs, gross edge about 1.3 bp vs 5 bp RT, AUC gap +0.011 conservative). Caveats the sweep omits: the 183-pair universe was frozen on a post-sample volume ranking (survivor set), and within-class mean pairwise correlation is 0.54 (N_eff about 1.9). The paper also says the edge is too small to clear spot capture costs.
- Costs. Gross 1.3 bp (peak, for the strongest flow bins). Our binding floor is 70 bp RT (140 bp at 2x), adopted Advanced defaults are 14 bp RT for BTC/ETH. The gap is 10x or more. Even the maker-entry fantasy (0% maker + 2 bp taker exit) exceeds 1.3 bp before spread or adverse selection. The sweep's rule (below-median taker-buy share) is a weaker split than the paper's high-intensity bins, so its gross edge would be smaller than the peak.
- Manual feasibility: The Owner buys by hand on a spot venue (per owner); a 15-minute round trip with a stop on each trade is not manually executable, and 100s of trades per month break the 2% daily stop logic.
- The Researcher labels it a "known negative control" and expects negative. A control with a foregone result does not need Backtester time. Keep the paper as a citation for why high-frequency ideas are excluded.

### 7. US-exchange listing announcements: REJECT (safety checks unknown)
- Sources: Ante and Meyer, Decisions in Economics and Finance (Springer, 2021-03-17, fetched): 250 cross-listings of 135 ICO tokens, 22 exchanges, 6.51% abnormal on day, 9.97% over a 7-day window, up to 34% on one exchange; the abstract says lower prior volume and market cap raise the listing return, and that investors use high-liquidity phases to sell around the event. The ResearchGate 327-listing paper (5.7%/9.2%) and "Shockwaves in cryptocurrency markets" (ScienceDirect 2026) were not reachable by me (timeouts); treat as excerpt-only.
- The effect is in small, ICO-era tokens, largely on small exchanges, and it accrues before the event (the Researcher cites leakage). The rule enters at the first 1-minute close after the post and exits at 60 minutes and 24 hours. That is the post-announcement window, where the evidence says the sellers are. For a manual buyer on Binance.US the entry is after bots and after the first print.
- Rug/pump check: the rule has none. No liquidity screen, no concentration or holder-distribution check, no unlock calendar, no catalyst separation (the listing is the catalyst, and it is public to everyone). "Skip tokens without a Binance.US or Kraken market" is not a liquidity filter. Per standing rule, unknown on a safety check = REJECT.
- Cost: tokens beyond BTC/ETH/SOL need a depth walk; spread after the pop is wide (Researcher's own risk note: thin books). Event count since 2024: not measured; I found no list.
- Allowed follow-up (not a trade rule): if Lead Brain wants it, a descriptive event study that logs announcement timestamp, 1-minute mid, and Binance.US depth for each event, with a pre-registered liquidity screen, and no entries. Also Coinbase "roadmap" additions differ from "now trading" posts, so they need separate event types.

### 8. BTC options risk-reversal: SHRINK to forward logging only
- Source: Neo, SMU dissertation, InK page shows published 2026-05-01 (the sweep says 2026-05-07; I did not find that date). Abstract (checked via search synthesis, since InK blocks scripted fetches): Deribit daily data April 2021-Dec 2025, 1,723 observations, 25-delta 90-day RR significant at 1% in a 13-variable baseline with Newey-West errors, t 1.91 univariate to 3.73 full baseline, effect concentrated in day one, signal weakens post-Jan 2024 to 5% for RR, Chow F=1.76 p=0.040. All of those match the sweep. Not verified by me: the sweep's pre/post-2024 t-stats (3.18, 3.44, 2.22, 0.38) and R-squared values (4.58%, 2.80%); they are not in the abstract, and the saved page is truncated before them. The Researcher may have read the body; ask for page/table references. The conflicting ResearchGate paper and the SSRN 7619639 item are excerpt-only.
- It is an in-sample regression with controls and no trading rule or costs. The sweep's rule (RR above trailing 365-day median, long 24h) is the Researcher's design. The dissertation's sign convention is described in the sweep as unconfirmed.
- Data: no free history verified; forward collection only (Deribit snapshot daily). Pre-registration would need the sign and the snapshot time (00:00 UTC vs Deribit's own index timing).
- 100+ trades and t>3: forward collection gives 1 trade/day, so 100 daily trades takes 100+ days; with a post-2024 univariate-scale t of about 2 over about 700 days, a t>3 on 100 observations is not plausible. Conclusion: not testable for months and unlikely to pass.
- Costs: 24h holds against a 1.40% RT hurdle; a daily-move signal with one-day return of 1-3% average cannot realistically carry it.
- OK to do: read-only daily snapshot of Deribit public RR (cheap, no money), no strategy pre-registration until the dataset is at least 100 days and the sign is confirmed from the paper's tables.

## Items 9-19

| # | Candidate | Verdict | Reason |
|---|---|---|---|
| 9 | MSTR Monday announcements | SHRINK | Event study only, no entries. Bitcoin Magazine 2026-11-30 verified (1,195 BTC for $71.5M vs $227.1M STRC buyback; fifth straight week of more spent on preferred than bitcoin), which shows the announcement content has changed, so pre/post event types are not stationary. Use the 8-K EDGAR acceptance timestamp, not an assumed Monday 09:00 ET. The Gate "2026-12-04" date: at 23:00 MST it is already 2026-12-04 06:00 UTC (alternative.me shows a 04-12-2026 value now), so that is probably a timezone artifact, not a future date. Still unused. Event count not found. |
| 10 | ETH/BTC rotation | REJECT | Claim-only, promotional sources. My count with the sweep's rule on Coinbase ETH/BTC since 2016-05-22: 550 Sundays, 48 switches, 24 rotations into ETH (about 1-4 per year). Far below 100. |
| 11 | Rebound after liquidation-style days | REJECT as an entry | Claim, no return test, falling-knife entry, clustered triggers in a few crashes, "no stop-loss tuning" conflicts with a stop on every buy. The veto use is covered by batch 03 liquidation-bursts. |
| 12 | Hash ribbons | REJECT | Single-digit to low-tens events by the Researcher's own count, hype flags high, sources are promotional. Regime tag at most. |
| 13 | Solana DEX volume regime | REJECT | Claim-only (tweet, dashboards, Bitget marketing), no study, contemporaneous, graduation-rate figures conflict (0.26% vs 1.08%). Memecoin launchpad data adds no tradable Binance.US signal. |
| 14 | STH cost-basis regime | NOT TESTABLE (REJECT until data) | Vendor in-sample only, no sample period, no trading rule; the Studio login blocks the data. Unknown on data = not testable. |
| 15 | Santiment euphoria veto | NOT TESTABLE (REJECT until data) | Vendor commentary without hit rate; free-tier history unverified; Reddit not scrapable. |
| 16 | Hyperliquid whale positioning | REJECT | Claim from news snapshots; whale definition varies by outlet; no history; perp-only venue; batch 02 already rejected the copy-following idea. |
| 17 | Order-book depth veto | ACCEPT (veto only) | It can only block trades, so it tightens. Needs forward logging of the Binance.US book (the venue the Owner uses), not Coinbase, and a depth threshold fixed before the data is seen. Falsifier (slippage in vetoed vs unvetoed periods) is measurable. Reuse the Backtester's 72-hour spread logger and the Backup Researcher's pulse logger instead of a third one. Kaiko figures (depth at 10 bps $38M to $14M) are vendor stats, date not captured; no return claim needed. |
| 18 | Polymarket lead-lag | REJECT | No evidence at all, thresholds are placeholders, history and API unverified, the market likely references spot. |
| 19 | F&G spread multiplier | SHRINK | Source superseded: arXiv 2602.07018 v4 (retitled "Does Crypto Sentiment Extremity Widen Estimated Spreads? Evidence Depends on the Specification") reports an unconditional gap of 61.99 bp that falls to 24.79 bp after volatility-quintile demeaning, none of five quintile contrasts survives Holm, the HAC estimate is 11.81 bp (95% CI -2.31 to 25.93, p=.101), and it says the results do not establish a stable or causal liquidity premium. It also says an earlier manuscript had audit defects in a momentum paragraph and in the Cohen's d values. The sweep cites v2 numbers (d 0.21, placebo p<0.0001, Granger F=211, 85% DVOL concordance), which come from that earlier version. The outcome is a daily high-low spread estimate on BTC/USDT, not quoted spreads. Keep only as a stratification column in the Backtester's own spread log (F&G bucket x measured p90 spread). |

## Cross-cutting findings

1. **Multiple testing.** Items 1, 2, 4, 5, 10 and 13 all read the same BTC price history and share regime state. F&G includes Google Trends and volatility inputs, and the premium and stablecoin supply both track the same 2026 drawdown. One Holm family across everything the Backtester takes from this batch, not per item.
2. **Today's state.** F&G is 6 (extreme fear for more than 20 days), the premium has been below zero for 87.7% of 2026 (Rule A is off), and 7-day stablecoin supply growth has been negative at the ten-day sample points since about 2026-10-16 (-0.45% to -1.57%). Every regime rule here is "cash" at this moment. Nothing can be tested live out of sample before it moves.
3. **Dates.** Sources of record I confirmed: SSRN 7404139 (2026-09-10), arXiv 2608.21888v1 (2026-08-22), SMU (2026-05), CryptoQuant explainer (data through 2026-11-22), Bitcoin Magazine (2026-11-30), Drpress (2025-12-30). Sources with date not captured by the Researcher, and not found by me: Kaiko pieces, whale-alert/Kaiko, Code Meets Capital, Axel Adler, Santiment pages are noted as excerpts.
4. **Read depth.** The Researcher read 12 pages fully and the rest as excerpts and says so per entry. I treat excerpt-only entries as weaker, and nothing from an excerpt-only source is used in an ACCEPT.

## Required fixes for the Researcher

1. Replace every "0.04% RT" with the binding cost rule (max(all-in, 0.70% RT), plus 2x) and put the 0.14/0.18 numbers in a sensitivity row only. Ignore the fees.md line 467 as the cost-rule file says.
2. Item 2: correct 51.9% to 60.7% (51.9% is 2024); remove or invert Variant B (vendor table: below -2 sigma with price under the 200d average is -6.3% median 30d); add the above +2 sigma row as descriptive only; give the expected episode count (39 for Rule A in my rebuild, none in 2026).
3. Item 1: add the Block Research Lab finding that issuance follows downturns; reclassify as claim/indirect; require a lead-lag test and matched random-entry control instead of a test against zero; add a vintage/lookahead note for DefiLlama.
4. Item 4: add the event count (33 fresh entries, 17 non-overlapping at 90d) and change the evidence class; stop describing the F&G entry as a candidate trade rule.
5. Item 5: prove and archive a retrieval route before any pre-registration; state the expected event count; label descriptive.
6. Item 19 and item 4: cite arXiv 2602.07018 v4, not v2, and drop the v2 effect sizes.
7. Item 8: confirm the sign convention and give page/table references for the pre/post-2024 t-stats; fix the dissertation date (InK shows 2026-05-01).
8. Item 7: add rug/pump fields (depth walk, holder concentration, unlock calendar, listing type) per event, or leave it rejected.
9. Item 3: Binance.US availability check per coin, point-in-time universe method, stops and sizing, and the independent unit as weeks, not position-weeks.
10. Add a one-line safety field to every entry (Binance.US executable? long-only? stop width? event count?) so the next review can be checked mechanically.
11. For every entry whose source I could not fetch (SSRN 4407405, ResearchGate 335690724, ScienceDirect Urquhart and S1544612326009293), note that I could not open them; the Researcher may have the text.

## What I could not verify
- SMU dissertation body (InK blocks scripted fetches), so the pre/post-2024 t-stats are unverified.
- SSRN 4407405, ResearchGate 335690724, Urquhart (ScienceDirect), ScienceDirect S1544612326009293: fetch timed out.
- Item 4 Reddit/Substack, Kaiko, Santiment, Glassnode and Axel Adler pages: not re-fetched; I relied on the Researcher's saved Glassnode/CryptoQuant/alternative.me pages where cited.
- Hash-rate, EDGAR 8-K counts, pytrends, Deribit history: not checked, no numbers given.

Reconnaissance numbers come from batch-07-audit-scripts/recon-output.txt. They use my own readings of the Researcher's rules (documented in the scripts), and the Backtester's pre-registered versions may differ.
