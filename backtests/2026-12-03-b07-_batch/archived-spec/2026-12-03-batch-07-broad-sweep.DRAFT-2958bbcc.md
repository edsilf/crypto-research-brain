---
date: 2026-12-03
timezone: America/Denver (MST, UTC-7)
status: draft-for-overseer-review
batch: 07 (broad free-source sweep)
researcher: Crypto Researcher (assigned by Lead Brain for the Owner)
build_state: COMPLETE (written incrementally; 19 candidates; see 'Needs Backup Researcher' for uncovered sources)
---

# Batch 07: broad sweep of free crypto sources (ranked candidate methods)

Scope: free sources only (the Owner declined paid feeds such as PumpPortal). Focus on roughly Jun-Dec 2026. Search done with Firecrawl (`firecrawl_search`, then `firecrawl_scrape` on key pages). No trades, posts or sign-ups. Numbers are copied from the cited page; anything not on a page read is "not measured". Pre-registration (sha256 in `backtests/PREREG-LOG.md` before code runs) is the Backtester's job.

Costs for every test come from `<brain-root>/references/fees.md`: Binance.US 0% maker / 0.02% taker (0.04% round trip taker), Kraken Pro Tier 1 0.40% / 0.80%. Spot cannot short; long-only is primary.

> **Binding cost override (Crypto Researcher, 2026-12-03 ~23:02 MST):** every "0.04% RT" Binance.US figure in this file is a fees-only **sensitivity** number, not the pass/fail cost. The binding pass/fail floor for every test here is the team floor in references/fees.md: CEX = max(measured all-in incl. spread + size-aware slippage, 0.70% round trip); DEX = max(measured all-in, 2% per side). Report 0.04% RT and Kraken Tier 1 only as sensitivity rows.


Standard success gate for any entry below: >=100 independent trades, t>3, chronological holdout, multiple-testing correction (Holm or Bonferroni over every variant tried), BTC/ETH/SOL correlation and overlapping trades handled, replicate on a second data source.

Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean listings, unlocks (batch 01); whale lineage, graveyards, bundle screens (batch 02); pulse/Hawkes/unique wallets (batch 03); phi/Fibonacci/Elliott/round numbers (batch 04); X reference desks (batch 05); fees (batch 06).

## Ranked candidates (index)
| Rank | Candidate | Evidence class | Free data ready now? | Main gate problem |
|---|---|---|---|---|
| 1 | Stablecoin supply growth regime | measured (indirect) | yes (DefiLlama + Coinbase) | few independent regimes |
| 2 | Coinbase premium regime filter | claim | yes (Coinbase + Binance zips) | rule may rarely fire |
| 3 | Cross-sectional momentum, long-only weekly | measured (negative net of costs at 0.40 pp/week) | yes | cost; narrow US universe |
| 4 | Fear & Greed extreme-fear entries | claim | yes (alternative.me) | n below 100 |
| 5 | Google Trends attention shock | measured (old, conflicting) | partly (retrieval route unverified) | weekly n |
| 6 | 15-min reversal after taker flow | measured (gross 1.3 bp vs 5 bp cost) | yes (klines) | edge below cost; maker fills |
| 7 | US-exchange listing announcements | measured (old) | partly (hand-built event list) | n and decay |
| 8 | BTC options risk-reversal | measured (attenuating) | no (forward collection) | months of collection |
| 9 | Strategy (MSTR) Monday announcements | claim | yes (EDGAR + Coinbase) | priced-in; event count unknown |
| 10 | ETH/BTC rotation filter | claim | yes | few switches; hype |
| 11 | Rebound after liquidation-style days (price proxy) | claim | yes (proxy only) | clustered triggers |
| 12 | Hash ribbons | claim/descriptive | yes (mempool.space) | single-digit n |
| 13 | Solana DEX volume regime | claim | yes (DefiLlama) | contemporaneous |
| 14 | STH cost-basis regime (Glassnode) | measured by vendor | no (login) | data access |
| 15 | Crowd-euphoria veto (Santiment/Reddit) | claim | no | data access |
| 16 | Hyperliquid whale positioning | claim | no (forward collection) | history |
| 17 | Order-book depth veto | measured (no return test) | no (forward collection) | history |
| 18 | Polymarket odds lead-lag | none | unverified | likely coincident |
| 19 | F&G extremes -> spread multiplier (cost model) | measured | partly (spreads need collection) | collection |

## Candidate entries

Reading conventions. "Read depth" = full page (scraped in full) or excerpt (search-result snippet only; claims not confirmed against the full page). Rule thresholds are DESIGN PROPOSALS for the Backtester to fix in its pre-registration; they are not results. Every source's own numbers are quoted as printed.

---

