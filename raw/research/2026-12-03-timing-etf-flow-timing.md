# Timing idea 3: Spot BTC/ETH ETF flow timing (US market hours, daily flow reports, 4pm ET effects)

- **Date:** 2026-12-03
- **Topic:** Common crypto trading timings, batch 1, idea 3 of 6
- **Status:** revised-after-overseer-review
- **Author:** Crypto Researcher (for the Owner)
- **Evidence strength (overall):** MODERATE that BTC *activity* (volume/volatility) is anchored to the 15:00-16:00 ET ETF-valuation window; WEAK that daily ETF flows are a usable *leading* signal for price (the evidence I found says price leads flows). ETH-ETF-specific timing evidence: not found in this pass.
- NY 16:00 = 21:00 UTC (EST, until mid-March 2027) = 14:00 in Denver (MST).

## 1. Plain-English summary

US spot Bitcoin ETFs trade only during US exchange hours and value their holdings once a day at 16:00 New York time; the largest funds settle against a CME CF benchmark computed over 15:00-16:00 ET. A 2026 journal paper finds Bitcoin's intraday trading activity concentrates around that window and that the concentration is stronger after the ETFs launched in January 2024 (the daylight-saving interaction coefficient is -0.13 pre-launch vs -0.40 pooled across periods). But the same paper finds hour of day does not predict return direction. On flows as a signal: an early (2024) paper reports a strong level relationship between cumulative ETF flows and BTC price, while the DWF Labs primary study (2026-10-22) finds price usually moves first: flows correlate 0.54 with BTC's prior five-day return and 0.03 with the next five days. The current market is a live case: record November outflows and a ten-session outflow streak totalling $4.18 billion (17 Nov to 1 Dec, Bitfinex). The $314.4 million figure is the 1 Dec single-day net outflow (IBIT −$398.4 million plus the other 11 funds +$84.0 million), not the streak total. Glassnode and Bitfinex both treat the basis-unwind share as an upper bound — write "up to ~40%," not as a measured share. Do not cite Decrypt's sub-head ("roughly 40% of the record ETF outflows reflects hedge funds unwinding").

Daily flow numbers are published after the US close (flows are by US trading date; no weekend or US-holiday prints), so any "trade the flow number" idea is a next-session idea, not an intraday one. I did not measure the exact publication time of the aggregators.

## 2. Sources (with publication dates)

| # | Source | Date | Type |
|---|---|---|---|
| E1 | Schmidt & Kraft, "Trading to the fixing...", Finance Research Letters vol 113, 110932. https://www.sciencedirect.com/science/article/pii/S1544612326014601 DOI 10.1016/j.frl.2026.110932 | Online 2026-10-13 (DOI/DeepDyve); Dec 2026 is the issue date. I previously dated this 2026-12-01. | Peer-reviewed |
| E2 | Mazur & Polyzos, "Spot Bitcoin ETFs: The Effect of Fund Flows on Bitcoin Price Formation", Journal of Alternative Investments vol 27 issue 4, pp 110-123 (2025), DOI 10.3905/jai.2025.1.239. SSRN 5452994 (written 2024-05-01, posted 2025-09-24). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5452994 | Written 2024-05-01; published 2025 in JAI (I previously labelled this a working paper). Early sample, weeks after launch. | Peer-reviewed journal (early sample) |
| E3 | DWF Labs Research, "Do ETF Flows Predict Where Bitcoin Goes Next?" https://www.dwf-labs.com/research/do-etf-flows-predict-where-bitcoin-goes-next | 2026-10-22 | Primary study (market maker; disclosed). Also reported by Todd Shriber, The Motley Fool via Yahoo Finance, 2026-10-26, https://finance.yahoo.com/markets/crypto/articles/bitcoin-etf-flows-really-predict-030700297.html |
| E4 | Decrypt, "The Record Bitcoin ETF Exodus Isn't Entirely What It Looks Like, Analysts Say". https://decrypt.co/384446/record-bitcoin-etf-exodus-isnt-entirely-what-it-looks-like-analysts | 2026-12-02 | News summarizing two research desks. Use the body, not the sub-head. Secondary for November $6.2B vs June $4.51B and the ~$59,900 price print. |
| E4a | Glassnode, "Fear at the Floor" (The Week Onchain, Week 48, 2026). https://research.glassnode.com/the-week-onchain-week-48-2026/ (saved: `sources/2026-12-03-backup-glassnode-woc-week-48-2026.md`) | Published 2026-12-01 16:35:53 UTC (09:35 Denver MST) | Primary. Basis-unwind wording and average-holder figure. |
| E4b | Bitfinex Alpha, "Bitcoin's Range Holds Ahead of Two Major Tests". https://blog.bitfinex.com/bitfinex-alpha/bitcoins-range-holds-ahead-of-two-major-tests/ (saved: `sources/2026-12-03-backup-bitfinex-alpha-2026-12-02.txt`) | 02 December 2026 | Primary. 10-session streak total, 1 Dec issuer split, CFTC short-reduction window and counts. |
| E5 | CoinGlass Bitcoin ETF flows table. https://www.coinglass.com/etf/bitcoin ; CoinStats ETF tracker https://coinstats.app/etf/bitcoin/ ; Farside https://farside.co.uk/btc/ | Snapshots 2026-12-03 | Data aggregators. Intraday / same-day rows are preliminary and get revised after the US close. |
| E6 | My Coinbase BTC-USD hourly-volume sanity check (see idea 1, S10). | 2026-12-03 | Own measurement |

