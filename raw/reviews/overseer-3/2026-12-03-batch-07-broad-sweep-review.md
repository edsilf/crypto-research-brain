---
reviewer: Crypto Overseer 3
reviewed: 2026-12-03 23:10 MST (America/Denver, UTC-7); review started 22:59 MST
subject: <brain-root>/raw/research/2026-12-03-batch-07-broad-sweep.md (19 candidates, status draft; file mtime 22:59:37 MST, sha256 prefix 2958bbcc1b70)
work files: <workspace>/overseer3-batch7/ (fetch.py, item1.py, item2.py, item4.py, item5.py, extra.py, data/, src/)
did not read: raw/reviews/overseer-1, raw/reviews/overseer-2
authority: block or shrink only; nothing here loosens a team rule
---

# Overseer 3 review: batch 07 broad free-source sweep

## Overall verdict: SHRINK (batch) / no top-8 item is ACCEPTED

- Top 8: 1 SHRINK, 2 REJECT, 3 REJECT, 4 REJECT, 5 REJECT, 6 REJECT, 7 REJECT (observation log only), 8 SHRINK (context only, never an entry rule).
- Items 9-19: 17 ACCEPT (veto only, forward-logged), 9 SHRINK, 19 SHRINK, 10-16 and 18 REJECT; 14 and 15 REJECT until data exists.
- Nothing in the batch authorises real money. No item reaches the gate "100+ independent trades, t>3, chronological holdout" on free data, and the batch itself says so for most items. My own checks show why for 1, 2, 4 and 5 (section "Reachability").
- The sweep is honest about read depth and labels thresholds as proposals, which I credit. Its problems: (a) wrong or mismatched numbers and sources in items 2, 4, 7, 19; (b) entries still call 0.04% round trip the "primary" cost even though the override box at the top calls it a sensitivity row; (c) several rules have no stop, which breaks "stop with every buy"; (d) items 2 and 6 take their signal or test data from global Binance.

## How I checked

Scripts and pulled data are in `<workspace>/overseer3-batch7/`. Everything labelled "own calc" is mine, not the Researcher's, and is **descriptive, gross, close-to-close, in-sample on the full history, with overlapping holds treated naively**. It is not a backtest result and not a pass/fail. Free public sources used:
- Coinbase Exchange daily candles (BTC-USD from 2015-07-20, ETH-USD from 2016-05, SOL-USD from 2021-06; last partial UTC day dropped).
- alternative.me F&G, `limit=0` JSON (3,225 daily points 2018-02-01 to 2026-12-04; two gaps: 2018-04-14..16 and 2024-10-26).
- DefiLlama `https://stablecoins.llama.fi/stablecoincharts/all` (3,291 daily points 2017-11-29 to 2026-12-02, no gaps).
- Binance (global) BTCUSDT daily klines from data.binance.vision, used **only** to count signal frequency for item 2's replication, never as a tradable price.
- arXiv API/HTML for 2501.05232, 2602.07018 (v1, v2, abstract page with version history), 2606.00060, 2106.07104; the saved CryptoQuant, SSRN 7404139, arXiv 2608.21888, alternative.me and SMU dissertation pages in `batch-07-sweep-data/`; web search for the Ante listing paper and the FRL "Shockwaves" paper.

**Disclosure that matters for pre-registration:** for items 1, 2 and 4 I computed event counts and gross forward returns over the **full** history including the last 30%. Any 70/30 holdout for those exact specifications is therefore seen. The Backtester must treat a historical holdout for them as contaminated and rely on a forward window plus the 30-day paper period (details in the Backtester section).

## Cost framing for all items (binding rule, applied by me)

CEX pass/fail = max(taker+taker fees + measured spread + size-aware slippage, 0.70% round trip); DEX = max(measured all-in, 2% per side); result must also pass at 2x that cost (1.40% RT at the floor). Binance.US 0.04% RT, 0.14%/0.18% RT, Kraken Tier 1 rows are sensitivity only.

**Fix needed in the sweep:** the override box at line 16 is right, but the entries still read as the old framing: lines 14, 58, 68, 78, 88, 128, 138, 148, 158, 178, 188, 208, 228 say "0.04% RT" as the cost, and lines 58, 68, 78, 88, 158 add Kraken Tier 1 "stress" as if that were the strict case. Each entry's Test line should say "pass/fail = binding floor; 0.04% RT = sensitivity". Also the override is stamped "~23:02 MST" but the file was last written at 22:59:37 MST; restate it as the approximate write time (same fix you made on the fees file).

---

# Top 8 in detail

## 1. Stablecoin supply growth regime: SHRINK

**Sources and dates.**
- Saggu (arXiv 2501.05232, posted 2025-01-09): verified from the arXiv abstract. It covers USDT mint/burn events 2014-2021; Bitcoin responds positively over 5-30 minute windows and the response declines after 60 minutes. It says nothing about 7-day supply growth as a regime, so it does not support the rule (the sweep concedes this).
- Drpress AJMSS, Block Research Lab 2020-06-24 (date matches the URL), Kaiko/Whale Alert "$12B redemptions" (undated), preprints.org 202605.0497: all **excerpt-only**, not confirmed. The sweep's "measured" label should read "no direct measurement of the rule's own signal; excerpt-only support".

**Data and lookahead.**
- Own calc: the aggregate endpoint works and gives daily history from 2017-11-29. This closes the sweep's "path not verified, history not measured" gap.
- DefiLlama's total is a re-aggregation of whatever tokens are listed **today**. Tokens added later and chain back-fills change old values, and the series has 297 days with a daily move above 1% (own calc). I cannot see vintages, so revision risk is unknown. Unknown = REJECT for pass/fail unless the Backtester archives its own raw pulls going forward and treats history as unvintaged.
- Publication lag: the point stamped D 00:00 UTC may be a snapshot at either end of that day; the sweep's "S_t at 00:00 UTC, buy next 00:00 UTC" gives a one-day lag, which is the minimum acceptable. Require a second variant with a 2-day lag as a robustness check, not as a free parameter.
- Overfitting surface: tercile, 7-day window, 365-day window, median exit, 14-day cap, plus 4 supply variants x 3 assets = the Holm count. Too many knobs for a source base that never measured the rule.

