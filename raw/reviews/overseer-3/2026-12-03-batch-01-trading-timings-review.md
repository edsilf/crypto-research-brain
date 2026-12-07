# Overseer review: Batch 01, common crypto trading timings

- **Date:** 2026-12-03 (written after 21:43 Denver, MST)
- **Reviewer:** Crypto Overseer 3 (risk)
- **Batch:** Batch 01, trading timings (6 ideas), Crypto Researcher, status draft-for-overseer-review
- **Files reviewed:** `2026-12-03-batch-01-trading-timings.md` (index), `-timing-time-of-day-sessions.md`, `-timing-funding-rate-windows.md`, `-timing-etf-flow-timing.md`, `-timing-macro-fomc-cpi-nfp.md`, `-timing-korean-listings.md`, `-timing-token-unlocks.md`
- **Independence:** verdicts written before reading any other overseer's review. I only listed the `reviews/` directory names and opened none of them.
- **OVERALL VERDICT: SHRINK.** No idea in this batch is accepted as an entry signal. Five ideas survive only as context or avoid-window filters. One (Korean listings) is rejected for entry use. Nothing here is cleared to go to the backtest stage as a directional trigger.

## Summary table

| # | Idea | Verdict | One-line reason |
|---|---|---|---|
| 1 | Time-of-day, sessions, weekend/Monday, CME gap | SHRINK | Hour predicts volume/volatility, not direction (verified). Use as execution and sizing calendar only. Hourly or weekday return edge and CME gap: REJECT. |
| 2 | Funding-rate windows | SHRINK | Schedule is mechanical and verified. No measured pre-funding price effect. Extreme-funding reversal rests on two low-vetting papers. Info-only for the Owner (no perps on Binance.US); never a trigger. |
| 3 | ETF flow timing | SHRINK | The 15:00-16:00 ET window is a real activity cluster (verified). Flows trail price and are about 40% basis-trade noise. Window as slippage context only; flow as a signal is REJECT. |
| 4 | FOMC / CPI / NFP | SHRINK | Volatility rises (several samples agree). Direction is unreliable. Allowed use: avoid-window filter on new entries. Directional "trade the candle" or reversal: REJECT. |
| 5 | Korean exchange listings | REJECT | Pump is minutes-scale, KRW-gated, decaying, with heavy dump risk. Safety unknowns (liquidity, supply concentration, Binance.US availability) are all unanswered. Allowed only as a "do not chase" flag. |
| 6 | Token unlocks | SHRINK | Effect is concentrated in new/thin-float tokens and uncontrolled elsewhere. Allowed use: pre-entry avoid filter. Unknown unlock schedule = no entry. Shorting is out of scope. |

## Verification log (what I checked myself)

Checked 2026-12-03. WebFetch first; curl as a fallback for public pages only. Where a site refused or timed out, I say so and give the fallback.

