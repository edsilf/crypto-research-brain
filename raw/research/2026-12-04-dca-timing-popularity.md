# DCA timing popularity: day, date, and hour for recurring crypto buys

Written: 2026-12-04 12:30:12 MST (box clock America/Denver). Author: Crypto Researcher, assignment from the Owner via Lead Brain (Firecrawl approved for this job only). Paper / research only. No trading. No funds were moved. No accounts were created. No data was pulled from any exchange API. Nothing was signed in to.

Question: what is the most commonly recommended timing for recurring crypto buys (DCA) — day of week, day of month, and time of day (with timezone) — for weekly, biweekly, and monthly schedules?

Evidence class: this note is a **dated literature tally**. Figures below are **claims as published** by the cited pages, or **folk statements** as they appeared in those pages, fetched on 2026-12-04. We did **not** re-run any backtest. Where a page omits a method detail, it is marked **not measured**. Published studies that used global Binance or OKX candles are cited as labelled background context only; those venues were not queried from this box.

Plain-English summary: the most common recommendation across exchange blogs and the more careful backtests is that **weekday and hour barely matter**. Among sources that still name a slot, **Monday** is the most repeated weekday, **Friday ~03:00 America/New_York** is the most precise recent weekly hour (River, January 2026), **end of Sunday / start of Monday UTC** is the most repeated folk weekend rule, and **the 1st and the 15th (or payday)** is the most common monthly / semi-monthly convention because platforms and pay cycles use it, not because it is shown to be cheaper. Reported cost gaps in the data-backed tests are typically a fraction of a percent to about 0.77% between best and worst slots, or about 1–3 percentage points of return over multi-year weekly plans. Those published gaps are far below the binding Kraken-primary 2x hurdle (about 3.20% round trip). Popularity is not evidence.

---

## Method

- Free WebSearch and WebFetch first. Firecrawl used only where WebFetch/curl were blocked (Swan FAQ, Cloudflare) or as a failed Reddit attempt. Target was <= about 15 Firecrawl calls; 4 were attempted.
- No Firecrawl `search` calls. No sign-in. Deribit was not used. Global Binance and OKX were not queried; only already-published articles that name those venues as their price source are cited, as labelled background.
- "Recommend" in the tally means the source tells a reader to use that slot, or names it as the best / preferred time. A backtest that reports a cheapest day but concludes the gap is noise is counted under **findings**, not under **recommendations**.
- Distinct sources = distinct URLs / publications (a Reddit post and its commenters in the same thread are not each a source unless noted). Comment-level folk remarks are listed under folk wisdom with the thread link, and are not added to the recommendation counts.
- Retrieval dates are 2026-12-04 unless a page carries its own byline date, which is also recorded.

Coverage gaps (not measured in this pass): no Glassnode, Kaiko, or CoinGlass article with a usable DCA day/hour result was found in the searches used. Bitbo's average-daily-returns chart page loaded, but the numeric bars were not in the fetched HTML. No dedicated r/BitcoinMarkets or r/CoinBase thread on this question was identified. Several Reddit comment sections were truncated or blocked, so comment tallies are incomplete.

---

## Tally (compact)

Counts are distinct publications that **recommend or prefer** the slot, not findings that merely observed it.

### What to do

| Advice | Distinct sources | Notes |
|---|---:|---|
| Consistency over timing; no reliable best day/hour | 10 | The modal advice. Kraken, Coinbase, River 2023 and 2026 (as the main takeaway), TabChart, StackPoint, Bitcoin DCA Calculator, Edge or Myth, AI Quant Guide, Janorium. |
| Use payday / cash-flow timing | 3 | Cash App lists paycheck use; Coinbase 2019 example uses the 15th; r/BitcoinBeginners OP treats the 15th as the common example. |

### Weekday (weekly or biweekly)

| Timing | Recommend / prefer | Data-backed "cheapest in sample" (not a recommendation) | Folk mentions in threads |
|---|---:|---:|---|
| Monday | 2 | 3 | several |
| Friday, especially early US morning | 1 | 2 | few |
| Sunday / weekend | 1 (River 2026, secondary to Friday) | 0 as a stable winner | several (common Reddit folk claim) |
| Thursday | 0 | 3 | 1 post + 1 comment |
| Wednesday | 0 | 2 | 1 short-window post |
| Saturday | 0 | 1 (2 of 4 windows in one study) | few |
| Tuesday | 0 | 0 as a full-sample winner | 1 comment |