**Rule falsifiable?** Mostly, but ambiguous at two points: whether a trade can re-enter immediately after the 14-day cap if S_t is still in the top tercile (I computed both: 116 vs 95 trades), and the exit tie-break when both the median and the cap trigger. No stop is specified.

**Own calc (BTC-USD Coinbase, rule exactly as written, no tuning, cap 14 days, no re-entry until the signal resets; gross, close to close, 2018-12-06 to 2026-10-06).**
- 95 trades (116 with immediate re-entry), average hold 8.4 days; grouped into 42 episodes (gap over 14 days between exit and next entry), 34 in the immediate re-entry version. By year: 2018: 2, 2019: 10, 2020: 12, 2021: 12, **2022: 2**, 2023: 23, 2024: 11, 2025: 17, 2026: 6.
- In-sample (68 trades, entries before 2024-07-10): mean +3.28%, median +1.28%, naive t 2.41. Holdout window (27 trades): mean +1.11%, median -0.20%, naive t 0.97.
- Random-entry control (5,000 draws, same hold lengths): random mean +1.30%; strategy full-sample mean +2.66%; p(random >= strategy) = 0.076.
- Net of the 0.70% floor the holdout mean is +0.41%; at the 2x hurdle (1.40%) it is -0.29%.
- Correlation of the 7-day stablecoin growth with BTC's next 7-day return is -0.065 (with prior 7-day return -0.088). So at least in this sample the supply signal is not a coincident price proxy, but it also shows no positive predictive link.

**Verdict reasoning.** Closest of the batch to testable on free data, so it is allowed one frozen, BTC-only specification as an exploratory regime filter. It does not clear gate on my numbers (t below 3 in-sample, holdout t 0.97, holdout fails the 2x hurdle). Variants (USDT-only, USDC-only, ETH, SOL) are blocked: more variants raise the Holm count with no source support. A future pass needs a forward window.

**Reachability:** see section below (formally ~95-116 trades, effectively ~34-42 regime episodes; t>3 not reached).

## 2. Coinbase premium regime filter: REJECT (entry rule); descriptive context only

**Sources.** CryptoQuant explainer (saved, read in full; data through 2026-11-22) is real and the numbers are mostly right. I replicated its headline stats from public prices (own calc, Coinbase BTC-USD vs Binance BTCUSDT close, 2020-01-01 to 2026-12-02): negative on 286 of 326 days in 2026 (same count), positive on 60.6% of days (vendor 60.7%), median +0.0131% (vendor +0.0133%), 81.4% of days within +/-0.1% (vendor 81.8%). So the vendor index is reproducible from public data. Quicktake and Bull Score article are excerpt-only.

**Errors in the entry (fix list):**
1. "2020-01-01 to 2026-11-22 ... positive on 51.9% of days" is wrong. The page says positive on 60.7% of days since 2020; **51.9% is the 2024 share** of positive days.
2. **Variant B is mis-described and contradicts the source.** The sweep calls "below -2 sigma and BTC under its 200-day mean" "the case CryptoQuant cites" as a contrarian long. The vendor table shows that setup is the **weakest** one: 20 events, 30-day median -6.3%, 90-day median -14.1%, 42% up after 30 days. The bullish example the vendor gives is the opposite filter (price above the 200-day average, 9 events, +4.7% 30-day median, "too few to lean on"). Variant B as written is a long on the vendor's worst record, and it has no exit rule.
3. The vendor says plainly "the daily sign carries no edge" (30-day median +1.6% after positive days vs +2.1% after negative vs +1.8% all days; every signal row has under 35 events). Variant A (14-day mean P>0 and BTC>200-day mean) rests on exactly the sign the source says does nothing. The sweep records the vendor-selected-dates flag but not this.
4. The vendor's edge in the two-sigma spikes thinned: 9 events 2020-23 median +18.5%, 6 events since 2024 median +0.5%.

**Data compliance.** The rule's signal is computed against Binance BTCUSDT (global Binance). The team rule is Coinbase/Kraken/Binance.US only. A global-Binance signal is not reproducible by the Owner on his venues and mixes USD vs USDT quoting (the vendor itself warns a USDT depeg shifts the index with no change in demand; March 2023 prints). A compliant version would be a Coinbase-vs-Kraken or Coinbase-vs-Binance.US BTC/USD gap, which is a different, unmeasured indicator.

**Lookahead.** Daily close-based with next-open entry is fine; vendor backtest also "runs from the day's close". The 200-day mean and trailing sigma are causal if computed rolling. No revision risk on exchange prices.

**Own calc, rule frequency (Coinbase vs Binance, 2019-01 to 2026-12-02, gross, descriptive).**
- Variant A: in-signal on 1,240 of 2,893 days; **39 flat-to-long entries in 8 years**; zero signal days in **2022** and in **2026 so far**; average spell ~32 days. 70/30 split at 2024-11-04: 8 entries in the holdout; currently flat (last 14-day mean premium -0.14%).
- Variant B (daily z below -2 vs trailing 365d, price below 200-day mean, 7-day de-clustered): 10 events since 2020; 7 of them in the last 30% of the sample (2025-11-17 to 2026-11-13).
- Is the premium adding anything over the 200-day filter alone? Above the 200-day mean, 30-day forward mean is +5.253% when the 14-day premium is positive (1,240 overlapping days) vs +5.248% when it is not (421 days); medians +1.55% vs +0.28%. Below the 200-day mean the forward mean is +4.25%. The premium adds essentially nothing to the trend filter in means.