(E4 URL is now the Decrypt original, above.)

## 3. Evidence, classed

### (a) Measured results

- **E1:** Five-minute BTC data 2020-2026. Spot BTC ETFs "value their holdings once a day, at 16:00 New York time"; the largest funds settle against the CME CF Bitcoin Reference Rate - New York, calculated over 15:00-16:00 ET (the paper cites CF Benchmarks 2026). Volume concentrates in a New York-clock window; the winter 20:00 UTC fixing hour "loses most of its volume premium" when NY moves to daylight time. Interaction -0.13 pre-launch vs -0.40 pooled (difference p < 0.001); post-ETF Bitstamp 5-minute sample 2024-01-11 to 2026-06-30 gives a 20:00 UTC x DST coefficient of -0.403 (SE 0.047, 259,776 observations). Gradual strengthening (placebo break dates weaker the later the false date), replicated on a second exchange. Hour of day does NOT predict return direction.
- **E2:** Early sample of the US spot ETFs, now published in the Journal of Alternative Investments (2025); the early-sample and levels-regression cautions still stand. Findings listed by the authors: daily capital flows to the new ETFs exceed $500 million, roughly 10,000 BTC, and exceed mining production by a factor of 5; net ETF flows are "a strong positive predictor of bitcoin price levels with the R-squared of 95%"; **most bitcoin price changes occur outside ETF trading hours**; an increase in BTC price leads to abnormal ETF trading volume; ETF inflows correlate with gold-ETF outflows. *My caution (inference):* an R-squared of 95% on price *levels* with trending series is typical of spurious-regression artifacts; "price leads volume" in the same abstract points the same way.
- **E4 / E4a / E4b (current conditions; primaries now read):** Bitfinex: ten consecutive net-outflow sessions from 17 November to 1 December totalling **$4.18 billion**, the largest 10-session outflow since launch; IBIT $3.59 billion of that total (86%), though it holds about 61% of ETF-held bitcoin. On 1 December, IBIT recorded net outflows of **$398.4 million** while the other 11 funds combined took in **$84.0 million** — net **−$314.4 million** for that single day (arithmetic checks: 398.4 − 84.0 = 314.4). That $314.4 million is a one-day net, not the streak total. Decrypt's body says the 10-day streak "hitting $314.4 million on Dec. 1"; that wording is easy to misread as a streak total and should not be used that way. November ~$6.2 billion vs a prior high of $4.51 billion in June is in Decrypt only, not in the Glassnode or Bitfinex texts I have. Decrypt: Bitcoin around $59,900 on Tuesday, down roughly 25% over the month. Bitfinex: November closed at $59,610, down 23.2% on the month. Glassnode (section "Selling Without a View"): "The shorts closed since early October add up to around 40% of the coins the ETFs lost over the same weeks. **Up to that share of the outflow could be this trade unwinding.**" Glassnode does not give the dollar/BTC amounts or exact start/end dates behind the 40% (window only "since early October" / "the same weeks"). Bitfinex, citing CFTC data: leveraged funds cut CME bitcoin-futures shorts from **65,900 BTC on 6 October to 30,000 BTC on 24 November**, "the smallest since March 2023. That reduction of **35,900 BTC** is equal to about 41 percent of the **86,700 BTC** that left the ETFs over the same period. **Not every closed short was part of a basis trade, so 41 percent is an upper estimate.**" (35,900 / 86,700 ≈ 41.4%.) Write "**up to ~40%**," not as a measured share. Do not cite Decrypt's sub-head ("Glassnode and Bitfinex each estimate that roughly 40% of the record ETF outflows reflects hedge funds unwinding a market-neutral basis trade"). Glassnode: CME open interest "has fallen to the lowest since November 2023"; Bitfinex: "has fallen to 84,800 BTC, the lowest level since October 2023." DWF, over a different window, estimates that about a fifth of ETF flow appears to be hedged through the CME basis trade. Glassnode: average ETF holder is about 25% under water (confirmed in the primary). Bitfinex: "Realised losses totalled $8.1 billion in the seven days to 1 December."
- **E5:** CoinGlass table (updated Dec 3, 8:35 PM, timezone not stated) lists one row per US trading day (2026-12-03, 12-02, 12-01, 11-30, 11-27 ...), none for weekends or the Thanksgiving holiday; its Dec 3 daily total net flow is -$295.20M (-5.01K BTC) and Dec 2 is +3.19K BTC (the day the streak ended per a Yahoo Finance item dated Dec 3 titled "Bitcoin ETFs finally get a deposit after 10 days of outflows"). CoinStats shows -$423.5M on Nov 30 and -$6.2B over the last month. Different aggregators carry slightly different day assignments and BTC/USD conversions, so reconcile before backtesting. The 2026-12-03 CoinGlass row (updated "Dec 3, 8:35 PM", timezone unstated) is preliminary: a same-day flow print cannot be final before the US cash close, and other aggregators have revised early on-chain estimates after the close (a secondary report of a Dec 2 flip from a large estimated outflow to a final inflow). Treat same-day aggregator rows as unverified until they settle.
- **E6:** On Coinbase BTC-USD over 2026-11-06 to 2026-12-04, the 20:00 UTC bar (15:00-16:00 ET) ran 1.29x average hourly volume, similar to 17:00 UTC (1.30x) and below the 14:00-15:00 UTC peak (2.06x-2.31x). A 28-day Coinbase-only window; weaker than E1's multi-year 5-minute evidence.