Monday "recommend / prefer": River 2023 weekly finding presented as the best weekly day; r/CryptoCurrency post concluding end-Sunday / start-Monday UTC. Janorium, CoinGecko, and Edge or Myth **found** Monday strong on some metrics but did not recommend timing on it (Janorium: "not a lever"; Edge or Myth: "MYTH"; CoinGecko is next-day returns, not DCA cost).

Friday recommend: River 2026 names Friday 03:00 EST as best of 168 weekly hours, with weekends as a fallback. StackPoint found Friday cheapest over 2018–2026 but tells the reader to pick a day they can keep.

### Day of month (monthly or 1st-and-15th)

| Timing | Recommend / prefer | Findings | Folk / platform |
|---|---:|---:|---|
| 1st and/or 2nd | 1 (River 2023, theoretical, weak sample) | River 2023; AI Quant Guide 1st was cheap in one 3-year window but not the winner | — |
| 15th, or 1st and 15th | 0 as a "cheapest day" claim | AI Quant Guide past-3y BTC: 15th slightly dearer than daily DCA | Coinbase and River offer 1st-and-15th as a product frequency; Coinbase 2019 works an example from the 15th; Beginners thread says many examples use the 15th |
| Payday (whatever the pay date is) | folk / product use-case, not a price claim | not measured | Cash App; general Reddit cash-flow advice |
| Avoid last 3 days of the month | 1 (River 2023, caution) | River 2023 | — |
| A fixed early-month day such as the 5th | 0 | AI Quant Guide: 5th cheapest for several coins in the past 3 years; winner changes by period (5th, 11th, 17th, 28th) | — |

### Time of day

| Timing | Recommend / prefer | Data-backed sample winner | Folk |
|---|---:|---:|---|
| Friday 03:00 America/New_York (01:00 America/Denver) | 1 (River 2026, weekly) | River 2026 only, among pages read | — |
| 12:00–13:00 America/New_York | 1 (River 2023, daily, 12-month window) | River 2023 | a few Reddit comments near the US cash-session open, different hours |
| ~10:00–11:00 UTC | 0 | TabChart 10:00 UTC; StackPoint 11:00 UTC (hour effects 0.15%–0.22%) | — |
| 00:00 UTC / end of prior UTC day | 1 as a folk conclusion (r/CryptoCurrency 2021, end-Sunday) | many backtests **execute** at UTC daily close or open; that is a method choice, not a finding that midnight is cheapest | timezone confusion is common |
| Late evening UTC (~21:00–00:00) | 0 (several studies flag it as slightly dearer) | TabChart 22:00 UTC dearest; StackPoint 23:00 UTC dearest | — |

---

## (A) Data-backed claims

Each item states sample, asset, method, evidence class as published, and fee treatment. Figures are the authors' unless noted "not measured".