**Verified as stated:**
- **CME 24/7 (S8):** CME press release "CME Group Announces Launch of 24/7 Cryptocurrency Futures and Options Trading", dated 01 Jun 2026, says 24/7 trading "went live on Friday, May 29", and "more than 7,200 ... contracts (~$50 million in notional)" over the inaugural weekend. Researcher's date and figures are correct. TradeWize (S6) independently says "Since 29 May 2026, CME trades around the clock, so new gaps don't form."
- **FOMC dates (M7):** Fed FOMC calendar page (last update November 18, 2026) lists "December 8-9*" (SEP meeting). The calendar page itself shows no clock time. The Fed's public calendar data (federalreserve.gov/json/calendar.json) lists Dec 9 "FOMC Meeting" at 2:00 p.m. and "FOMC Press Conference" at 2:30 p.m. A federalreserve.gov calendar snippet for December 2026 shows the same times. Third-party previews (FOMCDiff, Admiral Markets) agree. So **Dec 9 statement 2:00 p.m. ET = 12:00 noon Denver (MST); press conference 2:30 p.m. ET = 12:30 Denver.** Winter, so EST, not the "EDT" in M1. This closes the Researcher's open caveat. Caveat: the federalreserve.gov monthly calendar page footer says "Last Update: June 24, 2025", so treat the time as scheduled and re-check on Dec 8.
- **S1 Schmidt & Kraft, FRL vol 113, 110932:** direct ScienceDirect fetch timed out (WebFetch) and returned 403 (curl), so I stopped there. Verified through the DOI record, the author's page, DeepDyve and a Securities.io write-up. Title, authors, abstract wording ("Hour of day predicts trading volume and volatility, but not return direction", interaction -0.13 vs -0.40, pooled p < 0.001, second-exchange replication) all match. Securities.io adds: 657,216 five-minute Bitstamp observations, April 2020 to June 2026, and "no robust individual hourly effect after multiple-testing correction". **Date issue:** the Researcher dates it 2026-12-01. DOI and DeepDyve show "Published 2026-10-13" (Oct 13, 2026), with Dec 2026 likely the issue date. Minor misdate, not a substance problem.
- **S2 SignalTrack:** BTC row matches the Researcher's reading: 21:00 +0.002%, 22:00 -0.010%, 23:00 +0.008% (per-hour median). The page says "No statistically confirmed hourly pattern for BTC in this window", 8,760 hours, 2025-12-03 to 2026-12-02. Session figures match (Tokyo +0.013%/1.007%/29.4%, London -0.014%/1.473%/38.7%, New York -0.017%/1.586%/42.1%).
- **S4 arXiv 2610.35702** (submitted 26 Oct 2026, Ebadollahyvahed & Umeorah): abstract matches (27-54% higher fitted Monday variance, QLIKE 11-22%, break late 2023, mechanism unresolved).
- **S5 arXiv 2607.09426:** exists and matches on content. **Corrections:** authors are Chan Kim and Peter Reinhard Hansen (the Researcher had a partial list). A v2 dated 16 Jul 2026 exists (the Researcher cited v1). Sample is 2021-01-01 to 2024-10-31. Gross edge per trade for BTC in the paper's own cost table is 0.375 bps against a 5 bps taker fee on Binance USDT perps, so it is about one-tenth of a single taker fee (the paper says this itself). The Researcher did not surface this cost comparison.
- **S6 TradeWize:** 427 weekends, 55%/80%/89%/97% filled vs 65%/83%/90%/99% for the "made-up level", race 161 vs 231 (35 same-hour), gap won 41% of decided races. All present on the page.
- **F6 AIJMR (id 1493):** published 2026-08-29. Abstract matches: 2019-09-10 to 2026-08-10, decile of prior-180-day percentile, +0.506% average next-24h after extreme negative funding, HAC +0.491 pp. The abstract also says "Non-overlapping 24-hour subsamples retain positive and statistically significant mean returns". The Researcher flagged overlap as a risk but did not mention that the authors claim to address it. The journal site shows author publication charges and a self-stated "Impact Factor 9.11", so peer review rigor is unverified.
- **F7 SSRN 7520320 (Shek):** direct fetch timed out and curl got 403. Verified via search snippet of the abstract: 274 events, +1.88% / -1.74%, gap +3.62 pp (CI 2.60 to 4.67), +3.59 net of funding, sign test p = 0.00781, 12 cells, 13 coins. Posted 26 Sep 2026, "Independent" author, 11 pages. The Researcher's look-ahead caution is correct and important: the split uses "up days" and "down days", which are only known after the day closes.
- **F4 Renesis:** funding figures match (BTC: Hyperliquid 6.83%, Binance 6.06%, Bybit 4.77%, OKX 4.53%; negative share Binance 7.8%, Bybit 15.6%, Hyperliquid 18.1%, OKX 21.1%). Page dated Dec 1, 2026.
- **F1 Binance FAQ:** direct fetch was blocked (JS-rendered / timeout). Verified via search synthesis and Binance announcement titles: 1h switch at cap/floor effective 2025-05-02 08:00 UTC. **New fact the Researcher missed:** a Binance announcement dated 2026-01-02 says the interval reverts to 4h after 16 consecutive hourly rates within ±0.025%. The Researcher's "1h/2h/4h at caps" description is therefore incomplete. I could not read that announcement in full.
- **E2 Mazur & Polyzos:** R-squared 95%, $500M/10,000 BTC, "most bitcoin price changes occur outside ETF trading hours" all in the abstract. **Mislabel:** the Researcher calls it a "working paper". It was published in the Journal of Alternative Investments, vol 27(4), pp 110-123 (2025). The Researcher's spurious-regression caution on a levels R-squared is still reasonable, but it is the Researcher's inference, not the authors' statement.
- **E3 Motley Fool via Yahoo (Todd Shriber):** published Oct 26, 2026 (page metadata 2026-10-27 03:07 UTC). Quotes verified: "price moves first, and the flows/price relationship wanes within just a few days"; "five of the eight big sell-offs examined by DWF"; sell "when Bitcoin slumps by just 7%"; IBIT "doesn't carry more signal". DWF's own study was not read by anyone. Secondhand.
- **E4 Decrypt (Dec 2, 2026):** all figures match ($314.4M on Dec 1, ~$6.2B November, prior $4.51B June, ~$59,900, ~25% monthly drop, Glassnode ~40%, Bitfinex ~41%, ~25% underwater, $8.1B). A Bitfinex-specific item (0xzx) puts CME shorts falling from 65,900 to 30,000 BTC, 41% of 86,700 BTC outflows.
- **M1 Bitkub/Bitcoin.com (byline "AI Generated", 01 Nov 2026):** all quoted multiples and the 2022 figures match the page. **Internal inconsistency:** the page's stated baseline is ~0.2% per 30 minutes, but 0.7% is 3.5x of 0.2%, not the stated 3.0x, and 0.45% is 2.25x, not 2.0x. So the multiples use a time-matched baseline that is not published, and nobody can reproduce them. Also states Fed times as "EDT" (summer convention). No sample counts, no significance tests; the ECB and BOJ "not significant" lines are the only tests mentioned.
- **M2 Lund (SSRN 4478184):** abstract verified via search: the effect "started as inflation rose at the beginning of 2021" and the "initial FOMC price reaction tends to reverse during the following four hours". Magnitudes not seen by me either.
- **M3 KSE thesis:** I read the PDF. 1 Jan 2020 to 31 May 2025; AVOL 0.70 (p=0.015), 0.53 (p=0.023), 0.81 (p<0.001) for CPI days -2, -1, 0; FOMC 1.03, 0.93 (p=0.004), 0.70 on day +1 (p=0.039); CARs near zero (p=0.937). Matches the Researcher. It is a master's thesis with daily data (cannot see intraday).
- **M4 SCIRP (J. Math. Finance 2024, single author):** abstract matches ("over 3.4 million observations", before (11 a.m.) and after (3 p.m.)). Time zone of those hours is not stated in the abstract.
- **K1 Four Pillars, "The Dying Upbit Listing Pump" (Ponyo):** dated **Aug 12, 2026**. Every figure in the Researcher's file is on the page (58 KRW markets, 42/10/6, 42% median through June 14, ₩142B vs ₩54B turnover, 14 listings since June 15 at median 10%, HOME +90%, 8 of 14 below open, 19% for added-pair listings, day-7 close 20-65% below day-1 high with median 45, ADV $1.9B/$590M/$460M). The page has no sample size for the pre-June-15 fresh-listing group, and it does not say what price the "first-day gain" is measured from.
- **K2 (Foresight via Futu):** Futu page is JavaScript-only, empty on fetch. Verified through techflowpost (2026.08.25) and HTX copies. Figures match (72.7T to 27.1T won, -63%, 61 tokens, 5% to 27.6%, 1.2% share in first 30 days). **The same text appears as an FP Research article dated Aug 21, 2026, "Upbit in 2026" (author Rejamong, joint with SurfAI).**
- **K3 BeInCrypto:** 02 Dec 2026, 11:12 UTC. Ritual about two cents to 42 cents, MEME doubled in about 40 minutes, "99% below its 2024 peak" all match.
- **K4 24/7 Wall St:** matches (buy block about five minutes, limit-only first two hours, HYPE $74, 24.5% below $98 ATH, ~$17.7B, fell 4.5% on Binance). It also cites the Four Pillars study by name.
- **K5 KCI abstract:** exists (JKSCI 31(2) 87-96, 2026) and matches the Researcher's reading (MLP best for surges, logistic with social factors best for kimchi premium). Abstract only.
- **U1 Keyrock:** matches ("16,000+ unlock events across 40 tokens", "90% of unlocks create negative price pressure", 30 days before/after, ETH-normalized, -25% team, +1.18% ecosystem, 2.4x, stabilizes within about 14 days). Keyrock's page image path is 2024/12, consistent with the Researcher's inferred Dec 2024; the text shows no date. **Not flagged by the Researcher:** the 16,000 are "composite events" from vesting schedules (many are overlapping monthly linear releases), covering only 40 tokens. They are not independent. No confidence intervals, no non-unlock baseline.
- **U2 Tokenomist:** all figures present (-14.7% n=164 p<0.001, -9.1% two-week, -16.26% across 236 events, 72.5% lower, -2.57% p=0.42 established, -16.02% new, -4.85% overall, -1.07% p=0.47 control). The page states the pre-drift readings are "descriptive, uncontrolled" and that the single-cycle study "cannot settle whether a tradeable edge survives" costs. Vendor page; study itself not seen.
- **U3 The Tie (Aug 25, 2026):** all figures match ($21B, 101 tokens, 12,350 events, median 0.20% of ADV, 95.6% below one day, 544 above, WhiteBIT $2.19B about 28x, 25% of volume and $30M ADV floor gives 27 events). The article says "share of volume measures scale, not realized price impact", so it has no return test, as the Researcher noted.

