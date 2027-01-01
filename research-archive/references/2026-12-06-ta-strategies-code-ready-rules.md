# Technical-analysis fold-in: code-ready rules for the classic chart strategies (M-0125 to M-0141 and seven idea-level entries)

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


Written 2026-12-06 (America/Denver, MST) by the Crypto Researcher for Lead Brain and the Backtester. Job from the Owner via Lead Brain: take the untested, descriptive TA entries in `references/2026-12-06-technical-analysis-strategies.md` and turn the top picks into rules a backtest engine can run, with the different settings sources use, what has been measured, and the control each one needs. Research only; nothing here is cleared for real money. Wording is descriptive.

**How to read this file.** Sources come first (numbered S1 to S60, plus the earlier block files as B1# and B2#). Part A has five strategies with a full code-ready rule, a grid, data needs, a ten-year data check, a matched control, and a table of source variants. Part B has seven idea-level entries, each with source variants and one default rule. Evidence tags are on every variant row:
- **MEASURED**: a test with stated data and rules (who ran it is named; platform, vendor and hobby-site tests are still measured only as far as the page states).
- **CLAIM**: a statement without a stated sample or rule, or numbers that cannot be reproduced from the page.
- **SIM-SCREENSHOT**: a platform strategy-tester screenshot or a hard-coded demo; shown as printed, with the missing costs and sizing named.
- **NOT MEASURED**: nothing found.
"(excerpt)" means only a search excerpt was read. Hype and pump signs are stated as plain facts next to the source (marketplaces that sell strategies, courses, and token-launch pages are flagged).

**Team engine conventions assumed** (from the round-2 prereg and earlier blocks; the Backtester should confirm): closed bars only; signals decided on a closed bar and filled at the next bar's open (daily and weekly rules) or the next 1h open (4h rules); ATR14 Wilder; one position per coin; 0.5% equity risk per trade; Kraken-primary costs of at least 1.60% round trip; Holm and DSR gates; placebo and random-entry controls; ten-year window 2017-01-01 to 2027-01-01 (the Owner's rule). New parameters below are marked **(proposal)** when a source does not state them.

**Data check (done on the box, `raw/history10y/`).** Coinbase candles, UTC-aligned. BTC daily from 2015-07-20 and ETH daily from 2016-05-18 (both enter the window at 2017-01-01); BTC and ETH hourly from 2016-12-01; 4h bars are built from four 1h bars; weekly bars are built from daily bars with the week opening Monday 00:00 UTC (proposal). Volume is Coinbase's own (one venue); placeholder bars (o=h=l=c, v=0) are flagged and must be excluded from volume rules. SOL starts 2021-06-17 (not ten years). Funding, open-interest and liquidation history are not in the set.

## Sources (numbered; all accessed 2026-12-06)

| # | URL | Title | Publisher / author | Publication date |
|---|---|---|---|---|
| S1 | https://godric.io/trendlines-bitcoin-backtest | Do trendline breakouts work on bitcoin? | Godric | data through 2026-10-31 |
| S2 | https://godric.io/the-bench | The Bench (cards: trendline breakouts, MACD cross, moving-average crosses, short trend rules) | Godric | data through 2026-10-31 |
| S3 | https://godric.io/bitcoin-trading-strategies-tested | The Graveyard: bitcoin strategies tested (cards: RSI, Bollinger, Ichimoku, trend indicators, volume, extreme days, support and resistance, patterns, Wyckoff spring) | Godric | data through 2026-10-31 |
| S4 | https://godric.io/ichimoku-bitcoin-backtest | Does the Ichimoku cloud work on bitcoin? | Godric | data through 2026-10-31 |
| S5 | https://godric.io/trend-bots-bitcoin-backtest | Do trend-following bots work on bitcoin? | Godric | data through 2026-10-31 |
| S6 | http://smart-lab.ru/blog/1335689.php | Trendline as an algorithm: fractal pivots, normalised angle and body breakout (Python, Russian) | Roman "crypto_maniac" (smart-lab.ru) | 2026-08-02 |
| S7 | https://casoon.github.io/pine-scripts/docs/market-structure/auto-trendlines/ | Auto Trendlines (Pine indicator documentation) | casoon pine-scripts | not stated |
| S8 | https://blog.pickmytrade.trade/trendline-breakout-strategy/ | Trendline Breakout Strategy (TradingView strategy, backtest results) | PickMyTrade (trade-automation vendor) | not stated |
| S9 | https://quatick.com/marketplace/strategies/qs-trendline-break | Trendline Break (QuaScript strategy) | QuaTick (strategy marketplace) | backtest window 2025-11-01 to 2026-11-01 |
| S10 | https://backtestify.com/r/[agent-id] (BTCUSDT) and https://backtestify.com/r/[agent-id] (ETHUSDT, search excerpt of the headline numbers only) | Shared backtest reports: "Tori Trades trendline strategy" adapted to crypto | Backtestify (user-generated reports) | data to 2026-10-18 |
| S11 | https://excavo.com/indicators/trendline-bounce-pro | Trendline Bounce PRO (indicator sales page; HTTP 402 to a plain fetch, search excerpt only) | Excavo | not stated |
| S12 | https://phemex.com/academy/linear-regression-channel | How to Trade a Linear Regression Channel Bounce or Break | Phemex Academy | not stated (data to late Nov 2026) |
| S13 | https://quantarenas.com/strategy/trend-14-linear-regression-channel/ | Linear Regression Channel Strategy Backtest (TREND-14): 10 markets since 2010 | Quant Arena | data to 2026-12-04 |
| S14 | https://coinpred.com/strategies/btc-linreg-channel-breakout/ | BTC Linear Regression Channel Breakout (describes chanu_lev10k's open script, MPL 2.0) | Coinpred | 2026-11-27 |
| S15 | https://quanttradingpro.com/strategy/7USLDe0j (search excerpt only) | Linear Regression Channel Breakout Strategy by chanu_lev10k (TradingView metrics) | Quant Trading Pro | not stated |
| S16 | https://stratmill.com/research/en/strategies/[agent-id] (search excerpt only; site returned HTTP 500) | BTC Macro Weekly Trend Regime, Backtest | Stratmill | not stated |
| S17 | https://stratmill.com/research/en/strategies/[agent-id] (search excerpt only; site returned HTTP 500) | BTC USD-M Multi-Timeframe, weekly-gated daily trend | Stratmill | not stated |
| S18 | https://www.fmz.com/strategy/444020 | Bitcoin Momentum Trailing Stop Strategy (weekly 20-EMA filter) | FMZ | not stated |
| S19 | https://tradingstrategies.work/strategies/bull-market-support-band (search excerpt only) | Bull Market Support Band Strategy, Backtest | Backtesting Arena | not stated |
| S20 | https://profitprismx.com/learn/donchian-channel-strategy | Donchian Channel Strategy (55-bar breakout with daily trend filter) | Profit Prism (journal-software vendor) | not stated (data to 2026-09-30) |
| S21 | https://thedowtheory.com/bullish-again-bull-market-signal-for-bitcoin-and-ethereum-triggered-on-11-7-24/ | Bull market signal for Bitcoin and Ethereum triggered on 11/7/24 | Manuel Blay, TheDowTheory.com | 2024-11-14 |
| S22 | https://thedowtheory.com/the-principle-of-confirmation-can-save-your-skin-iii-example-2-bitcoin-breakup-turned-into-a-bull-trap/ | The Principle of Confirmation (III), Bitcoin breakup turned into a bull trap | Manuel Blay, TheDowTheory.com | 2025-02-17 |
| S23 | https://thedowtheory.com/the-principle-of-confirmation-can-save-your-skin-v-example-5-bitcoins-breakup-that-was-a-bull-trap/ | The Principle of Confirmation (V), Bitcoin's breakup that was a bull trap | Manuel Blay, TheDowTheory.com | 2025-11-14 |
| S24 | http://www.dowtheoryinvestment.com/2023/02/dow-theory-update-for-february-4-crytpo.html (search excerpt only) | Dow Theory Update for February 4: Crypto and the Dow Theory | Dow Theory Investment | 2023-02-04 |
| S25 | https://copyorders.com/research/strategies/dow-theory-swing-trading-dexter/ | Dow Theory Swing Trading-Dexter strategy: backtest results after fees | CopyOrders (research desk) | not stated (data Oct 2021 to Jun 2026) |
| S26 | https://depot.som.yale.edu/icf/papers/fileuploads/2439/original/98-86.pdf | The Dow Theory: William Peter Hamilton's Track Record Reconsidered (published Journal of Finance 53(4), Aug 1998) | Brown, Goetzmann, Kumar | 1998-03-13 (working paper) |
| S27 | https://chartcrypto.app/backtesting/capitulation-reversal | Capitulation Reversal Crypto Strategy Backtest | ChartCrypto | not stated |
| S28 | https://marginpad.io/strategies/volume-climax/ | Volume Climax Reversal Strategy: Backtest, Rules, Pine Script | MarginPad | results to 2026-11-15 |
| S29 | https://stratmill.com/research/en/strategies/[agent-id] (search excerpt only; site returned HTTP 500) | Binance USD-M Volume-Climax Exhaustion Reversal (4H) | Stratmill | not stated |
| S30 | https://rlxbt.com/articles/btc-1h-capitulation-bottom-reversal-why-profitable-patterns-can-still-fail-the-baseline (search excerpt only; page needs JavaScript) | BTC 1H Capitulation Bottom Reversal, rejected | rlxbt | 2026-08-04 |
| S31 | https://bullbearlabs.com/en/akademi/yol4/tanrinin-eli (search excerpt only) | God's Hand: absorption at a selling climax | BBL Academy (BullBearLabs) | measurement dated 2026-09-16 |
| S32 | https://centaur.reading.ac.uk/85715/8/Hudson-Urquhart2019_Article_TechnicalTradingAndCryptocurre.pdf (also https://doi.org/10.1007/s10479-019-03357-1) | Technical trading and cryptocurrencies (Annals of Operations Research 297, pp. 191-220) | Hudson and Urquhart | 2019-08-30 (online), 2021 (issue) |
| S33 | http://dirkgerritsen.nl/uploads/gerritsen_et_al_2020_bitcoin_trading_rules.pdf (also https://doi.org/10.1016/j.frl.2019.08.011) | The profitability of technical trading rules in the Bitcoin market (Finance Research Letters 34, art. 101263) | Gerritsen, Bouri, Ramezanifar, Roubaud | 2019-08 (online), 2020-05 (issue) |
| S34 | https://profitprismx.com/learn/ema-crossover-strategy | EMA Crossover Strategy (9/21): Rules and Backtest Results | Profit Prism | not stated (data to 2026-09-30) |
| S35 | https://profitprismx.com/learn/golden-cross-strategy | Golden Cross Strategy | Profit Prism | not stated (data to 2026-09-30) |
| S36 | https://profitprismx.com/learn/rsi-trading-strategy | RSI Trading Strategy | Profit Prism | not stated (data to 2026-09-30) |
| S37 | https://profitprismx.com/learn/bollinger-bands-strategy | Bollinger Bands Strategy: Breakout vs Reversal, Backtested | Profit Prism | updated 2026-10-21 |
| S38 | https://janorium.com/articles/moving-average-crossover-crypto-backtest | Best moving-average crossover for crypto? A 6-coin backtest | Janorium | not stated (data to 2026-10-01) |
| S39 | https://strategyverdict.com/golden-cross-strategy-backtest-crypto/ | Golden Cross Strategy: Does It Beat Buy & Hold? 9 Years, 5 Coins, 5 Timeframes | Strategy Verdict | not stated (data Aug 2017 to Jul 2026) |
| S40 | https://janorium.com/articles/rsi-30-70-crypto-backtest | RSI 30/70 on crypto: does it work? A backtest on 10 coins | Janorium | 2026-10-20 |
| S41 | https://janorium.com/articles/macd-bollinger-bands-crypto-backtest | MACD and Bollinger Bands on crypto: two classic signals backtested | Janorium | not stated (data to 2026-10-01) |
| S42 | https://perproom.com/posts/rsi-30-70-strategy-backtest-crypto/ (search excerpt only) | RSI Won 69.8% of Its Trades and Still Lost 27.6% | PerpRoom | not stated |
| S43 | https://spreadatlas.com/indicators/bollinger-bands/ | Bollinger Bands crypto backtest: breakout vs. mean reversion | SpreadAtlas | not stated (data Jan 2024 to Oct 2026) |
| S44 | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5775962 (search excerpt only) | Bollinger Bands under Varying Market Regimes: Breakout and Mean-Reversion Strategies in BTC/USDT | Efe Arda (SSRN) | 2025-12-23 |
| S45 | https://www.coinquant.ai/strategies/btc-bollinger-bands-1d-backtest | BTC Bollinger Bands Strategy Daily Backtest Results | CoinQuant | not stated |
| S46 | https://www.coinquant.ai/strategies/btc-donchian-channel-1w-backtest | BTC Donchian Channel Strategy Weekly Backtest Results | CoinQuant | not stated |
| S47 | https://strategya.pro/benchmarks/donchian-turtle-bitcoin?w=full (search excerpt of the headline sentence plus the page's rule and trade-count lines) | Does Donchian Breakout (Turtle 20/10) beat buy and hold on Bitcoin? | Strategya.pro | data as of 2026-12-05 |
| S48 | https://tradingstrategies.work/blog/ichimoku-settings-crypto-test | Does the Ichimoku Cloud Work on Crypto? | Backtesting Arena | 2026-10-15 |
| S49 | https://usekeel.io/strategies/questions/does-ichimoku-work-on-bitcoin | Does the Ichimoku Cloud strategy work on Bitcoin? | Keel | data through 2026-12-01 |
| S50 | https://www.coinquant.ai/blog/ichimoku-cloud-strategy-on-bitcoin-8-years-of-backtest-results | Ichimoku Cloud Strategy on Bitcoin: 8 Years of Backtest Results | CoinQuant | not stated (data 2018 to 2026) |
| S51 | https://makeea.com/strategies/ichimoku-btc | Ichimoku Cloud Breakout on BTCUSDT 1d: 4-Year Backtest | MakeEA | data 2022-12-01 to 2026-12-01 |
| S52 | https://centralcommand.io/strategies/builtin-ichimoku-cloud-trend | Ichimoku Cross Above the Cloud | Central Command (trading terminal) | not stated (test to Oct 2026) |
| S53 | https://intel.hedonist.trading/research/wyckoff-spring-accumulation-range-false-break/ | Does Wyckoff spring (accumulation-range false break) work? (verdict "KILLED") | Hedonist Research | 2026-07 |
| S54 | https://intel.hedonist.trading/research/wyckoff-accumulation-distribution-schematic/ | Wyckoff accumulation/distribution schematic: does it actually have an edge? | Hedonist Research | not stated |
| S55 | https://tradingstrategies.work/blog/wyckoff-spring-tested-no-edge | The Wyckoff Spring, Backtested: We Locked the Rules First | Backtesting Arena | 2026-07-28 |
| S56 | https://thebidandask.com/research/wyckoff-spring-liquidity-sweep-reclaim (search excerpt only; direct fetch failed) | Wyckoff spring / liquidity-sweep reclaim, research record | The Bid & Ask | not stated |
| S57 | https://finaxion.app/en/research/wyckoff-accumulation (search excerpt only; page now HTTP 410) | Wyckoff: buying the accumulation: works in few markets | Finaxion Research | data to 2026-08-31 |
| S58 | https://www.reddit.com/r/algotradingcrypto/comments/1ux3vn3/built_a_crypto_futures_algo_bot_4h1d_htf_only/ (search excerpt only) | Built a crypto futures algo bot (4h/1d HTF only), running prop challenge | r/algotradingcrypto (forum post) | not stated |
| S59 | https://usekeel.io/strategies/ma-crossover-crypto (search excerpt only) | MA Crossover (Golden Cross) Strategy: Crypto Backtest | Keel | data through 2026-12-01 |
| S60 | https://getregime.com/blog/btc-sma-crossover-strategy-2026 (search excerpt only) | BTC SMA 50/200 Crossover Strategy: 2026 Backtest Results | Regime Blog | not stated (data Mar 2023 to Mar 2026) |