**Verdict reasoning.** REJECT as an entry rule: claim-class, source contradicts the rule's sign, Variant B is mis-specified and has no exit, global-Binance dependency, 39 entries max, none in holdout-independent form. Allowed as a descriptive/context field logged next to other work, at lowest priority.

**Reachability:** 100 trades not reachable; see below.

## 3. Long-only cross-sectional momentum: REJECT

**Sources.** Arefev, SSRN 7404139 (saved, abstract read in full): posted 2026-09-10, written 2026-09-03, 8 pages, 0 references, 0 citations (page shows it), independent researcher; 832 archived Binance USD-M perpetual symbols; gross J=1/K=1 spread +0.573%/week vs 0.40 pp/week cost; J=2/K=2 net spread flips sign with rebalance phase. Every number in the sweep matches. Caveats the sweep partly notes: perpetuals long-short panel, not a spot long-only book. ACFR/AUT table is excerpt-only with no date. arXiv 2606.00060 is **not a cross-sectional momentum source**: it is hourly BTC-USDT ML forecasting (abstract: naive sign strategies fail at 10 bp costs); it should not be cited under item 3.

**Costs (the point in your brief).** The sweep's "replication-with-lower-costs" premise is based on 0.04% RT Binance.US fees only. That is wrong as a pass/fail cost. Under the binding floor a weekly rebalanced 4-coin top quintile pays at least 0.70% RT on whatever turnover occurs. My arithmetic (own reasoning, not a test): a long-only leg can capture at most roughly half of the long-short spread (+0.573%/week gross) if returns are symmetric, about +0.29%/week; a half-turnover rebalance at 0.70% costs 0.35%/week; full turnover 0.70%/week. The edge is below the floor before the 2x hurdle. Even the sweep's own 0.04% sensitivity row only works if turnover is high-frequency and fees-only costs are real, which the team rule forbids using for pass/fail.

**Other.** Survivorship: Coinbase's products list marks 98 of 497 USD-quote products as delisted (own check), and daily candles still return for many of them (EOS, ETC, BAT, MKR, UST) but not for all (LUNA, FTT returned 404). Delisting handling is therefore partly possible but not complete; the sweep says "explicit delisting handling" without showing it exists. No stop is specified for the holds. Holm over J, K and 7 phases is stated, good.

**Verdict.** REJECT. Not worth Backtester time under the binding floor; the arithmetic closes the question unless a cost measurement shows turnover far under what is assumed.

## 4. Fear & Greed extreme-fear entries: REJECT (entry rule); context only

**Sources.** All four are excerpt-only (Code Meets Capital Substack, undated, "costs not included"; Kraken Learn, self-described cherry-picked; SSRN 4407405, 2023; Reddit 152% vs 124.81% DCA claim, unreadable). Marketing-grade. The alternative.me page itself (read in full) is verified: API works, `limit=0` returns all, attribution required.

**Index construction and lookahead.**
- The alternative.me page (saved) says the index mixes volatility 25%, momentum/volume 25%, social media 15% (Reddit not in the live index, "still experimenting"), surveys 15% **currently paused**, dominance 10%, Google Trends 10%. So (a) it is about 60% price-derived (own calc: correlation of the F&G value with the prior 7-day BTC return is +0.43), (b) its definition changed over time (surveys paused, Reddit never live), and (c) it embeds Google Trends, so items 4 and 5 are not independent.
- Whether past values are backfilled or recomputed is not documented. Unknown = REJECT for historical pass/fail; only forward-archived daily snapshots are clean.
- Timing: the entry stamped 2026-12-04 00:00 UTC was already published before 23:00 MST on Dec 3 (the "next update" countdown on the page was ~19h); the rule's "next 00:00 UTC" entry is a conservative one-day lag. Fine.
- The cited arXiv 2602.07018 is superseded: see item 19.

**Own calc (rule exactly as written: first day F&G <= 24 after 7 consecutive days above 24; BTC-USD Coinbase; 2018-02 to 2026-12-03).**
- 33 fresh extreme-fear entries in 8.8 years (2018: 7, 2019: 7, 2020: 1, 2021: 5, 2022: 4, 2024: 2, 2025: 4, 2026: 3). Non-overlapping at 7-day hold 33, at 30-day 28, at 90-day 17. 700 of 3,224 days are at or below 24 (21.7%), in 110 contiguous episodes.
- 30-day hold from the next day, non-overlapping, n=27: mean **-1.96%**, median -2.17%, naive t -0.58, up after 30 days 41%; all-days 30-day mean +3.65%, median +1.32%.
- 70/30 by date (cut 2024-04-09): 9 holdout events.
- Latest entry 2026-11-13; F&G was 6 on Dec 4 (00:00 UTC) after readings of 10-13 (one 19) for the preceding days, so no new "fresh" entry has occurred; a rule that waits for 7 days above 24 is buying into the first drop, not the capitulation low.
- Pooling BTC/ETH/SOL does not add independent trades: all three assets share the same event dates.

**Verdict.** REJECT as an entry rule. 100+ trades is unreachable by construction (at most 33 events ever), in-sample direction is negative on the 27 non-overlapping 30-day trades, the index is mostly price and volatility, the 30-day hold has no stop, and its documentation is thin. It may stay as a descriptive context tag (not a signal) in logs.

## 5. Google Trends attention shock: REJECT