**Not verified (state plainly):**
- Binance FAQ full text; OKX and Bybit help pages; CoinGlass/CoinStats/Farside tables; the TradingView, Phemex, CoinMarketCap and X CME-gap items; Ledger journal S9; Pyo & Lee (M5) and the Istanbul M6 snippet; BigGo/CryptoBriefing; Datamaxi; K8 Ante 2019 and K6 Binance Square post; Kaiko/Amberdata/Glassnode primaries (Researcher did not read them either).
- **The Researcher's own Coinbase check (S10/E6):** no script, data file or output was left in the folder. I cannot reproduce it. It is a 28-day single-venue sample (675 hourly candles, 2026-11-06 01:00 to 2026-12-04 03:00 UTC; the span arithmetic is consistent). Treat it as an unverified sanity check.
- **Page-chrome observation, unverified:** at fetch time the Yahoo Finance page header showed BTC-USD about $51.8K and about -11.6% on the day, while Decrypt (Dec 2) gives about $59,900 on Dec 1. This is a ticker, not a source, but it points to a stressed regime that the Researcher's batch does not discuss. Several of these studies cover calmer or different regimes.

## Idea 1: Time-of-day, sessions, weekend/Monday, CME gap

**Verdict: SHRINK.** Allowed use is a liquidity and volatility calendar, never a directional trigger. Sub-ideas:
- Hourly or weekday return edge (the "buy 21:00 UTC, sell 23:00 UTC" family): **REJECT.**
- CME gap fill: **REJECT** (verified moot, and it lost to a placebo before the product changed).
- Weekend volatility to Monday volatility (S4): context only, and only for equity-linked volatility, not BTC direction.

