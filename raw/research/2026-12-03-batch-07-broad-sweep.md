---
date: 2026-12-03
timezone: America/Denver (MST, UTC-7)
status: revised-after-overseer-1-2-and-3-review
batch: 07 (broad free-source sweep)
researcher: Crypto Researcher (assigned by Lead Brain for the Owner)
build_state: REVISED (Overseers 1, 2 and 3 folded into one revision; then frozen)
---

# Batch 07: broad sweep of free crypto sources (ranked candidate methods)

Scope: free sources only (the Owner declined paid feeds such as PumpPortal). Focus on roughly Jun-Dec 2026. Search done with Firecrawl (`firecrawl_search`, then `firecrawl_scrape` on key pages). No trades, posts or sign-ups. Numbers are copied from the cited page or attributed to a named Overseer's reconnaissance; anything not on a page read is "not measured". Overseer counts are free-data reconnaissance, not pre-registered backtests (no costs, no Holm, often full-history in-sample). Pre-registration (sha256 in `backtests/PREREG-LOG.md` before code runs) is the Backtester's job.

Costs: the binding pass/fail rule for every test in this file is CEX = max(measured all-in including spread and size-aware slippage, 0.70% round trip); DEX = max(measured all-in, 2% per side); the result must also pass at 2x that cost (1.40% RT at the CEX floor). Binance.US fees-only 0.04% RT, Advanced 0.14% RT (BTC/ETH) and 0.18% RT (SOL), and Kraken Pro Tier 1 1.20% maker+taker RT are sensitivity rows only. Kraken Tier 1 is not the strict case. Spot cannot short; long-only is primary. Any coin other than BTC/ETH/SOL needs a Binance.US depth walk or is not executable. Tradable tests use Coinbase, Kraken or Binance.US prices only, never global Binance as a tradable price. Global Binance may appear only as a descriptive reconstruction of a vendor index, and that is flagged.

> **Binding cost override (Crypto Researcher, written 2026-12-03 about 22:59 MST; file mtime 22:59:37 MST).** An earlier stamp of ~23:02 MST on this note was wrong and is corrected here. Every "0.04% RT" Binance.US figure in this file is a fees-only **sensitivity** number, not the pass/fail cost. Pass/fail = max(measured all-in, 0.70% RT) CEX / max(measured, 2% per side) DEX, plus 2x stress.

Standard success gate: >=100 independent trades, t>3, chronological holdout, multiple-testing correction (one Holm family across every variant the Backtester takes from this batch, not per item), BTC/ETH/SOL correlation and overlapping trades handled (episodes, not position-weeks, as the independence unit), replicate on a second compliant source. Items 1, 2, 4 and 5 cannot meet 100+/t>3 as written (all three Overseers). A historical 70/30 for items 1, 2 and 4 is contaminated: Overseers 1, 2 and 3 all computed full-history event counts (and some returns) including the last 30%. The Backtester must rely on a forward window plus the 30-day paper period for those exact rules.

Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean listings, unlocks (batch 01); whale lineage, graveyards, bundle screens (batch 02); pulse/Hawkes/unique wallets (batch 03); phi/Fibonacci/Elliott/round numbers (batch 04); X reference desks (batch 05); fees (batch 06).

## Revision note (2026-12-03, 11:11 PM MST, America/Denver)

Revised after Overseer 1 (`raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md`, corrections C1–C11), Overseer 2 (`raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md`) and Overseer 3 (`raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md`). All three are folded into this one revision. The file is frozen at the end; later comments go in a dated amendment, not in this file.

