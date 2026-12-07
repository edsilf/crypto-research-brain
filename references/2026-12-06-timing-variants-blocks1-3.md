# Timing variants for the tested methods in blocks 1 to 3: source-backed timing versions of the same rules

Written 2026-12-06 (box clock America/Denver, MST), Crypto Researcher, job from the Owner via Lead Brain (CFO). Research only. No trades, no funds moved, nothing posted, nothing signed in to. The catalog, preregs, results, generated method pages, `ops/methods_entries.json` and the block 1 to 3 variants files were not touched.

Purpose: for each tested method in blocks 1 to 3 that has buy and sell rules, list timing versions of the SAME rule that sources describe, so the Backtester can test which timings would have worked. Only timing changes are listed (buy/sell day or hour, holding period, check frequency, fill timing, time-based exits, candle timeframe). Where a source's version also changes something else (a filter, a level, a channel length, a stop), the 'Other differences' column says so, so the Technician can strip it. T-labels are M-XXXX-T1, T2, and so on.

Scope and rules applied (Lead Brain, 4:14 PM): T-variants only for methods with buy and sell rules (trend, breakout, mean-reversion, pattern, indicator and signal methods).

Timing variants not made: recurring-buy schedule (team day/hour grid showed ~$160 ten-year spread).

M-0001, M-0002, M-0003, M-0004, M-0005, M-0006, M-0007, M-0008 and M-0123 (recurring-buy or buy-and-hold schedules) and M-0031, M-0048 and M-0055 (not buy/sell rules: a claims review and two timing-gap diagnostics) were skipped.

How to read the evidence tags (as in blocks 1 to 4): **MEASURED** = a measured backtest or measurement with the data the page names (we did not re-run it); **CLAIM** = a rule or statement with no result shown; **SIM/SCREENSHOT** = simulated or screenshot profits (not evidence of an edge); 'not applicable' = no source-backed timing variant. '(excerpt)' means the source row in its block file was an excerpt or abstract read. Hype flags and publisher notes stay in the block files named below; they are not repeated here.

Sources: this pass uses only sources already read and numbered in the block 1, block 2 and block 3 variants files. No new pages were fetched, so no new source numbers exist. A source is cited as B1#n, B2#n or B3#n (block file and source number). Each is listed in the table below with its URL, date and access date as printed in its block file. Figures are copied as the block files print them; nothing was recomputed. No "$X became $Y" figures are carried in this file.

## Sources used (from the block files)