Earlier files used as cross-references (not duplicated here): **T0** `references/2026-12-06-technical-analysis-strategies.md` (Lead Brain's TA study; source of the "public rules" for each M-ID and the team's catalog notes); **B1#34 to #41, #43, #44** block 1 Zarattini (Concretum), ripbacktest Turtle, Altrady, boringedge, PerpRoom, Janorium, Secuora, Central Command and StratBase Donchian sources and its TR-* rows (TR-TURTLE1, TR-TURTLE2, TR-DON-2010-LONG, TR-DON-1H-4H, TR-DON-1H-2R, TR-DON-4H-FILTER, TR-DON-4H-TRAIL, TR-ENSEMBLE, TR-MIDBAND, TR-TURTLE-TABLE) (`references/2026-12-06-method-variants-block1.md`, with corrections in the errata file); **B2#3, #4, #6 to #9** block 2 Fibonacci sources (not repeated; M-0035 to M-0037 are tested); **B2#32** QuantPedia multi-timeframe trend and **B2#33** Mr.Chief multi-timeframe (hard-coded demo, hype flag), for M-0139; **B2#22, #23, #38** Osler FX-order papers (round numbers and stop clusters, relevant to trendline and Wyckoff-spring breaks).

Not read: S11 (HTTP 402), S16, S17, S29 (Stratmill site error on the free fetch), S19, S30 (needs JavaScript), S31, S42, S44, S56 (fetch failed), S57 (HTTP 410); these are excerpt-only or unread, and none was retried through Firecrawl (see the Firecrawl log). The rule from Lead Brain, relayed Dec 6, 2026, was followed: no second route and no credit spent on a page that already failed.

---

# PART A. Lead Brain's top picks, as code-ready rules

Shared definitions used by A1 and A2 and A3 (so the Backtester builds them once):

- **ATR** = Wilder ATR14 on the same bars.
- **Fractal pivot (k)**: bar *i* is a pivot high if its high (or close, where noted) is the highest of bars *i-k .. i+k*; pivot low mirrored. It is only **known after bar i+k has closed**; a rule must never use a pivot before that bar. Ties: the earlier bar wins.
- **Log vs arithmetic**: M-0141 says to draw trendlines on log price for multi-year crypto charts. Every line and channel rule below has a switch `scale ∈ {arith, log}`; the default is `log` for daily and weekly bars and `arith` for 1h and 4h. ATR tolerances are converted with price at the anchor (ATR / price) when `scale = log`. (No source measured the log-vs-arithmetic difference on crypto lines: NOT MEASURED.)
- **Costs**: team Kraken-primary round-trip cost applied to every trade; no source number below is net of those costs unless stated.

---

## A1. M-0128 Trendline bounce / break

**Plain English.** A trendline joins swing highs (resistance) or swing lows (support). Two uses: (1) *break*: buy when price closes beyond a falling resistance line; (2) *bounce*: buy when price touches a rising support line and closes back above it. Sources differ on how the line is drawn, how many touches make it valid, and how a break is confirmed, which is why a rule must be written down before it is tested.

### Rule: TL-BREAK (default) and TL-BOUNCE (second arm)