**Sources.** Nasir et al. (2019), Urquhart (2018), CoinDesk 2015: excerpt-only, old and pointing in opposite directions on causality. arXiv 2106.07104 is verified from the arXiv abstract (posted 2021-06-13): it finds a bidirectional link up to six days and **larger flows from Bitcoin volatility to Trends attention than the reverse**, which is the reverse of the rule's direction. The sweep's summary ("Bitcoin not correlated with a general uncertainty index") is accurate but omits this part.

**Lookahead traps (all apply).**
1. Scale: Trends scales each pull so its maximum equals 100. A pure positive rescale cancels in a z-score of week-over-week change, so rescaling alone is less harmful than the sweep implies. The real problems are (a) 0-100 integer rounding noise when interest is low, (b) the sample being redrawn per request, so two pulls differ, (c) the last, partial week looks like a drop or a spike, (d) weekly bucket boundaries move with the requested time zone (the Monday 00:00 UTC buy is only causal if the bucket is explicitly UTC and complete).
2. Vintage: nothing free gives the series as it looked on the signal date. A historical pull is one in-sample picture; a forward-collected weekly pull is the only clean series, and one 5-year pull at one point in time cannot produce a trade list free of lookahead.
3. Retrieval was not demonstrated (Firecrawl got "No information available"); pytrends is unofficial with unknown limits. I did not scrape Google Trends. Unknown = REJECT.
4. The F&G index already contains Google Trends at 10% weight (item 4).

**Reachability (proxy, not Trends data):** see below. About 12-15 signal weeks per 5 years.

**Verdict.** REJECT. Cannot reach n, cannot be vintage-clean, reverse causality is the best-supported direction, and the entry has no stop. Allowed only as a forward-collected weekly archive (descriptive), if Lead Brain wants it.

## 6. 15-minute reversal after taker flow: REJECT (negative control only)

**Sources.** arXiv 2608.21888v1 (2026-08-22), abstract read: 90% of 183 Binance pairs show significant reversal vs 2.7% of 187 US stocks/ETFs, reversal concentrates after aggressive taker flow, "gross edge peaks near 1.3 bp per trade against a 5 bp round-trip cost: large enough to detect, too small to clear benchmark spot capture costs", AUC gap +0.031 as designed and +0.011 (95% CI +0.008 to +0.014) under the most conservative accounting, frozen six-month holdout. All numbers in the sweep match. Independent researchers, not peer reviewed.

**Costs.** Gross edge 1.3 bp max vs 70 bp binding floor: about 54 times too small. Even against the sweep's own 0.04% fees-only RT (4 bp) the edge is below cost, and against the 2 bp "maker entry plus taker exit" case. The prediction the entry registers ("net PnL <= 0") is correct and nothing in the entry can reverse it. The maker-only variant has adverse selection (fills when price keeps falling), which the sweep notes.

**Data compliance.** The test calls for data.binance.vision spot klines (global Binance BTC/ETH/SOL-USDT). Not allowed for tradable tests. Coinbase 15m candles do not carry a taker-buy volume column, so the taker-flow conditioning cannot be reproduced on a compliant source without trade-level data.

**Tradability.** 15-minute cadence cannot be executed manually by the Owner.

**Verdict.** REJECT. It is useful only as a negative control for the cost model; if run at all, it is the lowest-priority item, on Coinbase 15-minute candles, and it must not produce any pass/fail row.

## 7. US-exchange listing announcements: REJECT (observation log only)

**Sources, spot-checked.**
- Ante, "Market Reaction to Exchange Listings of Cryptocurrencies" (SSRN 3450301, 2019): **verified** against the Blockchain Research Lab working paper abstract: 327 listings of 180 cryptocurrencies on 22 exchanges, +5.7% abnormal return on the listing day, +9.2% over t-3 to t+3, up to 25.5% on a few exchanges; "other exchanges show no significant effects at all or even significant negative returns". Method (from the paper): **daily** data from coinmarketcap.com market averages, not exchange-specific; only cross-listings of assets already trading at least 31 days. The sweep's rule enters at the first 1-minute close after a post, a horizon the paper cannot speak to.
- Springer 10203-021-00323-0 (2021): my fetch of the abstract timed out; unverified. "Announcement effects in the cryptocurrency market" ResearchGate: excerpt-only, unverified.
- **Source mismatch:** the sweep cites "ScienceDirect, 'Shockwaves in cryptocurrency markets' (S1544612326009293, 2026)" for "significant pre-event abnormal performance may indicate leakage" on listing announcements. The paper (Finance Research Letters, vol 108, published 2026-06-24; Spanò et al.) is about **64 geopolitical, regulatory, macro and market events for six large coins, Nov 2023 to Nov 2024**; its abstract is not about listings and does not mention leakage. Remove or restate. The leakage claim for listings is therefore unsupported in this file (the Ante abstract itself does mention informed trading or manipulation).
- alphid.ai "filler": agreed.

**Rug/pump/liquidity signs (what I can and cannot check).**
- The tradable subset (token already on Binance.US or Kraken before a Coinbase announcement) is not the subset the old studies measured as largest; first-time US listings, the big movers, are skipped by the rule.
- Announcement-to-trade latency is unmeasurable for a manual buyer; a pop of several percent in minutes means entry slippage dominates and a stop either triggers inside the pop's noise or cannot protect the position.
- Thin books after the pop and social-media pump hype ("high" per the sweep) are present. Front-running leaks through roadmap posts. The rule mixes "listing roadmap" posts (no trading yet) with "now trading" posts.
- The sample the sweep expects (since 2024, US exchanges only) is unlikely to reach 100 events; count not measured, and my verdict does not depend on it: unknown liquidity and slippage on a fast pump = REJECT.

**Verdict.** REJECT as a trade. An observation-only log is allowed: record Coinbase/Kraken/Binance.US announcement timestamps and 1-minute prices and top-of-book spreads for the next events, no entries, under Lead Brain's keyless-public-data logger approval only.