1. **River, 6 January 2026**, [Does timing matter for recurring bitcoin buys?](https://river.com/content/dca-research-2026). Asset: bitcoin. Period: January 2023 through October 2025. Method: daily buys at each of 24 hours; weekly buys at each of 168 day-hour slots. Venue of the price series: **not stated** in the fetched article. Fees / spread: **not stated**. Prices "normalized to account for… weekly appreciation" (without that, start-of-week would win). **Measured (authors' backtest), not re-run here.** Daily best vs worst: 0.08% (best 11:00 EST, worst 19:00 EST). Weekly best vs worst: 0.77% (best Friday 03:00 EST, worst Wednesday 21:00 EST). Authors' illustration: a $100 weekly buy would have resulted in $253 more bitcoin at the best time than at the worst. They also write that "a 0.34% cost advantage won't meaningfully change long-term outcomes"; the 0.34% figure's exact derivation is **not stated** in the fetched text (possible typo or a different comparison; not measured here). Fallback: "Avoid… Wednesdays. Early Friday mornings tend to perform best; otherwise, weekends are generally preferable." They say Friday mornings are not guaranteed to stay best. **Hype / bias:** River sells zero-fee recurring buys.

2. **River / Sam Wouters, 21 November 2023**, [Is There a Best Time and Day to DCA Bitcoin?](https://river.com/content/best-time-and-day-to-dca-bitcoin) and the r/Bitcoin cross-post on [21 November 2023](https://www.reddit.com/r/Bitcoin/comments/180od9h/research_is_there_a_best_time_and_day_to_dca/). Price source: CoinMarketCap daily high/low timestamps, 4,860 days since 2010; a 12-month slice November 2022–October 2023; a five-year $10 weekly example at 12:00 Eastern. Fees: **not stated**. **Claim / authors' measured ratios, not re-run.** Daily, past 12 months: 12:00–13:00 Eastern had "over 3 times as many price bottoms than peaks" and a "4.37% theoretical advantage" vs the day's average (6.28% chance of the daily low vs 1.91% chance of the daily high). Weekly, since 2010 and in the last 12 months: Mondays had the highest odds of the weekly low vs weekly high; "14.36% theoretical advantage" in the past year; Friday 10.94% in the past year but only 2.15% historically. Monthly, since 2010: 1st and 2nd had the highest odds of the monthly low (6.83% and 3.73% theoretical); last three days skewed toward monthly highs; authors say the monthly sample is the weakest. Practical backtest they report: $10 each week at 12:00 Eastern for five years, $2,610 invested, estimated profit Monday $4,628.20 vs Thursday $4,572.55, a $55.65 / 1.2% gap, which they say is the achievable advantage once intra-day timing variance is included. **Hype / bias:** same River product; "theoretical advantage" is easy to over-read against the 1.2% practical figure they also publish.

3. **TabChart / Vladyslav Fedoniuk, 4 November 2026** (computed 8 October 2026 on prices to 30 September 2026), [Best Day and Time to Buy Bitcoin: 9 Years Backtested](https://tabchart.com/best-day-to-buy-bitcoin). Asset: BTCUSDT and ETHUSDT. Source: **Binance public data archive** (labelled background; not pulled here). Period: 17 August 2017–30 September 2026; 475 complete weeks; 3,302 complete BTC days. Method: $1 at each weekday's daily close (Monday = close at 00:00 UTC Tuesday); $1 every day at each UTC hour close. Fees not included ("the same for every day and hour"). **Measured (authors), with a permutation test.** Thursday cheapest (−0.35% vs everyday), Saturday dearest (+0.25%), 0.60% best-vs-worst; p = 0.81 on 10,000 within-week shuffles. Cheapest weekday changed every year (Monday in 3 of 10 years). Counting partial weeks had doubled Thursday's apparent edge (a start/end artefact). Hour: 10:00 UTC cheapest (−0.08% BTC), 22:00 UTC dearest (+0.14%), 0.22% gap, p = 0.060; late-evening UTC slightly dearer in most years, but they do not treat it as a rule. Conclusion: no reliably cheaper day or hour. **Hype / bias:** page promotes the TabChart app.

4. **StackPoint, fetched 2026-12-04**, data downloaded 23 November 2026, [Best Day to Buy Bitcoin: 462-Week OKX Backtest](https://stackpoint.space/en/research/best-day-and-time-to-buy-bitcoin-backtest). Asset: BTC-USDT spot. Source: **OKX public API** (labelled background; not pulled here; OKX US eligibility was **not re-checked** in this note). Period: 15 January 2018–22 November 2026, 462 full weeks. Method: $100 weekly at the daily open (00:00 UTC); daily hour test on 3,234 complete days. Flat 0.1% fee per buy. **Measured (authors).** Friday lowest average cost (−0.29%), Thursday highest (+0.27%), 0.56% gap. Monday second (−0.17%). Hour: 11:00 UTC cheapest, 23:00 UTC dearest, 0.15% gap; 04:00–12:00 UTC slightly cheaper, 20:00–01:00 UTC slightly dearer. First half (to June 2022): Friday cheapest; second half: Monday cheapest, Friday fourth; spread shrank to 0.35%. Year-by-year cheapest day changed almost every year. Authors: pick a day you can keep; fees and cycle dwarf the calendar. **Hype / bias:** page also discusses their R4 model and links an OKX how-to.

5. **Bitcoin DCA Calculator, fetched 2026-12-04** (figures recomputed daily; week-by-week test uses Coinbase daily closes 23 July 2015–30 November 2026, 592 weeks), [Best Day of the Week to Buy Bitcoin?](https://btcdollarcostaverage.com/best-day-to-buy-bitcoin). Asset: bitcoin. Source: Coinbase daily closes from 20 July 2015; earlier prices from blockchain.info at 00:00 UTC. Method: each day's close vs the geometric average of the seven days centred on it, then average by weekday. Fees excluded in the weekday table. **Measured (authors), with a randomization check.** Cheapest Thursday (+0.10% vs its week), dearest Wednesday (−0.16%), 0.26% gap, each average within about ±0.23%; none larger than its own margin of error. Best-vs-worst gap at least as large in 63% of 2,000 within-week shuffles. A naive 18 August 2010–3 December 2026 $100-per-weekday plan finishes 6.22% apart, but they say about 64% of each plan's bitcoin came from the first 10 purchases (all by 26 October 2010), so that gap is mostly the early weeks. They also note the 0.26% weekday gap is smaller than published platform fee differences they checked on 12 October 2026. Conclusion: no weekday this data can tell apart from chance.

6. **Janorium, 15 October 2026**, [The best day of the week to buy Bitcoin: a DCA backtest](https://janorium.com/articles/best-day-to-buy-bitcoin-dca-backtest). Assets: BTC and ETH. Source: **Binance spot daily candles** (labelled background; not pulled here). Period: 6 January 2020–27 September 2026, 351 weeks. Method: 25 USDT at that weekday's daily close (00:00 UTC of the next day), 0.1% fee and 0.05% slippage, returns on a 10,000 USDT account (8,775 USDT invested). **Measured (authors).** BTC returns +170.30% Monday vs +168.22% Wednesday (2.08 points); ETH Monday +142.27% vs Saturday +138.85% (3.42 points). Winner changed year to year. Conclusion: weekday is a detail, not a lever. "Monday" means the candle that closes 00:00 UTC Tuesday.

7. **AI Quant Guide, data as of 29 November 2026**, [Best Day to DCA: Weekday and Day-of-Month Data for 6 Coins](https://aiquantguide.com/en/research/best-day-to-dca/). Assets: BTC, ETH, BNB, SOL, XRP, DOGE. Source: **Binance spot UTC daily closes** (labelled background; not pulled here). No fees or slippage. Method: average cost vs daily DCA. **Measured (authors).** BTC weekly gaps 0.4%–1.2% across four windows. BTC cheapest weekday: Saturday (past year and past 5 years), Friday (past 3 years), Thursday (since 17 August 2017 listing). Past-3-year BTC month-day grid (days 1–28 only): 5th lowest (−2.0% vs daily), 21st highest (+1.4%), 3.5% gap; 1st −1.8%; 15th +0.4%. Since listing, BTC cheapest calendar day is the 17th. Cheapest day-of-month "keeps changing… (28th, 5th, 11th, 17th)". Daily / weekly / monthly average costs almost the same. Authors: not worth adjusting a plan for the weekday. **Hype / bias:** site offers a calculator and an AI backtest prompt.

8. **CoinGecko / Loke Choon Khei, updated 14 May 2026**, [The Best Days to Buy Bitcoin](https://www.coingecko.com/research/publications/best-days-to-buy-bitcoin). Asset: bitcoin, CoinGecko USD at 00:00 UTC, 1 May 2013–8 May 2026, 4,753 observations. Method: **forward next-day (and 7-day, 365-day) returns after buying on a calendar day**, not average cost of a recurring plan. **Measured (authors).** Monday and Wednesday +0.38% average next-day return; Thursday −0.09%; weekend vs weekday  +0.22% vs +0.21%. US holidays +0.77% vs +0.19% non-holidays. One-year holding returns for the seven weekdays sit in a 142.15%–144.56% band (2.4 points). A "Monday" here is UTC midnight, "approximately Sunday evening for US Eastern Time users." This is not a DCA cost ranking and should not be tallied as one.

9. **Edge or Myth, 10 November 2026**, [Best day to buy Bitcoin? Every weekday since 2014 tested](https://edgeormyth.com/tests/bitcoin-day-of-week/). Asset: bitcoin USD daily closes 18 September 2014–8 November 2026, 4,435 daily changes, 633 complete weeks; venue of the close series **not named** in the fetched page. Rules written before computing. Fees left out of the weekly-buyer comparison. **Measured (authors), pre-registered pass/fail.** Average daily change: Monday +0.48%, Wednesday +0.26%, Thursday −0.02%. The Monday lead faded after 2020 (2021–2026 Wednesday +0.38%, Monday +0.26%). Luck test on the best day: p = 0.0514 (just above their 0.05 bar). Weekly $100 buyers: Wednesday got 0.72% more bitcoin than Friday over the whole period; in 2021–2026 Monday's buyer did best and Wednesday's worst, 0.25% apart. Monday was the week's lowest close in 26.5% of weeks, vs 25.5% in a random-order control (first-day-of-week artefact). Weekends calmer, not cheaper. Verdict: **MYTH**.

10. **r/Bitcoin, 19 March 2025**, [Best Day to DCA into Bitcoin...](https://www.reddit.com/r/Bitcoin/comments/1jf83aa/best_day_to_dca_into_bitcoin/). Informal user test: bitcoin "from 2018", 377 weeks, $100 per weekday (method, venue, hour, and fees **not fully stated**). Thursday 2.726639 BTC vs Wednesday 2.712952; author says the day "doesn't really matter" (about 0.01 BTC over seven years). **Claim, incomplete method. Not a formal study.**

11. **r/CryptoCurrency, about August 2021** (fetched 2026-12-04; page showed "5y ago"; body uses data to 14 August 2021), [Best day to DCA according to historical data](https://www.reddit.com/r/CryptoCurrency/comments/p45py4/best_day_to_dca_according_to_historical_data/). User used https://dcabtc.com/. Periods: 5 January 2020–14 August 2021, and a longer run from 1 January 2013. $100/week profits: in 2020–21 Monday +236.22% best, Friday +216.88% worst; from 2013 Monday +13,914.80% best. Author then concludes "end of sunday/start of monday" because the tool used the day's starting price, and notes UTC vs local candle open. Fees **not stated**. **Claim, tool-mediated, timezone-sensitive. Not re-run.**

12. **r/Bitcoin, 9 October 2021**, [Best Day to DCA (past 6 months)](https://www.reddit.com/r/Bitcoin/comments/q4u0w6/best_day_to_dca_past_6_months/). User compared closing prices 1 May–3 October 2021 for Sunday, Monday, and Wednesday only: Wednesday $42,021, Monday $42,082, Sunday $42,560 (about 1%). Author had previously found Sundays nearly 2.5% lower and had been buying Sundays; concludes it does not matter, will still buy Wednesdays. **Claim, short window, three days only.**

Kraken Learn, 27 May 2026, [Dollar-cost averaging: A complete guide](https://www.kraken.com/learn/dollar-cost-averaging): "There is no 'right' time to DCA into crypto." Mentions that someone who wants an optimum could research history, but the premise of DCA is not needing to time the market. No day/hour study in the fetched page. **Product education, not a backtest.** **Hype / bias:** Kraken product page.

Coinbase blog, 7 June 2019, [When is the “perfect time” to buy cryptocurrency?](https://www.coinbase.com/blog/when-is-the-perfect-time-to-buy-cryptocurrency): no perfect time; explains DCA with an example of $100 every two weeks, and a Litecoin case study of $200 monthly starting **15 October 2018**. That 15th is an example date, not a cheapest-day finding. **Hype / bias:** Coinbase product blog, 2019.

Bitbo, [Bitcoin Average Daily Returns](https://charts.bitbo.io/avg-daily-returns/): chart of average daily return by weekday. Numeric values were **not in the fetched HTML** (not measured). The page text says historical averages can be used to "identify days that historically show lower prices" but does not publish a recommended slot in the fetched text.

Glassnode, Kaiko, CoinGlass: **no usable DCA timing study found in this pass** (not measured).

---

## (B) Folk wisdom

Repeated claims, usually without a dated method:

- **"Sunday or the weekend is cheaper / has dips."** Stated as received wisdom in r/CryptoCurrency (August 2021 post: "I often read on this sub that it's best to do weekly DCA on a sunday, because of the weekend dips"), r/BitcoinBeginners (page showed "6y ago" on fetch, about late 2020: OP had "read that Sundays are a good day to limit buy" and considered the Sunday closest to the 15th), r/strikebtc [Best Time to DCA?](https://www.reddit.com/r/strikebtc/comments/1iej67j/best_time_to_dca/) (page showed "2y ago"; OP "Feel like its between Sunday/Monday"; comments were not fully retrieved), and r/Bitcoin 7 September 2024, [Best time of day to set a daily recurring DCA buy?](https://www.reddit.com/r/Bitcoin/comments/1fb8f1h/best_time_of_day_to_set_a_daily_recurring_dca_buy/) (comment: Sunday and Monday, "on Sunday the price is generally lower"). The more careful published tests above do **not** find a stable weekend discount.
- **"Monday is statistically best."** Comments in the 7 September 2024 r/Bitcoin thread ("Statistically. MONDAY"; another commenter "Statistically, Mondays tend to be the best. I can't find the exact report though"). Likely echoing River 2023 or similar. Not independently sourced in those comments.
- **"Buy on payday / the 15th / the 1st."** Cash-flow rule, not a price rule. r/BitcoinBeginners thread: "Many DCA examples use the 15th of the month, I assume because this is the furthest day away from the end of the money… and when many workers receive their salaries." Cash App's bitcoin Auto Invest help lists "put a portion of your paycheck into Bitcoin" as a use case ([Auto Invest (Bitcoin)](https://cash.app/help/us/en-US/31091-auto-invest), fetched 2026-12-04).
- **Time-of-day anecdotes** in the 7 September 2024 r/Bitcoin thread, all unsourced or short-window: "9:30–10:00am CST" over "the past 45 days"; "Right after 10 AM eastern"; "Early in the trading day"; "5am, but that will more than likely depend on the country you are in"; "4:20 every day" (joke). Not tallied as recommendations.
- **One 14 July 2026 r/Bitcoin comment** in [What is the best way to DCA?](https://www.reddit.com/r/Bitcoin/comments/1uvw69q/what_is_the_best_way_to_dca/): "Tuesday afternoon before the market closes" as a "rare moment of lesser volatility." Anecdote only.

---

## Platform defaults (as documented)

None of the help pages below document a single default weekday or clock time that every new recurring buy is placed on. Execution usually follows the time or funding event of setup.

- **River** ([recurring buys help](https://support.river.com/hc/en-us/articles/50061352349715-What-are-recurring-buys), updated 26 October 2026): frequencies include hourly, daily, weekly, **bi-weekly**, **1st and 15th**, and monthly. Example: a weekly buy started Wednesday at noon repeats at noon on Wednesdays. Time is the timezone of setup and stays on that wall clock through DST. Bank-funded daily/hourly plans are debited "once a week between Mondays and Fridays," which is a funding schedule, not a claimed best trade time. **Hype / bias:** product docs; River also advertises zero fees after the first or second order depending on frequency.
- **Coinbase** ([How to set up recurring buys](https://help.coinbase.com/en/coinbase/trading-and-funding/buying-selling-or-converting-crypto/how-can-i-create-or-cancel-a-recurring-transaction), fetched 2026-12-04): frequencies **weekly, 1st and 15th, monthly**. A one-time buy of the recurring amount **executes immediately** at setup; later buys follow the chosen schedule. No default clock time documented. Amount and frequency cannot be edited in place.
- **Strike** ([How do I schedule recurring purchases?](https://strike.me/us/en/support/how-do-i-schedule-recurring-purchases/), fetched 2026-12-04): user chooses frequency, then a **start date and time**; later purchases keep that interval and time. No default weekday or hour documented in the fetched page.
- **Swan** (FAQ pages scraped 2026-12-04 because WebFetch and curl received Cloudflare 403): [frequency options](https://help.swanbitcoin.com/hc/en-us/articles/4404293314327-What-are-the-frequency-options-for-recurring-purchasing-plans) — daily, weekly, monthly only; **no hourly or biweekly**. [Weekly day](https://help.swanbitcoin.com/hc/en-us/articles/360047157033-Can-I-choose-the-day-of-the-week-my-weekly-recurring-Bitcoin-buys-happen) — user can pick the next transfer date (any day of the week). [Execution time](https://help.swanbitcoin.com/hc/en-us/articles/360056820654-What-time-do-Swan-s-recurring-purchases-happen-How-can-I-see-when-my-Bitcoin-was-purchased) — ACH-funded plans "executed as soon as we initiate a bank transfer"; daily follow-ons "generally… at roughly the same time each day" but not guaranteed. No clock-time default. The same FAQ states Swan does not "time purchases to try to [beat] the market" and describes buying bitcoin and setting the customer price with a difference kept by Swan (spread / execution model; not a timing recommendation).
- **Cash App** ([Auto Invest (Bitcoin)](https://cash.app/help/us/en-US/31091-auto-invest), fetched 2026-12-04): daily, weekly, **every two weeks**, or monthly; example "$20 of Bitcoin every two weeks"; $1 minimum. No default weekday or clock time documented. Paycheck consistency is listed as a use case. (A different Cash App article, 5008-auto-invest, is about **stocks** and market hours; it is not a bitcoin default.)
- **Kraken**: the Learn article and the bitcoin DCA feature page describe daily / weekly / monthly / custom recurring buys and do not document a default day or hour in the pages fetched.

---

## Proposed biweekly schedules (for pre-registration)

These are **popularity-based candidates**, not an edge claim. Any measured benefit must clear **Kraken-primary** all-in costs (amendment 1660d5a2…: max(2×0.80% + measured Kraken p90 spread + 2×p90 slippage at $10k, 0.70%); about 1.60%+ round trip, 2x hurdle about 3.20% RT). Published best-vs-worst gaps above are typically well under that hurdle. Do not treat these as recommended trades.

DST: America/Denver is UTC−7 in MST and UTC−6 in MDT. America/New_York is always two hours ahead of America/Denver. River's "Friday 03:00 EST" is written in Eastern; 03:00 America/New_York = 01:00 America/Denver all year, which is 08:00 UTC in US standard time and 07:00 UTC in US daylight time. A fixed-UTC rule will drift one hour on the Denver/Eastern wall clock at the DST switches. The primary rules below use wall clocks so they stay aligned with the cited River hour; a fixed-UTC twin is given if the Backtester prefers no DST branch.

### B1 — one buy per 14-day cycle, Friday early-Denver (River 2026 hour)

- **Rule (primary):** Buy once every 14 days on Friday at **01:00 America/Denver**. Anchor: the first Friday at 01:00 America/Denver that is on or after sample start. If that instant is before sample start, use the Friday 14 days later. Then every 14 days.
- **UTC:** 08:00 UTC when Denver is on MST; 07:00 UTC when Denver is on MDT. Equivalent to 03:00 America/New_York year-round.
- **Fixed-UTC twin (if needed):** every other Friday at **08:00 UTC**, starting the first Friday 08:00 UTC on or after sample start. That is 01:00 America/Denver in MST and 02:00 America/Denver in MDT (03:00 EST / 02:00 EDT). Label the twin clearly if both are registered.
- **Rationale:** this is the only precise weekly hour a major US bitcoin broker's 2026 study named as best of 168 day-hour slots (Friday 03:00 EST, January 2023–October 2025, 0.77% best-vs-worst, venue and fees not stated). It is a popularity/data-mention candidate, not a forecast.

### B2 — two buys per 14-day cycle, Monday UTC midnight + Friday early-Denver

- **Rule:** In each 14-day cycle, place two buys:
  1. **Monday 00:00 UTC** (Sunday 17:00 America/Denver in MST; Sunday 18:00 America/Denver in MDT).
  2. **Friday 01:00 America/Denver** of that same calendar week (08:00 UTC in MST; 07:00 UTC in MDT).
- **Anchor:** the first Monday 00:00 UTC on or after sample start. The Friday buy is the first Friday 01:00 America/Denver after that Monday. The next cycle starts 14 days after the Monday anchor. If Friday 01:00 America/Denver would fall before sample start, skip that first Friday and keep the Monday anchors on the 14-day grid.
- **Rationale:** Monday is the most often named weekday in both folk discussion and several samples (River 2023 weekly lows; Janorium 2020–2026 returns; the 2021 r/CryptoCurrency "end of Sunday / start of Monday UTC" conclusion). Friday 01:00 America/Denver is the River 2026 hour in B1. Two slots in 14 days combine those popular choices without turning the plan into a weekly schedule.

Remind: popularity is not evidence. Pre-register before any outcome is computed. Costs, if later tested, must be Kraken-primary, not the 0.1% flat fees some studies assumed, and not fee-free.

---

## Firecrawl credit log

The Owner approved Firecrawl for this job only (via Lead Brain, 12:26 MST, 2026-12-04). WebSearch/WebFetch were used first. No `firecrawl_search` calls. No data pulls from exchange APIs via Firecrawl.

| # | Tool | URL or query | When (approx., MST) | Result | Credits shown |
|---|---|---|---|---|---|
| 1 | firecrawl_scrape | https://help.swanbitcoin.com/hc/en-us/articles/360056820654-What-time-do-Swan-s-recurring-purchases-happen-How-can-I-see-when-my-Bitcoin-was-purchased | 2026-12-04, this block | HTTP 200, main FAQ text | **1** (`metadata.creditsUsed`: 1; scrapeId `[agent-id]`) |
| 2 | firecrawl_scrape | https://help.swanbitcoin.com/hc/en-us/articles/360047157033-Can-I-choose-the-day-of-the-week-my-weekly-recurring-Bitcoin-buys-happen | same | HTTP 200, main FAQ text | **1** (`metadata.creditsUsed`: 1; scrapeId `[agent-id]`) |
| 3 | firecrawl_scrape | https://help.swanbitcoin.com/hc/en-us/articles/4404293314327-What-are-the-frequency-options-for-recurring-purchasing-plans | same | HTTP 200, main FAQ text | **1** (`metadata.creditsUsed`: 1; scrapeId `[agent-id]`) |
| 4 | firecrawl_scrape | https://www.reddit.com/r/strikebtc/comments/1iej67j/best_time_to_dca/ | same | Failed: `unsupported_site` / 403, "currently not supported" | **not reported** |

**Firecrawl calls attempted: 4. Successful: 3. Credits reported in responses: 3.** Call 4 did not return a `creditsUsed` field. A team-level `firecrawl_credit_usage` snapshot was not taken (not measured). Swan pages were scraped only after WebFetch and curl both received Cloudflare 403. Reddit comments on r/strikebtc and old.reddit were not recovered beyond the post title and OP text already available from WebFetch.

---

## Source list (fetched 2026-12-04 unless a byline is given)

- https://river.com/content/dca-research-2026 (6 January 2026)
- https://river.com/content/best-time-and-day-to-dca-bitcoin (21 November 2023)
- https://www.reddit.com/r/Bitcoin/comments/180od9h/research_is_there_a_best_time_and_day_to_dca/ (21 November 2023)
- https://tabchart.com/best-day-to-buy-bitcoin (4 November 2026)
- https://stackpoint.space/en/research/best-day-and-time-to-buy-bitcoin-backtest (data 23 November 2026)
- https://btcdollarcostaverage.com/best-day-to-buy-bitcoin (fetched 2026-12-04; series through 3 December 2026 / 30 November 2026 in the week-by-week test)
- https://janorium.com/articles/best-day-to-buy-bitcoin-dca-backtest (15 October 2026)
- https://aiquantguide.com/en/research/best-day-to-dca/ (data as of 29 November 2026)
- https://www.coingecko.com/research/publications/best-days-to-buy-bitcoin (updated 14 May 2026)
- https://edgeormyth.com/tests/bitcoin-day-of-week/ (10 November 2026)
- https://www.kraken.com/learn/dollar-cost-averaging (27 May 2026)
- https://www.coinbase.com/blog/when-is-the-perfect-time-to-buy-cryptocurrency (7 June 2019)
- https://help.coinbase.com/en/coinbase/trading-and-funding/buying-selling-or-converting-crypto/how-can-i-create-or-cancel-a-recurring-transaction
- https://support.river.com/hc/en-us/articles/50061352349715-What-are-recurring-buys (updated 26 October 2026)
- https://strike.me/us/en/support/how-do-i-schedule-recurring-purchases/
- https://help.swanbitcoin.com/hc/en-us/articles/360056820654-What-time-do-Swan-s-recurring-purchases-happen-How-can-I-see-when-my-Bitcoin-was-purchased
- https://help.swanbitcoin.com/hc/en-us/articles/360047157033-Can-I-choose-the-day-of-the-week-my-weekly-recurring-Bitcoin-buys-happen
- https://help.swanbitcoin.com/hc/en-us/articles/4404293314327-What-are-the-frequency-options-for-recurring-purchasing-plans
- https://cash.app/help/us/en-US/31091-auto-invest
- https://www.reddit.com/r/Bitcoin/comments/1jf83aa/best_day_to_dca_into_bitcoin/ (19 March 2025)
- https://www.reddit.com/r/Bitcoin/comments/1fb8f1h/best_time_of_day_to_set_a_daily_recurring_dca_buy/ (7 September 2024)
- https://www.reddit.com/r/Bitcoin/comments/q4u0w6/best_day_to_dca_past_6_months/ (9 October 2021)
- https://www.reddit.com/r/Bitcoin/comments/1uvw69q/what_is_the_best_way_to_dca/ (14 July 2026)
- https://www.reddit.com/r/CryptoCurrency/comments/p45py4/best_day_to_dca_according_to_historical_data/ (about August 2021)
- https://www.reddit.com/r/BitcoinBeginners/comments/jppf6o/best_day_of_the_month_to_dca/ (page showed "6y ago" on fetch; exact post date not independently confirmed)
- https://www.reddit.com/r/strikebtc/comments/1iej67j/best_time_to_dca/ (page showed "2y ago"; comments not fully retrieved)
- https://charts.bitbo.io/avg-daily-returns/ (values not extractable from fetched HTML)
