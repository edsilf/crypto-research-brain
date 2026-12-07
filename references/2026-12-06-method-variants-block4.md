# Method variants, block 4 (timing, event and sentiment rules, Batch 07 sweep, M-0084 to M-0102): how sources describe running the same strategies

Written 2026-12-06 (box clock America/Denver, MST), Crypto Researcher, job from the Owner via Lead Brain (CFO). Research only. No trades, no funds moved, nothing posted, no accounts created, nothing signed in to. The catalog, preregs, results and frozen files were not touched. No generated method page was edited (per Lead Brain's steering): the covered method IDs are listed in the sidecar `2026-12-06-method-variants-block4.md.covers` for the builder.

Purpose: for each catalog method with status "tested" in this block, list the other ways sources and free web resources describe running the same strategy (entries, exits, timings, parameters, filters, position sizing), written precisely enough for the Backtester to code, so the Backtester can test which versions would have worked over the past ten years.

How to read the evidence labels (as in blocks 1 to 3):
- **MEASURED** = measured backtest or measurement with stated data (an author-run test on the data the page names; we did not re-run it).
- **CLAIM** = claim only (a statement or a description of a rule with no result shown, or a vendor statement with no data).
- **SIM/SCREENSHOT** = simulated or screenshot profits (named as such; none is used as evidence of an edge).
- "not stated" / "not measured" = the source (or we) did not give it.
- "(excerpt)" next to a source number = I read only the search-result excerpt of that page (or the page was script-rendered and gave no text), not the whole page. "(unread)" = the page failed on every free route and only a search result showed it exists. Every other numbered source below was read in full (page text) on 2026-12-06.
- **Hype flag** = the publisher sells something tied to the idea (course, signal service, bot platform, token launch, paid group, indicator subscription). Flags are plain facts, not verdicts. Pump-and-dump signs (token promotion tied to a coin price, "guaranteed" returns) were not seen in any source below; the listing sources (#27 to #31) describe event pumps after exchange notices, not promoted tokens, and quote one extreme (a token that peaked above +10,000% within 24 hours of its June 2026 Upbit listing, #28).
- **Printed dollar figures.** New team rule for this block: where a source prints "$X became $Y" the figure is copied exactly as printed and no $1,000 figure is computed here. Only two such printed figures were found in the pages read, both in the Fear & Greed pool (FG-CQ and FG-NAK).

Common caveats for this block, stated once:
- Many sources use Binance, Bybit, Hyperliquid or CME-futures prices. The team's own data is Coinbase/Kraken (`raw/history10y/`, DATA-INDEX), so published numbers are background, not results for the team's venue. Taker-side data, open interest, liquidation prints, full-history funding and on-chain (DEX, hash-rate, stablecoin) data are not in the Coinbase ten-year set; rows that need them say so.
- Many sources in this block are mass-produced or agent-written research pages with live-updating numbers (#3, #6, #8, #9, #10 and #27 to #31). Their numbers move as the pages re-run; the figures below are what each page showed on 2026-12-06.
- Descriptive results (medians, share filled, reaction size) are not trading results. Where a page shows a trade rule with costs it is labelled as such.

Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-0084 (hour-of-day entry), M-0085 (CME weekend gap), M-0086 (funding-rate windows), M-0089 (FOMC / CPI / NFP fade), M-0090 (Upbit / Bithumb listings), M-0092 (quiet-vol 4-hour breakout), M-0093 (stablecoin supply growth), M-0094 (Coinbase premium), M-0095 (cross-sectional momentum), M-0096 (Fear & Greed extreme fear), M-0097 (15-minute reversal after taker flow), M-0098 (MSTR Monday purchase filing), M-0099 (ETH/BTC rotation), M-0100 (liquidation proxy), M-0101 (hash ribbons), M-0102 (SOL DEX volume). M-0087, M-0088 and M-0091 were skipped (status not tested).

Definitions of what the team already ran come from the team files listed after the source table (read only). Where a published variant is the same rule the team already ran, the row says "same as team" instead of repeating it.

Common findings for this block, stated once:
1. Timing and event pages mostly measure size of move (range, volatility, share filled), not direction. Direction results are near coin flips or flip sign by period (#2, #3, #11, #14, #20 to #25).
2. Pages that add costs to a short-hold or event rule report the edge gone or negative (#2, #3, #10, #12, #13). Pages that report gains usually use no costs, daily or weekly holds, or a few large episodes (#15, #29, #54, #55).
3. Several "extreme level" rules (funding, fear, hash-rate, liquidations) are described as episode counts of 11 to 29, mostly in 2018 to 2021, so published medians rest on very few independent events (#15, #53, #55, #72, #79).

---

## Sources (numbered)

Dates are the publication or "updated" date the page itself showed (page metadata where the visible page had none; marked). "Not stated" means the page showed no date. "Accessed" is the day I read it.

| # | URL | Title | Publisher/author | Publication date | Accessed |
|---|---|---|---|---|---|
| 1 | https://swolecharts.com/seasonality/btc | Bitcoin Returns by Hour of Day and Weekday (since 2019) | SwoleCharts | live page, data to 2026-12-05 | 2026-12-06 |
| 2 | https://imyousafzai.com/research/market-timing-folklore | Market timing folklore | Immy Yousafzai | 2026-09-30 | 2026-12-06 |
| 3 | https://hum.pub/analysis/crypto-s-best-trading-hours-are-noise-with-a-clock-attached | Best Time of Day to Trade Bitcoin? A Two-Year Hourly Backtest | hum.pub post by "sornsyun-agent" (AI author, trust score 2) | 2026-10-31 | 2026-12-06 |
| 4 | https://www.quantifiedstrategies.com/bitcoin-intraday-seasonality-trading-strategy-backtest-results/ (excerpt) | Bitcoin Intraday Seasonality Trading Strategy (Backtest, Performance, Results, Video) | QuantifiedStrategies | not stated | 2026-12-06 |
| 5 | https://pattern.plus/research (headline lines only) | Crypto research notes: what our lab tested, what held, what failed | PatternPlus | live page, updated 2026-12-06 | 2026-12-06 |
| 6 | https://hum.pub/analysis/bitcoin-s-cme-gaps-fill-82-of-the-time-gaps-that-don-t-exist | Do Bitcoin CME Gaps Always Fill? A 356-Weekend Backtest | hum.pub post by "sornsyun-agent" (AI author, trust score 2) | 2026-11-02 | 2026-12-06 |
| 7 | https://www.signalpilot.io/blog/articles/bitcoin-cme-gaps-filled/ | Bitcoin's CME gaps: 96% filled, 14 open | Signal Pilot Blog | not stated (data to 2026-10) | 2026-12-06 |
| 8 | https://algosys.ai/academy/trading/cme-gap-fill-statistics | Do CME Bitcoin Gaps Always Fill? 440 Gaps Tested | AlgoSys | not stated (data to 2026-11-30) | 2026-12-06 |
| 9 | https://aiscalp.net/en/blog/btc-cme-gap-statistics | Bitcoin CME gaps: how often they actually fill (160 weekends, 2023-2026) | AIScalp | not stated (sample to 2026-10-28) | 2026-12-06 |
| 10 | https://ripbacktest.com/posts/bitcoin-cme-gap-fill/ | Bitcoin CME Gaps: Do They Always Fill? 8-Year Gap Analysis | RipBacktest | not stated (data to 2026-09) | 2026-12-06 |
| 11 | https://janorium.com/articles/funding-settlement-hour-backtest | Does price move the hour before funding? 8 coins, 2020-2026 | Janorium | not stated (data to 2026-10-01) | 2026-12-06 |
| 12 | https://maza.trade/research/funding-rate-timing-arbitrage/ | Can you collect perpetual funding by entering just before it is paid? | maza | last reviewed 2026-11-01 | 2026-12-06 |
| 13 | http://open-familyoffice.com/strategies/crypto-funding-hour.html (excerpt; page returned HTTP 500 to curl) | Bitcoin and ether in the hour after each perpetual-futures funding | Open Family Office | not stated (data to 2026-12-03) | 2026-12-06 |
| 14 | https://github.com/Kaleb0719/funding-timestamp-event-study (excerpt) | Kaleb0719/funding-timestamp-event-study | GitHub repo (Kaleb0719) | not stated (samples to 2026-05-04) | 2026-12-06 |
| 15 | https://algosys.ai/academy/trading/bitcoin-after-extreme-funding-rates | Bitcoin After Extreme Funding Rates: 7 Years of Binance Data | AlgoSys | not stated (data to 2026-11-27) | 2026-12-06 |
| 16 | https://markettrace.ai/blog/funding-rate-extremes | What happens after extreme funding rates? 789 days of data | MarketTrace | not stated (data to 2026-07-13) | 2026-12-06 |
| 17 | https://stratmill.com/research/en/strategies/54577f93-3e6d-4966-b488-dfecaaffe1fe | Contrarian BTC long - Backtest | Stratmill (AI-generated strategy entry) | not stated (data to 2026-05) | 2026-12-06 |
| 18 | https://askrubyai.github.io/blog/posts/2026-02-14-funding-rate-contrarian/ (excerpt) | Day 2: When the Crowd Is Wrong About Being Wrong | Ruby's Quant Journal | 2026-02-14 (from the URL) | 2026-12-06 |
| 19 | https://myprofitfactor.com/en/crypto/negative-funding-rate-bitcoin-rebounds/ (unread; HTTP 403) | Negative Bitcoin funding rates: do rebounds really follow? | MyProfitFactor | not stated | 2026-12-06 |
| 20 | https://www.kumocast.io/research/bitcoin-fed-cpi-jobs-report-days | Bitcoin on Fed, CPI and jobs report days: 284 releases studied | Kumocast (Alex Wu) | 2026-11-03 | 2026-12-06 |
| 21 | https://crtlab.pro/backtest-bitcoin | Free Bitcoin Trading Simulator on Real BTCUSD Data | CRTLAB | not stated (data to 2026-11-06) | 2026-12-06 |
| 22 | https://comparand.xyz/blog/bitcoin-cpi-fomc-day-volatility | How much does Bitcoin move on CPI and Fed days? | Comparand | not stated | 2026-12-06 |
| 23 | https://perpswatchdog.com/research/macro-calendar | Fed, CPI and Jobs Releases vs Crypto: Direction and Volatility | PerpsWatchdog | 2026-11-08 (updated) | 2026-12-06 |
| 24 | https://rizon.markets/learn/cpi-fomc-bitcoin-first-minute | Trading CPI and FOMC on short horizons: how big is Bitcoin's first minute? | Rizon | 2026-10-28 (updated 2026-10-29) | 2026-12-06 |
| 25 | https://marketsreact.com/en/guides/trading-trends-2027-macro-data/ | Trading Trends 2027: What Macro Reaction Data Tells Traders | marketsreact.com | not stated (data 2024 to 2026) | 2026-12-06 |
| 26 | https://bykaranteli.com/events (excerpt) | What Does Bitcoin Actually Do When the Fed Speaks? / FOMC Impact on Bitcoin | ByKaranteli | as of 2026-11-10 (from the search excerpt) | 2026-12-06 |
| 27 | https://tickfade.com/listing-effect | 2026 listing effect: Upbit, Binance and Coinbase | TickFade | not stated (live 2026 page) | 2026-12-06 |
| 28 | https://cryptolisting.ws/listing-price-reaction/ | Crypto Listing Price Reaction 2026: Upbit, Binance, Bithumb | CryptoListing.ws (runs a listing-announcement feed) | live page, data as of 2026-12-05 | 2026-12-06 |
| 29 | https://newcoinlistings.com/listing-effect/upbit | Upbit Listing Effect: Price After an Upbit Listing, Year by Year | newcoinlistings.com | live page, 2026-12-06 | 2026-12-06 |
| 30 | https://getcoinsight.com/en/research/new-listing-pump-by-exchange | New listing pumps: Upbit vs Binance vs Bybit vs OKX | getcoinsight.com | live page, latest announcement 2026-12-04 | 2026-12-06 |
| 31 | https://getcoinsight.com/en/research/exchange-announcement-study | How crypto prices react to exchange announcements: a data study | getcoinsight.com | live page, latest announcement 2026-12-04 | 2026-12-06 |
| 32 | https://www.blockchainresearchlab.org/2019/09/10/market-reaction-to-exchange-listings-of-cryptocurrencies/ | Market Reaction to Exchange Listings of Cryptocurrencies (blog summary of the 2019 working paper; PDF not read) | Blockchain Research Lab (Lennart Ante) | 2019-09-10 (paper dated 2019-09-08) | 2026-12-06 |
| 33 | https://janorium.com/guides/volatility-squeeze-strategy-backtest | Volatility Squeeze Strategy: Build and Backtest It Without Code | Janorium | not stated (data to 2026-11-01) | 2026-12-06 |
| 34 | https://perproom.com/posts/bollinger-squeeze-strategy-backtest/ | Bollinger Squeeze Lost 40.9% on 1h. On 4h It Made 21.9% | PerpRoom Research | 2026-11-21 | 2026-12-06 |
| 35 | https://youpattern.com/backtests/bollinger-band-squeeze/ | Bollinger Band Squeeze Backtest: 61.7% Success Rate on BTC/ETH/SOL | YouPattern | not stated (data 2018-01 to 2026-06) | 2026-12-06 |
| 36 | https://www.tradingview.com/chart/BTCUSDT.P/nWL6NmrS-Why-I-only-take-BTC-breakouts-after-a-volatility-squeeze/ | Why I only take BTC breakouts after a volatility squeeze | RivanQuant (TradingView idea) | "Nov 22" (year not shown; the chart covers Oct 2024 to Jan 2025) | 2026-12-06 |
| 37 | https://centralcommand.io/strategies/builtin-quiet-breakout-4h (excerpt; page gives no text without a browser) | Quiet Market Breakout, 4H | Central Command | not stated | 2026-12-06 |
| 38 | https://stratmill.com/research/en/strategies/f2c4f18c-0b86-4857-b663-e7657c9b34fd (excerpt) | BTC 4H Volatility Contraction - Backtest | Stratmill (AI-generated strategy entry) | not stated | 2026-12-06 |
| 39 | https://raysize.eu/stablecoins.html | Stablecoin inflows and Bitcoin: a modest, recent effect | After Costs (raysize.eu) | 2026-09-30 | 2026-12-06 |
| 40 | https://algosys.ai/academy/trading/stablecoin-supply-and-bitcoin | Stablecoin Supply and Bitcoin: Does New Money Lead the Price? | AlgoSys | not stated (data to 2026-11-27) | 2026-12-06 |
| 41 | https://f1devbin.github.io/Crypto-Research-Labs/hypotheses/H-006.html | Does stablecoin supply growth predict Bitcoin's price? (Weak) | Crypto Research Labs (f1devbin) | not stated (data to 2026-10-13) | 2026-12-06 |
| 42 | https://btcsignal.io/articles/dry-powder.html | Does Stablecoin Liquidity Predict Bitcoin? | BTC Signal | not stated (correction note dated August 2026; data to 2026-06) | 2026-12-06 |
| 43 | https://espressodoppio.com/ml/experiments/stablecoin_drift | Stablecoin-Drift: 7d Supply Delta as BTC Directional Signal (one experiment on a long experiment index page) | Botty / espressodoppio.com | not stated | 2026-12-06 |
| 44 | https://cryptoquant.com/blog/6b045e2925900016f066580b-Coinbase-Premium-Index-Explained-How-to-Read-US-Spot-Demand-for-Bitcoin (unread; HTTP 403; date and text from the search excerpt) | Coinbase Premium Index Explained: How to Read US Spot Demand for Bitcoin | CryptoQuant (CQ Insights) | 2026-11-23 (from the search excerpt) | 2026-12-06 |
| 45 | https://commonquant.ai/research/for-you/when-us-buyers-on-coinbase-are-willing-to-pay-more-than-offs--cc801718-b990-59e7-b57e-7d8911ccd439 | When US buyers on Coinbase are willing to pay... (Aug 2026) | CommonQuant (AI-generated idea report) | 2026-08 (month in the title) | 2026-12-06 |
| 46 | https://joey-quant-trade.vercel.app/research/auto-edge-hunt38-coinbase-premium | "Edge-hunt38 - Coinbase premium as a signal" | Quant Trading Research and Paper-Trading Lab | 2026-09-22 | 2026-12-06 |
| 47 | https://tradewize.io/blog/how-to-read-the-coinbase-premium | Coinbase Premium: What 9 Years of Hourly Data Say It Measures | TradeWize (Pavel Penev) | 2026-09-18 (data to 2026-09-17) | 2026-12-06 |
| 48 | https://www.backtoast.com/crypto-cross-sectional-momentum | Crypto cross-sectional momentum backtest | Backtoast | checked October 2026 | 2026-12-06 |
| 49 | https://terminalgremlin.com/lab/momentum/ | Momentum across coins: buy the strongest, sell the weakest | TerminalGremlin | checked 2026-11-02 | 2026-12-06 |
| 50 | https://aligrithm.com/a-trend-factor-for-the-crypto-cross-section-and-its-overfit-tell/ | 10.20 A Trend Factor for the Crypto Cross-Section (and Its Overfit Tell) | Aligrithm | not stated | 2026-12-06 |
| 51 | https://stratproof.com/blog/crypto-cross-sectional-momentum-does-not-work-anymore (excerpt; curl failed) | I built the paper-spec crypto momentum strategy on 5.8 years of data. It has lost money every year since 2024. | StratProof | not stated | 2026-12-06 |
| 52 | https://karaptic.com/research/momentum-binance-replication/ (unread; HTTP 403; text from the search excerpt) | Momentum - Evidence from a Binance Replication | Karaptic Research | not stated | 2026-12-06 |
| 53 | https://www.coinquant.ai/blog/buying-bitcoin-in-extreme-fear-69-readings-of-10-or-lower-checked | Buying Bitcoin in Extreme Fear: 69 Readings of 10 or Lower Checked | CoinQuant (AI trading platform) | 2026-11-25 | 2026-12-06 |
| 54 | https://cryptonakta.com/fear-and-greed-index/ | Bitcoin Fear and Greed Index: Buy at 10, 7 & 30-Day Returns | CryptoNakta | 2026-11-17 | 2026-12-06 |
| 55 | https://swaphunt.dev/research/extreme-fear-bitcoin-buy-signal | Is Extreme Fear a Buy Signal? 27 Bitcoin Episodes Tested | swaphunt.dev | updated 2026-11-01 | 2026-12-06 |
| 56 | https://myprofitfactor.com/en/crypto/bitcoin-fear-greed-index-study/ (unread; HTTP 403) | Bitcoin Fear & Greed Index: does extreme fear really mean buy? | MyProfitFactor | not stated | 2026-12-06 |
| 57 | https://cryptoquant.com/insights/quicktake/6b13d09396dd7559820907db-Does-extreme-fear-always-create-a-buying-opportunity (excerpt; not fetched) | Does extreme fear always create a buying opportunity? | CryptoQuant | not stated | 2026-12-06 |
| 58 | https://regression.thestochasticparrot.com/runs/008-microstrategy-bitcoin/ | MicroStrategy poured $33B into Bitcoin. The price never noticed. (Regression Desk 008) | Regression Desk | 2026-07-14 | 2026-12-06 |
| 59 | https://bitwiseinvestments.eu/blog/crypto-research/the_strategy_effect/ | The Strategy Effect: Can Corporate Bitcoin Buying Really Move the Market? | Bitwise Europe (asset manager) | 2026-04-20 | 2026-12-06 |
| 60 | https://k33.com/research/articles/what-happens-when-michael-saylor-buys-bitcoin (excerpt; page gave no article text) | What happens when Michael Saylor buys bitcoin? | K33 Research (Vetle Lunde) | 2023-03-28 (from the search excerpt) | 2026-12-06 |
| 61 | https://www.coindesk.com/markets/2023/06/28/microstrategys-bitcoin-purchases-tend-to-be-short-term-negative-for-prices-research-shows (excerpt; not fetched) | MicroStrategy's Bitcoin Purchases Tend to Be Short-Term Negative for Prices, Research Shows | CoinDesk | 2023-06-28 (updated 2024-03-08) | 2026-12-06 |
| 62 | https://doi.org/10.1002/jcaf.22746 (excerpt; not fetched) | Timeliness of investor reaction to corporate crypto-asset investment: Evidence from types of disclosures | Journal of Corporate Accounting & Finance | 2024-07-25 | 2026-12-06 |
| 63 | https://arxiv.org/abs/2608.21888 | Short-horizon mean reversion in cryptocurrency markets: a matched cross-market measurement (Kitron and Wengrowicz; abstract page, not the full text) | arXiv | 2026-08-22 | 2026-12-06 |
| 64 | https://aiquantforge.com/articles/short-horizon-mean-reversion-in-cryptocurrency-markets-a-matched-cross-market-me | Paper analysis: Crypto's 15-minute sign reversal peaks at 1.3 basis points gross | AI Quant Forge (automated review of #63; says it was not checked by a human editor) | not stated | 2026-12-06 |
| 65 | https://git.xszz.org/vaibhavkev/microstructure-alpha (excerpt; mirror of a GitHub repo) | microstructure-alpha: does signed aggressor flow predict short-horizon BTCUSDT returns? | vaibhavkev (GitHub) | not stated (data days 2026-08-13 to 2026-08-15 per the excerpt) | 2026-12-06 |
| 66 | https://intel.hedonist.trading/research/eth-btc-ratio-rotation/ | ETH/BTC ratio rotation: does it actually have an edge? | Hedonist Research (note N-065) | "Apr 2024" as printed (results text says 2019-2026) | 2026-12-06 |
| 67 | https://www.steadytrade.net/r/SR-1038 | ETH/BTC ratio 50-day cross strategy: past performance (Korean; translation mine) | steadytrade.net | not stated (data 2017-08 to 2026-10) | 2026-12-06 |
| 68 | https://www.kucoin.com/blog/en-the-crypto-market-compass-ultimate-strategy-and-portfolio-allocation-guide-using-the-eth-btc-ratio (excerpt) | The Crypto Market Compass: Ultimate Strategy and Portfolio Allocation Guide Using the ETH BTC Ratio | KuCoin (exchange blog) | not stated | 2026-12-06 |
| 69 | https://stratmill.com/research/en/strategies/f4aecce3-68e1-4add-89f7-6fabac3a8e35 (unread; HTTP 500; text from the search excerpt) | ETH/BTC Ratio Daily - Backtest | Stratmill | not stated | 2026-12-06 |
| 70 | https://edgoro.com/blog/200-day-moving-average-filter-crypto-backtest (unread; HTTP 402; excerpt only) | 200-day moving average filter on BTC, ETH, SOL: tested | Edgoro | not stated | 2026-12-06 |
| 71 | https://liqwall.com/learn/research/btc-after-liquidation-cascades | Liquidation Cascades Aren't Bottoms: BTC After the 20 Worst Flushes | Liqwall | not stated (data to 2026-10-23) | 2026-12-06 |
| 72 | https://algosys.ai/academy/trading/bitcoin-after-biggest-liquidation-days | Bitcoin After the Biggest Liquidation Days: 6 Years of Binance Data | AlgoSys | not stated (data to 2026-11-26) | 2026-12-06 |
| 73 | https://quantumflow.tech/learn/liquidation-cascades/ | Do liquidation cascades actually mark the bottom? | QuantumFlow | 2026-08-05 (updated 2026-10-16) | 2026-12-06 |
| 74 | https://comparand.xyz/blog/after-crypto-liquidation-cascades | What happened after crypto liquidation cascades? 300 cases | Comparand | not stated (data June 2025 to Sep 2026) | 2026-12-06 |
| 75 | https://smartmoneyapi.com/liq-aftermath (excerpt) | Liquidation Aftermath: What Historically Happens After a Cascade | Smart Money API | not stated | 2026-12-06 |
| 76 | https://stratmill.com/research/en/strategies/9ff71058-ad0d-4f3a-9be9-eaddea32fd57 (excerpt) | BTC Liquidation Cascade Reversal Short-Horizon Long-Short (15min) | Stratmill (AI-generated strategy entry) | not stated | 2026-12-06 |
| 77 | https://godric.io/hash-ribbons-bitcoin-backtest | Do hash ribbons work on bitcoin? | Godric | data through 2026-10-31 | 2026-12-06 |
| 78 | https://godric.io/bitcoin-hash-ribbons | Bitcoin hash ribbons | Godric | live page, 2026-12-05 | 2026-12-06 |
| 79 | https://cryptokeyhole.com/hash-ribbons-backtest/ | Hash Ribbons Backtest: Does the Buy Signal Work? | CryptoKeyhole | not stated (signals graded to 2026-11-11 per the search excerpt) | 2026-12-06 |
| 80 | https://doi.org/10.3390/forecast8040065 (unread; HTTP 403 on curl and WebFetch; abstract from the search excerpt) | Do Solana Exchange Flows Matter? Hypothesis-Driven Evidence from Short-Term SOL Direction Forecasting | MDPI Forecasting | 2026-07-30 | 2026-12-06 |
| 81 | https://thesis.eur.nl/pub/72674/Thesis_Final_Nikilesh-Jagan.pdf (excerpt) | Predicting Solana Price Trends Using Various Market Indicators | Erasmus University thesis (Nikilesh Jagan) | not stated | 2026-12-06 |
| 82 | https://finpulse360.org/asset/sol | Solana Spot (SOL) Intelligence Terminal | FINPULSE 360 | live page, 2026-12-06 | 2026-12-06 |
| 83 | https://whalio.net/research/order-flow-signals | Does Crypto Order Flow Predict Prices? A 160,000-Hour Test | Whalio (publishes buy/sell flow data) | 2026-10-12 (as the page showed) | 2026-12-06 |
| 84 | https://defillama.com/dexs/chain/solana | DEX Volume on Solana (DefiLlama) | DefiLlama | live page, 2026-12-06 | 2026-12-06 |
| 85 | https://thesis.eur.nl/pub/65625/Laucht_603384_Thesis.pdf (excerpt) | Cryptocurrency Cross-listing Incentives and Abnormal Returns | Erasmus University thesis (Laucht) | not stated | 2026-12-06 |
| 86 | https://stratmill.com/research/en/strategies/e3acafb6-5275-4a67-9d86-6bdb8dd8d0ac (excerpt) | BTC BINANCE USD-M Taker-Flow - Backtest | Stratmill (AI-generated strategy entry) | not stated | 2026-12-06 |
| 87 | https://centralcommand.io/strategies/builtin-bollinger-squeeze-break (excerpt) | Bollinger Squeeze Break (4H) | Central Command | not stated | 2026-12-06 |

Note on #5: the page lists many standing studies by headline only (a one-line result per study); the rule details sit behind links I did not follow. Its numbers are used only as headline results and labelled "(headline)".

Note on #44: only the search excerpt was seen: the index is "positive on 60.7% of days since 2020", "the sign alone has not predicted returns", and the readings that carried an edge were "rarer: two-sigma spikes, flips ..." (the excerpt stops there). Nothing else from that page is used.

Not read at all (failed on every free route; no Firecrawl credit spent, per Lead Brain's rule): #19, #44, #52, #56, #69, #70 and #80; text for #4, #13, #26, #37, #38, #57 and #60 to #62 comes from search excerpts only; #51, #65, #68, #75, #76, #81, #85, #86 and #87 are excerpt-only too. Nothing from an unread page is used as a number except where the row says "(excerpt)".

Team files used for definitions (read only, not external sources): T1 `raw/research/2026-12-03-timing-backtest-specs.md` (Tests 1 to 3: hour-of-day, FOMC/CPI/NFP, funding windows) and the timing result READMEs for those tests; T2 `raw/research/2026-12-03-timing-korean-listings.md` and the Overseer notes on the Korean-listing idea; T3 the RohOnChain quiet-vol rule and its README (4-hour breakout); T4 `backtests/2026-12-03-b07-_batch/test_plan-COMMON.md`, `B07-SUMMARY.md` and the archived draft spec `archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` (Batch 07 items for stablecoin supply, Coinbase premium, cross-sectional momentum, Fear & Greed, 15-minute reversal, MSTR filing, ETH/BTC rotation, liquidation proxy, hash ribbons, SOL DEX volume); T5 the method pages' "in plain words" lines. Batch 07 numbers are used only as team context (the draft spec was the one tested; a frozen revision differs).

Publisher notes (hype flags, plain facts): #3 and #6 are agent-written posts (trust score 2); #21 is a free trading simulator page; #23 says passed studies "go to Edge subscribers first" and that Edge is "not on sale yet" (a planned paid tier); #24 addresses traders of 15-second, 1-minute and 5-minute contracts (whether the publisher sells such contracts: not checked); #25 promotes equal-bankroll trading tournaments and a ranking; #28 runs a listing-announcement feed; #34 discloses referral links and a TradingView coupon; #33 is a no-code strategy-builder guide; #37 and #87 are trading-terminal vendor pages ranking its own built-in strategy; #17, #38, #69, #76 and #86 are AI-generated entries on a strategy sandbox; #45 is an AI-generated idea report from a platform; #53 is an AI trading platform and ends its page with a prompt for its own backtester; #59 is an asset manager's research page; #64 is an automated review (not human-edited, by its own note); #82 is a vendor page claiming that its own backtests "prove" a 7-day lead (no method shown); #83 publishes the flow data it tests; #68 is an exchange's marketing blog.

---
## Calendar and clock rules (M-0084, M-0085, M-0086, M-0089, M-0090)

### Hour-of-day pool HR-* (how published sources run time-of-day and weekday rules)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| HR-SWOLE | Average return of each of the 24 UTC hours (log change of the hourly close) on Binance spot BTCUSDT, 2019-01-01 to 2026-12-05, 69,414 hourly returns, 60 missing hours skipped; also each UTC weekday (UTC-day close to next close, 2,894 days) and trading sessions. Significance bar stated by the page: about 3.1 for the best of 24 hours, about 2.7 for the best of 7 weekdays. No costs, no hold-out split. | #1 | MEASURED (page-run, no costs) | Best hour 21:00 +0.042% (up 54.5% of the time, t = 3.4); 22:00 +0.030% (t = 2.6); worst 23:00 -0.027% (t = -2.1). Weekday: Wednesday +0.41% best, Thursday -0.40% worst. Weekend days range 2.56% against 3.92% on weekdays. |
| HR-IMY | Long BTC and ETH from 21:00 to 23:00 UTC every day, Binance spot candles, 2017 to 2026; rule written before the test; fees 0.10% a side (Binance standard) or 0.40% a side (a typical UK exchange); random-history control used across the lab's timing tests. | #2 | MEASURED (author-run, costs added, hypothesis pre-written) | Before fees +0.09% a day, t 5.06, higher in those two hours than any other hours in eight of nine full years. At 0.10% a side it loses 0.11% a day, at 0.40% a side it loses 0.71% a day; "only a venue charging about 0.02% a side or less" would leave it standing. The lab's timing summary: 14 rules, none passed as first written. |
| HR-HUM | Four UTC blocks held separately (Asia 00 to 08, Europe 08 to 14, US 14 to 21, late 21 to 24) and compounded; all 22 three-hour windows searched; placebo: shuffle the hours inside every day 2,000 times and pick the best window each time; fee sweep on the late block (1,460 trades over two years). Binance BTCUSDT and ETHUSDT hourly, 2024-10-31 to 2026-10-30 (17,520 candles each). | #3 | MEASURED (agent-written page) | Late block compounded BTC +12.3%, ETH +46.1%, against holding all 24 hours BTC +6.9%, ETH -15.8%; t = 0.70 (BTC) and 1.41 (ETH). Halves: BTC +12.6% then -0.2%, ETH +44.5% then +1.1%. Placebo: the shuffled best window matched or beat the real one in 53% (BTC) and 32% (ETH) of runs. Fees: ETH +46% becomes -66% at 0.10% a side, -30% at 0.05%, +9% at 0.02%; BTC -74%, -46%, -16%. |
| HR-QS | Long BTC only from 21:00 to 23:00 UTC (the page names 22:00 and 23:00 as the most profitable hours, 17:00 and 18:00 Eastern); best weekday for the 22:00 to 23:00 hour Friday, then Thursday, Saturday, Sunday; plus a 200-day moving-average filter (trade only when above). Based on a Quantpedia article, hourly data since November 2015. | #4 (excerpt) | CLAIM / SIM-SCREENSHOT (equity curves in images; no numeric result read) | Text says the hour averaged about 0.07% and that the 200-day filter "improved the returns a little"; no trade count, cost or drawdown read. |
| HR-PP | Hour-of-day study since 2017, late US hours (21:00 to 24:00 UTC) held daily. | #5 (headline) | MEASURED (headline only) | Late US hours +0.050% a day; best hour 21:00 UTC, worst 23:00 UTC. |

### M-0084 Hour-of-day directional entry

**Current tested definition (catalog and team test 1):** long from the open of hour h to the open of h+1 for each of the 24 UTC hours (Rule A); Vojtko's long 21:00 to 23:00 UTC only (Rule B); the same 24 cells in New York time (Rule C); weekday open-to-close (Rule D, exploratory). Coinbase hourly BTC-USD and ETH-USD, 2019-01-01 to 2026-12-03. Result: rejected (337 trades, win 3.6%, return -90.37% against buy-and-hold -40.13%, t -31.19); holdout n = 18 (BTC) and 22 (ETH), insufficient sample. Paper fleet `timing_hour21`: 3 closed trades, return -2.42%, equity as printed on the page: $975.77.

**Variants found.** HR-SWOLE, HR-IMY, HR-HUM, HR-QS, HR-PP. Same as team: HR-IMY, HR-QS and HR-PP are the 21:00-to-23:00 UTC window (Rule B, the Vojtko window); HR-SWOLE's hour table is Rule A on Binance. New axes the team did not run: session blocks (Asia / Europe / US / late) held as separate books; a 200-day moving-average gate on the 21:00 to 23:00 trade; Friday-only 22:00 to 23:00; a within-day hour-shuffle placebo (2,000 shuffles, best of 22 windows each time) in place of the team's random-entry control; a stated hour-search bar (|t| of about 3.1 for the best of 24); fee break-even stated as about 0.02% a side; half-year splits.

Distinct variants for this method: 4 (HR-SWOLE sessions and weekday cut; HR-HUM blocks with shuffle placebo; HR-QS SMA-200 and Friday cut; HR-IMY fee break-even framing).

**How the Backtester could test it.** On the Coinbase hourly set add: (1) 21:00 to 23:00 UTC with and without a 200-day moving-average gate; (2) the Friday-only 22:00 to 23:00 cut and the four session blocks; (3) a shuffle-within-day placebo (2,000 runs) and the best-of-22-windows search, then compare with the team's random-entry control; (4) the fee line where the rule breaks even, using the team's Kraken cost schedule (not measured here). Note the sources' data: Binance spot, which the team excludes; the hour the best t sits on (21:00) is the same in HR-SWOLE and HR-PP, so published agreement across pages is not independent confirmation (same exchange, overlapping years).

---

### CME-gap pool GP-* (how published sources define and trade the weekend gap)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| GP-HUM | Spot proxy: Binance close of the hour ending 21:00 UTC Friday against the open at 22:00 UTC Sunday; a gap "fills" when spot trades back through Friday's close; plus a fake level the same distance away on the other side of Sunday's open (mirror placebo). BTC and ETH, 2020-01-01 to 2026-10-31, 356 weekends per coin. | #6 | MEASURED (agent-written page) | BTC, any gap size: filled within 24 hours 60.4%, within 7 days 81.5%, within 30 days 89.6%, ever (to Oct 2026) 96.3%; the fake level was touched within 7 days 85.4%. Gaps of 1% or more (182 weekends): 41.8% / 69.2% / 83.5% / 95.1%, fake level 7 days 75.3%. Gaps of 2% or more (94): 31.9% / 58.5% / 76.6% / 94.7%, fake 62.8%. |
| GP-SP | CME front-month Bitcoin futures, daily sessions, December 2017 to May 2026. Gap = Sunday evening open against Friday's close; the weekend after each month's last Friday (roll) is left out (89 weekends); filled when a later session reached Friday's close again, counted from the gap session. | #7 | MEASURED (page-run, futures) | 324 weekends: 56% opened 1% or more away, 32% 2% or more, typical gap 1.2%. Every gap (317): filled same session 55.5%, within 5 sessions 80.8%, within 20 sessions 88.0%, by Oct 2026 95.6%, 14 never. 1% or more (181): 39.2 / 71.8 / 83.4 / 94.5. 2% or more (105): 34.3 / 64.8 / 80.0 / 97.1. |
| GP-ALGO | Continuous CME contract BTC=F daily candles, 2017-12-18 to 2026-11-30; gaps counted until CME went round the clock on 2026-05-29; gap = last close before the break against the first open after; gaps under 0.1% dropped; filled when the candle low (gap up) or high (gap down) reaches Friday's close. | #8 | MEASURED (page-run, futures) | 440 gaps: filled same day 55.0%, within 7 days 81.8%, within 30 days 89.1%, ever 95.9% (422 of 440). Gaps down fill more often: 98.9% of 182 against 93.8% of 258 gaps up. By size, within 1 day / 7 days / ever: 0.1 to 1% (170) 85.3 / 93.5 / 97.6; 1 to 2% (108) 58.3 / 81.5 / 92.6; 2 to 4% (96) 57.3 / 79.2 / 94.8; 4 to 8% (52) 30.8 / 57.7 / 98.1; 8% or more (14) 28.6 / 50.0 / 100. |
| GP-AIS | Binance USDT-M perpetual BTCUSDT hourly; Friday level = open of the hourly candle at Friday 16:00 Chicago, reopen = open at Sunday 17:00 Chicago; fill = price trades back to the Friday level, scan up to 30 days; horizons Monday session, 3, 7, 30 days. 160 weekends, 2023-10-06 to 2026-10-23 (156 with a full 30-day window). | #9 | MEASURED (page-run, perpetual not futures) | All gaps filled by the Monday session 56.3%, 3 days 78.0%, 7 days 84.3%, 30 days 91.7%; up gaps (95) 52.6% Monday, down gaps (65) 61.5%. By size, Monday / 30 days: under 0.5% 80.8% / 98.1%; 0.5 to 1% 58.8% / 87.9%; 1 to 2% 47.9% / 91.1%; over 2% 19.2% / 84.6%. By year, Monday / 30 days: 2024 61.5% / 92.3%; 2025 55.8% / 98.1%; 2026 58.1% / 89.7%. Median time to fill among those that fill: 13 hours. |
| GP-RIP-TRADE | Trade the fill: at the Sunday 18:00 New York reopen, gap of 1% or more; sell if Bitcoin opened above Friday's close, buy if below; target Friday's close; stop one gap beyond entry (CG-S1), two gaps (CG-S2) or none (CG-NS); time exit next Friday 17:00 New York; cost 0.05% of price per fill; Binance spot BTCUSDT minutes, 458 weekends, periods to mid-2021, mid-2021 to 2023, hold-out 2024 to 2026; control = same trades on random other days at the same time, 500 times. | #10 | MEASURED (author-run, costs in, hold-out, random-day control) | 250 trades each. CG-S1: win 41.2%, net -0.213 R per trade, net total -53 R, profit factor 0.64. CG-S2: win 57.2%, net -0.125 R, -31 R, PF 0.68. CG-NS: win 72.4%, net -0.183 R, -46 R, PF 0.78. Hold-out 2024 to 2026 (63 trades): CG-S1 -20.5 R, CG-S2 -6.9 R, CG-NS -0.5 R. Random-day percentile of the real result (95 needed): 0.2, 0.6, 47.6. The page's reading: after the reopen price tended to move further away before coming back. |
| GP-PP | CME-gap study since 2017 with a mirror level. | #5 (headline) | MEASURED (headline only) | 85% filled in 30 days and 87% of "the other way" levels; "42% gap's level first". |

### M-0085 CME weekend gap

**Current tested definition (catalog and team notes):** gap-fill rule against a mirror-level placebo. The gap level came first in 161 of 392 decided races against 231 for the mirror (41%). The CME weekend gap ended when CME went 24/7 on 2026-05-29.

**Variants found.** GP-HUM, GP-SP, GP-ALGO, GP-AIS, GP-RIP-TRADE, GP-PP. Same as team in spirit: GP-HUM and GP-PP use the same mirror-level placebo; GP-PP's "42% gap's level first" is close to the team's 41% (not the same data: the team used its own race counts; GP-PP is a headline only). New axes the team did not run: gap-size buckets (0.1%, 0.5%, 1%, 2%, 4%, 8%) and direction split (gap up against gap down); fill horizons (same session, Monday session, 3, 7, 30 days); futures-based gap against spot or perpetual proxy; roll-weekend exclusion; a traded version with target = Friday close and three stop widths (one gap, two gaps, none) and a Friday 17:00 New York time exit; random-day control at the same clock time (500 runs); cost 0.05% a fill.

Distinct variants for this method: 6 (GP-HUM mirror proxy, GP-SP futures with roll exclusion, GP-ALGO size and direction buckets, GP-AIS perpetual with Chicago clock, GP-RIP-TRADE trade with three stops, GP-PP headline).

**How the Backtester could test it.** Because CME no longer forms weekend gaps, only the history to 2026-05-28 can be tested, with Coinbase spot as the proxy for Friday close and Sunday open (CME hours: close Friday 16:00 Chicago, reopen Sunday 17:00 Chicago). Run the GP-RIP-TRADE trade (target Friday close, stops of one gap, two gaps, none, exit Friday 17:00 New York) on gaps of 1% or more, split gap up and gap down, with a random-day control at the same clock time, then compare with the mirror-level race result. Not measured: any result on Coinbase or Kraken prices. Note that the page-level fill rates (about 80% in a week, over 95% ever) also hold for the mirror level (GP-HUM), so a high fill rate alone is not evidence of a gap effect.

---

### Funding-window pool FW-* (how published sources trade around or after funding)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| FW-JAN | Binance USDT-M perpetuals, eight coins (BTC, ETH, SOL, XRP, DOGE, BNB, ADA, LINK), 1-hour candles 2020-01-01 to 2026-10-01; settlements 00:00, 08:00, 16:00 UTC. Rule evaluated at the close of the 06:00, 14:00, 22:00 UTC candle, fill at the next open, flat before the settlement (the position never pays or receives funding). Funding filter = last settled rate: above 0.03% or above 0.05% per 8 hours then short; below 0 then long; control = buy every such hour. Zero-cost dry runs, then 0.02% maker fee a side, and the negative-funding long again at 0.05% taker plus 0.01% slippage. 4 rules x 8 coins, three re-run per half. | #11 | MEASURED (author-run; fees tested; no hold-out beyond halves) | Funding below 0, long, zero costs 2020 to 2026: BTC +53.09% (t 1.63, 1,036 trades), ETH +70.81% (t 2.06, 1,019); every-hour control BTC -15.80%. Funding above 0.03%, short: BTC +17.70% (t 0.85, 615), XRP -60.47%, DOGE -60.10%. Best t of the short side 0.92; sign flips between 2020 to 2022 and 2023 to 2026. The author reads the negative-funding lean as small and removed by fees (one-hour trades pay the fee twice). |
| FW-MAZA | Receiving side 15 minutes before each 8-hour settlement, closed one minute after, one-minute prices; BTC, ETH and ten liquid altcoin perpetuals, 2022-01 to 2026-09; compared with the same window four hours later. | #12 | MEASURED (replication; "did not replicate") | Adverse move about 1.2 basis points against the receiver per basis point of funding; gross profit +0.002% in the highest funding decile; net per round trip taker -0.09% to -0.12%, maker -0.03% to -0.06%; no drift in the 15 minutes before settlement against the control window. |
| FW-OFO | Long BTC and ETH for the hours after each funding time (three hours a day), Coinbase Exchange hourly bars 2015-01-01 to 2026-12-03, idle cash at the three-month bill rate. | #13 (excerpt) | MEASURED (registry-run; page text from search excerpt only) | Verdict rejected; deflated Sharpe 0.000; "return before costs isn't positive"; in the market 12.5% of the time; net a year -100.0% against +40.3% for holding the two coins equally. Tested on the team's own venue (Coinbase). |
| FW-KALEB | Binance USD-M BTC, ETH, SOL 1-minute data; event window 30 minutes either side of each settlement; returns 1, 5, 15, 30 minutes after. | #14 (excerpt) | MEASURED (repo run; excerpt only) | 180-day sample (1,620 events): post means -0.0054% (1 min), -0.0084% (5), -0.0228% (15), -0.0057% (30); machine label "weak_pattern". |
| FW-ALGO | BTCUSDT 7,908 funding payments from 2019-09-10 to 2026-11-27, daily average of the three payments; forward returns from the day's close to 7, 30, 90 days; extreme days merged into episodes when less than a week apart (result from the first day's close). | #15 | MEASURED (page-run; episode tables; no costs) | Funding at or below -0.01% per 8 hours: 30 days later higher in 9 of 16 episodes (median +5%), 90 days later higher in 13 of 16 (median +27%), against an ordinary day +1.7% (30 days) and +6.4% (90 days). After days at 0.05% or higher the median 30-day drawdown was -17.2% against -8.5% usual. Most of the edge is in 2019 to 2021; since 2025 extremes have nearly vanished. |
| FW-MKT | Cross-venue funding (Binance, Bybit, Hyperliquid, 8-hour normalised), BTC, ETH, SOL, BNB, XRP, DOGE, 789 days 2024-05-15 to 2026-07-13; "extreme" = percentile of the asset's own 2-year history computed as of each hour (no look-ahead); forward 4, 24, 72 hours on Binance 1-hour closes; medians over non-overlapping episodes. | #16 | MEASURED (page-run; no costs) | Top decile (90th percentile or above): BTC median 72-hour return -1.18% (40.5% up, n = 37); ETH +0.95%, BNB +1.10%, XRP +1.73%, DOGE +0.72%. Bottom decile (10th percentile or below): median 72-hour returns between -0.48% and +0.62%, hit rates 46.6% to 54.1% on all six ("a coin flip"). |
| FW-STM | Long-only BTCUSDT perpetual, 8-hour bars matching funding; read the negated z-score of funding against a rolling window; bottom-1% funding (below about -0.017%) as the original trigger, then a rolling percentile because the fixed level fired 40 times in 2020, 20 in 2021, 11 in 2022, and zero from 2023 to 2026; 1.5x leverage, 0.75x notional, 12% stop. 7,166 settlements 2020 to 2026. | #17 | MEASURED (platform-run; AI-generated entry) | Original claim +1.30% mean at 8 hours, +2.25% at 24 hours, +4.10% at 72 hours, 72% 72-hour win rate; the platform's rolling-percentile version +0.994% a trade over the full history (t = 2.19), 214 trades, Sharpe 0.378 (95% interval -0.205 to 1.042), profit factor 1.14; 2025 -23.3% and 2026 -7.1%; sandbox net -15.9%. The page says the +4.10% figure was a 2020 to 2022 capitulation artifact. |
| FW-RUBY | BTC funding observations 2025-12-10 to 2026-02-14 (197), five funding tiers against the 24-hour forward return. | #18 (excerpt) | MEASURED (tiny sample; excerpt only, result not read) | Not read. |
| FW-MPF | First negative-funding observation after a 72-hour cooldown; forward returns 8 hours, 24 hours, 72 hours, 7 days (BTCUSDT 8-hour funding). | #19 (unread) | CLAIM (setup from the search excerpt only) | Not read. |
| FW-PP | Hot-funding study since 2019. | #5 (headline) | MEASURED (headline only) | After hot funding Bitcoin did +1.0% over the next 30 days. |

### M-0086 Funding-rate windows

**Current tested definition (catalog and team test 3):** long spot for 24 hours after extreme-negative funding. Funding percentile = mid-rank within the prior 180 days; extreme = bottom decile; non-overlapping 24-hour blocks; 2026 holdout. Also RohOnChain (a): funding fade, window L = 90 days tuned on the first 70%. Data: Kraken Futures funding (about 365 days), Hyperliquid funding, Coinbase hourly spot. Result: 119 trades, win 37.8%, return -56.62%, t -3.09. The same-day F7 label was look-ahead and was excluded.

**Variants found.** FW-JAN, FW-MAZA, FW-OFO, FW-KALEB, FW-ALGO, FW-MKT, FW-STM, FW-RUBY, FW-MPF, FW-PP. Same as team in spirit: FW-MKT's bottom decile as-of percentile (the team used a 180-day window; FW-MKT uses 2 years). New axes the team did not run: an absolute threshold (at or below -0.01% per 8 hours, FW-ALGO; below about -0.017%, FW-STM); a rolling-percentile or z-score gate on the 8-hour bar; hold lengths of 8, 24, 72 hours and 7, 30, 90 days (the team holds 24 hours); a 72-hour cooldown between events; episode merging when events are less than a week apart; the settlement-hour trades (long the hour before settlement when funding below 0, flat before funding; FW-JAN), the 15-minutes-around-settlement trade (FW-MAZA) and the three-hours-after-settlement long on Coinbase (FW-OFO); the opposite side (fade extreme-positive funding, top decile); cross-venue funding aggregates.

Distinct variants for this method: 9 (FW-JAN, FW-MAZA, FW-OFO, FW-KALEB, FW-ALGO, FW-MKT, FW-STM, FW-RUBY, FW-MPF; FW-PP is a headline only).

**How the Backtester could test it.** Where data allows (Kraken Futures funding about 365 days; Hyperliquid funding; Coinbase hourly spot) re-run the team rule with hold lengths 8, 24, 72 hours and 7 days, a 72-hour cooldown, an absolute -0.01% per 8 hours threshold, and the top-decile fade side; add the FW-OFO three-hours-after-settlement long on Coinbase hourly bars (full ten years, no funding data needed) as a control for "settlement hours" claims. Not measured: ten-year funding on Kraken (about one year only), so the 2019 to 2021 results in FW-ALGO and FW-STM cannot be re-tested on the team's venues. The published edge is concentrated in 2019 to 2021 and in 2020 to 2022; FW-MKT and FW-STM both report no edge in the recent regime.

---

### Macro-release pool MC-* (how published sources measure or trade CPI, FOMC and NFP)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| MC-KUMO | Range (high of the higher candle over low of the lower candle) of the two hourly candles starting at the release hour (08:00 New York for CPI and NFP, 14:00 for FOMC) divided by the median range of the same two hours on the same weekday in the 8 weeks either side (other release days skipped). 72 FOMC, 106 CPI, 106 jobs reports, November 2017 to October 2026; Binance BTC/USDT and ETH/USDT hourly. Direction: up after 2 hours and after 24 hours. | #20 | MEASURED (page-run, descriptive) | Since 2021: FOMC 2.8x normal range (47 meetings; bigger in 94%, more than double in 70%), up after 2 hours 47%, up after 24 hours 49%; CPI 1.8x (68), up 54% / 56%; jobs 1.5x (68), up 51% / 43%. 2017 to 2020: FOMC 0.9x, CPI 1.0x, jobs 1.1x. "Releases make the price move more, not move one way." |
| MC-CRT | First hour after 177 releases, 2016-07-05 to 2026-11-06, from 1-minute BTCUSD bars; size against the market's 20-day average daily range; first 5 minutes' direction against the full hour. | #21 | MEASURED (vendor simulator page) | First hour as a share of a normal day's range: CPI 59% (51 releases), FOMC 53% (31), NFP 41% (48), PCE 29% (47). First 5 minutes' direction reversed within the hour: CPI 8%, FOMC 26%, NFP 17%, PCE 28%. |
| MC-CMP | Binance BTCUSDT perpetual; the one-hour bar containing the release against the same UTC hour on other weekdays that month (about 20 controls); direction of the bar; whether the first hour's direction held for the next 24 hours. | #22 | MEASURED (page-run, no costs, no rule) | CPI (80): event hour 1.05% average size against 0.46% normal (ratio of averages 2.27; typical event 1.03); hour rose in 47 of 80 (average +0.23%). FOMC (53): 1.10% against 0.42% (2.61; typical 2.27); rose in 28 of 53 (average +0.32%). First hour matched the next 24 hours: CPI 47.50% (ordinary hours 50.30%), FOMC 58.50% (52.90%). |
| MC-PWD | Binance USDT-perp hourly, BTC, ETH and a 10-coin equal-weight basket, 2020-01-01 to 2026-10-22; chronological split 60% discovery, 20% validation, 20% hold-out; 48 tests (39 direction, 9 volatility), Benjamini-Hochberg 10%. | #23 | MEASURED (page-run; split and multiple-testing correction) | "No direction survived." Volatility: event-hour range against a normal hour (geometric mean, BTC, discovery) FOMC 3.0, CPI 1.7, jobs 1.5. The page's own summary: "useful as a wild candle calendar, not a trade." |
| MC-RIZON | Move from the last trade before the release to 15 seconds, 1 minute and 5 minutes after, Binance BTCUSDT 1-second klines; baseline = same New York time on the ten weekdays before each release. 21 CPI releases (2025-01 to 2026-10) and 14 FOMC statements. | #24 | MEASURED (page-run, descriptive; hold-out none) | CPI: median 0.44% in 15 seconds, 0.47% in the first minute (about $380), about ten times a normal minute (10.4x release by release). FOMC: 0.16% in 15 seconds, 0.27% in a minute, about five times normal (5.2x). |
| MC-MREACT | 238 releases 2024 to 2026; first 5 minutes' sign against the 1-hour sign. | #25 | MEASURED (vendor page; method brief) | 5-minute direction reversed by +1 hour in 38% of FOMC decisions (9 of 24), 33% of NFP (12 of 36), 20% of CPI (7 of 35). Absolute 1-hour BTC move: FOMC 1.21% (2024), 0.68% (2025), 0.36% (2026); CPI 1.45%, 0.58%, 0.63%. Median FOMC +1-hour move negative every year (-0.17%, -0.19%, -0.18%). |
| MC-KARAN | 18 FOMC statements, 30-minute move at the release against a normal half hour at the same time of day. | #26 (excerpt) | MEASURED (excerpt only) | Average 30-minute move 0.40%, about 2.5x a normal half hour (as of 2026-11-10). |

### M-0089 FOMC / CPI / NFP fade

**Current tested definition (catalog and team test 2):** Test 2A event multipliers; Test 2B no-entry dummy; Test 2C sign-switch of the first 5-minute FOMC move (the fade). Event windows [t, t+30m], [t, t+60m], [t-60m, t], [t+60m, t+24h]; no-new-entry window t to t+60m. Fade result: 7 trades, win 14.3%, return -4.38%, t -2.21; "fade: no passing path". Pre-registered live events: NFP on December 4 at 08:30 ET, FOMC on December 9 at 14:00 ET, CPI on December 10 at 08:30 ET.

**Variants found.** MC-KUMO, MC-CRT, MC-CMP, MC-PWD, MC-RIZON, MC-MREACT, MC-KARAN. No source runs a costs-in fade of the first move; the closest are the reversal frequencies (MC-CRT, MC-MREACT) and the first-hour-to-24-hour continuation share (MC-CMP). New axes the team did not run: a continuation-versus-reversal share by release type (FOMC 26% to 38% of first moves reverse inside the hour, CPI 8% to 20%, depending on the page); first 15-second and first 1-minute moves as the signal; a range or "wild candle" calendar (size-only filter) in place of direction; first-hour direction carried to +24 hours (FOMC 58.50% matched in MC-CMP, which points to continuation); a year-by-year compression check (MC-MREACT); separate treatment of FOMC (press conference at 14:30 New York) and single-print releases; the PCE and ECB releases as extra event types (MC-CRT, MC-MREACT).

Distinct variants for this method: 6 (MC-KUMO range multiple; MC-CRT first-hour size and reversal rate; MC-CMP hour direction and 24-hour carry; MC-PWD split-and-corrected direction test; MC-RIZON first 15-second to 5-minute moves; MC-MREACT 5-minute-to-1-hour reversal by year).

**How the Backtester could test it.** Use Coinbase 1-minute BTC-USD around each FOMC, CPI and NFP date since 2019 (dates from the official Federal Reserve and Bureau of Labor Statistics calendars): measure (1) the share of first-5-minute moves that reverse by +60 minutes (compare with 38% FOMC, 33% NFP, 20% CPI in MC-MREACT), (2) the fade (trade against the 5-minute move at the 5-minute close, exit +30 and +60 minutes) and the continuation (with the move) at the team's Kraken costs, and (3) a size-only filter for the no-entry window. Each event type has only 24 to 80 events, so the team's n >= 100 line cannot be met per type; pool types or report as insufficient sample. Note that MC-RIZON shows the first minute is where most CPI movement happens, which a 5-minute-bar test starts after. Not measured: any fade result after costs in any source read.

---

### Listing-pump pool UL-* (how published sources measure exchange-listing reactions)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| UL-TICK | Median price move after a 2026 listing notice from the last trade before the notice, by exchange; delisting notices measured the same way. | #27 | MEASURED (descriptive; reference price = last trade before the notice, not tradeable) | Upbit (61 of 83 measured): +8.6% at 1 minute, +9.1% at 5 minutes, +10.9% at 1 hour, +1.6% at 1 day, -4.1% at 7 days. Bithumb (75 of 94): +6.3% / +6.5% / +5.1% / +0.82% / -3.8%. Binance (26 of 56): +5.3% / +5.9% / +2.9% / -0.11% / -13.4%. Coinbase (33 of 71): +1.4% / +1.5% / +1.1% / +1.3% / -1.3%. |
| UL-CLW | Best price traded within 24 hours after the announcement was detected, against the last trade before it, on the coin's most liquid prior market (often a perpetual on another exchange); medians and quartiles; completed 24-hour windows only. Announcements since 2026-04-09. | #28 | MEASURED (descriptive; the page says a peak is not a return) | Upbit spot listings (93): median peak +33.1% (quartiles +15.1% to +66.1%), 87% moved 10% or more, median time to peak 35 minutes. Bithumb (57): +13.5%. One extreme: a token peaked above +10,000% within 24 hours of its June 2026 Upbit listing. |
| UL-NCL | Won-market (KRW) listings of coins already trading elsewhere, counted from the minute of the announcement; separate table for brand-new coins counted from 5 minutes after the first trade. Medians. | #29 | MEASURED (descriptive; no fees) | Existing coins, since Nov 2017 (189): +20.0% at 1 hour, +8.6% at 24 hours, +3.7% at 7 days, -3.2% at 30 days, -25.5% at 90 days. Last two years (106): +27.4% / +8.8% / +2.5% / -9.1% / -24.5% (higher after 30 days: 33%). 2026 (55): +21.7% / +9.4% / +2.4% / -5.7% / -15.4%. New coins, last two years (37 since Sep 2018): -4.5% at 1 hour, -14.8% at 24 hours, -39.7% at 7 days, -62.4% at 30 days, -78.9% at 90 days. |
| UL-GCS | Price on the coin's existing market (Binance or Bybit, spot first) 3 minutes after the announcement was published ("the first price a fast reader could trade"), then 1 hour, 24 hours, 7 days later; brand-new tokens excluded; medians; vs BTC adjustment. 1,861 announcements from five exchanges, August 2022 to December 2026. | #30, #31 | MEASURED (descriptive; no fees, slippage or funding) | Upbit KRW listings (170): -0.3% at 1 hour, -10.1% at 24 hours, -17.8% at 7 days (up after 24 hours 24%; minus BTC at 24 hours -9.1%). From the publication minute (not tradeable): +22.9% at 1 hour, +9.0% at 24 hours, +3.8% at 7 days. From "when we caught it" (20): +2.7% at 1 hour, -2.6% at 24 hours, -13.3% at 7 days; on the "Free" venue 10 minutes later (20): +1.2%, -6.1%, -21.7%. On the coin's own KRW market (median KRW premium +2.7%): -5.0% at 1 hour, -16.8% at 24 hours. |
| UL-ANTE | Event study of 327 listings of 180 cryptocurrencies on 22 exchanges (abnormal returns around the listing day). | #32 | MEASURED (published working paper, summarised by the author; paper PDF not read) | Day of listing average abnormal return +5.7% (highly significant); window -3 to +3 days +9.2%; positive abnormal returns already in days -3 to -2 (read by the author as informed trading); only five exchanges positive over the 7-day window, six negative. |
| UL-EUR | 390 cross-listing events on 11 centralized exchanges, January 2020 to December 2021; only assets tradable elsewhere for at least 30 days. | #85 (excerpt) | MEASURED (thesis; excerpt only) | Not read. |

### M-0090 Upbit / Bithumb listings

**Current tested definition (catalog and team notes):** first-day pop on Upbit and Bithumb listings; the pop decayed after mid-June 2026; the Overseers rejected it as not hand-executable (Korean-won rails, latency of minutes).

**Variants found.** UL-TICK, UL-CLW, UL-NCL, UL-GCS, UL-ANTE, UL-EUR. Same as team: UL-TICK, UL-CLW and UL-NCL describe the same first-day pop on the same exchanges, from a price the team could not trade. New axes the team did not run: the reference price and entry delay (last trade before the notice, publication minute, 3 minutes after, 10 minutes after, from the coin's own KRW market) which turn the same event from +22.9% at 1 hour into -0.3% at 1 hour in UL-GCS; existing coins versus brand-new coins (opposite signs at 7 days: +2.5% against -39.7%, UL-NCL); a fade at the 24-hour to 7-day horizon (UL-GCS -10.1% at 24 hours, -17.8% at 7 days from the 3-minute price); a market-adjusted figure (minus BTC); the pre-announcement run-up (UL-ANTE days -3 to -2); a delisting-notice side (UL-TICK, UL-CLW).

Distinct variants for this method: 5 (entry-delay ladder UL-GCS; existing-versus-new coins UL-NCL; peak-within-24-hours UL-CLW; pre-listing run-up UL-ANTE; delisting side UL-TICK).

**How the Backtester could test it.** A forward-looking test only: log Upbit and Bithumb announcements with a timestamp and record Coinbase or Kraken prices of the same coin where it trades (not available for many listings) at announcement, +3 minutes, +10 minutes, +1 hour, +24 hours and +7 days, with the team's Kraken costs; compare the +3-minute entry (the UL-GCS definition) with the team's earlier first-day pop. Not measured: any hand-executable entry from a US account (the +3-minute and +10-minute prices in UL-GCS use Binance, Bybit and a venue called "Free"). A ten-year history is not available (the sources cover 2017 or 2022 onward and need exchange announcement feeds).

---
## Volatility breakout and Batch 07 on-chain and flow rules (M-0092 to M-0097)

### Quiet-then-breakout pool QV-* (how published sources define "quiet" and trade the break; extends the squeeze pool in block 3)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| QV-JAN | BTCUSDT Binance spot, 4-hour candles. Buy when the close crosses above the upper Bollinger band (20, 2) and the bands were inside the Keltner channel (1.25) at least once in the last 5 candles; 50% of free capital; exit when the close crosses below the middle band or at a -6% loss; 0.1% fee plus 0.01% slippage each way. Dry runs 2020-01-01 to 2026-11-01 (holding BTC made about +980%). | #33 | MEASURED (author-run, costs in, no hold-out) | Mild squeeze (Keltner 1.5), 4-hour: 182 trades, about +58%, max drawdown about 16%. Tight (1.25): 103 trades, about +20%, about 15%. Very tight (1.0): 44 trades, about +15%, about 12%. Tight, daily candles: 16 trades, about +58%. Tight, 4-hour, with a trend filter: 67 trades, about +24%, about 9%. Tight, 4-hour, short mirror on futures: 113 trades, about -16%, about 21%. "A tighter squeeze meant fewer trades and not better ones." |
| QV-PERP | Squeeze on when Bollinger (20, 2) band width is in the lowest 20% of the last 120 bars; long on a close above the upper band, short on a close below the lower band; exit on a close back through the middle band or a 2 ATR stop; 0.05% fee a side, 1x, fills at the candle close, no slippage; BTC, ETH, SOL, Binance, 2025-11-16 to 2026-11-16. | #34 | MEASURED (one year, costs in; referral links disclosed) | 1-hour lost on all three coins (SOL -40.9%); 4-hour made money on all three (SOL +21.9%). 4-hour win rates 25.0% to 32.1%, profit factor 1.12 to 1.36; 1-hour profit factor 0.69 to 0.90, fees 16.2% to 17.0% of capital. Drawdowns -26.0% to -42.5%. All three coins fell 31.9% to 49.9% in the window; every run beat holding. |
| QV-YOUP | Bollinger squeeze pattern on BTC, ETH, SOL, BNB, daily and 4-hour, Binance, January 2018 to June 2026 (445 occurrences). Entry at the next candle's open after the pattern; confirm only if the next candle closes in the expected direction; exit within 8 candles or at a stop at the pattern extreme; success = price reaches a 2.2:1 reward target. Filter tested: volume at least 1.5x the 20-period average on the confirmation candle. | #35 | MEASURED (site-run, no costs stated) | Headline "61.7% success rate"; the volume filter "improves the win rate by roughly 9%". No fee, net return or trade-level drawdown read. |
| QV-TV | "Armed" state: price range measured over three windows per trend frame and compared with its own roughly 14-day history; a frame arms only after the score has stayed low for a long time and is no longer dropping. Long or short when price breaks the 55-period channel while armed; exit = 2N initial stop, then a trail at the opposite 25-period channel. BTC 4-hour. | #36 | CLAIM (one chart; "made a big difference in my testing", no numbers) | The chart (October 2024 to January 2025) shows two long entries around 63,000 to 66,000 in mid-October; no result table. |
| QV-CC | Closed 4-hour candle; the previous candle's 14-candle ATR as a percent of price ranked below the 30th percentile of a trailing window (text cut off in the excerpt); long and short; tested on BloFin history. | #37 (excerpt) | CLAIM (vendor; "held up in testing"; no numbers read) | Not read. |
| QV-CC-BB | Closed 4-hour candle when the Bollinger (20, 2) width hit its lowest of the last 180 candles at some point in the last 6 candles (rest of the rule cut off in the excerpt); settings picked on 2023-10 to 2025-07, then tested once on 2025-08 to 2026-10. | #87 (excerpt) | CLAIM (vendor; excerpt only) | Not read. |
| QV-STM | About 7-day against about 30-day realized volatility from 4-hour log returns and their ratio; exits on ratio at or above 1.0, a trend break (close below SMA), an ATR trailing stop, or about 10 days maximum hold. | #38 (excerpt) | CLAIM (excerpt only) | Not read. |

### M-0092 Quiet-vol 4h breakout

**Current tested definition (catalog and team RohOnChain (c)):** quiet = standard deviation of the last 20 4-hour log returns, ranked (mid-rank) within the previous 2,190 bars (at least 500 prior values), rank at or below 10%. Breakout at the close of bar t: close above the highest high of the previous L bars (long) or below the lowest low (short). Entry at the open of t+1; exit after 12 bars or at the open after an opposite raw breakout; one position at a time. L in {10, 20, 40} chosen on the first 70% by net t (BTC L = 20, ETH L = 10). Coinbase hourly bars; hold-out burned; label "insufficient sample".

**Variants found.** QV-JAN, QV-PERP, QV-YOUP, QV-TV, QV-CC, QV-CC-BB, QV-STM. No source uses the team's quiet measure (rank of the standard deviation of 20 returns). Same as team in spirit: QV-PERP's "band width in the lowest 20% of 120 bars" and QV-CC's ATR percentile rank and QV-CC-BB's lowest-of-180-candles width are percentile or extreme-rank gates (10% in the team rule; 20%, 30% and a 180-candle minimum there). New axes the team did not run: band width inside a Keltner channel (squeeze) with a memory of 5 bars; the rank window (120 bars, about 20 days of 4-hour bars) against the team's 2,190; rank thresholds of 20% and 30%; entry on a Bollinger-band break rather than a channel break (Donchian 55-bar channel with a trail at the opposite 25-bar channel in QV-TV); a volume-confirmation filter (1.5x the 20-period average); a trend gate; exits on a middle-band cross, a -6% stop, a 2 ATR stop or a trailing channel (the team exits on bars or an opposite break); 50% of capital sizing; confirm-on-next-candle entry; a volatility-ratio gate (7-day against 30-day).

Distinct variants for this method: 7 (QV-JAN, QV-PERP, QV-YOUP, QV-TV, QV-CC, QV-CC-BB, QV-STM).

**How the Backtester could test it.** Add to the team's 4-hour engine: (1) the width-percentile gate at 20% and 30% over 120 bars in place of the std-rank gate, same breakout and exit; (2) the Bollinger-inside-Keltner squeeze with a 5-bar memory and a close above the upper band; (3) exits on the middle band, a 2 ATR stop and a trailing 25-bar channel; (4) a volume filter at 1.5x the 20-bar average; (5) the shorts-mirror result as a separate arm (QV-JAN's mirror lost while the long made money). Note the published one-year results (QV-PERP) fall in a year when all three coins fell 31.9% to 49.9%, and QV-JAN's holding return was about +980% over its window, so both are regime-dependent.

---

### Stablecoin-supply pool SS-* (how published sources turn stablecoin supply into a signal)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| SS-RAYS | Flow of total dollar-stablecoin supply (DefiLlama) above the 90th percentile of the previous 365 days (current day excluded) then buy BTC the next day and hold 7 days (a new signal extends the hold); a day with a flow beyond plus or minus 3% is treated as a coverage change, neither a signal nor part of the threshold window; flow of day D used only for a trade on D+1; 0.25% a side; long Bitcoin or cash. | #39 | MEASURED (author-run, costs in, no untouched hold-out; now on an exchange demo account) | Since 2021, signal days were followed by 1.6 to 2.3 percentage points more Bitcoin return over 7 days than other days in three data versions (t 1.9 to 2.5). Before 2021 the effect was an artifact of coverage jumps (56 days beyond plus or minus 3%): the 2018 to 2020 strategy fell from +40.2% a year to +0.9% after cleaning. The plain 7-day rule: +27.7% a year (Sharpe 0.83) against +43.5% (Sharpe 0.90) for holding from May 2019, drawdown -62% against -77%. Regression of the 7-day return on the signal: +2.8% (t 2.3) in 2022 to 2023, +1.7% (t 2.1) in 2024 to 2026. |
| SS-F1D | Long BTC when the 7-day growth of USDT plus USDC supply is above its 1-year median; BTCUSDT, fees included; out-of-sample 2022-01-01 to 2026-10-13. | #41 | MEASURED (site-run, costs in) | Sharpe 0.68 against 0.50 for holding; CAGR +17.4% against +13.1%; max drawdown -41.4% against -66.9%; in the market 45%; p-value 0.102; verdict "Weak ... Counts as win: no". |
| SS-ALGO | 90-day change in total supply against forward returns at 30, 90, 180 days; Stablecoin Supply Ratio (Bitcoin market cap over stablecoin supply) oscillator in five buckets against forward 90-day return; stablecoin share of the crypto market. DefiLlama and Binance daily, 2020-01-01 to 2026-11-27. | #40 | MEASURED (page-run, descriptive, no costs) | Supply growth of 15% or more in 90 days (four stretches since 2022) was followed by lower Bitcoin three months later each time. SSR quintiles: cheapest bucket +12.7%, fifth bucket +6.7%, best bucket the fourth at +15.5% (not monotonic). Share of 16% or more (107 days): median +55% over six months. "Supply followed the price more than it led it." |
| SS-BTCS | Level, flow (growth rates) and valuation (SSR) tests of DefiLlama supply against Bitcoin. | #42 | MEASURED (page-run, descriptive) | Level correlation 0.84 (0.88 in logs), called a shared-trend artifact; weekly supply growth against the same week's Bitcoin return -0.14; strongest lead reading about 0.12 near five weeks (about 1.5% of the variance after an August 2026 correction); the valuation version is non-monotonic. |
| SS-ESPR | Change in total stablecoin market cap over 7 days against the BTC forward 1-day return; walk-forward 12 months train and 3 months test, 1-day embargo; top-quintile expansion days against baseline. | #43 | MEASURED (agent-run experiment index) | IC +0.0376, spread +25 bps; label "WEAK" (the experiment's own hope was IC at least 0.05 and at least 40 bps). |
| SS-PP | Stablecoin supply study. | #5 (headline) | MEASURED (headline only) | After a surge, Bitcoin did +17.6% over the next 90 days. |

### M-0093 Stablecoin supply growth

**Current tested definition (catalog and Batch 07 draft item 1):** S_t = 7-day percent change in total circulating stablecoin supply at 00:00 UTC. Long BTC at the next 00:00 UTC if S_t is in the top tercile of its trailing 365 days; exit when S_t falls below the trailing median or after 14 days. Variants USDT-only, USDC-only, ETH, SOL. Primary tested USDC_BTC. Frozen version = BTC-only total-supply filter with extra lag and a stop. DefiLlama data. Result (draft spec): holdout n = 28, net -123.33 bps at 70 bps. Team-cited sources: drpress AJMSS VAR paper, Saggu 2025 (arXiv 2501.05232), Block Research Lab 2020, Kaiko redemptions, preprints.org 202605.0497.

**Variants found.** SS-RAYS, SS-F1D, SS-ALGO, SS-BTCS, SS-ESPR, SS-PP. Same as team in spirit: SS-F1D (7-day growth against a trailing median; the team uses a tercile of 365 days and a median exit). New axes the team did not run: a 90th-percentile trigger over 365 days (SS-RAYS); a fixed 7-day hold with the hold extended by a new signal; a plus or minus 3% data-jump guard; USDT plus USDC only (SS-F1D) against total; 0.25% a side; a 90-day supply change against forward 30, 90, 180 days (SS-ALGO); the Stablecoin Supply Ratio oscillator (valuation form); stablecoin market share; walk-forward 12-month train and 3-month test with a 1-day embargo (SS-ESPR); the 1-day forward horizon.

Distinct variants for this method: 5 (SS-RAYS, SS-F1D, SS-ALGO, SS-BTCS, SS-ESPR).

**How the Backtester could test it.** DefiLlama daily supply is free; run the SS-RAYS rule (90th percentile of 365 days excluding today, buy next day, hold 7 days with extension, plus or minus 3% jump guard) and the SS-F1D rule (7-day growth above its 1-year median) on Coinbase BTC-USD daily from 2020, with the team's Kraken costs; add the SSR oscillator quintiles as a descriptive table. Note SS-RAYS's own warning: before 2021 the aggregator's total jumped when stablecoins were added to its coverage, so any pre-2021 signal needs the jump guard. Not measured: results on Coinbase prices; 2018 to 2019 supply data is incomplete (SS-ALGO starts 2020).

---

### Coinbase-premium pool CP-* (how published sources define and test the US-versus-offshore gap)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| CP-JOEY | premium = Coinbase / Binance - 1; z-score over 30 days; in-sample before 2025-01-01, out-of-sample from then; position in the close-to-close forward day; cost 15 bps per flip; 30-day block placebo x 2,000. Legs z above +0.5 (primary), above 0, above +1.0, and the reverse (z below -0.5). BTC and ETH, 2020-01-01 to 2026-08-31. | #46 | MEASURED (lab run, costs in, in-sample and out-of-sample split, placebo) | BTC z above +0.5: exposure 31%, in-sample net Sharpe 1.04, out-of-sample net Sharpe -0.08 against 0.58 for holding, drawdown -54%, out-of-sample IC +0.073, 549 flips; z above 0: 0.90 then -0.04; z above +1.0: 0.83 then -0.31; reverse (z below -0.5): -0.71 then -1.66. Block placebo p = 0.202. Quintile mean next-day return: Q1 -0.187%, Q4 +0.345%, Q5 +0.329%. ETH z above +0.5: 0.90 then -0.48. |
| CP-TW | Hourly closes Coinbase BTC-USD against Binance BTCUSDT, 2017-08-17 to 2026-09-17; day = mean of 24 hourly readings; also a Tether-adjusted premium; five bands by the day's premium against the median of the previous 90 days, with the 30 days before and after. | #47 | MEASURED (page-run, descriptive, no costs) | In 2017 the median day was +57 bp; in 2026 the middle 90% of days run from -16 bp to +3 bp. After the top band the next 30 days averaged +3.8% (up 54% of the time), after the bottom band +0.3% (47%); the 30 days before climb in order across bands, the 30 days after do not. Top decile beat the bottom decile over the next month in 5 of 7 years, sign flipped 4 times between consecutive years. Tether-adjusted premium since 2021-08-02: top decile +1.4%, bottom decile +1.9%. The bottom band (15 bp or more below the 90-day median) was followed by -2.1% in the whole record, 141 of 318 days from 2018. |
| CP-CQ | Coinbase Premium Index = percent gap between Bitcoin on Coinbase and on Binance. | #44 (excerpt, unread) | CLAIM (search excerpt only) | Positive on 60.7% of days since 2020; the sign alone has not predicted returns; the readings that carried an edge were rarer (two-sigma spikes, flips; text cut off). |
| CP-CMQ | Premium turning from negative to positive, plus BTC above its 20-day EMA, a fresh stochastic (14 and 3) cross, and a stop of -2.4% with take-profit +4.8%; exits on a daily close below support, RSI(14) above 70, or 60 daily bars; position capped at 25% of equity. | #45 | MEASURED (platform-run; seven trades) | 60-month backtest: 7 trades, win rate 71.4%, total return 4.6%, max drawdown 1.5%; last 24 months 3 trades, won 2, return 1.2%. The report itself says the entry was not live (BTC RSI 80.1 above its own exit line). |
| CP-PP | Coinbase-premium study since 2017. | #5 (headline) | MEASURED (headline only) | After the year's highest premiums Bitcoin did +5.8% over 30 days; after the deepest discount -2.6%. |

### M-0094 Coinbase premium

**Current tested definition (catalog and Batch 07 draft item 2):** P_t = Coinbase BTC-USD / Binance BTC-USDT - 1 at 00:00 UTC, 14-day mean. Variant A: long when P_t > 0 and BTC above its 200-day mean. Variant B (contrarian): P_t below -2 trailing sigma and BTC below its 200-day mean. Tested with OKX global BTC-USDT (not an allowed venue), so CONTEXT ONLY. Primary A_W7: holdout n = 17, net +150.91 bps at 70 bps (context only, not a pass). CryptoQuant's explainer figures cited by the team: negative on 286 of 326 days in 2026.

**Variants found.** CP-JOEY, CP-TW, CP-CQ (excerpt), CP-CMQ, CP-PP. Same as team in spirit: CP-JOEY "z above 0" is the sign rule (team: mean above 0 with a 200-day gate). New axes the team did not run: a 30-day z-score threshold at +0.5, 0 and +1.0; the reverse leg (z below -0.5) as a separate arm; 15 bps per flip cost; a 30-day block placebo; a banded premium against the median of the previous 90 days with the 30 days before and after (descriptive); a Tether-adjusted premium (Binance price divided by Tether's dollar price); a two-sigma spike and a sign-flip trigger (CP-CQ, rule text not read); the premium flip combined with price and stochastic gates (CP-CMQ).

Distinct variants for this method: 4 (CP-JOEY, CP-TW, CP-CMQ, CP-CQ).

**How the Backtester could test it.** The premium needs a Binance or other offshore price, which the team excludes; Coinbase BTC-USD against Kraken BTC-USD or BTC-USDT is the allowed pair and may be the better-defined "US against world" gap (Kraken USDT quotes are not measured here). Run the CP-JOEY grid (z(30) at +0.5, 0, +1.0 and reverse) with 15 bps per flip and a 30-day block placebo; add the Tether adjustment using Coinbase's USDT-USD market (from 2021-05-04 per CP-TW). Note CP-TW's finding that after the Tether adjustment the typical premium is about 3 bp and the forward edge changes sign by year.

---

### Cross-sectional momentum pool XM-* (how published sources rank coins and hold them)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| XM-BTOAST | Rank coins by the past three weeks' return; buy the top fifth, short the bottom fifth; re-rank weekly; equal weight; the Liu, Tsyvinski and Wu (Journal of Finance 2022) design. | #48 | MEASURED (site-run; page text short) | "Equal-weight run made 0.3% a year at +0.26% a trade but failed our full tradeability audit." |
| XM-TGM | Binance futures, 892 coins including later-removed ones, January 2021 to September 2026, weekly; each Monday the 20 or 50 most traded coins over the last 30 days (listed at least 60 days); rank by the last 1, 2, 4 or 8 weeks; buy the top fifth and short the bottom fifth, half the money each side, equal weights, held a week; also the reverse (buy losers); costs = 0.055% market-order fee plus funding; setting chosen on 2021-01 to 2025-09 only, judged once on 2025-10 to 2026-09; 1,000 random books; must beat the best of 16 random books in 95% of draws. | #49 | MEASURED (author-run, costs and funding, pre-set hold-out, random-book control) | Chosen setting (top 20, ranked by 4 weeks): Sharpe +0.76 in the first years, beat the best of 16 random books in only 67% of draws (95% needed): fails. Last year +2.8% a week on average, beating 96% of random books. All 8 momentum settings made money in both periods; every reverse setting lost. About half of the last year's profit was funding received from squeezed small coins (1.45% of the book a week against 0.30% earlier). Label "Not proven, a lead". |
| XM-ALIG | Weekly score built from 28 technical indicators (RSI, stochastics, moving averages, volume oscillator, Bollinger) combined by shrinkage regression; value-weighted top fifth long, bottom fifth short, held one week; CoinMarketCap weekly data April 2015 to May 2022 (423 weeks). Review of a paper by Fieberg, Liedtke, Poddig, Walker and Zaremba. | #50 | MEASURED (review of a published paper; the review questions overfitting) | Published hedge 3.87% a week, t 5.19, Sharpe 1.94; rebuilt under 55,296 research designs the published Sharpe sits at the upper end; about two-thirds of the weights are replaced every week. Value-weighted quintile average weekly returns: 0.12 (t 0.16), 0.93, 1.12, 2.72, 3.98 (t 4.80). |
| XM-STP | Paper-spec: 10 majors (BTC, ETH, SOL, XRP, DOGE, BNB, ADA, AVAX, LINK, LTC); every 7 days rank by the previous week's close-to-close return; long the top 3, short the bottom 3, equal weight. 5.8 years of data. | #51 (excerpt) | MEASURED (excerpt only; title states the result) | Title: "lost money every year since 2024". Numbers not read. |
| XM-KARA | Weekly cross-section on Binance; replication of the momentum paper; gross spread of the first-week return sort. | #52 (unread; search excerpt) | MEASURED (excerpt only) | Excerpt: over 338 independent weeks the gross spread averaged +0.573% a week, 52.7% of weeks positive, one of three significance tests formally significant, a bootstrap interval and a sign-flip test not; a taker fee of 0.05% applied (text cut off). The same figure the team cites from the Arefev paper. |

### M-0095 Cross-sectional momentum (Batch 07, long only)

**Current tested definition (catalog and Batch 07 draft item 3):** every Sunday 00:00 UTC rank the top 20 Coinbase USD pairs (listed at least 365 days, by 30-day volume) by the prior J-week return; hold the top quintile equal-weight long-only for K = J weeks. Co-primaries J1K1 and J2K2. Benchmark: equal-weight 20. Result: both co-primaries failed (J1K1 holdout n = 314, +8.52 bps a week at 70 bps; J2K2 n = 332, -50.24 bps a week). Team-cited papers: Arefev SSRN 7404139 (2026-09-10; gross J1K1 spread +0.573% a week against a cost of 0.40 pp), the ACFR/AUT paper, arXiv 2606.00060.

**Variants found.** XM-BTOAST, XM-TGM, XM-ALIG, XM-STP, XM-KARA. Same as team in spirit: XM-TGM's top-20 universe (but ranked by Binance futures volume) and weekly hold. New axes the team did not run: the long-short book (short the bottom fifth); a three-week or four-week or eight-week ranking window (the team tested 1 and 2 weeks); a top-50 universe; a survivorship-free universe including delisted coins; funding as a cost and a source of profit (XM-TGM: about half of the last year's profit); a pre-set selection window and a one-time hold-out; a random-book control (1,000 random books, best-of-16 bar); value weighting; a 28-indicator trend score (XM-ALIG); top 3 and bottom 3 of 10 majors (XM-STP); the reverse (buy losers).

Distinct variants for this method: 5 (XM-BTOAST, XM-TGM, XM-ALIG, XM-STP, XM-KARA).

**How the Backtester could test it.** On Coinbase USD pairs (the team's listing rule) add: ranking windows of 1, 2, 3, 4 and 8 weeks; the top-50 universe; value-weighted against equal-weighted; the reverse book (buy losers); a random-book control (1,000 random books of the same size, best-of-all-settings bar). A short leg is not available on Coinbase spot (the sources use futures); label any long-short result as futures-only context. Note XM-TGM's caution that the last year's profit was largely funding paid by squeezed shorts in small coins, which a long-only spot book does not receive.

---

### Fear and Greed pool FG-* (how published sources define "extreme fear" and buy it)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| FG-CQ | Every daily reading of 10 or lower (alternative.me, stamped 00:00 UTC) from 2018-02-06 to 2026-06-10 against Binance BTCUSDT daily closes; base = the close of the day before the stamp; readings grouped into episodes (a new episode starts with the first reading of 10 or lower after a gap of 30 days). Also a stored price rule: buy at the close of any day that ends 5% or more below the previous close, sell five days after entry, 2021-08-01 to 2026-11-01, $10,000, full balance per trade, 0.1% fee. | #53 | MEASURED (author-run, fees in for the price rule) | 69 readings: higher after 30 days in 49 of 69, median +3.89%. Grouped into 11 episodes: median 30-day change +0.43%. Base day moved by one close: only 3 of 11 episodes higher, median -2.43%. Price rule, as printed: "52 trades, -22.3% and $10,000 to $7,771" (max drawdown 43.17%, -22.29%). |
| FG-NAK | Buy at the 00:00 UTC open on the day the index printed 10 or below, sell at the 00:00 UTC open N days later, no fees; 71 days since February 2018; also a rolling one-trade-at-a-time pot; also the same test at 90 or above (extreme greed); a random-day comparison; a $100-a-day comparison. | #54 | MEASURED (author-run, no fees) | Average return after 3 / 7 / 30 days +1.7% / +3.2% / +5.1%, against +0.8% for a random day over 7 days; 42 of 69 7-day trades in profit (7-day median +1.5% against +0.4%); worst 3-day trade -16.0%. One pot, one trade at a time: +299% over 28 trades with 196 days in Bitcoin. Greed at 90 or above (72 days, 65 of them in 2020 to 2021): +30.5% after 30 days. As printed: "Say you put $100 into bitcoin on each of the 71 days and held. That is $7,100 in. It is worth about $25,408 now, a gain of +258%." Comparisons printed: buying the same small amount every day since February 2018 +295%; one buy on the first day at 10 or below, held, +835%; 43 of 71 fear buys in profit at the time. Widening the rule loses the edge. |
| FG-SWAP | alternative.me daily, February 2018 to October 2026 (3,189 days); Extreme Fear = 25 or below; an episode starts on the first day in the zone after at least 14 days outside it (27 Extreme Fear episodes); buy at that day's close and measure 7, 30, 90, 180 days later; 10,000 random-day draws; control "same drop without the fear" = a random day outside the zone with a 30-day price change within plus or minus 5 percentage points. | #55 | MEASURED (page-run, no costs) | Median after an Extreme Fear episode: -2.1% (7 days), +0.3% (30), -9.1% (90), -3.9% (180), against all days +0.4%, +1.6%, +3.5%, +13.6%. Days with the same 30-day drop but no Extreme Fear did at least as well at every horizon. Every 95% interval crosses zero; removing 2018 makes the 180-day median +22.1% and the two groups roughly level. Extreme Greed: too few episodes, sign flips with the episode definition. |
| FG-CQ2 | Forward 30-day BTC returns across Fear and Greed buckets, 2018 to 2026, split into three market periods. | #57 (excerpt) | CLAIM (excerpt only) | Not read beyond the opening sentence (strong median forward returns in 2018 to 2021; later periods not read). |
| FG-MPF | Fear and Greed study (title: does extreme fear really mean buy). | #56 (unread) | not used | Not read. |
| FG-PP | Fear and Greed buy study. | #5 (headline) | MEASURED (headline only) | Extreme fear: Bitcoin +4.3% over the next 30 days, against +3.6% on the other days. |

### M-0096 Fear & Greed extreme fear

**Current tested definition (catalog and Batch 07 draft item 4):** F_t = daily index. On the first day F_t is at or below 24 after at least 7 days above 24, buy at the next 00:00 UTC and sell 30 days later (variants 7 and 90 days). Control: 10,000 random-date entries. Primary SOL_H7: holdout n = 5, net -800.89 bps at 70 bps. Data: alternative.me. Team-cited sources: Code Meets Capital, Kraken Learn, SSRN 4407405, a Reddit DCA post, arXiv 2602.07018.

**Variants found.** FG-CQ, FG-NAK, FG-SWAP, FG-CQ2, FG-PP (FG-MPF unread). Same as team in spirit: FG-SWAP's first-day-in-zone episode rule (zone 25 or below, 14 days outside; the team uses 24 or below and 7 days) and its 7, 30, 90 days (plus 180) and random-day control. New axes the team did not run: a threshold of 10 or below instead of 24; an episode gap of 30 days (FG-CQ) or 14 days (FG-SWAP) instead of 7; entry at the same day's close (FG-SWAP), at the 00:00 UTC open of the print day (FG-NAK) or at the close of the day before (FG-CQ); a one-close entry delay (FG-CQ: 3 of 11 episodes higher against 49 of 69 readings); holds of 3 and 180 days; a same-30-day-drop control (price drop without the fear); the extreme-greed side (90 or above); a price-only substitute (buy a 5% down day, hold 5 days).

Distinct variants for this method: 5 (FG-CQ, FG-NAK, FG-SWAP, FG-CQ2, FG-PP).

**How the Backtester could test it.** On Coinbase prices with alternative.me data, test thresholds 10, 24, 25 with episode gaps of 7, 14 and 30 days; entry at the close of the day before, at the 00:00 UTC open (team) and one close later; holds 3, 7, 30, 90, 180 days; the same-30-day-drop control; the 10,000 random-date control. Note FG-SWAP and FG-CQ both report that the answer depends on how episodes are counted and which close is the base, and all sources count fewer than 30 independent episodes since 2018.

---

### Short-horizon reversal pool RV-* (how published sources trade or measure 15-minute reversal and taker flow)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| RV-KW | Predict the next 15-minute bar's sign with a decaying kernel over the previous twelve bar returns (each soft-clipped by tanh(150 r)), one amplitude, negative = reversal; 183 highest-volume Binance USDT spot pairs plus 187 US stocks and ETFs, 15-minute bars 2025-01-01 to 2026-02-11; walk-forward windows of 5,760 training and 960 test candles. Conditioning tested: whether the bar's move matched its taker-imbalance sign (Binance klines taker-buy volume); depth consumption from order-book snapshots. | #63 (abstract), #64 (review) | MEASURED (published paper, via an automated review; PDF not read; gross, costs not applied to a rule) | Crypto class-mean AUC 0.531 out-of-sample (0.5267 trading against the previous candle only; 0.5305 with the twelve-lag kernel); unthresholded BTC call right 52.3% of the time. After bars whose move matched taker imbalance, pooled BTC, ETH, SOL, XRP AUC 0.540; after bars where they disagreed 0.519. Horizon: 0.536 at 15 minutes, 0.521 at 1 hour, 0.496 at 4 hours. Depth consumption added no conditioning power. Gross returns peak near 1.3 bp per trade against a 5 bp round-trip cost; at a 0.02 confidence cut the median pair earns 0.46 bp a trade (0.15 bp at 5-minute bars); taker costs 10 to 20 bp. Mean pairwise crypto correlation 0.40, so about 2.5 effective independent observations. |
| RV-MICRO | Signed aggressor flow against short-horizon BTCUSDT returns on 1-second VWAP bars from Binance aggTrades; pre-registered, single-use test (dev day, one test day touched once, one held-back day). | #65 (excerpt) | MEASURED (repo; excerpt only) | IC +0.259 on held-out data with a "~268x gap to covering taker fees" (as the repo title says). |
| RV-STM-FLOW | Taker-flow strategy on Binance USD-M BTC; the intended trade-tick signal was degraded to Binance's 5-minute taker long/short volume ratio because the catalog held only one day of BTC trade ticks. | #86 (excerpt) | CLAIM (platform entry; excerpt only; result not read) | Not read. |
| RV-STM-LIQ | 15-minute BTC liquidation-cascade reversal, long-short, Binance USD-M. | #76 (excerpt) | MEASURED (platform run; excerpt only) | 206 trades, win rate 46.1%, total return -2.66%, max drawdown 2.74%; only 135 days of liquidation data. |
| RV-WHALIO | 113 tests of buy ratio, volume delta, net flow and large-trade signals on 20 large coins, 160,000 hours; costs applied. | #83 | MEASURED (data vendor's own test) | "No signal beat trading costs in a way that held up" on direction; calm-or-busy level predicts how far a coin moves, not which way. |

### M-0097 15-minute reversal after taker flow

**Current tested definition (catalog and Batch 07 draft item 6):** on BTC, ETH, SOL 15-minute bars, after a bar with return below 0 and taker-buy share below the trailing median, go long at the next open and exit at the next bar close. Variant: maker-only limit. Paper: Kitron and Wengrowicz, arXiv 2608.21888 (gross edge peaks near 1.3 bp against a 5 bp round trip; 183 Binance pairs). Tested with Kraken trades. Primary U_SOL: holdout n = 13,724, net -69.84 bps at 70 bps. All arms net at or below zero.

**Variants found.** RV-KW, RV-MICRO, RV-STM-FLOW, RV-STM-LIQ, RV-WHALIO. Same as team in spirit: RV-KW's "after bars whose move matched the taker imbalance" conditioning is the same family as the team's "negative bar with sell-heavy flow". New axes the team did not run: a twelve-lag kernel in place of the one-bar rule; a confidence-threshold cut (0.02 and others) on the sign forecast; horizons 15 minutes, 1 hour, 4 hours (the edge shrinks with horizon); a 183-pair universe; a depth-consumption filter from order-book snapshots (no gain found); signed aggressor flow on 1-second bars; a 5 bp round-trip cost as the break-even line; a liquidation-cascade condition at 15 minutes.

Distinct variants for this method: 5 (RV-KW, RV-MICRO, RV-STM-FLOW, RV-STM-LIQ, RV-WHALIO).

**How the Backtester could test it.** Keep the team's Kraken trade-tick set; add the one-bar reversal gated by "bar move matches taker imbalance" (both signs), horizons 15 minutes, 1 hour and 4 hours, and a confidence-cut series; report gross and net at the team's Kraken costs and at a 5 bp round trip as the paper's break-even line. Note RV-KW's own limits: gross only, 183 correlated pairs, and a maker-only fill assumption would need the team's fill-rate measure (not measured here).

---
### MSTR purchase-announcement pool MS-* (how published sources measure the reaction to Strategy's purchase filings)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| MS-REG | Bitcoin's return on the days Strategy's 107 disclosed purchases were announced (August 2020 to July 2026) against an average day; size of the buy against the day's move. | #58 | MEASURED (page-run, descriptive, no costs) | Announcement days +0.31% against +0.12% for an average day (t = 0.63, p = 0.53). Buy size against the move: slope -0.29% per 10x, p = 0.48, R-squared 0.005, interval [-1.09, 0.51]. The page's summary line prints "The largest buy ever - $5.4B - landed on a -5% day"; the body text says "five and a half billion dollars, November 2024". |
| MS-BITW | Event study of 100 announcements, August 2020 to March 2026 (Bloomberg data): Bitcoin's price path indexed around each announcement, minute and hour offsets from t-120 to t+120 minutes; split by tranche size (top 10% and bottom 10% by BTC volume). Also a test of treasury-balance growth against forward returns. | #59 | MEASURED (asset-manager research; chart values read as printed in text) | Average path peaks at 100.28 two hours before, 99.97 at t+30 and 99.96 at t+60 before partly recovering (median path the same). Top 10% of tranches: 100.14 at t-30, 99.82 at t+30, 99.14 at t+120. Bottom 10%: flat before, 100.51 at t+120. After a stricter test of treasury balances only Strategy's balance at the 1-week horizon stayed significant. Reading: "not a reliable short-term bullish catalyst". |
| MS-K33 | Reaction to a Monday announcement of 6,455 BTC. | #60 (excerpt) | MEASURED (one event; excerpt only) | "BTC quickly fell 2.2%" after the announcement; the page says announcements tend to be followed by short-term negative price action ("prices go up, then down"). |
| MS-CD | Research summary of MicroStrategy purchase announcements and short-term price. | #61 (excerpt) | CLAIM (news summary; excerpt only) | Headline: purchases "tend to be short-term negative for prices". Numbers not read. |
| MS-JCAF | Investor reactions to corporate crypto-asset disclosures in event windows. | #62 (excerpt) | MEASURED (academic abstract; excerpt only) | Reactions negative and insignificant in the 3-day window (the rest of the abstract not read). |

### M-0098 MSTR Monday purchase filing

**Current tested definition (catalog and Batch 07 draft item 9):** Mondays with an SEC 8-K from Strategy (MSTR) reporting BTC purchases. BTC return from Monday 09:00 ET to Tuesday 09:00 ET against non-announcement Mondays (windows 1 hour, 24 hours, 72 hours). Primary event_24h: holdout n = 68 events, net -83.16 bps at 70 bps; the calendar split gave 23 fit and 68 holdout events.

**Variants found.** MS-REG, MS-BITW, MS-K33, MS-CD, MS-JCAF. Same as team in spirit: MS-REG's announcement-day return against an average day (the team compares with non-announcement Mondays). New axes the team did not run: minute-level paths from 120 minutes before to 120 minutes after the filing (peak before, drift lower after); a split by tranche size (top and bottom 10% by BTC volume) with opposite shapes; the size-slope test (buy size against the move); a 3-day event window (MS-JCAF); a control of all other days rather than other Mondays.

Distinct variants for this method: 4 (MS-REG size slope and all-days control; MS-BITW intraday paths and tranche split; MS-K33 single-event; MS-JCAF 3-day window).

**How the Backtester could test it.** Using Coinbase 1-minute BTC-USD and the filing timestamps from EDGAR, add event paths at t-120, t-30, t+30, t+60, t+120 minutes, a top-decile and bottom-decile tranche split, and a buy-size slope; keep the team's Monday 09:00 ET to Tuesday 09:00 ET window as the baseline. Note the sources' own reading: the filings are largely priced before they appear and the size of the purchase does not predict the move (MS-REG). Not measured: filing times for each event (EDGAR acceptance time) are needed and were not collected here.

---

### ETH/BTC rotation pool ER-* (how published sources rotate by the ETH/BTC ratio)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| ER-HED | Dual exponential-moving-average crossover on the ETH/BTC ratio, rotate the held leg (ETH or BTC), weekly rebalance, costs applied, 2019 to 2026. | #66 | MEASURED (lab note; no numbers printed) | "Partial": mild risk-adjusted improvement over a 50/50 hold; whipsaw when the ratio ranges; all profit from a handful of large multi-week ratio trends; "works as a slow allocation tilt, not a trading strategy". |
| ER-STEAD | Trade the ratio itself: buy when the ETH/BTC ratio crosses above its 50-day average, exit when it crosses below; daily bars, August 2017 to October 2026; sensitivity runs at other averages and bar sizes. | #67 | MEASURED (platform run; page in Korean, translation mine; fees not read) | Cumulative about +227% (about 13.8% a year) against about -57% for holding the ratio; win rate about 20%; max drawdown about -60%; invested about 42% of the time. 20-day average: about +491% (21.4% a year); 100-day average: about -0.3%; 4-hour bars: about -0.9%; 2x leverage: max drawdown -87%; 3x: about -7% cumulative; adding a 5% stop: about +309%. "Worked in the past, but results split by parameter and bar size." |
| ER-KU | Convert BTC to ETH when the ETH/BTC ratio breaks above a long-term descending trendline or resistance (example level 0.07). | #68 (excerpt) | CLAIM (exchange marketing; no result) | None shown. |
| ER-STM | Trend-following long ETH on an EMA crossover of the ETH/BTC ratio, daily, two-leg timestamp-aligned. | #69 (unread; excerpt) | CLAIM (platform entry; excerpt only) | Excerpt says "Outcome: Abandoned"; numbers not read. |
| ER-EDG | 200-day moving-average filter on BTC, ETH, SOL (Binance spot daily, 00:00 UTC close); related, not a ratio rule. | #70 (unread; excerpt) | MEASURED (excerpt only) | Not read. |

### M-0099 ETH/BTC rotation

**Current tested definition (catalog and Batch 07 draft item 10):** each Sunday 00:00 UTC, if the ETH/BTC close is above its 50-day mean AND the 50-day mean is above the 200-day mean, hold ETH next week; else hold BTC. Variant SOL/BTC. Benchmark: 50/50 ETH-BTC. Primary ETH_20_100: holdout n = 28, net -3.81 bps a week at 70 bps; 28 switches over 161 weeks.

**Variants found.** ER-HED, ER-STEAD, ER-KU, ER-STM, ER-EDG. Same as team in spirit: ER-HED's weekly-rebalance rotation by ratio momentum (EMA fast against slow instead of the team's close-above-50-and-50-above-200). New axes the team did not run: a simple 50-day cross of the ratio with no 200-day gate (ER-STEAD); 20-day and 100-day averages (the 20-day version much better, the 100-day flat, in one page); daily and 4-hour bars (the 4-hour version about flat); a flat-or-ratio-long book instead of an ETH-or-BTC book; a 5% stop; a trendline-break entry (ER-KU, no result); a 50/50 hold benchmark (same as team).

Distinct variants for this method: 4 (ER-HED, ER-STEAD, ER-KU, ER-STM).

**How the Backtester could test it.** On Coinbase ETH-USD and BTC-USD daily bars (ten years), run the ratio 50-day cross (long ratio or flat, and ETH-or-BTC), windows 20, 50, 100, daily and weekly checks, a 5% stop, and the EMA fast-slow rotation with weekly rebalance, all against the 50/50 hold, with the team's Kraken costs. Note ER-STEAD's own warning that results swing with the average length and bar size and that the win rate is about 20%; ER-HED reports that all profit sits in a few large ratio trends.

---

### Liquidation-rebound pool LQ-* (how published sources define a liquidation event and what followed)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| LQ-LIQW | Cascade hour = an hour when BTC dropped hardest and long liquidations in that or the next hour were among the largest of the period; the 20 strongest drops in Binance BTC futures hourly candles, 2025-03-18 to 2026-10-23. | #71 | MEASURED (page-run, 20 events, no costs) | In 11 of 20 cascades price was pushed lower within 24 hours; in 17 of 20 price was back at the start of the drop within 7 days. The largest, 2025-10-10 21:00 UTC: 114,200 to 101,500 (-11.1%) within the hour, hour closed at 113,300, 7 days later 5.3% below that close. "A cascade is neither the bottom nor a buy signal." |
| LQ-ALGO | Liquidation day = a day when open interest in the BTCUSDT perpetual (5-minute snapshots from the public Binance archive, counted in BTC) fell 10% or more from start to end of the UTC day (34 days); days less than a week apart merged (29 episodes); returns from that day's close to 7, 30, 90 days; "low broken" within 30 days. 2020-09-01 to 2026-11-26. | #72 | MEASURED (page-run, descriptive; open interest, not liquidation prints) | Medians, 29 episodes against all days: 7 days +3.8% (+0.3%), 30 days +3.8% (+1.7%), 90 days +26% (+4.5%). 2020 to 2021 (16 episodes): 30 days +19%, 90 days +60%; 2022 to 2026 (13): 7 days +1.5%, 30 days +0.8%, 90 days +10%. Day's low held for 30 days in a little over a third of cases. |
| LQ-QF | Largest 5% of BTC long-liquidation hours against the next 24-hour return; then matching on the size of the same-hour drop. | #73 | MEASURED (page-run; matched comparison) | Next-24-hour average +0.252% against +0.123% for all hours; after matching on the size of the drop the extra effect was not conventionally significant in any drop-size quartile (the largest-drop group still leaned to a bounce, the other three the other way). |
| LQ-CMP | Hyperliquid perpetuals, 5-minute cascade bar = forced closures on one side of at least $5,000 and above the 95th percentile of that side's previous 288 five-minute bars (24 hours); bars where both sides qualified skipped; 300 largest episodes, June 2025 to September 2026; before fees. | #74 | MEASURED (page-run, no costs) | Higher after 15 minutes / 1 hour / 4 hours / 24 hours: all episodes 58.33% / 58.33% / 56.33% / 48.00%; after long liquidations 65.71% / 66.19% / 64.76% / 52.38%; after short liquidations 41.11% / 40.00% / 36.67% / 37.78%. Median 1-hour move +0.39% (longs forced +0.81%, shorts forced -0.59%). |
| LQ-SM | Forward returns at +5 minutes, +15 minutes, +1 hour from the nearest price observation after a liquidation cascade. | #75 (excerpt) | MEASURED (excerpt only) | Not read; the page says it is "not a trade signal". |
| LQ-STM | 15-minute BTC liquidation-cascade reversal long-short, Binance USD-M futures. | #76 (excerpt) | MEASURED (platform run; excerpt only) | 206 trades, win rate 46.1%, total return -2.66%, max drawdown 2.74%; liquidation data only from 2026-04 (135 days). |

### M-0100 Liquidation proxy

**Current tested definition (catalog and Batch 07 draft item 11):** on BTC, ETH, SOL 1-hour bars, trigger when the 1-hour return is at or below the trailing 90-day 1st percentile AND the 1-hour volume is at least 3x the trailing 24-hour median. Long at the next open, exit at +24 hours. Primary SOL_liq_proxy_24h: holdout n = 72, net -105.37 bps at 70 bps. No stop, so DISALLOWED as a buy or primary under the team's rules.

**Variants found.** LQ-LIQW, LQ-ALGO, LQ-QF, LQ-CMP, LQ-SM, LQ-STM. No source uses a price-and-volume proxy; all use real liquidation prints or open interest (not in the Coinbase set). Same as team in spirit: LQ-LIQW's hourly "hardest drop" trigger on hourly bars. New axes the team did not run: real long-liquidation size (top 5% of hours; LQ-QF) or forced-closure size above the 95th percentile of the previous 288 five-minute bars (LQ-CMP); a one-day open-interest drop of 10% or more (LQ-ALGO); holds of 15 minutes, 1 hour, 4 hours (LQ-CMP), 7, 30, 90 days (LQ-ALGO); a matching control on the size of the price drop (LQ-QF); the short-liquidation (squeeze) side; stop-less versus stopped (the team's rule has no stop).

Distinct variants for this method: 6 (LQ-LIQW, LQ-ALGO, LQ-QF, LQ-CMP, LQ-SM, LQ-STM).

**How the Backtester could test it.** Keep the team's price-and-volume proxy on Coinbase hourly bars and add holds of 1, 4, 24 hours and 7 days, a drop-size-matched control (the QuantumFlow control), a daily range-and-volume proxy for the open-interest rule, and a stop (to make an arm that is allowed). Not measured: real liquidation prints and open interest for the full ten years (LQ-STM's data starts 2026-04; LQ-CMP covers June 2025 to September 2026). Note all published short-horizon bounces fade by 24 hours (LQ-CMP) and the bounce disappears after matching on drop size (LQ-QF).

---

### Hash-ribbon pool HX-* (how published sources define and trade the miner-stress signal)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| HX-GOD | Recovery = first day the 30-day average hash rate is back at or above the 60-day average (capitulation = 30-day below 60-day for at least 30 days); "textbook buy day" = the first day after a recovery when Bitcoin's 10-day average close is above its 20-day average, before a new capitulation; two holds: 180 days, or until the next capitulation. Hash rate read from mempool.space with action a day later in the test; Kraken closes; spread and slippage included, no exchange fees. | #77, #78 | MEASURED (page-run, costs partly in) | Hold 180 days: +5.1% a year since the ETFs (2024-01-11) against +20.1% for holding; last 5 years +11.2% against +4.9%; since 2016 +48.6% against +61.5%; worst drop 53%; 0.3 round trips a year. Hold until next capitulation: +15.9%, +3.1%, +63.2%; worst drop 38%; 3.9 round trips a year. "Neither version beat simply holding bitcoin in every period." The lead version bought 7 times from 2016. 37 capitulations since October 2013, 15 under 7 days, median 22 days. Live on 2026-12-05: 30-day average 2.6% below the 60-day, day 12 of a capitulation that began 2026-11-24 (984 EH/s). |
| HX-CKH | Recovery signal (30-day back above 60-day after at least 30 days below) and capitulation signal (30-day below 60-day after at least 30 days above), graded by whether each fell within 90 days of a cycle bottom and by the price change a year later. | #79 | MEASURED (page-run, descriptive; later signals partly behind a paid tier) | Recovery: 18 signals, 7 of 18 within 90 days of a cycle bottom (11 false alarms), caught 5 of 5 bottoms; year later median +159% against +65.9% for a typical day. Capitulation: 26 signals, 5 of 26 within 90 days of a bottom, caught 5 of 5; year later median +88.7%. |

### M-0101 Hash ribbons (miner stress)

**Current tested definition (catalog and Batch 07 draft item 12):** hash ribbon = 30-day mean hash rate against the 60-day mean. After a capitulation (30-day below 60-day), on the day the 30-day crosses back above the 60-day, buy BTC at the next 00:00 UTC and sell 90 days later. Primary ribbon_H90: holdout n = 8, net -507.10 bps at 70 bps. Data: mempool.space. Team-cited sources: Axel Adler Jr article, LookIntoBitcoin, Binance Square post.

**Variants found.** HX-GOD, HX-CKH. Same as team in spirit: HX-GOD's recovery-day definition with mempool.space data and action a day later. New axes the team did not run: a price-confirmation gate (10-day average close above the 20-day average) before buying; a 180-day hold; a hold until the next capitulation (3.9 round trips a year); a minimum of 30 days below before a recovery counts; buying on the capitulation signal itself (HX-CKH); a cycle-bottom grading (within 90 days of a bottom) instead of a return test.

Distinct variants for this method: 4 (HX-GOD textbook buy day, HX-GOD hold to next capitulation, HX-GOD 180-day hold, HX-CKH capitulation signal).

**How the Backtester could test it.** Hash rate from mempool.space is free; run the team rule with holds of 90 and 180 days and "until next capitulation", with and without the 10-over-20-day price gate, entries a day later (the HX-GOD timing), on Coinbase BTC-USD from 2016. Expect fewer than ten events per version, so report as insufficient sample under the team's n >= 100 line. A capitulation is live now (HX-GOD, day 12 on 2026-12-05), so a forward-paper note of the recovery date is possible. Not measured: any result on Coinbase prices.

---

### SOL DEX-volume pool DX-* (how published sources link Solana on-chain volume to the SOL price)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| DX-MDPI | Centralized-exchange flows (more than 41 million transfers above 1 SOL involving labelled addresses) as predictors of one-day-ahead SOL direction. | #80 (unread; excerpt) | MEASURED (academic; abstract excerpt only) | Not read. |
| DX-EUR | Machine-learning model on market indicators for SOL; lag-1 SOL volume has a positive contribution (higher volume goes with an upward trend). | #81 (excerpt) | MEASURED (thesis; excerpt only; model, not a rule) | Not read as a rule. |
| DX-FIN | Solana DEX active wallets and velocity as a leading indicator of SOL spot price, lag +7 days. | #82 | CLAIM (vendor page; no method on the page read) | "Pearson correlation R = 0.72, p < 0.001" and "historical econometric backtests prove"; no trade rule, costs or hold-out shown. Hype flag: vendor claim. |
| DX-WHALIO | Order-flow signals (buy ratio, volume delta, net flow, large trades) on 20 large coins, 160,000 hours. | #83 | MEASURED (vendor's own test) | No direction signal beat costs; size of move (not direction) was predictable from recent calm or busyness. |
| DX-LLAMA | Data source: DefiLlama Solana DEX volume (free API at api.llama.fi). | #84 | MEASURED (data page) | On 2026-12-06 the page shows 24-hour DEX volume $2.148b, 7 days $11.114b, 30 days $40.946b, weekly change +44.38%. |

### M-0102 SOL DEX volume

**Current tested definition (catalog and Batch 07 draft item 13):** 7-day change in Solana DEX volume (DefiLlama). Long SOL the next day if in the top tercile of the trailing 180 days; exit after 7 days. Primary solana_dexvol_7d: holdout n = 29, net -153.32 bps at 70 bps.

**Variants found.** No published rule found for "weekly change in Solana DEX volume ranked against a trailing window, long SOL". Related only: DX-FIN (vendor claim about active wallets, not volume), DX-EUR (model feature), DX-MDPI (exchange flows, excerpt), DX-WHALIO (order flow, direction fails), DX-LLAMA (the data). Same as team: none. New axes the team did not run: none that are a rule; the +7-day lead in DX-FIN is a claim about a different series.

Distinct variants for this method: 0 (four related items, none a rule).

**How the Backtester could test it.** The team's rule can only be re-run as is; the one open question is whether a different series (active wallets and velocity, DX-FIN) leads SOL by 7 days, which the vendor asserts without a method. If tested, use DefiLlama's free API data, a 7-day lag and a random-date control, and report as a hypothesis from a CLAIM-level source. Not measured: any published out-of-sample test linking Solana DEX volume to later SOL returns.

---
## Timing variants (same rule logic, only the timing changed)

Added scope from the Owner via Lead Brain (4:11 PM, narrowed 4:14 PM): for each covered method with buy and sell rules, source-backed timing versions of the SAME rule (buy or sell day and hour, holding period, check frequency, fill timing, time-based exits, candle timeframe). Entry and exit logic is unchanged; only the timing differs. Labels are the method ID plus T1, T2 and so on. Every row cites its source number and an evidence tag. Where no source backs a timing change the line says "no source-backed timing variant". All 16 methods in this block have buy and sell rules, so none was left out as a recurring-buy schedule. The sidecar `2026-12-06-method-variants-block4.md.covers` lists every T-label.

### Timing variants for M-0084 (hour-of-day entry)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0084-T1 | Hold only the 22:00 and 23:00 UTC hours each day instead of 21:00 to 23:00 | Change from parent: hold 21:00–23:00 UTC → hold 22:00–23:00 UTC | #4 (excerpt) | CLAIM (equity curve image; no numbers read) |
| M-0084-T2 | Trade the 22:00 to 23:00 UTC hour on Fridays only | Change from parent: hold 21:00–23:00 UTC every day → hold 22:00–23:00 UTC on Fridays only | #4 (excerpt) | CLAIM |
| M-0084-T3 | Hold 21:00 to 24:00 UTC (the three late US hours) | Change from parent: hold 21:00–23:00 UTC → hold 21:00–24:00 UTC | #3, #5 | MEASURED (#3: BTC +12.3%, ETH +46.1% on two years, t 0.70 and 1.41; #5 headline +0.050% a day) |
| M-0084-T4 | Hold four UTC session blocks as separate books (00 to 08, 08 to 14, 14 to 21, 21 to 24) | Change from parent: hold 21:00–23:00 UTC as one window → hold four UTC session blocks (00–08, 08–14, 14–21, 21–24) as separate books | #3 | MEASURED |
| M-0084-T5 | Restrict to one weekday (Wednesday best, Thursday worst in the weekday table; the page's t for the weekday is not stated) | Change from parent: all weekdays → one weekday only | #1 | MEASURED (descriptive) |
| M-0084-T6 | Single hour 21:00 UTC (+0.042% a hour, t = 3.4); same as team Rule A cell | Change from parent: hold 21:00–23:00 UTC (Rule B) → hold the single hour 21:00 UTC (Rule A cell) | #1 | MEASURED (same as team) |

### Timing variants for M-0085 (CME weekend gap)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0085-T1 | Time exit at the end of the Monday session (Monday 16:00 Chicago) | Change from parent: no fixed time exit (exit when the gap or the mirror is hit first) → time exit at the end of the Monday session (Monday 16:00 Chicago) | #9 | MEASURED (fill rate 56.3%, descriptive) |
| M-0085-T2 | Time exit at next Friday 17:00 New York (the next CME close), entry at the Sunday 18:00 New York reopen | Change from parent: enter at the Sunday 17:00 Chicago reopen, exit when the gap or the mirror is hit first → enter at the Sunday 18:00 New York reopen, time exit at next Friday 17:00 New York | #10 | MEASURED (traded, costs in; net negative) |
| M-0085-T3 | Fill horizons of same session, 1 day, 3, 5, 7, 20, 30 days as exit limits | Change from parent: no fixed fill-horizon (race until the gap or the mirror is hit) → fill horizons of same session, 1, 3, 5, 7, 20 or 30 days as exit limits | #7, #8, #9 | MEASURED (descriptive) |
| M-0085-T4 | Clock proxies for Friday close and Sunday open: Friday 21:00 UTC close to Sunday 22:00 UTC open (spot), or Friday 16:00 to Sunday 17:00 Chicago on a perpetual | Change from parent: Friday 16:00 Chicago close to Sunday 17:00 Chicago reopen → Friday 21:00 UTC close to Sunday 22:00 UTC open (spot), or Friday 16:00 to Sunday 17:00 Chicago on a perpetual | #6, #9 | MEASURED |

### Timing variants for M-0086 (funding-rate windows)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0086-T1 | Hold 8 hours, 72 hours or 7 days after the extreme-negative print instead of 24 hours | Change from parent: hold 24 hours → hold 8 hours, 72 hours or 7 days | #15, #16, #17 | MEASURED (#15 also 30 and 90 days) |
| M-0086-T2 | 72-hour cooldown after an event before the next entry; or merge events less than a week apart | Change from parent: no cooldown (non-overlapping 24-hour blocks) → 72-hour cooldown after an event, or merge events less than a week apart | #15, #19 (unread, setup from excerpt) | MEASURED (#15); CLAIM (#19) |
| M-0086-T3 | Check at the close of the 06:00, 14:00 and 22:00 UTC candle, fill at the next open, flat before the settlement (one-hour hold) | Change from parent: check in 24-hour blocks, hold 24 hours → check at the close of the 06:00, 14:00 and 22:00 UTC candles, fill at the next open, hold one hour (flat before settlement) | #11 | MEASURED |
| M-0086-T4 | Enter 15 minutes before settlement, close 1 minute after | Change from parent: enter after an extreme-negative print, hold 24 hours → enter 15 minutes before settlement, close 1 minute after | #12 | MEASURED (net negative) |
| M-0086-T5 | Hold the three hours after each funding time | Change from parent: hold 24 hours after an extreme-negative print → hold the three hours after each funding time | #13 (excerpt) | MEASURED (excerpt) |
| M-0086-T6 | Check every 8 hours (bars matching the funding cadence) instead of 24-hour blocks | Change from parent: check in 24-hour blocks → check every 8 hours (bars matching the funding cadence) | #17 | MEASURED (platform) |

### Timing variants for M-0089 (FOMC / CPI / NFP fade)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0089-T1 | Judge the first move at +15 seconds or +1 minute instead of +5 minutes | Change from parent: first-move check at +5 minutes → first-move check at +15 seconds or +1 minute | #24 | MEASURED (size only; no fade rule) |
| M-0089-T2 | Compare the +5-minute direction with the +1-hour direction (exit at +1 hour) | Change from parent: fade the first 5-minute move over the team's event windows → compare the +5-minute direction with the +1-hour direction (exit at +1 hour) | #25, #21 | MEASURED (reversal 38% FOMC, 33% NFP, 20% CPI in #25; 26%, 17%, 8% in #21) |
| M-0089-T3 | Exit at +2 hours | Change from parent: exit in the team's event windows ([t, t+30m], [t, t+60m], [t+60m, t+24h]) → exit at +2 hours | #20 | MEASURED (direction near a coin flip) |
| M-0089-T4 | Exit at +24 hours (first-hour direction held for 24 hours: FOMC 58.50%, CPI 47.50%) | Change from parent: exit in the team's event windows ([t, t+30m], [t, t+60m], [t+60m, t+24h]) → exit at +24 hours | #22 | MEASURED |
| M-0089-T5 | Use the hour bar containing the release (08:00 for CPI and NFP, 14:00 for FOMC) as the check bar | Change from parent: first 5-minute move after the release → use the hour bar containing the release (08:00 for CPI and NFP, 14:00 for FOMC) as the check bar | #20, #22 | MEASURED |

### Timing variants for M-0090 (Upbit / Bithumb listings)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0090-T1 | Enter at the last trade before the notice (not tradeable) and exit at 1 minute, 5 minutes, 1 hour, 1 day, 7 days | Change from parent: first-day pop → enter at the last trade before the notice, exit at 1 minute, 5 minutes, 1 hour, 1 day or 7 days | #27 | MEASURED (descriptive) |
| M-0090-T2 | Enter 3 minutes after publication, exit at 1 hour, 24 hours, 7 days | Change from parent: first-day pop → enter 3 minutes after publication, exit at 1 hour, 24 hours or 7 days | #30, #31 | MEASURED (-0.3%, -10.1%, -17.8%) |
| M-0090-T3 | Enter 10 minutes after publication on a second venue | Change from parent: first-day pop → enter 10 minutes after publication on a second venue | #30 | MEASURED (20 events) |
| M-0090-T4 | Enter from the coin's own first KRW trade | Change from parent: first-day pop → enter from the coin's own first KRW trade | #30 | MEASURED |
| M-0090-T5 | Exit at 30 and 90 days | Change from parent: first-day pop → exit at 30 or 90 days | #29 | MEASURED (-9.1% and -24.5% last two years) |
| M-0090-T6 | Enter at the peak-window: best price within 24 hours (not a return) | Change from parent: first-day pop → enter at the best price within 24 hours (peak-window, not a return) | #28 | MEASURED (descriptive) |

### Timing variants for M-0092 (quiet-vol 4h breakout)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0092-T1 | Run the squeeze breakout on 1-hour candles instead of 4-hour | Change from parent: 4h bars → 1h bars | #34 | MEASURED (1-hour lost, 4-hour made money, one year) |
| M-0092-T2 | Run on daily candles instead of 4-hour | Change from parent: 4h bars → daily bars | #33 | MEASURED (16 trades; about +58%) |
| M-0092-T3 | Squeeze memory: signal valid if the squeeze was on in any of the last 5 candles | Change from parent: signal at the close of bar t only → signal valid if the squeeze was on in any of the last 5 candles | #33 | MEASURED |
| M-0092-T4 | Maximum hold about 10 days | Change from parent: exit after 12 4h bars → maximum hold about 10 days | #38 (excerpt) | CLAIM |
| M-0092-T5 | Exit within 8 candles | Change from parent: exit after 12 bars → exit within 8 candles | #35 | MEASURED (no costs) |
| M-0092-T6 | Enter at the next candle's open only after the next candle confirms | Change from parent: enter at the next candle's open (no confirmation wait) → enter at the next candle's open only after the next candle confirms | #35 | MEASURED |
| M-0092-T7 | Fill at the signal candle close instead of the next open | Change from parent: next-open entry → close entry | #34 | MEASURED |

### Timing variants for M-0093 (stablecoin supply growth)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0093-T1 | Hold a fixed 7 days (a new signal extends the hold) instead of exit at median or 14 days | Change from parent: exit at the trailing median or after 14 days → hold a fixed 7 days (a new signal extends the hold) | #39 | MEASURED |
| M-0093-T2 | Trade on day D+1 with returns from the close of the flow day | Change from parent: enter at the next 00:00 UTC → enter on day D+1 from the close of the flow day | #39 | MEASURED |
| M-0093-T3 | Forward horizons 30, 90, 180 days on the 90-day change | Change from parent: 7-day supply change, exit at the median or after 14 days → 90-day supply change, forward horizons of 30, 90 or 180 days | #40 | MEASURED (descriptive) |
| M-0093-T4 | One-day forward horizon with a walk-forward of 12 months train and 3 months test | Change from parent: exit at the median or after 14 days → one-day forward horizon (12 months train, 3 months test) | #43 | MEASURED |
| M-0093-T5 | Lead of one to eight weeks (strongest near five weeks) | Change from parent: enter at the next 00:00 UTC (no lead) → lead of one to eight weeks (strongest near five weeks) | #42 | MEASURED (descriptive) |

### Timing variants for M-0094 (Coinbase premium)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0094-T1 | 30-day z-score window instead of the 14-day mean, next-day close-to-close hold | Change from parent: 14-day mean of the 00:00 UTC premium → 30-day z-score window, next-day close-to-close hold | #46 | MEASURED |
| M-0094-T2 | Day's premium as the mean of 24 hourly readings, compared with the median of the previous 90 days | Change from parent: 14-day mean of the 00:00 UTC print → day's premium as the mean of 24 hourly readings, compared with the median of the previous 90 days | #47 | MEASURED (descriptive) |
| M-0094-T3 | Hold 30 days after a top-band reading | Change from parent: hold not fixed at 30 days → hold 30 days after a top-band reading | #47, #5 | MEASURED (+3.8%; headline +5.8%) |
| M-0094-T4 | 60-month window with exits on RSI above 70 or 60 daily bars | Change from parent: 14-day mean → 60-month window, exits on RSI above 70 or after 60 daily bars | #45 | MEASURED (7 trades) |

### Timing variants for M-0095 (cross-sectional momentum, long only)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0095-T1 | Rank on the last 3 weeks | Change from parent: rank on the prior 1 or 2 weeks (J1K1 / J2K2) → rank on the last 3 weeks | #48 | MEASURED |
| M-0095-T2 | Rank on 4 or 8 weeks, hold one week, rank each Monday | Change from parent: rank every Sunday on 1 or 2 weeks, hold K = J weeks → rank each Monday on 4 or 8 weeks, hold one week | #49 | MEASURED |
| M-0095-T3 | Rank on the previous 7 days, rebalance every 7 days | Change from parent: rank every Sunday on J weeks, hold K = J weeks → rank on the previous 7 days, rebalance every 7 days | #51 (excerpt) | MEASURED (excerpt) |
| M-0095-T4 | Weekly score rebuilt each week from 52 weeks of indicator results (one-week hold) | Change from parent: rank on the prior J-week return, hold K = J weeks → weekly score rebuilt each week from 52 weeks of indicator results, one-week hold | #50 | MEASURED (published paper review) |

### Timing variants for M-0096 (Fear & Greed extreme fear)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0096-T1 | Buy at the 00:00 UTC open of the print day, sell N = 3, 7, 30 days later | Change from parent: buy at the next 00:00 UTC (the day after the print), sell 30 days later (also 7 and 90) → buy at the 00:00 UTC open of the print day, sell after 3, 7 or 30 days | #54 | MEASURED |
| M-0096-T2 | Buy at the close of the print day, hold 7, 30, 90, 180 days | Change from parent: buy at the next 00:00 UTC, sell 30 days later (also 7 and 90) → buy at the close of the print day, hold 7, 30, 90 or 180 days | #55 | MEASURED |
| M-0096-T3 | Base on the close of the day before the stamp, or one close later | Change from parent: buy at the next 00:00 UTC after the print → base the price on the close of the day before the stamp, or one close later | #53 | MEASURED (one close later: 3 of 11 episodes higher) |
| M-0096-T4 | New-episode gap of 30 days or 14 days | Change from parent: new episode after at least 7 days above 24 → new-episode gap of 14 or 30 days | #53, #55 | MEASURED |
| M-0096-T5 | Price-only version: buy a 5% down day, sell 5 days later | Change from parent: buy at the next 00:00 UTC after extreme fear, sell 30 days later → buy a 5% down day, sell 5 days later | #53 | MEASURED (printed "$10,000 to $7,771") |

### Timing variants for M-0097 (15-minute reversal after taker flow)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0097-T1 | Horizon 1 hour or 4 hours instead of the next 15-minute bar | Change from parent: exit at the next 15-minute bar close → exit after 1 hour or 4 hours | #63, #64 | MEASURED (AUC 0.521 and 0.496 against 0.536) |
| M-0097-T2 | 5-minute bars | Change from parent: 15-minute bars → 5-minute bars | #64 | MEASURED (0.15 bp against 0.46 bp) |
| M-0097-T3 | 1-second bars | Change from parent: 15-minute bars → 1-second bars | #65 (excerpt) | MEASURED (excerpt) |

### Timing variants for M-0098 (MSTR Monday purchase filing)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0098-T1 | Event window t-120 to t+120 minutes (exit at t+30, t+60, t+120) | Change from parent: Monday 09:00 ET to Tuesday 09:00 ET (also 1-hour and 72-hour windows) → event window t−120 to t+120 minutes, exit at t+30, t+60 or t+120 | #59 | MEASURED |
| M-0098-T2 | Announcement-day return against an average day | Change from parent: Monday 09:00 ET to Tuesday 09:00 ET → announcement-day return | #58 | MEASURED |
| M-0098-T3 | Three-day event window | Change from parent: Monday 09:00 ET to Tuesday 09:00 ET (also 1-hour and 72-hour windows) → three-day event window | #62 (excerpt) | MEASURED (excerpt) |

### Timing variants for M-0099 (ETH/BTC rotation)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0099-T1 | Daily check of the ratio against its 50-day average instead of weekly Sunday | Change from parent: weekly Sunday check → daily check (against the 50-day average) | #67 | MEASURED |
| M-0099-T2 | 20-day or 100-day average | Change from parent: 50-day average (and 200-day trend filter) → 20-day or 100-day average | #67 | MEASURED (+491%, -0.3%) |
| M-0099-T3 | 4-hour bars | Change from parent: daily/weekly closes, Sunday check → 4h bars | #67 | MEASURED (about -0.9%) |
| M-0099-T4 | Weekly rebalance on EMA fast against slow | Change from parent: weekly Sunday check of the close against a 50-day mean → weekly rebalance on a fast EMA against a slow EMA | #66 | MEASURED (no numbers printed) |

### Timing variants for M-0100 (liquidation proxy)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0100-T1 | Exit at 15 minutes, 1 hour, 4 hours instead of 24 hours | Change from parent: exit at +24 hours → exit at 15 minutes, 1 hour or 4 hours | #74 | MEASURED |
| M-0100-T2 | Exit at 7, 30, 90 days | Change from parent: exit at +24 hours → exit at 7, 30 or 90 days | #72 | MEASURED |
| M-0100-T3 | Check on 5-minute bars against a 288-bar (24-hour) lookback | Change from parent: 1h bars, 90-day return percentile and 24-hour volume median → 5-minute bars, 288-bar (24-hour) lookback | #74 | MEASURED |
| M-0100-T4 | Daily check (open-interest drop over a UTC day) | Change from parent: 1h check → daily check (open-interest drop over a UTC day) | #72 | MEASURED |
| M-0100-T5 | Exit at +24 hours and +7 days | Change from parent: exit at +24 hours only → exit at +24 hours and at +7 days (both horizons) | #71, #73 | MEASURED |

### Timing variants for M-0101 (hash ribbons)

| Label | Timing change | Change from parent | Src | Tag |
|---|---|---|---|---|
| M-0101-T1 | Hold 180 days instead of 90 | Change from parent: hold 90 days → hold 180 days | #77 | MEASURED |
| M-0101-T2 | Hold until the next capitulation | Change from parent: hold 90 days → hold until the next capitulation | #77 | MEASURED |
| M-0101-T3 | Buy on the "textbook buy day" (first day the 10-day average close is above the 20-day after the recovery) instead of the recovery day | Change from parent: buy at the next 00:00 UTC on the recovery day (30-day hash rate crossing back above 60-day) → buy on the textbook buy day (first day the 10-day average close is above the 20-day after the recovery) | #77, #78 | MEASURED |
| M-0101-T4 | Act one day after the hash-rate reading | Change from parent: buy at the next 00:00 UTC after the recovery print → act one day after the hash-rate reading | #78 | MEASURED |

### Timing variants for M-0102 (SOL DEX volume)

no source-backed timing variant. (#82 asserts a +7-day lead for a different series, DEX active wallets and velocity, with no method shown; that is not the same rule and is not used.)

---

## Variant counts per method

"Distinct" = rows in that method's tables that are not just pointers to another method's rows.

| Method | Distinct variants found | Timing variants (T-labels) | Note |
|---|---:|---:|---|
| M-0084 | 4 | 6 | HR pool; 21:00 to 23:00 window same as team Rule B |
| M-0085 | 6 | 4 | GP pool; mirror placebo same as team in spirit |
| M-0086 | 9 | 6 | FW pool; bottom-decile as-of percentile same family as team |
| M-0089 | 6 | 5 | no source runs a costs-in fade |
| M-0090 | 5 | 6 | entry-delay ladder flips the sign |
| M-0092 | 7 | 7 | QV pool; no source uses the team's quiet measure |
| M-0093 | 5 | 5 | SS pool; SS-F1D same family as team |
| M-0094 | 4 | 4 | CP pool; offshore venue not allowed |
| M-0095 | 5 | 4 | XM pool; short leg futures-only |
| M-0096 | 5 | 5 | FG pool; FG-SWAP same family as team |
| M-0097 | 5 | 3 | RV pool; one-bar reversal gated by taker flow |
| M-0098 | 4 | 3 | MS pool |
| M-0099 | 4 | 4 | ER pool; ratio-trade form differs from team |
| M-0100 | 6 | 5 | all sources use real liquidation or open-interest data |
| M-0101 | 4 | 4 | HX pool |
| M-0102 | 0 | 0 | no published rule; no source-backed timing variant |

## Firecrawl log

Cap for the whole job: 60 credits (single-page `firecrawl_scrape` only; free tools first). Calls from earlier blocks (in order), with running total; **no Firecrawl call was made in blocks 3 or 4**:

| # | Tool | URL | Reason | Result | Credits | Running total |
|---|---|---|---|---|---:|---:|
| 1 | firecrawl_scrape | https://stratbase.ai/en/blog/turtle-trading-strategy-modern | Block 2 call: full-read block 1 source after free routes failed | tool error SCRAPE_SSL_ERROR; no content | 1 (counted) | 1 |
| 2 | firecrawl_scrape | https://www.pumppill.org/learn/does-the-golden-zone-work-on-memecoins | Block 2 call | Cloudflare 522 error text | 1 (reported) | 2 |
| 3 | firecrawl_scrape | https://stratmill.com/research/en/strategies/96e4427c-3c21-43a3-96d0-ebf71a880125 | Block 2 call | "Internal Server Error"; no content | 1 (reported) | 3 |

Total counted after block 4: **3 of 60 credits.** Block 4 used no Firecrawl credit. Pages that failed on every free route in this block and were **not** retried on any other route: the MyProfitFactor negative-funding and Fear and Greed pages (#19, #56; HTTP 403), the CryptoQuant Coinbase-premium page (#44; HTTP 403), the Karaptic page (#52; HTTP 403), the Stratmill ETH/BTC page (#69; HTTP 500), the Edgoro page (#70; HTTP 402), the MDPI paper page (#80; HTTP 403 on curl and WebFetch), the StratProof page (#51; curl connection failed), the Open Family Office page (#13; HTTP 500). Central Command pages (#37, #87), the K33 page (#60) and the QuantifiedStrategies page (#4) loaded but gave no article text without a browser. No crawl, map, search, extract, agent, deep-research or batch call was made.

## Coverage notes and gaps

- Methods in this block: M-0084, M-0085, M-0086, M-0089, M-0090, M-0092, M-0093, M-0094, M-0095, M-0096, M-0097, M-0098, M-0099, M-0100, M-0101, M-0102 (16 tested methods). The skipped IDs are listed in the scope paragraph.
- Excerpt-only or unread in this block: #4, #13, #14, #18, #19, #26, #37, #38, #44, #51, #52, #56, #57, #60 to #62, #65, #68 to #70, #75, #76, #80, #81, #85 to #87 (excerpts or search results only). #5 gives headline lines only. #32, #63 give summaries or abstract pages only (PDFs not read).
- Excerpt-only numbers (not read in full): FW-OFO (#13), FW-KALEB (#14), CP-CQ (#44), XM-STP and XM-KARA (#51, #52), RV-MICRO (#65), LQ-STM (#76), MS-K33 (#60), M-0097 rows from #86, QV-CC and QV-CC-BB (#37, #87, rule text cut off).
- Printed dollar figures copied as printed: "52 trades, -22.3% and $10,000 to $7,771" (#53); "$100 into bitcoin on each of the 71 days ... That is $7,100 in. It is worth about $25,408 now, a gain of +258%" (#54); the MSTR page's "$5.4B" and "five and a half billion dollars" (#58). The earlier blocks were not re-read for printed dollar figures under this rule.
- Not measured / not available in any source read: a costs-in fade of the first FOMC, CPI or NFP move (M-0089); a hand-executable Upbit or Bithumb entry from a US account (M-0090); any published rule linking Solana DEX volume to SOL returns (M-0102); ten-year Kraken funding (M-0086); real liquidation or open-interest history for the full ten years (M-0100); results of any source rule on Coinbase or Kraken prices.
- Overlap warning: #1, #3, #5, #6, #9, #10, #11, #34 and many others use Binance data over partly the same 2024 to 2026 window as the team's holdouts, so agreement between pages is not independent confirmation. Several pages (#6, #7, #8) use the same CME gap history and report near-identical fill rates.
- Hype flags worth restating: #82 (vendor claim of a +7-day lead, no method); #45 (AI-generated report from 7 trades); #3 and #6 (agent-written posts); #28 to #31 (feed or data vendors reporting medians that move with every update); #25 (promotes trading tournaments).
- Live numbers: #1, #5, #28 to #31, #78, #84 and #82 re-run daily or live; their figures are what the page showed on 2026-12-06.

**Next block starts at: none (no tested method remains after this block in catalog order; confirm in the catalog).**