**Source checks:** S1 title, authors, abstract verified; date given as 2026-12-01 vs published online 2026-10-13. S2, S4, S5, S6, S8 verified. S3 (Vojtko & Javorska 2023, Quantpedia) not independently opened by me. The Researcher read it only through blog summaries.

**Evidence class:**
- Measured: S1 (Bitstamp BTC/USD five-minute, 2020-04 to 2026-06; post-ETF 259,776 observations, 2024-01-11 to 2026-06-30), S2 (Binance hourly, 365 days), S6 (427 weekends), S4 (daily range variance 2017-2026).
- Own check: S10 (28 days, one venue, unverified).
- Simulated: S3 (in-sample 2015-2022, 37.26% annualized "high-volatility variant" per Quantpedia, Calmar 1.96, no fees mentioned).
- Claims: CME fill-rate folklore (65%/77%/95.6%/97%/98.75%, mutually inconsistent).

**Flaws and risks:**
- **Multiple comparisons:** 24 hours x 7 days = 168 cells (the Researcher says so). The 21-23 UTC window came out of that grid, and S2 shows a null in the following year.
- **Decay and regime:** S1 says the NY-anchored concentration strengthened gradually after the ETF launch, and average five-minute volume fell about 49% between the two samples (Securities.io). If ETF participation keeps shrinking, the pattern can fade.
- **S1 shows concentration of volume, not tradable edge.** The Researcher's own S10 check found the fixing-hour bar at only 1.29x, below the 14:00-15:00 UTC peak (2.06x-2.31x). That is a partial mismatch with the paper's headline, and it is unresolved.
- **S5** (quarter-hour order-imbalance forecast) has a gross edge of about one-tenth of a single taker fee in its own cost table. It is a microstructure result and not available to a manual spot buyer.
- **Costs:** the 21-23 UTC rule makes two round trips per day. The Researcher flagged this but did not price it. No test here nets Binance.US fees or spread.
- **Holdout / sample:** none of the "edge" claims has 100+ out-of-sample trades with t > 3. S2 is the only out-of-sample look and it is null.
- **DST trap:** NY-anchored pattern shifts one UTC hour; a fixed-UTC rule mis-times about half the year. Correctly flagged.