| Cite | URL | Title | Publisher | Publication date | Accessed |
|---|---|---|---|---|---|
| B1#34 | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5209907 and https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf (PDF read in full text) | Catching Crypto Trends: A Tactical Approach for Bitcoin and Altcoins | Zarattini, Pagani, Barbon (Swiss Finance Institute 25-80 / Concretum) | SSRN posted 2025-05-06, revised 2025-10-02 | 2026-12-06 |
| B1#36 | https://ripbacktest.com/posts/turtle-trading-bitcoin-daily/ | Turtle Trading Backtest: Daily Bitcoin, 2017 to 2026 | ripbacktest | spec frozen 2026-10-12, verdict 2026-10-14, corrections to 2026-10-22 | 2026-12-06 |
| B1#37 | https://www.altrady.com/blog/crypto-trading-strategies/donchian-channel-strategy | Donchian Channel Strategy: Rules and a 9-Year BTC Backtest | Altrady (trading terminal) / Catalin | 2026-04-28 (updated 2026-11-27) | 2026-12-06 |
| B1#38 | https://boringedge.com/bitcoin-donchian-channel-breakout-turtle-trading-backtest/ | Bitcoin Donchian Channel Breakout (Turtle Trading) Strategy Backtest (2017-2026) | boringedge | not stated (data Sep 2017 to Mar 2026) | 2026-12-06 |
| B1#39 | https://perproom.com/posts/donchian-channel-breakout-strategy-backtest/ | Donchian Breakout Made 22% on ETH. After Fees, -3% | PerpRoom Research | 2026-11-17 | 2026-12-06 |
| B1#40 | https://janorium.com/articles/donchian-breakout-crypto-backtest | Donchian breakout on crypto: does it hold up on new coins? | Janorium | 2026-10-30 | 2026-12-06 |
| B1#41 | https://secuora.net/strategy/donchian-breakout | Donchian 20-bar channel breakout: 12-month backtest on real data | Secuora (backtest platform) | generated 2026-06-12 (data 2025-06-01 to 2026-06-01) | 2026-12-06 |
| B1#45 | https://algotrades.si/blog/backtest-44-trading-strategies-results.html | We Backtested 44 Trading Strategies: Few Survived Costs | algotrades.si / Deepak (runs public paper bots) | 2026-10-12 | 2026-12-06 |
| B1#46 | https://tradesmrt.com/en/strategies/risk-filters-atr-cmf/ | Professionals Don't Generate Signals - They Filter Them (Lesson 13) | TradeSmrt | 2026-08-03 | 2026-12-06 |
| B1#47 | https://godric.io/trailing-stops-bitcoin-backtest (excerpt) | Does a trailing stop work on bitcoin? | godric.io | not stated (data to 2026-10-31) | 2026-12-06 |
| B1#48 | https://quantarenas.com/versus/bitcoin/risk-04-trailing-stop-strategy-vs-trend-17-chandelier-exit/ (excerpt) | Trailing Stop vs Chandelier Exit on Bitcoin | Quant Arena | not stated (common history 2014-09-17 to 2026-11-27) | 2026-12-06 |
| B1#49 | https://www.nber.org/system/files/working_papers/w25882/w25882.pdf and https://doi.org/10.1111/jofi.13119 (excerpts) | Common Risk Factors in Cryptocurrency | Liu, Tsyvinski, Wu (NBER WP 25882, May 2019; Journal of Finance 77(2), 2022) | 2019-05 / 2022 | 2026-12-06 |
| B1#52 | https://link.springer.com/article/10.1007/s11408-025-00474-9 | Cryptocurrency momentum has (not) its moments | Grobys, Kolari, Sandretto, Shahzad, Äijö (Financial Markets and Portfolio Management 39(4)) | 2025-03-27 | 2026-12-06 |
| B1#53 | https://run.unl.pt/server/api/core/bitstreams/4cabf56c-a1c0-4f54-8cbb-b4288b630610/content | A Practical Approach to Cryptocurrency Cross-Sectional Momentum | Gabriel Alexandru Zancu, Nova SBE master's work project | 2021-12-13 | 2026-12-06 |
| B2#3 | https://godric.io/fibonacci-bitcoin-backtest | Do Fibonacci retracements work on bitcoin? | Godric | data through 2026-10-31 | 2026-12-06 |
| B2#4 | https://bystock.fun/guide/fibonacci-retracement-strategy-backtest | Fibonacci Retracement Strategy: A 6-Year Backtest on 40 Crypto Perps | ByStock | updated 2026-11-30 | 2026-12-06 |
| B2#5 | https://secuora.net/strategy/golden-pocket | Golden Pocket Strategy: Rules, Setup & Backtest Plan (2026) | Secuora | 2026-06-12 (page metadata) | 2026-12-06 |
| B2#6 | https://checkedthemath.com/posts/does-fibonacci-retracement-work | Does Fibonacci Retracement Actually Work? Checked the Math | Checked the Math | 2026-09-26 (page metadata) | 2026-12-06 |
| B2#7 | https://ampeld.com/learn/do-fibonacci-retracements-work | Do Fibonacci Retracements Work? We Tested 22,400 Pullbacks | Ampeld | 2026-10-04 (page metadata) | 2026-12-06 |
| B2#8 | https://stoic.ai/blog/complete-fibonacci-trading-strategy-guide-for-cryptocurrency/ | Fibonacci Retracement in Crypto: Strategy and Real BTC Examples | Stoic (Cindicator) | 2025-11-13, updated 2026-11-10 | 2026-12-06 |
| B2#11 | https://backtestd.com/fr/smc-golden-zone-fibonacci-tested/ | La golden zone SMC (Fibonacci): 432 versions testees (French) | Backtestd / Thomas Jamais | 2026-10-27 | 2026-12-06 |
| B2#12 | https://terminalgremlin.com/lab/fib/ | Fibonacci confluence: does it time trades better than chance? | TerminalGremlin | last checked 2026-10-14 | 2026-12-06 |
| B2#15 | https://github.com/baptiste-dehay/fractal-financial-markets-elliott-wave-validation | Fractality, Multifractality and Harmonic Ratios in Financial Markets: A Falsifiable Test of Elliott Wave Theory Claims | baptiste-dehay (GitHub) | final state frozen 2026-07-05 | 2026-12-06 |
| B2#17 | https://totrieu.com/en/bitcoin-psychological-levels | Psychological levels in Bitcoin | To Trieu (totrieu.com) | 2026-11-09 | 2026-12-06 |
| B2#18 | https://coinskeptic.com/test/do-round-numbers-act-as-support-in-crypto | Do round numbers act as support in crypto? | CoinSkeptic | 2026-10-27 (modified 2026-11-28) | 2026-12-06 |
| B2#19 | https://medium.com/@fairhatch/does-bitcoin-respect-round-numbers-4-331-tests-of-1-000-price-levels-since-2020-measured-9ad381f10477 | Does Bitcoin Respect Round Numbers? 4,331 Tests of $1,000 Price Levels Since 2020, Measured | FairHatch (Medium) | 2026-11-27 | 2026-12-06 |
| B2#20 | https://godric.io/support-resistance-bitcoin-backtest | Does support and resistance work on bitcoin? | Godric | data through 2026-10-31 | 2026-12-06 |
| B2#28 | https://nextrady.com/newforecast | BTC Forecast Comparison: FFT vs Smart Money | NEXUS Trading | not stated | 2026-12-06 |
| B2#29 | https://nextrady.com/btc | BTC FFT v2: Multi-Window Ensemble Forecast | NEXUS Trading | not stated | 2026-12-06 |
| B2#30 | https://www.tradingview.com/script/38Uds6oO-Fourier-Extrapolation-Forecast-DFT/ | Fourier Extrapolation Forecast (DFT) | ds3783 (TradingView) | "Aug 9" (year not shown) | 2026-12-06 |
| B2#32 | https://quantpedia.com/how-to-design-a-simple-multi-timeframe-trend-strategy-on-bitcoin/ | How to Design a Simple Multi-Timeframe Trend Strategy on Bitcoin | QuantPedia | not stated (data Dec 2018 to Nov 2025) | 2026-12-06 |
| B2#33 | https://mrchief.ai/cases/btc-multi-timeframe-aligned | Multi-Timeframe Analysis on BTC: Daily, Weekly, Monthly All Aligned | Mr.Chief | 2026-02-26 (page metadata) | 2026-12-06 |
| B2#35 | https://www.fractalwave.works/how-it-works (team backup copy `raw/research/d-winter/2026-12-04-fractalwave-how-it-works.md`, scraped 2026-12-04, not re-fetched) | Here's How It Works | FractalWave (subscription signal service) | not stated | read locally 2026-12-06 |
| B2#36 | https://fractalwave.works/results-2019/ (team backup copy `raw/research/d-winter/2026-12-04-fractalwave-results-2019.md`, scraped 2026-12-04) | 2019 Results | FractalWave | results to 2019-12-13 | read locally 2026-12-06 |
| B2#37 | https://goldenmean.info/stockmkt/ and https://goldenmean.info/stockmkt/fractalpathMOU.html (team backup copies in `raw/research/d-winter/`) | Golden Path from CHAOS / Fractal Path MOU | D. Winter (goldenmean.info) | not stated (essay "SPRING 96", software section after 2008) | read locally 2026-12-06 |
| B3#1 | https://youpattern.com/backtests/volume-spike/ | Volume Spike Backtest: 56.3% Success Rate on BTC/ETH/SOL | YouPattern (Alexey Khmelev) | 2026-06-14 (date string on page, role not labelled) | 2026-12-06 |
| B3#2 | https://intel.hedonist.trading/research/volume-spike-breakout-confirmation/ | Does volume-spike breakout confirmation work? We backtested it | Hedonist Research ("Hyped & Course-Sold" series) | not stated | 2026-12-06 |
| B3#4 | https://janorium.com/guides/volume-breakout-strategy-backtest | Breakout on Volume Strategy: Build and Backtest It Without Code | Janorium | 2026-11-06 | 2026-12-06 |
| B3#5 | https://comparand.xyz/blog/does-volume-confirm-breakouts | Does volume confirm a crypto breakout? 1,411 tested | Comparand | not stated | 2026-12-06 |
| B3#6 | https://arrowalgo.com/volume-oscillator-confirmation-strategy/ | Volume Oscillator Strategy: Breakout Confirmation | ArrowAlgo | not stated (tests end 2026-11-10) | 2026-12-06 |
| B3#8 | https://secuora.net/verified/volume-spike-breakout | Does the Volume-spike breakout strategy work? Backtest Verification (SVS 22/100) | Secuora (backtest platform) | not stated (data 2025-06-01 to 2026-06-01) | 2026-12-06 |
| B3#12 | https://godric.io/squeeze-bitcoin-backtest | Does Squeeze Momentum work on bitcoin? | Godric | data through 2026-10-31 | 2026-12-06 |
| B3#14 | https://stratmill.com/research/en/strategies/02a2a207-92d0-4d99-b8cc-1290e262aa22 and https://stratmill.com/research/en/strategies/e832f3a4-4526-49e7-a761-76cf0ead1bc6 (excerpts only; not fetched) | BTC Daily ATR-Compression Range Expansion Breakout Long; BTC Bollinger Band Squeeze Breakout Long-Short | Stratmill | not stated | 2026-12-06 |
| B3#15 | https://tcterminal.io/agents/guides?guide=guide-volatility and https://tcterminal.io/strategies/builtin-quiet-market-breakout (excerpts; pages script-rendered, no text) | Volatility: squeezes and expansion; Quiet Market Breakout, Daily | TC Terminal (trading-terminal vendor) | not stated | 2026-12-06 |
| B3#18 | https://tradingclass.app/patterns/obv-divergence-bull/ (and the Bitcoin page https://tradingclass.app/markets/bitcoin/obv-divergence-bull/, excerpt) | OBV bullish divergence pattern: how often it works, on 1,763 real charts | TradingClass | not stated | 2026-12-06 |
| B3#19 | https://signaltrack.io/strategies/obv-divergence (excerpt; HTTP 503) | OBV Divergence strategy backtest on BTCUSDT 1d, 52 trades | SignalTrack | not stated | 2026-12-06 |
| B3#20 | https://www.coinquant.ai (site root; deep-link URL not captured) | OBV Strategy on Bitcoin: 5 Years of On-Balance Volume Backtest Results | CoinQuant | 2026-08-17 | 2026-12-06 |
| B3#21 | https://thebidandask.com/research/bullish-obv-volume-flow-divergence (excerpt; curl failed, WebFetch timed out) | Bullish OBV (volume-flow) divergence, research record | The Bid & Ask | not stated | 2026-12-06 |
| B3#28 | https://arxiv.org/abs/2610.39458 | Early-Buyer Groups and Fast-Wallet Teams on a Bonding-Curve Launchpad: A Prospective Measurement Study of pump.fun on Solana (abstract page) | Fail Gafarov | 2026-10-29 | 2026-12-06 |
| B3#29 | https://arxiv.org/abs/2607.02795 | Coordinated Sniper Cohorts on Pump.fun (abstract page; header: all numbers withdrawn pending correction) | Arati Uday Kamat | 2026-07-02, v4 2026-10-05 | 2026-12-06 |
| B3#31 | https://madeonsol.com/signals | Signal Scorecard (live, backtested signal efficacy) | MadeOnSol (signal API vendor) | not stated (page: 14-day out-of-sample window, updated 16 h before access) | 2026-12-06 |
| B3#33 | https://signaldesk.tools/case-study | Does copy trading pay? A replay of 6,524 Solana swaps | Signaldesk | not stated (data September 2026) | 2026-12-06 |
| B3#34 | https://www.tokenpost.com/news/investing/35409 | Two-Minute-Delay Solana Copy-Trading Test Loses 41% per Token Across 93 Tokens | TokenPost (Enna Lee) | not stated | 2026-12-06 |
| B3#35 | https://buildrr.tech/blog/test-a-pump-fun-copy-trading-strategy-before-you-risk-sol | Test a pump.fun copy-trading strategy before you risk 1 SOL | Buildrr (sells the Smart Wallet Radar tool) | 2026-11-03 | 2026-12-06 |
| B3#37 | https://romankurnovskii.com/en/blog/pumpfun-copy-trading-feasibility/ | Trading Dynamics & Copy-Trading Feasibility on Pump.fun: A Quantitative Study of Solana Bonding Curves | romankurnovskii (personal blog) | not stated | 2026-12-06 |
| B3#38 | https://anceta.com/research/how-to-check-if-a-memecoin-is-a-rug-pull (and its data.csv) | How to Check if a Memecoin Is a Rug Pull | Anceta Research | 2026-10-31, updated 2026-11-03 | 2026-12-06 |
| B3#39 | https://buildrr.tech/blog/anatomy-of-a-pump-fun-rug | Anatomy of a pump.fun rug: what 1,238 paper trades taught us | Buildrr | 2026-11-06 | 2026-12-06 |
| B3#42 | https://edgoro.com/blog/crypto-scalping-bot-backtest-2160-strategies (unread; HTTP 402 on curl and WebFetch) plus search excerpts of it and of the copy https://hashtagplus.com/post/bkWz7NZA (intro read: 2,160 configurations, "nothing that trades often survived") | Crypto scalping bot backtest: 2,160 strategies vs fees | Edgoro (bot and Pine Script platform); DEV Community post by Walid Koussa via HashtagPLUS | 2026-11-09 | 2026-12-06 |
| B3#43 | https://kruegeralgorithms.com/en/research/vwap-and-indicators-intraday | VWAP, RSI(2), Bollinger and MACD intraday after costs | Krueger Algorithms | not stated (search period 2015 to 2022) | 2026-12-06 |
| B3#46 | https://janorium.com/articles/funding-rate-signal-backtest | Funding as a signal: does it work? A backtest on 20 coins | Janorium | not stated (data to 2026-10-01) | 2026-12-06 |
| B3#48 | https://algolab.co.kr/longshort (excerpt, Korean-language page, not read) | Bitcoin futures bot: short on a sell signal or sit out; 444 settings measured | AlgoLab | not stated (data 2020-02-01 to 2026-10-04) | 2026-12-06 |
| B3#49 | https://github.com/quantsarahz/btcusdt-regime-multistrategy-trading (README) | BTCUSDT Regime Multi-Strategy Trading | quantsarahz (GitHub) | not stated (window 2022 to 2025) | 2026-12-06 |
| B3#53 | https://tradingstrategies.work/dashboard/volatility-insights | Volatility Insights: Strategy Win-Rates by ATR Phase | Backtesting Arena | backfill completed 2026-05-21 | 2026-12-06 |
| B3#54 | https://getregime.com/blog/backtesting-with-regime-data | How to Backtest Crypto Strategies by Market Regime | Regime (data API vendor) | not stated | 2026-12-06 |
| B3#55 | https://targethit.com/learn/regime-filtering and https://www.freyafinance.com/academy/backtesting/volatility-regimes-bot-performance | Regime Filtering: Context Is Everything; Volatility regimes: why your bot wins in chop but loses in trends | TargetHit; Freya (bot-platform academy) | not stated | 2026-12-06 |

