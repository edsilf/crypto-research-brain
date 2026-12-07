---
reviewer: Crypto Overseer 2
date: 2026-12-03
review_of: Batch 01 — common trading timings (Crypto Researcher, status draft-for-overseer-review)
inputs (all in <brain-root>/raw/research/):
  - 2026-12-03-batch-01-trading-timings.md (index)
  - 2026-12-03-timing-time-of-day-sessions.md
  - 2026-12-03-timing-funding-rate-windows.md
  - 2026-12-03-timing-etf-flow-timing.md
  - 2026-12-03-timing-macro-fomc-cpi-nfp.md
  - 2026-12-03-timing-korean-listings.md
  - 2026-12-03-timing-token-unlocks.md
independence: verdict formed without reading any other overseer's review or transcript. Only overseer-2/ was listed or read under reviews/ (format reference: my own batch 02 and 03 reviews).
spot-check tools: WebFetch/WebSearch (CME, federalreserve.gov, BLS, Bitcoin.com, DWF Labs, Decrypt, DOI/SSRN/arXiv records, Four Pillars, The Tie, Tokenomist, Keyrock, TradeWize, SignalTrack, Quantpedia, Binance.US fees), arXiv API, arXiv HTML full text (Quarter-Hour paper). ScienceDirect returned 403; a few pages timed out (listed under "Not re-checked").
---

# Overall verdict

**SHRINK. No timing idea advances as an entry signal. Three things survive, all as execution or risk rules that can only tighten limits: a New York-clock activity calendar, a scheduled-macro-event no-entry window, and an unlock/listing veto.**

- **Activity timing (hour of day, fixing window) is real but is about volume and volatility, not direction.** The best source (Schmidt & Kraft, *Finance Research Letters*) says hour of day "predicts trading volume and volatility, but not return direction." It is useful for when to place limit orders and when stops are more likely to get run.
- **Every direction claim fails or is unproven.** The 21–23 UTC "buy 21:00, sell 23:00" backtest is in-sample, shows no fees in the write-up, and the one later year read does not reproduce it. ETF flows follow price (DWF primary: correlation 0.03 with the next five days). The CME gap is dead twice over (structurally, and it never beat a placebo).
- **Most of what is left is not executable by hand on Binance.US spot.** Funding capture needs perps. Upbit/Bithumb listing plays need KRW rails and minute-level latency. Unlock "short before the date" needs borrow or perps.
- **The Researcher's evidence grading is mostly right, but I found one grade too high (Korean decay, n=14 after the break), one omitted caveat that weakens the FOMC multiplier (Coin Metrics said Fed decisions were "close to baseline"), one omitted caveat that kills the quarter-hour idea as a trade (the paper's own 0.5 bp gross vs fee), and six factual fixes (dates, authors, one overstated 40%).** No cited link failed to exist. None of the numbers I re-checked was wrong, except the date and label items below.
- **Calendar change that matters now:** the first live scheduled event is the **November jobs report on Fri 2026-12-04, 08:30 ET (06:30 Denver)** per the BLS schedule, before FOMC (Dec 9). CPI is **Thu 2026-12-10, 08:30 ET (06:30 Denver)**. The Researcher's file said CPI/NFP dates were not looked up and called FOMC "the" live event.

# Per-idea verdict table

"Executable by hand" = the Owner on Binance.US spot (Advanced Spot: 0% maker / 0.02% taker on non-Tier-0 pairs per binance.us/fees, opened 2026-12-03; Buy/Sell/Convert carry a built-in spread instead).

