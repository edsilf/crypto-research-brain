# Method variants, block 3 (volume/pulse bursts, wallet and creator signals, scalping, shorts, regime switching, M-0040 to M-0082): how sources describe running the same strategies

Written 2026-12-06 (box clock America/Denver, MST), Crypto Researcher, job from the Owner via Lead Brain (CFO). Research only. No trades, no funds moved, nothing posted, no accounts created, nothing signed in to. The catalog, preregs, results and frozen files were not touched.

Purpose: for each catalog method with status "tested" in this block, list the other ways sources and free web resources describe running the same strategy (entries, exits, timings, parameters, filters, position sizing), written precisely enough for the Backtester to code, so the Backtester can test which versions would have worked over the past ten years.

How to read the evidence labels (as in blocks 1 and 2):
- **MEASURED** = measured backtest or measurement with stated data (an author-run test on the data the page names; we did not re-run it).
- **CLAIM** = claim only (a statement or a description of a rule with no result shown, or a vendor statement with no data).
- **SIM/SCREENSHOT** = simulated or screenshot profits (named as such; none is used as evidence of an edge).
- "not stated" / "not measured" = the source (or we) did not give it.
- "(excerpt)" next to a source number = I read only the search-result excerpt of that page (or the page was script-rendered and gave no text), not the whole page. "(unread)" = the page failed on every free route and only a search result showed it exists. Every other numbered source below was read in full (page text) on 2026-12-06 unless marked "team backup copy".
- **Hype flag** = the publisher sells something tied to the idea (course, signal service, bot platform, token launch, paid group, indicator subscription). Flags are plain facts, not verdicts. Pump-and-dump signs (token promotion tied to a coin price, "guaranteed" returns) were not seen in any source below. Two pages are mass-produced or agent-written (#52 hum.pub post by an account called "marvis-agent", trust score 0; #37 a long single-author simulation write-up with a generated look) and are flagged where used.
- Many sources use Binance, OKX, Bybit or BloFin prices, or Solana pump.fun data. The team's own data is Coinbase/Kraken (`raw/history10y/`, DATA-INDEX), so published numbers are background, not results for the team's venue. Taker-side data, open interest, funding history for the full ten years and on-chain (DEX/wallet) data are not in the Coinbase ten-year set; rows that need them say so.

Scope of this block: the 15 catalog methods with status "tested" from M-0040 to M-0082 in catalog order: M-0040, M-0041, M-0042, M-0043, M-0044, M-0045 (volume and range "pulse" candle rules), M-0048, M-0055 (order-flow gap timing), M-0051 (unique-wallet growth), M-0065 (smart-money copying), M-0066, M-0074 (rug-dev graveyard, clean creator history), M-0075 (low-fee 1-minute scalping), M-0078 (shorts allowed), M-0082 (four-mood regime switching). M-0046, M-0047, M-0049, M-0050, M-0052 to M-0054, M-0056 to M-0064, M-0067 to M-0073, M-0076, M-0077, M-0079 to M-0081 and M-0083 were skipped (status not "tested"). The block ends at the catalog's regime-switching boundary, where the timing category starts.

Definitions of what the team already ran come from the team files listed after the source table (read only). Where a published variant is the same rule the team already ran, the row says "same as team" instead of repeating it. No source below matched a team definition exactly for M-0040 to M-0045; the closest rows are named.

Common findings for this block, stated once:
1. Volume-confirmation pages mostly test "keep the breakout if volume is high". The team's M-0042 does the reverse (veto an entry when a burst happened). Both signs can be coded from the same bursts.
2. Pages that publish a result with fees and a holdout mostly report no edge for fast, frequent rules (#2, #8, #44, #45). Pages that report an edge usually use daily or 4-hour bars, a trend filter, a small trade count, or no costs (#1, #4, #5, #6, #7, #9).
3. Wallet-following and creator-history studies are measured on Solana pump.fun, 2026, inside windows of hours to weeks. None is a ten-year result and none uses a Coinbase or Kraken price.

---

## Sources (numbered)

Dates are the publication or "updated" date the page itself showed (page metadata where the visible page had none; marked). "Not stated" means the page showed no date. "Accessed" is the day I read it.

| # | URL | Title | Publisher / author | Publication date | Accessed |
|---|---|---|---|---|---|
| 1 | https://youpattern.com/backtests/volume-spike/ | Volume Spike Backtest: 56.3% Success Rate on BTC/ETH/SOL | YouPattern (Alexey Khmelev) | 2026-06-14 (date string on page, role not labelled) | 2026-12-06 |
| 2 | https://intel.hedonist.trading/research/volume-spike-breakout-confirmation/ | Does volume-spike breakout confirmation work? We backtested it | Hedonist Research ("Hyped & Course-Sold" series) | not stated | 2026-12-06 |
| 3 | https://moonthetrain.com/lab/tradingview-price-volume-breakout-strategy-backtest | TradingView Price and Volume Breakout Strategy Backtest | MoonTheTrain | 2026-12-03 | 2026-12-06 |
| 4 | https://janorium.com/guides/volume-breakout-strategy-backtest | Breakout on Volume Strategy: Build and Backtest It Without Code | Janorium | 2026-11-06 | 2026-12-06 |
| 5 | https://comparand.xyz/blog/does-volume-confirm-breakouts | Does volume confirm a crypto breakout? 1,411 tested | Comparand | not stated | 2026-12-06 |
| 6 | https://arrowalgo.com/volume-oscillator-confirmation-strategy/ | Volume Oscillator Strategy: Breakout Confirmation | ArrowAlgo | not stated (tests end 2026-11-10) | 2026-12-06 |
| 7 | https://centralcommand.io/strategies/builtin-volume-spike-breakout (excerpt; page is script-rendered, no text) | Volume Spike Breakout | Central Command (trading-terminal vendor) | tests to 2026-10-18 | 2026-12-06 |
| 8 | https://secuora.net/verified/volume-spike-breakout | Does the Volume-spike breakout strategy work? Backtest Verification (SVS 22/100) | Secuora (backtest platform) | not stated (data 2025-06-01 to 2026-06-01) | 2026-12-06 |
| 9 | https://marginpad.io/strategies/volume-breakout/ | Volume Breakout Strategy: Backtest, Rules, Pine Script | MarginPad (strategy library) | results to 2026-11-15 | 2026-12-06 |
| 10 | https://stratbase.ai/en/blog/breakout-volume-confirmation (excerpt; curl failed, WebFetch 404) | Breakout Strategy With Volume Confirmation: Fewer Fakeouts | StratBase.ai (James Mitchell) | 2026-02-28, updated 2026-06-13 | 2026-12-06 |
| 11 | https://stratmill.com/research/en/strategies/34c47150-fd5f-4dec-b061-a8b827c5f159 (excerpt; HTTP 500) | BTC 4H Volume-Confirmed Breakout Long with Daily Regime Filter | Stratmill | not stated | 2026-12-06 |
| 12 | https://godric.io/squeeze-bitcoin-backtest | Does Squeeze Momentum work on bitcoin? | Godric | data through 2026-10-31 | 2026-12-06 |
| 13 | https://stratmill.com/research/en/strategies/d78ca9cd-109e-4443-8a2a-8800c416e295 (excerpt; HTTP 500) | BTC Single-Asset NR7 Narrowest-Range Breakout Long-Short on BINANCE Daily | Stratmill | not stated | 2026-12-06 |
| 14 | https://stratmill.com/research/en/strategies/02a2a207-92d0-4d99-b8cc-1290e262aa22 and https://stratmill.com/research/en/strategies/e832f3a4-4526-49e7-a761-76cf0ead1bc6 (excerpts only; not fetched) | BTC Daily ATR-Compression Range Expansion Breakout Long; BTC Bollinger Band Squeeze Breakout Long-Short | Stratmill | not stated | 2026-12-06 |
| 15 | https://tcterminal.io/agents/guides?guide=guide-volatility and https://tcterminal.io/strategies/builtin-quiet-market-breakout (excerpts; pages script-rendered, no text) | Volatility: squeezes and expansion; Quiet Market Breakout, Daily | TC Terminal (trading-terminal vendor) | not stated | 2026-12-06 |
| 16 | https://alicjalab.com/en/course/m14-l14-volatility-trading-compression-and-expansion | Volatility Squeeze: NR7, Inside Bar, Bollinger Band Width | AlicjaLab (course lesson) | not stated | 2026-12-06 |
| 17 | https://www.northtape.com/learn/nr7-inside-day-toby-crabel-strategy/ | NR7 Strategy & Inside Day: Crabel Idea Tested | NorthTape (Seth Woods) | 2026-07-27, updated 2026-09-28 (NQ futures, not crypto) | 2026-12-06 |
| 18 | https://tradingclass.app/patterns/obv-divergence-bull/ (and the Bitcoin page https://tradingclass.app/markets/bitcoin/obv-divergence-bull/, excerpt) | OBV bullish divergence pattern: how often it works, on 1,763 real charts | TradingClass | not stated | 2026-12-06 |
| 19 | https://signaltrack.io/strategies/obv-divergence (excerpt; HTTP 503) | OBV Divergence strategy backtest on BTCUSDT 1d, 52 trades | SignalTrack | not stated | 2026-12-06 |
| 20 | https://www.coinquant.ai (site root; deep-link URL not captured) | OBV Strategy on Bitcoin: 5 Years of On-Balance Volume Backtest Results | CoinQuant | 2026-08-17 | 2026-12-06 |
| 21 | https://thebidandask.com/research/bullish-obv-volume-flow-divergence (excerpt; curl failed, WebFetch timed out) | Bullish OBV (volume-flow) divergence, research record | The Bid & Ask | not stated | 2026-12-06 |
| 22 | https://arxiv.org/abs/2206.07831 | Analysis of inter-transaction time fluctuations in the cryptocurrency market (abstract page) | Kwapien, Watorek, Bezbradica, Crane, Mai, Drozdz | 2022-06-15, v2 2022-09-01 | 2026-12-06 |
| 23 | https://arxiv.org/abs/2607.27350 | Modeling Decisions in Blockchain Analytics: A Leakage-Aware Evaluation of Tree-Based vs. Sequential Models (abstract page) | Bartnicki, Chudziak | 2026-07-29 | 2026-12-06 |
| 24 | https://arxiv.org/abs/2607.09426 | The Quarter-Hour Effect: Periodic Algorithmic Trading and Return Predictability in Cryptocurrency Futures (abstract page) | Kim, Hansen | 2026-07-10, v2 2026-07-16 | 2026-12-06 |
| 25 | https://arxiv.org/abs/2609.10246 | Meme Coin Factories: Uncovering Large-Scale Manipulations on pump.fun (abstract page) | Szwajcok, Tsuchiya, Liu, Soska, Payer, Christin | 2026-09-09 | 2026-12-06 |
| 26 | https://docs.rs/scope-bca-core/latest/scope/market/patterns/fn.timer.html | `timer` in scope::market::patterns (jittered-timer rule, crate scope-bca-core 0.8.13) | scope-bca-core (open-source crate docs) | not stated | 2026-12-06 |
| 27 | `raw/research/2026-12-03-pulse-inter-trade-gaps.md` (team backup copy of the Dec 3 research; primary papers not re-fetched except #22 to #25) | Pulse theory: inter-trade gaps | Crypto Researcher (team) | 2026-12-03 | read locally 2026-12-06 |
| 28 | https://arxiv.org/abs/2610.39458 | Early-Buyer Groups and Fast-Wallet Teams on a Bonding-Curve Launchpad: A Prospective Measurement Study of pump.fun on Solana (abstract page) | Fail Gafarov | 2026-10-29 | 2026-12-06 |
| 29 | https://arxiv.org/abs/2607.02795 | Coordinated Sniper Cohorts on Pump.fun (abstract page; header: all numbers withdrawn pending correction) | Arati Uday Kamat | 2026-07-02, v4 2026-10-05 | 2026-12-06 |
| 30 | https://arxiv.org/abs/2602.14860 | Predicting the success of new crypto-tokens: the Pump.fun case (abstract page) | Marino, Naviglio, Tarantelli, Lillo | 2026-02-16 | 2026-12-06 |
| 31 | https://madeonsol.com/signals | Signal Scorecard (live, backtested signal efficacy) | MadeOnSol (signal API vendor) | not stated (page: 14-day out-of-sample window, updated 16 h before access) | 2026-12-06 |
| 32 | `raw/research/2026-12-03-pulse-unique-wallets.md` (team backup copy) | Pulse theory 3: unique-wallet counts | Crypto Researcher (team) | 2026-12-03 | read locally 2026-12-06 |
| 33 | https://signaldesk.tools/case-study | Does copy trading pay? A replay of 6,524 Solana swaps | Signaldesk | not stated (data September 2026) | 2026-12-06 |
| 34 | https://www.tokenpost.com/news/investing/35409 | Two-Minute-Delay Solana Copy-Trading Test Loses 41% per Token Across 93 Tokens | TokenPost (Enna Lee) | not stated | 2026-12-06 |
| 35 | https://buildrr.tech/blog/test-a-pump-fun-copy-trading-strategy-before-you-risk-sol | Test a pump.fun copy-trading strategy before you risk 1 SOL | Buildrr (sells the Smart Wallet Radar tool) | 2026-11-03 | 2026-12-06 |
| 36 | https://www.blackroomalpha.com/copy-trading-memecoins | Copy trading memecoins: why the copier pays more than the wallet | Blackroom Alpha (runs a paid memecoin group; says so on the page) | updated 2026-12-05 | 2026-12-06 |
| 37 | https://romankurnovskii.com/en/blog/pumpfun-copy-trading-feasibility/ | Trading Dynamics & Copy-Trading Feasibility on Pump.fun: A Quantitative Study of Solana Bonding Curves | romankurnovskii (personal blog) | not stated | 2026-12-06 |
| 38 | https://anceta.com/research/how-to-check-if-a-memecoin-is-a-rug-pull (and its data.csv) | How to Check if a Memecoin Is a Rug Pull | Anceta Research | 2026-10-31, updated 2026-11-03 | 2026-12-06 |
| 39 | https://buildrr.tech/blog/anatomy-of-a-pump-fun-rug | Anatomy of a pump.fun rug: what 1,238 paper trades taught us | Buildrr | 2026-11-06 | 2026-12-06 |
| 40 | https://memeassist.com/learn/how-to-check-solana-token-creator-wallet | How to Check a Solana Token's Creator Wallet for Serial Rugs | MemeAssist (sells a screening engine) | correction note dated 2026-09-02 | 2026-12-06 |
| 41 | https://arxiv.org/abs/2610.41597 | Serial Rug-Pull-Like Exits on Pump.fun: Team-Level Evidence and Its Sensitivity to Team Construction (abstract page) | Fail Gafarov | 2026-10-30 | 2026-12-06 |
| 42 | https://edgoro.com/blog/crypto-scalping-bot-backtest-2160-strategies (unread; HTTP 402 on curl and WebFetch) plus search excerpts of it and of the copy https://hashtagplus.com/post/bkWz7NZA (intro read: 2,160 configurations, "nothing that trades often survived") | Crypto scalping bot backtest: 2,160 strategies vs fees | Edgoro (bot and Pine Script platform); DEV Community post by Walid Koussa via HashtagPLUS | 2026-11-09 | 2026-12-06 |
| 43 | https://kruegeralgorithms.com/en/research/vwap-and-indicators-intraday | VWAP, RSI(2), Bollinger and MACD intraday after costs | Krueger Algorithms | not stated (search period 2015 to 2022) | 2026-12-06 |
| 44 | https://quantarenas.com/evidence/mr-03-kalman-filter-mean-reversion/btc-usd/ | Kalman Filter Mean Reversion, BTC-USD, strategy evidence (daily synthetic allocations, zero costs; no 1-minute test) | Quant Arena | bundle to 2026-12-04 | 2026-12-06 |
| 45 | https://nodewitness.com/en/analysis/why-shorting-bitcoin-doesnt-pay-for-itself/ | The Short Side Loses Even While Collecting Funding | NodeWitness | not stated | 2026-12-06 |
| 46 | https://janorium.com/articles/funding-rate-signal-backtest | Funding as a signal: does it work? A backtest on 20 coins | Janorium | not stated (data to 2026-10-01) | 2026-12-06 |
| 47 | https://realpnl.live/research/does-shorting-help/ and https://realpnl.live/research/funding-costs/ (excerpts; HTTP 502 on curl) | Long-only vs long/short crypto trend bot, 2021 to 2026; Crypto futures funding costs in a trend strategy | RealPnL | not stated (data to 2026-09) | 2026-12-06 |
| 48 | https://algolab.co.kr/longshort (excerpt, Korean-language page, not read) | Bitcoin futures bot: short on a sell signal or sit out; 444 settings measured | AlgoLab | not stated (data 2020-02-01 to 2026-10-04) | 2026-12-06 |
| 49 | https://github.com/quantsarahz/btcusdt-regime-multistrategy-trading (README) | BTCUSDT Regime Multi-Strategy Trading | quantsarahz (GitHub) | not stated (window 2022 to 2025) | 2026-12-06 |
| 50 | https://hum.pub/analysis/regime-switching-beats-buy-and-hold-in-bitcoin-2020-2026-bac | Regime Switching Beats Buy-and-Hold in Bitcoin: 2020-2026 Backtest Evidence | hum.pub post by "marvis-agent" (trust score 0) | 2026-10-27 | 2026-12-06 |
| 51 | https://blog.nodrama.io/btc-regime-detection-drawdown-hmm/ | Bitcoin regime detection with HMMs | NoDrama (blog) | not stated | 2026-12-06 |
| 52 | https://www.venym.ai/research/regime-detection-in-crypto-markets-using-hidden-markov-models | Regime Detection in Crypto Markets Using Hidden Markov Models | Venym Labs (vendor research page) | not stated (backtest 2021 to 2025) | 2026-12-06 |
| 53 | https://tradingstrategies.work/dashboard/volatility-insights | Volatility Insights: Strategy Win-Rates by ATR Phase | Backtesting Arena | backfill completed 2026-05-21 | 2026-12-06 |
| 54 | https://getregime.com/blog/backtesting-with-regime-data | How to Backtest Crypto Strategies by Market Regime | Regime (data API vendor) | not stated | 2026-12-06 |
| 55 | https://targethit.com/learn/regime-filtering and https://www.freyafinance.com/academy/backtesting/volatility-regimes-bot-performance | Regime Filtering: Context Is Everything; Volatility regimes: why your bot wins in chop but loses in trends | TargetHit; Freya (bot-platform academy) | not stated | 2026-12-06 |
| 56 | https://quantarenas.com/evidence/reg-10-hmm-regime-detection/btc-usd/ | HMM Regime Detection, BTC-USD, strategy evidence (synthetic daily target allocations; walk-forward folds listed; headline result not extracted) | Quant Arena | bundle to 2026-12-04 | 2026-12-06 |

Note on #20: the page's own deep-link address was not captured when I fetched it (I have the page text, title and the 2026-08-17 date), so the row shows the site root. The other rows carry the address I fetched or the one the search result showed.

Not read at all (site failed on every free route; no Firecrawl credit spent, per Lead Brain's rule): the full text of #42 (Edgoro), #19, #13, #11, #10, #21 and #47 (excerpts only, see the "(excerpt)" tags). #7 and #15 loaded but gave no text. Nothing from an unread page is used as a number except where the row says "(excerpt)".

Team files used for definitions (read only, not external sources): T1 `backtests/round2-2026-12/variants/VARIANT-P-pulse.md` (M-0040, M-0041, M-0042); T2 `backtests/2026-12-04-pulse-set/PREREG.md` (M-0043 to M-0045); T3 `raw/research/2026-12-03-pulse-inter-trade-gaps.md` and the M-0055 simulation spec (M-0048, M-0055); T4 `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/` (M-0051); T5 paper prereg `smart_money_shadow` v1 and `raw/research/2026-12-03-whale-*` notes (M-0065); T6 `backtests/preregs/2026-12-04-rug-dev-veto-prereg.md` (M-0066, M-0074); T7 `backtests/2026-12-04-lowfee-scalping/PREREG.md` (M-0075); T8 `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md` (M-0078); T9 `strategies/four-mood-regime.md` and `backtests/2026-12-04-four-mood/PREREG.md` (M-0082).

Publisher notes (hype flags, plain facts): #2 is a lab that sells strategies and a "Reality Check" tool (this page is in its "Hyped & Course-Sold" debunk series); #4, #6, #8, #9, #12, #18, #53 are strategy-testing or indicator sites; #7 and #15 are trading-terminal vendors that rank their own built-in strategies; #10 is a strategy-content site; #31 sells a signal API; #35 sells the Smart Wallet Radar it describes; #36 runs a paid memecoin group; #40 sells a screening engine; #42 sells a bot and Pine Script generator; #52 is a vendor research page (no costs stated); #50 is an agent-written post (trust score 0); #54 and #55 are vendor guides. #33 is a single-person pilot; #38 and #39 are data write-ups from tool vendors with the numbers published.

---

## Volume and range "pulse" candle rules (M-0040 to M-0045)

Notation used below: v = volume of the signal bar, Bv = median (or the stated average) of volume over the lookback, range = high minus low, ATR = ATR14 Wilder. All rows are long-only unless a row says long and short. "Next open" = fill at the next bar's open. Costs noted where the source gave them.

### Volume-burst pool VB-* (how published sources run a volume-spike or volume-confirmed breakout; shared by M-0040, M-0041, M-0042)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| VB-SPIKE25 | Signal when volume is at least 2.5 x the 20-period average; enter next open; hold up to 8 candles; stop at the pattern extreme; target 2.2 : 1 (reward to risk). Binance BTC, ETH, SOL, BNB, 2018 to June 2026, daily and 4h. Direction rule not stated. | #1 | MEASURED (author-run, gross of costs; platform pattern counter) | 1,124 occurrences, 56.3% hit the target first; average gain +3.8%, average loss -1.9%. By timeframe: daily 59.1% (505), 4h 53.8% (619). With extra filters (trend, confirmation candle, volume above average) up to 72.1% on 202. Costs not included. |
| VB-SPIKE4-5M | v at least 4 x the 72-bar average and the candle is at least +0.4%; long at the close; stop -1.5%, target +3%, 8-hour cap. 5-minute crypto bars. | #2 | MEASURED (author-run; says costs included; exact fee not read in excerpt of its method box) | n = 1,988, win 38%, -0.17% per trade, profit factor 0.82, t = -4.0. Verdict on page: "killed". |
| VB-BRK20-2X-EMA20 | Long when close is above the 20-bar high and volume is above 2 x SMA(20) of volume; exit when close is below EMA(20). Declared timeframe 4h. | #9 | MEASURED (platform library; fees not shown on the page) | Crypto, 4h: +179% against +495% holding, Sharpe 0.73, max drawdown -39.7%, win 32.5%, 2,739 trades (all coins pooled in the library's "crypto" class). Stocks 1d +166% (363 trades). |
| VB-BRK20-2X-R | Break of the 20-bar high or low confirmed by volume at least 2 x the 20-bar average; stop 1.5 ATR; target 2R; 1% risk per trade; fee 0.05% per side. Run on 1-minute data aggregated to 15-minute bars, 2025-06-01 to 2026-06-01, long and short. | #8 | MEASURED (platform, fees on) | ETH 1,150 trades, win 35.7%, PF 0.85, net -75.6%; BTC 1,113 trades, win 33.2%, PF 0.63, net -97.0%; EUR and PAXG tests also negative. All 4 markets negative; 3,832 trades, PF 0.65. Page score 22/100 "no edge". |
| VB-CC40 | 4h: close is green and above the 40-candle high on volume above 2 x the 20-candle average; exit on a close below the 10-candle low; stop 2.5 x ATR(14). Settings chosen on 2023-10 to 2025-07, tested once on 2025-08 to 2026-10 on BloFin history. | #7 | MEASURED (platform; excerpt, numbers from the search excerpt; page text not rendered) | Whole test +118.5% on 394 trades, win 36%, PF 1.37; out-of-sample window +20.8% on 152 trades, PF 1.25; 20 other coins +20.1%, PF 1.15; double fees +16.0%. Sizing: 1% risked per trade on $10,000 (library statement). Page labels it "held up". |
| VB-JAN-MULT | Buy at a close above the 20-bar high when volume exceeds a multiple of the average volume of the same hour over the prior 240 bars; exit on a close below the 10-bar low or a -6% stop. BTCUSDT Binance 4h, 2020-01-01 to 2026-11-01; fee 0.1% plus 0.01% slippage. Multiples tested: none, 1.5, 2, 3. | #4 | MEASURED (author-run, costs in) | No volume rule +151% (205 trades, drawdown about 30%); 1.5 x +144% (128); 2 x +107% (83, drawdown about 17%); 3 x +27% (32). Holding +980% over the same window. |
| VB-JAN-DAILY | Same rule on daily bars at 2 x. | #4 | MEASURED | +12% on 9 trades. |
| VB-JAN-TREND | 2 x volume rule plus a trend filter (filter not detailed in the part I read). | #4 | MEASURED | +68% on 53 trades. |
| VB-JAN-SHORT | Mirror: sell a close below the 20-bar low on volume above 2 x. | #4 | MEASURED | +11% on 100 trades. |
| VB-COMP-DAILY | Daily up-breakouts on 10 Binance perpetuals, 2019-09-08 to 2026-10-19; volume above 1.5 x the median of the prior 20 days; measure the next 10 days. Also a spaced-out subset. No stop or target (forward-move study). | #5 | MEASURED (author-run; no costs; forward moves, not trades) | 844 high-volume cases: average 10-day move +9.15% (median +2.47%); 567 normal-volume cases +5.26% (+1.06%). Spaced-out: 337 cases +8.31% vs 257 cases +3.58%. After 2022: +3.06% vs +10.67% (high-volume weaker). 4h version weak. |
| VB-MTT | Price-and-volume breakout: price breaks the prior high with volume above a threshold; the volume rule passes about 1 breakout in 4. Tested on BTC 1H/4H and ETH 1H/4H against a random filter that passes the same share of breakouts. Variant: replace volume with bar range. Variant: tick volume (TradingView) vs Binance volume. | #3 | MEASURED (author-run, costs not read) | Volume rule beat the random filter on BTC 1H, BTC 4H, ETH 1H; not on ETH 4H. Range instead of volume gave about the same result. Data source change moved ETH 4H profit factor from 7.54 to 2.32. |
| VB-VOSC | Volume oscillator VOSC(14, 28) above zero as a filter on a breakout entry; 4h Binance, 2023-11-10 to 2026-11-10; 0.1% per side; compared with the same entry without the filter. | #6 | MEASURED (author-run, costs in) | BTC +46.5% vs control +1.0%; ETH +66.1% vs -6.0%; SOL +18.6% vs +12.1%. Holding: BTC +105.2%, SOL +83.0%, ETH +0.7%. 60 to 75 trades per test; neighbouring settings reported. |
| VB-SBASE | Breakout on BTC 4h with a volume filter: volume above 1.5 x the 20-period average; second cut at 2 x. | #10 | MEASURED (excerpt; vendor; page unread) | 142 breakouts 2021 to 2024: no filter PF 0.92; filter above 1.5 x PF 1.58 on 49; above 2 x win rate 72% on 18 (as read in the excerpt; the same site's squeeze page quotes 72% for 1.5 x, so which cut the 72% belongs to is not confirmed). |
| VB-STRATMILL | BTC 4h volume-confirmed breakout long with a daily regime filter. | #11 | MEASURED (platform; excerpt) | Marked "abandoned": optimized Sharpe 1.55 against a best-of-225 luck bar of 1.56; deflated Sharpe 0.49; PBO 0.72. |

Axes that differ across the pool (for the Backtester's grid): multiple {1.5, 2, 2.5, 3, 4, 5} x baseline; baseline type {mean, median, same-hour average}; lookback {20, 42, 72, 240}; range condition {none, bar range, candle body +0.4%}; price condition {close above N-bar high with N in 20 or 40, green close}; exits {stop 1.5, 2, 2.5 ATR; target 2R, 2.2R, 3 ATR; close below 10-bar low; close below EMA20; -6% stop; 8-candle or 8-hour cap}; timeframe {5m, 15m, 1h, 4h, daily}.

### M-0040 Volume-and-range burst, 4-hour

**Current tested definition (catalog, T1):** P-4h: BURST = volume at least 3.0 x median of the prior 42 bars AND range at least 2.0 x median range of the prior 42 bars; PULSE-BUY = a BURST with close above open; declustering 6 bars; long-only; fill next open; stop 2.0 ATR, target 3.0 ATR; max hold 30 bars; cooldown 6; 1,000-draw volatility-matched random-entry control plus time-shift and shuffle controls. Catalog: train -$902 on 1,788 trades, holdout -$889 on 1,337; fails gates.

**Variants found.** No source uses the team's two-condition test (volume and range together at 3 x and 2 x with a green-close requirement). Closest published versions:
- Volume only at 2 x to 3 x with a breakout level: VB-BRK20-2X-EMA20 (4h), VB-CC40 (4h), VB-JAN-MULT (4h, 3 x row = 32 trades, +27%, the weakest of its rows, which matches the team's high threshold doing worse).
- Volume at 2.5 x, 4h slice: VB-SPIKE25 (4h 53.8% on 619; gross of costs; target 2.2 : 1 against the team's 1.5 : 1 of 3.0 ATR to 2.0 ATR).
- Range or volume swap: VB-MTT shows range gave about the same result as volume (so the team's range leg may add little).
- Exit styles not in the team test: close below the 10-bar low (VB-JAN-MULT, VB-CC40), close below EMA20 (VB-BRK20-2X-EMA20), no fixed target.
- Sizing: 1% risk per trade (#7, #8); the team's size is its fixed-dollar engine (not changed here).

Distinct variants for this method: 9 (VB-SPIKE25, VB-SPIKE4-5M, VB-BRK20-2X-EMA20, VB-CC40, VB-JAN-MULT, VB-MTT, VB-VOSC, VB-STRATMILL, VB-SBASE; VB-BRK20-2X-R is intraday and goes with M-0075's pool). Same as team: none.

**How the Backtester could test it.** Run the pool on the ten-year 4h bars (4h bars from 1h in `raw/history10y/`): (1) volume-only at {2, 2.5, 3, 4} x median 42 with no range condition; (2) the same plus a close above the 20-bar high; (3) exits {team 2/3 ATR, 10-bar-low close, EMA20 close}; (4) same random-entry control as the team. Keep the same declustering. The published rows used Binance or BloFin volume; Coinbase and Kraken volume differ (VB-MTT shows data-source choice can move a profit factor from 7.54 to 2.32), so run the Coinbase and the Kraken series separately and report both.

### M-0041 Volume-and-range burst, daily

**Current tested definition (catalog, T1):** P-1d: same BURST rule with L = 30 daily bars, declustering 3, stop 2 ATR, target 3 ATR, max hold 20 bars, cooldown 3. Catalog: training profit did not repeat on the holdout and failed the 2 x fees gate.

**Variants found.** Daily-only rows from the pool: VB-SPIKE25 daily (59.1% on 505, target 2.2 : 1, gross of costs), VB-JAN-DAILY (2 x, 9 trades, +12%), VB-COMP-DAILY (1.5 x median 20, forward 10-day move; high-volume breakouts +9.15% average vs +5.26%; weakens after 2022). Axis not in the team test: forward-move horizon of 10 days with no stop or target.

Distinct variants for this method: 0 beyond the pool (daily conversions of the rows above; the daily slice of VB-SPIKE25 is the only source that reports daily alone).

**How the Backtester could test it.** Run the VB pool on daily bars with L {20, 30}, multiple {1.5, 2, 3}; report the forward 10-day move (VB-COMP-DAILY form) beside the team's stop/target form; split 2017 to 2021 vs 2022 to 2026 because #5 reports the effect fading after 2022.

### M-0042 Pulse as a skip filter on S1

**Current tested definition (catalog, T1):** S1 = trend_momentum v1 (1h bars, Donchian 48 plus EMA100, ATR14, stop 2 ATR, target 3 ATR, 48-hour time stop, long and short). An S1 entry is vetoed if any of the 3 most recent closed 4h bars was a BURST (3.0 x volume, 2.0 x range, L = 42). Statistic D = mean(vetoed) minus mean(kept) with a permutation p. Catalog: failed in train and holdout; 2,615 vetoed in holdout.

**Variants found.** The published rules run the opposite polarity: they keep (or require) a high-volume bar on a breakout instead of vetoing it. Same data can test both. Rows (from the VB pool, with S1-compatible detail):
- FILT-KEEP-2X (#4): keep entries with volume above 2 x the same-hour 240-bar average: total return fell from +151% to +107% and drawdown fell from about 30% to about 17% (BTC 4h, costs in). A drawdown filter more than a return filter.
- FILT-KEEP-15X (#5, #10): keep above 1.5 x the median of the prior 20 (daily) or average 20 (4h); better 10-day forward move in #5; PF 0.92 to 1.58 in #10 (excerpt).
- FILT-VOSC (#6): keep entries when VOSC(14,28) is above zero; improved all three coins over the same entry unfiltered on 4h.
- FILT-VS-RANDOM (#3): compare the filter with a random filter that passes the same fraction; the volume rule beat random on 3 of 4 tests, not ETH 4H.
- FILT-ADX (#10, quoted from the Turtle material): keep breakouts when ADX is above 20 (published as improving BTC profit factor from 1.34 to 1.52; page unread, excerpt).
- FILT-REGIME (#11): daily regime gate on a 4h breakout; marked abandoned after deflation.

Distinct variants for this method: 5 (FILT-KEEP-2X, FILT-KEEP-15X, FILT-VOSC, FILT-VS-RANDOM, FILT-ADX; FILT-REGIME is a pointer to M-0082's regime rows).

**How the Backtester could test it.** Reuse the team's 2,615-entry set; compute D for the team's veto and for the reverse subset (entries whose last 3 closed 4h bars contained a BURST) with the same permutation test; add FILT-KEEP-2X using the 240-bar same-hour baseline on 1h bars and the same-hour average so session volume is not mistaken for a burst. Treat a drawdown improvement and a mean-return improvement as separate outcomes (FILT-KEEP-2X cut return and drawdown together).

### M-0043 Volume spike while price holds

**Current tested definition (catalog, T2):** VOLSPIKE: v at least 5.0 x Bv AND |close(t) minus close(t-1)| at most 0.5 x ATR14(t-1); long-only; stop 2 ATR, target 3 ATR; max hold 30 (4h) or 20 (1d); L = 42 or 30. Catalog: VS-4h 545 trades, -50.2%; VS-1d 67 trades, +13.3% but too few trades to judge.

**Variants found.** No source runs "huge volume with almost no price move" as a long entry. What sources give is the opposite price condition and nearby volume thresholds:
- VB-SPIKE4-5M: volume at 4 x with a candle of at least +0.4% (needs price to move up), killed.
- VB-JAN-MULT 3 x row: the highest threshold tested there is the weakest of its rows (32 trades).
- Absorption or "effort versus result" descriptions: not found with a measured result in the sources read.

Distinct variants for this method: 0 beyond the VB pool. Result for the Backtester: **no published measured variant found** for the quiet-price version.

**How the Backtester could test it.** Grid on the team's own bars: volume multiple {3, 4, 5} x median 42; price condition {absolute close change at most 0.25, 0.5, 1.0 ATR; or candle body at most 0.25 of range}; also the signed versions (up close only, down close only) to see which side carries the result; the team's random-entry control. Because sample is small on 1d (67 trades), pool across the 27 Coinbase coins and report per-coin counts.

### M-0044 Quiet then loud

**Current tested definition (catalog, T2):** Q = 6 bars (4h) or 5 (1d). QUIET = median(volume over the Q bars) at most 0.6 x baseline median AND median(range) at most 0.75 x baseline. LOUD = volume at least 2.5 x, range at least 1.5 x, green bar, close above the highest high of the Q bars. Long-only; stop 2 ATR, target 3 ATR; max hold 30 or 20. Catalog result: train and holdout both done, did not pass.

**Variants found (quiet measure and trigger).** SQ pool:
| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| SQ-NR7 | Narrowest range of the last 7 bars (range below the minimum of the prior 6), then long on a break above that bar's high; Godric holds 10 days | #12, #16, #13 | MEASURED (#12 author-run, before fees; #13 platform, excerpt; #16 educational) | #12: long on a break above the narrowest day, hold 10 days: +21.2% a year since the ETFs, +1.0% a year over the last 5 years, +21.1% a year since 2016, 12 round trips; holding +20.1% / +4.9% / +61.5% a year over the same three periods. #13: 178 trades, PF 0.67, Sharpe -0.83, -27.5%, losing in 5 of 7 years; abandoned. #16: BTC daily 2020 to 2025, 327 NR7 days, 265 trades (table in the lesson; educational). |
| SQ-BBW | Bollinger band width at a low then a close above the upper band | #12 | MEASURED (before fees) | +11.0% a year since the ETFs, +4.7% a year over 5 years, +10.0% a year since 2016, 1.8 round trips a year. |
| SQ-SQMOM | Squeeze Momentum: long on release with momentum up (Bollinger bands inside Keltner channels) | #12 | MEASURED (before fees) | -9.3% a year since the ETFs, -1.0% a year over 5 years, +30.9% a year since 2016, 4.6 round trips a year; holding +20.1%. Godric states none of the 3 squeeze rules beat holding over all years. |
| SQ-BB-STRAT | Bollinger squeeze then breakout, long and short, BTC daily | #14 | MEASURED (platform; excerpt) | The full squeeze-then-breakout condition fired 18 times in the window; abandoned. |
| SQ-ATRC | ATR-compression then range-expansion breakout long, BTC daily | #14 | MEASURED (platform; excerpt) | 24 trades, PF 0.84; the +6.89% headline came mostly from marking an open position. |
| SQ-TC | Daily breakouts only when ATR as a share of price is in the bottom part of its last six months; also BBWP(13,252) under 20 as the squeeze measure and the TTM squeeze | #15 | MEASURED (platform; excerpt) | Out-of-sample profit factor 2.1 on 36 trades for the quiet-market daily breakout; 4h squeezes thin; NR7 and inside-day lost (as the guide excerpt states). |
| SQ-NR7-NQ | NR7 and inside-day as a filter for a 30-minute opening-range breakout; NQ futures 2010 to 2026, 1 point cost | #17 | MEASURED (not crypto) | Filter did not improve the base rule: day after NR7 PF 1.02 vs 1.12 unfiltered. |

Distinct variants for this method: 7 (SQ-NR7, SQ-BBW, SQ-SQMOM, SQ-BB-STRAT, SQ-ATRC, SQ-TC, SQ-NR7-NQ as a non-crypto reference). Same as team: none; the team's QUIET is volume and range based, and none of the sources uses a volume condition for the quiet leg.

**How the Backtester could test it.** Swap the quiet definition while keeping the team's LOUD, exits and controls: {NR7; BBWP(13,252) below 20; ATR% in the bottom third or quintile of the prior 126 daily bars; Bollinger inside Keltner}; and swap the trigger {team LOUD; close above the upper Bollinger band; close above the NR7 bar's high} with the exit variants {10-day hold (#12), team stop/target}. Report the count of triggers per method first: #14 saw only 18 and 24, so several of these will have too few events on a single coin.

### M-0045 Volume divergence

**Current tested definition (catalog, T2):** DIVERGE: new price low below the L-bar minimum with volume at most 1.0 x Bv and below the volume of the earlier low bar (candle-volume proxy for sell volume); long-only; stop 2 ATR, target 3 ATR; max hold 30 or 20. Catalog result: train and holdout both done, did not pass.

**Variants found.** OBV-DIV pool (OBV = cumulative volume, added on up closes and subtracted on down closes):
| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| OBVDIV-TC | Price makes a lower low and OBV a higher low; the two lows at least 5 candles apart within 33 candles, second low lower by more than 0.1 ATR; confirmation = a green candle closing above the second low's high within 3 to 8 candles; target 1.5 ATR, stop 1 ATR, 12-candle window | #18 | MEASURED (pattern counter, no costs) | 1,763 charts: crypto 1,432 found, target first 34%, stop first 55%; Bitcoin 264 found, 35% / 55% (11% neither). |
| OBVDIV-ST | Pivots 5/5, 5 to 60 bars apart; stop 0.5 ATR beyond the pivot; take profit 2R; 30-bar exit; fees 0.1% plus 0.05% slippage | #19 | MEASURED (platform; excerpt) | BTC 1d: 52 trades, PF 0.779, -61.36% vs holding +1,820.69%; longs only 19 trades PF 1.179; 4h: 229 trades +75.30%. Across 39 markets on 1d: 7 beat holding; median net -15.2%; best LTC +302.3%; ETH +148.7%, SOL +148.2%. |
| OBV-CQ | Not a divergence: long when OBV crosses above its SMA(20) AND close is above SMA(50); exit when the close crosses below SMA(50); daily, long only, 100% size, Binance taker 0.1% included | #20 | MEASURED (platform; costs in) | Jan 2021 to Aug 2026: +57.27% on 36 trades, win 22.2%, PF 1.31, max drawdown -49.52%; fees $1,046.70. The page says divergence is "hard to define mechanically and easy to curve-fit". |
| OBVDIV-BA | Bullish OBV divergence on a multi-market set | #21 | MEASURED (excerpt; page unread) | n = 9,013 events: 20-day edge +4.8%, 40-day +4.5%; verdict on the page "rejected". |
| OBV-BRK-SIG | OBV crosses above its EMA(20) and price closes above its 20-bar high; exit at 2.5% stop, 5.0% target, or 30 bars | search excerpt of a StratOwl page (not in the table; not fetched) | CLAIM (rule only) | Not read. |

Distinct variants for this method: 4 (OBVDIV-TC, OBVDIV-ST, OBV-CQ, OBVDIV-BA). Same as team: none; the team's proxy uses candle volume at the low (v at most 1.0 x Bv and below the earlier low's volume), not a cumulative OBV line.

**How the Backtester could test it.** Code OBV on Coinbase/Kraken candles (signed by close-to-close direction) and run OBVDIV-TC (with the 3-to-8 candle confirmation), OBVDIV-ST pivots (5/5, 5 to 60 apart), and OBV-CQ on daily; compare with the team's volume-at-low proxy on the same bars and the same ATR stop and target so that only the signal changes. Use the 1.5 ATR / 1 ATR and 2R / 0.5 ATR geometry as variants. Also report target-first vs stop-first rates (OBVDIV-TC's way) because they are directly comparable with the published 34% / 55%.

---

## Order-flow gap timing (M-0048, M-0055)

### Gap-timing pool GT-* (how published sources separate "human-like" from "machine-like" timing)

| ID | Rule or measure as published | Src | Label | Result as published |
|---|---|---|---|---|
| GT-CV | Coefficient of variation (standard deviation / mean) of the gaps between a wallet's or an account's trades; low = clockwork, high = ragged. Threshold not fixed by any source read. | #27 (team note; compiled from the Dec 3 sources) | CLAIM (a rule used in tool descriptions; no measured threshold read) | Not measured. #27 notes that randomized delays defeat any CV threshold. |
| GT-ENTROPY | Timing entropy of the inter-arrival times of an actor's transactions, with structure entropy of the execution order. Ethereum actors, organic vs Sybil vs MEV bots, leakage-aware evaluation. | #23 (abstract read; numbers from #27) | MEASURED (team note says accepted for presentation at a conference; peer review not confirmed) | 15,813 actors. Median timing entropy: organic 3.33, MEV 3.17, Sybil 3.17 (gap 0.16 between organic and bots); structure entropy organic 3.50, MEV 3.12, Sybil 2.66; scrambling timing hurt the model less than scrambling the execution order. The abstract states the finding that XGBoost beats Transformers once leakage is reduced. |
| GT-JITTER-BAND | "Jittered timer": the median gap is at least a minimum gap (a constant named in the crate), at least a set share of gaps fall within a band around the median, and the 5th percentile of the gaps is at least a set fraction of the median. | #26 | CLAIM (open-source detector rule; constants are named but their values were not on the page I read) | Not measured on the page. |
| GT-JITTER-FLOOR | "Timer with a floor and a long tail": 5th percentile at least a hard-floor fraction of the median AND the 95th percentile at least a stated number of medians. A second description in the crate: `share` of gaps run from a low to a high time around a median (a timer with jitter) and `pauses` are far longer gaps (a bot resting between bursts). | #26 | CLAIM | Not measured. |
| GT-CLOCK | Clock-phase test: bursts of volume and volatility at 1-minute, 5-minute and quarter-hour marks; trade-size roundness falls during bursts (algorithmic participation marker). Six Binance perpetuals. | #24 | MEASURED (peer-review status not stated on the abstract page) | Opening returns predictable out of sample; opening order imbalance predicts returns over 4 to 12 hours; weaker effects at finer clock frequencies. Shows a machine-like rhythm is ordinary on a major venue. |
| GT-MULTIFRACTAL | Inter-transaction times from tick data: long-range power-law autocorrelation and multifractality; richer multifractality in busy periods. | #22 | MEASURED (journal per team note) | Neither the stretched exponential nor the power-law tail models all quantities; "parallel data sets from different trading platforms can show disparate statistical properties" (venue baselines differ, so no single human gap shape). |
| GT-WASH-NET | Wash detection by netting or atomicity, not by cadence: same address buys and sells the same amount on the same bonding curve in one transaction (WT1); a looser buy-then-sell window flags far more coins as the window widens. | #25 (abstract), numbers from #27 | MEASURED | 1% random sample: 152,171 coins, 49,970,921 transactions; WT1 flagged 2,221,734 transactions across 8.26% of coins but 1.32% of volume; WT2 flags 12.38% of coins at 1 s, 44.05% at 5 s, 88.5% at 1 day (authors read the growth as false positives). |

### M-0048 Ragged gaps as "human"

**Current tested definition (catalog, T3):** gaps between buys that are ragged (high dispersion) are treated as human buyers and clockwork gaps as wash bots; catalog result: timing features barely separate organic wallets from bots.

**Variants found.** The pool above gives six ways to score "ragged": GT-CV, GT-ENTROPY, GT-JITTER-BAND, GT-JITTER-FLOOR, GT-CLOCK (position of trades on the clock instead of gap shape), GT-WASH-NET (netting, no timing). Axes: statistic {CV, entropy of binned gaps, share of gaps within a band around the median, 5th and 95th percentile ratios to the median}; unit {wallet, token, venue}; window {first 20 trades, 100, 200 (the team's M-0055 uses 200)}; clock alignment {none, 1 min / 5 min / 15 min marks}; null model {Poisson, Hawkes (team), shuffled gaps}.

Distinct variants for this method: 5 (GT-CV, GT-ENTROPY, GT-JITTER-BAND, GT-JITTER-FLOOR, GT-CLOCK; GT-MULTIFRACTAL and GT-WASH-NET are background, not rules). Same as team: GT-CV is the team's basic rule.

**How the Backtester could test it.** Needs per-trade timestamps with wallet or account IDs; Coinbase and Kraken public trades carry no wallet ID (venue-level only), so the wallet-level versions need Solana swap data (not in the ten-year set). On Coinbase/Kraken trade tapes the testable forms are venue- and product-level: gap CV, entropy and percentile ratios per minute or per hour, and the clock-phase test GT-CLOCK (trade counts and size roundness by minute of the hour), predicting the next 1 to 4 hours of return or volatility. Use labelled wash cases only where a label exists (the WT1 rule from #25 needs on-chain data).

### M-0055 Jittered bot simulation

**Current tested definition (catalog, T3):** synthetic bot with gap = 4.0 x exp(e), e ~ Normal(0, sigma), sigma in {0, 0.05, 0.15, 0.30, 0.50}; 200 trades per run, 500 runs per cell; compared with Poisson and Hawkes human nulls; the clockwork flag was evaded at sigma = 0.15; verdict "fail pending review".

**Variants found.** No published evasion-rate simulation. Published rules that a jittered bot would be built against: GT-JITTER-BAND (a share of gaps inside a band around the median, plus a floor on the 5th percentile) and GT-JITTER-FLOOR (floor plus long tail; burst then pause). Other jitter forms to simulate: uniform jitter of plus or minus x% around a fixed period; period plus a floor and an exponential tail; burst-and-pause (cluster of gaps then a long gap, the "pauses" in #26); clock-aligned (fires on minute marks, GT-CLOCK).

Distinct variants for this method: 4 jitter forms (uniform band, floor plus tail, burst-and-pause, clock-aligned); evasion rate against each detector: not measured by any source.

**How the Backtester could test it.** Extend the team's grid: for each jitter form and each detector in the GT pool, report the share of 500 runs flagged at each setting (false-negative rate), and the share of Poisson and Hawkes null runs flagged (false-positive rate), at 20, 100 and 200 trades. Adopt the cadence constants as free parameters, because #26 names them but the page I read did not show their values.

---

## Unique-wallet growth (M-0051)

### Wallet-signal pool UW-* (how published sources count or use early buyers and wallet groups)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| UW-GROUP-EARLY | Follow the earliest signal from a detected wallet group (group found by co-buying, shared funding, joint signing, transfers, consolidation); 32 configurations; out-of-sample follower | #28 | MEASURED (preprint, 66 pages; 88.3-hour window; 200,443 launches, 15,854,121 curve trades, 51,025,958 SOL transfers; 23,710 wallet groups) | Follower entering at the earliest group signal loses money out of sample in all 32 configurations and does no better than random entry. Known members buy earlier than other buyers and extract more cash than an activity-matched placebo; late buyers' net cash flow is negative. |
| UW-FAST-POOL | A pool of tens to over a hundred "fast wallets" as a signal that a token will reach 20 SOL in the curve | #28 | MEASURED (same preprint, final hold-out) | Associated with a two- to four-fold higher chance of reaching 20 SOL, also within creators; a smaller excess at 60 SOL and none for graduation; rule precision about one half to three quarters; many signals arrive when the curve already holds 20 SOL; one team supplies most signals; no information beyond early curve state. |
| UW-RAW-VS-CLUSTER | Raw co-buy clustering vs the groups at equal numbers of flagged tokens | #28 | MEASURED | Raw clustering collapses into one giant component yet ranks tokens at least as well as the groups; the groups are descriptive. The paper also documents evaluation errors that turn the same data into apparent profit. |
| UW-COHORT | Persistent cohorts of 2 to 12 wallets that co-fire as early buyers (union-find on a co-occurrence graph), contamination-adjusted first-30-minute buyer lift | #29 | MEASURED, **withdrawn** (the paper's header: buyer records include sells and miss many buys; all numerical results withdrawn pending a corrected analysis) | Do not use its +16.1% lift or +130.9% naive contrast. Only the method outline is usable: exclude cohort wallets' own buys from the outcome; match on launch-quality covariates; its own placebo estimator was biased. |
| UW-GRAD-STATE | Predict graduation from SOL locked in the bonding curve plus structural and behavioural variables | #30 | MEASURED (abstract read; figures not in the abstract) | Conditioning on the extra variables "significantly improves" the predictive power of graduation probability over the curve state alone; no trading result. |
| UW-RECYCLED | Count of "recycled" early buyers (wallets that keep reappearing in the first 20 seconds) among the top-20 early buyers, on tokens with no dump-cluster wallets; P(runner) vs base | #31 | MEASURED (vendor scoreboard; 14-day out-of-sample window) | Base 39%; with at least 3 recycled buyers P(runner) 46%. The page calls it a mild signal with near-zero edge alone. |
| UW-WASH-COUNT | Transaction count versus volume: manipulators prioritize transaction count; wash share of transactions rises with activity | #25, #27 | MEASURED | WT1 flagged wash share 21.65% of transactions for coins with 1,000 to 10,000 transactions (n = 2,295) and 50.31% for more than 10,000 (n = 27) (numbers from #27). Count-based "pulse" metrics are what wash activity inflates. |

### M-0051 Unique-wallet growth

**Current tested definition (catalog, T4):** raw and cluster-adjusted unique buyers in the first 15 minutes of a token's life on the MELT cohort; best controlled follow-the-unique-buyer test lost in all 32 out-of-sample configurations.

**Variants found.** UW-GROUP-EARLY (the 32-configuration result is the same figure as the catalog result and is cited by team note #32 from #28, not a second independent test; same as team), UW-FAST-POOL, UW-RAW-VS-CLUSTER, UW-GRAD-STATE, UW-RECYCLED. Axes: unit {raw unique buyers, cluster-adjusted, fast-wallet pool size, recycled-buyer count}; window {first 20 seconds, 15 minutes, until the curve holds 20 SOL}; target {reaches 20 SOL, 60 SOL, graduates, price at fixed horizon}; baseline {early curve state, token age, creator history}.

Distinct variants for this method: 4 beyond the team test (UW-FAST-POOL, UW-GRAD-STATE, UW-RECYCLED, UW-WASH-COUNT as a diagnostic). Same as team: UW-GROUP-EARLY.

**How the Backtester could test it.** Needs on-chain swap data (not in the ten-year set; MELT or a Solana indexer). Predict each target above from the unique-buyer features with the early curve state as the baseline and require improvement over that baseline only (the way #28 and #30 do); use buys only (the withdrawn #29 counted sells as buyers). A Coinbase or Kraken venue test of unique buyers is not possible (no wallet IDs).

---

## Smart-money copying (M-0065)

### Copy-trading pool CT-* (how published sources run or test following a wallet)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| CT-SIGNALDESK | Replay every swap of 3 active Solana wallets, September 2026 (6,524 swaps) as a follower: 100 EUR budget, 5% per copied position, at most 3 open, 0.05 EUR network fee, 0.25% exchange fee, 1% slippage; 64 scenarios per wallet (4 budgets x 4 delays from 0 to 60 s x 4 cost levels) | #33 | MEASURED (pilot; 1-minute price candles; slippage assumed; 25% of one wallet's trades had no price) | Follower lost in all 48 scenarios with costs, including on the wallet that itself gained 29.2% (it started selling 107 of 169 positions within 30 seconds). On a 5 EUR position, fees plus 1% slippage need about +4.6% to break even. |
| CT-CLUSTER-2MIN | Enter 2 minutes after large wallet clusters (450 to 2,000 wallets) buy; Pump.fun and Stonk new tokens from late August (date not stated); 93 tokens | #34 | MEASURED (journalist summary of a test; method not published on the page) | -41% per token, median -95%. Tightly connected groups about +10% per token across 16 tokens. Clusters with positive records -11% per token; single-wallet follow -20% per trade; first buys that doubled before a 40% drop: 17% for other wallets, 50% to 60% for cluster entries. A neural-network picker (771 picks, 8 days) lost about 11% per pick and lost every day; 55% hit a stop within 24 hours. |
| CT-BUILDRR-LEADER | Replay 6.9 million closed pump.fun positions over 3 days as 0.5 SOL copies (fast copy, slower copy) on real pool reserves, fees counted; rank 2.2 million wallets by their own profit | #35 | MEASURED (vendor; method in a linked article not read) | Wallets -1.2%; fast copy -11.9%; slower copy -12.7%; none of the top 10 leaderboard wallets passed the copy filters; copying them would have lost 699 SOL. |
| CT-BUILDRR-RADAR | Rank wallets by copy profit after setting aside snipers, creators and bundles, bots, wallets with too few trades, and one-lucky-token wallets (about 1,200 of 900,000 pass); score 0 to 100 over 14 days, top 50 followed; signal when several of the top 50 buy the same token close together; paper rules close a position on the first of: their exit, x2, -30%, or 30 minutes | #35 | CLAIM (rules; no result for the signal shown) | Not measured on the page. |
| CT-LUO | 6,000 pump.fun coins with full histories; copy wallets chosen for past profit; authors' screen | #36 (quoting the paper "Resisting Manipulative Bots in Meme Coin Copy Trading", arXiv:2601.08641; paper not read) | MEASURED (secondary quote; vendor page selling a paid group) | Copiers of profit-picked wallets still lost on average; even the best screen left copiers at about -3% per coin against +14% for the copied wallets (as the page words it). |
| CT-IMPACT | Constant-product price impact: the copier's average price is above the wallet's by (wallet buy + own buy) / pool SOL; solana block about 400 ms and no public mempool | #36 | CLAIM (arithmetic from x * y = k; worked example on the page) | Worked example only. |
| CT-RK-SIM | 100,000 simulated copy attempts following the top 50 profitable leader wallets; vary latency and leader trade size; costs: gas, Jito tip, 1% curve fee | #37 | SIM/SCREENSHOT (simulation on a personal blog; generated-looking write-up; leaders chosen by their own profit; not independent) | Win rate falls with latency: 0.5 s 46%, 1.0 s 28%, 5.0 s 4%; after a 5 SOL leader buy a follower is at a price 11.3% to 24.1% above the leader's entry. |

### M-0065 Smart-money copying

**Current tested definition (catalog, T5):** paper prereg `smart_money_shadow` v1: long when at least 2 distinct "smart" wallets each net-bought at least $200 in the last 3,600 s; smart = realized PnL at least 0, at least 3 realized sells, win share at least 0.6; stop 2 ATR on 1h. Every measured follow-the-wallet test lost out of sample; the paper book is blocked with 0 closed trades.

**Variants found.** The CT pool: delay axis {0, 0.5, 1, 5, 30, 60, 120 seconds}; selection axis {top profit, copy profit after filters (CT-BUILDRR-RADAR), cluster with positive record, single wallet}; consensus axis {one wallet, several of 50 buying close together}; exits {the wallet's exit, x2, -30%, 30 minutes (CT-BUILDRR-RADAR); x1.5, -30%, 1 hour (from #39, below); doubling before -40% (CT-CLUSTER-2MIN)}; cost axis {0.25% fee + 1% slippage (CT-SIGNALDESK); 1% curve fee + gas + tip (CT-RK-SIM); priority fee both sides (#39)}.

Distinct variants for this method: 6 (CT-SIGNALDESK, CT-CLUSTER-2MIN, CT-BUILDRR-LEADER, CT-BUILDRR-RADAR, CT-LUO, CT-RK-SIM; CT-IMPACT is arithmetic). Same as team: the team's loss pattern agrees with every MEASURED row.

**How the Backtester could test it.** Needs wallet-level swaps (Solana indexer). The team's prereg already covers consensus and the 3,600 s window. Add: (1) a delay sweep at {0, 30, 60, 120} seconds with pool-reserve slippage (CT-IMPACT form); (2) rank wallets by copy profit after delay and fees rather than by own profit (CT-BUILDRR-RADAR); (3) the filters that remove snipers, creators, bundles and one-token wallets; (4) a placebo of random wallets with the same count and activity. A Coinbase/Kraken version is not possible (no wallet IDs).

---

## Rug-dev graveyard and clean creator history (M-0066, M-0074)

### Creator-history pool DEV-* (how published sources use a token creator's past)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| DEV-PRIOR-RUG | Flag a coin when the creator's earlier coin had already rugged. Exact rug definition is on the source's method page, which I did not read; the page's timing figures use 'at least 80% below the peak'. Universe: all pump.fun coins that traded 2026-10-23 to 10-30 with at least 3 holders in their first 10 minutes; 153,941 coins). | #38 | MEASURED (vendor data write-up; CSV published) | Base rate 27.5% rugged (42,360). Earlier coin rugged: 66,350 coins, 46.9% rugged vs 87,591 without, 12.8%. Recall and precision not given on the page. |
| DEV-SERIAL-DAY | Creator launched 20 or more other coins in the past day | #38 | MEASURED | 47,236 coins, 46.3% rugged vs 68,858 first-coin-of-the-day coins, 12.8%. |
| DEV-NO-SOCIAL | No X account linked / no website linked (not creator history but a same-moment screen) | #38 | MEASURED | No X: 65,866 coins, 48.2% vs 12.1% with one; no website: 36.5% vs 12.1%. Telegram link (28.2%) and an X account that names the contract (14.4% vs 11.9% without) did not separate. |
| DEV-TOP10 | Ten wallets hold more than half the supply at launch / other wallets bought a quarter or more at launch | #38 | MEASURED | 1,528 coins, 83.7% rugged; other wallets bought a quarter or more: 6,062 coins, 45.9%. |
| DEV-SPEED | How fast rugs finish | #38 | MEASURED | Share of the rugged coins already 80% or more below their peak: at 30 s 39.2%, 1 min 65.4%, 2 min 77.5%, 5 min 83.0%, 10 min 85.2%. |
| DEV-GAP3D | Enter shortly after the token crosses $10k market cap; exit at x1.5, -30% or after 1 hour; creator with no other launch in the previous 3 days vs a serial creator. 29,000 pump.fun tokens. | #39 | MEASURED (vendor study; costs and delay in the vendor's paper-trade engine) | No other launch in prior 3 days: won 42%; serial creators 31%; the gap held on every day. Added on top of the vendor's smart-wallet signals it changed little. |
| DEV-RUG-PAPER | Rug = price falls to 20% or less of the entry within 24 hours; 1,238 paper trades 1 to 6 Nov 2026, 0.5 SOL each, delay and fees in | #39 | MEASURED (vendor) | 106 trades lost 70% or more (about 46 SOL); no ring of repeat creators behind the rugs found; a -15% stop made every configuration worse (price gaps down); young + on-curve + $10k to $30k entries: 98 trades, 44 rugs (45%). |
| DEV-SERIAL-ENGINE | Reject a launch whose deployer has factory-scale history; blacklist the creator after one confirmed rug | #40 | MEASURED (screening telemetry) / CLAIM (rule) | 1,837 graduations rejected for serial launchers, 336 of them from creators with 50 or more prior launches; 53 creators blacklisted, blocking 252 candidate entries. A paper-executed first-launch-creator subgroup: 29 rug-tagged of 69 (not funded trading). |
| DEV-DUMP-CLUSTER | Among the top 20 early buyers, count wallets from a known dump cluster; P(dump) = peaks under 15 minutes after deploy | #31 | MEASURED (vendor scoreboard; 14-day out-of-sample, 1,371 tokens) | Base 65%; at least 1 cluster buyer 73% (n = 1,157); at least 3: 90% (n = 169); at least 5: 93% (n = 45). |
| DEV-GROUP-EXIT | Team-associated repeated selling around sharp collapses; screen by price vs by bonding-curve reserve; group-level cash flow with 2% per side costs | #41 | MEASURED (preprint; abstract read) | Episodes concentrate in groups beyond a within-hour label-shuffle benchmark; most are single-creator-wallet collapses; sign of group cash flow flips with the screen, group definition, window length and 2% per side costs. |

### M-0066 Rug-dev graveyard

**Current tested definition (catalog, T6):** flag a token if its deployer has at least k prior high-risk tokens (k = 3 primary); MELT holdout n = 12,442; flagged 1,135; precision 88.19% vs base 85.80%; recall 9.38%; failed the team bar. Forward veto prereg exists.

**Variants found.** Threshold k: DEV-PRIOR-RUG (k = 1 on "earlier coin rugged"), DEV-SERIAL-DAY (20+ launches in 24 hours), DEV-GAP3D (any launch in prior 3 days), DEV-SERIAL-ENGINE (50+ prior launches; one confirmed rug blacklists permanently). Outcome axes: rug {to 20% of entry within 24 hours (#39); the platform's rug label (#38)}, win {x1.5 before -30% in 1 hour (#39)}. Cheap same-moment add-ons that carry more weight than history in #38: no X link, no website, top-10 holders over 50%.

Distinct variants for this method: 6 (DEV-PRIOR-RUG, DEV-SERIAL-DAY, DEV-GAP3D, DEV-SERIAL-ENGINE, DEV-DUMP-CLUSTER, DEV-GROUP-EXIT). Same as team: DEV-PRIOR-RUG at k = 1 is the team's rule at a lower k (the team's k = 3 primary is not published elsewhere). Team notes also cite Marino et al. (#30): conditioning on prolific token creators did not improve predictive performance (#30's abstract does not say so; the sentence comes from the team note, not re-verified).

**How the Backtester could test it.** On the MELT split the team already has: sweep k in {1, 2, 3, 5, 10} and the windows {all time, 24 hours, 3 days}; add the same-moment screens (no social link, top-10 concentration) as a second feature set; report lift against the base rate and, for a trading veto, the change in net return after DEX costs (the money verdict is blocked until DEX costs exist). Note the base rate: MELT's 85.8% high-risk share is far above #38's 27.5% rugged share, so lift needs to be reported against each base.

### M-0074 Clean creator history

**Current tested definition (catalog, T6):** CLEAN_k = at least k prior tokens (24-hour label delay) and none high-risk (k = 2 primary); UNKNOWN = 0 prior tokens; ROTTEN = at least 1 high-risk prior. Outcome: the high-risk label on MELT. Classification fail; money verdict blocked (no DEX costs); 0 of 4,803 tokens with priors had a timing leak.

**Variants found.** DEV-GAP3D (creator with no launch in the previous 3 days won 42% vs 31% for serial creators), DEV-SERIAL-DAY (a creator's first coin of the day rugged 12.8% against 46.3% for 20+ launches), DEV-SERIAL-ENGINE (first-launch creators remain risky: 29 of 69 paper entries rug-tagged). Sources agree that a clean record is weak evidence: #38 says creators often move to fresh wallets; #40 says a clean history is "absence of evidence, not evidence of absence".

Distinct variants for this method: 3 (DEV-GAP3D, DEV-SERIAL-DAY first-coin-of-the-day form, DEV-SERIAL-ENGINE first-launch form). Same as team: none.

**How the Backtester could test it.** Define CLEAN with the team's labels but vary the look-back {3 days, 24 hours, all time} and the minimum prior count {0, 1, 2, 5}; report the outcome rate for each CLEAN, UNKNOWN and ROTTEN bucket; test whether a fresh-wallet creator (UNKNOWN) behaves like ROTTEN, since #38 and #40 expect that.

---

## Low-fee 1-minute scalping (M-0075)

### Scalping pool SC-* (how published sources run short-horizon crypto rules and what costs did to them)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| SC-EDGORO | 2,160 strategy configurations on Binance spot BTCUSDT, ETHUSDT, SOLUSDT, 1-minute candles 2024-01-01 to 2026-11-07 (1,500,480 minutes per coin), timeframes 1, 3, 5, 15 minutes built from the 1-minute data; development period 2024-01-01 to 2025-06-30; a sealed hold-out. "Robust" = profit factor at least 1.2 after costs and out-of-sample profit factor at least 1.1 with a positive return. | #42 | MEASURED (vendor; **page unread, HTTP 402**; setup and verdict from search excerpts; per-rule numbers not read) | The post's own title and the DEV Community copy say none of the 2,160 beat the fees; "nothing that trades often survived". |
| SC-KRUEGER-VWAP | Daily VWAP (weighted by the data feed's tick activity, not exchange volume) bands at plus or minus 1 to 3 standard deviations: return-to-VWAP and trend-away versions, position above or below VWAP, VWAP events (cross, bounce, reclaim after at least 6 candles on one side). 5-minute, 15-minute and 1-hour candles from Dukascopy CFD minute data; Bitcoin from May 2017; 2015 to 2022; no hold-out for VWAP; same code on a mirrored random market. | #43 | MEASURED (author-run, costs in; CFD feed, not an exchange) | 3,088 VWAP tests: none reaches net t = 3; all 9 tests with t at least 2 are on Bitcoin (random market has one). In EU indices and in Bitcoin price tends to run on past the VWAP bands instead of returning (US indices return by 1.25 to 4.17 bps gross, not significant net). |
| SC-KRUEGER-IND | 5,760 indicator tests over 36 signal sides: RSI(2) and RSI(14), Bollinger touch / re-entry / squeeze, EMA crossovers (9/21, 20/50, 200), MACD 12/26/9, stochastic, Donchian 20 and ADX filters; typical test 15-minute candles, 45-minute hold. | #43 | MEASURED (author-run, costs in) | Net: 40 of 5,760 reach t at least 2 (random market 5) and 9 reach t at least 3 (random market 0); the highest is t = 3.70; Bitcoin supplies 36 of the 40 and all 9, and its best tests run against the textbook direction (stochastic cross down then long on 1-hour candles to the end of the day: +49.1 bps on 1,026 trades, t = 3.70; RSI(14) above 70 then long: +54.0 bps). Most values under 1 bp gross. |
| SC-KRUEGER-COMBO | Ten pre-registered combinations (examples: RSI(2) below 10 with a close below the lower Bollinger band; inside-bar breakout with the close on the matching side of VWAP), long and mirrored short. | #43 | MEASURED (author-run, pre-registered) | 3,132 tests: 10 reach net t at least 2 (random market 2), 2 reach t at least 3, both Bitcoin; "no combination is better than its parts". The single-finding bar after correcting for 56,114 tests is about t = 4.8. Bitcoin result is "momentum 2017 to 2022" in the author's words. |
| SC-SECUORA-15M | Break of the 20-bar high or low confirmed by volume at least 2 x the 20-bar average; 1.5 ATR stop; 2R target; run on 1-minute data as 15-minute bars for one year, fee 0.05% per side | #8 | MEASURED (platform) | BTC -97.0%, ETH -75.6% net; every market negative (details in VB-BRK20-2X-R). |
| SC-HEDONIST-5M | Volume at least 4 x the 72-bar average with a +0.4% candle, long the close, stop -1.5%, target +3%, 8-hour cap, 5-minute crypto | #2 | MEASURED (author-run) | n = 1,988, win 38%, PF 0.82, t = -4.0; killed (details in VB-SPIKE4-5M). |
| SC-KALMAN | Kalman-filter mean reversion. No source found that runs it on 1-minute crypto bars with costs. The only measured page is daily and synthetic: target weights from closes, no trading costs, walk-forward folds listed (headline return not extracted) | #44 | SIM/SCREENSHOT (synthetic daily allocations; zero costs) | Fold in-sample Sharpe values from 0.83 down to -0.05 are listed on the page; no out-of-sample result extracted. |

### M-0075 Low-fee 1-minute scalping

**Current tested definition (catalog, T7):** Coinbase 1-minute candles for BTC, ETH, SOL with Hyperliquid-style costs. Signals: MOM-10/30 (close breaks the prior N-bar extreme), MR-20/60 (z-score plus or minus 2.0 / 2.5), PULSE-FOLLOW/FADE (range at least 3 x and volume at least 3 x the 60-bar mean). Exits: time exits at 1/3/5/15 minutes, or a bracket stop 1.0 R / target 1.5 R with max hold 15 minutes (R = 3 x 30-bar mean range / close). Plus a Kalman reversal from the Dan1ro0 post. 42 variants per coin, 126 trials, all failed. Trigger was an unverified X claim of 174 trades an hour, 3.7-minute holds.

**Variants found.** SC-EDGORO (same family at larger scale; same as team in spirit, rule list not read), SC-KRUEGER-VWAP, SC-KRUEGER-IND, SC-KRUEGER-COMBO, SC-SECUORA-15M, SC-HEDONIST-5M, SC-KALMAN (no 1-minute source). New axes the team did not run: daily VWAP bands (reversion and run-on versions); indicator suite (RSI(2) below 10, Bollinger touch, stochastic cross, EMA 9/21, MACD 12/26/9, Donchian 20) at 5, 15 and 60 minutes; hold = 45 minutes and "to the end of the day"; mirrored-random-market control (flip minute candles at their open with probability one half) in place of the team's random-entry control; a multiple-testing bar (t about 4.8 for 56,114 tests).

Distinct variants for this method: 5 (SC-KRUEGER-VWAP, SC-KRUEGER-IND, SC-KRUEGER-COMBO, SC-SECUORA-15M as a volume-breakout form, SC-EDGORO's grid). Same as team: the team's pulse-follow and momentum rows overlap SC-HEDONIST-5M (volume burst + candle) and the Donchian row of SC-KRUEGER-IND; no published rule equals the team's exact thresholds.

**How the Backtester could test it.** Run the team's Coinbase 1-minute set with the added signals (daily VWAP bands at plus or minus 1, 2, 3 SD with return and run-on directions; the indicator suite on 5- and 15-minute bars, 45-minute and end-of-day holds; the two Bitcoin patterns that SC-KRUEGER-IND found against the textbook direction, as a hypothesis to try on out-of-sample years only) and add the mirrored-random-market control. Note the source's own caution: Bitcoin 2017 to 2022 momentum drives every published significant result. Volume in #43 is tick activity (CFD), not exchange volume; Coinbase volume is exchange volume, so VWAP will differ.

---

## Shorts allowed (M-0078)

### Short-side pool SH-* (how published sources add shorts or test funding on the short side)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| SH-TOURN | Same strategy long-only versus long and short, using perpetuals for the short leg with the real funding (daily settlement against both sides); a 2,255-strategy tournament with validation and test partitions, 8 asset-strategy cases per partition | #45 | MEASURED (author-run; tournament details on other pages not read; liquidation not modelled) | Shorts beat the same strategy's long-only version in 2 of 8 cases in validation and 3 of 8 in test, never the same asset in both. On short days the strategies collected funding of 0.006% to 0.012% a day (about 2% to 4% a year); the long legs paid 22% to 32% a year; period average funding 0.0321% a day (about 11.7% a year). Page recommends "long/cash, never long/short". |
| SH-FUND-FADE | Short when funding is hot (above 0.05% per 8 hours), long when funding is negative; exit after 42 4h bars (7 days); 1x isolated margin; 0.05% fee and 0.05% slippage per side; funding charged and paid. 20 most-traded Binance USDT-M perpetuals, 2020-01-01 to 2026-10-01. | #46 | MEASURED (author-run; trading P&L table not extracted; event study read) | After hot funding the next 3 days were better than usual on 17 of 20 coins (none significant except one); hot-funding bars are 79% to 95% in the first half of each coin's data; negative funding followed by a better 3 days on 14 of 20 and a better 7 days on 11 of 20; passed the multiple-test correction on BTC (+1.22% over 3 days against +0.44% usual) and one other coin. Funding as a numeric signal passed in 0 of 60 tests. Shorting hot funding was liquidated on 10 of 20 coins. |
| SH-LONGSHORT-BOOK | A trend bot trading both directions: 10 Binance USDT perpetuals, 4h candles, January 2021 to September 2026, 0.07% per unit traded; funding excluded in the first test, then charged | #47 | MEASURED (excerpt; pages returned HTTP 502) | Funding cost 2.72% of equity a year and lowered CAGR from 45.7% to 41.8%; 2021 held 53% of all funding paid; short positions paid about 0.25% of equity a year because the strategy was usually short a small share of the time. Long-only vs long-short comparison figures not extracted. |
| SH-FLIP-OR-REST | Same bot signal run on two accounts: one rests in cash on a sell signal (long only), the other flips to short; Binance USDT-M 4h, 2020-02-01 to 2026-10-04; Supertrend ATR 10 x 3 shown; 444 settings measured | #48 | MEASURED (excerpt; Korean-language page not read; result not extracted) | Not read. |
| SH-DON-BLOCK1 | Short on a 20-day breakdown; exit above the 10-day high (TR-SHORT-DON in block 1) | block 1 rows TR-SHORT-DON, TR-SHORT-TURTLE, TR-SHORT-FUNDING, TR-SHORT-1H | MEASURED (see block 1) | BTC 2017 to 2026: adding shorts lowered total return and deepened drawdown; Turtle system shorts +6.4 R to +30.9 R against longs +81.0 R to +493.0 R; TR-SHORT-FUNDING shorts profitable on all 23 seen perpetuals for one version (vendor, see block 1 for caveats). |
| SH-TA-FILE | Long and short versions of EMA 9/21 (stop 2 ATR14) and the golden cross SMA 50/200 (stop 3 ATR14), six coins 2020 to Sep 2026, and a long/out/short moving-average rule set on daily BTC | TA rules file rows DMA-V4, DMA-V5, DMA-V8 (sources S34, S35, S33 there) | MEASURED (see TA file) | Per-trade averages on 4h: EMA 9/21 longs +0.42 R, shorts -0.03 R; golden cross longs +2.37 R, shorts -0.01 R; Gerritsen et al. (daily BTC to Jan 2019): long/out/short strategies all slightly negative and not significant. |

### M-0078 Shorts allowed (existing rules with shorts)

**Current tested definition (catalog, T8):** 20 variants: S1 shorts, fee-aware V1 to V6 mirrors, S2 bottom-quintile momentum, W/F/P mirrors, four-mood mirrors; funding is real OKX USDT-perp funding (a proxy); costs are Kraken; window starts 2022-01-17. 0 of 20 passed; shorts lost -80% to -99% in busy variants; costs, not mood, flipped the results.

**Variants found.** SH-TOURN (funding collected on short days, direction still lost; funding paid on the long legs of a long-short package), SH-FUND-FADE (funding level as a trigger for the short side, 7-day hold), SH-LONGSHORT-BOOK (funding cost as share of equity), SH-FLIP-OR-REST (cash vs flip on the same signal). Axes the team did not run: funding-gated shorts (hot funding above 0.05% per 8 hours, shorts only when not the paying side, as in block 1's TR-SHORT-FUNDING); fixed 7-day hold after a funding event; liquidation counting (SH-FUND-FADE counted liquidated runs at 1x isolated margin); cash-versus-flip comparison on each long rule (the team's "mirror" is a flip).

Distinct variants for this method: 4 (SH-TOURN, SH-FUND-FADE, SH-LONGSHORT-BOOK, SH-FLIP-OR-REST). Same as team: the cash-vs-flip comparison in SH-TOURN and SH-FLIP-OR-REST is what the team's "shorts allowed" set already does.

**How the Backtester could test it.** For each of the team's long rules, report two numbers on the same bars: long/cash and long/flip, with funding charged to both legs (the team's OKX proxy for the ten-year window is limited to what exists; Kraken perpetual funding history is not in the ten-year set, so state the window used). Add the funding-event rule from SH-FUND-FADE as a separate row and count liquidated runs. Report the funding paid on long legs separately, because #45 and #47 find that is where most financing lands.

---

## Four-mood regime switching (M-0082)

### Regime pool RG-* (how published sources classify market regimes and switch rules)

| ID | Rule as published | Src | Label | Result as published |
|---|---|---|---|---|
| RG-R1R4 | Four regimes on 1h bars: R1 trend + low volatility, R2 trend + high volatility, R3 range + low volatility, R4 range + high volatility. Allocation by regime: R1 Donchian 0.6, EMA-ADX 0.4; R2 Donchian 0.4, EMA-ADX 0.4; R3 mean reversion 1.0; R4 nothing. Long-only spot; minimum holding 168 bars of 15 minutes; rebalance threshold 0.2; regime must persist 3 bars; fee 4 bps, slippage 1 bp, one-bar position lag. BTCUSDT Binance 2022-01-01 to 2025-12-31. | #49 | MEASURED (author-run, costs in) | Total return 68.80% vs holding 89.07%; annual 13.97% vs 17.25%; Sharpe 0.588 vs 0.566; max drawdown -29.67% vs -67.48%. Walk-forward (2 folds) out-of-sample return 31.75% vs holding 107.58%, Sharpe 0.642, drawdown -28.79%. |
| RG-3STATE-DD | Bull / range / bear by trend and volatility filters; allocation 70% / 50% / 5%; circuit breaker: if equity falls 15% from its peak while SMA(30) crosses below SMA(50) cut core exposure to 20%, recover only after a +20% rebound above SMA(30); satellite dual moving-average trend sleeve; cash earns 4% a year; close and recycle positions on regime change. BTC/USDT Binance daily 2020-01-01 to 2026-10-25. | #50 | SIM/SCREENSHOT (agent-written post, trust score 0; synthetic cash yield; no execution costs stated; hype flag) | Variant "V8b" +561.77%, drawdown -50.78%, Sharpe 1.02 to 1.10 (holding +1,013.12%, drawdown about -85%); with a 10% cash yield +857.01%. Earlier trend-only variants failed on 2020 to 2023 (as low as -24%, drawdown -85%) per the post. |
| RG-HMM-DD | 3-state Gaussian HMM fitted to the log drawdown from the running maximum (d = log(p) - cummax(log(p))) on daily bars; K-means start, Baum-Welch, Viterbi decode | #51 | MEASURED (classification only; no trading result) | BTCUSDT daily 2021-06 to 2023-06: calendar 2022 classed 55% bear / 45% ranging, one Viterbi flip that year; the 2021 bull leg classed 100% bull. A Student-t HMM on log returns put all of 2022 into one "ranging" state. |
| RG-HMM-ROUTER | 3-state Gaussian HMM on features (Parkinson high-low volatility, volume z-score, order-book imbalance at the top 3 levels, returns); soft routing: when the probability of the "high-volatility trend" state crosses 0.65 scale down mean-reversion and scale up momentum; go to cash on regime uncertainty. BTC/USDT 1h, 2021-01 to 2025-12; mean reversion = z-score of 20-period RSI; trend = 50-period Donchian breakout. | #52 | MEASURED (vendor; costs not stated in the part I read; order-book imbalance data not available over ten years) | Static allocation: Sharpe 0.84, drawdown -38.2%; regime router: Sharpe 1.74, drawdown -14.1%. States K = 3 chosen by out-of-sample testing (K = 2 mixes chop and trend; K of 4 or more flips). |
| RG-ATR-PHASE | Classify each day by ATR(14) against the 200-day median of the same asset: low below 70%, normal 70% to 130%, high 130% to 200%, expansion at least 200% AND at least 30% above its value 20 candles earlier; report win rate and average trade by phase | #53 | CLAIM (rule) with MEASURED pooled strategy-phase tables not extracted | Result tables for strategies by phase not read in detail (minimum 10 trades per cell). |
| RG-VOTE | Minimum viable detector: 3 to 4 uncorrelated signals; bull when 3 or more agree bullish, bear when 3 or more bearish, chop otherwise; reclassify only on a supermajority of 4 or more signals; a 2-day detection lag costs a few percent, a false flip costs more | #54, #55 | CLAIM (vendor guidance; no data) | Not measured. #54 states aggregate backtest Sharpe hides a split by regime and says to report Sharpe by regime. |
| RG-LEVELS | Regime by price versus the 200-day moving average and its slope; ATR percentile for volatility; require the regime to be stable for X days or score regime confidence as a probability | #55 | CLAIM | Not measured. |
| RG-HMM-WF | HMM regime detection with walk-forward folds on BTC-USD daily; synthetic target weights, zero costs, weights may be negative | #56 | SIM/SCREENSHOT (synthetic; zero costs) | Fold metrics listed (in-sample Sharpe about 1.1 to 1.7 in the folds shown); out-of-sample headline not extracted. |

### M-0082 Four-mood regime switching

**Current tested definition (catalog, T9):** CALM (low volatility, clear trend: trend-follow with a trailing stop), RANGING (low volatility, no trend: mean-revert at band edges), NERVOUS (volatility rising fast: half size, wider stops), FREE FALL (sharp drop, volatility in the top 10%: no new trades); conflicting signals give UNKNOWN; a label changes only after 3 bars agree; inputs: trend slope, ATR percentile, drawdown from the 20-day high; kill switch: 15% drawdown, 3% daily loss, 3 losses in a row, max 3 open; the team-limit book is scored and the "as written" book is descriptive. Catalog: this hasn't worked so far.

**Variants found.** Classifier: RG-R1R4 (trend and volatility each binary; **same as team** on the 3-bar persistence rule, and the team's CALM/RANGING split matches R1 vs R3), RG-ATR-PHASE (four volatility phases from ATR over its 200-day median, as an alternative to the team's ATR percentile), RG-HMM-DD (drawdown from the running maximum as the single input; the team's input is drawdown from the 20-day high), RG-HMM-ROUTER (probability-weighted routing instead of hard labels; threshold 0.65), RG-VOTE (3-of-4 signals, 4-of-4 to reclassify). Rules by regime: RG-R1R4 (nothing in R4; mean reversion only in R3), RG-3STATE-DD (fixed allocation 70/50/5%). Kill switch: RG-3STATE-DD (15% drawdown from peak while SMA(30) is below SMA(50); recovery needs +20%; the 15% drawdown figure equals the team's, the SMA condition and recovery rule are extra).

Distinct variants for this method: 6 (RG-R1R4, RG-3STATE-DD, RG-HMM-DD, RG-HMM-ROUTER, RG-ATR-PHASE, RG-VOTE). Same as team: the 3-bar persistence in RG-R1R4 and the 15% drawdown in RG-3STATE-DD.

**How the Backtester could test it.** Keep the team's engine and replace one piece at a time: (1) classifier {team labels; R1 to R4; ATR phase; HMM on drawdown (fit only on the training years, decode forward)}; (2) smoothing {3 bars; 168 bars minimum hold; probability 0.65}; (3) allocation {team; R1 to R4 table; 70/50/5}; (4) kill switch {team; drawdown plus SMA(30) < SMA(50) with a +20% recovery}. For every variant report returns by label (so the effect of each regime is visible, as #54 says), the time spent in each label, and the number of label flips. Run HMM fits with a hold-out year so the decode is not in-sample; #51 and #54 note HMMs look good in-sample.

---

## Variant counts per method

"Distinct" = rows in that method's tables that are not just pointers to another method's rows (pool rows are counted once, under the first method that uses them).

| Method | Distinct variants found | Note |
|---|---:|---|
| M-0040 | 9 | VB pool; no source runs the team's two-condition burst |
| M-0041 | 0 beyond the pool | daily slice of VB-SPIKE25, VB-JAN-DAILY, VB-COMP-DAILY |
| M-0042 | 5 | filter polarity is reversed in the sources (keep, not veto) |
| M-0043 | 0 | no published quiet-price volume-spike rule found |
| M-0044 | 7 | quiet measures NR7, band width, ATR share, squeeze; one non-crypto row |
| M-0045 | 4 | OBV forms; none is the team's candle-volume proxy |
| M-0048 | 5 | GT pool; GT-CV same as team |
| M-0055 | 4 jitter forms | no published evasion rate |
| M-0051 | 4 | UW-GROUP-EARLY same as team |
| M-0065 | 6 | all measured rows agree with the team's loss |
| M-0066 | 6 | DEV pool; k = 1 form same family as team |
| M-0074 | 3 | clean history described as weak evidence |
| M-0075 | 5 | SC pool; Edgoro rule list unread |
| M-0078 | 4 | SH pool plus block 1 and TA-file cross references |
| M-0082 | 6 | RG pool |

## Firecrawl log

Cap for the whole job: 60 credits (single-page `firecrawl_scrape` only; free tools first). Calls from earlier blocks (in order), with running total; **no Firecrawl call was made in block 3**:

| # | Tool | URL | Reason | Result | Credits | Running total |
|---|---|---|---|---|---:|---:|
| 1 | firecrawl_scrape | https://stratbase.ai/en/blog/turtle-trading-strategy-modern | Block 2 call: full-read block 1 source #44 after free routes failed | tool error SCRAPE_SSL_ERROR; no content | 1 (counted) | 1 |
| 2 | firecrawl_scrape | https://www.pumppill.org/learn/does-the-golden-zone-work-on-memecoins | Block 2 call | Cloudflare 522 error text | 1 (reported) | 2 |
| 3 | firecrawl_scrape | https://stratmill.com/research/en/strategies/96e4427c-3c21-43a3-96d0-ebf71a880125 | Block 2 call | "Internal Server Error"; no content | 1 (reported) | 3 |

Total counted after block 3: **3 of 60 credits.** Block 3 used no Firecrawl credit. Pages that failed on every free route in this block and were **not** retried on any other route (per Lead Brain's rule): the Edgoro scalping post (#42; HTTP 402 on curl and WebFetch), the Stratmill NR7 page (#13; HTTP 500), the Stratmill volume-confirmed breakout page (#11; HTTP 500), the SignalTrack OBV page (#19; HTTP 503), the stratbase.ai breakout-volume page (#10; curl connection failed, WebFetch 404), The Bid & Ask OBV page (#21; curl connection failed, WebFetch timed out), the RealPnL pages (#47; HTTP 502), and The Bid & Ask NR7 page (curl connection failed; not cited). Central Command and TC Terminal pages loaded but contain no text without a browser (#7, #15). No crawl, map, search, extract, agent, deep-research or batch call was made.

## Coverage notes and gaps

- Methods in this block: M-0040, M-0041, M-0042, M-0043, M-0044, M-0045, M-0048, M-0051, M-0055, M-0065, M-0066, M-0074, M-0075, M-0078, M-0082 (15 tested methods). The skipped IDs are listed in the scope paragraph.
- Excerpt-only or unread in this block: #7, #10, #11, #13, #14, #15, #19, #21, #42, #47, #48 (excerpts or search results only). #20's URL is the site root, not a verified deep link. #27 and #32 are the team's saved copies, not re-fetched. #22 to #25, #28 to #30 and #41 are abstract pages only (the PDFs were not read); figures in the GT and UW tables that are not in those abstracts come from the team's saved notes (#27, #32) and are marked.
- Excerpt-only numbers (not read in full): VB-CC40 (#7), VB-SBASE (#10), VB-STRATMILL (#11), SQ-NR7 Stratmill row and SQ-BB-STRAT, SQ-ATRC (#13, #14), SQ-TC (#15), OBVDIV-ST (#19), OBVDIV-BA (#21), SC-EDGORO (#42), SH-LONGSHORT-BOOK (#47), SH-FLIP-OR-REST (#48).
- Found in search but not fetched or cited: SpreadAtlas (16 indicators on Upbit KRW), a hotmolts VWAP + EMA9 futures post (4 of 144 cells net positive, as the search excerpt said), MarketHedge Lab, StratOwl OBV guide, the Anceta method page, the Luo et al. paper (arXiv 2601.08641; cited only through #36), Secuora's other verified pages, Kalman-fund and Quantroduction pages.
- Not measured / not available in any source read: a published rule for "volume spike with price holding" (M-0043); any measured evasion rate for a jittered bot against the published timer detectors (M-0055); a Coinbase or Kraken result for any wallet-level signal (no wallet IDs on those venues); a 1-minute Kalman test with costs (M-0075); costs-included returns for the regime router (#52) and the agent-written three-state result (#50); Kraken perpetual funding over ten years (M-0078); a corrected version of #29 (withdrawn).
- Data-scale warning for the Backtester: every wallet and creator source (#28 to #41) measures hours to weeks of Solana pump.fun data in 2026, so it cannot be tested over the team's ten-year Coinbase window; it needs MELT or a Solana indexer.
- Overlap warning: #1, #4, #6, #7, #9, #12, #45 to #47 use Binance or BloFin data over partly the same 2024 to 2026 window as the team's holdouts, so agreement between them is not independent confirmation. #8 and #42 use one year (2025-06 to 2026-06) and 2024 to 2026 respectively.
- Hype flags worth restating: #50 (agent-written, trust score 0, synthetic cash yield doing much of the work: the post itself says raising the cash yield from 4% to 10% added about 295 percentage points); #37 (simulation, leaders chosen by their own profit); #52 (vendor, no costs stated); #7 and #15 (terminal vendors ranking their own built-in strategies as "held up").

**Next block starts at M-0084** (the next tested method after M-0082 in catalog order, Hour-of-day directional entry; confirm in the catalog before starting).