## Methods

### M-0011 Trend-and-momentum, long and short (S1)

**Current tested rule (one line, from the block file):** 1h closed bars; long above the previous 48-bar high and EMA100, short mirror; stop 2 ATR, target 3 ATR, 48 h time stop; fill at next open.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0011-T1 | Daily bars instead of 1h, Turtle System 1: 20-day breakout in, opposite 10-day extreme out, no 48 h time stop; average 18 days held | Change from parent: 1h bars → daily bars; 48 h time stop → no time stop | Entry/exit channel lengths 20/10 not 48; 2N stop; 0.1% per fill | B1#36 | MEASURED (Binance spot, BTC 2017-08 to 2026-09, 103 trades) |
| M-0011-T2 | Daily bars, Turtle System 2: 55-day breakout in, opposite 20-day extreme out | Change from parent: 1h bars → daily bars | Channel lengths 55/20 | B1#36 | MEASURED (62 trades; did not beat control at 95th percentile on BTC) |
| M-0011-T3 | Daily bars, long only, buy at next open after a close above the 20-day high, exit on a close below the 10-day low | Change from parent: 1h bars → daily bars | Long only; channel 20/10; stop 2 ATR (B1#37) or none (B1#38) | B1#37, B1#38 | MEASURED (Binance daily, Sep 2017 to Oct 2026 / Mar 2026; 46 and 41 trades) |
| M-0011-T4 | 4h bars instead of 1h, same 20-bar entry and 10-bar exit, signals and fills at close | Change from parent: 1h bars → 4h bars; next-open entry → close entry | Channel 20/10; 2 ATR stop checked at close; fill at close, not next open | B1#39 | MEASURED (Binance spot, 12 months to 2026-11-12; 4h: BTC 65 trades -41.5% after fees) |
| M-0011-T5 | 1h bars with the 20/10 channel (hourly timeframe kept, channel shortened from 48) | Change from parent: next-open entry → close entry | Channel 20/10; fill at close | B1#39 | MEASURED (same 12 months; BTC 254 trades -24.1% after fees) |
| M-0011-T6 | 4h bars: long when the bar's high reaches the 20-bar high, enter at the next bar's open; trailing stop 3 ATR behind the best close instead of a 48 h time stop | Change from parent: 1h bars → 4h bars; 48 h time stop → trailing stop 3 ATR behind the best close (no time stop) | EMA200 and RSI band filters; funding gate on shorts; 3x leverage | B1#40 | MEASURED (BTC perp 2020-01-01 to 2026-10-01: +249.40%, 325 trades; vendor) |
| M-0011-T7 | 1h bars, 20-bar breakout with 1.5 ATR stop and 2R target, no time stop | Change from parent: 48 h time stop → no time stop | Channel 20; stop 1.5 ATR; target 2R; 1% risk; 10x cap | B1#41 | MEASURED (Binance spot, 12 months to 2026-06-01; ETH 389 trades -9.7%, BTC 414 trades -51.1%) |
| M-0011-T8 | Daily bars, ensemble of Donchian lengths 5 to 360 days, long only, trailing stop at channel midpoint, volatility-targeted weight, rebalance only on >20% allocation gaps | Change from parent: 1h bars → daily bars; 48 h time stop → trailing stop at the channel midpoint (no time stop) | Nine lookbacks averaged; volatility sizing; long only | B1#34 | MEASURED (BTC 2015 to 2025-03, CoinMarketCap daily; academic paper) |

### M-0012 Cross-section momentum, weekly (S2)

**Current tested rule (one line, from the block file):** Rank every Sunday 00:00 UTC on daily bars; top 20 by 30-day quote volume; 1-week return; long top quintile; hold 1 week.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0012-T1 | 3-week formation window, hold 1 week (rank day = 7-day blocks from Jan 1) | Change from parent: 1-week formation window → 3-week formation window | Formation 3 weeks, quintiles long-short, universe 1,707 coins (market cap > $1 million) | B1#49 | MEASURED (2014 to 2018; 4.1% per week long-short, before costs; excerpt) |
| M-0012-T2 | 2-week formation window, hold 1 week | Change from parent: 1-week formation window → 2-week formation window | Same as T1 with 2 weeks (3.3% per week) | B1#49 | MEASURED (same; excerpt) |
| M-0012-T3 | 4-week formation window, hold 1 week | Change from parent: 1-week formation window → 4-week formation window | Same with 4 weeks (2.5% per week) | B1#49 | MEASURED (same; excerpt) |
| M-0012-T4 | 3-week lookback in a top-30 universe, rebalanced weekly | Change from parent: 1-week formation window → 3-week formation window | Top 30 by cap, long/short H winners/losers (H 5, 10, 15) | B1#53 | MEASURED (CoinMarketCap 2015 to Jul 2021; best Sharpe 1.66 train / 1.69 test) |

### M-0013 S1 short-only

**Current tested rule (one line, from the block file):** S1 with only the short side.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0013-T1 | Daily bars, short on a close below the 20-day low, cover above the 10-day high | Change from parent: 1h bars → daily bars | Channel 20/10; run inside a long+short rule (no short-only figure) | B1#37 | MEASURED (BTC 2017 to 2026; adding shorts lowered return) |
| M-0013-T2 | Daily bars, Turtle short leg (System 1 20/10 and System 2 55/20) | Change from parent: 1h bars → daily bars | 2N stop; short assumed at same price | B1#36 | MEASURED (52 and 29 short trades; +6.4 R and +6.9 R at 1 unit) |
| M-0013-T3 | 4h bars, short at next open when the 4h low reaches the 20-bar low, trailing 3 ATR, take profit 3R | Change from parent: 1h bars → 4h bars; 48 h time stop → trailing stop 3 ATR, take profit 3R (no time stop) | EMA200, RSI 20 to 38, funding gate | B1#40 | MEASURED (Binance perps; in-sample for seen coins) |

### M-0014 S1, skip small targets

**Current tested rule (one line, from the block file):** S1 skipping trades whose target is smaller than 3x the fee.

**Timing variants:** no source-backed timing variant. The published cost filters change which trades are taken, not when (B1#45, B1#46 and B1#34 rebalance threshold).

### M-0015 S1, wider target, longer hold

**Current tested rule (one line, from the block file):** S1 with a wider profit target and a longer hold.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0015-T1 | Daily bars, no fixed target and no time stop: exit on the opposite channel (10-day or 20-day); average hold 18 days (System 1) and 29 days (System 2) | Change from parent: 1h bars → daily bars; 48 h time stop → no time stop (exit on the opposite channel) | Channel exits 10/20; 2N stop | B1#36 | MEASURED |
| M-0015-T2 | 4h bars, trailing stop 3 ATR (BTC) or 5 ATR (alt version) behind the best close instead of a 48 h time stop | Change from parent: 1h bars → 4h bars; 48 h time stop → trailing stop 3 ATR (BTC) or 5 ATR (alts) | EMA200/RSI entry filters | B1#40 | MEASURED (in-sample; 5 ATR beat 3 ATR on all 23 seen coins, not BTC) |
| M-0015-T3 | Daily bars, stop set to the Donchian midpoint each day (never moves down), look-back 5 to 360 days | Change from parent: 1h bars → daily bars; 48 h time stop → daily midpoint trailing stop (no time stop) | Midpoint trail; vol-targeted size | B1#34 | MEASURED (5 to 30 day look-backs had the best risk-adjusted returns before costs) |
| M-0015-T4 | Daily bars, stay long while price is above the 22-period high minus 3 ATR (Chandelier 22/3) | Change from parent: 1h bars → daily bars; 48 h time stop → Chandelier 22/3 exit (no time stop) | Chandelier exit replaces the target | B1#47, B1#48 | MEASURED (excerpts only; BTC +8.7% a year vs +20.1% holding since the ETFs, before exchange fees) |

### M-0016 S1, fee cap

**Current tested rule (one line, from the block file):** S1 with trade size capped so the fee is at most 0.1% of the account.

**Timing variants:** no source-backed timing variant. Size caps (B1#36, B1#40, B1#41, B1#34) are sizing, not timing.

### M-0017 S2, ranked every other Sunday

**Current tested rule (one line, from the block file):** S2 ranked every other Sunday (biweekly).

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0017-T1 | Weekly rebalance instead of every other week (7-day blocks from Jan 1) | Change from parent: rebalance every other Sunday → rebalance every week | None: same rule, shorter cadence | B1#49, B1#53, B1#52 | MEASURED (weekly rebalance in all three; no source runs biweekly) |
| M-0017-T2 | Monthly rebalance at month end for an equal-weight top-N trend portfolio | Change from parent: rebalance every other Sunday → rebalance at month end | Each coin runs its own Donchian ensemble, not a momentum ranking | B1#34 | MEASURED |
| M-0017-T3 | Formation 1, 2, 3 or 4 weeks with the same weekly hold | Change from parent: rank every other Sunday, 1-week formation → formation of 1, 2, 3 or 4 weeks with a weekly hold | Lookback length | B1#49, B1#53 | MEASURED (2.7%, 3.3%, 4.1%, 2.5% per week at 1 to 4 weeks) |

### M-0018 Short-only plus skip small targets

**Current tested rule (one line, from the block file):** Combines S1 short-only and skip-small-targets.

**Timing variants:** no source-backed timing variant. No source combines the two; the short-side timing rows are under M-0013 and none of the cost-filter rows changes timing.

### M-0019 Winter phi on 4-hour bars

**Current tested rule (one line, from the block file):** 4h bars, FFT window 128 closes, 12-bar forecast, phi flag plus sine direction, stop 2 ATR, target 3 ATR, time stop 30 bars.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0019-T1 | Forecast horizon 14 bars instead of 12 (DFT length 128, 8 harmonics) | Change from parent: 12-bar forecast horizon → 14-bar forecast horizon | Direction from 8 harmonics | B2#30 | CLAIM (author says results are sensitive; no result shown) |
| M-0019-T2 | Longer windows: 540 or 1,080 4h closes (90 or 180 days) in a four-window vote | Change from parent: FFT window of 128 4h closes → window of 540 or 1,080 4h closes (90 or 180 days) | Majority vote of four windows | B2#29 | CLAIM (no live track record yet) |
| M-0019-T3 | Enter at the next bar's open after the flag | Change from parent: fill at the open of the first 1h bar after the signal → fill at the next 4h bar's open | None | B2#35 | CLAIM (vendor sends signals after the close) |

### M-0020 Winter phi on daily bars

**Current tested rule (one line, from the block file):** Daily bars, FFT window 128, horizon 10, same flag and exits, time stop 20 bars.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0020-T1 | Window 90 daily closes, 14-day projection | Change from parent: window of 128 daily closes, 10-bar forecast → window of 90 daily closes, 14-day forecast | Top 10 harmonics plus trend | B2#28 | MEASURED (vendor direction accuracy 49.2% at 24 h, n not stated) |
| M-0020-T2 | Exit after half the dominant cycle length (average hold 17 days) with a 5% stop instead of a fixed 20-bar time stop | Change from parent: 20-bar time stop → exit after half the dominant cycle (about 17 days) with a 5% stop | 5% stop | B2#35, B2#36 | CLAIM (vendor; B2#36 results are SIM/SCREENSHOT on US stocks, not an edge) |
| M-0020-T3 | Enter at next day's open after the signal | Change from parent: fill at the first 1h open after the daily signal → fill at the next day's open | 3% minimum target | B2#36 | SIM/SCREENSHOT (vendor hypothetical) |
| M-0020-T4 | Calendar-month windows of 91, 183, 274, 365 daily closes | Change from parent: window of 128 daily closes → window of 91, 183, 274 or 365 daily closes | Window length only | B2#37 | CLAIM (no result) |

### M-0021 Winter phi on weekly bars

**Current tested rule (one line, from the block file):** Weekly bars, window 64 closes, horizon 4, time stop 8 weeks.

**Timing variants:** no source-backed timing variant. No source runs a spectrum or phi rule on weekly crypto bars (B2 file: conversions only).

### M-0022 Turns at phi-spaced times

**Current tested rule (one line, from the block file):** ATR zigzag swings; projected turn windows at 0.618, 1.0, 1.618, 2.618 x the leg's duration; long when price turns up inside a window.

**Timing variants:** no source-backed timing variant. B2#15 is a daily-bar pre-registered ratio study that reached no verdict; no source runs trades on time projections.

### M-0023 Phi spacing between swings

**Current tested rule (one line, from the block file):** Swing-ratio match (size and time) at confirmation; long at the close of the confirming bar.

**Timing variants:** no source-backed timing variant. No source gives an entry or exit timing for swing-ratio rules.

### M-0024 Phi flag plus 0.618 / 1.618 price levels

**Current tested rule (one line, from the block file):** 4h bars; phi flag within the last 12 bars plus a limit entry at 0.618 / 1.618 below the leg's high.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0024-T1 | Trade the reaction on a 15-minute chart while zones come from 1h and higher; 24 h hold | Change from parent: 4h bars, 3×D / 30-bar time stop → 15-minute entry chart, 24 h hold | Multi-timeframe confluence and VWAP filter | B2#12 | MEASURED (Bybit BTC/ETH/SOL, falling year 2025-10-08 to 2026-10-08 and the year before; best setting did not hold in the other year) |
| M-0024-T2 | Entry at the first 15-minute candle that trades into the zone and closes back above it (confirmation close) instead of a blind limit | Change from parent: blind limit fill on 4h / 1h → confirmation close on the first 15-minute candle that closes back above the zone | Zone 0.618 to 0.65; 0.786 void; target 2R | B2#5 | CLAIM (pre-registered rules, no result) |

### M-0025 Nested phi cycles on several timeframes

**Current tested rule (one line, from the block file):** Round-2 spectrum on 4h, 1d, 1w windows; all three forecasts up; periods in phi powers.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0025-T1 | Higher-timeframe filter on a lower-timeframe entry: daily trend agrees with the hourly entry; exit at the first negative hourly candle | Change from parent: 4h entry, ATR stop/target and 30-bar time stop → hourly entry with a daily trend filter; exit at the first negative hourly candle | MACD(12,26,9) cross entry, no phi | B2#32 | MEASURED (BTC/USD Gemini Dec 2018 to Nov 2025; with D1 filter and trailing exit Sharpe 1.07; costs not stated) |
| M-0025-T2 | Daily, weekly and monthly alignment score sets size 100% / 50% / 25% / 0% | Change from parent: 4h, daily and weekly nested check → daily, weekly and monthly alignment (size 100%/50%/25%/0%) | EMA/RSI/MACD/ADX score, no phi | B2#33 | SIM/SCREENSHOT (page prints hard-coded numbers) |

### M-0026 Winter cycle rules (FFT cycle forecast family)

**Current tested rule (one line, from the block file):** Daily bars; 200-day or 91/183/274/365-day windows; top cycle strong; trade the smooth wave's direction; exit after half or one full cycle plus 5% stop.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0026-T1 | Four windows 30/60/90/180 days (1h bars for 30 and 60, 4h bars for 90 and 180) with a majority vote | Change from parent: daily bars, 200-day or 91/183/274/365-day windows → four windows of 30/60/90/180 days (1h bars for 30 and 60, 4h bars for 90 and 180) | Ensemble vote and average target price | B2#29 | CLAIM |
| M-0026-T2 | Exit at the extrapolated wave's own target price instead of a half-cycle clock | Change from parent: exit after half or one full cycle plus a 5% stop → exit at the wave's target price | Target price exit | B2#35 | CLAIM |
| M-0026-T3 | Enter at next day's open, signals only with at least 3% potential, hold to target, 5% stop or expiry date | Change from parent: fill at the first 1h open after the signal; exit after half or one full cycle plus a 5% stop → fill at the next day's open; hold to target, 5% stop or expiry date | 3% minimum target | B2#36 | SIM/SCREENSHOT (vendor hypothetical) |

### M-0030 Phi / Fibonacci levels (Dec 3 pre-registered test)

**Current tested rule (one line, from the block file):** Bounce-rate tests at Fibonacci levels vs random levels on BTC, ETH, SOL; limit at 0.618, stop 0.786, target B.

**Timing variants:** no source-backed timing variant. Source variants differ in outcome definitions and swing detection, not in buy or sell timing (B2#6, B2#7, B2#8).

### M-0035 61.8% retracement bounce, 4-hour

**Current tested rule (one line, from the block file):** ATR zigzag on 4h; limit buy at 0.618, stop 0.806, target B, expiry 3 x D bars, time stop 30 bars.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0035-T1 | Time exit after 15 days (90 4h bars) | Change from parent: expiry 3×D bars, time stop 30 bars → time exit after 15 days (90 4h bars) | Level 0.382, trend and impulse conditions | B2#4 | MEASURED (40 Binance perps 2020 to Nov 2026, 0.1% fees; 755 4h trades, PF 1.56 vs random 1.02) |
| M-0035-T2 | Hold limit 48, 120 or 480 bars | Change from parent: expiry 3×D bars, time stop 30 bars → hold limit of 48, 120 or 480 bars | SMC zone 50% to 61.8%/70.5% after a structure break | B2#11 | MEASURED (432 versions; 6% profitable after costs on crypto) |
| M-0035-T3 | Confirmation close entry (first 15-minute candle closing back above the pocket) instead of a blind limit | Change from parent: blind limit on 4h bars → confirmation close on the first 15-minute candle that closes back above the pocket | Golden pocket 0.618 to 0.65; target 2R | B2#5 | CLAIM (no result) |
| M-0035-T4 | Timeframe grid 15m, 1h, 4h, 1d for the same zone rule | Change from parent: 4h bars → 15-minute, 1h, 4h or daily bars | Rule as in B2#11 | B2#11 | MEASURED (6% of crypto versions profitable after costs; best version 15m, 1,053 trades, +0.005 R per trade) |

### M-0036 61.8% retracement bounce, daily

**Current tested rule (one line, from the block file):** Same rule on daily bars, time stop 20 bars.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0036-T1 | Daily bars with a limit at 0.382, trend and impulse conditions | Change from parent: time stop 20 bars, expiry 3×D → time exit after 15 days | Level 0.382; 50-day average condition | B2#4 | MEASURED (588 daily trades, PF 1.33 vs random 0.90) |
| M-0036-T2 | Daily timeframe in the 432-version grid, hold 48/120/480 bars | Change from parent: time stop 20 bars, expiry 3×D → hold limit of 48, 120 or 480 bars | SMC rule | B2#11 | MEASURED |
| M-0036-T3 | Daily BTC: buy at 61.8%, sell at the prior high or at 161.8%; BTC on Kraken prices | Change from parent: time stop 20 bars, expiry 3×D → no time stop (exit at the prior high or the 161.8% extension) | Stop 78.6%; 8 trades since 2016 | B2#3 | MEASURED (before fees; bar size not stated on the page read) |

### M-0037 61.8% retracement bounce, weekly

**Current tested rule (one line, from the block file):** Same rule on weekly bars, time stop 8 bars.

**Timing variants:** no source-backed timing variant. No source runs a Fibonacci retracement entry on weekly crypto bars.

### M-0038 Fibonacci Kraken alt swings

**Current tested rule (one line, from the block file):** The 0.618 bounce rule run on Kraken BTC, ETH, SOL with three swing definitions.

**Timing variants:** no source-backed timing variant. Source variants add coins (B2#14, B2#4, B2#11, B2#2) but no new timing; the timing rows for the same rule are under M-0035 and M-0036.

### M-0039 Round-number levels

**Current tested rule (one line, from the block file):** Hourly bounce at round-number levels; bounce = 0.5 ATR back before 0.5 ATR through within 24 bars.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0039-T1 | Daily candles: touch = first close within +/-1% of the level; bounce = close returns to the same side | Change from parent: 1h bars, bounce window 24 hours → daily bars, bounce = close returns to the same side (no 24-bar clock) | Zone and outcome definition | B2#17 | MEASURED (BTC daily 2014-09-17 to 2026-10-01; 155 touches, bounce 65.2% vs 61.2% to 61.9% at offset levels; touches, not trades) |
| M-0039-T2 | Outcome window 5 days: held = no close more than 2% through the level within 5 days | Change from parent: bounce window of 24 hourly bars → held-level window of 5 days | Held-level outcome | B2#18 | MEASURED (floors held 37% vs 38% at control levels) |
| M-0039-T3 | Outcome window 30 days: close 2% away then trade back, open tests dropped after 30 days | Change from parent: bounce window of 24 hourly bars → outcome window of 30 days | Outcome definition | B2#19 | MEASURED (4,331 round-level tests; no round-number advantage) |
| M-0039-T4 | Breakout trade at round numbers on BTC (bar size and exit not stated); weekly floor pivot, long above the pivot | Change from parent: 1h bounce within 24 bars → breakout trade (exit not stated), or weekly floor-pivot rule, long above the pivot | Rule detail not stated on the page | B2#20 | MEASURED (before fees; round-number breakouts since 2016 +23.4% a year vs holding +61.5%) |

### M-0040 Volume-and-range burst, 4-hour

**Current tested rule (one line, from the block file):** Volume at least 3x and range at least 2x the 42-bar median with green close; long next open; stop 2 ATR, target 3 ATR; max hold 30 bars.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0040-T1 | Daily bars, volume at least 2.5x the 20-period average, enter next open, hold up to 8 candles | Change from parent: 4h bars, max hold 30 bars → daily bars, hold up to 8 candles | Volume only; target 2.2R; stop at pattern extreme | B3#1 | MEASURED (Binance BTC/ETH/SOL/BNB 2018 to Jun 2026; daily 59.1% on 505, gross of costs) |
| M-0040-T2 | Hold cap 8 candles instead of 30 | Change from parent: max hold 30 bars → hold cap of 8 candles | Volume only 2.5x; 2.2R target | B3#1 | MEASURED (4h slice 53.8% on 619; gross) |
| M-0040-T3 | Same-hour volume baseline: compare with the average volume of the same hour over the prior 240 bars | Change from parent: volume baseline of the prior 42-bar median → same-hour average over the prior 240 bars | Baseline type; close above 20-bar high; -6% stop | B3#4 | MEASURED (BTCUSDT 4h 2020-01-01 to 2026-11-01; costs in; 2x row +107% on 83 trades vs +151% with no volume rule) |
| M-0040-T4 | 15-minute bars aggregated from 1-minute data, long and short | Change from parent: 4h bars, max hold 30 bars → 15-minute bars | Break of 20-bar high/low; 1.5 ATR stop; 2R target | B3#8 | MEASURED (2025-06-01 to 2026-06-01; ETH -75.6%, BTC -97.0%) |
| M-0040-T5 | 5-minute bars, 8-hour cap, long at the close | Change from parent: 4h bars, fill at next open, max hold 30 bars → 5-minute bars, fill at the close, 8-hour cap | Volume 4x of 72 bars, +0.4% candle; stop -1.5%, target +3% | B3#2 | MEASURED (n = 1,988, PF 0.82, t = -4.0) |

### M-0041 Volume-and-range burst, daily

**Current tested rule (one line, from the block file):** Same BURST rule on daily bars, L = 30, max hold 20 bars.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0041-T1 | 4h bars instead of daily | Change from parent: daily bars → 4h bars | Volume only 2.5x, 2.2R target | B3#1 | MEASURED (53.8% on 619; gross) |
| M-0041-T2 | Forward-move study: measure the next 10 days after a high-volume daily breakout, no stop or target | Change from parent: max hold 20 bars with a 2/3 ATR stop and target → measure the next 10 days, no stop or target | Volume 1.5x median 20 days | B3#5 | MEASURED (10 Binance perps 2019-09-08 to 2026-10-19; +9.15% average on 844 vs +5.26%; fades after 2022; no costs) |
| M-0041-T3 | Daily bars with a 2x volume rule | Change from parent: exit at 2 ATR stop, 3 ATR target or 20-bar max hold → exit on a close below the 10-bar low | Close above 20-bar high; exit below 10-bar low | B3#4 | MEASURED (+12% on 9 trades) |

### M-0042 Pulse as a skip filter on S1

**Current tested rule (one line, from the block file):** An S1 entry is vetoed when any of the last 3 closed 4h bars was a BURST.

**Timing variants:** no source-backed timing variant. Published rules run the opposite polarity (keep a high-volume breakout) on the same bar or same-hour baseline; none changes the veto window (B3#4, B3#5, B3#6).

### M-0043 Volume spike while price holds

**Current tested rule (one line, from the block file):** Volume at least 5x with a close change of at most 0.5 ATR; long; stop 2 ATR, target 3 ATR.

**Timing variants:** no source-backed timing variant. No published measured version of the quiet-price rule (B3 file).

### M-0044 Quiet then loud

**Current tested rule (one line, from the block file):** Quiet window Q = 6 bars (4h) or 5 (daily) then LOUD green bar above the Q-bar high; long; stop 2 ATR, target 3 ATR.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0044-T1 | Long on a break above the narrowest-range day of 7 and hold 10 days | Change from parent: quiet window of 6 4h bars or 5 daily bars, ATR stop/target, max hold 30 or 20 → NR7 on daily bars, hold 10 days | NR7 quiet measure | B3#12 | MEASURED (BTC daily, before fees; +21.2% a year since the ETFs, 12 round trips) |
| M-0044-T2 | Daily breakouts only when ATR% is in the bottom part of its last six months | Change from parent: quiet window of 5 daily bars (or 6 4h bars) → daily breakouts only when ATR% is in the bottom part of its last six months | ATR% quiet measure | B3#15 | MEASURED (platform excerpt; out-of-sample PF 2.1 on 36 trades; 4h squeezes thin) |
| M-0044-T3 | Bollinger squeeze then breakout, BTC daily, long and short | Change from parent: 4h or daily quiet-then-loud, ATR stop/target → daily squeeze-then-breakout (hold not stated) | Squeeze quiet measure | B3#14 | MEASURED (platform excerpt; condition fired 18 times; abandoned) |

### M-0045 Volume divergence

**Current tested rule (one line, from the block file):** New price low on low volume; long; stop 2 ATR, target 3 ATR; max hold 30 or 20.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0045-T1 | Confirmation candle 3 to 8 candles after the second low; 12-candle window | Change from parent: enter on the divergence bar, max hold 30 or 20 bars → wait for a confirmation candle 3 to 8 candles after the second low; 12-candle window | OBV divergence; target 1.5 ATR, stop 1 ATR | B3#18 | MEASURED (1,763 charts; crypto 34% target first, 55% stop first; no costs) |
| M-0045-T2 | 30-bar exit on 4h or daily bars | Change from parent: max hold 30 bars (4h) or 20 bars (daily) → 30-bar exit on 4h or daily bars | OBV pivots 5/5; stop 0.5 ATR; 2R | B3#19 | MEASURED (platform excerpt; BTC 1d 52 trades PF 0.779; 4h 229 trades +75.30%) |
| M-0045-T3 | Daily bars: exit when the close crosses below SMA(50) | Change from parent: 4h or daily, ATR stop/target, max hold 30 or 20 → daily bars, exit when the close crosses below SMA(50) | OBV above SMA(20) and close above SMA(50) | B3#20 | MEASURED (Jan 2021 to Aug 2026: +57.27% on 36 trades; fees included) |
| M-0045-T4 | Measure 20-day and 40-day forward edges after a divergence | Change from parent: ATR stop/target, max hold 30 or 20 bars → 20-day and 40-day forward-move windows (event study, no trade exit) | Event study | B3#21 | MEASURED (excerpt; 9,013 events; +4.8% and +4.5%; verdict rejected) |

### M-0051 Unique-wallet growth

**Current tested rule (one line, from the block file):** Raw and cluster-adjusted unique buyers in the first 15 minutes of a token's life as an entry signal.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0051-T1 | Count buyers in the first 20 seconds instead of 15 minutes | Change from parent: first-15-minute buyer window → first-20-second buyer window | Recycled-buyer count among the top 20 early buyers | B3#31 | MEASURED (vendor 14-day out-of-sample; P(runner) 46% vs base 39% with 3+ recycled buyers) |
| M-0051-T2 | Signal window runs until the bonding curve holds 20 SOL | Change from parent: first-15-minute window → window until the bonding curve holds 20 SOL | Fast-wallet pool size | B3#28 | MEASURED (66-page preprint; 2- to 4-fold higher chance of reaching 20 SOL; no information beyond early curve state) |
| M-0051-T3 | First-30-minute buyer window | Change from parent: first-15-minute window → first-30-minute buyer window | Persistent wallet cohorts | B3#29 | MEASURED, withdrawn by its author (do not use its figures) |

### M-0065 Smart-money copying

**Current tested rule (one line, from the block file):** Long when at least 2 smart wallets each net-bought at least $200 in the last 3,600 s; stop 2 ATR on 1h.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0065-T1 | Copy delay 0, 0.5, 1, 5, 30 or 60 seconds | Change from parent: enter when the 3,600 s signal is met (no added copy delay) → enter after a copy delay of 0, 0.5, 1, 5, 30 or 60 seconds | Replay of 3 Solana wallets; 0.25% fee, 1% slippage | B3#33 | MEASURED (pilot; follower lost in all 48 scenarios with costs) |
| M-0065-T2 | Enter 2 minutes after a large wallet cluster buys | Change from parent: enter when the 3,600 s signal is met → enter 2 minutes after a large wallet cluster buys | Clusters of 450 to 2,000 wallets; pump.fun | B3#34 | MEASURED (journalist summary; -41% per token, median -95%) |
| M-0065-T3 | Exit on the first of: wallet exit, x2, -30%, or 30 minutes | Change from parent: 2 ATR stop on 1h (no time exit) → exit on the first of: the wallet's exit, x2, −30%, or 30 minutes | Top 50 wallets by copy profit | B3#35 | CLAIM (rules; no result shown) |
| M-0065-T4 | Entry shortly after $10k market cap; exit at x1.5, -30% or after 1 hour | Change from parent: enter on the 3,600 s wallet signal, 2 ATR stop → enter shortly after a $10k market cap, exit at x1.5, −30% or after 1 hour | Creator-history gate | B3#39 | MEASURED (vendor paper-trade engine; no other launch in 3 days won 42% vs 31%) |
| M-0065-T5 | Latency simulation: 0.5 s, 1.0 s, 5.0 s | Change from parent: enter when the 3,600 s signal is met (no added latency) → enter after 0.5 s, 1.0 s or 5.0 s of latency | Top 50 profitable leader wallets; gas, tip, 1% curve fee | B3#37 | SIM/SCREENSHOT (personal blog simulation; win rate 46%, 28%, 4%) |

### M-0066 Rug-dev graveyard

**Current tested rule (one line, from the block file):** Flag a token if its deployer has at least 3 prior high-risk tokens.

**Timing variants:** no source-backed timing variant. Published rug figures are lookback and labelling windows for a filter (B3#38 80%-below-peak at 30 s to 10 min), not buy or sell timing.

### M-0074 Clean creator history

**Current tested rule (one line, from the block file):** Allow a token only when its creator has a clean history.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0074-T1 | Creator lookback of 3 days: no other launch in the previous 3 days | Change from parent: 24-hour label delay, all-history clean record (k = 2 priors, none high-risk) → lookback of 3 days (no other launch in the previous 3 days) | Entry after $10k market cap; exit x1.5, -30% or 1 hour | B3#39 | MEASURED (vendor; won 42% vs 31% for serial creators) |
| M-0074-T2 | Creator lookback of 1 day: fewer than 20 other launches | Change from parent: 24-hour label delay, all-history clean record → lookback of 1 day (fewer than 20 other launches) | Screen only | B3#38 | MEASURED (vendor data write-up; 12.8% rugged vs 46.3%) |

### M-0075 Low-fee 1-minute scalping

**Current tested rule (one line, from the block file):** Coinbase 1-minute signals (momentum, mean reversion, pulse) with time exits at 1/3/5/15 minutes or a bracket.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0075-T1 | 15-minute candles, 45-minute hold | Change from parent: 1-minute bars, time exits at 1/3/5/15 minutes or a 15-minute bracket → 15-minute candles, 45-minute hold | Indicator suite (RSI, Bollinger, EMA, MACD, Donchian) | B3#43 | MEASURED (CFD data 2015 to 2022, costs in; 40 of 5,760 tests reach t >= 2; Bitcoin only) |
| M-0075-T2 | 1-hour candles, hold to the end of the day | Change from parent: 1-minute bars, time exits at 1/3/5/15 minutes → 1-hour candles, hold to the end of the day | Stochastic cross down then long | B3#43 | MEASURED (+49.1 bps on 1,026 trades, t = 3.70; Bitcoin 2017 to 2022) |
| M-0075-T3 | 15-minute bars from 1-minute data, bracket 1.5 ATR / 2R | Change from parent: 1-minute bars, 1.0R/1.5R bracket or 15-minute max hold → 15-minute bars, 1.5 ATR stop and 2R target | Volume breakout | B3#8 | MEASURED (every market negative) |
| M-0075-T4 | Timeframes 1, 3, 5, 15 minutes built from 1-minute data | Change from parent: 1-minute bars (exits at 1/3/5/15 minutes) → timeframes of 1, 3, 5 or 15 minutes built from 1-minute data | 2,160 configurations | B3#42 | MEASURED (excerpt; page unread, HTTP 402; none beat fees) |

### M-0078 Shorts allowed (existing rules with shorts)

**Current tested rule (one line, from the block file):** Existing rules with shorts allowed; funding charged; Kraken costs.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0078-T1 | Fixed 7-day hold (42 4h bars) after hot funding | Change from parent: underlying rule's own exit → fixed 7-day hold after hot funding | Funding above 0.05% per 8 h as trigger | B3#46 | MEASURED (20 Binance perps 2020 to 2026-10-01; trading table not extracted) |
| M-0078-T2 | Flip to short on a sell signal vs rest in cash, 4h candles | Change from parent: underlying rule timeframe → 4h candles (flip to short on a sell signal vs rest in cash) | Supertrend ATR 10 x 3 | B3#48 | MEASURED (excerpt; result not read) |
| M-0078-T3 | Daily 20-day breakdown short, cover above the 10-day high | Change from parent: underlying rule timeframe → daily bars (20-day breakdown, cover above the 10-day high) | Donchian short | B1#37 | MEASURED (BTC 2017 to 2026) |

### M-0082 Four-mood regime switching

**Current tested rule (one line, from the block file):** CALM trend-follow, RANGING mean-revert, NERVOUS half size, FREE FALL no new trades; label changes after 3 bars agree.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0082-T1 | Minimum holding 168 bars of 15 minutes; regime must persist 3 bars; one-bar position lag | Change from parent: label changes after 3 bars agree (no 168-bar minimum hold, no one-bar lag stated) → minimum holding 168 bars of 15 minutes, 3-bar persistence, one-bar position lag | R1 to R4 table | B3#49 | MEASURED (BTCUSDT 2022 to 2025; 68.80% vs holding 89.07%) |
| M-0082-T2 | Daily classification with an ATR(14) vs 200-day median phase | Change from parent: team check on its own bars → daily classification | ATR phases | B3#53 | CLAIM (rule; tables not read) |
| M-0082-T3 | Reclassify only on a supermajority of 4 signals; accept a 2-day detection lag | Change from parent: reclassify after 3 bars agree → reclassify only on a 4-signal supermajority, with a 2-day detection lag | Voting detector | B3#54, B3#55 | CLAIM (vendor guidance; no data) |
| M-0082-T4 | Regime stable for X days before switching | Change from parent: reclassify after 3 bars agree → regime must be stable for X days before switching | 200-day MA slope and ATR percentile | B3#55 | CLAIM |

### M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour)

**Current tested rule (one line, from the block file):** 200-day FFT; flag on top-3-bin power share at or above the 80th percentile; trade the forecast direction; exit at t + half cycle days (5 to 50); pilot entered at the close of day t.

| Label | Timing change | Change from parent | Other differences (not timing) | Source | Evidence |
|---|---|---|---|---|---|
| M-0120-T1 | Enter at the next day's open after the flag instead of the close of day t | Change from parent: close entry → next-open entry | None | B2#35 | CLAIM (vendor sends signals after the close) |
| M-0120-T2 | Window 90 daily closes with a 14-day projection | Change from parent: 200-day window, exit at t + half cycle (5 to 50 days) → 90-day window with a 14-day projection | Top 10 harmonics plus trend | B2#28 | MEASURED (vendor direction accuracy 49.2% at 24 h, n not stated) |

## T-label counts

| Method | T-labels |
|---|---:|
| M-0011 | 8 |
| M-0012 | 4 |
| M-0013 | 3 |
| M-0014 | 0 (no source-backed timing variant) |
| M-0015 | 4 |
| M-0016 | 0 (no source-backed timing variant) |
| M-0017 | 3 |
| M-0018 | 0 (no source-backed timing variant) |
| M-0019 | 3 |
| M-0020 | 4 |
| M-0021 | 0 (no source-backed timing variant) |
| M-0022 | 0 (no source-backed timing variant) |
| M-0023 | 0 (no source-backed timing variant) |
| M-0024 | 2 |
| M-0025 | 2 |
| M-0026 | 3 |
| M-0030 | 0 (no source-backed timing variant) |
| M-0035 | 4 |
| M-0036 | 3 |
| M-0037 | 0 (no source-backed timing variant) |
| M-0038 | 0 (no source-backed timing variant) |
| M-0039 | 4 |
| M-0040 | 5 |
| M-0041 | 3 |
| M-0042 | 0 (no source-backed timing variant) |
| M-0043 | 0 (no source-backed timing variant) |
| M-0044 | 3 |
| M-0045 | 4 |
| M-0051 | 3 |
| M-0065 | 5 |
| M-0066 | 0 (no source-backed timing variant) |
| M-0074 | 2 |
| M-0075 | 4 |
| M-0078 | 3 |
| M-0082 | 4 |
| M-0120 | 2 |

Total: 85 T-labels across 24 methods; 12 methods with no source-backed timing variant.

## Firecrawl log

None used in this pass. Running total stays 3 of the 60-credit cap (single-page scrape only).

## Coverage notes and gaps

- Many source rows change other things along with the timing (channel length, level, filter). The 'Other differences' column marks them; a strict timing-only test should keep the team's rule and change only the timing column.
- Timing rows that change the candle timeframe often come from different venues (Binance, Bybit, OKX, BloFin, CFD feeds). They are background, not results on the team's Coinbase/Kraken data.
- Several timing rows are measurement windows in a study, not trade timings (the round-number outcome windows, the 10-day and 20-day forward moves, the first-20-second buyer window). They are labelled as such in the row.
- Rows backed by excerpts, vendor claims or simulations are tagged CLAIM or SIM/SCREENSHOT; the Backtester should not treat them as evidence of an edge.
- The phi, spectrum and Fibonacci families have almost no measured timing variants; most rows are CLAIM.
- The rule for volume, wallet and copy-trading methods that need on-chain or order-book data is not testable on the team's ten-year Coinbase/Kraken set (not measured).
- No new web research was done for this pass, so timing variants that exist only on pages not already in the block files were not looked for (not measured).

**Next block starts at: none (no further tested methods remain in the catalog after block 4).**
