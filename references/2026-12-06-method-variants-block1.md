# Method variants, block 1 (M-0001 to M-0018 and M-0123): how sources describe running the same strategies

Written 2026-12-06 (box clock America/Denver, MST), Crypto Researcher, job from the Owner via Lead Brain (CFO). Research only. No trades, no funds moved, nothing posted, no accounts created, nothing signed in to. The catalog, preregs and frozen files were not touched.

Purpose: for each catalog method with status "tested" in this block, list the other ways sources and free web resources describe running the same strategy (entries, exits, timings, schedules, parameters, filters, position sizing), written precisely enough for the Backtester to code, so the Backtester can test which versions would have worked over the past ten years.

How to read the evidence labels (as in the brief):
- **MEASURED** = measured backtest with stated data (an author-run test on the data the page names; we did not re-run it).
- **CLAIM** = claim only (a statement or a description of a rule with no result shown).
- **SIM/SCREENSHOT** = simulated or screenshot profits (none were used as evidence below; any such item is named as such).
- "not stated" / "not measured" = the source (or we) did not give it.
- "(excerpt)" next to a source number = I read only the search-result excerpt of that page, not the whole page; numbers from it are as the excerpt printed them.
- **Hype flag** = the publisher sells something tied to the idea (app, exchange, mining machines, bot platform). Flags are plain facts, not verdicts. No pump-and-dump signs (no token promotion, no "guaranteed" returns) were seen in any source below.
- Many sources use Binance, OKX or Bitstamp prices. The team's own data is Coinbase/Kraken (`raw/history10y/`, DATA-INDEX), so published numbers are background, not results for the team's venue.

Scope of this block: 17 tested methods in catalog order, two categories: Recurring buys and buy-and-hold (M-0001 to M-0008, plus M-0123 which sits in the same category) and Active trading rules (M-0011 to M-0018). Natural boundary: next category is Golden ratio / D. Winter phi (M-0019 on).

Prior work this block builds on (not repeated in full): `raw/research/2026-12-04-dca-timing-popularity.md` (DCA timing tally, sources 1 to 9 below, fetched 2026-12-04). Sources 1 to 9 were NOT re-fetched today; their facts are copied from that note.

---

## Sources (numbered)

Dates are the publication or "updated" date the page itself showed. "Accessed" is the day I read it. Sources 1 to 9: accessed 2026-12-04 (prior note). All others: accessed 2026-12-06.

| # | URL | Title | Publisher / author | Publication date | Accessed |
|---|---|---|---|---|---|
| 1 | https://river.com/content/dca-research-2026 | Does timing matter for recurring bitcoin buys? | River | 2026-01-06 | 2026-12-04 |
| 2 | https://river.com/content/best-time-and-day-to-dca-bitcoin | Is There a Best Time and Day to DCA Bitcoin? | River / Sam Wouters | 2023-11-21 | 2026-12-04 |
| 3 | https://tabchart.com/best-day-to-buy-bitcoin | Best Day and Time to Buy Bitcoin: 9 Years Backtested | TabChart / Vladyslav Fedoniuk | 2026-11-04 | 2026-12-04 |
| 4 | https://stackpoint.space/en/research/best-day-and-time-to-buy-bitcoin-backtest | Best Day to Buy Bitcoin: 462-Week OKX Backtest | StackPoint | not stated (data downloaded 2026-11-23) | 2026-12-04 |
| 5 | https://btcdollarcostaverage.com/best-day-to-buy-bitcoin | Best Day of the Week to Buy Bitcoin? | Bitcoin DCA Calculator | not stated (figures to 2026-12-03) | 2026-12-04 |
| 6 | https://janorium.com/articles/best-day-to-buy-bitcoin-dca-backtest | The best day of the week to buy Bitcoin: a DCA backtest | Janorium | 2026-10-15 | 2026-12-04 |
| 7 | https://aiquantguide.com/en/research/best-day-to-dca/ | Best Day to DCA: Weekday and Day-of-Month Data for 6 Coins | AI Quant Guide | not stated (data to 2026-11-29) | 2026-12-04 |
| 8 | https://www.coingecko.com/research/publications/best-days-to-buy-bitcoin | The Best Days to Buy Bitcoin | CoinGecko / Loke Choon Khei | 2026-05-14 (updated) | 2026-12-04 |
| 9 | https://edgeormyth.com/tests/bitcoin-day-of-week/ | Best day to buy Bitcoin? Every weekday since 2014 tested | Edge or Myth | 2026-11-10 | 2026-12-04 |
| 10 | https://bitcoinstraightup.com/bitcoin-dca/ | Bitcoin DCA vs buying the dip: 23 ways, tested | Bitcoin Straight Up / "Mike" | "Updated October 2026" | 2026-12-06 |
| 11 | https://firsthandbitcoin.com/blog/fear-and-greed-dca-backtest-2018-2026 | Buy in fear, sell in greed? We tested it against plain DCA since 2018 | Firsthand Bitcoin (sells mining machines) | 2026-11-19 | 2026-12-06 |
| 12 | https://btcintel.org/bitcoin-dca/ | Best Bitcoin DCA Strategy: Tested Each Day Since 2011 | BTC Intel | not stated | 2026-12-06 |
| 13 | https://cryptera.app/compare-with-dca | Buying Bitcoin Dips vs DCA: 1, 3 & 5 Year Backtest | Cryptera Research (accumulation service) | not stated (5-year chart ends 2026-08-16) | 2026-12-06 |
| 14 | https://cryptoresearch.report/crypto-research/in-10-out-of-10-years-value-average-investing-gave-a-higher-return-than-dollar-cost-averaging-on-bitcoin/ (excerpt) | In 10 out of 10 Years, Value Average Investing Gave a Higher Return than Dollar Cost Averaging on Bitcoin | Crypto Research Report / Demelza Hays | 2020-04-27 | 2026-12-06 |
| 15 | https://github.com/alxfordy/Investing_Backtest_Strategies (excerpt) | Investing_Backtest_Strategies (backtrader DCA vs Value Averaging) | alxfordy (GitHub) | repo created 2022-05-08 | 2026-12-06 |
| 16 | https://cryptokeyhole.com/mayer-multiple-backtest/ (excerpt) | Mayer Multiple Backtest: Does It Work? | CryptoKeyhole | not stated (daily data to 2026-11-11) | 2026-12-06 |
| 17 | https://tickfloor.com/research/claims/mayer-multiple (excerpt) | Does the Mayer Multiple buy zone work? Tested 2018-2025 | Tickfloor | not stated (data to 2025-03-14) | 2026-12-06 |
| 18 | https://follow.finance/guides/mayer-multiple-strategy (excerpt) | Mayer multiple strategy: buy Bitcoin below its 200-day average | Follow (bot platform) | not stated (data to 2026-10-31) | 2026-12-06 |
| 19 | https://www.quant-alpha.kr/blog/bitcoin-dca-backtest-200-day-moving-average-double-buy-vs-weekly-fixed (excerpt, Korean) | Bitcoin DCA backtest: 2x below the 200-day line vs equal weekly amount | quant-alpha.kr | not stated (464 weeks from 2018-01-01, to a Nov 16) | 2026-12-06 |
| 20 | https://cyclewatch.io/ | cyclewatch: Bitcoin, without the noise (Mayer Multiple DCA and Buy-the-dip DCA descriptions) | cyclewatch (app) | not stated | 2026-12-06 |
| 21 | https://btcdollarcostaverage.com/lump-sum-vs-dca (excerpt) | Lump Sum vs DCA for Bitcoin: Every Start Month Since 2010 | Bitcoin DCA Calculator | not stated (windows start Sep 2010 to Dec 2025) | 2026-12-06 |
| 22 | https://www.sonicwallet.com/learn/research/bitcoin-dca-vs-lump-sum (excerpt) | Bitcoin DCA Backtest: Weekly, Monthly or Lump Sum? | Sonic Wallet | not stated ("data as of Nov 1, 2026") | 2026-12-06 |
| 23 | https://whycoinmoves.com/research/bitcoin-dca-versus-lump-sum (excerpt) | Bitcoin DCA vs lump sum: every start month since 2014 | WhyCoinMoves | not stated (closes to 2026-05-23) | 2026-12-06 |
| 24 | https://janorium.com/articles/dca-vs-lump-sum-btc-eth-backtest (excerpt) | DCA or lump sum: a backtest of BTC and ETH | Janorium | not stated | 2026-12-06 |
| 25 | https://dca-signals.com/daily-vs-weekly-dca/ (excerpt) | Daily vs Weekly DCA: Does Bitcoin Buy Frequency Matter? | dca-signals | not stated (Coinbase series to 2026-10-29) | 2026-12-06 |
| 26 | https://www.dcaretro.com/guides/how-often-should-you-dca (excerpt) | How Often Should You Dollar Cost Average? Daily vs Weekly vs Monthly | dcaretro | not stated | 2026-12-06 |
| 27 | https://stepstothewealth.com/dca-weekly-vs-monthly/ (excerpt) | DCA Weekly vs Monthly: 430 Backtests and the Honest Answer | stepstothewealth | not stated (Yahoo data fetched 2026-11-15) | 2026-12-06 |
| 28 | https://www.satuvo.com/en/posts/bitcoin-dca-small-budget-weekly-monthly/ (excerpt) | Weekly vs Monthly Bitcoin DCA Differed by 0.2% Over 3 Years | Satuvo | not stated | 2026-12-06 |
| 29 | https://www.kaggle.com/code/stephsl/bitcoin-buy-the-dip-strategies-v-s-dca (excerpt) | Bitcoin Buy-the-Dip strategies V.S. DCA | Kaggle notebook (stephsl) | not stated (dataset 2017-2023) | 2026-12-06 |
| 30 | https://github.com/erodactyl/backtesting-btc-trading-strategies (excerpt) | backtesting-btc-trading-strategies (ATH-dip strategy) | erodactyl (GitHub) | not stated (period 2020-07-30 to 2025-08-29) | 2026-12-06 |
| 31 | https://www.crinance.com/i-backtested-a-buy-fear-sell-greed-dca-strategy-on-bitcoin-5-year-data-111176.html (excerpt) | I backtested a "Buy Fear, Sell Greed" DCA strategy on Bitcoin (5-year data) | Crinance (forum-style post) | not stated (data May 2021 to June 2026) | 2026-12-06 |
| 32 | https://mydcacalc.com/guides/bitcoin-dca-strategy.html (excerpt) | Bitcoin DCA Strategy: Best Day, Frequency & Backtested Returns (2026) | mydcacalc | not stated | 2026-12-06 |
| 33 | https://medium.datadriveninvestor.com/dca-strategy-using-the-fear-greed-index-surprising-results-dd171529ee39 (excerpt) | DCA Strategy Using the Fear & Greed Index: Surprising Results | Data Driven Investor (Medium) | not stated (2018-03-17 to 2024-09-09 data) | 2026-12-06 |
| 34 | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5209907 and https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf (PDF read in full text) | Catching Crypto Trends: A Tactical Approach for Bitcoin and Altcoins | Zarattini, Pagani, Barbon (Swiss Finance Institute 25-80 / Concretum) | SSRN posted 2025-05-06, revised 2025-10-02 | 2026-12-06 |
| 35 | https://concretumgroup.com/catching-crypto-trends-a-tactical-approach-for-bitcoin-and-altcoins/ | Catching Crypto Trends (summary page) | Concretum Group | not stated | 2026-12-06 |
| 36 | https://ripbacktest.com/posts/turtle-trading-bitcoin-daily/ | Turtle Trading Backtest: Daily Bitcoin, 2017 to 2026 | ripbacktest | spec frozen 2026-10-12, verdict 2026-10-14, corrections to 2026-10-22 | 2026-12-06 |
| 37 | https://www.altrady.com/blog/crypto-trading-strategies/donchian-channel-strategy | Donchian Channel Strategy: Rules and a 9-Year BTC Backtest | Altrady (trading terminal) / Catalin | 2026-04-28 (updated 2026-11-27) | 2026-12-06 |
| 38 | https://boringedge.com/bitcoin-donchian-channel-breakout-turtle-trading-backtest/ | Bitcoin Donchian Channel Breakout (Turtle Trading) Strategy Backtest (2017-2026) | boringedge | not stated (data Sep 2017 to Mar 2026) | 2026-12-06 |
| 39 | https://perproom.com/posts/donchian-channel-breakout-strategy-backtest/ | Donchian Breakout Made 22% on ETH. After Fees, -3% | PerpRoom Research | 2026-11-17 | 2026-12-06 |
| 40 | https://janorium.com/articles/donchian-breakout-crypto-backtest | Donchian breakout on crypto: does it hold up on new coins? | Janorium | 2026-10-30 | 2026-12-06 |
| 41 | https://secuora.net/strategy/donchian-breakout | Donchian 20-bar channel breakout: 12-month backtest on real data | Secuora (backtest platform) | generated 2026-06-12 (data 2025-06-01 to 2026-06-01) | 2026-12-06 |
| 42 | https://quatick.com/marketplace/strategies/qs-trend-breakout-atr (excerpt) | Trend Breakout (ATR) strategy | QuaTick | not stated | 2026-12-06 |
| 43 | https://centralcommand.io/strategies/builtin-donchian-breakout (excerpt) | Built-in Donchian breakout | Central Command | not stated | 2026-12-06 |
| 44 | https://stratbase.ai/en/blog/turtle-trading-strategy-modern (excerpt) | Turtle Trading Strategy for Crypto | StratBase.ai | not stated | 2026-12-06 |
| 45 | https://algotrades.si/blog/backtest-44-trading-strategies-results.html | We Backtested 44 Trading Strategies: Few Survived Costs | algotrades.si / Deepak (runs public paper bots) | 2026-10-12 | 2026-12-06 |
| 46 | https://tradesmrt.com/en/strategies/risk-filters-atr-cmf/ | Professionals Don't Generate Signals - They Filter Them (Lesson 13) | TradeSmrt | 2026-08-03 | 2026-12-06 |
| 47 | https://godric.io/trailing-stops-bitcoin-backtest (excerpt) | Does a trailing stop work on bitcoin? | godric.io | not stated (data to 2026-10-31) | 2026-12-06 |
| 48 | https://quantarenas.com/versus/bitcoin/risk-04-trailing-stop-strategy-vs-trend-17-chandelier-exit/ (excerpt) | Trailing Stop vs Chandelier Exit on Bitcoin | Quant Arena | not stated (common history 2014-09-17 to 2026-11-27) | 2026-12-06 |
| 49 | https://www.nber.org/system/files/working_papers/w25882/w25882.pdf and https://doi.org/10.1111/jofi.13119 (excerpts) | Common Risk Factors in Cryptocurrency | Liu, Tsyvinski, Wu (NBER WP 25882, May 2019; Journal of Finance 77(2), 2022) | 2019-05 / 2022 | 2026-12-06 |
| 50 | https://chartegy.com/methods/strategy/crypto-momentum-quintiles | Crypto momentum (1- to 4-week, quintiles) | Chartegy (summarizes #49) | not stated | 2026-12-06 |
| 51 | https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html | Up or down? Short-term reversal, momentum, and liquidity effects in cryptocurrency markets | Zaremba, Bilgin, Long, Mercik, Szczygielski (Int. Rev. Financial Analysis 78) | 2021-09-27 | 2026-12-06 |
| 52 | https://link.springer.com/article/10.1007/s11408-025-00474-9 | Cryptocurrency momentum has (not) its moments | Grobys, Kolari, Sandretto, Shahzad, Äijö (Financial Markets and Portfolio Management 39(4)) | 2025-03-27 | 2026-12-06 |
| 53 | https://run.unl.pt/server/api/core/bitstreams/4cabf56c-a1c0-4f54-8cbb-b4288b630610/content | A Practical Approach to Cryptocurrency Cross-Sectional Momentum | Gabriel Alexandru Zancu, Nova SBE master's work project | 2021-12-13 | 2026-12-06 |
| 54 | https://www.researchgate.net/publication/354881251 listing snippet for Fičura, "Impact of Size and Volume on Cryptocurrency Momentum and Reversal" (excerpt of a listing only) | Impact of Size and Volume on Cryptocurrency Momentum and Reversal | Milan Fičura | 2023-01 | 2026-12-06 |
| 55 | https://www.tradingview.com/script/yfw8wzma-Taught-to-Trade-Cost-Hurdle/ (search excerpt only) | Taught to Trade - Cost Hurdle | taughttotrade (TradingView) | not stated | 2026-12-06 |
| 56 | https://blog.scalping-algo.com/blog/volatility-gating-thresholds (search excerpt only) | Volatility Gating Thresholds: How to Set Floors and Ceilings | scalping-algo blog | not stated | 2026-12-06 |