## 8. BTC options risk-reversal: SHRINK (context only; never an entry rule)

**Sources.** Neo (SMU PhD dissertation, 2026-05-07; saved, full text read): every printed number in the sweep matches (1,723 daily Deribit observations Apr 2021 to Dec 2025; RR t 1.91 univariate to 3.73 in the 13-variable baseline; pre-2024 RR t=3.18, BF t=3.44, R²=4.58%; post-2024 RR t=2.22, BF t=0.38, R²=2.80%; Chow F=1.76, p=0.040). ResearchGate "state-dependent..." and Liu SSRN 7619639: excerpt-only.

**What the sweep leaves out (add):**
- The strong t-statistic is the **13-variable baseline** (RR coefficient rises from 0.030 to 0.385 as controls are added). The sweep's rule uses RR **alone** (above its trailing median). The univariate t is 1.91 and univariate R² is 0.66% (full baseline 3.01%).
- Out-of-sample: pseudo-OOS R² of **0.093%**, beating the historical mean in 25 of 45 months (56%). Tiny.
- The dissertation states it does **not** model transaction costs, slippage or market impact.
- Figure 4.1 shows baseline t at 24 different daily snapshot hours, so the signal's snapshot time matters; "00:00 UTC" in the sweep is not shown to match the paper's snapshot.
- Sample ends Dec 2025; the post-2024 regime is the more relevant, and has the weaker signal.

**Reachability.** Using t ≈ sqrt(R²·N): to reach t>3 you need N ≈ 9/R² daily observations (own arithmetic): 1,364 days (3.7 years) at R²=0.66%, 299 days at 3.01%, 197 days at 4.58%. A forward collection starting now gives ~100 days in about 3 months, which is below any of those thresholds, and N≥100 trades is not the issue but N at the signal's R². Not reachable in a useful time frame.

**Tradability and data.** Deribit options are not accessible for the Owner; he buys spot on Binance.US. At best the RR is a filter or context field. Free history of option quotes is not available (the sweep notes newhedge.io requires sign-up for API), so forward collection of public Deribit tickers is the only route; it needs to fall under the logger approval (keyless public quotes only).

**Verdict.** SHRINK to a forward-logged context variable. Block as an entry rule. A positive sign convention check is also required before any use (the sweep says it is not confirmed).

---

# Reachability of the gate for items 1, 2, 4, 5

Own calculations and reasoning; gate = 100+ independent trades, t>3, chronological holdout.

| Item | Events/trades from history | Independent episodes | In a 70/30 holdout | Gate reachable? |
|---|---|---|---|---|
| 1 Stablecoin regime (BTC, rule as written) | 95 trades (116 with immediate re-entry), 2018-12 to 2026-10 | 42 (34) | 27 trades (33) | n≥100 formally yes, but clustered (2022: 2 trades, 2023: 23); my gross naive t: 2.41 in-sample, 0.97 holdout. t>3 not reached. |
| 2 Coinbase premium (A / B) | A: 39 entries 2019-2026, none in 2022 and 2026; B: 10 events since 2020 | A ~39; B 10 | A: 8 entries; B: 7 events | No. Max ~39, premium adds nothing over the 200-day filter in means. |
| 4 F&G extreme fear | 33 fresh entries 2018-2026 (28 non-overlapping at 30d, 17 at 90d) | 28 | 9 | No, by construction; ETH/SOL share the event dates. |
| 5 Google Trends shock | proxy only: weekly BTC Coinbase volume change with the same z>1.5 rule gives 15 signal weeks in a 5-year window (normal theory: 6.7% × ~208 eligible weeks = ~14); 40 over the full 570-week history | n/a | ~4-5 | No: ~5.7% weekly rate means ~1,740 weeks (~33 years) for 100 events. The proxy is volume, **not** Google Trends; real Trends is unretrievable here, so treat the count as an order of magnitude. |

For item 5, an actual Trends-based count must come from the Backtester if a route is found; I did not pull Trends.

---

# Items 9-19 (brief)