### (b) Claims and anecdotes

- **E3 (DWF primary, now read):** sample is daily net flows for all US spot Bitcoin ETFs vs Coinbase BTC prices, 2024-01-11 to 2026-10-16 (694 trading days). Key measured results: same-day flow/price correlation 0.41; flows correlate 0.54 with BTC's prior five-day return and 0.03 with the next five days ("price usually moves first"); a 7% fall from the 20-day high flips average daily flows from about +$74m to −$72m within a week (19 of 24 cases); net outflows in 7 of 8 falls of 15% or more, and in 5 of 8 sell-offs the last five trading days before the bottom had the biggest outflows; IBIT daily flow correlates 0.08 with next-day return and 0.04 with the next five days, "the same as the ETF complex as a whole." DWF also writes that "about a fifth of ETF flow appears to be hedged through the CME basis trade" and that accounting for it does not change the conclusions. DWF Labs is a market maker; the page discloses this. The Motley Fool paraphrase matches these figures.
- E4 itself includes opinion: "some analysts" say Bitcoin "looks like a market near a bottom"; Coinbase's CEO said it had "probably" bottomed. These are sentiment claims, not measurements.
- Folklore not sourced here: "flows reported next morning move Asia open", "4pm ET close dump/pump". I found no measured study of an after-4pm-ET return pattern in this pass.

### (c) Simulated / backtest / screenshot profits

- None found for ETF-flow timing strategies in this pass. (Any social-media "ETF flow + funding" screenshots would belong here; none were collected.)

## 4. How to test with our data