| Item | Default **(proposal) unless a source is named** | Sweep grid |
|---|---|---|
| Timeframe | 1d (Godric S1 uses daily; S8, S9 use 1h; S10 uses 4h) | 1d, 4h; weekly not measured by any source |
| Pivot | fractal k=5 on **highs and lows** (S7 Left/Right 5/5; Godric S1 uses 5 days either side but on **closes**, window of 11 days, confirmed after 5 more days close) | k ∈ {3, 5, 8}; pivot source ∈ {high/low, close} |
| Line (break arm) | falling resistance through the **two most recent confirmed pivot highs**, the later one lower (S1, S9); line stays valid while no close has been above it since the second pivot (S9) | 2-point vs 3-touch (below) |
| Line (3-touch arm) | line through ≥3 pivot highs that all lie within `tol` of it; ≥3 **separate** touches (touches within `min_gap` bars of each other merge into one); span ≥15 bars (S7); lookback 200 bars (S7); no close beyond the line by more than the tolerance since the first anchor (S6); at most 20% of bars between anchors violate it (S7) | touches ∈ {2, 3}; `tol` ∈ {0.25, 0.5, 1.0} ATR (S7 uses 1.0 ATR; S10 uses 0.15% of price, which is not volatility-scaled); `min_gap` ∈ {3, 6} bars (S10 uses 6 candles); span ∈ {15, 126} bars (S10 uses 126+ candles) |
| Angle limit | line angle = atan(slope per bar / ATR14); skip if |angle| > max angle; "flat" if |angle| ≤ 7.5° (S6; S6's max angle value is a parameter; the number was not read) | max angle ∈ {none, 30°, 45°} |
| What counts as a break | a **bar close** beyond the line by at least `m` ATR (wicks do not count). S6 adds: 2 confirming closes by default, break candle body ≥0.35 ATR, close no more than 1.2 ATR past the line (chase filter), close in the outer 40% of the candle range. S7 uses 2 closes to confirm a role flip. S9 uses a close beyond the line by `margin` ATR. | `m` ∈ {0, 0.25, 0.5} ATR; confirm closes ∈ {1, 2}; body filter on/off; depth filter on/off |
| Entry | next bar open after the (confirmed) break close | fixed |
| Stop | beyond the last opposite confirmed pivot (S6, S8, S9) plus buffer 0.25 ATR (proposal); alternative 2 ATR | structure vs 2 ATR |
| Exit | any of: close back below a rising line drawn through the last two pivot lows (S1: this is how Godric exits), or after 60 days (S1), or target: first anchor pivot price (S6), or fixed R (S8 1.5R default; S10 2R; S9 `reward` R then trailing after 1R) | exit ∈ {line, 60-day cap, 2R, 3R, anchor}; time cap ∈ {20, 30, 60} bars; minimum R:R 1 and maximum 5 (S6) |
| Bounce arm | rising support line through ≥3 touches (as above); trigger bar: low within `tol` of the line and close above it and above the open; stop `tol` + 0.5 ATR below line; target 2R; cancel if close below line by >0.5 ATR | `tol` ∈ {0.25, 0.5, 1.0} ATR |
| Short side | mirrored (rising resistance break down). Spot has no shorts; test long-only first, shorts as a second report | long-only default |
| Scale | log default for 1d | arith, log |

**Grid size.** Full grid is 3 (k) × 2 (pivot source) × 2 (touches) × 3 (tol) × 3 (m) × 2 (confirm) × 5 (exit) × 2 (scale) = 2,160 cells; the Backtester should pre-register **the default cell as the primary test** and report the rest as a sensitivity map under Holm and DSR with the true cell count, not pick a best cell. Godric's own check (S1) shows why: the 5-day setting was best of five.

**Data needs and ten-year check.** OHLC only, on BTC and ETH daily and hourly. **Ten-year data exists** (BTC daily 2015-07, ETH daily 2016-05, both hourly 2016-12; window 2017-01-01 to 2027-01-01). ATR and pivots need a 200-bar warm-up, which is available. No volume, funding or open interest needed.

**Matched control or placebo (run all four).**
1. **Random-line placebo**: replace the pivot times with random bars (same number of pivots, same k spacing) and run the same break, stop and exit rules. Shows whether the swing structure matters.
2. **Parallel-offset placebo**: take each real line and shift it vertically by a random 0.5 to 2 ATR (same slope, same anchors) so the touches are no longer structural; same entry and exit.
3. **Random entry**: same number of trades, same stop and exit rules, entry dates chosen at random among bars not within 5 bars of a signal; plus a time-in-market-matched buy-and-hold.
4. **Swing-window sensitivity**: k = 3, 4, 5, 6, 7 on the default rule, reported side by side (S1 reports this check after the fact only).

### Source variants (13) with evidence

| Variant | Settings and what it says | Tag | Evidence as printed |
|---|---|---|---|
| TL-V1 Godric falling-line break, daily BTC (S1, card in S2) | Swing = highest/lowest **close** of 11 days, counted after 5 more days; line through the last two swing highs (later lower); buy close above; out on close below the line through the last two swing lows, or after 60 days | MEASURED | Kraken BTC/USD daily, data to 2026-10-31, before exchange fees, spread plus slippage of at least 0.05% a trade assumed. Per year: +35.7% since Jan 2024 (ETF launch), +25.2% last five years, +39.3% since 2016, against hold +20.1%, +4.9%, +61.5%. Worst drop 20% (since ETFs) in the page's table; 70 trades 2016 to 2026; in BTC 36% of the time. Round trips: S1 table 6.2 to 6.5 a year; the S2 card text also says "about 13 round trips a year" in its fee sentence (printed both ways, not reconciled). |
| TL-V2 Godric swing-window check (S1) | Same rule with swings over 3, 4, 6 or 7 days either side | MEASURED (after the fact, not pre-registered) | +10.8% to +26.2% a year since the ETFs, +7.7% to +16.8% last five years; the 5-day setting was the best of the five; the page calls the result "looks like luck" territory. |
| TL-V3 Godric falling wedge break (S3) | Same kind of break, converging lines | MEASURED | +38.0% / +26.0% / +24.1% a year (three windows), 28 trades; the page treats it as the same signal, not an independent one. |
| TL-V4 Godric other pattern lines (S3) | Ascending or symmetric triangle break, double bottom, inverse head and shoulders, bull flag, cup and handle, support/resistance range trading | MEASURED | Triangle −4.7% / −0.3% / +11.1%; double bottom −3.2% / +1.8% / +3.9% (19 trades); inverse H&S −13.4% / −5.8% / −1.9% (6 trades); bull flag −6.6% / −2.4% / +16.5%; cup and handle +6.8% / +3.8% / +6.4% (few trades); range trading −5.9% / −3.6% / −5.1%. |
| TL-V5 QuaTick "Trendline Break" (S9) | Two latest swing highs/lows; line valid while no close crossed since the second swing; entry close beyond line by `margin` ATR; stop at the last opposite swing; target `reward` R; trailing after 1R | MEASURED (platform, one year) | 2025-11-01 to 2026-11-01, the script's own costs: BTCUSDT 1h 54 trades, −13.2%, profit factor 0.64, win 22.2%; ETHUSDT 1h 18 trades, −8.0%, profit factor 0.46, win 16.7%. Marketplace listing: the same page sells the strategy. |
| TL-V6 PickMyTrade (S8) | `pivotLength` 15 (default), `touchNum` 3, entry on close above a falling line, pivot stop, take-profit 1.5R | SIM-SCREENSHOT | TradingView tester, SOLUSDT 1h (Binance): 118 trades, win 50.85%, profit factor 1.55, net +3,108 USDT; window, fees and slippage not stated; vendor sells automation. |
| TL-V7 Tori-Trades rules on Backtestify (S10) | Buy close past resistance trendline with 3+ taps at least 6 candles apart spanning 126+ candles, tap tolerance 0.15%, one attempt per line, stop at a safety line, target 2R, 1% risk, 4h | MEASURED (exploratory; the report itself says too few trades to judge) | BTCUSDT: 18 trades, win 38.9%, profit factor 1.22, net +2.6%, drawdown −4.7%. ETHUSDT (excerpt): 21 trades, win 42.9%, profit factor 1.50, net +6.0%. Same rules on six markets: 123 trades, 44.7% win, +0.34R average. The BTC report notes an R-measurement fix. |
| TL-V8 smart-lab detector (S6) | ≥3 pivots and ≥3 separate touches; angle in ATR terms; body-close break with 2 confirming candles; stop beyond lower-timeframe swing; target first anchor; RR 1 to 5 | NOT MEASURED | Article gives code and a design rationale only; no performance numbers. |
| TL-V9 casoon Auto Trendlines (S7) | Left/Right 5/5, min touches 3, tolerance 1.0 ATR, lookback 200, min span 15 bars, max violation 20%, 2 closes to confirm a flip, max current distance 5.0 ATR from the line, a scoring formula | NOT MEASURED | Indicator documentation; no results. |
| TL-V10 Excavo "Trendline Bounce PRO" (S11) | Bounce off a drawn line | CLAIM | Search excerpt says a 60% win rate on BTC daily; page returned HTTP 402; sales page for an indicator, so flagged as marketing. No sample, costs or window read. |
| TL-V11 r/swingtrading "72% win rate diagonal trendline break" | Reddit post | CLAIM | Search-excerpt headline only; not fetched. |
| TL-V12 Godric weekly floor pivot (S3, adjacent) | Pivot-level support, weekly | MEASURED | +10.4% / +3.1% / +55.4%. Not a drawn trendline; listed as the nearest "level" rule. |
| TL-V13 Parallel/Raff trendline tools (T0) | Hand-drawn parallel line | NOT MEASURED | No source gives a rule or a result. |

**Hype/flags.** Platform and vendor pages (S8, S9, S11) sell tools; win rate is quoted without the loss size in S8 and S11. S1's before-fee results sit next to a worse result for every pattern variant on the same pages (TL-V4), which is the fair comparison set.

---

## A2. M-0131 Trend channels

**Plain English.** A channel is the trendline plus a parallel line on the other side of price. Two families: **regression channel** (a least-squares line through the last N closes with bands at ±k standard deviations) and **pivot channel** (basic trendline through ≥3 pivots, return line drawn parallel through the opposite extreme pivot). Sources use a channel three ways: buy the break above the top (acceleration), buy the lower line (bounce), or fade failure to reach the far line.

### Rule: CH-REG (default), CH-PAR (second family)

| Item | Default **(proposal) unless a source is named** | Sweep grid |
|---|---|---|
| Timeframe | 1d | 1d, 8h/4h (S14 uses 8h) |
| Channel (CH-REG) | OLS line through the last N closes; band = ±k × standard deviation of the residuals (population SD, as in S12 and S13) | N ∈ {20, 50, 100} (S1 and S2 use 20, S13 uses 50, S12 uses 100 and 50, S14 uses 20); k ∈ {1.5, 2.0, 2.3, 2.5} (S12, S13 use 2; S14 uses 2.3) |
| Entry (break arm) | close above the **previous** bar's upper band: long next open (S13, S14, S1 phrase it as close above the fitted line plus 2 standard errors) | `m` margin 0 or 0.25 ATR |
| Exit (break arm) | S1: out on a close below the middle line. S13: exit when close falls inside the bands and is below the previous fitted endpoint (long). S14: optional stop 10% and take-profit 11% (off in the script by default as far as S14 states). | exit ∈ {middle line, fitted endpoint, stop 2 ATR + target 3R} |
| Entry (bounce arm) | first close at or below the **lower** band after a close above it (S12's signal definition); buy next open | N ∈ {50, 100}, k = 2 |
| Exit (bounce arm) | time exit at 10 closes (S12 measures 5, 10, 20) or close above middle line | hold ∈ {5, 10, 20} |
| Stop | 2 ATR14 below entry (proposal); S12 used no stop | none vs 2 ATR |
| Short side | mirrored (close below lower band); long-only first | long-only |
| CH-PAR | basic line = two-pivot (or 3-touch) line from A1; return line = parallel through the extreme opposite pivot between the anchors; three trades: (a) long at the basic line with the trend, stop 0.5 ATR beyond; (b) fade: short or exit when price fails to reach the far line by ≥ 0.5 ATR (T0 variant (a)); (c) close through the far line = acceleration entry. | pivot k ∈ {3, 5, 8}; touches 2 or 3; tolerance 0.5 ATR |
| Scale | log default | arith, log |

**Data and ten-year check.** OHLC only. **Ten-year data exists** for BTC and ETH daily and hourly (same as A1). 100-bar warm-up available.

**Matched control or placebo.**
1. **Rotated-band placebo**: use the real channel width but replace the entry bar with a random bar having the same distance-to-band distribution (bounce arm) or same fraction of bars (break arm).
2. **Block-shuffled returns**: block-bootstrap daily returns (block 20 days), apply the identical rule; the real result should sit outside the shuffled distribution.
3. **Active matched control**: a Donchian breakout (A-B4 default below) with N chosen so the trade count equals the channel rule's trade count; the channel must beat the Donchian with the same turnover.
4. Buy-and-hold with the same time in market.

### Source variants (8) with evidence

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| CH-V1 Godric 20-day regression channel break (S1, S2) | Buy a close above the line plus 2 standard errors (20 days); out below the middle | MEASURED | Kraken BTC daily, before fees: +17.1% / +3.5% / +22.4% a year (since ETFs / five years / since 2016); worst drop 22% / 57% / 58% (three windows); 138 trades; 12 to 13 round trips a year. Hold in the same windows +20.1% / +4.9% / +61.5%. |
| CH-V2 Phemex regression channel bounce (S12) | 22 Phemex crypto perps from the 101st daily close to late Nov 2026 (earliest Feb 2023); channel on last 100 closes, ±2 SD; signal = first close at or below the lower line after a close above | MEASURED (forward return after signal, no costs, no stops, no funding) | 435 signals; 51.4% higher 10 closes later versus 46.3% of all days; typical touch +0.2% at 10 closes versus about −1% for an ordinary day; at 20 closes the touches trailed (about −3% versus about −2%); the pre-set bar of 3 points was beaten at 5 and 10 closes and missed at 20; 50-close channel: 649 touches, similar; 13 of 22 markets beat ordinary days at 10 closes. |
| CH-V3 Quant Arena TREND-14 (S13) | Period 50, 2 SD; long on close above previous upper band, short below lower; exit inside the bands when the close is below (long) or above (short) the previous fitted endpoint | MEASURED (no trading costs; daily returns) | Data to 2026-12-04. Five-year window (dates not read): ETH CAGR 6.1% against hold −19.3% (Sharpe 0.31; max drawdown −66.3% against −77.6%); BTC CAGR 5.1% against −1.6% (Sharpe 0.30; −43.5% against −68.9%). Beat buy-and-hold on 3 of 10 markets. The page's multi-year robustness figures (parameter grid, train/test Sharpe −0.03 / −0.07) are on the S&P 500 version; not read for BTC/ETH. |
| CH-V4 Coinpred BTC LinReg breakout (S14; script chanu_lev10k, MPL 2.0) | Length 20, deviation 2.3 on close, 8h, long above upper band and short below lower; take-profit 11% and stop 10% optional | NOT MEASURED on the Coinpred page (rules and a script link) | The page lists no verified results. |
| CH-V5 same script's TradingView metrics (S15) | BYBIT:BTCUSD 8h | SIM-SCREENSHOT (excerpt) | Net +55,360.54 USD (+54.89%), win 57.8%, profit factor 4.816, max drawdown 2.63%; the 2.63% drawdown beside a +54.89% result on a long-short breakout system is a signal to check position sizing and commission settings (not stated). Sizing and commission settings are not stated in the excerpt. |
| CH-V6 pivot-line parallel channel, basic-line bounce (T0 variant b; StockCharts) | Enter at the basic line with the trend | NOT MEASURED | Description only. |
| CH-V7 fade failure to reach the far line (T0 variant a; StockCharts) | Short the failure | NOT MEASURED | Description only. |
| CH-V8 acceleration through the far line (T0 variant c) | Same signal as the break arm | NOT MEASURED separately; the nearest measured rows are CH-V1 and CH-V3 | — |

**Hype/flags.** CH-V5's profit factor 4.8 with a 2.6% drawdown is a screenshot figure on a script whose sizing and commission settings are not stated; do not treat as measured. CH-V3's strategy beats a falling market (hold −19.3% on ETH) mostly by being out of it.

---

## A3. M-0139 Weekly-trend filter

**Plain English.** Use the weekly chart to decide whether longs are allowed at all, then take the daily rule only when the weekly trend agrees. The filter is not a strategy by itself, so the test is "base rule with filter versus the same base rule without it", plus a filter-only benchmark.

### Rule: WT-FILTER (default)

| Item | Default **(proposal) unless named** | Sweep grid |
|---|---|---|
| Weekly bars | built from daily UTC bars, week opens Monday 00:00 UTC; use only the **last closed weekly bar** (on any day, the weekly state is the value at the last completed Sunday 24:00 UTC) | week anchor Monday vs Sunday (check) |
| Weekly trend state (long) | last weekly close above the 20-week SMA (S3 "daily and weekly trends agree" uses 20-week; S16 and S18 use 20-week MA/EMA) | MA ∈ {10, 20, 30, 50} weeks; type ∈ {SMA, EMA}; combo: close above **both** 20-week SMA and 21-week EMA (S3 bull-market support band, S19) |
| Alternative states (second family) | weekly higher-high / higher-low structure from confirmed weekly fractals (k=2); weekly EMA slope > 0 | structure vs MA vs slope |
| Gate | the daily base rule may open a long only when weekly state is long; **exit variants**: (a) base rule's own exit only, (b) also exit when the weekly state flips | (a), (b) |
| Base rules to wrap (in order) | A1 TL-BREAK default; A2 CH-REG default; the team control M-0011 (named in T0) | the three above, plus a neutral entry control |
| Lag | one closed weekly bar of lag (no partial weeks) | 0 or 1 extra week |

**Matched controls (all required).**
1. **Filter-only benchmark**: hold while the weekly state is long, cash otherwise, at the same costs. Shows what the filter earns on its own; Godric's rows in the table below are the published version.
2. **Base rule without the filter**, same costs, same period: the filter must beat this out of sample.
3. **Placebo filter**: random on/off states with the same duty cycle and same average run length (block permutation of the weekly states, 1,000 draws); same base rule, same costs.
4. **Neutral entry**: random entry with the same count under the filter, so the filter's effect is separated from the entry rule.
5. Check that the number of base-rule trades does not collapse below the team's minimum after filtering (S20 notes about half the trades are removed).

**Data and ten-year check.** Daily OHLC for BTC and ETH; weekly built from daily. **Ten-year data exists** (BTC from 2015-07, ETH from 2016-05, warm-up for a 20-week average is 140 days). **Not available:** none needed beyond price.

### Source variants (11) with evidence

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| WT-V1 Godric "daily and weekly agree" (S3) | Long when daily close is above the 50-day average and the last weekly close is above the 20-week average | MEASURED (stand-alone rule, not a filter on another rule) | Kraken BTC daily, before fees: +14.6% / +15.8% / +63.4% a year (since ETFs / five years / since 2016), worst drop 32% / 34% / 52%, 6.9 round trips a year. |
| WT-V2 Godric bull market support band (S3) | Weekly close above both 20-week SMA and 21-week EMA to go in; out after a weekly close below both | MEASURED | +6.8% / +10.5% / +59.3% a year; 1.6 round trips a year. |
| WT-V3 Godric simple trend neighbours (S3) | 50-day, 100-day, 20-day, 200-day average holds; 365-day return > 0 | MEASURED | 50-day +27.7% / +19.4% / +73.8% (9.4 round trips); 100-day +19.5% / +17.8% (since ETFs / five years); 20-day +18.5% / +4.2%; 200-day +17.0% / +18.6% / +58.3% (3.2 round trips); 365-day return above zero +27.4% / +17.9% / +64.3% (1.1 round trips). Neighbouring windows do not match the best one; this is the same fragility Godric notes for swing windows. |
| WT-V4 Profit Prism daily trend filter on Donchian (S20) | Donchian 55; filter = daily close above 50-day EMA and 20-day EMA above 50-day EMA | MEASURED (six coins 2020 to Sep 2026, fees, slippage and funding included) | With versus without filter: 4h +0.52R (748 trades) versus +0.34R; 1h +0.20R versus +0.07R; filter helped on every timeframe; about half the trades. A **daily** filter, not weekly. |
| WT-V5 Central Command daily EMA200 filter (S52, and B1#43) | Daily EMA200 filter on 4h Ichimoku and 4h Donchian (Donchian page is block 1 #43) | MEASURED (platform) | Out-of-sample profit factor fell with the filter: Donchian 1.51 to 1.26; Ichimoku 1.39 to 1.35. A counter-example to WT-V4. |
| WT-V6 Stratmill BTC Multi-Timeframe (S17, excerpt) | Daily EMA-spread momentum gated by the weekly close against its 20-period MA, long/short | MEASURED (platform; excerpts only, page unreadable) | Excerpt blocks show 30 trades, Sharpe 0.43 (CI −0.36 to 0.77), return 225.43% over about 2,002 days, DSR 0.0038, negative on holdout, walk-forward overfit, status Abandoned; another block in a later search excerpt shows 166 trades, Sharpe 0.65, +79.75%, drawdown 14.28%, win 30.7% (which block belongs to which version was not resolved because the page is unread). |
| WT-V7 Stratmill BTC Macro Weekly Trend Regime (S16, excerpt) | 20-week MA with ATR buffer, ten majors, long/short | MEASURED (platform; excerpt) | +403.8% headline from one +156.68% week, drawdown 62.1%, Sharpe 0.536, status Abandoned. A single-week artefact; treat as a warning about concentration. |
| WT-V8 FMZ 444020 (S18) | Long only above 20-week EMA with a caution state and trailing stop | CLAIM (rules; no results read) | — |
| WT-V9 Backtesting Arena Bull Market Support Band (S19, excerpt) | 20/21 weekly, "any other periods or interval are a new trial, not a tuning" | NOT MEASURED here (rules read; results not read) | — |
| WT-V10 QuantPedia multi-timeframe (B2#32) | Already filed in block 2 | see block 2 | not repeated |
| WT-V11 Mr.Chief multi-timeframe alignment (B2#33) | Already filed in block 2 | CLAIM / hard-coded demo (hype flag in block 2) | not repeated |

**Measured result for the weekly filter wrapped around a trendline or channel rule: NOT MEASURED** (no source tested it).

---

## A4. M-0125 BTC/ETH Dow-style confirmation

**Plain English.** Dow's idea transplanted to crypto: a trend signal counts only when two related series agree. In the sources' version the two series are BTC and ETH, and a new bull signal is a break above the previous secondary-reaction high by **both**, not necessarily on the same day.

### Rule: DOW-CONF (default)

| Item | Definition **(proposal, built from S21–S24)** | Sweep grid |
|---|---|---|
| Swing detection | daily **closing-price** fractal pivots, k=5 (S21 to S23 use unspecified human-drawn swings, so a rule must pin one) | k ∈ {3, 5, 8}; ATR zigzag threshold 3 ATR as an alternative |
| Secondary reaction | In a bear state: the most recent confirmed pivot high that was followed by a retrace (pivot low) of at least 2 days (S21: "pullback lasting more than two days"); in a bull state: mirrored | min retrace days ∈ {2, 3, 5}; min retrace size ∈ {0, 1, 2} ATR |
| Bull signal | in a bear state, **both** BTC and ETH have closed above their own most recent secondary-reaction high; the second to break fires the signal (S21: BTC then ETH 11/7/24 signal; S24: "jointly pierced") | confirmation window between the two breaks ∈ {no limit (the sources state none), 10, 30, 60 days} |
| Bear signal | in a bull state, both have closed below their own secondary-reaction low | same |
| Trade | **long on bull signal** next open, exit at bear signal (long-only); shorts as a second report | long-only default |
| Stop | none in the sources; add a 3 ATR14 disaster stop as a robustness variant (proposal) | none, 3 ATR |
| Timeframe | daily; weekly as a second timeframe | 1d, 1w |
| Pair | BTC with ETH (S21, S23, S24 use BTC with ETH or its trust ETHE); ETH confirming series only available from 2016-05 | BTC+ETH only (ten-year); SOL not available for ten years |

**Data and ten-year check.** Daily closes of BTC and ETH. **Ten-year data exists** (BTC 2015-07-20; ETH 2016-05-18, both before the window start 2017-01-01). The number of signals in the window: not measured.

**Matched controls.**
1. **BTC-only swing rule** (same swing and signal rules without ETH confirmation): isolates what confirmation adds.
2. **ETH-only** version of the same.
3. **Shifted-ETH placebo**: use ETH series shifted by a random 100 to 300 days (same marginal behaviour, wrong date), apply the confirmation rule to BTC; if confirmation helps only when contemporaneous, the shifted version should lose its edge.
4. Buy-and-hold, and a 200-day moving-average trend rule at the same costs.
5. Count signals per year and compare with the required minimum; if fewer than the team minimum, report as underpowered.

### Source variants (6) with evidence

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| DW-V1 TheDowTheory.com BTC/ETH confirmation (S21 to S23) | Manuel Blay; BTC and ETH must both break the secondary-reaction extreme; non-confirmation = "bull trap" | CLAIM (narrative case studies; no sample, no performance) | S21 (2024-11-14): bull signal 2024-11-07 after ETH confirmed BTC; S22 (2025-02-17): BTC break on 6/5/24 not confirmed by ETH, described as a bull trap; S23 (2025-11-14): BTC new highs 10/3 and 10/6/25 not confirmed by ETH, both fell. S22 says a future post will explore quantifying the performance benefit of confirmation; no such post was found. |
| DW-V2 Dow Theory Investment BTC/ETHE pair (S24, excerpt) | 2023-02-04; confirmation = both pierce the secondary-reaction lows or highs; "primary trend for cryptos remains bearish" | CLAIM (narrative; note that the author says crypto's short history gives a "preliminary" assessment) | No results. |
| DW-V3 Brown, Goetzmann and Kumar (S26) | Hamilton's Dow Theory editorials, 1902 to 1929 | MEASURED (US stocks, not crypto) | High Sharpe ratios and positive alphas for the Hamilton-based timing; a neural-net replication over 1930 to 1997 beat buy-and-hold by about 4.4 percentage points a year per the NYU summary (secondary read). The paper separates "next day" from "second day" execution and reports that the second-day version is near buy-and-hold before costs (stock evidence; a delay of one day changes the result, which is relevant to next-open fills). |
| DW-V4 CopyOrders "Dow Theory Swing Trading-Dexter" (S25) | Single-asset Donchian-style script: long when the 5-bar highest high is above the previous 5-bar highest high **and** the 5-bar lowest low is above the previous 5-bar lowest low; short mirrored | MEASURED (not a BTC/ETH confirmation rule) | 37 cells (8 coins × 6 timeframes), Oct 2021 to Jun 2026, 0.12% fee per side, buys only: middle result −0.1%, 4 of 37 above zero, 0 of 37 passed the quality check; weakest BTC 15-minute −48.6%, strongest BTC daily +2.0%. The script's own author assumed no trading cost. |
| DW-V5 BTC/ETH confirmation rule performance (any source) | — | NOT MEASURED | No source gives a measured result for a BTC with ETH confirmation rule. |
| DW-V6 Hamilton-style "line" breakouts (T0 notes on M-0125) | Range of 2 to 3 weeks, break of the range | NOT MEASURED in crypto | Only DW-V3 for stocks. |

**Flags.** S21 to S23 are written by a subscription Dow Theory newsletter and show hand-picked examples (three cases); no losing signals or false positives are counted.

---

## A5. M-0136 Volume-confirmed reversal days

**Plain English.** After a washout, a day that sets a fresh low, closes high in its range, and trades on much bigger volume than normal is read as sellers being absorbed. The same idea mirrored at highs is a blow-off. Sources code it three different ways; all of them ask the Backtester to test whether volume adds anything to the same price pattern.

### Rule: VR-SC (default), VR-RD (second arm), VR-CONT (opposite-direction control)

| Item | Default **(proposal) unless named** | Sweep grid |
|---|---|---|
| Timeframe | 1d, UTC close (S28 is 1d; S27 and T0 use daily) | 1d UTC close vs a rolling-24h day built from 1h bars with a New York 17:00 close (T0 asks for both) |
| Climax bar | low of the day is the lowest low of the last N days; close in the **top third** of the day's range (S27 uses upper half; T0 uses top third); volume ≥ m × 20-day average volume | N ∈ {10, 20, 60}; close position ∈ {upper half, top third}; m ∈ {1.5 (S27), 2, 3 (S28, T0)} |
| Extra filter (second arm) | RSI14 < 32 (S27) or < 35 with close below open (S28) | RSI off, 32, 35 |
| VR-RD arm | key reversal: low below the previous low and close above the previous close (and above the open); **outside-day** form: low below the previous low, high above the previous high, close above the previous high | key vs outside-day |
| Entry | next open (S27 also fills at the next open) | fixed |
| Exit | S28: hold at most 5 bars; S27: RSI > 50 or close below the prior 10-bar low; T0: after N days or a new low | hold ∈ {5, 10, 20}; or RSI>50 / break of the signal bar's low |
| Stop | below the signal bar's low (proposal); S27 uses the "prior 10-bar low" as thesis-failure stop | signal low vs 2 ATR |
| VR-CONT control | same bars, but **buy high-volume wide-range up days** (S29's finding is that climax bars continue rather than reverse) | on/off |
| Short side | mirrored blow-off high at a 20-day high; T0 notes asymmetry in crypto | long-only first |
| Absorption proxy (second family, BBL S31) | S31's measure is proprietary; **proxy (proposal)**: volume z-score ≥ 2 and bar range < 1 ATR after a pullback ≥ 5 ATR from the last peak, 4h, hold 120 bars | proxy only |

**Expected count.** S27 says about 10 to 15 entries per 1,000 daily bars on majors for its three-condition rule; that is about 35 to 55 entries over ten years on one coin (a claim; not measured). Per T0, the rule "will probably produce few trades", so the report should state the trade count before any other result.

**Data and ten-year check.** Needs OHLC **and volume**. **Ten-year data exists** for BTC and ETH with Coinbase volume (single venue, not total market volume; placeholder bars have v=0 and must be dropped). Taker-side volume, open interest and liquidations (M-0140 inputs) are **not available** for ten years, so those variants cannot be run on this set.

**Matched controls and placebos.**
1. **Volume-less version**: the same price pattern without the volume condition (same close position, same N-day low) at matched trade count by relaxing nothing else; the volume gate is what is being tested.
2. **Shuffled-volume placebo**: permute volume within rolling 60-day windows, apply the rule; the real result must beat the shuffled distribution.
3. **Random-entry baseline** with the same hold and trade count, and an unconditional forward-return base rate at 5, 10 and 20 days (as in S55, which reports the difference from the all-days average with a bootstrap interval).
4. **Placebo trigger**: RSI14 crossing 30 on the same bars (S55 uses this one for the Wyckoff spring).
5. UTC close versus New York close, reported separately.

### Source variants (9) with evidence

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| VR-V1 ChartCrypto "Capitulation Reversal" (S27) | RSI14 < 32, volume ≥ 1.5 × 20-bar average, close in upper half of the bar; exit RSI > 50 or close below prior 10-bar low; fills at next open | NOT MEASURED (page lists design only) | "Roughly 10 to 15 entries per 1,000 daily bars on majors" is a statement without a test. Browser tool page, no stored results. |
| VR-V2 MarginPad volume climax (S28) | Close below open, volume > 3 × SMA20, RSI14 < 35, hold 5 bars, 1d | SIM-SCREENSHOT (platform simulator) | Results to 2026-11-15: crypto 1d strategy return +23.9% against holding +622%, Sharpe 0.56, max drawdown −6.5%, win rate 74.5%, 110 trades; stocks −3.8% (59 trades), commodities +0.9% (32), indices −0.6% (4). Window and costs not stated; the strategy trails holding by a wide margin and sits mostly in cash. |
| VR-V3 Stratmill volume-climax fade, 4h (S29, excerpt) | Six Binance perps, 4h, high-volume capitulation bar buys, blow-off shorts | MEASURED (platform; excerpt) | 844 trades, Sharpe −1.77, profit factor 0.66, total −69.6%, lost every full year 2020 to 2025; the verdict says climax bars continue. A Reddit post (S58, excerpt) from a bot builder also lists "volume climax reversal on 4h" among killed ideas. |
| VR-V4 rlxbt BTC 1h capitulation bottom (S30, excerpt) | 5-candle pattern similarity ≥ 0.80 after a deep 24-hour price z-score | MEASURED (excerpt) | 25 trades, win 52%, total +2.447% against hold +179.35%, Sharpe 0.19; walk-forward failed; verdict rejected (published 2026-08-04). |
| VR-V5 BBL "God's Hand" absorption (S31, excerpt) | 4h crypto, absorption cone with pullback ≥ 5 ATR against a matched equal-pullback control, next 120 candles | CLAIM (vendor measurement dated 2026-09-16; proprietary formula) | The excerpt says outcomes beat the control, with a hit rate about 50/50; no numbers read. Indicator vendor. |
| VR-V6 Godric "trade the day after an extreme day" (S3) | Extreme day = open-to-close move beyond 2 SD of the prior 365 days; hold next day | MEASURED | After an up day −6.7% a year (since ETFs); after a down day +9.1% a year (in the market about 3% of the time); skipping when the Corwin-Schultz spread estimate is in its top decile +15.6%. Small sample by construction. Caporale and Plastun's earlier bitcoin results (2017 to Sep 2019, cited on the page) were not significant. |
| VR-V7 Godric volume rules (S3) | OBV above its 20-day EMA; close above the 90-day point of control; money-flow index | MEASURED (Kraken-only volume) | OBV +20.4% / +6.6% / +53.6% a year (26 round trips); close above 90-day POC +29.4% / +14.3% / +71.3%; MFI lost. |
| VR-V8 T0 backtest idea | 10-day low, close in top third, volume ≥ 2× or 3× the 20-day average, exit after N days or new low | NOT MEASURED | Team idea. |
| VR-V9 Wyckoff selling climax (see B7) | Same shape with phase narrative | NOT MEASURED separately | See B7. |

**Hype/flags.** VR-V2's 74.5% win rate is attached to a strategy that trails holding by 598 percentage points on the page; VR-V1 and VR-V5 are tool and indicator pages without results.


---

# PART B. Idea-level entries: source variants and one default code-ready spec each

The Fibonacci 61.8% bounce is already tested (M-0035 to M-0037; block 2 sources B2#3 to #9) and is not repeated here.

---

## B1. Dual moving-average crossover (incl. golden/death cross)

**Idea.** Long while a fast average is above a slow one. Sources differ on the pair, the average type (EMA or SMA), the bar size, whether shorts and stops are added.

**Source variants (12).**

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| DMA-V1 EMA 9/21 daily, long/flat (S2) | Godric; Kraken daily BTC, before exchange fees, with spread and slippage | MEASURED | +25.4% / +12.3% / +61.1% a year (since ETFs / five years / since 2016) against hold +20.1% / +4.9% / +61.5%; worst drop 27% / 61% / 73%; 7.3 round trips a year; fees at 0.25% a side would cost about 4 points a year (page). |
| DMA-V2 EMA 9/21 intraday (S2) | 15-minute and 1-hour BTC, zero fees | MEASURED | 15-minute −7.9% (2021 to 2023) and +33.0% (since ETFs), "no" beats random timing (86th percentile); 1-hour −4.1% and +19.8%, 62nd percentile; Supertrend 1-hour 38th percentile; the page says the intraday figures mostly track BTC's own drift (+23.9% a year). |
| DMA-V3 golden cross SMA 50/200 daily (S2) | Godric | MEASURED | +7.8% / +5.4% / +54.9% a year, worst drop 40% / 45% / 72%, 0.8 round trips a year. |
| DMA-V4 Profit Prism EMA 9/21, long and short, stop 2 ATR14 (S34) | Six coins (BTC, ETH, SOL, XRP, BNB, DOGE), 2020 to Sep 2026; opposite cross flips; the page's average R shown after costs (15-minute: before costs +0.03R, after −0.15R) | MEASURED | 15-minute −0.15R (57,846 trades), 1-hour 0.00R, 4-hour +0.20R (3,331 trades, win 25.7%, 7 of 7 years positive; longs +0.42R, shorts −0.03R), daily +0.91R (501 trades, win 30.7%, 6 of 7 years). |
| DMA-V5 Profit Prism golden cross SMA 50/200, stop 3 ATR14 (S35) | Same data; costs basis as on the sister pages (not separately re-read on this page) | MEASURED | 4-hour +1.17R (498 trades), 1-hour +0.38R, daily +0.50R (72 trades, positive in 3 of 6 years, +0.11R a trade since 2024); 2020 supplied +237R of +585R on 4-hour; longs +2.37R, shorts −0.01R. |
| DMA-V6 Janorium six-pair test (S38) | EMA 9/21 and 20/50 (4h and daily), SMA 20/100 daily, SMA 50/200 golden cross read on 4h bars; BTC, ETH, BNB, XRP, ADA, DOGE; Binance spot 2020-01-01 to 2026-10-01; 0.1% fee and 0.05% slippage per side; 95% of equity, next-open fill, no stop | MEASURED | Made money on 6 of 6 for each pair except SMA 20/100 and golden cross (5 of 6); beat holding: EMA 9/21 4h 2 of 6, EMA 20/50 4h 2 of 6, EMA 9/21 daily 5 of 6, EMA 20/50 daily 2 of 6, SMA 20/100 1 of 6, golden cross 2 of 6. Median return versus holding's median +1,524% (daily runs) and +1,515% (4h). Cost drag by itself about 60% on EMA 9/21 4h, about 14% on EMA 9/21 daily, 2% on the golden cross (page estimate). "All of them made money in a market that rose; almost none of them made more than holding." |
| DMA-V7 Strategy Verdict golden cross, 9 years (S39) | 50/200 daily, Binance Aug 2017 to Jul 2026, 0.11% per side, parameter sweep and 2,000-path bootstrap | MEASURED | +334% against hold +1,362%, Sharpe 0.59 against 0.79, drawdown −66.8% against −83.2%, 8 golden crosses in nine years; won only in crash years (2018 −40% vs −73%, 2022 −7% vs −64%); the best MA pair near 52% CAGR against about 18% for 50/200; on ETH a 10/30 cross about 59% against about 15%; intraday 5-minute +74% gross to −71% net after 1,642 trades. |
| DMA-V8 Gerritsen et al. (S33) | Price against 50, 150, 200-day MA and short-MA (1, 2, 5 days) against 150 or 200-day MA, daily BTC 2011 to Jan 2019, Sharpe differences against buy-and-hold in basis points (bootstrapped) | MEASURED | Long-or-out: MA1-50 +2.37 (p 0.08), MA1-150 +1.06, MA1-200 +1.04, MA2-200 +1.22, MA5-150 +1.40, all not significant except MA1-50 at the 10% level; long/out/short strategy: all slightly negative and not significant; buy-and-hold daily Sharpe 0.056. The paper's strongest rule is the trading range breakout (see B4). |
| DMA-V9 Hudson and Urquhart (S32) | About 15,000 rules in five classes (MA, filter, support-resistance, oscillator, channel breakout), BTC (CoinDesk from 2010-07-18, Bitstamp from 2012-12-01), LTC, XRP, ETH, to 2017-12-31 | MEASURED | Significant predictability and profitability for each class in the main sample, with break-even costs higher than typical trading costs; no Bitcoin predictability in the out-of-sample first half of 2018 (from the abstract). |
| DMA-V10 Keel golden cross, default settings (S59, excerpt) | Hyperliquid perps, 2024-08-15 to 2026-12-01, net of fees, slippage and funding | MEASURED (excerpt; platform) | Sharpe 0.83, +92.0% total return, worst drawdown 30.4%, 55 trades (as printed). |
| DMA-V11 Regime blog SMA 50/200, no regime filter (S60, excerpt) | Daily, Mar 2023 to Mar 2026 | MEASURED (excerpt; blog) | BTC +41%, drawdown −52%, win 42%; ETH +41%, −48%, 39%. |
| DMA-V12 Triple/other MA families | Elder's Triple Screen, Setup 9.1, BBI | MEASURED (Godric S2, other families) | Elder's Triple Screen +25.4% / +14.2% / +23.2% a year, 7.9 round trips; Setup 9.1 +20.7% / +7.8% / +39.5% at about 18 round trips a year; shown for completeness, not part of the default. |

**Default code-ready spec: DMA-D.** Daily, closed bars. Fast EMA 9, slow EMA 21. State = long when EMA9 > EMA21 at the close, flat otherwise. Enter and exit at the next open. Long-only; no stop in the primary test (S2, S38); second report adds a 2 ATR14 stop and re-entry only after a fresh cross (S34). Costs: team round trip. Grid: fast ∈ {5, 9, 10, 20, 50}, slow ∈ {21, 50, 100, 200}, type ∈ {EMA, SMA}, timeframe ∈ {4h, 1d}; report the **whole pair-by-pair table** (S39's lesson: the best cell is not evidence). Primary comparison: the grid's median cell, not the best cell.
**Data and ten-year check.** Price only; BTC and ETH daily and hourly from the window start; the 200-bar warm-up exists (BTC daily from 2015-07, ETH from 2016-05).
**Matched control.** Random-timing control with the same number of trades and the same mean holding time (1,000 draws; report the percentile, as S2 does); buy-and-hold; time-in-market-matched hold; the Donchian default in B4 as the active control.

---

## B2. Plain RSI

**Idea.** Wilder's RSI(14) reads recent gains against losses; below 30 "oversold", above 70 "overbought". Sources test it as a counter-trend rule (buy weakness) and as a pullback rule inside an uptrend.

**Source variants (9).**

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| RSI-V1 Godric RSI(14) 30/70 (S3 card) | Buy below 30, sell above 70, Kraken BTC daily, before fees | MEASURED | −2.2% / −3.3% / +16.0% a year (since ETFs / five years / since 2016); worst drop 40% / 51% / 61%; 1.4 round trips a year. Selling at 75, 80 or 85 instead cost 17 to 44 points a year. |
| RSI-V2 Godric combined and divergence rules (S3) | 47 RSI/MACD/Fear-and-Greed combinations; regular bullish RSI divergence; MACD-histogram divergence; hidden bullish divergence | MEASURED | Of 47 combinations, 2 reached +1 point in both windows and both failed on nearby settings; 36 versions of a combined method: 0 pass. Regular bullish RSI divergence +0.9% / −14.1% / −2.8% (1.8 round trips; 19 entries since 2016); MACD-histogram divergence +9.6% / −9.9% / +2.2%; hidden bullish −4.0% / −5.5% / +15.4%. |
| RSI-V3 Godric 1-to-60-minute RSI<10 (S3) | Fast bars | MEASURED | Forward-return edge about zero (within ±0.05%). |
| RSI-V4 Profit Prism textbook 30/70 (S36) | Long when RSI climbs back above 30, short when it falls back below 70, exit at RSI 50; stop 2 ATR14; six coins 2020 to Sep 2026; after fees, slippage and funding | MEASURED | Negative on every timeframe: 15-minute −0.16R, 1-hour −0.12R, 4-hour −0.08R (win 51.9%, average win +0.75R, average loss −0.99R), daily −0.09R. |
| RSI-V5 Profit Prism pullback with trend, exit at 70 (S36) | Only with daily close above 50-day EMA and 20-day EMA above 50-day: long when RSI dips below 40 and climbs back above; exit RSI 70 | MEASURED (written before running; no others tried) | 4-hour +0.07R, daily +0.14R, 1-hour −0.04R, 15-minute −0.17R; 4-hour win 35.3%. |
| RSI-V6 Profit Prism pullback with trailing exit (S36) | Same entries; stop trails to the lowest low of the last 20 candles | MEASURED (same note) | 4-hour +0.24R (1,419 trades, win 30.8%, 7 of 7 years positive; BTC +0.02R, ETH +0.57R, XRP −0.07R), daily +0.22R (31 trades), 1-hour +0.03R, 15-minute −0.14R. |
| RSI-V7 Janorium RSI 30/70, ten coins (S40) | RSI14; buy when RSI crosses back above 30, sell when it crosses above 70; no stop, no time limit; long only; Binance spot 2020-01-01 to 2026-10-01, 4h and 1d; 0.1% fee and 0.05% slippage per side; next-open fills; random-entry baseline of 2,000 runs with same trade count and mean hold | MEASURED | Daily: profit on 8 of 10 coins, about two trades in three closed in profit, ahead of holding on 2 of 10, ahead of the random median on 5 of 10; 4h: profit on 4 of 10, ahead of holding on 0 of 10, ahead of the random median on 2 of 10; across 20 runs, 7 beat the random median and none reached the top 10%; BTC daily +68.14% against holding +1,078.75%. The page's reading: "not a broken rule, it is a slow one" (in the market mostly out in bull runs). |
| RSI-V8 Gerritsen et al. RSI (S33) | RSI, daily BTC 2011 to Jan 2019 | MEASURED | Sharpe −0.110 (long/out/short) against buy-and-hold 0.056; difference −16.61 basis points (p<0.01); long-or-out −0.008, −6.33 bp (p<0.01). |
| RSI-V9 PerpRoom "RSI won 69.8% of its trades and still lost 27.6%" (S42, excerpt) | 30/70 | MEASURED (excerpt only) | Headline only; the setup and sample were not read. |

**Default code-ready spec: RSI-D.** Daily, RSI14 with Wilder smoothing on closes. Enter long next open after the close where RSI crosses back above 30 (prior close ≤ 30, this close > 30); exit next open after RSI closes above 70 (S40's textbook rule, no stop); a second report adds a 2 ATR14 stop and exit at RSI 50 (S36). Long-only. Grid: period ∈ {7, 14, 21}, entry level ∈ {20, 25, 30, 35}, exit ∈ {50, 70, 75}; pullback-with-trend arm: daily EMA20 > EMA50 and close > EMA50, entry on RSI dip below 40 and cross back, trailing exit at the 20-bar low (S36 RSI-V6).
**Data and ten-year check.** Price only; ten years exist for BTC and ETH daily and hourly.
**Matched control.** Random-entry with the same trade count and mean holding time (S40's design; 2,000 draws); time-in-market-matched hold; for the pullback arm, the same trend filter with a random entry.

---

## B3. MACD

**Idea.** The difference of a 12 and a 26 EMA (MACD line) against its 9-period EMA (signal line); long while MACD is above its signal line. Sources vary on timeframe (daily, weekly, monthly) and on which of three signals is used (zero-line cross, signal-line cross, histogram).

**Source variants (8).**

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| MACD-V1 Godric MACD 12/26/9, daily (S2) | Hold while MACD is above its signal line; Kraken BTC, before exchange fees | MEASURED | +16.3% / +9.4% / +59.9% a year (since ETFs / five years / since 2016); worst drop 34% / 43% / 51%; 13 round trips a year. |
| MACD-V2 Godric weekly and monthly (S2) | Same rule on weekly and monthly bars | MEASURED | Weekly +25.9% / +12.2% / +54.4% a year, 1.8 round trips; monthly +26.8% / +14.3% / +45.7%, 0.5 round trips (no new entry since the ETFs; 5 entries since 2016). |
| MACD-V3 Godric weekly bullish cross, forward return (S3) | Weekly MACD crosses up | MEASURED | BTC higher 12 months later in 81% of 23 crosses against 67% of any day; crosses from a low RSI or extreme Fear and Greed no better (p 0.66 to 0.98 at 3 to 6 months). |
| MACD-V4 Godric MACD as add-on to Godric's rule (S3) | MACD or RSI added | MEASURED | Lost 4 to 29 points a year. |
| MACD-V5 Janorium MACD(12,26,9) ten coins (S41) | Signal-line cross, Binance spot 2020-01-01 to 2026-10-01, 4h and 1d, 95% equity, 0.1% fee and 0.05% slippage per side, next-open fills, random-entry baseline of 2,000 runs | MEASURED | Daily: profit on 9 of 10 coins, ahead of holding on 3 of 10, ahead of the random median on 8 of 10, median return +468.32%; BTC daily +597.61% against holding +1,078.75% (90 trades, Sharpe 0.94, drawdown 52.29%). 4h: profit on 5 of 10, ahead of holding on 0 of 10, costs larger than starting capital on 8 of 10 coins (560 to 595 trades per coin). |
| MACD-V6 Gerritsen et al. (S33) | MACD, MACD-signal, MACD-histogram rules, daily BTC 2011 to Jan 2019 | MEASURED | Long-or-out strategy beat buy-and-hold Sharpe by +2.96, +2.80 and +3.57 basis points (p 0.02, 0.02, 0.01); long/out/short strategy not significant (+0.39, +0.63, +0.22). |
| MACD-V7 Godric MACD-histogram divergence (S3) | See RSI-V2 | MEASURED | +9.6% / −9.9% / +2.2%. |
| MACD-V8 Strategya MACD(12,26,9) benchmark | Listed on the Strategya benchmark page | NOT READ in detail | The benchmark list names it; no figures read. |

**Default code-ready spec: MACD-D.** Daily closes; EMA(12) − EMA(26) is the MACD line; the signal line is EMA(9) of MACD; EMAs seeded with an SMA of the first N closes (proposal). Long next open after the close where MACD crosses above signal; exit next open after the close where MACD crosses below. Long-only, no stop in the primary test. Grid: (fast, slow, signal) ∈ {(12,26,9), (8,17,9), (5,35,5), (19,39,9)}, signal type ∈ {signal-line cross, zero-line cross, histogram sign}, timeframe ∈ {1d, 1w}. Note: weekly bars give about 20 entries over ten years, below the team's trade-count minimum, so weekly is a secondary report.
**Data and ten-year check.** Price only; ten years exist for BTC and ETH.
**Matched control.** Random-timing control (same trades, same mean hold); time-in-market-matched hold; EMA 9/21 default (B1) as the active control because MACD is a pair of EMAs.

---

## B4. Daily or weekly Donchian breakout

**Cross-reference, not duplicated.** Block 1 already holds the daily and intraday Donchian/Turtle rows: **TR-DON-2010-LONG** (20/10 long-only daily; B1#37 Altrady, #38 boringedge), **TR-TURTLE1** and **TR-TURTLE2** (B1#36 ripbacktest), **TR-ENSEMBLE** and **TR-MIDBAND** (B1#34 Zarattini et al.), **TR-DON-1H-4H** and **TR-DON-4H-FILTER** (B1#39 and #40), **TR-DON-4H-TRAIL** (#42, #43), **TR-TURTLE-TABLE** (#44). The rows below are only what those rows do not already contain.

**Source variants added by this file (7).**

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| DON-V1 Godric Donchian 20/10 daily (S2) | 20-day high in, 10-day low out, Kraken daily BTC, before fees | MEASURED (a Godric figure not seen in block 1 rows) | +22.1% / +10.9% / +59.1% a year, worst drop 29% / 52% / 58%, 7.3 round trips. As books against Godric's rule, 20-day breakout −26.3 and −15.0 points a year (2021 to 2023, since ETFs). |
| DON-V2 Weekly Donchian 20 (CoinQuant, S46) | Weekly bars; buy on a close above the 20-period upper band; exit on a close back below the middle band | CLAIM / SIM-SCREENSHOT | Total return 976.6%, maximum drawdown 43.89%, win rate 83.3%, **6 trades**; fees and window not stated; too few trades for any inference. |
| DON-V3 Gerritsen trading range breakout (S33) | Buy when price exceeds the 50, 150 or 200-day maximum, sell below the minimum, daily BTC 2011 to Jan 2019 | MEASURED | Sharpe difference against buy-and-hold: long/out/short +2.59 (50-day, p 0.21), +3.77 (150-day, p 0.06), +3.32 (200-day, p 0.07); long-or-out the same; the double-long strategy +2.04 / +1.88 / +1.55 (p 0.01 each). The paper's best rule. Sub-periods for the 150-day rule (Sharpe difference in basis points): 2011 to 2012 +3.20 (p 0.44), 2013 to 2014 +7.52 (p 0.03), 2015 to 2016 −4.31 (p 0.25), 2017 to 2018 +5.57 (p 0.17); the paper reads this as strong in trending markets. |
| DON-V4 Hudson and Urquhart channel-breakout class (S32) | Channel-breakout and filter rules, in the five-class sweep | MEASURED | Filter and channel-breakout classes were the best of the five; buy signals account for most of the returns; no Bitcoin predictability in the out-of-sample first half of 2018. |
| DON-V5 Profit Prism Donchian 55 with daily trend filter (S20) | Entry on a close above the 55-bar high, stop 2 ATR(20), stop trails to the 20-candle low; six coins 2020 to Sep 2026; fees, slippage and funding included | MEASURED | With filter: daily +3.56R a trade (186 trades; +5.45R in 2020 to 2023, +0.78R since 2024), 4h +0.52R (748 trades, win 32.6%, 7 of 7 years positive; longs +0.83R, shorts +0.12R), 1h +0.20R, 15-minute −0.02R. Overlaps TR-DON-4H-FILTER in spirit; the numbers are new. |
| DON-V6 Strategya Turtle 20/10 daily BTC (S47, excerpt plus page lines) | Long when the close breaks the prior 20-day high, cash when it breaks the prior 10-day low; long-only, 100% equity, 0.1% commission per side, no slippage, fills at next open | SIMULATED (site labels it "simulated backtest, not real performance") | 34.4% a year since 2018, worst drop 53.9%, MAR 0.64 against 0.18 for holding; 42 trades, 19 won (45%), best trade +363%, worst −22%; without the three best trades the other 39 gain 5%. An additional data point for TR-DON-2010-LONG. |
| DON-V7 Stratsemble Donchian breakout BTC (excerpt) | 2021-12-04 to 2026-12-03, 1,826 bars | MEASURED (excerpt only) | Excerpt: beats buy-and-hold by +75.1 points, Sharpe 0.55. Page fetched but figures not read beyond the excerpt. |

**Default code-ready spec: DON-W (weekly).** Weekly bars built from daily (Monday 00:00 UTC open). Enter long at the next daily open after a weekly close above the highest high of the previous 20 weeks; exit at the next open after a weekly close below the lowest low of the previous 10 weeks (the weekly mirror of the Turtle 20/10); long-only; no stop in the primary test; second report adds a stop at 3 ATR14(weekly). Grid: entry N ∈ {10, 20, 26, 52} weeks, exit M ∈ {5, 10, 20, mid-band}. The **daily default is block 1's TR-DON-2010-LONG** and is not restated.
**Data and ten-year check.** Price only; weekly from daily; ten years exist (BTC from 2015-07, ETH from 2016-05); expected trade count is small (DON-V2 shows 6 trades over a longer window), so the Backtester should state the minimum-trade check before running.
**Matched control.** Block 1's controls for TR-DON-2010-LONG (random entry, shuffle) applied to weekly bars; EMA 9/21 weekly crossover with the same trade count; time-in-market-matched hold.

---

## B5. Bollinger Bands

**Idea.** A moving average with bands at ±k standard deviations. Two opposite readings: **reversal** (price outside a band tends to return to the middle) and **breakout** (a close outside the band signals momentum). Sources test both; they disagree by timeframe and period.

**Source variants (10).**

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| BB-V1 Godric reversal (S3) | Buy a close below the lower band (20, 2 SD), sell at the middle line; Kraken BTC daily, before fees | MEASURED | +5.3% / −1.5% / +1.1% a year; 5.4 round trips; worst drop 39% / 52% / 70%. |
| BB-V2 Profit Prism breakout and reversal (S37) | Bands (20, 2), stop 2 ATR14, six perps (BTC, ETH, SOL, XRP, BNB, DOGE) 2020 to Sep 2026, 0.05% fee plus 0.02% slippage a side plus funding. Breakout = long on a close above the upper band, exit on a close back through the middle | MEASURED | Breakout: 15-minute −0.17R, 1-hour +0.02R, 4-hour +0.16R (3,141 trades, win 32.5%, 7 of 7 years positive), daily +0.49R (503 trades, 5 of 7 years). Reversal (against the band): negative on every timeframe (daily −0.10R; 4-hour win 50.8%). Lower-band buy with daily trend filter: daily +0.18R on only 45 trades. |
| BB-V3 SpreadAtlas breakout (S43) | Upbit KRW market, 12 large coins, Jan 2024 to Oct 2026, spot, 0.05% fee plus one tick slippage; windows 20/30/50 bars, 1.5/2/2.5 SD; buy close above upper, sell below middle | MEASURED | Positive after costs in 9 of 9 settings on 4h bars (4 of 9 on 1h; none on 30 minutes or shorter); 6 of 9 passed the two-period test on 4h; median +52.9% a year on 4h. |
| BB-V4 SpreadAtlas lower-band mean reversion (S43) | Same data | MEASURED | 1 of 24 settings above water on 4h; none passed the two-period test. |
| BB-V5 Janorium reversal (S41) | (20,2): buy when the close crosses back above the lower band, sell at the middle; ten coins, Binance spot, 2020-01-01 to 2026-10-01, 0.1% fee and 0.05% slippage per side, random-entry baseline | MEASURED | Daily: 4 of 10 profitable, 3 of 10 ahead of the random median, 1 of 10 ahead of holding; 4h: 0 of 10 profitable, median return −62.71%. |
| BB-V6 Gerritsen et al. (S33) | BB (20,2) | MEASURED | Sharpe −0.060 (long/out/short), −11.55 bp against buy-and-hold (p<0.01); long-or-out +0.002, −5.34 bp (p 0.02); double-long −3.43 bp (p<0.01); daily BTC 2011 to Jan 2019. |
| BB-V7 Arda, SSRN (S44, excerpt) | 1-minute BTC/USDT 2017 to 2022, long-only; breakout versus mean reversion by market regime | MEASURED (excerpt only) | The excerpt says breakout did better in the bear year and mean reversion's gains were limited in the 2018 to 2020 accumulation period; no figures read. |
| BB-V8 CoinQuant BTC daily (S45) | BB daily | MEASURED (platform; few trades) | 13 trades, win 69.2%, ROI 6.49%, Sharpe 0.25, profit factor 1.17. |
| BB-V9 Squeeze breakout (Bollinger inside Keltner) (S3 card) | Godric graveyard card | MEASURED (card not read in detail) | Listed with the other graveyard rows; figures not read. |
| BB-V10 Zarattini et al. channel entries | Not Bollinger | see B1#34 | not repeated |

**Default code-ready spec: BB-D (breakout, with reversal as the control arm).** Daily closes. Bands: 20-day SMA ± 2 population standard deviations. Enter long next open after a close above the upper band; exit next open after a close below the middle band; stop 2 ATR14 below entry; long-only. Reversal arm (run separately, same costs): buy next open after a close that was below the lower band and then closes back above it; exit at the middle band. Grid: N ∈ {20, 30, 50}, k ∈ {1.5, 2, 2.5}, timeframe ∈ {4h, 1d}.
**Data and ten-year check.** Price only; ten years exist.
**Matched control.** Random entry with the same trade count and mean hold (S41 design); the Donchian default in B4 as the active control (breakout vs breakout); the reversal arm is itself the opposite-direction control.

---

## B6. Ichimoku

**Idea.** Five lines: Tenkan (9-period midpoint), Kijun (26), Senkou A and B (the cloud, plotted 26 periods ahead; B uses 52), and Chikou. Long when price is above the cloud and Tenkan is above Kijun. Sources differ on cloud on/off, displacement, settings, and exits.

**Source variants (10).**

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| ICH-V1 Godric (S4 and S3 card) | Long while the close is above the cloud (9/26/52) and Tenkan above Kijun; Kraken daily BTC, before fees | MEASURED | +12.9% / +8.5% / +61.8% a year (since ETFs / five years / since 2016) against hold +20.1% / +4.9% / +61.5%; worst drop 34% / 36% / 49%; 7.5 round trips a year; fees at 0.25% a side cost about 4 points a year. |
| ICH-V2 Backtesting Arena Tenkan–Kijun cross without cloud, 9/26/52 (S48) | Binance daily, Jan 2018 to 13 Oct 2026; in the market 53% of days | MEASURED | BTC +31.2% a year (+29.0% after fees) against hold +23.1%; worst decline 54% against 81%; beat holding on 7 of 10 large coins; 30 random Tenkan/Kijun pairs (5 to 80 days): 9/26 at the 53rd percentile (ETH 58th); 10/30/60 beat holding on 6 of ten coins, behind on 3, level on 1. |
| ICH-V3 cloud filter variants (S48) | Cloud added to the cross | MEASURED | Cloud variant lower than no-cloud on all ten coins (trades cut from 128 to 41 per coin); unshifted cloud beat shifted on 8 of 10 (median 15.5% to 20.2%). |
| ICH-V4 Central Command 4h (S52) | Tenkan(20) crosses above Kijun(60) and close above both cloud edges, exit close below Kijun(60), stop 2.5 ATR(14); settings 20/60/120 chosen on Oct 2023 to Jul 2025 | MEASURED (platform report) | Whole test +302.1%, 355 trades, win 34%, profit factor 1.82; out-of-sample +25.2%, profit factor 1.39, 140 trades; 20 other coins on new data −21.9%, profit factor 0.78; double fees +20.7%; only 2 of 10 add-ons improved the result (volatility floor 1.39 to 1.88; breakeven after 1R); platform verdict "Mixed" (confidence 75); daily EMA200 filter reduced out-of-sample profit factor 1.39 to 1.35. |
| ICH-V5 Keel (S49) | Hyperliquid perps 2024-08-15 to 2026-12-01 net of fees, slippage and funding | MEASURED (platform) | BTC 4h long/short −38.2% (Sharpe −0.49, 263 round trips); BTC 1d long/short +95.8% (Sharpe 1.09, 35 round trips); basket on 4h +41.0%; made money in 4 of 8 runs; holding −35.6% over the window. |
| ICH-V6 CoinQuant daily (S50) | Daily BTC 2018 to 2026, 9/26/52; entry close above Kumo and Tenkan crosses above Kijun | MEASURED (platform; few trades) | +182.07% on 12 trades, profit factor 1.95, win 50%, max drawdown 56.26%, in the market 22.16%. |
| ICH-V7 MakeEA (S51) | BTCUSDT 1d, 2022-12-01 to 2026-12-01, 0.10% fee plus 0.05% slippage, in-sample 70% / out-of-sample 30%; buy when Tenkan crosses above Kijun and the close is above the displaced cloud; exit close below Kijun | NOT READ (rules read; out-of-sample numbers did not extract; the page carries an "out-of-sample collapse" flag) | — |
| ICH-V8 Strategya Ichimoku benchmark | Listed on the benchmark page | NOT READ | — |
| ICH-V9 Chikou and other readings | Chikou span confirmation | NOT MEASURED | No source tests it separately. |
| ICH-V10 Godric note on all trend bots (S5) | EMA 9/21 and Donchian beat holding; golden cross did not (before fees) | MEASURED | See B1 and B4. |

**Default code-ready spec: ICH-D.** Daily closed bars; Tenkan = (highest high + lowest low)/2 over 9; Kijun over 26; Senkou A = (Tenkan+Kijun)/2 plotted 26 bars **forward** (so the cloud used at bar t is computed from bars up to t−26); Senkou B over 52 plotted 26 forward. Enter long next open after the close where Tenkan crosses above Kijun and the close is above both cloud edges; exit next open after the close below Kijun; stop 2.5 ATR14; long-only. Arms: no-cloud (cross only, S48), unshifted cloud (S48), settings 10/30/60 and 20/60/120 (S48, S52). Grid: (conversion, base, span B) from the random-pair method in S48: draw 30 random (Tenkan, Kijun) pairs 5 to 80 days with Kijun > Tenkan.
**Data and ten-year check.** Price only; ten years exist for BTC and ETH.
**Matched control.** The **random-pair percentile** (S48's design): the default's rank among 30 random Tenkan/Kijun pairs at the same costs; EMA 9/21 (B1) as the active control; random-timing with the same trade count and mean hold; buy-and-hold.

---

## B7. Wyckoff

**Idea.** A narrative model of accumulation and distribution: trading ranges, selling climax, automatic rally, secondary test, spring (a break below the range that is reclaimed), sign of strength, last point of support, and phases A to E, driven by a "composite operator".

**What can be coded objectively.**
- **Trading range**: N-bar range with height ≤ a threshold (S53: 96 bars and ≤5%; S55: 20-bar range; S56 excerpt: 30-day range ≤ 20%).
- **Spring / undercut and reclaim**: the low goes below the range low and the bar closes back above it (S53, S55, S56). Optional volume condition (S55 V1/V2).
- **Upthrust** (mirror at the range high).
- **Selling climax as a bar**: the volume-and-range pattern in A5.
- **Sign of strength**: close above the range high on volume above a multiple of average (proposal).
- **Time-stop and target**: fixed R or range-high target.

**What cannot be coded objectively (as sources describe it).**
- Phase labels A to E, "automatic rally", "secondary test", "last point of support": they are named in hindsight from the whole pattern (S54 says this plainly: only the spring is objective).
- The "composite operator" and "effort versus result" judgements (volume against price progress) without a numeric proxy.
- Distinguishing accumulation from distribution in real time; the same range can be read either way (S54).
- Wyckoff's point-and-figure "count" targets are an additional manual method (untested here; M-0138 in T0).

**Source variants (7).**

| Variant | Settings | Tag | Evidence as printed |
|---|---|---|---|
| WY-V1 Hedonist N-123 spring (S53) | `range_96` height ≤ 5%; spring = low within (0.99 × range low, range low) and close above range low; long on the reclaim close; stop below spring wick; take-profit 2R; 12-hour cap | MEASURED (verdict "KILLED") | n = 2,058 trades; −0.21% per trade, profit factor 0.59. The page notes heavy course marketing of the pattern in 2024 to 2026. |
| WY-V2 Hedonist accumulation/distribution schematic (S54) | Schematic with phases | MEASURED / opinion (the page is internally inconsistent with S53: it reads "thin but real edge" while S53 reads killed) | Only the spring is objective; phases A to E, LPS and SOS are hindsight-only. |
| WY-V3 Backtesting Arena spring, pre-registered (S55, 2026-07-28) | Pivot low (6 bars either side) at the bottom of a 20-bar range; spring = undercut and reclaim at the close; ten pairs by 2020 volume; daily; 0.20% round trip; volume variants V0/V1/V2; placebo RSI(14) cross above 30 | MEASURED | No-volume spring, 5-day: 332 events, −1.18% against the base rate (interval −2.26% to −0.10%); 10-day −1.06%. V1 (high volume) 20-day +2.09% (197 events; interval crosses zero); V2 under 30 events; placebo ≈ 0 (312 events); Deflated Sharpe fails across all twelve tests. Cites Osler (2005) on stop clusters making breaks accelerate. |
| WY-V4 Godric spring card (S3) | Buy a false break of the 60-day range; Kraken BTC daily | MEASURED | +10.2% / +1.4% / +8.5% a year; 22 trades since 2016; in the market 17% of the time; worst drop 21% / 39% / 46%; 2.0 round trips; does not check that the prior 60 days were sideways or volume. The "smart-money concepts" card on the same page: −9.0%. |
| WY-V5 The Bid & Ask spring/liquidity-sweep (S56, excerpt) | Inside a 30-day range (height ≤ 20%), a day that pierces the range low intraday (wick ≥ 0.5% below) and closes back inside | MEASURED (excerpt; page unfetched) | The excerpt says "thesis (rejected)"; no figures read. |
| WY-V6 Finaxion "buying the accumulation" (S57, excerpt; page now removed) | Mechanical accumulation proxy | MEASURED (excerpt) | Crypto daily: beat holding in 27 of 921 combinations; 19 of 481 markets beaten; versus index −7.9 points a year; total return 167.7%, Sharpe −0.05, max drawdown −45.2%, 178 trades; "out of sample overfit" on another row. |
| WY-V7 Selling-climax / sign-of-strength bar rules | Volume-and-range bars | see A5 (VR-V1 to V8) | — |

**Default code-ready spec: WY-D (spring only).** Daily bars. Range: highest high and lowest low of the previous 20 bars (excluding today); range low L is a **confirmed pivot low** (k=6 on each side, i.e. known 6 bars later) located in the bottom of the range. Spring bar: low < L and close > L. Entry: next open. Stop: below the spring low (0.25 ATR buffer). Target: 2R or the range high, whichever is nearer; time stop 10 bars. Long-only. Volume arms: V0 none, V1 volume ≥ 1.5 × 20-day average, V2 volume ≥ 2×. Grid: range length ∈ {20, 60, 96}, pivot k ∈ {3, 6}, volume arm, target ∈ {2R, range high}. Report events and trades before results.
**Data and ten-year check.** OHLC and Coinbase volume; ten years exist for BTC and ETH (single venue volume; see A5).
**Matched control.** The three controls from S55: (1) base-rate forward return over all bars (report difference with a bootstrap interval); (2) a placebo trigger of RSI14 crossing above 30; (3) the no-volume spring versus the volume variants. Add: random entry with the same stop and target and trade count; DSR across all arms tested.


---

# Summary table (rule in one line, number of source variants)

| Entry | Rule in one line | Source variants (this file) |
|---|---|---|
| A1 M-0128 trendline break/bounce | Pivot k=5 (high/low), line through ≥3 touches (or the last two pivot highs), buy a close beyond the line by ≥ m ATR, structure stop, 2R or line exit; four placebos | 13 |
| A2 M-0131 channels | OLS channel on last N closes ±k SD; buy a close above the previous upper band, exit at the middle (break arm); first close at the lower band after one above (bounce arm); log scale default | 8 |
| A3 M-0139 weekly filter | Last closed weekly close above the 20-week SMA gates the daily rule; compare with the unfiltered rule, filter-only hold and a placebo filter | 11 (2 are earlier block-2 sources) |
| A4 M-0125 Dow-style confirmation | Bull signal when BTC and ETH have both closed above their own secondary-reaction highs (no day limit in the sources); long until the mirrored bear signal; BTC-only, ETH-only and shifted-ETH controls | 6 (crypto performance: not measured) |
| A5 M-0136 volume-confirmed reversal day | N-day low, close in top third, volume ≥ m × 20-day average (optional RSI < 32); buy next open, hold 5 to 20 days; controls without volume and with shuffled volume | 9 |
| B1 dual MA crossover | Daily EMA 9/21, long when fast above slow, next open | 12 |
| B2 plain RSI | RSI14, buy when it crosses back above 30, sell above 70, no stop (second arm: 2 ATR stop, exit at 50) | 9 |
| B3 MACD | MACD(12,26,9) signal-line cross, long while MACD above signal, daily | 8 |
| B4 Donchian | Weekly 20-in / 10-out close breakout; daily rows are in block 1 | 7 new rows (plus the block 1 TR-* rows by cross-reference) |
| B5 Bollinger | Daily (20,2): long on a close above the upper band, out below the middle, stop 2 ATR; reversal arm as control | 10 |
| B6 Ichimoku | Daily 9/26/52: Tenkan crosses above Kijun and close above the cloud, exit close below Kijun, stop 2.5 ATR; no-cloud and random-pair controls | 10 |
| B7 Wyckoff | Spring only: undercut of a confirmed 20-bar range low and reclaim at the close; volume arms; objective phases cannot be coded | 7 |

# Hype and pump flags (plain statements)

- Strategy marketplaces and tool vendors sell what they test: QuaTick (S9), PickMyTrade (S8), Excavo (S11), MarginPad (S28), ChartCrypto (S27), BBL (S31), MakeEA (S51), CoinQuant (S45, S46, S50). Their win rates, total returns and drawdowns are shown without matched controls unless named above.
- Screenshot-style or tiny-sample numbers: S46 (6 trades, 83.3% win, 976.6%), S15 (profit factor 4.8 with a 2.63% drawdown), S50 (12 trades), S45 (13 trades), S10 (18 to 21 trades per market), S11 (60% win claim).
- Single-event artefacts: S16 (+403.8% from one +156.68% week); Donchian and golden-cross rows where 2020 supplies a large share (S35: +237R of +585R).
- Course-culture pattern: S53 describes the Wyckoff spring as heavily marketed in 2024 to 2026 and kills it.
- Dow newsletters (S21 to S23) show hand-picked examples with no count of false signals.
- No pump-and-dump token pages were used in this file.

# Excerpt-only numbers in this file (search excerpt read, page not read)

- S11 Excavo: 60% win rate on BTC daily (page returned HTTP 402).
- S15 chanu_lev10k metrics (+54.89%, win 57.8%, profit factor 4.816, drawdown 2.63%).
- S16 Stratmill weekly regime (+403.8%, +156.68% single week, drawdown 62.1%, Sharpe 0.536).
- S17 Stratmill multi-timeframe (Sharpe 0.43, CI −0.36 to 0.77, +225.43%, 30 trades, DSR 0.0038; a second block: 166 trades, Sharpe 0.65, +79.75%, drawdown 14.28%, win 30.7%; not resolved which belongs to which version).
- S29 Stratmill volume climax (844 trades, Sharpe −1.77, profit factor 0.66, −69.6%).
- S30 rlxbt (25 trades, win 52%, +2.447% against +179.35%).
- S31 BBL (hit rate about 50/50; no numbers).
- S42 PerpRoom (69.8% of trades won, lost 27.6%).
- S44 Arda SSRN (direction only).
- S56 The Bid & Ask ("rejected"; no numbers) and S57 Finaxion (27 of 921; 19 of 481; −7.9 points a year; +167.7%; Sharpe −0.05; drawdown −45.2%; 178 trades).
- S59 Keel golden cross (Sharpe 0.83, +92.0%, 30.4% drawdown, 55 trades) and S60 Regime blog (BTC +41%, −52%, 42% win; ETH +41%, −48%, 39%).
- S10 ETHUSDT report (21 trades, win 42.9%, profit factor 1.50, +6.0%).
- S47 Strategya: the headline sentence (34.4% a year, 53.9% worst drop, MAR 0.64 against 0.18) is from the search excerpt; the rule and trade-count lines were read on the fetched page.
- S19 Backtesting Arena Bull Market Support Band (rule only).
- TL-V11 Reddit "72% win rate" headline, DON-V7 Stratsemble (+75.1 points, Sharpe 0.55).
- S51 MakeEA: rules read; the out-of-sample numbers did not extract and are not used.

# Coverage notes

- **Read in full or in the relevant tables:** S1 to S10, S12 to S14, S18, S20 to S28, S32 to S41, S43, S45 to S55. S6 (Russian) was read through the page-fetch tool's text; S26 and S32 are long PDFs read for the sections cited; S33 read in full (tables 1 and 2).
- **Not read:** S11, S16, S17, S19, S29, S30, S31, S42, S44, S56, S57, S58, S59, S60 (see excerpt list), plus the Strategya MACD and Ichimoku benchmark rows and the Godric squeeze card.
- **No measured result found** for: weekly-filter wrapped around a trendline or channel rule; BTC/ETH Dow confirmation rule; trendlines on weekly bars; log-versus-arithmetic trendline difference; pivot-parallel channels; Chikou-span confirmation.
- **Not codable on the ten-year set:** taker-side volume, open interest, liquidation and funding variants (M-0140 style); the absorption indicator of S31 beyond a proxy; Wyckoff phase labels.
- **Wyckoff plainly:** only the spring (with or without volume), the upthrust, a volume-defined climax bar and a range-break "sign of strength" can be coded objectively. Phase labels, the composite operator and "effort versus result" cannot be coded without inventing numbers, and the one independent pre-registered test (S55) found no edge after the Deflated Sharpe check.
- Dates: all pages accessed 2026-12-06 (America/Denver, MST). Publication dates are as printed; "not stated" means the page showed none.

# Firecrawl log

Cap for the whole job: 60 credits (single-page `firecrawl_scrape` only; free tools first; no crawl, map, search, extract, agent, deep research or batch).

| # | Tool | URL | Reason | Result | Credits | Running total |
|---|---|---|---|---|---|---|
| 1 | firecrawl_scrape | https://stratbase.ai/en/blog/turtle-trading-strategy-modern | block 2 job: full read of block 1 source #44 after free routes failed | SSL certificate error, no content | counted 1 | 1 |
| 2 | firecrawl_scrape | https://www.pumppill.org/learn/does-the-golden-zone-work-on-memecoins | block 2 job | Cloudflare 522 error text | 1 | 2 |
| 3 | firecrawl_scrape | https://stratmill.com/research/en/strategies/[agent-id] | block 2 job | Internal Server Error | 1 | 3 |

**This job (TA fold-in): no Firecrawl calls. Running total stays 3 of 60 credits.** Under Lead Brain's rule of Dec 6, 2026 (a page that fails on one route is marked unread and no credit is spent on a second route), the pages that failed on the free routes (Stratmill strategy pages S16, S17, S29; rlxbt S30; Excavo S11; The Bid & Ask S56; Finaxion S57) were left unread rather than scraped. Pages that failed with curl but loaded through the free WebFetch route (smart-lab S6 and the Gerritsen PDF S33) are not Firecrawl calls.

*End of file.*

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