| # | Verdict | Reasons |
|---|---|---|
| 9 Strategy (MSTR) Monday announcements | SHRINK | Event study only, no entries, lowest priority. The sweep's Gate "date anomaly" (2026-12-04) is not an anomaly: at the time of writing it was already 2026-12-04 in UTC and Asia, so that page is simply dated in a later time zone. Event timing must use EDGAR's acceptance timestamp for each 8-K; announcements may leak earlier (weekend posts); the sweep starts at Monday 09:00 ET which may be after the news. Event count not measured; mean-difference significance at 1h/24h/72h is not a tradable rule at a 0.70% floor. Bitcoin Magazine 2026-11-30 and Bitcoin.com pieces are excerpt-only. |
| 10 ETH/BTC rotation | REJECT | Claim-only, altseason hype, few switches; adds ETH/SOL exposure; no stop; weeks-long holds. |
| 11 Rebound after liquidation-style days | REJECT | Falling-knife entry at a 1st-percentile hour; "no stop-loss tuning" conflicts with "stop with every buy" and with 0.5% risk/R:R≥1.5; clustered triggers; no return evidence; global Binance klines suggested. |
| 12 Hash ribbons | REJECT as a rule | The sweep says single-digit n; the cited page itself says it failed in 2025-26; 90-day hold with no stop. Descriptive tag only. |
| 13 Solana DEX volume | REJECT | Contemporaneous with price, exchange-marketing sources, 7-day hold, no stop; memecoin metrics are not tradable on Binance.US. |
| 14 STH cost basis (Glassnode) | REJECT until data exists | Vendor in-sample, login-walled, no sample period or costs in the pages read. |
| 15 Crowd-euphoria veto | REJECT until data exists | Not testable on free data today; Reddit not scrapeable. If data appears, a veto-only test is acceptable. |
| 16 Hyperliquid whale positioning | REJECT | Claim-only; perp venue not accessible to the Owner; whale definitions vary; per-address whale history would raise the same wallet/person linkage risk the team already flagged. Aggregate public data logging is allowed only under the logger approval. |
| 17 Order-book depth veto | ACCEPT (veto only) | It can only block entries and shrink size, never loosen. Forward-log depth within 10 bps of mid from the venue the Owner actually trades (Binance.US public book) plus Coinbase; the sweep proposes Coinbase only and a 1 BTC test order (about $50k+ at current prices) rather than the Owner's clip (up to $10k, per the cost rule). Freeze the 30-day 10th percentile and the clip size before collecting. 4-8 weeks is a proposal, not a measurement. |
| 18 Polymarket odds lead-lag | REJECT | No study found, placeholder thresholds, likely contemporaneous; data read only. |
| 19 F&G extremes as a spread multiplier | SHRINK | Allowed only as a multiplier of at least 1 on costs (tightens). The cited paper is superseded: arXiv 2602.07018 now has title "Does Crypto Sentiment Extremity Widen Estimated Spreads? Evidence Depends on the Specification" (v4, 2026-09-13; v3 2026-07-11). v4 says prior alternative-spread rows and quote-validation claims were **withdrawn**, and reports an HAC estimate of 11.81 bp (95% CI -2.31 to 25.93, p=.101): "descriptive, specification-dependent association... do not establish a stable or causal liquidity premium". The sweep's numbers (Cohen's d 0.21/0.40, Granger F=211, placebo p<0.0001, 85% DVOL concordance) come from v2 (2026-02-14, which I confirmed contain them) and should not be used. The paper's "spread" is a daily high-low estimator (Corwin-Schultz) on BTC/USDT, not a quoted bid-ask spread. At the 0.70% floor the multiplier is moot (measured BTC/ETH/SOL spreads of 0.58-2.96 bp). |

---

# What the Backtester should test first (priority order, with pre-registration requirements)

Nothing in this list may go to real money; each step still needs backtest → 30 days paper → small size → the Owner's approval.