**Test 3A: Fixing-window activity (replication, cheap).**
- Data: Coinbase and Kraken BTC/ETH 5-minute candles 2022-2026 (volume, absolute returns). 
- Method: NY-time hour-of-day dummies, post-2024-01-11 interaction, DST interaction as in E1; repeat for ETH, but look up ETH spot-ETF launch dates from issuer filings first (not verified here).
- Output: whether 15:00-16:00 ET is a measurable liquidity/volatility window on our venues, and the size of the effect in basis points of slippage.

**Test 3B: Flow to next-session return (lead/lag).**
- Data: daily net flow series (Farside or CoinGlass export; verify against issuer-level figures), BTC daily and intraday returns (Coinbase/Kraken).
- Method: (i) regress next-day BTC return (from 00:00 UTC after the flow print) on today's flow *controlling for today's return* (E2/E3 imply price leads flows); (ii) Granger/lead-lag at lags 1-5 trading days; (iii) normalize flow by AUM or prior-week average; (iv) separate "basis-trade unwind" regimes, e.g. dates when CME OI is falling (needs CME OI data; not in our connectors today).
- Pass criterion: coefficient on flow remains significant after controlling for same-day return and after Newey-West errors, in an out-of-sample split (e.g. fit on 2024, test 2025-2026).

**Test 3C: After-close drift (the "4pm ET" effect).** Compare mean BTC returns for 16:00 ET to next 09:30 ET vs 09:30-16:00 ET (US-hours returns vs off-hours returns), split by weekday. E2 says most price changes occur outside ETF hours; test whether that is just a restatement of 15 of 24 hours being outside the window.

## 5. Risks and ways it breaks

- **Price leads flow, so flows are late:** E2 and E3 both say price moves precede flows; a flow signal published after the close mostly repeats the day's price.
- **Mixed motives in flows:** closed CME shorts equal **up to ~40%** of the coins the ETFs shed in the recent window — Glassnode ("Up to that share...") with no exact dates; Bitfinex, 6 Oct–24 Nov, 35,900 of 86,700 BTC, "41 percent is an upper estimate." That is a ceiling, not a measured share. Outflows are not uniformly bearish; the same logic means inflows can be basis-trade entries, not directional demand.
- **Regime dependence:** E1's effect strengthened gradually since 2024; if ETF participation falls (record outflows now) the window may fade. E2's R-squared comes from a 2024 sample of record inflows.
- **Aggregator inconsistencies:** flow dates, BTC conversions and issuer coverage differ by site (see E5), and revisions happen.
- **Data we lack:** the raw CFTC series behind Bitfinex's 65,900 / 30,000 / 86,700 BTC counts (Bitfinex's published window and totals are now in E4b); ETH ETF flow histories (not collected in this pass).
- **Not measured:** the exact time each aggregator publishes; the price reaction in the hour after flows are posted; any ETH-specific effect.


## Revisions (2026-12-03, after Backup Researcher source checks)

Verified against the saved Glassnode, Bitfinex and Decrypt texts (`sources/2026-12-03-backup-glassnode-woc-week-48-2026.md`, `sources/2026-12-03-backup-bitfinex-alpha-2026-12-02.txt`, `sources/2026-12-03-backup-decrypt-384446-2026-12-02.txt`). Backup Researcher files were not edited.

- **$314.4 million** is the 1 Dec single-day net outflow (IBIT −$398.4M + other 11 funds +$84.0M), not a streak total. The 10-session streak (17 Nov to 1 Dec) totalled **$4.18 billion** (Bitfinex); IBIT $3.59 billion of that (86%).
- Basis-unwind share written as **up to ~40%**. Glassnode: "Up to that share of the outflow could be this trade unwinding" (window only "since early October"). Bitfinex: 6 Oct–24 Nov, 35,900 of 86,700 BTC, "41 percent is an upper estimate." Decrypt's sub-head is not cited.
- November ~$6.2B vs June $4.51B remains Decrypt-only. BTC ~$59,900 / ~25% is Decrypt; Bitfinex November close is $59,610, down 23.2%. Glassnode's ~25% average holder underwater is confirmed in the primary.
- Added E4a (Glassnode, published 2026-12-01 16:35 UTC / 09:35 Denver MST) and E4b (Bitfinex, 2 Dec 2026) as primaries.