Publisher notes (hype flags, plain facts): #1 River sells zero-fee recurring buys; #3 promotes the TabChart app; #10 is a YouTube-channel companion page; #11 sells mining machines; #12 sells an "Intel DCA" product; #13 is an accumulation-service vendor; #18 and #45 and #41 and #39 run bot or backtest platforms; #20 is an app. None is a token promoter.

Common conventions in the day/hour studies (they change the answer, so the Backtester should record which one it uses): "Monday" for several authors means the daily candle that closes 00:00 UTC Tuesday (#3, #6); #4 buys at the 00:00 UTC open; #1 uses EST clock hours; #2 uses 12:00 Eastern; partial weeks dropped in #3; prices normalised for weekly appreciation in #1.

---

## Recurring buys and buy-and-hold

Variant IDs in this category are shared: the pool is defined in full under M-0001 (amount and gating variants, day-of-month, frequency) and M-0004 (weekday and hour slots). Other methods point to pool IDs instead of repeating the rules. "Cost" below means average cost per coin or coins accumulated; where a source reports return on money invested, that is stated.

### M-0001 Monthly on the 1st

**Current tested definition (catalog):** Buy a fixed amount on the first of each month and hold.

**Variants found.** Rules are written for coding; "unit" = one base contribution.

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| RB-DOM | **Different fixed day of month.** Buy a fixed amount on day D of each month at the UTC daily close (or open, as stated by the source). Values named: D = 5 (cheapest of days 1 to 28 over the past 3 years for BTC: -2.0% vs daily DCA; 21st dearest +1.4%; 1st -1.8%; 15th +0.4%; the cheapest day changes by period: 28th, 5th, 11th, 17th; 17th cheapest since the Aug 2017 listing), D = 18 ("least expensive calendar date" since 2011; effect "modest and weakened in the more recent record"), D = 1 or 2 (highest odds of the monthly low since 2010: 6.83% and 3.73% "theoretical advantage"; last 3 days of month skew to monthly highs; River calls the monthly sample the weakest). | #7, #12, #2 | #7 MEASURED (Binance UTC daily closes, no fees, BTC/ETH/BNB/SOL/XRP/DOGE); #12 MEASURED (venue and fees not stated in the part read); #2 MEASURED ratios (CoinMarketCap daily high/low timestamps, 4,860 days since 2010; fees not stated). Hype flag: #2 River, #12 BTC Intel product. |
| RB-PAY | **Payday-aligned day.** Buy on the user's pay date (commonly the 15th or 1st) so the buy lines up with cash flow. | prior note (Cash App help, r/BitcoinBeginners; see `raw/research/2026-12-04-dca-timing-popularity.md`), #26 (excerpt: "lining the buy up with payday matters more than adding more buy dates") | CLAIM (cash-flow rule, not a price result). |
| RB-FREQ | **Other frequency, same monthly budget.** Split the monthly budget into daily buys (budget/days in month), weekly buys (e.g. every Monday at budget x 12/52), or keep monthly. #25: three lanes, $300 per calendar month each, Coinbase daily closes 2015 to 2026-10-29: daily about $9.86, weekly Monday about $69, monthly. #10: from 16 Dec 2017, $10 a day $169,704; weekly $70 $169,718; monthly $168,416 (-0.8%); no fees. #12: weekly vs monthly within about 1% to 2% per dollar since 2011; weekly finished ahead in about 51% of comparisons. #26 (excerpt): "monthly led daily by 0.3% annualized". #27 (excerpt): weekly higher in 50.4% to 50.9% of comparisons. #28 (excerpt): weekly vs monthly differed by 0.2% over 3 years. | #10, #12, #25, #26, #27, #28 | MEASURED (all no-fee or fee-not-stated; #25 to #28 excerpts only). Overlapping windows noted by #27. |
| RB-MA200-2X | **Double unit below a 200-day line.** Weekly (7-day interval) buy at the daily close: 2 units if close < 0.80 x SMA200(close), else 1 unit. Start 2018-01-01 (SMA needs 200 days). Result as published, 464 weeks: invested 553 units, average cost $14,605, value 2,454 units, +343.8% on invested, profit 1,901 units; plain weekly: invested 464, average $16,358, +296.3%, profit 1,375. Starting 2022-01-01 (255 weeks): +64.2% vs +51.8%, profit 194 vs 132 units. No fees, tax or slippage; weeks skipped hold 0% cash. | #19 | MEASURED (price source not named in the excerpt). |
| RB-MA200-PAUSE | **Buy only below the 200-day line.** Weekly 1 unit only when close < SMA200; skip weeks above. Same test: invested 218 units (246 of 464 weeks skipped), average $12,535, +417.1% on invested, profit 909 units vs 1,375 for plain weekly. Straight Up's version: $10 each day only when close < 200-day average, cash waits and counts at face value: $161,859 vs $169,704 plain (-4.6%), longest wait 385 days. | #19, #10 | MEASURED (#10: Bitstamp daily closes, start 2017-12-16, counted 2026-10-06, no fees; #19 as above). |
| RB-AHR999 | **Ahr999-gated units.** Weekly: 2 units when Ahr999 < 0.45; (variant) also skip when Ahr999 > 1.2, otherwise 1 unit. Published 2018-start results: double-only invested 546 units, +317.6%, profit 1,734; double plus pause invested 411, +344.3%, profit 1,415. Ahr999 is defined in the source's separate article (price / 200-day geometric mean x price / a growth-estimate price), which I did not read; exact formula not stated here. | #19 | MEASURED (excerpt only). |
| RB-LONGMA | **Buy only below a long average.** $10 per day, only on days close is below the 4-year average (1,461-day SMA): $213,185 (+25.6% vs plain daily), cash left $970, longest wait 983 days; below the 200-week average (1,400-day SMA): $210,424 (+24.0%), longest wait 963 days. Start 2017-12-16, no fees. | #10 | MEASURED. |
| RB-LEANIN | **Lean-in.** Each day spend a share of waiting cash that grows as price falls below its 200-day average and is zero when price is more than 2.4 x that average. $169,633 vs $169,704 plain (level). The exact share function is not given in the text read. | #10 | MEASURED; function "not stated". |
| RB-MAYER-DCA | **Mayer-multiple DCA (description).** Buy normally while price / SMA200 is moderate, buy more when low; price only, no on-chain data. No numbers on the page. | #20 | CLAIM (no result shown). |
| RB-MAYER-ALLIN | **Mayer-multiple all-in / exit (trade-style, not DCA).** Buy all cash when close < SMA200 (multiple < 1), sell at 1.5 x SMA200 (#18). Test: BTC/USDT daily Binance, 10,000 USDT, 0.1% per side, 2021-01-01 to 2026-10-31: +15,648 USDT (+26.8% APR) over 5 fills vs BTC +168.2%. (#17) Long while close < SMA200, flat otherwise, 18 crypto pairs, 2018-03-06 to 2025-03-14, 0.10% to 0.17% per side: -22.5 percentage points a year vs an equal-weight benchmark (benchmark pays no costs), 614 trades. (#16) Signal studies only: Mayer < 0.8 gave 15 to 16 signals; median 365-day price change -25.4% vs +86.9% for all days; Mayer >= 2.4 gave 7 signals, 3 of 5 cycle tops caught. | #16, #17, #18 | MEASURED (excerpts). Hype flag: #18 bot platform. |
| RB-FNG-FEAR | **Fear & Greed spend rule.** Same total spend as $10/day over the window, split evenly over fear days (index <= 46): $19.24 on each of 1,668 days (2018-02-01 to 2026-11-19) -> 2.433 BTC vs plain 1.951 BTC (+25%), average price $13,195 vs $16,453. Variant "extreme fear only" (index <= 25): $42.97 on each of 747 days -> 2.352 BTC. Bands: 0 to 25 extreme fear, 26 to 46 fear, 47 to 54 neutral, 55 to 75 greed, 76 to 100 extreme greed. Per-start-year table: fear rule beat plain DCA from 7 of 8 start years (2018 to 2025); 2023 start: +9% vs +22%. Strict version (spend only what was saved so far): 1.909 BTC, slightly below plain DCA. Needs the total spend known in advance (look-ahead in the "split evenly" version, stated by the source). | #11 | MEASURED (daily closes, no fees/taxes; the page's price source not named). Hype flag: #11 sells mining machines. |
| RB-FNG-SELL | **Extreme-fear buy plus sell-all at extreme greed.** Buy $42.97 on each extreme-fear day (<= 25); on the first day index >= 76, sell everything; re-enter on next extreme-fear day. 8 sales; 0.710 BTC, $45,333, +41% vs +288% plain. | #11 | MEASURED (no fees; the source says fees would hurt this rule most). |
| RB-FNG-OTHER | **Other F&G DCA descriptions:** "DCA daily only when F&G < 20" compared with weekly and monthly plain DCA (#32 excerpt, numbers not read); "Buy Fear, Sell Greed" thresholds on daily data May 2021 to June 2026 (#31 excerpt, numbers not read); start 2018-03-17 to 2024-09-09 with the index data downloaded in full (#33 excerpt, numbers not read). | #31, #32, #33 | CLAIM / MEASURED unknown (excerpts only; results not read). |
| RB-ATHDD-LEVEL | **ATH-drawdown level buys (daily $10, cash waits).** Buy $10 on any day close is >= X% below the highest close so far: X = 20 -> $169,748 (level with plain; bought every day since 2025-11-13, 208-day longest wait); X = 30 -> $168,377 (-0.8%, 649 days); X = 50 -> $172,790 (+1.8%, 955 days); X = 70 -> $205,386 (+21.0%, only 59% of money invested, still waiting after 1,306 days). Half-daily-half-conditional rows: half $5 daily + half while >= 50% below $171,247 (+0.9%); half while >= 20% below $169,726 (level). | #10 | MEASURED (start 2017-12-16, counted 2026-10-06 at $85,322, no fees; unspent cash at face value; 4% interest on cash tested and order unchanged, per source). |
| RB-ATHDD-FRESH | **Fresh-fall triggers.** Buy the accumulated cash on the first day a new fall of X% from the highest close occurs: X = 20 -> $140,242 (-17.4%), X = 30 -> $142,532 (-16.0%), X = 50 -> $184,496 (+8.7%). "Fresh dips": 10% off the 30-day high -> $164,540 (-3.0%); 20% off the 90-day high -> $150,421 (-11.4%); half daily + half on fresh 20% dip -> $160,062 (-5.7%). | #10 | MEASURED (same set-up). |
| RB-ATHDD-TIER | **Tiered ATH-drawdown buys with a cooldown.** Buy 10 USDT at >= 30% below ATH, 20 USDT at >= 40%, 30 USDT at >= 50%; at most one buy per 7 calendar days; compared with weekly DCA of equal total capital (13.14 / 7.24 / 10.75 USDT per week for 5y / 3y / 1y). 5y (2021-08-17 to 2026-08-16): +121.62% vs +49.00%, invested $3,430 each; 3y +45.03% vs -2.22%; 1y -8.99% vs -21.35%. Capital matched after the fact; no fees; unspent cash excluded. The page also says it tested triggers at 10, 20, 30, 40 and 50% below ATH in a separate page (not read). | #13 | MEASURED (BTCUSDT daily candles; DCA amount chosen after measuring the drawdown rule's spend, as the source states). Hype flag: vendor. |
| RB-ATHDD-OTHER | **Per-drawdown fixed-dollar buys.** "$1,000 for each 5% / 10% / 20% drawdown" vs $1,000 monthly (#29, dataset 2017 to 2023, results not read); "$1 accumulated daily, invest when price is a set % below ATH" 2020-07-30 to 2025-08-29, 1,856 days (#30, results not read). | #29, #30 | MEASURED unknown (excerpts only). |
| RB-BTD-EXTRA | **Regular buys plus extra buy after a fall.** Keep the schedule and add an extra buy when price falls a set amount such as 20% from its recent high. The page labels it "No strong published evidence". | #20 | CLAIM. |
| RB-YEARHIGH | **Buy one year after the last high.** Hold cash; buy the whole pile when 365 days have passed since the highest close so far: $237,988 (+40.2% vs plain daily); longest wait 946 days. The source notes the last high was 2025-10-06, so the rule spent its $9,470 pile on counting day. | #10 | MEASURED (one start; no fees). |
| RB-VA | **Value averaging.** Target value path rises by a fixed amount each period (annual goal / 12 per month; example $1,000/12 = $83.33). Each month invest (target value - current holdings value); if holdings exceed target, invest less or nothing (some versions sell). #14: 2010 to 2019 CoinMarketCap data; "VA beat DCA in every year"; about 20% higher return over the decade; 2019 example: VA deployed $934.49 over 10 months at $42,569.95 average vs DCA $1,000 at $44,787.38. #15 (excerpt): backtrader, BTC, 62 months: DCA ROI 313.77% on $61,000 vs a VA version with sells ROI -8.74% (cost basis $147,138; 32 buys, 28 sells) - opposite direction, different construction. | #14, #15 | MEASURED (#14 dataset provided by author; fees not stated; #15 fees not stated; excerpts). |
| RB-HALVING | **Halving-clock windows.** Halving dates used: 2012-11-28, 2016-07-09, 2020-05-11, 2024-04-20. (a) Buy before each halving, sell after: buy 500 days before, sell 500 days after, $10/day pile -> +255% (best of 23 rows); (b) buy only 550 to 915 days after a halving -> $85,825 (-49.4% vs plain daily, worst); (c) "bear years only" (the second calendar year after a halving): pile spent on 1 Jan -> $92,829 (-45.3%); pile spread through the year -> $130,702 (-23.0%). The source says (a) and (b) rest on very few cycles. | #10 | MEASURED (two cycles for (a); no fees). |
| RB-RANDOM | See M-0007 (no distinct variants). | - | - |

Day-of-week, hour and biweekly slots are in M-0004 and M-0008.

**How the Backtester could test it.**
- Grid: day of month D in {1..28} (+ last day) x unit amount fixed; RB-FREQ at equal monthly budget (daily / weekly on each weekday / semi-monthly / monthly); gating variants as parameter sweeps: SMA length in {200 days, 1,400 days, 1,461 days}, multiple threshold {0.8, 1.0, 1.2}, double-unit factor {1.5, 2}, pause threshold, F&G thresholds {20, 25, 46, 75}, ATH-drawdown X in {10, 20, 30, 40, 50, 70}, "fresh" vs "level" trigger, cooldown {0, 7} days, VA target step, halving windows {+-500 days}.
- Data: Coinbase/Kraken daily closes (in `raw/history10y/`, 1d, 27 coins) cover price-only variants; SMA warm-up needs 200 to 1,461 prior days, so the 1,461-day and 1,400-day averages cannot start before about 2021 on a 2017-start ten-year window unless pre-2017 data is added (not measured here whether the team has it). Fear & Greed needs the alternative.me daily series (in `raw/history/` per DATA-INDEX; #11 says its record starts 2018-02-01, so a 2017-start window has no F&G for its first year: not measured). Ahr999 needs a defined growth-estimate formula (not given in the excerpt). Funding/on-chain data: not needed for this method.
- Ten-year data exists for price-only variants; "not measured" for Ahr999 formula and for F&G before 2018.
- Cash handling must be stated (face value, 0%, or 4%): #10 says tested with and without 4% interest and order unchanged.

---

### M-0002 1st and 15th

**Current tested definition (catalog):** Buy a fixed amount on the 1st and the 15th of each month and hold.

**Variants found.**

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| RB-DOM2 | **Other day pairs (derived from day-of-month tables, no source tests a pair).** Two buys per month of half the budget each on days (D1, D2). Single-day tables name: 5th and 21st (cheapest and dearest of days 1 to 28 over the past 3 years, BTC), 17th and 18th (cheapest since listing / since 2011), 1st and 2nd (River monthly lows). 15th alone: +0.4% vs daily DCA (past 3 years BTC). | #7, #12, #2 | MEASURED for single days; the pair itself is not measured by any source. |
| RB-SEMI | **Semi-monthly as a product frequency.** River and Coinbase offer "1st and 15th" as a recurring-buy frequency; Coinbase's 2019 worked example used a start on 15 October 2018 for $200 monthly, an example date and not a cheapest-day finding. | prior note (Coinbase blog 2019-06-07; River) | CLAIM / product description. Hype flag: product pages. |
| (pool) | RB-PAY, RB-FREQ (twice-monthly sits between weekly and monthly: the frequency sources found a gap of about 0.2% to 1%), amount and gating variants RB-MA200-2X through RB-HALVING apply unchanged to a 1st/15th schedule. | see M-0001 | see M-0001 |

**How the Backtester could test it.** Grid: (D1, D2) over days 1 to 28 with D2 - D1 >= 10; compare to the same budget monthly on D1. Price-only; ten-year daily data exists (`raw/history10y/1d`). Note single-day studies use UTC close/open; state which. No funding or on-chain data needed.

---

### M-0003 Lump-sum buy-and-hold

**Current tested definition (catalog):** Put the full $1,000 in on the window start date and hold.

**Variants found.**

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| LS-SPLIT | **Split the lump over N months.** Buy 1/N of the total on the same date each month for N = 3, 6, 12, 24 (also 36, 60 in #23). Lump sum vs split, rolling monthly starts: #21: $12,000, 184 windows of 12 months from Sep 2010 to Dec 2025, lump held more BTC in 67.9%; by N: 3 -> 60.6% (median difference +5.7%), 6 -> 64.2% (+9.3%), 12 -> 67.9% (+29.3%), 24 -> 73.8% (+79.2%); non-overlapping subsets 53.3% to 73.3% (12-month). #22: $1,200, starts Jan 2012 to Nov 2025 (167 windows, 12-month measure): lump best of three in 67.7%, monthly 8.4%, weekly 24.0%; 36-month valuation: lump best 67.8%, monthly 5.6%, weekly 26.6%; prices Bitstamp daily closes; no fees, no interest on waiting cash. #23: monthly buys over 12/36/60 months, starts Jan 2014 to May 2026: lump ahead in 66.4% (91 of 137), 73.5%, 91.0%; worst 12-month lump -72.1% (Feb 2014 start) vs worst DCA -54.8% (Jul 2021 start). #10: all-at-once beat six monthly buys 59% of the time measured a year later (since 2014); more than 20% behind about one start day in six; 49% behind from 2018-01-06. #12: lump ahead in 90% of rolling five-year comparisons. #24 (excerpt): 12-month windows, 1st of every month 2020-01 to 2025-08, 68 windows per coin (BTC, ETH), both sold at the window's last close; fills at next day's open; cash earns nothing. | #10, #12, #21, #22, #23, #24 | MEASURED (no fees, no spreads; overlapping windows, which #21, #22, #23 say themselves; excerpts for #21 to #24). Hype flag: #12 product page. |
| LS-WEEKLY | **Weekly split.** $23.08 every 7 days, 52 times (on $1,200) as the weekly arm of the same comparison. | #22 | MEASURED (as above). |
| LS-START | **Start-date choice.** Same lump on rolling month-start dates, fixed Jan 1, or starting at a prior top (the 2017-12-16 close, $19,188). #10: all $32,170 on 16 Dec 2017 would be worth $143,049 on 2026-10-06 (less than $10/day, $169,704). The catalog's fixed start date is one point of this family. | #10, #21, #22 | MEASURED. |
| LS-HALVING | **Cycle-timed lump.** Lump (or pile) bought 500 days before a halving and sold 500 days after; or bought only 550 to 915 days after. See RB-HALVING numbers. | #10 | MEASURED, two cycles. |
| LS-DIPGATE | **Wait for a drawdown, then put the lump in.** See RB-ATHDD-FRESH (e.g. "only on a fresh 50% fall": +8.7% vs plain daily, 1,303 days longest wait). | #10 | MEASURED. |

**How the Backtester could test it.** Grid: N in {1, 3, 6, 12, 24, 36, 60}, start date every month 2017-01 to latest feasible, valuation at end of deployment or fixed horizon (12, 36, 60 months), cash at 0% or interest, fee per buy at the team's Kraken cost row. Price-only; ten-year data exists. Overlapping windows should be reported with a non-overlapping subset (the sources do). Halving and drawdown gates need ATH series (derivable from daily closes). Funding/on-chain: not needed.

---

### M-0004 Popular timing, every other Friday 1 AM MST

**Current tested definition (catalog):** Recurring buy every other Friday at 1 AM Mountain Time.

**Variants found (slot pool, shared with M-0005, M-0006, M-0008, M-0123).** All sources below test weekly or daily plans, not biweekly; none tests "every other Friday" directly.

| ID | Rule (buy a fixed amount at ...) | Sources | Evidence |
|---|---|---|---|
| TS-FRI03 | Weekly, Friday 03:00 EST (River's label; prior note maps it to 01:00 America/Denver when New York is on standard time). Best of 168 weekly day-hour slots, Jan 2023 to Oct 2025; best vs worst (Wednesday 21:00 EST) 0.77%; prices normalised for weekly appreciation; venue and fees not stated; fallback "weekends generally preferable". | #1 | MEASURED. Hype flag: River sells zero-fee recurring buys. |
| TS-SUN10 | Weekly, Sunday 10:00 AM Eastern (least expensive hour of the week; ten cheapest hours all on Sunday between about 5 AM and 3 PM Eastern); Sunday was the cheapest weekday, about 0.4% cheaper than the dearest, since 2011; "weakened in the more recent historical record". | #12 | MEASURED (venue and fees not stated in the part read). |
| TS-MON12 | Weekly, Monday 12:00 Eastern: "Mondays had the highest odds of the weekly low" (14.36% theoretical advantage in the past year; 12-month window); five-year $10-a-week example: Monday $4,628.20 vs Thursday $4,572.55 profit (1.2% gap). Friday 10.94% in the past year but 2.15% historically. | #2 | MEASURED ratios (CoinMarketCap highs/lows). |
| TS-THU-CLOSE | Weekly, Thursday daily close: cheapest weekday -0.35% vs everyday buys (BTC, 2017-08-17 to 2026-09-30, Binance public data), 0.60% best-vs-worst; permutation p = 0.81 (not distinguishable from chance); cheapest weekday changed every year. Also Thursday cheapest (+0.10% vs its own week) on Coinbase daily closes 2015-07-23 to 2026-11-30; best-vs-worst gap 0.26%, at least as large in 63% of 2,000 shuffles. | #3, #5 | MEASURED. Hype flag: #3 promotes an app. |
| TS-FRI-OPEN | Weekly, Friday 00:00 UTC open: lowest average cost (-0.29%), Thursday highest (+0.27%), 0.56% gap; OKX BTC-USDT, 2018-01-15 to 2026-11-22, 462 full weeks, flat 0.1% fee per buy; first half Friday cheapest, second half Monday cheapest (spread shrank to 0.35%). | #4 | MEASURED (OKX, not the team's venue). |
| TS-MON-CLOSE | Weekly, Monday close (candle that closes 00:00 UTC Tuesday): BTC +170.30% vs Wednesday +168.22% (2.08 points); ETH Monday +142.27% vs Saturday +138.85%; BTC and ETH, 351 weeks from 2020-01-06 to 2026-09-27, 25 USDT per buy, 0.1% fee + 0.05% slippage; winner changed year to year. | #6 | MEASURED (Binance candles). |
| TS-SAT | Weekly, Saturday: cheapest weekday for BTC over the past year and the past 5 years; Friday over the past 3 years; Thursday since the 2017-08-17 listing; BTC weekly gaps 0.4% to 1.2% across four windows; no fees/slippage. | #7 | MEASURED. |
| TS-WED | Weekly, Wednesday close: Wednesday buyers got 0.72% more bitcoin than Friday over 2014-09-18 to 2026-11-08; in 2021 to 2026 Monday's buyer did best, Wednesday's worst, 0.25% apart; luck test on best day p = 0.0514; the page's verdict is "MYTH". | #9 | MEASURED (pre-registered rules). |
| TS-HOUR-UTC | Daily buy at 10:00 UTC (-0.08% BTC; 22:00 UTC dearest +0.14%; 0.22% gap; p = 0.060) or at 11:00 UTC (cheapest, 23:00 UTC dearest, 0.15% gap; 04:00 to 12:00 UTC slightly cheaper, 20:00 to 01:00 UTC slightly dearer) or 11:00 EST (best daily hour in #1, best vs worst 0.08%, worst 19:00 EST). | #3, #4, #1 | MEASURED. |

**How the Backtester could test it.** Grid: weekday x hour (168 slots) in a fixed timezone, buy every week vs every other week (the catalog's biweekly arm), execution at the hour's open vs close (state which: sources differ), UTC vs America/Denver (note DST: Denver is UTC-7 standard, UTC-6 daylight; River's "EST" is a fixed UTC-5), amount fixed, fee at Kraken/Coinbase cost rows. Needs hourly data (Coinbase 1h in `raw/history10y/1h`, 27 coins). Ten-year hourly exists for BTC/ETH/SOL per DATA-INDEX; other coins' starts are in `coin-start-dates.csv`. Report with a permutation/shuffle test as #3 and #5 do, because every cited study found the cheapest slot changed by year.

---

### M-0005 Popular timing, every other Friday 8:00 UTC

**Current tested definition (catalog):** UTC twin of B1: every other Friday at 8:00 UTC (2 AM MST).

**Variants found.** Same slot pool as M-0004 (TS-*), restated in UTC where needed:
- Friday 03:00 EST (TS-FRI03) equals 08:00 UTC if EST is a fixed UTC-5 (River writes "EST"); that is the same clock time as this method. Source #1. MEASURED.
- Friday 00:00 UTC open (TS-FRI-OPEN, #4), Thursday/Monday/Wednesday UTC closes (TS-THU-CLOSE, TS-MON-CLOSE, TS-WED), 10:00 UTC and 11:00 UTC hours (TS-HOUR-UTC).
- Different day-of-month in UTC (RB-DOM).
Distinct variants beyond the shared pool: none found.

**How the Backtester could test it.** As M-0004, with all times in UTC (no DST issue). 168-slot UTC grid on Coinbase 1h data.

---

### M-0006 Two buys every two weeks (Sun 5 PM + Fri 1 AM MST)

**Current tested definition (catalog):** Two recurring buys every two weeks: Sunday 5 PM MST and Friday 1 AM MST.

**Variants found.** No source describes a two-slot-per-fortnight plan. Pieces that appear separately: Friday 03:00 EST weekly slot (TS-FRI03, #1) and the Sunday slot (TS-SUN10, #12); River's fallback "weekends are generally preferable"; folk claim that weekend/Sunday has dips (r/CryptoCurrency August 2021, r/Bitcoin Sep 2024, listed in the prior note as folk, CLAIM). The frequency studies (RB-FREQ) are the closest: splitting the same budget into more, smaller buys moved results by about 0.2% to 1% (#10, #12, #25 to #28).
Distinct variants found: none (the structure itself is not described). Derived only: any two slots from the TS-* pool combined per period.

**How the Backtester could test it.** Pair grid over TS-* slots (e.g. every pair of the top slots in each year's table), equal split of the budget, biweekly period; compare to one slot. Needs hourly data. Ten-year data exists.

---

### M-0007 Random-day plan

**Current tested definition (catalog):** Noise-reference recurring buy every other Wednesday at 13:00 UTC.

**Variants found.** No distinct variants found. Related research controls (not buying plans): TabChart's 10,000 within-week shuffles (#3), the randomization check in #5 (2,000 shuffles), and Edge or Myth's random-order control (#9: Monday was the week's lowest close in 26.5% of weeks vs 25.5% in the control).

**How the Backtester could test it.** Already a control; sources suggest reporting the percentile of a real slot among many randomly chosen slots (shuffle design from #3 and #5). Ten-year price data exists.

---

### M-0008 DCA day-and-hour grid

**Current tested definition (catalog):** A grid of other biweekly and monthly days and hours, with picks chosen on the earlier training stretch.

**Variants found.** The sources are themselves grids; the cells and design choices they report:
| ID | Grid axis / design choice and values | Sources | Evidence |
|---|---|---|---|
| GR-WEEKDAY | 7 weekdays x execution convention (daily close / open / UTC vs Eastern). Cheapest weekday by source: Thursday (#3, #5), Friday (#4, #1), Saturday (#7), Monday (#2, #6, #9 in 2021 to 2026), Sunday (#12), Wednesday (#9 full period). Cheapest changes by year/window in every source that checked. | #1 to #7, #9, #12 | MEASURED (see TS-* rows for sample, venue and fees). |
| GR-HOUR | 24 hours (daily plans) or 168 day-hours (weekly plans): TS-HOUR-UTC, TS-FRI03, TS-SUN10, TS-MON12. | #1 to #4, #12 | MEASURED. |
| GR-DOM | Days 1 to 28 (+ last days): RB-DOM. | #2, #7, #12 | MEASURED. |
| GR-NORM | Normalisation / selection design: prices normalised for weekly appreciation (#1); partial weeks dropped, permutation test (#3); within-week centred geometric mean vs the 7-day centre (#5); first half vs second half split (#4); per-year winner table (#3, #4, #6). The catalog's training/holdout split is the same idea as #4's two halves. | #1, #3, #4, #5, #6 | MEASURED. |
| GR-BIWEEK | Biweekly and monthly grids: no source tests biweekly cells directly. | - | not measured. |

**How the Backtester could test it.** Add the per-source cells above to the existing grid as pre-listed candidates; keep multiple-testing correction (sources report gaps of 0.15% to 0.77% and p-values of 0.06 to 0.81). Data: Coinbase 1h, ten-year.

---

### M-0123 Weekly recurring buy by weekday (WEEKLY-DOW)

**Current tested definition (catalog):** One recurring buy per week at 01:00 America/Denver on each weekday Monday through Sunday, compared with M1, M2, B1 and same-day biweekly, on BTC, ETH and SOL over the ten-year window; accumulation screen, info-only.

**Variants found.** Weekday-specific slot candidates the sources name (all weekly plans; details in M-0004 rows):
- Monday: 12:00 Eastern (#2), close 00:00 UTC Tuesday (#6, #9, r/CryptoCurrency 2021 tool in prior note), UTC midnight start-of-week (prior note, CLAIM/tool-mediated).
- Tuesday: no source named it as a winner; one folk comment "Tuesday afternoon" (prior note, CLAIM).
- Wednesday: dearest in #1 (21:00 EST), #5; cheapest in #9 over the full period (0.72% more BTC than Friday); #2 notes Wednesday.
- Thursday: #3, #5 (cheapest), r/Bitcoin 2025 informal test (prior note, CLAIM: 2.726639 vs 2.712952 BTC, method not fully stated).
- Friday: #1 (03:00 EST), #4 (00:00 UTC open), #7 (past 3 years), #2 (weekly lows 10.94% past year).
- Saturday: #7 (past year and 5 years).
- Sunday: #12 (10:00 AM Eastern); folk Sunday claims (prior note).
- Biweekly versions of each weekday: no source tests them (not measured).
- Coins other than BTC: #7 covers ETH/BNB/SOL/XRP/DOGE weekday gaps; #6 covers ETH (Monday best vs Saturday). SOL-specific weekday results beyond #7: not measured.

**How the Backtester could test it.** Already the 7-weekday family; add the exact times above as extra rows (12:00 Eastern Monday, close 00:00 UTC Tuesday vs 01:00 Denver) and a UTC-midnight convention, so published claims can be confirmed or not on the team's data. Data: Coinbase 1h, ten-year for BTC/ETH, SOL from its listing.

---

## Active trading rules

Definitions the variants are measured against (from `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` and `backtests/paper-fleet/preregistration/trend_momentum.md`, read-only):
- **S1 (trend_momentum v1, CEX):** 1h closed bars; long if close > highest high of the previous 48 bars and close > EMA100; short if close < lowest low of the previous 48 bars and close < EMA100; ATR14 (Wilder); stop 2 ATR, target 3 ATR, time stop 48 h; one position per coin; fill at next bar's open.
- **S2:** rank every Sunday 00:00 UTC on daily bars; top 20 by trailing 30-day quote volume; signal = 1-week return; long the top quintile, hold 1 week (J1K1); lookback overlay stop 2 x ATR14.

Variant IDs: TR-* (trend/breakout), XM-* (cross-section momentum), CF-* (cost filters), SZ-* (sizing). Defined once below under the first method that uses them.

### M-0011 Trend-and-momentum, long and short (S1)

**Current tested definition (catalog):** A trend-and-momentum trading rule that can go long or short, tested over the ten-year window with Kraken costs.

**Variants found.**

| ID | Rule (entry / exit / timing / parameters) | Sources | Evidence |
|---|---|---|---|
| TR-TURTLE1 | **Turtle System 1.** Daily bars, 00:00 to 24:00 UTC, 7 days a week. N = 20-day ATR. Enter long on a 20-day breakout, short on a 20-day breakdown, with the Turtle skip rule and a 55-day failsafe (details of the skip rule not spelled out on the page); exit at the opposite 10-day extreme; stop 2N; R = 2N at first entry; 1 unit (or pyramid to 4 units at N/2 steps, "4U"). Cost 0.1% of price per fill. BTCUSDT (Binance), 2017-08 to 2026-09: 103 trades, +0.85 R per trade net, profit factor 3.07, 43.7% winners, drawdown -6.8 R (1 unit); by period development 2017-08 to 2021-06 +52 R (36 trades), validation +24 R (29), fresh holdout 2024-01 to 2026-09 +11 R (38). Longs +81.0 R (51 trades), shorts +6.4 R (52). Without the 10 best trades +4.1 R. Average days held 18. 2025 lost in every variant. Beat a time-shifted control (100th percentile). The page's verdict: "promising, but not proven", too few trades (needed 50 per period). Financing scenarios cut net by less than 15%. | #36 | MEASURED (Binance spot, spec frozen 2026-10-12 before levels were computed, 4 variants tried, 0 passed all gates). |
| TR-TURTLE2 | **Turtle System 2.** Same, entry 55-day breakout, exit opposite 20-day extreme, 2N stop; 1 unit: 62 trades, +2.15 R per trade, PF 5.55, 48.4% winners; 4U: 75 trades, +6.84 R per trade. Holdout +9 R (1U), +38 R (4U). Did not beat the control on BTC at the 95th percentile (92.6 and 88.8). | #36 | MEASURED (same). |
| TR-DON-2010-LONG | **Donchian 20/10, long only, daily.** Buy at next open after a close above the previous 20-day high; exit on a close below the 10-day low; stop 2 ATR from entry (Altrady) or no stop (boringedge); 100% long or cash. #37: Sep 2017 to Oct 2026, 46 trades, 46% win, average winner +40%, average loser -6%; worst drawdown -48% vs -83% buy-and-hold; since 2022 +78% vs +76%; five best trades carried the result (+56% total without them); long+short win rate 41%; 55/20 version win rate 37%. #38: BTC/USDT Binance daily, Sep 2017 to Mar 2026, 0.05% per side, no stop, 41 trades, win 46.3%, average win +43.3% vs loss -8.2%, CAGR 48.2% vs 37.3%, max drawdown -53.7% vs -83.2%, in market 45.8%; the page also lists ADX 46.8% CAGR, RSI trend following 53.2% CAGR (182 trades), 200 SMA 26.1% CAGR for other rules. | #37, #38 | MEASURED (Binance daily; #38 fees 0.05% per side, #37 fees not stated in the part read). Hype flag: #37 trading terminal, #38 blog. |
| TR-DON-1H-4H | **Donchian 20/10 at 1h or 4h, long and short.** Long on a close above the previous 20-bar high, short on a close below the previous 20-bar low; exit long on a close below the previous 10-bar low (short mirror); stop 2 ATR(14) checked at candle close; 0.05% per side, signals and fills at close, no slippage, 1x. 2025-11-12 to 2026-11-12, trades / net after fees (before fees): BTC 1h 254 / -24.1% (-2.1%), BTC 4h 65 / -41.5% (-37.6%), ETH 1h 228 / -3.0% (+22.0%), ETH 4h 60 / -16.2% (-11.0%), SOL 1h 259 / -48.6% (-33.3%), SOL 4h 60 / -19.2% (-14.2%); fees took 22.8% to 25.8% of capital on 1h, 5.9% to 6.4% on 4h. | #39 | MEASURED (Binance spot, 12 months, short window). Hype flag: bot/TradingView page; Pine code given. |
| TR-DON-1H-2R | **Hourly 20-bar breakout, 1.5 ATR stop, 2R target.** Long on a close above the 20-bar high, short below the 20-bar low (fires once as price leaves the channel); stop 1.5 x ATR(14); target 2R; risk 1% of equity; 0.05% per side; 10x max notional. 2025-06-01 to 2026-06-01: ETH 1h 389 trades, win 35.5%, PF 0.97, net -9.7%, drawdown 27.3%; BTC 1h 414 trades, win 32.4%, PF 0.76, net -51.1%, drawdown 52.2%. The page lists changes to try one at a time: 55-bar channel, higher-timeframe trend filter, trailing channel exit instead of 2R. | #41 | MEASURED (Binance spot 1-minute data aggregated, 12 months). Hype flag: backtest platform. |
| TR-DON-4H-FILTER | **4h Donchian with EMA200 and RSI band (Janorium v2).** Long: 4h bar whose high reaches the highest high of the last 20 bars (bar included), close > EMA200, RSI(14) between 62 and 80, enter at next bar's open. Short: low reaches the 20-bar low, close < EMA200, RSI(14) between 20 and 38, only while the last funding rate is zero or positive. Exits: stop 2 ATR(14); trailing stop 3 ATR behind the best close since entry; shorts take profit at 3R. Size: 1% of account at the stop, 3x leverage, isolated margin, at most one long and one short open. Costs: 0.05% fee + 0.03% slippage per side, funding charged and paid. BTC perpetual 2020-01-01 to 2026-10-01: +249.40%, Sharpe 1.38, max drawdown 11.99%, 325 trades, PF 1.75, in market 48.3%; buy-and-hold the perpetual +329.98%, Sharpe 0.67, drawdown 78.32%. Seen 23 perpetuals: v2 profitable on 20; unseen 20 coins chosen by a pre-written rule: v2 profitable on 13 and median Sharpe 0.54 -> 0.17; alt version (long trail 5 ATR) profitable on 15 of 20, median Sharpe 0.67 -> 0.33; neither passed the author's pre-set bar. About 60 variants were tried during tuning (Donchian 10, 40, 55; stops 1.5 and 3 ATR; 2% risk; choppiness filter); only two changes survived (3R short target; 5 ATR long trail); results of the others not stated. Deflated Sharpe of the BTC run 0.18 (283 attempts on BTCUSDT 4h, per the page). | #40 | MEASURED (Binance USDT-M perps, 4h; parameters tuned on BTC, so in-sample for the seen coins). |
| TR-DON-4H-TRAIL | **4h Donchian with EMA200 and wide stop (Central Command / QuaTick descriptions).** Long on a closed 4h bar above the highest high of the previous 20 candles and above EMA(200); stop 3 x ATR(14) set at entry and never moved; no fixed target, the exit channel takes profit (#43). QuaTick: breakout 20, trend EMA 200, stop 2 ATR, target 3R, trailing stop takes over after 1R, risk 1% of equity (#42). | #42, #43 | CLAIM (settings only; no results read). |
| TR-ENSEMBLE | **Donchian ensemble, daily, long only, volatility targeted.** For each n in {5, 10, 20, 30, 60, 90, 150, 250, 360} days: enter long when the close equals the n-day highest close; initial trailing stop = midpoint of the channel at entry; each day stop = max(previous stop, channel midpoint); exit on the first close at or below the stop; position weight = min(25% / 90-day annualised vol, 200%) x signal; ensemble "Combo" averages the models. Rebalance only when current vs target allocation differs by more than 20% for vol-driven changes (signal changes act immediately). BTC, 2015-01-01 to 2025-03-19, CoinMarketCap data: Combo Sharpe 1.58, Sortino 2.03, max drawdown 19% (BTC buy-and-hold more than 80%), alpha 14% a year; short look-backs (5 to 30 days) had the strongest risk-adjusted returns in the no-cost table. Costs: 10 bps used for headline; at 50 bps the 5-day model's CAGR fell from 34% to 18%; the 20% threshold recovered about 100 bps a year at 50 bps cost. Rotational top-20-liquid-coin portfolio: Sharpe above 1.5, alpha 10.8% a year vs BTC, net of 10 bps (#34, #35). Exit rule when a coin's 30-day median volume < $1 million or median daily price change < 0.5%. | #34, #35 | MEASURED (academic paper, CoinMarketCap daily; not re-run). |
| TR-CHANDELIER | **Chandelier / trailing stops on BTC.** Stay long while price is above the highest high (22 periods) minus 3 x ATR (Chandelier 22/3). Since the spot ETFs, to 2026-10-31: +8.7% a year before exchange fees (with spread and slippage) vs +20.1% for holding; common history 2014-09-17 to 2026-11-27 compared with a plain trailing stop, before costs (numbers not read). | #47, #48 | MEASURED (excerpts only). |
| TR-TURTLE-TABLE | **Turtle-style 20/10, 55/20, 55/10 table (modern crypto).** System 1 (20-day) period 2019 to 2025 (values not read); System 2 (55-day) 2019 to 2025: CAGR 55%, max drawdown -30%, win rate 38%, profit factor 2.1; "Modified (55/10)": CAGR 62%, drawdown -26%, win 35%, PF 2.4. Data venue and fees not stated in the excerpt. | #44 | MEASURED unknown-quality (excerpt only). |

**How the Backtester could test it.** Grid on the S1 skeleton: lookback N in {10, 20, 24, 40, 48, 55, 100, 200} bars (1h, 4h, daily), exit channel M in {none, 10, 20, midpoint}, trend filter in {none, EMA100, EMA200, SMA200}, RSI band in {none, 62-80 long / 20-38 short}, stop in {1.5, 2, 3 ATR}, target in {none, 2R, 3R, 3 ATR}, trailing in {none, 3 ATR, 5 ATR, mid-band, Chandelier 22/3}, time stop {24 h, 48 h, none}, timeframe {1h, 4h, daily}. Cost row: Kraken-primary per binding cost rule. Data: Coinbase 1h and 1d candles for 27 coins in `raw/history10y/` cover all price-based rules for ten years. Funding-gated shorts (TR-DON-4H-FILTER) need perpetual funding history: not measured here; the source's own data starts 2020-01-01; ten-year funding history for the team's venues not confirmed. Most sources use Binance data; the team's plan excludes Binance prices, so published numbers are background only. Volatility targeting (TR-ENSEMBLE) needs daily data from 2015, which the team's ten-year set starts later than (2017-01-01 window) for warm-up of the 360-day channel: not measured.

---

### M-0012 Cross-section momentum, weekly (S2)

**Current tested definition (catalog):** Weekly cross-section momentum trading rule (not a calendar buy).

**Variants found.**

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| XM-LTW | **Quintile long-short on 1 to 4 week returns.** Each week sort coins into quintiles on the past 1, 2, 3 or 4 week return; hold the following week; long quintile 5, short quintile 1; weekly rebalance. Weeks are 7-day blocks from Jan 1 (last week of year 8 days); daily closes; coins with market cap < $1 million excluded; non-return variables winsorised 1%/99%. 2014 to 2018, 1,707 coins: long-short excess return per week 2.7% (1-week), 3.3% (2-week), 4.1% (3-week), 2.5% (4-week), significant at 5% (3-week at 1%); 8, 16, 50 and 100 week lookbacks not significant. Below-median-size group: 0.6% per week, not significant; above-median-size group: 4.2% significant. Value-weighted, before trading costs. Factor CMOM: 3-week momentum, bottom 30% / middle 40% / top 30%. | #49, #50 | MEASURED (academic, 2014 to 2018; before costs). |
| XM-TOPN | **Top-30 universe, J-week lookback, H holdings per leg.** Each week take the 30 largest coins by market cap, rank on the L-week log return (L = 1 to 4), long H winners and short H losers equal-weighted (H = 5, 10, 15). CoinMarketCap data, 2015 to July 2021; filters: data before Oct 2014 dropped, coins with < 26 weeks or any weekly return > 200% removed; training 2015 to 2018, testing 2019 to mid-2021. Full-sample weekly win-minus-lose means: L=1: 0.83% (H=5), 0.71% (H=10), 0.46% (H=15); L=3, H=15: 0.80% with Sharpe 1.61; best combination L=3, H=15: Sharpe 1.66 training / 1.69 testing; value-weighted version did worse. GARCH(1,1)-scaled version (target volatility / forecast volatility), 3-15: Sharpe 1.95 training / 1.89 testing. Binance fee schedule (2021-11-23) used for costs; the net numbers were not read. | #53 | MEASURED (student work project; costs numbers not read). |
| XM-VOLMAN | **Volatility-managed momentum, top 30 by cap.** Weekly data 2016 to 2023, top 30 coins picked at the last Sunday of each December from CoinMarketCap snapshots, equal-weighted long-short momentum; raw profit 1.74% per week Jan 2016 to Jul 2020 (significant only at 10%); a single momentum crash of -255.23% in December 2020; scaling by past volatility (Barroso and Santa-Clara style, no look-ahead) reduced crashes. Authors conclude momentum appears to be a large-cap phenomenon. | #52 | MEASURED (open-access paper; formation/holding details in the part read: weekly). |
| XM-REV1D | **Daily reversal, momentum only among the largest.** Sort on the last day's return; low-return coins outperformed high-return coins across 3,600+ coins; the effect depends on liquidity: the largest, most liquid coins showed daily momentum instead. | #51 | MEASURED (abstract only read; numbers not read). |
| XM-REVSMALL | **Weekly reversal in small/illiquid coins.** A study of size and volume says the weekly reversal occurs for small and illiquid coins (listing snippet only). | #54 | CLAIM (snippet). |
| XM-CHARTEGY | Same as XM-LTW on 10 on-chain-priced coins (ETH, WBTC, LINK, UNI, AAVE, MKR, LDO, SHIB, PEPE, CRV): rule description only, no result. | #50 | CLAIM. |

**How the Backtester could test it.** Grid: lookback L in {1, 2, 3, 4} weeks, holdings or portion (quintile vs tercile 30/40/30 vs top-N with N in {5, 10, 15}), universe size {10, 20, 30} by volume or cap, long-only vs long-short, weighting (equal vs value), volatility scaling (none, 12-week SD, GARCH), rank day (Sunday 00:00 UTC vs other), size gate (above-median only). Data: Coinbase 1d for 27 coins in `raw/history10y/` (universe much smaller than the 30 to 1,707 coins in the papers; cap-ranked historical snapshots are not in the team set: not measured). Shorting needs a venue and borrow/funding cost: not measured. Ten-year daily price data exists for the 27 coins; coin start dates vary (`coin-start-dates.csv`).

---

### M-0013 S1 short-only

**Current tested definition (catalog):** S1 with only the short side.

**Variants found.**

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| TR-SHORT-DON | **Short on a 20-day breakdown.** Sell a close below the 20-period low; exit on a close above the 10-period high (long and short version; the long-only version is TR-DON-2010-LONG). BTC 2017 to 2026: adding shorts lowered total return and deepened the worst drawdown, "because rallies kept stopping out the shorts". | #37 | MEASURED (numbers for the short leg alone not given). |
| TR-SHORT-TURTLE | **Short leg of the Turtle rules.** System 1 shorts: 52 trades, +6.4 R (1 unit), +30.9 R (4U); System 2: 29 trades +6.9 R, 36 trades +20.1 R; against longs +81.0 R / +241.4 R / +126.3 R / +493.0 R. Short results assume a loan or derivative; financing scenarios in the source (10% a year of entry price, or today's swap) lowered totals by less than 15%. | #36 | MEASURED (shorts assumed at the same price; not a historical borrow rate). |
| TR-SHORT-FUNDING | **Short mirror with a funding gate.** Short when the 4h low reaches the 20-bar low, close < EMA200, RSI(14) 20 to 38, and the last funding rate is zero or positive (the short is not the paying side); stop 2 ATR, trailing 3 ATR, take profit 3R. Shorts were profitable on all 23 seen perpetuals for v2 (longs on 16) and 23 (alt version; longs 21); long profits 99,397 of v2's 166,173 USDT total. | #40 | MEASURED (Binance perps, in-sample for the seen coins). |
| TR-SHORT-1H | Shorts inside the 1h/4h Donchian 20/10 test (short on a close below the 20-bar low, cover above the 10-bar high, 2 ATR stop): results reported only for long+short combined. | #39 | MEASURED combined only. |

**How the Backtester could test it.** Short side only on the S1 grid in M-0011, with and without: funding gate (needs funding history, not measured here), borrow/funding cost row, EMA200 vs EMA100 filter, RSI band, 3R take-profit. Data as M-0011. Ten-year price data exists; short-side cost data (borrow/funding) not measured.

---

### M-0014 S1, skip small targets

**Current tested definition (catalog):** S1, skipping trades where the target is smaller than 3x the fee.

**Variants found.**

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| CF-3XFEE | **Skip a trade when profit target < 3 x round-trip fees.** Fees 0.1% per side for swing/price-action/smart-money bots, 0.02% per side for scalping/session bots; no slippage or spread. Replay of 44 bot strategies on Bitcoin and gold over about 60 days: trades fell 8,443 -> 4,373 and total result from about -$57,800 to about -$31,200; still negative. Six-month repeat Apr to Oct 2026: +$313 before fees across 13,655 trades, $80,703 in fees (filter effect for six months not stated). | #45 | MEASURED (own bots on Bitstamp BTC and PAXG gold; short window; many strategies tried). Hype flag: runs public paper bots. |
| CF-NETPROFIT | **Net-profit filter.** Cost = fee rate x (entry + target) + max(0, slippage) x entry; net profit = |target - entry| - cost; discard if net profit is <= 0 or < 1.0% of entry (parameter min_net_profit_pct). Exit assumed limit, so exit slippage excluded. | #46 | CLAIM (rule description, no backtest). |
| CF-MINSTOP | **Minimum stop distance.** Discard if stop distance < 0.15% of entry (min_stop_distance_pct) or < 0.5 x ATR(14) (min_stop_atr_mult). | #46 | CLAIM. |
| CF-HURDLE | **Cost hurdle indicator (description).** Hurdle = 2 x commission + 2 x slippage + spread, shown in percent and price (TradingView script description; excerpt). | #55 | CLAIM. |
| CF-VOLGATE | **Volatility floor and ceiling gates** for scalping entries (relative ATR rank); page not read beyond excerpt. | #56 | CLAIM. |
| CF-REBAL20 | **Rebalance threshold.** Skip volatility-driven resizing unless the allocation gap exceeds 20% (signal-driven trades always executed). | #34 | MEASURED (about 100 bps a year recovered at 50 bps cost). |

**How the Backtester could test it.** Grid: target multiple k in {1.5, 2, 3, 4, 5} x round-trip cost, minimum net profit {0, 0.5%, 1%}, min stop {0.15%, 0.5 ATR}; cost rows from the binding Kraken-primary rule. Same data as M-0011. Note in S1, target = 3 ATR, so a 3x-fee filter depends on ATR/price; the filter acts on low-volatility periods.

---

### M-0015 S1, wider target, longer hold

**Current tested definition (catalog):** S1 with a wider profit target and a longer hold.

**Variants found.**

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| TR-NOTARGET-CHANNEL | **No fixed target; exit on the opposite channel.** 20-day entry with 10-day exit, or 55-day entry with 20-day exit (Turtle), 55/10 modified; average days held 18 (S1) and 29 (S2, one unit); best single trade 165 days (+363%). Numbers: TR-TURTLE1, TR-TURTLE2, TR-TURTLE-TABLE, TR-DON-2010-LONG. | #36, #37, #38, #44 | MEASURED (see rows). |
| TR-TRAIL3-5 | **Trailing stop behind best close.** 3 ATR (BTC) or 5 ATR (alt version) for longs; stop 2 ATR initial; shorts take profit at 3R. 5 ATR beat 3 ATR on all 23 seen coins (alt return above v2 on all 23; higher Sharpe on 19) but not on BTC. | #40 | MEASURED (in-sample). |
| TR-MIDBAND | **Mid-band trailing stop.** Stop never moves down; set to the Donchian midpoint each day. Look-back windows 5 to 360 days; 5 to 30 days gave the best risk-adjusted returns before costs; 150 and 250 day alphas not significant. | #34 | MEASURED. |
| TR-2R-3R | **Fixed R targets.** 2R with 1.5 ATR stop (#41), 3R with 2 ATR stop and trail after 1R (#42), 3R for shorts only (#40). Results: see TR-DON-1H-2R (losing on BTC and ETH hourly over 12 months). | #40, #41, #42 | MEASURED (#40, #41) / CLAIM (#42). |
| TR-CHANDELIER | See M-0011. | #47, #48 | MEASURED (excerpt). |
| TR-STOP-GRID | **Stop multiples tried:** 1.5, 2, 3 ATR (Janorium listed 1.5 and 3 as tried; results not stated); 2N in Turtle. | #40, #36, #41, #43 | not stated. |
| TR-TIME | **Time stops.** None of the sources applies a fixed time stop; trades end at channel/trailing exits (hold lengths 13 to 29 days average in #36). 48 h is the S1 registered rule only. | #36 | MEASURED (hold lengths only). |

**How the Backtester could test it.** Target {none, 3 ATR, 4 ATR, 5 ATR, 2R, 3R} x hold limit {48 h, 7 d, 14 d, 30 d, none} x exit type {fixed, opposite channel 10/20, mid-band, trailing 3 or 5 ATR, Chandelier 22/3}. Longer holds need daily or 4h bars in addition to the 1h base; funding cost on longer holds for perp venues: not measured. Data as M-0011.

---

### M-0016 S1, fee cap

**Current tested definition (catalog):** S1 with trade size capped so the fee is at most 0.1% of the account.

**Variants found.** No source describes a size cap defined by fee as a share of account; no distinct variants found for that rule. Position-sizing variants that appear in the same strategy family:

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| SZ-RISK1 | Risk 1% of equity per trade at the stop (size = 1% x equity / stop distance); caps: 10x notional (#41) or 3x leverage isolated margin (#40); Turtle: 2N = 1% of account (#36 uses R = 2N). | #36, #40, #41 | MEASURED (inside each backtest). |
| SZ-VOLTARGET | Weight = min(25% / 90-day annualised vol, 200%); 20% rebalance threshold; 10 bps cost. | #34 | MEASURED. |
| SZ-FULL | 100% long or 100% cash (#38); 50% of free capital per entry (Janorium wizard idea, #40); 100% of equity per trade (#39). | #38, #39, #40 | MEASURED / CLAIM. |
| SZ-PYRAMID | Add units at N/2 steps up to 4 units (Turtle 4U): net R per trade 2.64 vs 0.85 (S1) but positive-without-top-10 fails. | #36 | MEASURED. |
Derived arithmetic (not from a source): with round-trip cost c and notional N, fee = c x N; fee <= 0.001 x account gives N <= 0.001 x account / c, for example about 6.25% of account at c = 1.6%.

**How the Backtester could test it.** Fee-cap level {0.05%, 0.1%, 0.2%, none} x risk per trade {0.5%, 1%} x sizing rule (SZ-*); account-level results at Kraken cost row. Data as M-0011.

---

### M-0017 S2, ranked every other Sunday

**Current tested definition (catalog):** S2 ranked every other Sunday, a biweekly trading rule, not a calendar buy.

**Variants found.** No source describes a biweekly rebalance for cross-section momentum; sources rebalance weekly (XM-LTW, XM-TOPN, XM-VOLMAN) or, for the trend portfolio in #34, monthly (equal-weight, month-end). Variants of the weekly rule that matter for cadence:

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| XM-LTW (weekly), XM-TOPN, XM-VOLMAN | see M-0012 | #49, #53, #52 | MEASURED |
| XM-MONTHLY-TREND | Equal-weight portfolio of the top-N coins by volume, each running its own Donchian ensemble, rebalanced at month end; assets removed if 30-day median volume < $1 million or median daily move < 0.5% (a trend portfolio, not momentum ranking). | #34 | MEASURED |
| XM-FORM-1-4 | Formation 1, 2, 3, 4 weeks (1-week is the S2 rule): returns 2.7%, 3.3%, 4.1%, 2.5% per week (XM-LTW); in the top-30 study the 3-week lookback was best (Sharpe 1.66 train / 1.69 test, H=15). | #49, #53 | MEASURED |
| XM-TOPCAP | Top 30 by market cap or top 20 by trailing 30-day volume (S2) as the universe. | #52, #53 | MEASURED |

**How the Backtester could test it.** Rebalance every week vs every other week vs every 4 weeks, rank day Sunday 00:00 UTC vs other days, lookback {1, 2, 3, 4} weeks, holding {1, 2, 4} weeks. Data and caveats as M-0012.

---

### M-0018 Short-only plus skip small targets

**Current tested definition (catalog):** Combines V1 (short-only) and V2 (skip small targets).

**Variants found.** No distinct variants found: no source combines a short-only breakout with a cost filter. Use the short-side rows (TR-SHORT-DON, TR-SHORT-TURTLE, TR-SHORT-FUNDING) with the cost-filter rows (CF-3XFEE, CF-NETPROFIT, CF-MINSTOP, CF-REBAL20).

**How the Backtester could test it.** Cross the M-0013 and M-0014 grids; keep sample sizes in view (short-only trade counts were 52 and 29 to 36 in #36 over nine years).

---

## Variant counts per method

"Distinct" = rows in that method's table that are not just pointers to another method's rows.

| Method | Distinct variants found | Note |
|---|---:|---|
| M-0001 | 21 | amount/gating, day-of-month, frequency, ATH-drawdown, F&G, value averaging, halving windows |
| M-0002 | 2 | plus pool variants from M-0001 |
| M-0003 | 5 | split N, weekly split, start date, halving, drawdown gate |
| M-0004 | 9 | weekday/hour slot pool |
| M-0005 | 0 | uses the M-0004 pool (Friday 03:00 EST = 08:00 UTC if fixed UTC-5) |
| M-0006 | 0 | structure not described by any source |
| M-0007 | 0 | no distinct variants found |
| M-0008 | 4 | grid axes and design conventions; biweekly cells not measured by any source |
| M-0123 | 0 | weekday-specific slots taken from the M-0004 pool |
| M-0011 | 10 | breakout / trend rules |
| M-0012 | 6 | cross-section momentum |
| M-0013 | 4 | short-side rules |
| M-0014 | 6 | cost filters |
| M-0015 | 6 | exits and targets |
| M-0016 | 0 (rule) / 4 sizing | no source describes a fee-cap size rule |
| M-0017 | 1 | biweekly rebalance not described by any source |
| M-0018 | 0 | no source combines the two |

---

## Firecrawl log

Firecrawl calls made in this block: **0 (zero).** No Firecrawl tool was called at any point (before or after the Owner's 3:06 PM MST pause). All reading used WebSearch, WebFetch and a plain curl of one public PDF (Concretum / SSRN paper #34, which WebFetch cannot read as binary; fetched with curl from the public URL). The x MCP and TubeAlfred were not used. Nothing was "not reached (Firecrawl paused)": every page listed was reached; sources marked "(excerpt)" were read only as search-result excerpts, not because of a fetch failure.

## Coverage notes and gaps

- Methods in this block: M-0001 to M-0008, M-0011 to M-0018, M-0123 (17 tested methods). M-0009 and M-0010 are queued (not tested) and were skipped; M-0019 onward not started.
- Excerpt-only sources (#14 to #33 partly, #42 to #44, #47, #48, #54 and the TradingView and scalping-algo items) need a full read before their numbers are used in a prereg.
- Ahr999 formula, F&G start date in the team's file, perpetual-funding history length, and historical cap-ranked universes: not measured.
- Sources 1 to 9 were taken from the 2026-12-04 note without re-fetching.

**Next block starts at M-0019** (Winter phi on 4-hour bars; the Golden ratio / D. Winter phi category).