1. **Order-book depth veto (item 17) and spread logging (item 19) as one forward-logging task.** Veto-only, no returns claim. Pre-register: venues (Binance.US public book first, Coinbase second), snapshot interval, depth band (10 bps of mid), clip size (≤$10k), percentile threshold and window, and the falsification test (slippage in vetoed vs unvetoed periods, using the Owner's clip size), plus the F&G-spread comparison with an F&G multiplier ≥1 only. Must fall under Lead Brain's keyless public logger approval; no accounts, funds or orders. Hash before the first snapshot.
2. **Item 1 stablecoin regime, one frozen BTC-only specification (exploratory).** Pre-register: exactly the rule as written with the ambiguities fixed (no immediate re-entry after the 14-day cap; exit tie-break; 2-day-lag robustness variant), a **frozen stop distance and take-profit giving R:R ≥ 1.5 with 0.5% risk**, and Coinbase prices only. Archive raw DefiLlama pulls with timestamps and sha256 starting now. Because I have seen the full-history numbers, the historical 70/30 is contaminated; the verdict must come from a forward window plus the 30-day paper. Report both cost rows (`cost_passfail`: max(measured, 0.70% RT) with the 2x hurdle; `cost_sensitivity`: 0.04%/0.14%). Report effective independent episodes (≈34-42), not just trades, and use block bootstrap. Holm count must include my three observed rules (items 1, 2, 4) and the 14-day cap alternative.
3. **Item 9 event study (no entries).** Pre-register event definition from EDGAR acceptance timestamps and the test windows before pulling returns; report a placebo on non-announcement Mondays; no rule unless the effect exceeds the 0.70% floor with t>3.
4. **Item 8 forward-collected RR as context.** Collect public Deribit data daily under the logger approval; pre-register the sign convention (confirmed from the dissertation's text) and the snapshot hour before the first sample. No trading statistic can be computed for months.
5. **Optional lowest priority, only if cheap:** item 2's premium incremental to the 200-day filter, using a Coinbase-vs-Kraken or Coinbase-vs-Binance.US gap (not global Binance), as a pure descriptive; item 4 and item 5 need no Backtester time (items rejected).

Do **not** test: items 3, 4, 5, 6 (beyond a negative control), 7 (beyond logging), 10-16, 18.

General pre-registration requirements for anything above: sha256 of the frozen rule before code runs; data vendors and retrieval timestamps; every variant counted for Holm/Bonferroni; stop and R:R written in the rule (not tuned afterwards); chronological holdout plus a forward window; replication on a second source from Coinbase/Kraken/Binance.US (never global Binance for tradable results); BTC/ETH/SOL correlation and overlapping trades handled (episodes, not trades, as the independence unit); decay by year; both cost rows in results.json.

---

# Fixes for the Researcher (prioritized)

1. **Costs:** make every Test line in items 1-13 and 16 say pass/fail = binding floor and 0.04% RT = sensitivity (lines 14, 58, 68, 78, 88, 128, 138, 148, 158, 178, 188, 208, 228 still lead with 0.04%). Drop "Kraken Tier 1 stress" as the strict case. Correct the override timestamp (~23:02 vs file written 22:59:37 MST).
2. **Item 2:** fix "51.9% of days" to 60.7% (2020-2026) and note 51.9% is the 2024 share; rewrite Variant B (the vendor's worst setup, -6.3% 30-day median, 20 events), add an exit; state the vendor's "daily sign carries no edge" and the 9/15/29 event counts; replace global Binance as a signal source with a compliant venue pair or mark it descriptive-only.
3. **Items 4 and 19:** update arXiv 2602.07018 to v4 (title changed, claims withdrawn, p=.101); remove the Cohen's d, Granger F and 85% DVOL concordance; describe the "spread" as a high-low estimator; note the F&G composition (volatility 25%, momentum/volume 25%, social 15%, surveys 15% paused, dominance 10%, Google Trends 10%) and that the index is mostly price-derived (own calc corr +0.43 with the prior 7-day return).
4. **Item 7:** remove or correct the "Shockwaves" leakage citation (it is a global-events paper); describe Ante's data as daily CoinMarketCap market-average prices of cross-listings with at least 31 days of history; split roadmap vs "now trading" posts; verify or mark the Springer and "Announcement effects" claims excerpt-only (already marked, keep).
5. **Item 3:** remove arXiv 2606.00060 from this entry; replace the "cost far below the paper" argument with floor × turnover; mention the Coinbase delisted-product handling I found (98 of 497 USD products delisted, some with no candles).
6. **Item 8:** add univariate R² 0.66%, OOS R² 0.093% (25 of 45 months), "no transaction costs modelled", and the snapshot-hour sensitivity; state that the rule is the univariate form, whose t is 1.91.
7. **Item 5:** state the Trends bucketing, time zone, partial-week and integer-rounding issues; state that Urquhart and arXiv 2106.07104 point the other way on causality; keep it marked blocked.
8. **Item 1:** record the verified endpoint (`stablecoins.llama.fi/stablecoincharts/all`, 3,291 daily points from 2017-11-29), resolve the re-entry and exit ambiguities, add the vintage/back-fill caveat and a stop.
9. **Items 10-13, 16:** add stops or mark the entry "no tradable rule"; remove global Binance klines from tradable tests (items 2, 6, 11).
10. **Item 9:** replace the "date anomaly" note with the time-zone explanation.
11. **Excerpt-only list for the top 8** (not confirmed against full pages): item 1 all five sources (I verified Saggu only); item 2 quicktake and Bull Score article; item 3 ACFR table and arXiv 2606.00060; item 4 all four; item 5 all four (I verified arXiv 2106.07104 abstract only); item 7 Springer, "Announcement effects" (I verified Ante); item 8 ResearchGate and Liu. Keep these marked until a full read.

## Not verified by me

Springer 10203-021-00323-0 and the ResearchGate "Announcement effects" abstracts; the ACFR table; Drpress, Block Research Lab, Kaiko/Whale Alert, Glassnode, Santiment pages; actual Google Trends data; revision history of DefiLlama and alternative.me series; whether data.binance.vision has any Binance.US option (the sweep shows none); items 10-18's sources beyond what is stated above (I reviewed their rules and the sweep's own labels, not the underlying pages).

---

# Re-review, 2026-12-03 23:43 MST (America/Denver)

Reviewer: Crypto Overseer 3. Written before reading Overseer 1 or Overseer 2 reviews of this revision. The reviewed file is `<brain-root>/raw/research/2026-12-03-batch-07-broad-sweep.md`, frozen 2026-12-03 11:15 PM MST.

## Hash

The claimed freeze hash is the sha256 of all bytes **above** the `## File freeze` heading, not of the whole file.

- Claimed: `8c8260624686710660a60c01d0f7d753b11ac1ef047908c3bcdfbd153f982d90`
- Measured on those prefix bytes (72,041 bytes, through line 419): **match**.
- Whole-file sha256 is `9ac5a11a7de515202e8f2926deff8e9fd3d2c323f4f50ae21d8e591f3dfe13e1` and is expected to differ, because the freeze block itself is excluded from the claimed hash.

The freeze stands.

## The review listed 11 prioritized fixes, not 8

I checked all 11. Each is applied in the frozen item text, not only in the revision note.

| # | Fix | Status |
|---|---|---|
| 1 | Test lines use binding floor + 2x as pass/fail; 0.04%/0.14%/0.18% and Kraken Tier 1 are sensitivity only; drop "Kraken Tier 1 stress" as the strict case; correct the override stamp to ~22:59 MST | **Applied.** Standard Test sentence at line 107; items 1–13 and 16 use the floor and 2x, with 0.04%/0.14%/0.18% as sensitivity. The override box records that an earlier ~23:02 stamp was wrong and is corrected to about 22:59 MST (file mtime 22:59:37 MST). "Strict case" is not used as the pass/fail cost. |
| 2 | Item 2: 51.9% is the 2024 share; 2020–2026 is 60.7%; Variant B rewritten/dropped as a long; vendor "daily sign carries no edge"; event counts 9/15/29 (and 20); global Binance not a signal source | **Applied.** Saved-page figures: 60.7% (1,529/2,518) since 2020; 51.9% is 2024 only. Vendor table n = 15 / 29 / 20 / 9, including the weakest cell n=20, 30-day median −6.3%. Variant B as a long is dropped; if used at all it is an avoid/veto with an exit. Comparison venue must be Kraken or Binance.US. |
| 3 | Items 4 and 19: arXiv 2602.07018 v4; withdraw Cohen's d / Granger / 85% DVOL; high-low estimator; F&G composition; corr +0.43 | **Applied.** v4 (2026-09-13) cited; HAC 11.81 bp, 95% CI [−2.31, 25.93], p=.101; v2 numbers listed as withdrawn and must not be used. Composition from alternative.me: Volatility 25%, Momentum/Volume 25%, Social 15%, Surveys 15% paused, Dominance 10%, Trends 10%; corr of F&G with prior 7-day BTC return +0.43. Spread is Corwin-Schultz / high–low, not quoted bid-ask. |
| 4 | Item 7: remove or correct "Shockwaves"; Ante = daily CoinMarketCap averages, ≥31 days; split roadmap vs "now trading"; keep Springer / "Announcement effects" excerpt-only | **Applied.** Shockwaves identified as Spanò et al., FRL vol. 108, 2026-06-24, 64 global events, and removed as a leakage source. Ante method stated. Roadmap vs "now trading" are separate event types. Springer abstract-only; ResearchGate 341117503 excerpt-only. |
| 5 | Item 3: remove arXiv 2606.00060; cost = floor × turnover; Coinbase 98 of 497 USD products delisted | **Applied.** 2606.00060 is explicitly removed (hourly BTC-USDT ML forecasting, not cross-sectional momentum). Test cost is max(measured all-in, 0.70% RT) × turnover, plus 2x. Survivorship note includes 98 of 497 delisted. The "lower Binance.US fees" argument is removed. |
| 6 | Item 8: univariate R² 0.66%, OOS R² 0.093% (25 of 45 months), no transaction costs, snapshot-hour sensitivity; rule is the univariate form, t=1.91 | **Applied.** Table/section citations are in the entry (Table 4.3 / §4.3, Table 4.12, snapshot hour 03:00 UTC vs draft 00:00 UTC). |
| 7 | Item 5: Trends bucketing, time zone, partial week, integer rounding; Urquhart and arXiv 2106.07104 point the other way; keep blocked | **Applied.** Data route marked effectively blocked (pytrends archived 2025-04-17; official API alpha-only). Issues listed: 0–100 integer rounding, last partial week, weekly bucket boundaries move with time zone. arXiv 2106.07104 abstract: larger flows from BTC volatility to Trends than the reverse. |
| 8 | Item 1: verified endpoint, 3,291 points from 2017-11-29, re-entry and exit resolved, vintage/back-fill caveat, stop | **Applied.** Endpoint `stablecoins.llama.fi/stablecoincharts/all`, 3,291 daily points 2017-11-29 to 2026-12-02. Exit when S_t falls below the trailing median or after 14 days; no immediate re-entry after the 14-day cap until the signal has reset. Stop at 0.5% risk, R:R ≥ 1.5. Series unvintaged; archive raw pulls. One frozen BTC-only exploratory filter; other variants blocked. |
| 9 | Items 10–13, 16: add stops or mark "no tradable rule"; remove global Binance klines from tradable tests (items 2, 6, 11) | **Applied.** Each of 10–13 and 16 is "not a tradable rule" and states that a hold with no stop is not allowed, or that a stop is required if it ever became a long. Item 6: Coinbase/Kraken/Binance.US only; `data.binance.vision` "not allowed for tradable tests." Item 11 likewise. |
| 10 | Item 9: replace the "date anomaly" note with the time-zone explanation | **Applied.** The Gate blog dated 2026-12-04 is "not a future-date anomaly": at 23:00 MST on 3 Dec it was already 2026-12-04 06:00 UTC. Event time is EDGAR 8-K acceptance timestamp, not Monday 09:00 ET. |
| 11 | Keep excerpt-only labels on unconfirmed top-8 sources | **Applied.** The freeze note points at this fix. Excerpt-only marks remain in the entries (item 1: Kaiko/preprints/yellow; item 2: quicktake and Bull Score; item 3: ACFR table; item 4: several; item 5: Urquhart excerpt and CoinDesk; item 7: Springer / Announcement effects; item 8: ResearchGate and Liu). |

## Overall verdict: SHRINK still stands

No top-8 item is ACCEPTED as a trade. Per-item verdicts are unchanged: 1 SHRINK (one frozen BTC-only exploratory filter); 2–7 REJECT as entries (6 negative control only, 7 observation log only); 8 SHRINK (context only, never an entry); 9 SHRINK; 17 ACCEPT as a veto only; 19 SHRINK; 10–13, 16 and 18 REJECT; 14 and 15 REJECT until data exists. The 100+ / t>3 gate remains unreachable for items 1, 2, 4 and 5. Nothing authorises real money. Backtest → 30 days paper → small size → the Owner's approval still applies to anything that later survives.

The frozen file may not be edited. Later comments go in a dated amendment beside it.

## Item 8 forward collection is out

The Researcher states that Deribit's terms forbid US use, so item 8 forward collection is out. I independently confirmed that: Deribit's Restricted Jurisdictions page (updated 2026-10-06) and Terms of Service §2.4 prohibit access or use of the platform and services by a US resident. That tightens, and does not loosen, my earlier "forward-logged context only" use.

The frozen item 8 text still says "needs forward collection" and "US terms of use not checked." That wording is now stale. Do not edit the frozen file. Put in a dated amendment: item 8 is literature/context only; no Deribit logger, no US access or use of the Deribit platform or services, and no trading statistic from a Deribit series collected by this team. My Backtester priority item 4 (forward-collected RR) is withdrawn. Verdict remains **SHRINK** (context only; never an entry).

## Cross-check of the Backup deep dives (FYI)

I read `<brain-root>/raw/research/2026-12-04-crosscheck-backup-deep-dives.md` after forming this re-review. No verdict of mine in the whale, pulse, or phi-winter reviews is changed. Two findings strengthen existing SHRINK / "no edge, underpowered" readings and are noted on those files (ETH net-inflow holdout +0.92% vs the 1.40% hurdle; Winter v1 BTC holdout hit rate 0.40 vs 0.60 on a one-day split shift). Cernera 99.3% was a wrong base (99.3% of honeypots, 71.5% of 3,677); I had not used that headline as a count, and the veto stands. Easley table AUCs 0.538/0.530 and the intro-vs-table contradiction were already in my pulse re-review. The La Morgia 50/50 figures were later corrected by the Researcher to train-set / random split, so "no out-of-time holdout" still stands. Hyperliquid same-ms paging (10,276 vs 10,694) was already in my whale review.