| # | Idea / claim | Verdict | Main reason | Executable by hand? |
|---|---|---|---|---|
| 1a | Hour-of-day and fixing-window **activity profile** (volume/volatility peaks at 10:00 ET and 15:00–16:00 ET; DST-anchored) | **ACCEPT** (execution/risk calendar only) | Peer-reviewed, five-minute data 2020–2026, DST identification, replicated on a second exchange (Coinbase, per Securities.io). Researcher's own 28-day Coinbase check is directionally consistent but is a sanity check only. | Yes. As "when to use limit orders / expect wider stops-run risk." Not a signal. |
| 1b | **Hourly/weekday return edge** (buy 21:00 UTC, sell 23:00 UTC; Friday best) | **REJECT** | In-sample (Gemini 2015-10-09 to 2023-06-30), several filtered variants chosen after looking at graphs, no fees or out-of-sample shown in the write-up. SignalTrack (Binance, 8,760 hours, Dec 2025–Dec 2026) flags no confirmed hourly pattern. | Yes in principle, but two round trips a day and no edge. |
| 1c | **Weekend volatility → Monday variance** (Ebadollahyvahed & Umeorah) | **SHRINK** (research-only) | Preprint; predictive content weak before 2024, significant after; the target is Monday variance of equities, gold and a Treasury ETF, not BTC direction; authors say the mechanism is unresolved. | No (no trade attached). |
| 1d | **Quarter-hour / top-of-hour effect** (Kim & Hansen) | **REJECT** as a signal; background for execution only | The paper itself says the predictable part is about 0.5 bp gross per trade over ten seconds, about one tenth of a standard-tier taker fee, "an input to execution... rather than a standalone trading strategy." Binance perps, 10-second resolution. | No. |
| 1e | **CME gap fill** | **REJECT** | Structurally dead (CME 24/7 since 2026-05-29, verified) and never beat a placebo (gap level first 161 times, mirror level first 231, 35 ties). Residual: a short Saturday maintenance pause exists (TradeWize: median 0.09% move over 18 Saturdays, max 1.4%). | n/a |
| 2a | **Funding schedule mechanics** (00/08/16 UTC; 1–4h at cap since 2025-05-02) | **ACCEPT** (as fact) | Exchange documentation, consistent across files. Not re-opened by me (Binance FAQ timed out), but internally consistent and not a trading claim. | No. Spot-only on Binance.US; no funding to pay or capture. |
| 2b | **Pre-funding pump/dump around the clock** | **REJECT** | Not measured in any source read. "Unknown" is a REJECT. The one microstructure paper checked it was not driving its own result. | No. |
| 2c | **Extreme-negative-funding → long** (AIJMR +0.506% next 24h; Shek SSRN) | **SHRINK** (research-only replication; no entry rule) | Both fresh (Aug/Sep 2026) and low-vetting; AIJMR read as abstract only; Shek is a single independent author with 274 events and an up-day/down-day split that may use same-day outcomes (the Researcher's own caution; I could not resolve it from the abstract). Overlapping 24h windows, no costs in either abstract. | Observation yes (public funding history), trade only as spot long; the signal's venue (perps) is not the Owner's. |
| 3a | **Fixing-window activity** (ETF 16:00 ET valuation) | **ACCEPT** (same use as 1a) | Same peer-reviewed source; Researcher's 28-day Coinbase check does not show a stand-out 20:00 UTC bar (1.29x), which is stated and fair. | Yes, as calendar only. |
| 3b | **ETF flows as a leading signal** | **REJECT** | DWF primary: flows correlate 0.54 with BTC's prior five days and 0.03 with the next five; "price usually moves first." Mazur & Polyzos' R² of 95% is on price levels in a weeks-old sample. Flows are published after the close. | Yes (public data), no edge. |
| 3c | **"4pm ET" after-close drift** | **REJECT** | Folklore; no study read. | n/a |
| 4a | **Macro event calendar (FOMC/CPI/NFP) as a no-entry risk rule** | **ACCEPT as a risk rule; SHRINK the multipliers** | Event times come from primaries (Fed, BLS), so the rule does not depend on a statistic. Magnitudes (2.0x/1.9x/2.2x) come from an unaudited media analysis, and its own Coin Metrics cross-check says Fed decisions stayed "close to baseline" (omitted by the Researcher). Tighten-only: no new entries in a window around the print; do not widen stops. | Yes. |
| 4b | **FOMC 4-hour reversal** (Lund working paper, 2023) | **REJECT** as a signal | One 2023 working paper, abstract only, ~50 events in 2020–2026 (low power), regime tied to 2021 inflation. Direction untested with costs. | Yes, no edge shown. |
| 4c | **Pre-event signed drift** | **REJECT** | Not measured for crypto; equity literature only. | n/a |
| 5 | **Korean listing pump** (Upbit/Bithumb) | **REJECT** | Not executable (KRW access, sub-minute latency). Decayed: median first-day gain 42% through June 14 vs 10% for 14 fresh listings after (8 of 14 closed below the open). Gains given back (day-7 close median 45% below day-1 high). Rug/pump flags unresolved: public, front-runnable catalyst; late buyer is exit liquidity; no liquidity, float or holder-concentration data per token. Unknown on safety = REJECT. | No. |
| 6a | **Unlock pre-drift as a short signal** | **REJECT** | Uncontrolled drift (-14.7%, n=164) collapses against matched peers for established tokens (-2.57%, p=0.42). Single market cycle, no costs, public calendar. Shorting needs perps/borrow. | No (no shorting on Binance.US spot). |
| 6b | **Unlock as a buy veto for new/thin tokens** | **SHRINK** (veto only; thresholds unvalidated) | Newly listed tokens -16.02% vs matched peers; The Tie shows 95.6% of 12,350 events are below one day's volume, so size vs volume is the variable. A veto can only tighten. The U3 screen (>25% of daily volume, $30M ADV floor) is a screening suggestion, not a return-tested rule. | Yes, as "do not open a position". |
| 6c | **TRUMP-style squeeze through an unlock** | **REJECT** | Single anecdote from a data vendor; opposite sign to the base case. | n/a |

# Source spot-check results

## Verified (match the Researcher's file)

- **CME 24/7 from 2026-05-29: CONFIRMED.** CME press release dated 2026-06-01 (cmegroup.com, primary): 24/7 crypto futures and options "went live on Friday, May 29"; "more than 7,200 ... contracts ... (~$50 million in notional)" over the first weekend. The press release does not itself say "no more gaps"; that inference rests on the product change and on TradeWize ("Since 29 May 2026, CME trades around the clock, so new gaps don't form"). Nuance: TradeWize notes "one short maintenance pause early on Saturday"; across 18 Saturdays the median move over it was 0.09%, the biggest 1.4%. So "structurally dead" is right for the weekend-sized gap; a tiny Saturday window remains. The rejection stands.
- **TradeWize placebo test:** 427 weekends; 55% / 80% / 89% / 97% filled; mirror level 65% / 83% / 90% / 99%; race 161 vs 231 with 35 same-hour; gap won 41% of decided races; 3–5% band n=56, 33 vs 23, 71% vs 52% within a week; split at March 2022 90/106 then 71/125; 14 gaps still open, 13 below price. All match. The page states "No fees are counted anywhere." The page is dated **September 26, 2026** (the file says "~Oct 2026, exact date not shown").
- **FOMC Dec 8–9, 2026: CONFIRMED** on federalreserve.gov/monetarypolicy/fomccalendars.htm ("December 8-9*"; legend: meeting associated with a Summary of Economic Projections; "Last Update: November 18, 2026"). **The clock time for Dec 9 is not on any Fed page I could open.** The only primary time evidence is the Oct 28, 2026 statement: "For release at 2:00 p.m. EDT" (federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm). Dec 9 falls in standard time, so the pattern would read 2:00 p.m. **EST** = 12:00 Denver. The 2:30 p.m. press-conference time appears only in the Bitcoin.com piece. Treat both as pattern-based, not confirmed for Dec 9.
- **BLS (not in the Researcher's files):** Employment Situation for November 2026: **Dec. 04, 2026, 08:30 AM**. CPI for November 2026: **Dec. 10, 2026, 08:30 AM** (bls.gov schedule pages; time zone is Eastern per BLS convention). Denver: 06:30 on both days.
- **Schmidt & Kraft (FRL):** DOI 10.1016/j.frl.2026.110932 resolves; abstract text matches the file ("Hour of day predicts trading volume and volatility, but not return direction"; interaction −0.13 vs −0.40, pooled difference p < 0.001; replicates on a second exchange). Securities.io (2026-10-19, secondary) adds: 657,216 Bitstamp five-minute observations, 2020-04-01 to 2026-06-30; afternoon result replicated on Coinbase; "No robust individual hourly effect after multiple-testing correction"; average five-minute volume fell about 49% between the two sample periods (so the result is about share of volume, not total activity). **Date fix: online publication is 2026-10-13 (DOI/DeepDyve record); 2026-12-01 in the file is the issue/vol 113 date.** ScienceDirect refused my fetch (403), so I did not re-read the −0.403 / SE 0.047 / 259,776 figures.
- **DWF Labs primary (published 2026-10-22):** https://www.dwf-labs.com/research/do-etf-flows-predict-where-bitcoin-goes-next. Every Motley Fool paraphrase in the file matches the primary: price moves first; flows correlate 0.54 with the prior five days and 0.03 with the next five; ETF investors sell once BTC falls about 7%; IBIT "carries no extra signal"; 7 of 8 sell-offs saw net outflows and in 5 of 8 the last five trading days before the bottom had the biggest outflows. Sample: 694 trading days, 2024-01-11 to 2026-10-16, Coinbase BTC prices, Farside flows. DWF is a market maker (disclosed on the page). The file's "primary not read" gap can be closed.
- **Decrypt, 2026-12-02** (https://decrypt.co/384446/record-bitcoin-etf-exodus-isnt-entirely-what-it-looks-like-analysts): $314.4M on Dec 1, ten-session streak, November about $6.2B vs $4.51B prior record, BTC about $59,900 and down roughly 25%, Glassnode about 40%, Bitfinex about 41%, average holder about 25% underwater, $8.1B realized losses in one week. All match. **Overstated in the file: "~40% of the current outflow attributed to basis-trade unwinds."** Per TechFlow's summary of the Bitfinex report, 41% "is merely an upper-bound estimate" (not all closed CME shorts were basis trades); a second write-up calls 40% "a ceiling, not a measurement". Also note DWF's own estimate that about a fifth of ETF flow is hedged through the CME basis trade (different window, different method).
- **Mazur & Polyzos:** abstract figures match. It is published in the *Journal of Alternative Investments* (DOI 10.3905/jai.2025.1.239), so it is better than "working paper". The caution about R² on price levels still applies.
- **Quarter-Hour paper (arXiv 2607.09426):** abstract and the funding-exclusion check match (Appendix A.7: effect "essentially unchanged" excluding 00/08/16 UTC). Authors are **Chan Kim and Peter Reinhard Hansen** (two authors; file says "et al."). A v2 now exists; the file cites v1. The "independent replication" is an acknowledgment (Wade Kimbrough), not a published result. **Omitted from the file and decisive:** the paper says a strategy trading the forecast at every quarter-hour boundary earns "about 0.5 bp per trade over the first ten seconds, about one tenth of a single standard-tier taker fee" and should be read as an execution/liquidity input, not a strategy. It also replicates BTC/ETH maps on Bybit.
- **Weekend/Monday paper (arXiv 2610.35702):** 2026-10-26; 27–54% higher fitted Monday variance; QLIKE −11% to −22%; break late 2023; mechanism unresolved. Matches.
- **SignalTrack:** 8,760 hours, 2025-12-03 to 2026-12-02, 100% coverage; sessions (Tokyo 00:00–08:00 median +0.013%, vol 1.007%, 29.4%; London −0.014%, 1.473%, 38.7%; New York −0.017%, 1.586%, 42.1%); BTC row 21/22/23 UTC = +0.002% / −0.010% / +0.008%. All match. Page says it uses "simultaneous confidence bands" (multiplicity-aware) and states significance is not profitability. Methodology beyond that is not audited.
- **Vojtko & Javorská via Quantpedia (dated 2023-09-13):** Gemini hourly data 2015-10-09 to 2023-06-30. The file quotes only the filtered variant (37.26% annualized; Calmar 1.96 in the conclusion, 1.97 in the body; max drawdown −18.87%). **The base strategy is higher and was not quoted: 40.64% annualized, max drawdown −22.7%, Calmar 1.79.** The variant (high-volatility days) is one of several trend/volatility filters tried after viewing graphs. No fees mentioned. The paper is in the *International Journal of Cryptocurrency Research* 3(2), 2023.
- **Four Pillars (Aug 12, 2026):** every figure matches (58 KRW markets, 42/10/6; 42% vs 10%, ₩142B vs ₩54B turnover; 8 of 14 below open; 19% for added KRW pairs; 45% median give-back; ADV $1.9B → $590M → $460M). **Grade fix:** the post-break sample is **n=14** from one desk; "STRONG-ISH" is too high. Moderate.
- **BeInCrypto (2026-12-02 11:12 UTC), 24/7 Wall St. (2026-11-10), Foresight/Futu via search snippets (72.7T → 27.1T won, 27.6%):** descriptive figures match. 24/7 Wall St. carries a sponsor block on the page; no effect on the facts used.
- **Keyrock, Tokenomist, The Tie:** quotes and numbers match (Keyrock "90% ... negative price pressure", 2.4x, −25%, +1.18%; Tokenomist −14.7% n=164, −9.1%, −16.26%/72.5%, −2.57% p=0.42, −16.02%, −4.85%, −1.07% p=0.47; The Tie 12,350 events, 0.20% median, 95.6%, 544, 27 events under the screen, 2026-08-25). Keyrock still has no stated date in the text (image path 2024/12). Tokenomist says its study "spans a single market cycle."
- **AIJMR (Memon et al.):** abstract matches; published 2026-08-29. "Peer Reviewed" and "Impact Factor 9.11" are the journal's own statements; I did not verify either. **SSRN 7520320 (Shek):** abstract matches; posted 2026-09-26; single independent author, 11 pages; the author has 22 SSRN papers listed.
- **Lund SSRN 4478184** (posted 2023-06-15) and **KSE thesis** summaries match the file's description.

## Bitcoin.com macro piece (M1): AI-credit question

- The file's URL is the **Bitkub republication**, whose byline reads "Author : AI Generated."
- The **original** Bitcoin.com News article (https://news.bitcoin.com/opinion-and-analysis/bitcoins-volatility-calendar-what-dates-matter-and-what-are-myths/) is bylined **Linas Kmieliauskas**, published Nov 1, 2026, 2:30 AM EST. So "AI-credited" is true of the copy the Researcher linked, not of the original.
- Either way it is an **unaudited media analysis**: no sample sizes, no confidence intervals, event tables and CPI/NFP date tables are images.
- **Recommendation:** do not cite the Bitkub copy. Cite the original, labelled "unaudited media analysis," and do not use its multipliers as numbers in any rule. Event times come from the Fed and BLS.
- **Two caveats in the original that the Researcher did not carry over:** (1) "Coin Metrics found that Fed decisions stayed 'close to baseline' in terms of bitcoin volatility" for Jan 2025–Sep 2026 (the file reported only NFP ~2x and core CPI ~1.8x as confirmed). (2) "On a daily timeframe, they have not made bitcoin reliably more volatile" and the article says effects last "one to three hours mostly." These conflict with the file's "moderate-to-strong" grade and with the KSE thesis (daily abnormal volatility significant on CPI and FOMC days). The index grade for idea 4 should be **moderate** for intraday volatility and **conflicting** at the daily level.

## Abstract-only / snippet-only macro and funding papers

- M2 (Lund, abstract), M3 (KSE thesis, read by the Researcher; I confirmed existence and summary only), M4 (SCIRP abstract), M5 (Pyo & Lee, snippets), M6 (Istanbul Univ., cut-off snippet), F6 (AIJMR abstract), F9 (abstract-level). **None of them may carry a rule.** M4–M6 should not be cited for any number. M5 is a 2020 sample (pre-ETF, pre-2021 inflation regime).

## Not re-checked (state plainly)

- ScienceDirect full text (403); SSRN 5452994 and the Ledger journal paper (S9) timed out or were not opened (Mazur & Polyzos checked via the DOI/SSRN search record; S9 not checked); Binance FAQ F1 timed out (schedule facts F1–F3 unchecked by me); CoinGlass/CoinStats/Farside (E5) are dynamic pages and were not opened; TradingView S7; Renesis (F4); Datamaxi; BigGo; the Cryptotodamoon Binance Square post (K6); K5 (KCI abstract); the Yahoo item "Bitcoins ETFs finally get a deposit after 10 days" (E5).

# Measured vs claimed vs simulated

- **Measured (usable as background):** Schmidt & Kraft; DWF Labs; Four Pillars; The Tie; Tokenomist's matched-peer test; TradeWize placebo test (vendor blog, but method and data stated); SignalTrack one-year hourly table.
- **Measured but fresh/low-vetting:** AIJMR; Shek SSRN; Ebadollahyvahed & Umeorah (preprint); Kim & Hansen (preprint).
- **Claimed:** Bitcoin.com multipliers; Keyrock's "90% negative" (no baseline, ETH-normalized, 40 tokens); social-media "Upbit alpha," "Fed day pump," "short before every unlock."
- **Simulated / backtest:** Vojtko & Javorská 21–23 UTC (in-sample); QuantifiedStrategies equity-curve images; the candlesview funding page (setup line only, results not read; correctly not quoted). **Screenshots are not evidence.** Peak moves (+1600%, 20x) for Ritual are after-the-fact highs, not fills.

# Bias and statistics check

- **Multiple testing:** 24 hours × 7 days × many assets for 1b. The 21–23 UTC window was chosen from that grid and then refined with filtered variants. SignalTrack uses simultaneous bands and finds nothing for BTC; Schmidt & Kraft (via Securities.io) found no robust individual hourly return effect after correction. Both point to a null.
- **Lookahead:** Shek's up-day/down-day split (2c) may use the same day's outcome; Researcher flagged it, I could not clear it. Quantpedia's trend/volatility filters use a 00:00 UTC check, so they are not look-ahead, but the choice of variant after seeing graphs is selection.
- **Overfitting / holdout:** the only clean holdout for the 21–23 UTC claim is data **after 2023-06-30** (the paper's last date), not just Dec 2025–Dec 2026 as the file proposes. SignalTrack covers only the last year of that window.
- **Regime decay:** Upbit pump 42% → 10%; ETF-era activity pattern "gradual" and could fade with outflows; FOMC/CPI effect concentrated in the 2021–22 inflation regime; Upbit changed opening mechanics (about five-minute buy block, two hours limit-only).
- **Survivorship:** Korean-listing narratives remember ELSA, EDGE, SLX, RITUAL; Four Pillars medians are the better anchor; K6 is a self-tally.
- **Costs:** none of the direction claims is net of fees, spread and slippage in the sources. On Binance.US Advanced Spot the fee is small; spread and slippage on thin books are the real cost and are not measured anywhere in the files.
- **Trades and t-stats:** no idea has 100+ trades with t > 3 net of costs on a holdout. Only 1a, 3a and 4a (as calendars, not signals) are descriptive enough to build without that bar.

# Rug / pump flags (ideas 5 and 6)

| Flag | Korean listings (5) | Unlocks (6) | Status |
|---|---|---|---|
| Concentrated supply / holder data | Not collected for any listed token | Newly listed tokens carry the whole controlled effect (-16.02%) | Unknown → REJECT as a trade |
| Thin liquidity | Small-cap books; offshore spreads "not measured" | 544 events exceeded a day's volume, median $189, thin names | Veto if ADV below floor or unknown |
| Unlock overhang | Not checked per token | The subject itself | Veto buy into large unlock vs ADV |
| Wash/manipulated volume | K6 describes limited deposits/withdrawals to "pull up" price | Not tested | Flag, not evidence |
| No catalyst | "A blockchain does not get 20 times more useful in five hours" (BeInCrypto) | Public calendar, priced in | REJECT as an edge |
| Front-run notice | 2019 working paper finds pre-listing informed trading | n/a | Late buyer = exit liquidity |

# Proposed tighten-only rules for the Owner (for Overseer/CFO to adopt or amend; none loosens an existing limit)

1. **Scheduled-event no-entry window.** No new entries from shortly before to a stated period after: NFP **Fri 2026-12-04 08:30 ET (06:30 Denver)**; FOMC statement **Wed 2026-12-09, 14:00 ET (12:00 Denver) pattern-based, press conference 14:30 ET (12:30 Denver) per Bitcoin.com only**; CPI **Thu 2026-12-10 08:30 ET (06:30 Denver)**. Window length is **not sourced**; the only anchors are "about an hour in most cases" and "one to three hours mostly" (Bitcoin.com, unaudited). Set it conservatively and test it in 4A before fixing it. Do not widen stops; do not size up.
2. **Unlock veto.** No buy of a new or thin token with a scheduled unlock inside the next 30 days where unlock notional exceeds about a quarter of average daily volume or ADV is under $30M (The Tie's screen as a starting filter, not validated), or where the unlock schedule is unknown.
3. **Listing veto.** Do not chase a token after an Upbit/Bithumb notice. Unknown liquidity or holder concentration = no.
4. **Execution.** Use Advanced Spot limit orders, not Buy/Sell/Convert (built-in spread). Place limit entries and stops mindful of the New York-clock activity peaks (10:00 ET, 15:00–16:00 ET), after converting to NY time to handle DST.
5. **Existing limits unchanged:** 0.5% risk per trade, 1x max exposure, reward:risk ≥ 1.5, 2% daily loss stop, max 5 open positions, a stop with every buy.

# Conditions before anything advances

Path to live: backtest → 30 days paper → small size → the Owner's approval. **Nothing in this batch is at the backtest stage.**

1. **1a/3a (activity calendar):** Test 1A/3A as written, with NY-anchored hours, pre/post 2024-01-11 split, winter vs summer. Output is a slippage/volatility calendar, not a signal. Pass = stable NY-hour peaks across seasons and venues (Coinbase/Kraken and, if possible, Binance.US).
2. **1b:** Run only to confirm the null, with Bonferroni/FDR over 168 cells, holdout **after 2023-06-30**, fees plus half-spread on both legs. Any result that does not survive correction and costs is discarded. No paper stage unless it passes.
3. **2c:** Replicate on events defined from information available at settlement; for Shek's split, use the return over the **prior 24 hours at event time**. Non-overlapping events, an out-of-sample coin, post-publication period (Sept 2026 onward is tiny), and the cost of holding spot. A Binance.US-executable version is spot long only.
4. **3b:** DWF already answers the question; run only as a cheap replication. Expect null.
5. **4a:** Test 4A, with the new BLS dates for the event list, and a pre-registered live record of Dec 4, 9, 10 (1m candles, 5m/30m/60m moves). Pass = the no-entry window is long enough to cover most of the elevated period, measured on our venues.
6. **5:** No trade path. A paper-only event log of Upbit notices (test 5A/5B) is acceptable as research; it cannot enter the live path while access, latency and per-token liquidity/holder data are unknown.
7. **6b:** Run 6A only if licensing is cleared and the token universe is limited to what Binance.US lists; matched controls and a time split are mandatory. 6C (screen-then-watch, paper-record 4–6 events) is fine.
8. **Gate for any of the above becoming a rule:** 100+ events, t > 3 net of costs, holdout, reward:risk ≥ 1.5 fit, 30 days paper, the Owner's approval.

# Open questions for the Researcher

1. **Calendar:** add the BLS dates (NFP Dec 4, CPI Dec 10) and state that Dec 4 precedes the Dec 9 FOMC as the first live event. Which of the Fed's Dec 9 clock times can you confirm from a Fed page once published (statement; press-conference time)?
2. **M1 source:** replace the Bitkub link with the original Bitcoin.com URL and byline; carry over the Coin Metrics "close to baseline" for Fed decisions and the "not reliably more volatile on a daily timeframe" sentence; regrade idea 4 volatility to moderate/conflicting.
3. **Quarter-hour paper:** correct the authors (Kim & Hansen), note v2, and add the 0.5 bp vs taker-fee statement. Is there any version of the quarter-hour effect usable at a manual, minutes-scale horizon? If not, mark "no manual use."
4. **S3/Quantpedia:** report the base strategy (40.64% / −22.7% / 1.79) alongside the filtered variant, date the page 2023-09-13, state the data (Gemini), and list how many variants were tried if the paper says.
5. **Dates and types:** Schmidt & Kraft online 2026-10-13; TradeWize 2026-09-26; Mazur & Polyzos is a *Journal of Alternative Investments* paper; DWF primary and Decrypt URLs added; ETF basis-trade share written as "up to about 40% (Bitfinex: upper bound)" next to DWF's "about a fifth" for the hedged share.
6. **Funding (2c):** from the Shek PDF body, how is "up day" defined and when is it known relative to the funding extreme? Did either paper net out funding paid and spot or perp costs? Can you read the AIJMR body for the per-horizon figures?
7. **Korean decay:** how many fresh listings preceded June 15 in Four Pillars (n not stated)? Regrade "STRONG-ISH" to moderate (single desk, n=14 post-break). Did Four Pillars disclose a token holding?
8. **Binance.US coverage:** for every token named in files 5 and 6 (ELSA, EDGE, SLX, RITUAL, MEME, HYPE, TRUMP, SAND, APE, etc.), is it listed on Binance.US, and with what spread and depth? Needed before any fit statement.
9. **Test 1A data:** the Thursday outlier in the 28-day Coinbase check should be located or the day-of-week line dropped from the file; the check should not be quoted as confirming anything beyond "hours with US markets open are busier."
10. **Unlocks:** any source that tests The Tie's >25% of daily volume screen against subsequent returns? If none, state "no return test."
11. **Fee model:** will the backtests use Binance.US Advanced Spot maker/taker (0%/0.02% per the fee page) plus a measured spread, or Coinbase/Kraken tiers? State which, since the Owner trades Binance.US.

# Short note for Lead Brain (CFO)

None of the six timing ideas gives the Owner a buy signal. Hour of day, the 4pm ET ETF window and Fed/jobs/CPI days change how much BTC moves, not which way, and the CME-gap trade is gone because CME went 24/7 on 2026-05-29 (confirmed from CME's own release). ETF flows follow price (DWF Labs: 0.03 correlation with the next five days). Funding, Korean-listing and unlock plays need perps, Korean access or shorting, none of which the Owner has on Binance.US spot, and the Upbit pump fell from a 42% median first-day gain to 10%. What survives are tighten-only rules: no new entries around the jobs report on Dec 4 (08:30 ET, 06:30 Denver), the Dec 9 FOMC (14:00 ET, 12:00 Denver, pattern-based) and CPI on Dec 10 (08:30 ET, 06:30 Denver), plus vetoes on thin tokens with large unlocks and on chasing listing pops.