**Allowed use if SHRINK:**
1. A schedule for *when* to place limit orders and how wide to set stops: expect thinner books and higher volatility in 14:00-16:00 UTC and 20:00 UTC (winter) windows; lowest activity around 04:00 and 10:00 UTC per the Researcher's S10 (unverified). Convert to NY time first.
2. Weekend volume is lower (Mueller 2024 as cited by S1; the Researcher did not read Mueller directly). Context for position sizing only.
3. It may not be used to choose a direction, to time entries for return, or to justify a larger size.

## Idea 2: Funding-rate windows (8h perps)

**Verdict: SHRINK, info-only.** Funding data may appear as a market-positioning note in the research log. It may not trigger or size any trade. Sub-ideas:
- "Pre-funding pump/dump" clock trade: **REJECT** (no study found; the Researcher agrees).
- Extreme negative funding to long spot: **REJECT as a trigger** until replicated (see below).
- Delta-neutral funding carry (Test 2C): out of scope. The Owner has no perps on Binance.US.

**Source checks:** F4, F6, F7 verified (F7 via abstract only because SSRN refused fetch). Schedule mechanics plausible and confirmed at the announcement-title level. The 2026-01-02 Binance change (revert to 4h after 16 calm hourly rates) is missing from the Researcher's file. The F3 Bybit snapshot lists "next settlement 2026-12-02 00:00:00 UTC" under a "2026-12-03 snapshot", which is inconsistent. The page may be cached or the snapshot date mislabeled.

**Evidence class:**
- Measured: F6 (Binance BTC, 2019-09 to 2026-08, abstract only), F7 (274 events, BTC/ETH/SOL, 2021-2026, abstract only). Neither paper's full text was read by the Researcher or by me.
- Commercial: F4.
- Claims: generic guides, Binance Square posts.
- Simulated: the candlesview.com result was never read.

**Flaws:**
- **Look-ahead:** F7's up-day/down-day split uses same-day outcome (Researcher's caution is correct). Until the paper's timing is checked, treat the +3.62 pp gap as unusable.
- **Venue quality:** F6 is in a journal with author publication charges and unverified review. F7 is a single independent author's SSRN paper. Both are fresh (Aug/Sep 2026), with no post-publication decay test possible yet.
- **Disagreement:** F6 says positive 24h return after extreme negative funding; F7 says it depends on the day's direction and reverses to -1.74% on down days. These are not the same finding.
- **Costs:** no fee or spread figure is netted in F6. F7 nets funding only (+3.59 net of +3.62), not trading costs.
- **Instrument mismatch:** both studies use Binance USDT perps and spot. The Owner's execution is Binance.US spot, with no perps. Funding is observable but not tradeable for him.
- **Overlap and clustering:** F6 claims non-overlapping subsamples hold. That claim is unverified past the abstract.
- **Holdout:** no out-of-sample test beyond each paper's own. 274 events is a large number of days, not independent trades, and extreme funding clusters in time.

**Allowed use if SHRINK:** a read-only context line ("funding at X percentile of trailing 180 days") in the daily note. It cannot change direction, entry timing, size, or stop distance. If extreme funding coincides with high volatility, the only permitted response is to hold size or reduce it.

## Idea 3: Spot BTC/ETH ETF flow timing

**Verdict: SHRINK.** The 15:00-16:00 ET window is allowed as a slippage and volatility context (same as Idea 1). ETF flow numbers as a directional signal: **REJECT.** ETH-ETF timing: nothing found, so unknown = REJECT.