Changes in this revision:
1. Binding cost + 2x hurdle is now the Test-line pass/fail on every item; 0.04%/0.14%/0.18% and Kraken Tier 1 are sensitivity only. The override timestamp is corrected to about 22:59 MST.
2. Item 2: 51.9% is the 2024 share; 2020–2026 is 60.7% on the CryptoQuant page (verified on the saved page). Vendor "daily sign carries no edge" and "fewer than 35 events" added. Variant B dropped as a long (it is the vendor's weakest setup: n=20, 30-day median −6.3%). Global-Binance signal marked non-compliant; a Coinbase-vs-Kraken or Coinbase-vs-Binance.US gap would be a different, unmeasured indicator. Variant A has not fired in 2026 (O1, O2, O3).
3. Item 1: Block Research Lab (2020-06-24, 565 issuance events): issuance follows downturns. Evidence class is claim/indirect (no direct measurement of supply-growth-as-predictor). Benchmark is matched random entries and always-long, not zero. O2 recon: +2.19% per 14-day hold vs +2.11% unconditional. DefiLlama vintage/lookahead and a stop added. One frozen BTC-only exploratory filter; other variants blocked (O3).
4. Items 4 and 19 cite arXiv 2602.07018 v4 (2026-09-13), not v2. v4 HAC 11.81 bp, 95% CI [−2.31, 25.93], p=.101; earlier Cohen's d, Granger F and 85% DVOL figures are withdrawn. F&G composition is listed from alternative.me (read in full).
5. Item 4: Code Meets Capital removed as crypto evidence (O1: it tests SPY with the CNN index). SSRN 4407405 abstract relabelled negative evidence. Dangling "item 20" removed. Event counts (33 fresh entries) added; not presented as a trade rule.
6. Item 5: data route marked effectively blocked (pytrends archived 2025-04-17; official API alpha-only). Descriptive only if a route is later proven and archived; no pre-registration until then.
7. Item 8: RR defined as IV_call − IV_put (dissertation eq. 2). Univariate t=1.91 (R² 0.66%), coefficient 0.030 to 0.385 in the 13-variable baseline (Table 4.3 / §4.3.1); July-2024 cutoff t=0.84 (Table 4.11); pseudo-OOS R² 0.093% (Table 4.12); no transaction costs modelled. Forward-logged context only. About 15 months to a 365-day median plus 100 observations (O1). Author declaration dated 7 May 2026; O2 reports the InK catalogue as 2026-05-01.
8. Item 7: kept REJECT as a trade. "Shockwaves" (Spanò et al., FRL, 2026-06-24) is about 64 global events, not listings, and is removed as a leakage source. Ante uses daily CoinMarketCap market-average prices of cross-listings with at least 31 days of history, so it cannot speak to a 1-minute entry. Rug/pump fields added only for an observation log.
9. Item 3: universe rebuilt around Binance.US-liquid coins (O1 snapshot: 54 USD pairs, 40 under $100k/24h, 37 spreads >20 bp; 136 of 399 Coinbase USD assets also trade on Binance.US). Different object from the paper's long-short perp spread. arXiv 2606.00060 dropped. Cost argued as floor × turnover. Independent unit is weeks, not position-weeks. The "Binance.US fees make the paper's cost irrelevant" argument is removed.
10. Stops added or "no tradable rule" marked on items 10–13 and 16. Item 11: "no stop = not allowed". Item 9: the 2026-12-04 date is UTC, not an anomaly.
11. Global Binance removed as a tradable data source in items 2, 6 and 11.
12. A one-line safety field is on every entry. Sources O2 could not open are listed; freely reachable ones were checked this revision.

## Overseer verdicts (all 19)

| # | Candidate | O1 | O2 | O3 |
|---|---|---|---|---|
| 1 | Stablecoin supply growth regime | SHRINK (filter/veto) | SHRINK | SHRINK (one frozen BTC-only exploratory filter; other variants blocked) |
| 2 | Coinbase premium | SHRINK Rule A (filter/veto); REJECT Variant B | SHRINK Rule A (long filter); REJECT Variant B | REJECT as entry (descriptive context only) |
| 3 | Long-only cross-sectional momentum | REJECT for trading | SHRINK (low prior; expected to fail the floor) | REJECT |
| 4 | Fear & Greed extreme-fear entries | SHRINK (descriptive only) | REJECT as entry (descriptive control only if kept) | REJECT as entry (context only) |
| 5 | Google Trends attention shock | REJECT | SHRINK to descriptive permutation (route must be proven first) | REJECT |
| 6 | 15-min reversal after taker flow | REJECT | REJECT | REJECT (negative control only) |
| 7 | US-exchange listing announcements | REJECT as an entry | REJECT (or add rug/pump fields) | REJECT as a trade (observation log OK) |
| 8 | BTC options risk-reversal | SHRINK (read-only collection only) | SHRINK (forward logging only) | SHRINK (forward-logged context only; never an entry) |
| 9 | Strategy (MSTR) announcements | Event study first (low danger) | SHRINK | SHRINK |
| 10 | ETH/BTC rotation | Cannot reach the gate | REJECT | REJECT |
| 11 | Liquidation-style rebound | No stop = not allowed | REJECT as an entry | REJECT |
| 12 | Hash ribbons | Regime tag at most | REJECT | REJECT as a rule |
| 13 | Solana DEX volume regime | Sources are marketing | REJECT | REJECT |
| 14 | STH cost-basis (Glassnode) | Blocked | NOT TESTABLE (REJECT until data) | REJECT until data exists |
| 15 | Crowd-euphoria veto | Blocked | NOT TESTABLE (REJECT until data) | REJECT until data exists |
| 16 | Hyperliquid whale positioning | Forward collection only | REJECT | REJECT |
| 17 | Order-book depth veto | Safe (veto only) | ACCEPT (veto only; Binance.US book) | ACCEPT (veto only) |
| 18 | Polymarket odds lead-lag | Placeholders; no evidence | REJECT | REJECT |
| 19 | F&G extremes as a spread multiplier | Safe (can only tighten costs) | SHRINK | SHRINK |

O3 overall: SHRINK for the batch. No top-8 item is ACCEPTED. Nothing authorises money.

## Reachability of 100+ trades and t>3 (items 1, 2, 4, 5)

Not reachable, on all three Overseers' reconnaissance. Counts below are theirs, not mine, and are not pre-registered.

| Item | O1 | O2 | O3 | Reachable? |
|---|---|---|---|---|
| 1 | 114 raw entries (99 since 2020); 48 independent (>=30d apart); 37 raw in last 30% | 114 entries in 126 top-tercile episodes; mean 14d hold +2.19% vs unconditional +2.11% (t against zero is drift) | 95 trades (116 with immediate re-entry), 42 episodes (34 with re-entry); in-sample naive t 2.41, holdout t 0.97 | Formally near 100 raw trades, not 100 independent episodes; t>3 not reached against a matched control |
| 2 | Rule A: 42 entries (13 in a 70/30 holdout); none in 2022 or 2026. Variant B: 12/9 events | Rule A: 39 episodes, 0 days in 2026. Variant B: 24 events (7d dedupe) | Rule A: 39 entries, 8 in holdout, 0 in 2022 and 2026. Variant B: 10 events since 2020 | No |
| 4 | 33 fresh entries, 28 non-overlapping at 30d, 9 in holdout | 33 entries (28 at 30d, 17 at 90d); 30d mean −2.0% vs uncond +3.7% | 33 entries (28 at 30d, 17 at 90d); 30d mean −1.96% (n=27), 9 in holdout | No, by construction |
| 5 | ~14 events in a 5-year window (normal approximation, not measured) | ~14 (same arithmetic); holdout under 5 | Volume-change proxy (not Trends): 15 signal weeks in 5 years; ~12–15 as an order of magnitude | No; data route blocked |

## Ranked candidates (index)

| Rank | Candidate | Evidence class (revised) | Free data ready now? | Main gate problem |
|---|---|---|---|---|
| 1 | Stablecoin supply growth regime | claim / indirect (no direct measurement) | yes (DefiLlama + Coinbase), unvintaged | ~42 independent episodes; t>3 not reached |
| 2 | Coinbase premium regime | claim (vendor table contradicts Variant B and the daily-sign long) | yes, but global-Binance signal is non-compliant | 39–42 entries; none in 2026 |
| 3 | Cross-sectional momentum, long-only weekly | measured negative (perps, long-short); this rule is a different object | only after a Binance.US-liquid universe and depth walks | floor × turnover; thin USD book |
| 4 | Fear & Greed extreme-fear entries | claim; not a trade rule | yes (alternative.me) | 33 entries |
| 5 | Google Trends attention shock | measured, old, conflicting; descriptive only | no (route blocked) | ~12–15 weeks; no clean vintage |
| 6 | 15-min reversal after taker flow | measured (gross 1.3 bp vs 5 bp paper cost; 54× below the 70 bp floor) | Coinbase 15m lacks taker-buy volume | edge below cost; control only |
| 7 | US-exchange listing announcements | measured, old, daily cross-listings; not a 1-minute rule | observation log only | safety unknown; leakage source removed |
| 8 | BTC options risk-reversal | measured in-sample, attenuating, no costs | no (forward collection) | ~15 months; context only |
| 9 | Strategy (MSTR) announcements | claim | yes (EDGAR + Coinbase) | event study only |
| 10 | ETH/BTC rotation filter | claim | yes | few switches (O2: 48 switches / 24 into ETH) |
| 11 | Rebound after liquidation-style days | claim | proxy only, compliant venues | no stop = not allowed |
| 12 | Hash ribbons | claim / descriptive | yes (mempool.space) | single-digit n |
| 13 | Solana DEX volume regime | claim | yes (DefiLlama) | contemporaneous |
| 14 | STH cost-basis regime (Glassnode) | measured by vendor | no (login) | data access |
| 15 | Crowd-euphoria veto (Santiment/Reddit) | claim | no | data access |
| 16 | Hyperliquid whale positioning | claim | no (forward collection) | history; perp venue |
| 17 | Order-book depth veto | measured (no return test) | forward collection of Binance.US (+ Coinbase) books | needs a frozen threshold |
| 18 | Polymarket odds lead-lag | none | unverified | likely coincident |
| 19 | F&G extremes -> spread multiplier | v4: specification-dependent, p=.101 | partly (spreads need collection) | collection; multiplier ≥1 only |

Items 1–4 can be studied on free daily data only as filters or descriptive evidence, not as entry strategies. Item 5 cannot be tested end to end today (no data route).

## Candidate entries

Reading conventions. "Read depth" = full page (scraped in full) or excerpt (search-result snippet only). Rule thresholds are DESIGN PROPOSALS for the Backtester to fix in pre-registration; they are not results. Every source's own numbers are quoted as printed. "O1/O2/O3 recon" = that Overseer's free-data reconnaissance.

The standard Test cost sentence used below is: **pass/fail = max(measured all-in, 0.70% RT) CEX / max(measured, 2% per side) DEX, plus 2x stress.** Sensitivity only: 0.04% RT, 0.14% RT (BTC/ETH), 0.18% RT (SOL), Kraken Tier 1 1.20% RT.

---

### 1. Stablecoin supply growth as a BTC/ETH risk-on regime
- **Summary:** When total stablecoin supply is expanding quickly, new dollars may be arriving to buy crypto; when it shrinks, the reverse. Nothing read actually measures 7-day supply growth as a return predictor. Block Research Lab (Ante, Fiedler, Strehle, 2020-06-24, 565 issuance events) finds that issuance of stablecoins follows cryptocurrency market downturns, with the negative trend stopping the day before issuance: supply responds to price, which points the other way from "new dollars arrive, then crypto rises."
- **Sources:** Block Research Lab, 2020-06-24 (https://www.blockchainresearchlab.org/2020/06/24/how-do-stablecoin-issuances-affect-cryptocurrency-markets/; O1 and O2 opened it; 565 issuance events; issuance follows downturns; abnormal returns are in a ±24h window around issuance). Saggu, arXiv 2501.05232 (https://arxiv.org/abs/2501.05232, posted 2025-01-09; also an FRL 2022 version): USDT mint/burn events 2014–2021, positive BTC response over 5–30 minute windows, declining after 60 minutes — a minutes-horizon event study, not a supply-regime test (O1, O2, O3). Drpress AJMSS 32611 (https://drpress.org/ojs/index.php/ajmss/article/view/32611, published 2025-12-30; Jan 2020–Aug 2025 daily data): USDT/USDC peg deviations, not supply growth (O1, O2). Kaiko/whale-alert "$12B redemptions" and preprints.org 202605.0497: excerpt-only, not confirmed this revision. yellow.com headline: media claim, not read.
- **Evidence class:** claim / indirect. No direct measurement of supply-growth-as-predictor. "Measured (indirect)" in the draft overstated it.
- **Falsifiable rule (one frozen BTC-only exploratory filter, O3):** S_t = 7-day % change in total circulating USD-pegged stablecoin supply (`totalCirculatingUSD.peggedUSD` only, O1) at the DefiLlama point stamped 00:00 UTC. Long BTC at the next 00:00 UTC if S_t is in the top tercile of its trailing 365-day window (plus a 1 extra day lag as the conservative default, and a 2-day lag as a pre-registered robustness check, not a free parameter). Exit when S_t falls below the trailing median or after 14 days, whichever first; no immediate re-entry after the 14-day cap until the signal has reset (left the top tercile). Else cash. A pre-registered stop sized at 0.5% risk with R:R ≥ 1.5 is required on every long. USDT-only, USDC-only, ETH and SOL variants are blocked (O3). Control: matched random entries with the same holding periods, and always-long over the same windows; **never a test against zero**.
- **Free data:** DefiLlama `https://stablecoins.llama.fi/stablecoincharts/all` (O3: 3,291 daily points, 2017-11-29 to 2026-12-02, no gaps; O1: 3,293 points to 2026-12-04). Free API, no key; 429 at the free limit, numeric limit not stated (docs read: https://api-docs.defillama.com/). The series is a current snapshot: tokens and chains added later rewrite history (no vintages). Archive raw pulls with timestamps and sha256 starting now; treat historical values as unvintaged. Cleaning rule needed: O1 notes a 2018-01-11 daily change of +27,280% and, since 2020, 21 daily jumps >3% and 7 >5% (max 36.6% on 2020-04-03). Start date 2020-01-01 is the proposed clean sample (O1). Prices: Coinbase Exchange BTC-USD only for this specification.
- **Test:** one frozen rule, Coinbase BTC only. Because Overseers have already seen full-history counts and some returns, a historical 70/30 is contaminated; verdict from a forward window plus 30-day paper. Report effective independent episodes, not raw trades; block bootstrap. pass/fail = max(measured all-in, 0.70% RT) CEX, plus 2x stress. Sensitivity only: 0.04% RT, 0.14% RT, Kraken Tier 1 1.20% RT. The 100+/t>3 gate is reported honestly and will fail on independent n.
- **O2 recon (not a backtest):** 114 entries, mean 14d-capped hold +2.19% (t 2.37 vs zero); unconditional 14-day BTC mean +2.11%. Excess over always-long is about zero. With 1 extra day lag: +2.64%, t 2.89 vs zero. Pre-2024-06 n=81 mean +2.75%; post n=33 mean +0.82%, t 0.78.
- **O3 recon (not a backtest):** 95 trades (116 with immediate re-entry), average hold 8.4 days, 42 episodes (34 with re-entry). In-sample (68 trades before 2024-07-10) mean +3.28%, naive t 2.41; holdout (27) mean +1.11%, naive t 0.97. Random-entry control (5,000 draws) mean +1.30% vs strategy full-sample +2.66%, p=0.076. Net of 0.70% floor, holdout mean +0.41%; at 1.40%, −0.29%. Correlation of 7-day supply growth with next 7-day BTC return −0.065.
- **Risks:** issuance follows price (BRL); DefiLlama restatement/lookahead; overlapping holds; 2018 data glitch; a 14-day hold without a stop is not a valid buy.
- **Hype/pump flags:** media "minting coincides with rallies" headlines are correlation stories.
- **Safety:** Binance.US executable for BTC, yes; long-only, yes; stop width must be pre-registered (missing in the draft rule); event count ~95–114 raw / ~42–48 independent (Overseer recon).
- **Verdicts:** O1 SHRINK (filter/veto). O2 SHRINK. O3 SHRINK (one frozen BTC-only exploratory filter; other variants blocked).

### 2. Coinbase premium (US-demand regime) as a filter, not an entry
- **Summary:** CryptoQuant's index is the % gap between BTC on Coinbase and on Binance; above zero is read as US buying. The vendor page itself says the daily sign carries no edge, and every signal row has fewer than 35 events, so treat them as tendencies, not rules. The draft misquoted the 2020–2026 positive share and described the vendor's weakest cell as a contrarian long.
- **Sources:** CryptoQuant explainer (https://cryptoquant.com/blog/6b045e2925900016f066580b-Coinbase-Premium-Index-Explained-How-to-Read-US-Spot-Demand-for-Bitcoin; data through 2026-11-22; saved page re-read this revision). CryptoQuant quicktake and TradingView Bull Score: excerpt-only, unverified.
- **Numbers verified on the saved page:** positive on **60.7% of days since 2020** (1,529/2,518). **51.9% is the 2024 share only** (average −0.0002%, BTC +111% that year). 2021: 88.5% positive; 2026 through Nov 22: 12.3% positive, negative on 286 of 326 days. 2020-01-01 to 2026-11-22 median +0.0133%, 81.8% of days within ±0.1%. "The daily sign carries no edge": 30-day median +1.6% after positive days, +2.1% after negative, +1.8% all days. Vendor table (n, 7d / 30d median / 30d win / 90d median): above +2 sigma, 15, +2.0% / +9.5% / 73% / +8.7%; below −2 sigma, 29, −0.7% / −2.0% / 48% / −5.5%; below −2 sigma and price under the 200-day average, **20, −0.5% / −6.3% / 42% / −14.1%** — "not a contrarian buy signal by itself"; below −2 sigma and price above the 200-day average, 9, −0.9% / +4.7% / 62% / +7.9%, "too few to lean on". The 2026-02-05 reading (−0.1889%, +7.1% / +29.7%) is one of the 20 weakest-cell events, not a rule. 2026-01-05 flip after 22 negative days, BTC 22.2% lower 30 days later: correct.
- **Evidence class:** claim (vendor backtest, selected rows, no costs, no holdout).
- **Falsifiable rule:** Variant B as a long is **dropped** (O1, O2, O3). If used at all, the below −2 sigma and price-under-200d cell is an avoid/veto, matching the vendor table, and it needs an exit (the draft had none). Variant A, descriptive/filter only: P_t = 14-day mean of (Coinbase BTC-USD close / comparison-venue BTC-USD close − 1) at 00:00 UTC; comparison venue must be Kraken or Binance.US, not global Binance (team rule; USD vs USDT also mixes in peg noise — O1: USDTUSD ~16 bp, similar to the premium's sd of 0.154% since 2020). Long-filter: cash unless P_t > 0 and BTC > its 200-day mean. Sigma, if used, is defined on the daily reading (vendor), not the 14-day mean, and is stated in the pre-registration. Placebo: BTC>200d alone, plus a USDT-peg-noise control if a USDT pair is ever used. Above +2 sigma is a descriptive event study only (vendor n=15).
- **Free data:** Coinbase Exchange public BTC-USD candles; Kraken or Binance.US BTC-USD for a compliant gap (history: Kraken REST OHLC returns only the last 720 entries, so forward capture or another compliant archive is required). Global Binance BTCUSDT zips may be used only to reconstruct the vendor index for descriptive comparison, never as a tradable price. fees.md notes a ~$35 Binance.US-over-Coinbase mid gap in one snapshot: trade on Binance.US, not Coinbase.
- **Test:** not an entry rule (O3 REJECT; O1/O2 SHRINK to filter). If logged as context, report incremental value over the 200-day filter alone. pass/fail = max(measured all-in, 0.70% RT) CEX, plus 2x stress, only if a filter test is ever scored. Sensitivity: 0.04% RT, 0.14% RT, Kraken Tier 1. Gate 100+/t>3 is not reachable.
- **O1 recon:** Rule A 42 flat-to-long entries 2017–2026 (2017:2, 2018:1, 2019:5, 2020:7, 2021:9, 2023:4, 2024:7, 2025:7, none in 2022 or 2026); 1,394 days long; 70/30 cut 2024-02-19, holdout 13 entries. Free-data recompute since 2020 (n=2,530): median +0.0131%, 81.3% within ±0.1%, 2024 share 51.9%, 2026 negative 298 of 338 (11.8% positive).
- **O2 recon:** Rule A 39 episodes since 2019, 0 days in 2026. Variant B (daily z, 7d dedupe) 24 events, 30d mean −8.3%; 14d-mean version 30d mean −12.6%. Above +2 sigma: 16 events, 30d mean +12.5%. Unconditional 30d median +1.6%. Free proxy 2017-08-17 to 2026-10-31 matches vendor shares closely (2021 88.5%, 2024 51.9%, 2026 13.2% vs vendor 12.3%).
- **O3 recon:** Rule A 39 entries, in-signal 1,240 of 2,893 days, zero signal days in 2022 and 2026, 8 holdout entries (cut 2024-11-04), last 14-day mean premium −0.14% (flat). Above the 200-day mean, 30-day forward mean +5.253% when 14-day premium is positive vs +5.248% when not: the premium adds essentially nothing to the trend filter in means. Variant B: 10 events since 2020, 7 in the last 30%.
- **Risks:** USD vs USDT peg noise if Binance USDT is used; Rule A is off in 2026; few independent episodes; vendor rows have n<35.
- **Hype/pump flags:** "red flag" headlines; selected-date examples.
- **Safety:** Binance.US executable for BTC, yes; long-only filter, yes; stop required if it ever becomes a timed long; event count 39–42 (Rule A), 0 in 2026.
- **Verdicts:** O1 SHRINK Rule A (filter/veto), REJECT Variant B. O2 SHRINK Rule A, REJECT Variant B. O3 REJECT as an entry (descriptive context only).

### 3. Cross-sectional momentum / reversal, long-only weekly
- **Summary:** Rank coins by recent return and hold the winners. The 2026 paper that this extends is a long-short perpetual spread that is indistinguishable from zero after costs. This rule is a different object: a long-only top quintile on a US-spot universe. The draft's "replication with lower Binance.US fees" argument is withdrawn: pass/fail is the 0.70% RT floor times turnover, not 0.04% fees.
- **Sources:** Arefev, "Cross-Sectional Momentum in Cryptocurrency: A Net-of-Costs Replication on Tradable Binance Perpetuals (2020-2026)", SSRN 7404139, posted 2026-09-10, written 2026-09-03 (https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7404139; abstract read in full from the saved scrape; O1 live refetch HTTP 403). 832 archived Binance USD-M perpetual symbols; J=1/K=1 and J=2/K=2 net spreads not distinguishable from zero under three tests; gross J=1/K=1 +0.573%/week vs cost 0.40 pp/week; J=2/K=2 net spread flips sign with rebalancing phase. Independent, 8 pages, not peer reviewed. ACFR/AUT table: excerpt-only, date not captured, unverified. **arXiv 2606.00060 is removed** from this entry (O3: it is hourly BTC-USDT ML forecasting, not cross-sectional momentum). Extends batch 05 item 11 (TSMOM) only as a method pointer.
- **Evidence class:** measured negative on a long-short perp panel. The proposed long-only US-spot rule has no measured result.
- **Falsifiable rule (research replication only, not a trading candidate):** each Sunday 00:00 UTC, from a **point-in-time** universe of coins that were then listed and tradable on Binance.US (intersection with Coinbase if used for history), passing a pre-registered liquidity screen (measured Binance.US spread and 24h volume; O1 snapshot 2026-12-03 ~23:00–23:05 MST: 54 USD pairs, 40 under $100k/24h, 37 touch spreads over 20 bp; 20th-largest USD pair by 24h volume, TRX, $0.015M; 136 of 399 Coinbase online USD base assets also trade on Binance.US). Rank by prior J-week return (J=1 and J=2, pre-committed). Hold the top quintile equal-weight long-only for K=J weeks; no shorts. Each name needs a stop (0.5% risk, R:R ≥ 1.5). Benchmark: equal-weight the same liquid universe. Report the paper's 7 rebalance-phase days. Success = net excess vs benchmark after the binding floor. Independent unit = weekly portfolio excess return, not "position-weeks".
- **Free data:** Binance.US and Coinbase public candles. Survivorship: do not read today's product list backward. O3: Coinbase's products list marked 98 of 497 USD-quote products as delisted; daily candles still return for some (EOS, ETC, BAT, MKR, UST) but not all (LUNA, FTT 404). Kraken OHLC is only the last 720 entries. Depth walk required for every non-BTC/ETH/SOL name or it is not executable.
- **Test:** O1 and O3 REJECT for trading. If run as a cost-model control (O2: pre-state an expectation of fail), pass/fail = max(measured all-in, 0.70% RT) × turnover, plus 2x stress. O3 arithmetic (not a test): a long-only leg might capture at most roughly half of a +0.573%/week long-short gross, about +0.29%/week; half-turnover at 0.70% costs 0.35%/week; full turnover 0.70%/week. Sensitivity: 0.04% RT, 0.14%/0.18% RT, Kraken Tier 1. Holm over J, K, phase.
- **Risks:** thin Binance.US USD book; BTC/ETH/SOL correlation; overlapping holds if K>1; 4 concurrent names use 4 of 5 max positions.
- **Hype/pump flags:** none; the paper does not claim momentum is a myth.
- **Safety:** Binance.US executable only for names that pass a depth walk; long-only, yes; stop width must be pre-registered (was missing); weekly unit, a few hundred weeks at most, not 100 independent names.
- **Verdicts:** O1 REJECT for trading (research replication allowed only on the Binance.US-liquid universe). O2 SHRINK (expected to fail the floor). O3 REJECT.

### 4. Fear & Greed extreme-fear entries (descriptive only; not a trade rule)
- **Summary:** The draft proposed buying BTC when the Crypto Fear & Greed Index first falls into "extreme fear" and holding for weeks. All three Overseers reject that as an entry rule. There have been 33 such fresh entries since 2018. In-sample 30-day forward returns on those events were negative in O2 and O3 reconnaissance. The index is about half price and volatility, so "fear" is largely contemporaneous with the drop.
- **Sources:** alternative.me methodology and API (https://alternative.me/crypto/fear-and-greed-index/; read in full). Composition, from that page: Volatility 25%, Market Momentum/Volume 25%, Social Media 15% (Reddit "still not in the live index"), Surveys 15% currently paused, Dominance 10%, Trends 10%. About 60% price-derived (O3: correlation of F&G with the prior 7-day BTC return +0.43). Johnson, SSRN 4407405, posted 13 Apr 2023, 41 pp (https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4407405): **abstract only was freely readable this revision** (O2 timed out on a full fetch; O1 used the abstract). Abstract: results are "very patchy", "nothing is consistent", the index "is not useful as a tool for making investment decisions" — negative evidence, not support. The draft's dangling "item 20" reference is removed. **Code Meets Capital is removed as crypto evidence** (O1 opened it: the backtest is on SPY using the CNN Fear & Greed index, not crypto). Kraken Learn: excerpt, self-described cherry-picked. r/CryptoCurrency 152% vs 124.81% DCA claim: Reddit scrape unsupported, anecdotal. arXiv 2602.07018 is cited as **v4**, not v2 (see item 19); it is not a test of this entry rule.
- **Evidence class:** claim. Not a trade rule.
- **Falsifiable rule (descriptive event study / context tag only):** F_t = daily alternative.me value. A fresh event is the first day F_t ≤ 24 after at least 7 consecutive days above 24. Log 7-, 30- and 90-day forward BTC returns from the next 00:00 UTC. Do not describe a "pass" as a trading edge. Same-day use of F_t is lookahead. Archive the daily series from now so tests use point-in-time values (revision history is undocumented). A 30-day hold with no stop is not a valid buy if anyone ever treats this as an entry (O1, O3). Team gate remains t>3, not only p<0.05 vs 10,000 random dates (O1).
- **Free data:** `https://api.alternative.me/fng/?limit=0&format=csv` (or JSON). Attribution required; commercial use allowed with attribution next to the data. History from Feb 2018. O1: 3,225 daily values, 2018-02-01 to 2026-12-04, 4 calendar days missing; current value 6 "Extreme Fear" at 2026-12-04 00:00 UTC. O3: 3,225 points, two gaps (2018-04-14..16 and 2024-10-26). Prices: Coinbase BTC-USD.
- **Test:** descriptive only. 100+/t>3 is unreachable (33 is the ceiling; ETH/SOL share the same dates). pass/fail costs do not apply to a non-entry log; if anyone scores holds, use max(measured all-in, 0.70% RT) CEX plus 2x, with 0.04%/0.14% as sensitivity only. Do not spend Holm budget on it as an entry (O2).
- **Event counts (O1, O2, O3 recon, consistent):** 33 fresh entries (2018:7, 2019:7, 2020:1, 2021:5, 2022:4, 2023:0, 2024:2, 2025:4, 2026:3). Non-overlapping: 33 at 7d, 28 at 30d, 17 at 90d. O1/O3: 9 events in a ~70/30 holdout (cut ~2024-04-09/10). O1: 701 of 3,225 days ≤24; O3: 700 of 3,224 (21.7%), 110 episodes. Latest fresh entry 2026-11-13; F&G=6 on Dec 4 is not a new fresh entry. O2 30d mean −2.0% (n=27, t −0.58) vs uncond +3.7%; 7d −3.1% (n=33) vs +0.8%; 90d −5.3% (n=16) vs +13.8%. O3 30d mean −1.96%, median −2.17%, up 41%, vs all-days +3.65%.
- **Risks:** index embeds volatility, momentum and Google Trends (overlaps items 5 and 11); surveys paused; possible backfill; falling-knife timing.
- **Hype/pump flags:** DCA "beats" claims without fees; cherry-picked examples.
- **Safety:** BTC long would be Binance.US executable; long-only; stop required if ever an entry (not allowed without one); event count 33 / 28 at 30d.
- **Verdicts:** O1 SHRINK (descriptive only). O2 REJECT as entry. O3 REJECT as entry (context only).


### 5. Google Trends attention shock for "bitcoin"
- **Summary:** A jump in search interest may precede positive returns (older studies); other work finds the reverse (price and volatility lead attention). The data route is effectively blocked today, and a 5-year weekly series cannot reach 100 events.
- **Sources:** Nasir et al., Financial Innovation, published 10 Jan 2019 (https://eprints.whiterose.ac.uk/id/eprint/184076/; O1 opened it): weekly data 2013–2017, searches lead positive returns and a volume surge, shocks persist at least a week — a pre-retail/ETF sample. Urquhart, "What causes the attention of Bitcoin?" (ScienceDirect S016517651830065X, 2018): excerpt-only; O2 timed out; the draft's "volatility and volume drive next-day attention" is from that excerpt, unverified against the full paper this revision. arXiv 2106.07104 (https://arxiv.org/abs/2106.07104, posted 2021-06-13; O3 verified the abstract): bidirectional link up to six days and **larger flows from Bitcoin volatility to Trends attention than the reverse**, which is the reverse of the rule's direction; the draft's "not correlated with a general uncertainty index" is accurate but omits this. CoinDesk 2015: excerpt-only, unverified.
- **Evidence class:** measured but old and conflicting on causality; none from the last 6 months.
- **Data route:** effectively **blocked**, not merely unverified (O1, O3). Firecrawl got "No information available" from trends.google.com. pytrends was archived 2025-04-17. Google's official Trends API is alpha-only (O1: Google blog 2025-07-24; still "accepting applications" per a check dated 2026-12-02). A route must be proven and a timestamped archive kept before any pre-registration (O2). Issues even then: 0–100 integer rounding, sample redrawn per pull, last partial week, weekly bucket boundaries move with time zone (Monday 00:00 UTC is causal only if the bucket is explicitly UTC and complete), and no free vintage of "the series as of date t". The F&G index already contains Google Trends at 10% weight (item 4), so the two are not independent.
- **Falsifiable rule (descriptive only, and only after a proven archive):** weekly Google Trends index for "bitcoin" (worldwide), z-score of the week-over-week change over trailing 52 weeks, after the week is closed. A "weather" placebo remains useful. No trading rule and no t>3 gate until n can be met. A stop would be required if it were ever a long (it is not, today).
- **Test:** no pre-registration until the route exists. Expected event count is an order of magnitude: about 12–15 signal weeks per 5 years (normal theory ~6.7% of ~208 usable weeks ≈ 14; O3 volume-change proxy, not Trends: 15 weeks in 5 years, 40 over 570 weeks). Holdout ~4–5. ~1,740 weeks (~33 years) for 100 events at a 5.7% weekly rate (O3). t>3 at n=14 would need about +7.1% mean net excess per week (O1). pass/fail costs are n/a until there is a rule; if scored, max(measured all-in, 0.70% RT) CEX plus 2x, with 0.04%/0.14% sensitivity only.
- **Risks:** no vintage; reverse causality is the better-supported direction; overlaps F&G.
- **Hype/pump flags:** none.
- **Safety:** not executable (no data route); not a trade rule; event count ~12–15 per 5 years (order of magnitude).
- **Verdicts:** O1 REJECT. O2 SHRINK to a descriptive permutation after a proven archive. O3 REJECT (forward-collected weekly archive only if Lead Brain wants it).

### 6. 15-minute reversal after taker flow (negative control only)
- **Summary:** In 183 Binance pairs, betting against the previous 15-minute candle has a small measurable edge, larger after aggressive taker flow. The paper itself says the edge is smaller than spot capture costs. Against the 0.70% RT floor it is about 54 times too small.
- **Sources:** Kitron and Wengrowicz, arXiv 2608.21888v1, 2026-08-22 (https://arxiv.org/abs/2608.21888; abstract and intro read; body partly read). Printed: 90% of 183 Binance pairs vs 2.7% of 187 US stocks/ETFs; gross edge peaks near 1.3 bp per trade against a 5 bp round-trip cost, "too small to clear benchmark spot capture costs"; AUC gap +0.011 (95% CI [+0.008, +0.014]) under the most conservative accounting; +0.031 as designed; frozen six-month holdout. Independent, not peer reviewed. Caveat omitted in the draft: the 183-pair universe was frozen on a **post-sample volume ranking** (survivor set) (O1, O2); within-class mean pairwise correlation is 0.54, N_eff about 1.9 (O2). Extends batch 03 signed-flow note only as context.
- **Evidence class:** measured, known-negative after costs.
- **Falsifiable rule:** not a trading candidate. If run at all, as a cost-model negative control with no pass/fail row (O3): on Coinbase (or Kraken / Binance.US) 15-minute BTC/ETH/SOL bars, not global Binance. Coinbase 15-minute candles do not carry a taker-buy volume column (O3), so the paper's taker-flow conditioning cannot be reproduced on that source without trade-level data. A maker-only variant has adverse selection (fills when price keeps falling). 15-minute cadence is not manually executable by the Owner (O1, O3).
- **Free data:** Coinbase 15m candles for a compliant control. data.binance.vision klines are global Binance and are not allowed for tradable tests.
- **Test:** optional lowest-priority control only. Gross 1.3 bp vs 70 bp floor = **54×** too small (O1, O3); even vs fees-only 4 bp RT it is below cost. pass/fail = max(measured all-in, 0.70% RT) CEX plus 2x would fail by construction; do not write a pass. Sensitivity 0.04%/0.14% only. Trade count would exceed 100; that is irrelevant.
- **Risks:** survivor universe; maker-fill adverse selection; correlation across pairs.
- **Hype/pump flags:** none.
- **Safety:** not a manual strategy; not Binance.US-executable at this cadence; no entry rule; n large but edge below cost.
- **Verdicts:** O1 REJECT. O2 REJECT. O3 REJECT (negative control only).

### 7. Exchange listing announcements on Coinbase / Binance.US (observation log only)
- **Summary:** Event studies find positive abnormal returns around exchange listings, with large differences by exchange, mostly on small, already-trading tokens, on daily data. Korean listings are in batch 01 and rejected. This is **REJECT as a trade**. An observation-only log is allowed.
- **Sources:** Ante, "Market Reaction to Exchange Listings of Cryptocurrencies", SSRN 3450301 / Blockchain Research Lab (2019): **verified by O3** against the working-paper abstract (O2 timed out on ResearchGate 335690724; I did not obtain a free full text this revision). 327 listings of 180 cryptocurrencies on 22 exchanges, +5.7% abnormal on the listing day, +9.2% over t−3 to t+3, up to 25.5% on a few exchanges; some exchanges show no effect or significant negative returns. Method: **daily** data from CoinMarketCap market averages, not exchange-specific; only cross-listings of assets already trading at least 31 days. That cannot speak to a first 1-minute close after a post. Springer, Ante & Meyer, Decisions in Economics and Finance, published 17 Mar 2021 (https://link.springer.com/article/10.1007/s10203-021-00323-0): O1 and O2 fetched the abstract (O3 timed out). 250 cross-listings of 135 ICO tokens on 22 exchanges, 6.51% on the day, 9.97% over a seven-day window, up to 34% on one exchange; **lower prior trading volume and market cap raise the listing return**, and investors use high-liquidity phases to sell around the event (O1, O2). Sample is ICO tokens; abstract gives no sample dates, so "2017–2020 style" is unconfirmed (O1). "Announcement effects in the cryptocurrency market" (ResearchGate 341117503): excerpt-only, unverified. **Removed:** ScienceDirect "Shockwaves in cryptocurrency markets" (S1544612326009293). O3 identifies it as Spanò et al., Finance Research Letters vol. 108, published 2026-06-24: **64 geopolitical, regulatory, macro and market events for six large coins, Nov 2023–Nov 2024**; it is not about listings and does not support a leakage claim here.
- **Evidence class:** measured, old, daily cross-listings of already-trading (often ICO-era) tokens. No measurement on Coinbase/Binance.US 1-minute announcement windows.
- **Falsifiable rule:** no entry rule. Observation log only (O1, O3): for each Coinbase "roadmap" post and each "now trading" post (separate event types), record announcement timestamp, 1-minute mid and Binance.US/Coinbase/Kraken top-of-book spreads, plus per-event **rug/pump fields**: depth walk at entry time, holder concentration, unlock calendar, listing type (roadmap vs now-trading; first-time US listing vs already on Binance.US/Kraken), wash-volume flags, and whether the token is executable on Binance.US at the Owner's clip (≤$10k). No orders. Under Lead Brain's keyless-public-data logger approval only. The move, if any, often happens before a manual buyer can act (O2, O3); Ante's effect is a daily window.
- **Free data:** Coinbase blog/X timestamps (not collected this run); 1-minute candles and books from Coinbase, Kraken or Binance.US (Kraken 1m only 720 recent entries, so capture forward). O1 ceiling: 136 base assets are both Coinbase USD-online and Binance.US-trading today; post-2024 eligible events are a small unmeasured fraction.
- **Test:** no entries, no pass/fail PnL. If a descriptive event study is ever scored, use max(measured all-in, 0.70% RT) CEX plus 2x, with 0.04% as sensitivity only, and report pre-announcement drift. 100+ recent US events is unlikely.
- **Risks:** front-running and roadmap leaks; thin books after the pop; manual latency; first-time listings (the large historical movers) are skipped by an "already on Binance.US" filter.
- **Hype/pump flags:** high in social media.
- **Safety:** unknown on rug/pump/liquidity unless the log fields are filled; not an entry; event count not measured (ceiling ~136 names).
- **Verdicts:** O1 REJECT as an entry. O2 REJECT (add rug/pump fields or leave rejected). O3 REJECT as a trade (observation log OK).

### 8. BTC options risk-reversal (forward-logged context only)
- **Summary:** A PhD dissertation finds that the 25-delta 90-day call-minus-put implied-volatility skew predicts BTC returns in sample, with a weaker post-January 2024 regime, no transaction-cost model, and a tiny pseudo-OOS R². It is a context field, never an entry rule, and needs forward collection.
- **Sources:** Neo Meng Hwee, "Bitcoin Options Risk-Reversal Predictability", SMU dissertation (https://ink.library.smu.edu.sg/cgi/viewcontent.cgi?article=1885&context=etd_coll). Author declaration dated **7 May 2026**; O2 reports the InK catalogue as **2026-05-01**. Saved full text re-read this revision (O2 could not script-fetch InK live; O1 and O3 grepped the same saved file). ResearchGate "State-dependent Bitcoin risk" and Liu SSRN 7619639: excerpt-only, unverified.
- **Sign convention (confirmed from the text, eq. 2):** \(RR_{\delta,\tau} = IV_{call}(\delta,\tau) - IV_{put}(\delta,\tau)\). A positive RR means calls are more expensive than puts at that delta. The baseline coefficient on RR is positive (higher RR, higher next-day BTC return). The sweep's long-when-above-median rule is the univariate form of that sign. Snapshot hour: the paper's daily observations are at 03:00 UTC (Table 4.1); Figure 4.1 / Table A.4 vary the hour, so 00:00 UTC in the draft is not shown to match.
- **Numbers, with section/table refs (saved full text):** daily Deribit data April 2021–December 2025, 1,723 observations. Table 4.3 / §4.3: univariate RR t=1.91 (not significant at 5%), R² 0.66%; coefficient rises from 0.030 to 0.385 in the 13-variable baseline, t=3.73; R² 3.01% (§4.3.1, Table 4.4). §4.8 / Table 4.9: pre-2024 (2021–2023) RR t=3.18, BF t=3.44, R² 4.58%; post-2024 (2024–2025) RR t=2.22, BF t=0.38, R² 2.80%. Table 4.10: Chow F=1.76, p=0.040 at January 2024. Table 4.11: post-sample t attenuates to **0.84 at a July 2024 cutoff**. Table 4.12: univariate expanding-window pseudo-OOS R² **0.093%**, beating the historical mean in 25 of 45 months (56%). The dissertation states it does **not** explicitly model transaction costs, slippage or market impact.
- **Evidence class:** measured in-sample, attenuating, no costs. Conflicting excerpt-only second sources unverified.
- **Falsifiable rule:** no entry rule. Forward-logged context only: a keyless daily snapshot of Deribit public BTC option summaries, under Lead Brain/the Owner approval and a terms-of-use check (O1), with the sign convention and snapshot hour pre-registered before the first sample. A trailing 365-day median means no signal for at least 365 days, then 100 more daily observations: about **15 months** (O1), not "a few months". Consecutive 24h holds overlap. If anyone ever tested a long, a stop would be required (0.5% risk).
- **Free data:** Deribit public API (O1: one `get_book_summary_by_currency` call returned 1,062 BTC option instruments with mark_iv; live only). Free history of mark IV / 25-delta 90-day RR is not verified (O1: "history not free" is likely, not confirmed). newhedge.io finer history needs sign-up (not done).
- **Test:** no trading statistic until the series exists. O3 arithmetic: t≈sqrt(R²·N) implies 1,364 days at R²=0.66% or 299 days at 3.01% to reach t>3 — not a useful horizon, and the univariate form is the weak one. If ever scored, pass/fail = max(measured all-in, 0.70% RT) CEX plus 2x; sensitivity 0.04%/0.14%. Deribit options are not a venue the Owner can trade; at most a spot filter.
- **Risks:** structural break post-2024; univariate t=1.91; no cost model; snapshot-hour sensitivity; US terms of use not checked.
- **Hype/pump flags:** none.
- **Safety:** not executable as an options trade; spot long-only only if it ever became a filter; stop required then; 0 events today; ~15 months to n=100 after warm-up.
- **Verdicts:** O1 SHRINK (read-only collection only; no backtest until data exist). O2 SHRINK (forward logging only). O3 SHRINK (forward-logged context only; never an entry).

### 9. Strategy (MSTR) weekly purchase announcements
- **Summary:** Strategy typically announces BTC purchases on Mondays. This is an event study only, no entries.
- **Sources:** Bitcoin Magazine, 2026-11-30 (https://bitcoinmagazine.com/news/strategy-mstr-adds-1195-bitcoin; excerpt; O2 verified 1,195 BTC and a $227M STRC buyback on the day it leaves MSCI). Bitcoin.com treasury-loss piece: excerpt. The Gate blog dated 2026-12-04 is **not a future-date anomaly**: at 23:00 MST on 3 Dec it was already 2026-12-04 06:00 UTC (O1, O2, O3). The flag is removed; the page was not used as evidence.
- **Evidence class:** claim (news); no event study found.
- **Falsifiable rule:** event study only. Event time = SEC EDGAR 8-K **acceptance timestamp**, not an assumed Monday 09:00 ET (announcements may leak earlier). Measure BTC return in pre-registered windows vs non-announcement Mondays. No trade rule unless a later, separate design clears the 0.70% floor with t>3. Event types are not stationary (O2: later weeks spent more on preferred than on bitcoin).
- **Free data:** SEC EDGAR 8-K filings (free; rate-limit not re-verified); Coinbase 1-hour candles. Event count: not measured.
- **Test:** event study first, no entries. If a rule is ever proposed: pass/fail = max(measured all-in, 0.70% RT) CEX plus 2x; sensitivity 0.04%/0.14%.
- **Risks:** expected news; weekend leaks; changing announcement content.
- **Hype/pump flags:** Saylor-driven narratives.
- **Safety:** event study only; no position; event count not measured.
- **Verdicts:** O1 event study first. O2 SHRINK. O3 SHRINK.

### 10. ETH/BTC relative-strength rotation (altseason filter)
- **Summary:** When ETH/BTC is above its trend, hold ETH rather than BTC. Commentary is promotional. Few switches.
- **Sources:** Yahoo Finance, Phemex, Bybit x Block Scholes, r/CryptoMarkets: claim / promotional / excerpt; Reddit scrape unsupported.
- **Evidence class:** claim; no measured out-of-sample test found.
- **Falsifiable rule:** not a tradable rule in this batch (O2, O3 REJECT). If described: each Sunday 00:00 UTC, if ETH/BTC (Coinbase ETH-USD / BTC-USD) close > 50-day mean and that mean > 200-day mean, hold ETH next week; else hold BTC. **A stop on the held leg is required** (0.5% risk, R:R ≥ 1.5); a weeks-long hold with no stop is not allowed. Benchmark: 50/50 weekly rebalanced. SOL/BTC is a variant only if pre-registered and counted in Holm.
- **Free data:** Coinbase daily candles for BTC, ETH, SOL. History length: not measured per asset.
- **Test:** O2 recon: 550 Sundays since 2016-05-22, 48 switches, 24 rotations into ETH (about 1–4 per year), far below 100. pass/fail = max(measured all-in, 0.70% RT) CEX plus 2x if ever scored; sensitivity 0.04%/0.14%. Circular-shift placebo.
- **Risks:** few switches; altseason hype; ETH underperformance vs just holding BTC.
- **Hype/pump flags:** high.
- **Safety:** Binance.US executable for ETH and BTC; long-only; stop must be specified (was missing); event count 24 ETH entries / 48 switches (O2).
- **Verdicts:** O1 cannot reach the gate. O2 REJECT. O3 REJECT.

### 11. Rebound after liquidation-cascade days (price-only proxy)
- **Summary:** After a forced-liquidation spike, price may overshoot. The free version uses a price and volume proxy. As written it was a falling-knife entry with "no stop-loss tuning", which is **not allowed**.
- **Sources:** Kaiko "Bitcoin Below $70K" (excerpt; date not captured; 10 bp depth $38M in Sep 2025 to $14M). CoinGlass is paid for history. Extends batch 03 liquidation-bursts as a veto topic, not a new entry.
- **Evidence class:** claim; no return test.
- **Falsifiable rule:** not an entry. "No stop = not allowed" (O1, O3). If a proxy is logged, use Coinbase, Kraken or Binance.US 1-hour bars only (**not** global Binance klines). Trigger language from the draft (1-hour return at or below the trailing 90-day 1st percentile and volume ≥ 3× the trailing 24-hour median) may be used as a veto or a descriptive tag. Any long would need a pre-registered stop (0.5% risk, R:R ≥ 1.5) before it could even be discussed; that is not proposed here.
- **Free data:** Coinbase 1-hour candles (compliant). Liquidation history is not free (CoinGlass API from $29/month).
- **Test:** do not test as an entry. If a veto is scored, compare slippage and drawdown, not a return t-stat. Costs if ever needed: max(measured all-in, 0.70% RT) CEX plus 2x; sensitivity 0.04%/0.14%.
- **Risks:** catching a falling knife; clustered crash days; thin weekend books (batch 01).
- **Hype/pump flags:** "buy the cascade" posts.
- **Safety:** not allowed as a buy without a stop; executable only on compliant venues; event count not measured.
- **Verdicts:** O1 no stop = not allowed. O2 REJECT as an entry. O3 REJECT.

### 12. Hash Ribbons miner-capitulation buy signal
- **Summary:** When the 30-day hashrate average climbs back above the 60-day after capitulation, some pages treat it as a buy. Recent cycles disagree, and the event count is tiny.
- **Sources:** Axel Adler Jr (excerpt: worked 2018–2023; in 2025–2026 price kept falling after recoveries; Jan 6–Feb 25 2026 capitulation 51 days, BTC $67,485 at end, +10% at +90d, +16% at +180d). LookIntoBitcoin / Charles Edwards: promotional ("possibly the most powerful Bitcoin buy signal ever"). Binance Square: promotional, incomplete count.
- **Evidence class:** claim / descriptive (a handful of events).
- **Falsifiable rule:** not a tradable rule. Regime tag at most. The draft's 90-day hold had **no stop**; a 90-day hold without a stop is not allowed. Event count is single-digit to low tens (not measured independently this revision; O2 and the draft already say the 100+ gate cannot be met).
- **Free data:** mempool.space `GET Hashrate` (https://mempool.space/docs/api/rest; HTTP 429 on excess, numeric limit not stated). History length: not measured.
- **Test:** descriptive only. If anyone scored holds: max(measured all-in, 0.70% RT) CEX plus 2x; sensitivity 0.04%/0.14%.
- **Risks:** tiny sample; 2025–26 failures on the cited page; hashrate now mixed with other energy demand (not measured).
- **Hype/pump flags:** high.
- **Safety:** not a trade rule; n too small; stop was missing on the 90-day hold.
- **Verdicts:** O1 regime tag at most. O2 REJECT. O3 REJECT as a rule.


### 13. Chain-level DEX volume and fees as a SOL demand regime
- **Summary:** Rising Solana DEX volume may precede SOL strength. No return test was found. Graduation-rate figures conflict (0.26% vs 1.08%).
- **Sources:** DefiLlama, WuBlockchain, Dune, Bitget Academy: claim / tweet / dashboard / exchange marketing. Excerpt-only except DefiLlama API docs.
- **Evidence class:** claim.
- **Falsifiable rule:** not a tradable rule (O2, O3 REJECT). A 7-day hold with no stop is not allowed. Memecoin launchpad metrics are not tradable on Binance.US. If volume is logged as context: 7-day change in Solana DEX volume (DefiLlama), with a stop required on any SOL long.
- **Free data:** DefiLlama free API (path to confirm live). Dune viewing is free; API needs a key (not verified).
- **Test:** do not test as an entry. If scored: pass/fail = max(measured all-in, 0.70% RT) CEX plus 2x; sensitivity 0.04%/0.18% (SOL). Placebo: ETH-chain volume on SOL.
- **Risks:** volume follows price; conflicting graduation-rate definitions.
- **Hype/pump flags:** memecoin launchpad promotion.
- **Safety:** SOL is Binance.US executable; stop was missing; not a trade rule.
- **Verdicts:** O1 sources are marketing. O2 REJECT. O3 REJECT.

### 14. Short-term-holder cost basis / proximity cost-basis regime (Glassnode)
- **Summary:** Glassnode argues BTC's behaviour depends on whether price is above the average cost of recent buyers. Proximity metrics are behind a login.
- **Sources:** Glassnode Research proximity CBD article (read in full, images dated 2026-10): vendor in-sample regressions; Proximity Premium "significant at the 1% level for both BTC and ETH"; no sample period, trade rule, costs or out-of-sample test in the parts read. Week On-chain excerpts. Vendor promotes AlphaLab.
- **Evidence class:** measured by the vendor; not independently testable here.
- **Falsifiable rule:** blocked until a free source for STH cost basis is confirmed. O1 called `api.glassnode.com/v1/metrics/indicators/sopr` unauthenticated: HTTP 401.
- **Free data:** none confirmed. No sign-ups made.
- **Test:** blocked. If data appear: pass/fail = max(measured all-in, 0.70% RT) CEX plus 2x; sensitivity 0.04%/0.14%.
- **Risks:** vendor definitions; login wall.
- **Hype/pump flags:** vendor-product promotion.
- **Safety:** data blocked; not executable; event count n/a.
- **Verdicts:** O1 blocked. O2 NOT TESTABLE (REJECT until data). O3 REJECT until data exists.

### 15. Crowd-euphoria veto (Santiment social data, Reddit threads)
- **Summary:** Santiment reads extreme crowd optimism as a warning. Free-tier history is unverified; Reddit is not scrapeable (Firecrawl 403).
- **Sources:** Santiment Insights, 2026 dates (excerpts): "historically precedes" without a sample or n.
- **Evidence class:** claim.
- **Falsifiable rule:** blocked on data. If data appear, a **veto-only** test is acceptable (O3): block new BTC longs when the bullish-to-bearish ratio is above a pre-registered percentile. No entry signal.
- **Free data:** not verified. Reddit Firecrawl `unsupported_site`.
- **Test:** blocked. If later: t>3 on the difference in means; Holm over thresholds.
- **Risks:** vendor metric changes.
- **Hype/pump flags:** moderate.
- **Safety:** data blocked; veto-only if ever testable.
- **Verdicts:** O1 blocked. O2 NOT TESTABLE. O3 REJECT until data exists.

### 16. Hyperliquid whale net-positioning
- **Summary:** Large Hyperliquid accounts' long/short ratio is widely reported. No return test, no stable whale definition, no free history.
- **Sources:** Crypto Briefing 2026-11-07, KuCoin 2026-10-17, Binance Square 2026-10-29, CoinGlass live snapshot: news claims. Extends batch 02 smart-money copy-following (already rejected there).
- **Evidence class:** claim.
- **Falsifiable rule:** not a tradable rule (O2, O3 REJECT). The draft's 7-day long had **no stop**. Perp venue is not US-accessible for trading (data-read only). Per-address whale history raises wallet/person linkage risk already flagged in batch 02 (O3). Aggregate public data logging is allowed only under logger approval, with a stop specified if it ever became a long.
- **Free data:** CoinGlass history is paid; Hyperliquid public info API can be collected forward (docs not fully verified).
- **Test:** do not test as an entry. If logged: no pass/fail PnL. If anyone scored a long: pass/fail = max(measured all-in, 0.70% RT) CEX plus 2x; sensitivity 0.04%/0.14%.
- **Risks:** definition drift; no history; linkage risk.
- **Hype/pump flags:** high.
- **Safety:** not executable on a US spot venue as a perp copy; stop was missing; no history.
- **Verdicts:** O1 forward collection only. O2 REJECT. O3 REJECT.

### 17. Order-book depth regime as an entry veto
- **Summary:** Thin books amplify cascades. Skipping or shrinking entries when depth is in the bottom of its own range can only tighten, never loosen.
- **Sources:** Kaiko depth figures (excerpt; date not captured; 10 bp depth $38M to $14M; 100 bp BTC depth $631.1M in another undated snapshot). No return test required for a veto.
- **Evidence class:** measured vendor depth statistics, no return claim.
- **Falsifiable rule (veto only):** forward-log depth within 10 bps of mid on **Binance.US public book first**, Coinbase second (O2, O3; the draft proposed Coinbase only). Clip size ≤ $10k (the Owner's clip; the draft's 1 BTC test is about $50k+ at recent prices and is too large, O3). Freeze the 30-day 10th percentile threshold and the clip size **before** collecting. Veto or shrink new entries when depth is below that threshold. Falsifier: realized slippage vs mid on a clip-sized walk of the book is higher in vetoed periods than in unvetoed periods. 4–8 weeks is a proposal, not a measurement. Reuse the Backtester's spread logger / pulse logger rather than a third one (O2). Must fall under Lead Brain's keyless public logger approval; no accounts, funds or orders. Hash the plan before the first snapshot.
- **Free data:** Binance.US and Coinbase public order-book endpoints (live only; no history). Kaiko history is paid.
- **Test:** veto/cost test, not a return t-stat. No 0.04% RT primary cost line. Sensitivity rows if needed: 0.04%/0.14%/0.18%.
- **Risks:** short collection history; thinness correlates with weekends (batch 01).
- **Hype/pump flags:** none.
- **Safety:** veto only (can only tighten); Binance.US executable by construction; no directional position; event count to be collected.
- **Verdicts:** O1 safe (veto only). O2 ACCEPT (veto only). O3 ACCEPT (veto only). The only ACCEPT in the top of the batch, and it is a veto.

### 18. Polymarket short-horizon crypto odds as a lead indicator
- **Summary:** Polymarket lists short-horizon BTC up/down markets. No study of whether odds lead spot was found. Thresholds in the draft were placeholders.
- **Sources:** Polymarket pages and DepthFeed: excerpts, no measurement.
- **Evidence class:** none.
- **Falsifiable rule:** not a trade rule (all three Overseers, O2/O3 REJECT). Data read only; no accounts or trading. A 1-hour hold cannot clear a 0.70% floor (O1).
- **Free data:** Polymarket public pages; API and history not verified.
- **Test:** do not test as an entry. If a lead-lag correlation is logged, it is descriptive.
- **Risks:** likely contemporaneous with spot.
- **Hype/pump flags:** moderate.
- **Safety:** no position; no evidence; API unverified.
- **Verdicts:** O1 placeholders, no evidence. O2 REJECT. O3 REJECT.

### 19. Fear & Greed extremes as a spread/cost-model flag
- **Summary:** A paper asked whether bid-ask-like spreads are wider in extreme fear and extreme greed. The version cited in the draft (v2) is superseded.
- **Sources:** arXiv 2602.07018 **v4**, 2026-09-13 (https://arxiv.org/abs/2602.07018v4 and https://arxiv.org/html/2602.07018v4; title: "Does Crypto Sentiment Extremity Widen Estimated Spreads? Evidence Depends on the Specification"; HTML read this revision). Sample 2,896 BTC/USDT observations, 21 Feb 2018–29 Jan 2026. Unconditional extreme-minus-neutral gap 61.99 bp; after close-to-close realised-volatility-quintile demeaning, 24.79 bp, and none of the five quintile contrasts survives Holm. With quadratic realised-volatility and strictly lagged momentum controls, the HAC estimate is **11.81 bp (95% CI [−2.31, 25.93], p=.101)**. A fixed non-parametric stratification gives 20.44 bp (p=.0195 under circular shifts). The authors conclude a "descriptive, specification-dependent association" that does **"not establish a stable or causal liquidity premium."** They state that an earlier manuscript had audit defects (a momentum paragraph analysed Parkinson volatility rather than spreads; reported Cohen's d used an unweighted average of group variances) and that prior alternative-spread rows and quote-validation claims were **withdrawn**. The outcome is a daily high–low spread estimate (Corwin-Schultz style) on BTC/USDT, not a quoted bid-ask spread. **v2 numbers must not be used:** Cohen's d 0.21 / 0.40, Granger F=211, placebo p<0.0001, 85% DVOL concordance (confirmed present in v2 by O3). F&G composition is in item 4. At the 0.70% floor a spread multiplier is largely moot for BTC/ETH/SOL quoted spreads of 0.58–2.96 bp in one fees.md snapshot (O3).
- **Evidence class:** measured, but v4 does not support a stable premium (p=.101 in the HAC specification).
- **Falsifiable rule:** allowed only as a cost multiplier of **at least 1** (can only tighten, O3). Log F&G bucket against the Backtester's own measured p90 spread (item 17 logger). Do not assume a widening from v2.
- **Free data:** alternative.me F&G plus forward-collected Coinbase and Binance.US top-of-book (live endpoints, no history).
- **Test:** compare measured spreads by F&G bucket over a pre-registered collection window. No entry rule. Sensitivity rows n/a except as a column in the cost model.
- **Risks:** specification dependence; high-low estimator ≠ quoted spread; volatility confound.
- **Hype/pump flags:** none.
- **Safety:** cost-model only (can only tighten); no position.
- **Verdicts:** O1 safe (can only make costs stricter; O1 did not re-read v4). O2 SHRINK. O3 SHRINK.

---

## Free datasets catalog
Only facts printed on pages read this run or verified by a named Overseer; "not verified" means the page was not read or did not state it. Pages marked (excerpt) were seen as search snippets only.

| Source | What | Endpoint / access | History | Rate limit | License / notes |
|---|---|---|---|---|---|
| Coinbase Exchange (public market data) | candles, trades, order book for BTC-USD, ETH-USD, SOL-USD | market-data APIs are public (https://docs.cdp.coinbase.com/exchange/docs/rate-limits) | BTC-USD from 2015-07-20 (O1: 4,156 days) | numeric limit not captured on the page read | docs page read; terms not captured. Compliant tradable venue |
| Kraken REST OHLC | OHLC candles | `https://api.kraken.com/0/public/OHLC?interval=1` | only the 720 most recent entries | not captured | forward-capture needed for long history. Compliant venue |
| Binance.US public market data | US-compliant candles, book, 24h tickers | exchange endpoints used by O1 (exchangeInfo, ticker/24hr, bookTicker) | not measured in this file | not captured | **preferred tradable venue for the Owner**. Depth walks required off BTC/ETH/SOL |
| Binance public data (global) | spot and futures klines, aggTrades as zip files | https://data.binance.vision, https://github.com/binance/binance-public-data | all symbols; daily files next day, monthly on the first Monday | file downloads, limit not stated | .CHECKSUM files. **Not a tradable source** for tests in this batch; descriptive reconstruction only (e.g. vendor premium). US IP restrictions not verified |
| alternative.me Fear & Greed | daily index | `https://api.alternative.me/fng/?limit=0` | from Feb 2018; O1/O3: 3,225 points to 2026-12-04, a few gaps | not stated | attribution required; composition in item 4. Archive daily for vintages |
| DefiLlama free API | TVL, fees, dexs, stablecoins, prices | free hosts include `stablecoins.llama.fi`; aggregate chart `https://stablecoins.llama.fi/stablecoincharts/all` | O3: 3,291 points 2017-11-29 to 2026-12-02, no gaps | free hosts return 429; number not stated | no key; series is unvintaged (today's token list rewritten backward). Archive pulls |
| DexScreener API | pairs, token profiles, boosts, search | https://docs.dexscreener.com/api/reference (excerpt) | live and recent only, not measured | 60/min profiles and boosts, 300/min pairs, tokens, search (excerpt) | no key stated; terms not captured |
| CoinGecko Demo | prices, OHLC | https://www.coingecko.com/en/api (excerpt) | 1 year of daily/hourly per a third-party comparison (not confirmed on CoinGecko) | 100/min and 10,000/month (CoinGecko page); an older post says 30/min: sources conflict | attribution required on Demo |
| Messari free tier | assets and metrics | third-party table (excerpt) | limited | 200/min, key required | not verified on Messari |
| mempool.space | BTC hashrate, difficulty, blocks | https://mempool.space/docs/api/rest | not measured | HTTP 429, numeric limit not stated | public; enterprise sponsorship for higher limits |
| Farside Investors | daily US spot BTC ETF flows | https://farside.co.uk/btc/ | Nov 16, 2026 onward in the portion read; full history not measured | HTML page, no API found | also used in batch 01 |
| CoinGlass | funding, OI, liquidations | web pages free to view; API paid | API history by plan | Hobbyist $29/month, 30 req/min; no free API tier found | free historical liquidation data not found |
| Birdeye / Jupiter | Solana token data and prices | docs excerpts | not measured | not captured | API keys required in examples; no sign-up made |
| Deribit public API | options chains, mark IV | https://docs.deribit.com/ (excerpt); O1 live book-summary call worked | live snapshot; free history of 25-delta RR **not verified** | not verified | forward collection only, under terms/logger approval |
| Hyperliquid info API | candles, funding, trades, book | provider list; docs not fully read | candles 1m to 1M per provider text | not verified | data-read only; not a US trading venue |
| Polymarket | crypto up/down odds | https://polymarket.com/crypto (excerpt) | not verified | not verified | data read only; no trading or account |
| Google Trends | search interest | official API alpha-only; pytrends archived 2025-04-17; Firecrawl got no data | weekly 5-year windows typical | not usable here | route blocked; no free vintage |
| SEC EDGAR | 8-K filings (Strategy purchases) | https://www.sec.gov (not re-read) | full | not verified | free public; use acceptance timestamps |
| Dune public dashboards | pump.fun and launchpad stats | e.g. https://dune.com/franciscomoney/pumpfun2024data (excerpt) | not measured | API needs a key (not verified) | viewing is free; do not sign up |
| Token Unlocks / DefiLlama unlocks | vesting schedules | tokenomist.ai, defillama.com/unlocks (excerpt) | not measured | not verified | covered in batch 01 |
| Santiment / Glassnode / CryptoQuant Studio | sentiment and on-chain metrics | research posts often free; Studio/charts need sign-in | free-tier history not verified | Glassnode SOPR unauthenticated = HTTP 401 (O1) | no sign-ups made |

## Proposed recurring sweep
Credit costs used in the original draft: each `firecrawl_search` showed `creditsUsed: 2`, each `firecrawl_scrape` showed `creditsUsed: 1`. Budgets are estimates. The original sweep used 34 searches (68 credits) and 12 successful scrapes (12 credits), about 80 credits.

**Daily (about 0 Firecrawl credits; direct REST by the Backtester/ops, plus optional 3 scrapes = 3 credits)**
- alternative.me Fear & Greed (archive the daily stamp), DefiLlama `stablecoincharts/all` (archive raw JSON with sha256), Coinbase and Binance.US 1-hour BTC/ETH/SOL candles and books (item 17/19 logger), mempool.space hashrate, optional Farside ETF page.
- Look for: new daily values only; point-in-time archives. No narrative reading. No global Binance as a tradable series.

**Weekly (about 29-35 credits: ~12 searches × 2 + ~5 scrapes)**
- Glassnode "The Week On-chain", Santiment weekly, CryptoQuant insights, Kaiko resources, arXiv q-fin and SSRN, news stories that cite data, Reddit via search excerpts only (scrape unsupported), Dune/DefiLlama Solana volume, Hyperliquid whale headlines.
- Look for: measured studies and new free datasets, not trade ideas from headlines.

**Monthly (about 12 credits)**
- Binance Research "Monthly Market Insights" (about the 10th), Coinbase Institutional, Kraken Intelligence, Nansen reports, Philadelphia Fed and SSRN working papers.

**Quarterly:** Kaiko exchange ranking.

## Sources noted but not mined into an entry
- Philadelphia Fed WP 26-42, "How Do Large, Sophisticated Cryptocurrency Trades Impact Broader DeFi Market Dynamics?" (https://www.philadelphiafed.org/-/media/frbp/assets/working-papers/2026/wp26-42.pdf; excerpt only). Candidate for a batch 02 follow-up.
- Binance Research Monthly Market Insight, Nov 2026 (dated 2026-11-10): macro narrative; macro days are batch 01.
- Coinbase Institutional 2026 outlook, Kraken research hub, TRM 2026 crime report: no testable rule extracted.
- r/algotrading "416 strategies" post: Firecrawl cannot scrape Reddit; excerpt only.

## Needs Backup Researcher (blocked or not completed)
- Reddit threads (Firecrawl `unsupported_site` 403): https://www.reddit.com/r/algotrading/comments/1wvj596/i_generated_hundreds_of_crypto_trading_strategies/, https://www.reddit.com/r/algotrading/comments/1y038ek/i_think_i_made_it_ama/, https://www.reddit.com/r/CryptoMarkets/comments/1tm2sxs/btc_dominance_is_58_and_altseason_is_still_the/, https://www.reddit.com/r/CryptoCurrency/comments/1bb963s/dca_strategy_using_the_fear_greed_index/, r/wallstreetbets crypto threads.
- Glassnode Studio and STH cost-basis (login; SOPR 401): item 14.
- CryptoQuant chart page (sign-in): https://cryptoquant.com/asset/btc/chart/market-data/coinbase-premium-index.
- Santiment free-tier limits and history: item 15.
- Google Trends retrieval route: blocked (item 5).
- DexScreener pair pages JS-rendered; use the API.
- Birdeye and Jupiter free-key terms.
- Deribit historical mark IV, Hyperliquid info docs, Polymarket API, SEC EDGAR fair-access policy, Coinbase Exchange numeric rate limits.
- Not attempted in the original sweep: Messari, Velo, Laevitas, Arkham posts, full-text news stories, Binance Research full PDF.

## Sources Overseer 2 could not open, and what was done this revision
- **SSRN 4407405** (Johnson, F&G usefulness): O2 fetch timed out. Abstract is freely readable (O1 and this revision). Full PDF not obtained. Abstract used as negative evidence only.
- **ResearchGate 335690724** (Ante listing event study): O2 timed out. O3 verified the same study via SSRN 3450301 / Blockchain Research Lab abstract (327 listings, 5.7%/9.2%). Full PDF not obtained this revision.
- **Urquhart, ScienceDirect S016517651830065X:** O2 timed out. Still excerpt-only; not opened this revision.
- **ScienceDirect S1544612326009293** ("Shockwaves"): O2 timed out. O3 identified it as Spanò et al., FRL vol. 108, 2026-06-24, a 64-event global-events paper, **not** a listings study. Removed as a listings-leakage source.
- **SMU dissertation body:** O2 could not script-fetch InK. The full text was already saved from an earlier scrape (`batch-07-sweep-data/smu-rr-dissertation-full.md`) and was re-read this revision for sign convention and table/section references (items 8). Author declaration 7 May 2026; O2 reports InK catalogue 2026-05-01.

Excerpt-only top-8 sources that remain unconfirmed against a full page are listed in O3's fix 11 and are still marked excerpt-only in the entries above.
## File freeze
- Frozen: 2026-12-03 11:15 PM MST (America/Denver)
- sha256 of all bytes above this section: `8c8260624686710660a60c01d0f7d753b11ac1ef047908c3bcdfbd153f982d90`
- No further edits to this file. Later Overseer comments go in a dated amendment beside it, not in this file.