### 1. Stablecoin supply growth as a BTC/ETH risk-on regime
- **Summary:** When the total stablecoin supply is expanding quickly, new dollars may be arriving to buy crypto; when it shrinks, the reverse. Academic VAR work finds USDT/USDC price deviations Granger-cause BTC returns; Kaiko reported stablecoin redemptions alongside ETF outflows in the recent drawdown.
- **Sources:** Drpress AJMSS VAR paper on stablecoins and BTC returns (https://drpress.org/ojs/index.php/ajmss/article/view/32611; date not captured; excerpt). Saggu, "Intraday Bitcoin response to Tether minting and burning" (https://ideas.repec.org/p/arx/papers/2501.05232.html, 2025; excerpt: positive response over 5-30 min windows, declining after 60 min). Block Research Lab working paper (https://www.blockchainresearchlab.org/2020/06/24/how-do-stablecoin-issuances-affect-cryptocurrency-markets/, 2020-06-24; excerpt). Kaiko-based "$12B stablecoin redemptions" piece (https://whale-alert.io/stories/9184022d6feaa7/Kaiko-data-shows-12B-in-stablecoin-redemptions-as-Bitcoin-ETFs-near-record-monthly-outflows; date not captured; excerpt). Preprint on stablecoin-crypto predictability under stress (https://www.preprints.org/manuscript/202605.0497, May 2026 id; excerpt).
- **Evidence class:** measured (academic, mixed: deviation-based, not supply-growth-based; event-study horizon is minutes). Supply-growth-as-regime is NOT directly measured in anything read. Hype flags: yellow.com "decade-long pattern" headline is a media claim, not read.
- **Falsifiable rule:** S_t = 7-day % change in total circulating stablecoin supply at 00:00 UTC. Long BTC at next 00:00 UTC if S_t is in the top tercile of its trailing 365-day window; exit when S_t falls below the trailing median or after 14 days; else cash. Variants: USDT-only, USDC-only, ETH and SOL as the held asset. Control: random-entry with matched holding periods.
- **Free data:** DefiLlama stablecoins host (`stablecoins.llama.fi`, aggregate chart and per-asset endpoints; exact paths per DefiLlama docs, to confirm live: not verified this run). DefiLlama docs (https://api-docs.defillama.com/, read in full) state the free API needs no key and free hosts return 429 at the free limit; the numeric limit is not stated on the page read. History length: not measured. Prices: Coinbase Exchange candles (public).
- **Test:** chronological 70/30 split, rule fixed on the 70%. Costs: Binance.US 0.04% round trip (0.02% taker per side) primary; Kraken Tier 1 1.20% maker+taker round trip as a stress. Gate: 100+ trades is unlikely for regime holds; use stationary-block bootstrap on daily returns and report trade count honestly. Holm correction over 4 supply variants x 3 assets.
- **Risks:** supply growth lags price (stablecoin issuance follows demand, so the signal may be coincident); USDT chain-migration jumps; overlapping holds shrink effective n.
- **Hype/pump flags:** none on the regime idea; media headlines about "minting coincides with rallies" are correlation stories.

### 2. Coinbase premium (Coinbase BTC-USD vs Binance BTC-USDT) as a US-demand regime filter
- **Summary:** CryptoQuant's index is the % gap between BTC on Coinbase and on Binance; above zero is read as US buying, below zero as US selling. It has been negative most of 2026.
- **Sources:** CryptoQuant explainer (https://cryptoquant.com/blog/6b045e2925900016f066580b-Coinbase-Premium-Index-Explained-How-to-Read-US-Spot-Demand-for-Bitcoin; data through 2026-11-22; read in full). CryptoQuant quicktake, premium "negative since May 2026" (https://cryptoquant.com/insights/quicktake/6b0ad6b44ed18f3ea192c11c-Coinbase-Premium-Still-Negative-but-Selling-Pressure-Is-Easing; excerpt). Bull Score article (https://www.tradingview.com/news/cryptobriefing:1728ee173094b:0-bitcoin-s-bull-score-drops-to-zero-signaling-bearish-trend-cryptoquant/; excerpt).
- **Evidence class:** claim (vendor blog; its own examples are mixed). Numbers printed there: negative on 286 of 326 days in 2026; 2020-01-01 to 2026-11-22 median daily reading +0.0133%, 81.8% of days within +/-0.1%, positive on 51.9% of days; 2026-01-05 positive print after 22 negative days, BTC 22.2% lower 30 days later; 2026-02-05 reading -0.1889%, +7.1% in 30 days and +29.7% in 90 days. No out-of-sample test or trade count is given. Hype flags: vendor uses selected dates; "red flag" headlines on news sites.
- **Falsifiable rule:** P_t = (Coinbase BTC-USD close / Binance BTC-USDT close - 1) at 00:00 UTC, 14-day mean. Long BTC (Coinbase spot) at next open when P_t > 0 and BTC > its 200-day mean; cash otherwise. Variant B: contrarian, long only when P_t is below -2 trailing sigma and BTC < 200-day mean (the case CryptoQuant cites). Both rules fixed before testing.
- **Free data:** Coinbase Exchange public candles (BTC-USD); Binance public klines via https://data.binance.vision (daily/monthly zip files with .CHECKSUM, read in full at https://github.com/binance/binance-public-data) for BTCUSDT. History: not measured per symbol. Basis caveat: fees.md notes Binance.US mid sat ~$35 above Coinbase in one snapshot, and USD vs USDT quoting differ, so the Backtester should use Binance.com data only for the signal, trade on Coinbase/Binance.US.
- **Test:** 70/30 chronological, costs Binance.US 0.04% RT and Coinbase fee tier per fees.md, placebo = shuffled premium series with same autocorrelation (circular shift). Multiple-testing: 2 rules x 3 windows. t>3 on holdout.
- **Risks:** a regime filter produces few independent signals; the premium was negative 286/326 days in 2026, so the long rule may almost never fire in the holdout; USDT depeg noise.
- **Hype/pump flags:** none.

### 3. Cross-sectional momentum / reversal, long-only weekly, on spot-tradable coins
- **Summary:** Rank coins by recent return and hold the winners. Two 2026 papers say the effect either vanishes after realistic costs or fades; this is a replication-with-lower-costs test (Binance.US fees are far below the cost used in the paper).
- **Sources:** Arefev, "Cross-Sectional Momentum in Cryptocurrency: A Net-of-Costs Replication on Tradable Binance Perpetuals (2020-2026)", SSRN 7404139, posted 2026-09-10 (https://papers.ssrn.com/sol3/Delivery.cfm?abstractid=7404139; abstract read in full). ACFR/AUT "Time-Series and Cross-Sectional Momentum in the Cryptocurrency Market: ... under Realistic Assumptions" (https://acfr.aut.ac.nz/__data/assets/pdf_file/0009/918729/Time_Series_and_Cross_Sectional_Momentum_in_the_Cryptocurrency_Market_with_IA.pdf; date not captured; excerpt of a table). arXiv 2606.00060 walk-forward ML Bitcoin trading under costs (https://arxiv.org/html/2606.00060v1; June 2026 id; excerpt). Extends batch 05 item 11 (TSMOM) in `references/2026-12-03-ref-51bodila-quant-reading-list-20.md`.
- **Evidence class:** measured. Arefev: 832 archived Binance USD-M perpetual symbols, daily panel, pre-committed J/K; J=1/K=1 and J=2/K=2 net spreads not distinguishable from zero under three tests; gross J=1/K=1 spread +0.573%/week vs cost 0.40 pp/week; J=2/K=2 net spread flips sign with rebalancing phase. Single author, independent researcher, 8 pages, not peer reviewed. Hype flags: none; paper explicitly says it is not claiming momentum is a myth.
- **Falsifiable rule:** every Sunday 00:00 UTC rank the Coinbase USD pairs listed for at least 365 days and in the top 20 by trailing 30-day quote volume by the prior J-week return (J=1 and J=2, as in the paper). Hold the top quintile equal-weight long-only for K=J weeks, no shorts. Benchmark: equal-weight all 20. Reversal variant: bottom quintile. Rule success = net excess return vs benchmark.
- **Free data:** Coinbase Exchange daily candles (public); Kraken daily OHLC only returns the most recent 720 entries (Kraken doc, read in full: https://docs.kraken.com/api/docs/rest-api/get-ohlc-data/), so Kraken cannot supply multi-year history by REST; Binance public data zips for the long history. Universe survivorship needs the Backtester's explicit delisting handling.
- **Test:** 70/30 chronological; also report the paper's rebalance-phase sensitivity (7 start days). Costs: Binance.US 0.04% RT vs Kraken Tier 1 1.20% maker+taker RT stress; a 20-coin long-only book at 1 week turnover makes cost the deciding variable. Gate: weeks x quintile names give 100+ position-weeks; t>3 on the net excess; Holm over J, K, phase.
- **Risks:** Binance.US and Coinbase universe is narrower than 832 perps; BTC/ETH/SOL correlation; overlapping holds if K>1.
- **Hype/pump flags:** none.

### 4. Fear & Greed extreme-fear entries, long hold
- **Summary:** Buy BTC when the Crypto Fear & Greed Index falls into "extreme fear" and hold for weeks; selling on greed is reported as unreliable.
- **Sources:** Code Meets Capital backtest (https://codemeetscapital.substack.com/p/backtesting-fear-and-greed-index; date not captured; excerpt: buying in extreme fear works best with a long hold; selling on extreme greed is unreliable; more trading means lower returns; costs not included). Kraken Learn explainer (https://www.kraken.com/learn/crypto-fear-greed-index; cherry-picked examples by its own description; excerpt). SSRN, "How Useful is the Crypto Fear and Greed Index..." (https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4407405, 2023; excerpt). r/CryptoCurrency F&G DCA post (https://www.reddit.com/r/CryptoCurrency/comments/1bb963s/dca_strategy_using_the_fear_greed_index/; claims 152% vs 124.81% for plain DCA; period and fees not captured; Reddit scrape unsupported).
- **Evidence class:** claim (Substack, Reddit) plus one measured paper on a different outcome (item 20). Hype flags: "Surprising Results" Reddit title; Kraken page calls its examples cherry-picked.
- **Falsifiable rule:** F_t = daily index value. On the first day F_t <= 24 after at least 7 consecutive days above 24, buy BTC at next 00:00 UTC; sell 30 days later (variants: 7, 90 days). Control: random-date entries with the same holding period, 10,000 draws; success = the F&G entries beat the random-entry distribution at p<0.05 after Holm over 3 horizons x 3 assets.
- **Free data:** alternative.me API (`https://api.alternative.me/fng/?limit=0&format=csv`; page read in full: `limit=0` returns all data; attribution required; commercial use allowed with attribution next to displayed data). History start: Feb 2018 per arXiv 2602.07018 (sample Feb 2018-Jan 2026, N=2,896). Prices: Coinbase candles.
- **Test:** chronological split by event date; costs Binance.US 0.04% RT; the count of non-overlapping fresh extreme-fear entries is not measured and is probably below 100 for BTC alone, so the n>=100 gate may be impossible; report that and pool BTC/ETH/SOL with a clustered standard error.
- **Risks:** the index embeds volatility and momentum (arXiv 2602.07018 reports 85% concordance with DVOL extremes), so it may proxy a vol filter; few independent events.
- **Hype/pump flags:** DCA "beats" claims without fees are marketing-grade.

### 5. Google Trends attention shock for "bitcoin"
- **Summary:** A jump in search interest may precede positive returns and volume as retail arrives (older studies); newer evidence is thin.
- **Sources:** Nasir et al., "Forecasting cryptocurrency returns and volume using search engines" (https://eprints.whiterose.ac.uk/id/eprint/184076/, 2019; excerpt: search frequency leads positive returns and a volume surge). Urquhart, "What causes the attention of Bitcoin?" (https://www.sciencedirect.com/science/article/abs/pii/S016517651830065X, 2018; excerpt: realized volatility and volume drive next-day attention, i.e. the reverse direction). arXiv 2106.07104 (https://arxiv.org/html/2106.07104v1; excerpt: Bitcoin not correlated with a general uncertainty index). CoinDesk 2015 piece on search volume predicting trading volume (https://www.coindesk.com/markets/2015/10/02/study-google-searches-can-predict-bitcoin-trading-volume).
- **Evidence class:** measured but old and conflicting on direction of causality; none from the last 6 months. Hype flags: none.
- **Falsifiable rule:** weekly Google Trends index for "bitcoin" (worldwide), z-score of the week-over-week change over trailing 52 weeks. Long BTC at the Monday 00:00 UTC open after a week with z > +1.5, exit after 1 week; mirror rule with z < -1.5 for avoidance. Placebo: same rule on a neutral query (for example "weather").
- **Free data:** Google Trends weekly series (5-year window per the explore URL parameter; the trends.google.com page itself returned "No information available" to Firecrawl, so retrieval method is the Backtester's, e.g. the unofficial pytrends library: availability and rate limits not verified). Weekly data are relative (0-100) and re-sampled per pull: pull several times and average.
- **Test:** at most about 260 weekly observations exist in a 5-year window, so the 100+ trade gate cannot be met on weekly BTC with a rare-event threshold (event count: not measured). Treat as a descriptive test with permutation p-values and say so.
- **Risks:** index re-scaling and sampling noise; search follows price (Urquhart); few events.
- **Hype/pump flags:** none.

### 6. 15-minute reversal after taker-aggressive candles (cost-control test)
- **Summary:** In 183 Binance pairs, betting against the previous 15-minute candle has a small measurable edge, larger after moves driven by aggressive taker flow. The paper itself says the edge is smaller than the cost.
- **Sources:** Kitron and Wengrowicz, "Short-horizon mean reversion in cryptocurrency markets: a matched cross-market measurement", arXiv 2608.21888v1, 2026-08-22 (https://arxiv.org/html/2608.21888v1; abstract and introduction read; body partly read). Extends batch 03 signed-flow note `2026-12-03-backup-pulse-signed-flow-imbalance.md`.
- **Evidence class:** measured. Printed: 90% of 183 Binance pairs show significant reversal vs 2.7% of 187 US stocks/ETFs; reversal concentrates after aggressive taker flow; gross edge peaks near 1.3 bp per trade against a 5 bp round-trip cost, "too small to clear benchmark spot capture costs"; AUC gap +0.011 (95% CI [+0.008, +0.014]) under the most conservative accounting; frozen six-month holdout. Independent researchers, not peer reviewed. Hype flags: none.
- **Falsifiable rule:** on BTC, ETH, SOL USDT 15-minute bars, after any bar with return < 0 and taker-buy share of volume < trailing median, go long at next open, exit at the next bar close. Variant: maker-only limit at the prior bid (fill probability must be measured, not assumed). Prediction (to falsify): net PnL <= 0 at 0.04% RT; at 0.00% maker entry plus 0.02% taker exit the edge is the only version that could survive.
- **Free data:** data.binance.vision spot klines 15m (kline files include taker-buy volume columns per standard schema; confirm in a file header) and aggTrades; Coinbase 15m candles for a second source. History: since symbol listing; not measured.
- **Test:** 70/30 chronological, trade count will exceed 100 by far; costs per fees.md Binance.US (0%/0.02%) and Kraken Tier 1 (0.40%/0.80%: edge cannot clear). Success: t>3 net with a maker-fill model validated on aggTrades.
- **Risks:** maker fill adverse selection (fills happen when price keeps falling); the paper's 5 bp cost is not Binance.US's own number.
- **Hype/pump flags:** none; this is a "known negative" control and a useful cost-model calibration.

### 7. Exchange listing announcements on Coinbase / Binance.US (not Korean)
- **Summary:** Event studies find positive abnormal returns around exchange listings, with large differences by exchange; most data predate 2022. Korean listings are in batch 01 and rejected; this tests US-exchange announcements.
- **Sources:** "Market Reaction to Exchange Listings of Cryptocurrencies" (https://www.researchgate.net/publication/335690724_Market_Reaction_to_Exchange_Listings_of_Cryptocurrencies; ~2019; excerpt: 327 listings of 180 cryptocurrencies on 22 exchanges, average abnormal return 5.7% on the listing day and 9.2% over the window from 3 days before to 3 days after, up to 25.5% on the day for a few exchanges). Springer, "Cross-listings of blockchain-based tokens issued through ICOs" (https://link.springer.com/article/10.1007/s10203-021-00323-0, 2021; excerpt: 250 cross-listings of 135 tokens on 22 exchanges, 6.51% on the day, 9.97% over a seven-day window, up to 34% on one exchange). "Announcement effects in the cryptocurrency market" (https://www.researchgate.net/publication/341117503_Announcement_effects_in_the_cryptocurrency_market; excerpt: 22 significant abnormal returns). ScienceDirect, "Shockwaves in cryptocurrency markets" (https://www.sciencedirect.com/science/article/pii/S1544612326009293, 2026; excerpt: significant pre-event abnormal performance may indicate leakage).
- **Evidence class:** measured, old (2017-2020 style samples); decay since is not measured. Hype flags: aggregator posts such as alphid.ai "listings drive November 2026 exchange activity" are filler (excerpt only, no data).
- **Falsifiable rule:** for each Coinbase listing-roadmap or "now trading" announcement (timestamp from Coinbase's own blog/X post), if the token already trades on Binance.US or Kraken, enter long at the first 1-minute close after the post and exit at +60 minutes and at +24 hours (two arms). Skip tokens without a Binance.US or Kraken market.
- **Free data:** announcement timestamps from Coinbase's blog and X posts (the x namespace can fetch posts; not done this run); 1-minute candles from Coinbase Exchange / Kraken (Kraken 1m only 720 recent entries, so capture forward) for a live-collection design. History: public candles reach back, but announcement lists must be hand-built: count not measured.
- **Test:** event window; require 100+ announcements (likely not reachable for US-exchange announcements since 2024: not measured); permutation against random times for the same token; costs 0.04% RT Binance.US, Kraken Tier 1 stress. t>3 on holdout, Holm over 2 exit arms.
- **Risks:** front-running by the announcement's own leak (pre-event drift per ScienceDirect 2026), thin books after the pop, survivorship.
- **Hype/pump flags:** listing-pump hype is high in social media; this is a measured-effect test only.

### 8. BTC options risk-reversal (25-delta) as a next-day return predictor
- **Summary:** A PhD dissertation finds that the call-minus-put implied-volatility skew predicts BTC returns, but the signal weakens after January 2024.
- **Sources:** Neo Meng Hwee, "Bitcoin Options Risk-Reversal Predictability", SMU dissertation, 2026-05-07 (https://ink.library.smu.edu.sg/cgi/viewcontent.cgi?article=1885&context=etd_coll; abstract and summary read). ResearchGate, "State-dependent Bitcoin risk: evidence from portfolio analysis and option-implied skew" (https://www.researchgate.net/publication/413678241_State-dependent_Bitcoin_risk_evidence_from_portfolio_analysis_and_option-implied_skew; excerpt: "baseline regressions provide limited evidence that RR25 consistently predicts future realized volatility or returns", a conflicting result). Liu, "When Rises Raise Implied Volatility", SSRN 7619639 (https://papers.ssrn.com/sol3/Delivery.cfm/7619639.pdf?abstractid=7619639&mirid=1; excerpt: hourly Deribit 30-day IV indices 2021-2026, skew follows the trend).
- **Evidence class:** measured (in-sample regressions), conflicting. Printed: daily Deribit data April 2021-December 2025, 1,723 observations; 25-delta 90-day RR significant at 1% in the 13-variable baseline with Newey-West errors; RR t-stat 1.91 univariate to 3.73 full baseline; effect concentrated in day one, cumulative coefficient positive through days 1-6; pre-2024 RR t=3.18, BF t=3.44, R-squared 4.58%; post-2024 RR t=2.22, BF t=0.38, R-squared 2.80%; Chow test F=1.76, p=0.040. No trading rule or costs tested. Hype flags: onebullex.com and newhedge.io pages are generic explainers.
- **Falsifiable rule:** at 00:00 UTC compute 25-delta 90-day RR (call IV minus put IV) from Deribit; if RR is above its trailing 365-day median go long BTC for 24 hours, else cash. Exact sign: the dissertation's coefficient direction is described as positive in the cumulative regression; the Backtester must confirm the sign convention from the paper's text before pre-registration.
- **Free data:** Deribit public API (no key needed for public market data per Deribit convention; endpoint names and history not verified this run). Historical RR is not offered free in verified form: newhedge.io shows a 1-day-resolution chart free, API needs sign-up (not done). Practical route: snapshot Deribit public tickers daily from now on (forward collection).
- **Test:** forward collection of N days is required, so the first result is months away; interim: replicate the paper's regression only if its data appendix is public (not checked). Costs: Binance.US 0.04% RT; 100+ daily trades means 100+ days of collected RR.
- **Risks:** structural break post-2024 (Chow p=0.040); one dissertation; contradictory second source.
- **Hype/pump flags:** none.

### 9. Strategy (MSTR) weekly purchase announcements
- **Summary:** Strategy typically announces BTC purchases on Mondays; the question is whether announcement days carry a measurable return pattern for BTC.
- **Sources:** Bitcoin Magazine, "Strategy Adds 1,195 Bitcoin and Buys Back $227 Million of STRC on the Day It Leaves MSCI", 2026-11-30 (https://bitcoinmagazine.com/news/strategy-mstr-adds-1195-bitcoin; excerpt). Bitcoin.com, Strategy shares revisit early-2024 lows (https://news.bitcoin.com/finance/strategy-shares-revisit-early-2024-lows-saylor-bitcoin-quantum-risks/; date not captured; excerpt: 852,500 BTC treasury valued at $46.34B, about 27.9% below acquisition cost). Gate blog page "MSTR Plunges 15.5% in a Single Day" is dated 2026-12-04 in its text, which is after today's date (2026-12-03 MST): date anomaly, not used.
- **Evidence class:** claim (news); no event study found. Hype flags: price-impact narratives, exchange-blog articles with date anomalies.
- **Falsifiable rule:** event days = Mondays with an SEC 8-K from Strategy reporting BTC purchases. Measure BTC return from Monday 09:00 ET to Tuesday 09:00 ET vs non-announcement Mondays. If the mean difference is not > 0 at p<0.05 (Holm over 3 windows: 1h, 24h, 72h), drop.
- **Free data:** SEC EDGAR 8-K filings (free, public; rate-limit policy not re-verified this run); Coinbase 1-hour candles. Event count: not measured.
- **Test:** pure event study first (no entries); only if significant, build a rule with Binance.US costs 0.04% RT. Gate: 100+ events if the history since 2020 allows (not measured).
- **Risks:** announcements are expected and priced; flows from the company are small against volume; MSCI index removal mechanics in Nov 2026 are a one-off.
- **Hype/pump flags:** Saylor-driven narratives; treat headlines as promotional unless numbers come from the filing.

### 10. ETH/BTC relative-strength rotation (altseason filter)
- **Summary:** When ETH/BTC breaks above its trend while BTC dominance falls, hold ETH rather than BTC. Current commentary says dominance holds near 58-60%.
- **Sources:** Yahoo Finance, "ETH/BTC Breakout Fuels Altcoin Season 2026 Hopes as Bitcoin Dominance Holds 60%" (https://finance.yahoo.com/markets/crypto/articles/eth-btc-breakout-fuels-altcoin-150000791.html; excerpt). Phemex, dominance rising toward 58% with BTC at $60,141 (https://phemex.com/blogs/bitcoin-dominance-climbing-altcoins-bleed; excerpt). Bybit x Block Scholes, "The Altcoin Rotation" (https://www.blockscholes.com/research/bybit-x-block-scholes-the-altcoin-rotation-why-and-when-altcoins-outperform-bitcoin; exchange-sponsored research; excerpt, describes cycle patterns). r/CryptoMarkets dominance thread (https://www.reddit.com/r/CryptoMarkets/comments/1tm2sxs/btc_dominance_is_58_and_altseason_is_still_the/; scrape unsupported).
- **Evidence class:** claim; no measured out-of-sample test found. Hype flags: "BEST Alt Season Indicators" YouTube, "altseason hopes" headlines.
- **Falsifiable rule:** each Sunday 00:00 UTC, if ETH/BTC (Coinbase ETH-USD / BTC-USD) close > its 50-day mean AND the 50-day mean > the 200-day mean, hold ETH next week; else hold BTC. Benchmark: 50/50 ETH-BTC weekly rebalanced. Same filter with SOL/BTC as a variant.
- **Free data:** Coinbase daily candles for BTC, ETH, SOL (public). History: not measured per asset.
- **Test:** 70/30, costs 0.04% RT per switch Binance.US; count switches (likely well under 100); circular-shift placebo; Holm over 2 assets x 2 windows. Report honestly if n is low.
- **Risks:** few regime switches; long-only means no benefit from ETH underperformance beyond holding BTC.
- **Hype/pump flags:** high (altseason content is promotional).

### 11. Rebound after liquidation-cascade days (price-only proxy)
- **Summary:** After a forced-liquidation spike, price may overshoot; the free version uses a price and volume proxy because liquidation history is not free.
- **Sources:** Kaiko, "Bitcoin Below $70K: The Crash, The Data, and What Comes Next" (https://www.kaiko.com/resources/bitcoin-below-70k-the-crash-the-data-and-what-comes-next; date not captured, covers 31 Jan-2 Feb 2026; excerpt: order book depth at 10 bps fell 65% from $38M in September 2025 to $14M; thin weekend liquidity amplified the cascade; "seven drivers, one cascade"). CoinGlass homepage snapshot (https://www.coinglass.com/; page ad dated 2026-11-12; excerpt: liquidation 2.62B, +997.36%). CoinGlass API pricing (https://www.coinglass.com/pricing): Hobbyist $29/month, 30 requests per minute; no free historical tier found. Extends batch 03 `2026-12-03-backup-pulse-liquidation-bursts.md`.
- **Evidence class:** claim (descriptive, post-hoc narrative); no return test. Hype flags: crash-narrative headlines.
- **Falsifiable rule:** on BTC/ETH/SOL 1-hour bars, trigger when the 1-hour return is at or below the trailing 90-day 1st percentile AND 1-hour volume >= 3x the trailing 24-hour median; long at next open, exit at +24 hours. Proxy only; true liquidation data would need a paid API or forward collection of exchange liquidation streams.
- **Free data:** Coinbase 1-hour candles (public) and Binance klines zips; liquidation data: not free (CoinGlass API from $29/month).
- **Test:** 70/30, costs 0.04% RT Binance.US, Kraken Tier 1 stress; count triggers (not measured); random-trigger placebo; t>3; no stop-loss tuning.
- **Risks:** catching a falling knife; clustered triggers inside one crash overlap heavily; thin weekend books.
- **Hype/pump flags:** "buy the cascade" posts are common and unverified.

### 12. Hash Ribbons miner-capitulation buy signal
- **Summary:** When miners capitulate and the 30-day hashrate average climbs back above the 60-day, historically price has bottomed, but recent cycles disagree.
- **Sources:** Axel Adler Jr, "Bitcoin Hash Ribbons: Miner Capitulations and What Followed" (https://axeladlerjr.com/bitcoin-hash-ribbons-capitulation-signals-buy-triggers/; date not captured; excerpt: worked 2018-2023, in 2025-2026 price kept falling after recoveries; Jan 6-Feb 25 2026 capitulation of 51 days, BTC at end $67,485, +10% at +90 days, +16% at +180 days). LookIntoBitcoin definition (https://www.lookintobitcoin.com/charts/hash-ribbons/; excerpt, quotes Charles Edwards: "possibly the most powerful Bitcoin buy signal ever"). Binance Square post on capitulation in 2026 (https://www.binance.com/en/square/post/393464721595271; excerpt: "188 of ..." days, denominator not captured; exchange-promotional).
- **Evidence class:** claim / descriptive (a handful of events); simulated charts. Hype flags: "most powerful buy signal ever", Binance Square promo.
- **Falsifiable rule:** hash ribbon = 30-day mean of hashrate vs 60-day mean. After a capitulation (30d < 60d), the day 30d crosses back above 60d, buy BTC at next 00:00 UTC, sell 90 days later. Falsified if mean 90-day return of recovery crosses is not above random-date 90-day returns at p<0.05.
- **Free data:** mempool.space `GET Hashrate` endpoint (REST docs read: https://mempool.space/docs/api/rest; rate limits enforced with HTTP 429, numeric limit not stated on the page). History length: not measured.
- **Test:** descriptive only: events since 2016 number in the single digits to low tens (count not measured), so the 100+ trade and t>3 gates cannot be met; use as a regime tag, not a trading rule, and report it.
- **Risks:** tiny sample; hashrate dynamics now driven by AI/energy economics (not measured).
- **Hype/pump flags:** high.

### 13. Chain-level DEX volume and fees as a SOL demand regime
- **Summary:** Rising on-chain trading volume on Solana may precede or confirm SOL strength; falling activity (pump.fun graduation rate down) may signal fading.
- **Sources:** DefiLlama chain/fees pages (https://defillama.com/fees/chain/open; excerpt only: site tracks fees by chain). WuBlockchain on X (https://x.com/WuBlockchain/status/2066989377797206343; date not captured; excerpt: pump.fun token graduation rate fell about 80% over three months to 0.26% and average daily revenue dropped to about $800,000). Dune dashboards (https://dune.com/franciscomoney/pumpfun2024data, https://dune.com/queries/5348896; excerpts). Bitget Academy (https://web3.bitget.com/en/academy/letsbonk-fun-vs-pump-fun-which-solana-memecoin-launchpad-wins-in-2026; exchange marketing; excerpt: by July 2026 LetsBONK.fun held 49.8% share vs Pump.fun 40.9%).
- **Evidence class:** claim (dashboards and tweets); no return test. Hype flags: X post headline, Binance Square posts disagree on graduation rate (a Binance Square excerpt cites 1.08%, an earlier week; date not captured).
- **Falsifiable rule:** 7-day change in Solana DEX volume (DefiLlama dexs overview, Solana). Long SOL (Coinbase/Binance.US spot) next day if the change is in the top tercile of trailing 180 days; exit after 7 days; else cash. Pump.fun graduation rate (Dune) is a secondary regime flag only.
- **Free data:** DefiLlama free API (no key; endpoint path to confirm live; not verified). Dune queries: reading dashboards is free; API execution needs a key and credits (not verified).
- **Test:** 70/30; costs 0.04% RT Binance.US; effective n is regime-based; pre-register the one tercile threshold; placebo using ETH-chain volume on SOL.
- **Risks:** volume follows price (contemporaneous); launchpad share shifts change what the graduation rate means.
- **Hype/pump flags:** memecoin launchpad metrics are heavily promoted; no Binance.US trading of the underlying memecoins.

### 14. Short-term-holder cost basis / proximity cost-basis regime (Glassnode)
- **Summary:** Glassnode argues BTC's behavior depends on whether price is above or below the average cost of recent buyers (STH cost basis) and how much supply sits near price; its newer "proximity" metrics are said to add more predictive power than STH aggregates.
- **Sources:** Glassnode Research, "Quantifying Support and Resistance: Proximity-Weighted CBD" (https://research.glassnode.com/quantifying-support-and-resistance-proximity-weighted-cbd/; images dated 2026-10; read in full). The Week On-chain: Week 45 2026 "Running on Empty" (https://research.glassnode.com/the-week-onchain-week-45-2026/; excerpt: BTC slipped below the STH cost basis at $75.6K). Week 38 2026 "Escape Velocity" (https://research.glassnode.com/the-week-onchain-week-38-2026/; excerpt: price above the True Market Mean at $77K and the STH cost basis; large LTH supply block at $84K-$85K). Week 24 and Week 01 2026 pages (excerpts: STH-MVRV 0.81 to 0.90, and 0.79 to 0.95).
- **Evidence class:** measured by the vendor (in-sample regressions for BTC and ETH across horizons, explanatory power added over lagged momentum; "Proximity Premium significant at the 1% level for both BTC and ETH"); the page gives no sample period, trade rule, costs or out-of-sample test in the parts read. Hype flags: vendor promotes its AlphaLab product in the article.
- **Falsifiable rule (simple version):** hold BTC while the daily close is above the STH cost basis, cash otherwise. Costs, sample and the cost-basis series definition come from the Glassnode series; the proximity metrics are not reproducible without UTXO age data.
- **Free data:** Glassnode Studio free tier history and API access: not verified (Studio pages require a login; no sign-ups made). Alternatives (Coin Metrics community data, on-chain UTXO sets) are not verified.
- **Test:** blocked until a free source for STH cost basis is confirmed (see needs-Backup list). If obtained: 70/30, costs 0.04% RT, circular-shift placebo.
- **Risks:** one vendor's definitions; regime filter gives few independent trades.
- **Hype/pump flags:** vendor-product promotion; weekly commentary is narrative.

### 15. Crowd-euphoria veto (Santiment social data, Reddit threads)
- **Summary:** Santiment's framework reads extreme crowd optimism as a warning and extreme pessimism as a bullish contrarian setup.
- **Sources:** Santiment Insights: "Crypto Sentiment Sinks As Fear Creates Contrarian Opportunity", 2026-11-02 (https://app.santiment.net/insights/read/crypto-sentiment-sinks-as-fear-creates-contrarian-opportunity-11301; excerpt). "This Week in Crypto W3 May 2026" (https://app.santiment.net/insights/read/this-week-in-crypto-full-written-summary-w3-may-2026-10880; excerpt: a 2.23 bullish-to-bearish comment ratio was the most euphoric of 2026, "a contrarian setup that historically precedes short-term pullbacks"). W4 Feb 2026 summary (https://app.santiment.net/insights/read/this-week-in-crypto-full-written-summary-w4-february-2026-10606; excerpt). W4 Oct 2026 (https://app.santiment.net/insights/read/summary-this-week-in-crypto-w4-oct-26-11299; excerpt: extreme crowd pessimism normally reads as bullish).
- **Evidence class:** claim (vendor commentary; "historically precedes" without a sample or n). Hype flags: vendor narrative, no numbers on hit rate (not measured).
- **Falsifiable rule:** daily Santiment bullish-to-bearish social comment ratio for BTC; when above its trailing 365-day 95th percentile, block new BTC longs for 7 days (veto); test whether blocked days have lower mean forward 7-day return than unblocked days.
- **Free data:** Santiment free-tier history and API limits: not verified; Reddit history is not free and Firecrawl cannot scrape reddit.com (see blocked list). Not testable on free data today.
- **Test:** blocked; if the data exist, veto test with t>3 on the difference in means, Holm over 3 percentile thresholds.
- **Risks:** vendor metric changes; low-frequency extremes.
- **Hype/pump flags:** moderate.

### 16. Hyperliquid whale net-positioning as a contrarian or follow signal
- **Summary:** Large Hyperliquid accounts' long/short ratio is widely reported; 2026 headlines show whales flipping net short in late October.
- **Sources:** Crypto Briefing, whale BTC shorts highest since Oct 2025 (https://cryptobriefing.com/hyperliquid-whales-bitcoin-shorts-highest-since-october-2025/; as of 2026-11-07: BTC shorts $892M-$924M vs longs $454M-$483M; whales flipped to net short on 2026-10-27; excerpt). KuCoin flash (https://www.kucoin.com/news/flash/hyperliquid-whale-holdings-reach-8-23b-short-positions-outweigh-longs; 2026-10-17: shorts $4.4B at 53.43%, longs $3.83B; excerpt). Binance Square (https://www.binance.com/en/square/post/10-29-2026-hyperliquid-whales-hold-8-08-billion-in-positions-as-long-short-ratio-stands-at-0-87-382438338941335; 2026-10-29; excerpt). CoinGlass Hyperliquid whale page (https://www.coinglass.com/hyperliquid?symbol=BTC; live snapshot only). Extends batch 02 `2026-12-03-whale-smart-money-copy-following.md` (copy-following was rejected there).
- **Evidence class:** claim (news snapshots, no return test). Hype flags: "whales rapidly shifting" X posts, flash news without methodology; whale definition varies by outlet (not measured).
- **Falsifiable rule:** daily whale long share of notional on Hyperliquid BTC; if below 40% for 3 consecutive days, go long BTC spot for 7 days (contrarian arm); follow arm: short-side not available on Binance.US spot so follow arm = cash. Falsified if contrarian arm mean 7-day net return <= random-entry baseline.
- **Free data:** CoinGlass shows a live snapshot only; its API from $29/month with no free history found. Hyperliquid public info API serves candles, funding and trades for coins (per Firecrawl's Alexandria provider list); per-address whale history needs an address list (not free in verified form). Forward collection from the public API is the only free route.
- **Test:** forward collection first; no historical test possible now. Costs 0.04% RT.
- **Risks:** definition drift, perp-only venue (not US-accessible for the user: Hyperliquid is data-read only), few events.
- **Hype/pump flags:** high.

### 17. Order-book depth regime as an entry veto
- **Summary:** Thin books amplify cascades; skip or shrink entries when depth is in the bottom of its own range.
- **Sources:** Kaiko (same page as item 11): order book depth at 10 bps peaked at $38M in September 2025 and fell 65% to $14M; Kaiko says a return toward $25M would indicate market-maker confidence returning. Kaiko digital-asset snapshot (https://www.kaiko.com/resources/digital-asset-snapshot-2026-rally-etf-inflows-positioning-shifts; excerpt: BTC depth at 100 bps $631.1M, +9.3% vs 7-day average; date not captured). Binance Square/biggo reprints of Kaiko stablecoin and depth data (excerpt: 1% depth -15% in dollars, +9% in BTC terms).
- **Evidence class:** measured (vendor statistics on depth) with no return test. Hype flags: crash narrative.
- **Falsifiable rule:** every minute snapshot Coinbase BTC-USD level-2 depth within 10 bps of mid; if depth is below its trailing 30-day 10th percentile, veto new entries from any other strategy. Falsified if realized slippage vs mid on a 1 BTC-equivalent marketable test order is not higher in vetoed periods (measured by simulated walk of the book).
- **Free data:** Coinbase Exchange public order-book endpoint (live only, no history); Kaiko history is paid. Forward collection of snapshots needs 4-8 weeks (duration is a proposal, not measured).
- **Test:** it is a cost/risk filter: compare drawdown and slippage in vetoed vs unvetoed periods; no return t-stat needed; integrate as a veto flag into batch 02/03 filters.
- **Risks:** short collection history; thinness correlates with weekends (batch 01).
- **Hype/pump flags:** none.

### 18. Polymarket short-horizon crypto odds as a lead indicator
- **Summary:** Polymarket lists 5-minute to monthly BTC up/down and price-target markets; the question is whether its implied probabilities move before spot.
- **Sources:** Polymarket crypto hub (https://polymarket.com/crypto, 5M page https://polymarket.com/crypto/5M; undated live pages; excerpts list 5-min, 15-min, hourly, 4-hour, daily, weekly, monthly markets). DepthFeed (https://depthfeed.com/markets/btc; excerpt: Polymarket vs Kalshi side-by-side). No study of whether odds lead spot was found in this sweep.
- **Evidence class:** none (no measurement found). Hype flags: how-to-read-odds YouTube guides.
- **Falsifiable rule:** hourly change in the implied probability of the BTC daily up/down market; if it rises by more than 10 points in one hour while spot is flat (|1h return| < 0.2%), go long spot for 1 hour. Falsified if the 1-hour forward return is not above baseline at p<0.05. (Thresholds are placeholders.)
- **Free data:** Polymarket public market data (API endpoints and history not verified this run). US access to trading is not the user's route: data read only, no trading or accounts.
- **Test:** likely contemporaneous (prediction market references spot); a lead-lag cross-correlation at 1-minute resolution is the first test; then cost test with 0.04% RT.
- **Risks:** thin markets, price reflects spot with a lag, not a lead.
- **Hype/pump flags:** moderate (prediction-market marketing).

### 19. Fear & Greed extremes as a spread/cost-model flag
- **Summary:** One paper finds bid-ask spreads are wider in both extreme fear and extreme greed than in neutral periods, so costs differ by regime.
- **Sources:** "Sentiment Regimes and Adverse Selection in Cryptocurrency Markets", arXiv 2602.07018v2 (https://arxiv.org/html/2602.07018v2; sample Feb 2018-Jan 2026; excerpt of abstract and results).
- **Evidence class:** measured. Printed: N=2,896; within-volatility-quintile premium significant (p<0.001, within-quintile stratified Cohen's d=0.21; pooled d=0.40); placebo tests p<0.0001; Granger F=211; authors say it is "not conclusively separable" from the index's embedded volatility component; 85% concordance between F&G and DVOL extremes. Spread venue and pairs: not captured. Hype flags: none.
- **Falsifiable rule:** cost-model feature, not an entry rule: in any backtest, apply a spread multiplier on days with F&G <= 24 or >= 76. Falsified if forward-collected Coinbase BTC-USD top-of-book spreads on those days are not wider than on neutral days.
- **Free data:** alternative.me F&G (item 4) plus forward-collected Coinbase top-of-book (live endpoint, no history).
- **Test:** measure spread by regime over 8+ weeks of snapshots (duration proposal), then feed the multiplier into the Backtester's cost model (fees.md notes spreads of 0.58-2.96 bps on one Binance.US snapshot for BTC/ETH/SOL).
- **Risks:** short collection window; volatility confound.
- **Hype/pump flags:** none.

---

## Free datasets catalog
Only facts printed on pages read this run; "not verified" means the page was not read or did not state it. Pages marked (excerpt) were seen as search snippets only.

| Source | What | Endpoint / access | History | Rate limit | License / notes |
|---|---|---|---|---|---|
| Coinbase Exchange (public market data) | candles, trades, order book for BTC-USD, ETH-USD, SOL-USD | https://docs.cdp.coinbase.com/exchange/docs/rate-limits says market-data APIs are public | not measured | numeric limit not captured on the page read | docs page read; terms not captured |
| Kraken REST OHLC | OHLC candles | `https://api.kraken.com/0/public/OHLC?interval=1` (doc read) | only the 720 most recent entries, older data cannot be retrieved | not captured | forward-capture needed for long history |
| Binance public data | spot and futures klines, aggTrades as zip files | https://data.binance.vision, repo https://github.com/binance/binance-public-data (read) | all symbols; daily files appear the next day, monthly on the first Monday; spot timestamps in microseconds from 2025-01-01 | file downloads, limit not stated | each zip has a .CHECKSUM file; license text not captured. Binance.com API itself may be restricted for US IPs (not verified) |
| alternative.me Fear & Greed | daily index | `https://api.alternative.me/fng/?limit=0&format=csv` (page read) | from Feb 2018 per arXiv 2602.07018 | not stated | attribution required next to displayed data; commercial use allowed with attribution; may not impersonate the service |
| DefiLlama free API | TVL, fees, dexs, stablecoins, prices | free hosts `api.llama.fi`, `coins.llama.fi`, `stablecoins.llama.fi` (docs read: https://api-docs.defillama.com/) | not measured | free hosts return 429 at the free limit, number not stated | no key for free tier; `/pools` yield endpoints deprecated; keyed plan is $300/month |
| DexScreener API | pairs, token profiles, boosts, search | https://docs.dexscreener.com/api/reference (excerpt) | live and recent only, not measured | 60 requests/min for profiles and boosts, 300/min for pairs, tokens, search (excerpt; one third-party page repeats this) | no key stated; terms not captured |
| CoinGecko Demo | prices, OHLC | https://www.coingecko.com/en/api (excerpt) | 1 year of daily/hourly per third-party comparison (spark.money, excerpt); not confirmed on CoinGecko page | 100 calls/min and 10,000 calls/month (CoinGecko page); an older dev.to post says 30/min: sources conflict | attribution required on Demo; paid plans $35-$999/month |
| Messari free tier | assets and metrics | per spark.money table (excerpt) | limited | 200/min, uncapped monthly, API key required | third-party summary only; not verified on Messari |
| mempool.space | BTC hashrate, difficulty, blocks | https://mempool.space/docs/api/rest (read) | not measured | HTTP 429 on exceeding limits, numeric limit not stated; repeated abuse can be banned | public API; enterprise sponsorship for higher limits |
| Farside Investors | daily US spot BTC ETF flows by fund ($M) | https://farside.co.uk/btc/ (read) | page showed Nov 16, 2026 onward in the portion read; full history not measured | HTML page, no API found | license not captured; also used in batch 01 |
| CoinGlass | funding, OI, liquidations, Hyperliquid whale view | web pages free to view; API https://docs.coinglass.com/ | API history windows by plan | Hobbyist $29/month, 30 req/min; no free API tier found | free historical liquidation data not found |
| Birdeye | Solana token data | https://data.birdeye.so/docs (excerpt) | not measured | per-plan limits page exists, numbers not captured | x-api-key header mandatory; free-tier terms not captured; no sign-up made |
| Jupiter Price API v3 | Solana prices | https://developers.jup.ag/docs/price (excerpt) | live | not captured | example code sends an x-api-key header; free-key terms not captured |
| Deribit public API | options chains, DVOL index | https://docs.deribit.com/ (excerpt only) | not verified | not verified | no free history of skew found; needs forward collection |
| Hyperliquid info API | candles, funding history, recent trades, order book | listed as capabilities by Firecrawl's provider list (hyperliquid-xyz); docs not read | candles intervals 1m to 1M per provider text | not verified | funding history paged by start_time |
| Polymarket | crypto up/down and price-target odds | public web pages https://polymarket.com/crypto (excerpt) | not verified | not verified | data read only; no trading or account |
| Google Trends | search interest | https://trends.google.com (page returned no information to Firecrawl) | weekly for 5-year windows per the explore URL parameter (not confirmed) | not verified (unofficial libraries) | relative index, re-sampled per pull |
| SEC EDGAR | 8-K filings (Strategy purchases) | https://www.sec.gov (not read) | full | not verified | free public |
| Dune public dashboards | pump.fun and launchpad stats | https://dune.com/franciscomoney/pumpfun2024data, https://dune.com/queries/5348896 (excerpt) | not measured | API needs a key (not verified) | viewing is free; do not sign up |
| Tokenomist (Token Unlocks) / DefiLlama unlocks | vesting schedules | https://tokenomist.ai/, https://defillama.com/unlocks/arkham (excerpt) | not measured | not verified | covered in batch 01 |
| Santiment / Glassnode / CryptoQuant | sentiment and on-chain metrics | web insights readable; Studio and charts need sign-in | free-tier history not verified | not verified | no sign-ups made; research posts are free |

## Proposed recurring sweep
Credit costs used below are those printed in this run's results: each `firecrawl_search` showed `creditsUsed: 2`, each `firecrawl_scrape` showed `creditsUsed: 1`. Budgets are estimates, not measurements. This sweep used 34 searches (68 credits) and 12 successful scrapes (12 credits), about 80 credits in total; about 24 of those were spent after the rate-limit restart, the rest before it. Two scrape attempts failed before sending (missing argument) and one Reddit scrape was refused as unsupported; none of those showed a charge.

**Daily (about 0 Firecrawl credits; direct REST by the Backtester/ops, plus optional 3 scrapes = 3 credits)**
- alternative.me Fear & Greed (item 4, 19), DefiLlama total stablecoin supply (item 1), Coinbase 1-hour BTC/ETH/SOL candles and Binance klines for premium (item 2), mempool.space hashrate (item 12), Farside ETF flow page (optional scrape).
- Look for: new daily values only; log into a dated CSV. No narrative reading.

**Weekly (about 29-35 credits: ~12 searches x 2 + ~5 scrapes)**
- Glassnode "The Week On-chain" (latest issue, 1-2 scrapes): STH cost basis, supply near price (item 14).
- Santiment weekly summary (1 search + 1 scrape) and CryptoQuant insights (1 search + 1 scrape): sentiment extremes, premium streaks (items 2, 15).
- Kaiko resources (1 search + 1 scrape): depth and liquidity stats (item 17).
- arXiv q-fin.TR / q-fin.ST and SSRN crypto (2 searches): new measured studies on costs and anomalies (items 3, 6, 8).
- News: CoinDesk, The Block, Decrypt, Cointelegraph (2 searches): only data-citing stories.
- Reddit r/algotrading, r/solana, r/CryptoCurrency, r/wallstreetbets via search excerpts (3 searches; scrape of reddit.com is unsupported by Firecrawl, see blocked list).
- Dune pump.fun dashboards and DefiLlama Solana volume (1-2 searches): launchpad regime (items 13).
- Hyperliquid whale headlines (1 search): item 16.

**Monthly (about 12 credits)**
- Binance Research "Monthly Market Insights" (about the 10th; Nov 2026 edition dated 2026-11-10 was found), Coinbase Institutional monthly outlook, Kraken Intelligence research hub, Nansen chain/quarter reports, Philadelphia Fed and SSRN crypto working papers.
- Look for: new datasets, new measured studies, event calendars (Fed, CPI, unlocks).

**Quarterly:** Kaiko exchange ranking (Q4 2026 ranking found: https://www.kaiko.com/news/q4-2026-kaiko-exchange-ranking-released) for venue-quality changes.

## Sources noted but not mined into an entry
- Philadelphia Fed WP 26-42, "How Do Large, Sophisticated Cryptocurrency Trades Impact Broader DeFi Market Dynamics?" (https://www.philadelphiafed.org/-/media/frbp/assets/working-papers/2026/wp26-42.pdf; excerpt only). Candidate for batch 02 follow-up (large-trade footprints); not read.
- Binance Research Monthly Market Insight, Nov 2026 (https://www.binance.com/en/research/projects/monthly-market-insights-2026-11, dated 2026-11-10; excerpt): macro narrative (total market cap down 9.1% to $2.70T, September CPI 3.7%, Fed hike odds quoted at 80-85% for December). Macro days are batch 01; no new rule.
- Coinbase Institutional 2026 outlook, Kraken research hub and blog, TRM 2026 crime report: narrative or compliance content, no testable rule extracted.
- r/algotrading post "I generated hundreds of crypto trading strategies and open-sourced 416..." (https://www.reddit.com/r/algotrading/comments/1wvj596/...): search excerpt says 25 strategies were profitable out-of-sample and still rejected after walk-forward and injected slippage. Anecdotal but supports the gate design; full post and repo link not read (Reddit scrape unsupported).

## Needs Backup Researcher (blocked or not completed)
- Reddit threads (Firecrawl `unsupported_site` 403): https://www.reddit.com/r/algotrading/comments/1wvj596/i_generated_hundreds_of_crypto_trading_strategies/ (find the open-source repo and its method), https://www.reddit.com/r/algotrading/comments/1y038ek/i_think_i_made_it_ama/, https://www.reddit.com/r/CryptoMarkets/comments/1tm2sxs/btc_dominance_is_58_and_altseason_is_still_the/, https://www.reddit.com/r/CryptoCurrency/comments/1bb963s/dca_strategy_using_the_fear_greed_index/, https://www.reddit.com/r/wallstreetbets/ crypto threads (search excerpts only).
- Glassnode Studio dashboard and STH cost-basis data (login): https://studio.glassnode.com/dashboards/2af30e77-f004-4575-5c7e-525c533ce435?a=BTC; confirm a free source for STH cost basis (item 14).
- CryptoQuant chart page (sign-in wall): https://cryptoquant.com/asset/btc/chart/market-data/coinbase-premium-index.
- Santiment free-tier limits and history: https://app.santiment.net (item 15).
- Google Trends retrieval route: https://trends.google.com/trends/explore?date=today%205-y&q=bitcoin returned no data to Firecrawl (item 5).
- DexScreener pair pages returned "Loading pair..." (JS-rendered): e.g. https://dexscreener.com/solana/9rtcnnpzrwh5vjclxc1lvfuvkueqxnd21r2xnxvwpump; the API is the route (item 13).
- Birdeye and Jupiter free-key terms and limits: https://data.birdeye.so/docs/guides/api-access/rate-limiting, https://developers.jup.ag/docs/price (excerpts only).
- Deribit public endpoint list and history, Hyperliquid info docs, Polymarket API docs, SEC EDGAR fair-access policy, Coinbase Exchange numeric rate limits (https://docs.cdp.coinbase.com/exchange/docs/rate-limits showed no numbers in the text read).
- Not attempted this run for lack of budget: Messari and Velo and Laevitas free tiers (Velo and Laevitas returned no results in search), Arkham research posts (https://arkm.com/research found, not read), Coinbase Institutional weekly/monthly full text, Kaiko full reports beyond excerpts, The Block / CoinDesk / Decrypt / Cointelegraph individual data stories (home pages only), Binance Research full PDF (https://public.bnbstatic.com/static/files/research/monthly-market-insights-2026-11.pdf).
- Data anomalies to check: Gate blog dated 2026-12-04 (after today's date); Dune "graduation rate" figures differ across Binance Square posts (0.26% vs 1.08%).

## Ranked list: why this order
Ranking = evidence quality x testability with free data x plausibility after costs, judged qualitatively (no scores computed). Items 1-5 can be tested end to end on free daily data today; items 6-7 need minute data or hand-built event lists; items 8, 16, 17, 19 need forward collection; items 14, 15 are blocked on data access; items 10, 12, 13, 18 are low-evidence or low-n and listed so the Backtester can reject them quickly.