**Source checks:** E1 verified (see Idea 1; date issue). E2 verified but mislabeled as working paper (published in the Journal of Alternative Investments 2025, early-sample, weeks after launch). E3 verified, secondhand (DWF's primary study not read by anyone; DWF is a market maker). E4 verified in full. E5 aggregators not re-checked.

**Evidence class:**
- Measured: E1 (volume concentration, no direction), E2 (early 2024 sample, level regression with R-squared 95%).
- Reported secondhand: E3 (DWF).
- Descriptive: E4 (Glassnode, Bitfinex). Opinion lines in E4 ("looks like a market near a bottom", Coinbase CEO "probably" bottomed) are sentiment, not measurement.
- Simulated: none found.

**Flaws:**
- **Price leads flow:** E2 ("an increase in bitcoin price leads to abnormal ETF trading volume") and E3 ("price moves first") agree. A flow figure published after the 16:00 ET close repeats the day.
- **Spurious-regression risk:** a levels R-squared of 95% on trending series is exactly the kind of number that does not survive differencing. This is the Researcher's inference and I agree with it. The authors also describe the sample as "early" and the period as record inflows.
- **Mixed motives:** about 40-41% of the current outflow is basis-trade unwinding (Glassnode, Bitfinex via Decrypt). Flow sign is therefore not a clean direction signal. The same applies to inflows.
- **Contrarian reading is untested:** E3 notes that in five of eight big sell-offs, ETF selling intensified days before a bottom. Nobody tested this as a rule, the sample is eight events, and the source is a paraphrase. It is not a basis for buying.
- **Aggregator inconsistency:** the Researcher notes different day assignments and conversions across CoinGlass and CoinStats. No test could be run safely on that data without reconciliation.
- **Practicality:** The Owner buys spot manually. Flow prints come after the close and arrive when a next-session decision is already informed by the day's price.

**Allowed use if SHRINK:** (1) execution timing: prefer limit orders away from the 20:00 UTC (winter) fixing hour, with wider stop allowance. (2) A line in the daily note noting a streak of outflows or inflows. Neither may alter direction or size.

## Idea 4: FOMC / CPI / NFP timing

**Verdict: SHRINK, avoid-window filter plus stop-width context.** Directional ideas ("trade the FOMC candle", "fade the first move"): **REJECT.** The 4-hour reversal in M2 is a single abstract-level claim from a 2023 working paper on a regime the authors tie to 2021 inflation. It has no costs, no holdout and about 50 events.

**Source checks:** M7 and the Dec 9 times verified (see log). M1, M3, M4 verified; M2 verified via abstract; M5 and M6 not opened by me and the Researcher saw only snippets.

**Evidence class:**
- Measured: M3 (daily, 2020-2025, 62 CPI/42 FOMC events after filters), M2 (high-frequency, abstract only), M4 (abstract only).
- Media analysis: M1 (AI-credited, unaudited, unpublished baseline). Coin Metrics corroboration is said, not shown.
- Claims: social "Fed day pump/dump" narratives. No backtests collected.

**Flaws:**
- **Source quality for the multiples:** the "about 2x" figures come from M1 alone. Only M3 is a real measured daily result, and only M2 is an intraday academic one (3 years old). Do not size anything off the 1.9x-3.0x multiples. They are not reproducible (see M1 inconsistency).
- **Regime:** M2 and M1 tie the effect to the 2021-2022 inflation shock (M1: CPI days 79% more volatile in 2022). The multipliers may shrink or grow in the current regime.
- **Spread and slippage at release:** the Researcher says first-minute spreads are wider but did not measure. Unmeasured is not zero. For a manual trader, a stop set inside the release minute can fill far from its level.
- **Direction:** M3 finds no drift (CARs near zero, p=0.937). M2 finds a 4-hour reversal. M1 says price is back near its start by the next day. Nothing supports a directional rule.
- **Holdout:** no backtest exists, so there are no trades, no t-stat, no holdout.

**Allowed use if SHRINK (overseer-proposed parameters, not from a source; the Researcher's Test 4A should tune them):**
1. **No new entries** from 30 minutes before to 4 hours after an FOMC statement. Dec 9, 2026: 2:00 p.m. ET statement = 12:00 Denver; block 11:30 to 16:00 Denver. The 4-hour length covers M2's reversal window.
2. **CPI / NFP** (typically 8:30 a.m. ET = 06:30 Denver; verify each date on the BLS calendar, which nobody has done): no new entries from 15 minutes before to 2 hours after. M1 says volatility "lasts about an hour in most cases".
3. Open positions already carrying a stop keep the stop. No widening of stops or size to "ride" the event. The 0.5% risk, 1x exposure and 2% daily-stop rules apply unchanged.
4. M3 shows FOMC abnormal volatility still significant on days +1 and +2 in some estimators, so day-of-event size stays at or below normal and is never increased.
5. Dec 9 FOMC is a live out-of-sample event for the Researcher's Test 4D. Record only, no trading from it.

## Idea 5: Korean exchange listings (Upbit/Bithumb)

**Verdict: REJECT for entry use.** Allowed only as a do-not-chase flag: if a token has just spiked on an Upbit or Bithumb notice, no new entry in it that day.

**Source checks:** K1, K3, K4, K5 (abstract), K2 (via mirrors) verified. K2 is not independent of K1: it is a Foresight News translation of an FP Research article (author Rejamong) from the same research desk as K1 (Ponyo), and it measures volume, not first-day returns. K4 cites K1 by name. The Researcher's file (and the index header "second independent summary") counts K1+K2 as two sources. They are effectively one desk. K2 also says "The fact that the listing premium remains effective today shows that genuine buyers still exist", which is less bearish than the "dying" headline. K8 (Ante, 2019) and K6 (Binance Square post) were not opened by me.

**Evidence class:** K1 is a research-desk descriptive dataset (Upbit fresh listings, Jan to Aug 2026; no sample size for the pre-June-15 group; no base price definition; author may hold tokens). K3 is anecdotal and dated. K5 is abstract-only. K8 is old. K6 is an unaudited self-tally. There is no backtest with fees or fills.

**Rug/pump checklist (unknown = REJECT):**
| Flag | Status |
|---|---|
| Concentrated supply / holder distribution | Not examined for any token. **Unknown = REJECT.** |
| Thin liquidity / spread | Offshore spreads "not measured". K1 notes turnover medians in won but not order-book depth. **Unknown = REJECT.** |
| Upcoming unlocks | Not checked per listing. **Unknown = REJECT.** |
| Wash/bot buying | K3: "traders and algorithms are closely observing each new listing". Bots front-run the notice. Not measured. |
| Dev wallets funded by rug wallets | Not examined. **Unknown = REJECT.** |
| Catalyst | K3: "A blockchain does not get 20 times more useful in five hours. What changed ... was access." Catalyst is the listing itself, which outsiders can front-run. |
| Dump pattern | K1: among pumps over 40%, day-7 close sat 20-65% below day-1 high, median 45%, in both regimes. 8 of 14 listings since June 15 closed day one below the open. |
| Project-side supply tactics | K6 suggests restricting deposits/withdrawals. The Researcher flags it. Unverified. |

**Flaws:** survivorship in the narratives (ELSA, EDGE, SLX, RITUAL). Decay is documented by K1: median first-day gain from 42% to 10% after June 15. The Dec 2 Ritual and MEME moves show it still happens, but the figures are "highs", not fills (BeInCrypto "more than 20 times" vs BigGo "+1600%").

**Practicality:** KRW rails are needed for the Upbit leg. The move happens within minutes (K3: about 40 minutes to double; K4: Upbit blocks buys for about five minutes at open). Manual entry cannot catch that. Whether any given Upbit-listed token is even on Binance.US was not checked by the Researcher. The Owner would have to check each token. Buying on Binance.US after the move means buying after the front-runners.

## Idea 6: Token unlock events

**Verdict: SHRINK, pre-entry avoid filter only.** Shorting around unlocks: **REJECT** (no perps on Binance.US, and no source shows an edge after borrow and funding). "Short before every unlock" and "unlock = guaranteed dump": **REJECT.**

**Source checks:** U1, U2, U3 verified in full. All three are commercial (a market maker, a data vendor, a data vendor with terminals to sell). The Researcher disclosed this.

**Evidence class:**
- Measured: U1 (40 tokens, 16,000+ composite vesting events, 30 days before/after, ETH-normalized, no CIs, no non-unlock baseline), U2 (164 to 236 events, the controlled matched-peer test is the only one with a baseline), U3 (12,350 events, size vs volume only, no returns).
- Claims: U1's behavioral explanations (market makers, hedging).
- Simulated: none.

**Flaws:**
- **Confounding:** U2's own raw median (-16.26% vs BTC, 72.5% lower) collapses to -2.57% (p=0.42) for established tokens after matching. U1's "90% negative" has no non-unlock baseline and overlapping linear unlocks (the Researcher's inference; U1 also admits the overlap).
- **Where the effect lives:** newly listed tokens at -16.02% matched-peer median (U2). The effect in the one controlled test sits in new/thin-float tokens, which are also the costliest to trade.
- **Single-cycle sample** (U2 says so). ApeCoin showed a positive pre-cliff gain of about 16% (size-weighted) and TRUMP rose through a supply increase of more than 20% after a short squeeze. Sign is not fixed.
- **No costs:** nobody read a backtest with fees, borrow or funding. U2 says the edge after those costs is unsettled.
- **Holdout:** none. No trades, no t-stat.
- **Event data quality:** U3 says about a third of 2026 unlock value was forward-dated after its May 7 snapshot. Schedules change.

**Allowed use if SHRINK (overseer-proposed parameters):**
1. Before any new spot buy, check an unlock calendar. **If the schedule cannot be found or is unverified, no entry** (unknown = REJECT).
2. **No new entry** in a token with an unlock in the next 30 days that is either (a) at least 25% of its average daily volume (U3's screen, applied without U3's $30M ADV floor; sub-floor names are the riskiest) or (b) large relative to float or market cap. U2 says size relative to a thin float drives the drop.
3. Tokens younger than 12 months: treat any large unlock inside 30 days as a block (U2: -16.02%).
4. This filter can only block or shrink. It cannot justify a buy before or after an unlock.

## What the Researcher must fix or provide for a better verdict

**Source and accuracy fixes:**
1. Correct the S1 date (online 2026-10-13; issue date separate), the E2 label (Journal of Alternative Investments 27(4), 2025), and the S5 author list and version (Chan Kim and Peter Reinhard Hansen; v2 dated 2026-07-16).
2. Stop counting K1 and K2 as two independent sources. They are the same research desk, and K2 does not measure first-day returns. K4 cites K1.
3. Add the Binance 2026-01-02 funding-interval change (revert to 4h after 16 calm hourly rates) and read the full announcement. Re-check F3's snapshot date.
4. Note M1's non-reproducible baseline (stated 0.2% vs multiples that do not divide out) and keep it out of any sizing number.
5. Save the S10 Coinbase check as a script plus data file in the brain so it can be rerun. State the exact venue, endpoint and timezone handling.
6. Read the full text of F6 and F7 (not abstract only), and confirm F7's up-day/down-day timing. Say whether F6's non-overlapping test is on 24h blocks and how many events remain.
7. Verify CPI and NFP dates from the BLS calendar and the Dec 8-9 timing again on Dec 8. Check the Fed's own release page after the fact.
8. Read DWF Labs' primary study; read Keyrock's methodology on "composite events" and Tokenomist's own study page; read M2 beyond the abstract.

**What is needed before any idea moves past SHRINK:**
- **Backtest design:** pre-registered rule, fees and spread for Binance.US (use actual fee tier), slippage at the event minute for macro, no look-ahead (use only data known at entry), block bootstrap or non-overlapping samples, multiple-testing correction across hours and days.
- **Sample and significance bars:** at least 100 independent trades with t-stat above 3, plus a time-split holdout (fit before 2025, test 2025-2026, and a post-publication window of 2026-09 onward when the data exists).
- **Idea-specific data:** an unlock calendar with date, percent of float, percent of ADV and token age (Test 6A); an Upbit notice timestamp list with prices on a venue the Owner can use (Test 5A); funding history aligned to spot with Binance.US pairs checked.
- **Idea 5 safety package, per token:** holder concentration, order-book depth, upcoming unlocks, dev-wallet funding trace, Binance.US listing status. Without it, REJECT stands.
- **Team pipeline:** backtest, then 30 days paper, then small size, then the Owner's own approval. Every allowed use above sits inside the team rules: 0.5% risk per trade, 1x maximum exposure, reward:risk at least 1.5, 2% daily loss stop, maximum 5 open positions, a stop with every buy.
