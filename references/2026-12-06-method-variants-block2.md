# Method variants, block 2 (golden ratio / D. Winter phi and Fibonacci levels, M-0019 to M-0039 and M-0120): how sources describe running the same strategies

Written 2026-12-06 (box clock America/Denver, MST), Crypto Researcher, job from the Owner via Lead Brain (CFO). Research only. No trades, no funds moved, nothing posted, no accounts created, nothing signed in to. The catalog, preregs, results and frozen files were not touched.

Purpose: for each catalog method with status "tested" in this block, list the other ways sources and free web resources describe running the same strategy (entries, exits, timings, parameters, filters, position sizing), written precisely enough for the Backtester to code, so the Backtester can test which versions would have worked over the past ten years.

How to read the evidence labels (as in block 1):
- **MEASURED** = measured backtest or measurement with stated data (an author-run test on the data the page names; we did not re-run it).
- **CLAIM** = claim only (a statement or a description of a rule with no result shown, or a vendor statement with no data).
- **SIM/SCREENSHOT** = simulated or screenshot profits (named as such; none is used as evidence of an edge).
- "not stated" / "not measured" = the source (or we) did not give it.
- "(excerpt)" next to a source number = I read only the search-result excerpt of that page, not the whole page. Every other numbered source below was read in full (page text or PDF) on 2026-12-06 unless marked "team backup copy".
- **Hype flag** = the publisher sells something tied to the idea (course, signal service, bot platform, token launch, indicator subscription). Flags are plain facts, not verdicts. No pump-and-dump signs (no token promotion tied to a coin price, no "guaranteed" returns) were seen, but #19 is a token-launch platform and #33 prints hard-coded "backtest" numbers in a code block (see publisher notes).
- Many sources use Binance, OKX, Bybit or Bitstamp prices. The team's own data is Coinbase/Kraken (`raw/history10y/`, DATA-INDEX), so published numbers are background, not results for the team's venue.

Scope of this block: the 16 catalog methods with status "tested" from M-0019 to M-0039 plus M-0120 (which sits in the same category): M-0019, M-0020, M-0021, M-0022, M-0023, M-0024, M-0025, M-0026, M-0030, M-0031 (Golden ratio / D. Winter phi), M-0120 (phi-Winter pilot), M-0035, M-0036, M-0037, M-0038, M-0039 (Fibonacci levels and round numbers). Skipped because their status is not "tested": M-0027, M-0028, M-0029 (queued), M-0032, M-0033, M-0034 (descriptive only). Natural boundary: next category after M-0039 in catalog order is the next tested method in the catalog (see the last line).

Definitions of what the team already ran come from the team files listed after the source table (read only). Where a published variant is the same rule the team already ran, the row says "same as team" instead of repeating it.

Common finding for this block, stated once: most published pages in this block test the *level or ratio itself* against a control (random or shifted levels). They mostly find no difference. The rows below keep both the rule and that result.

---

## Sources (numbered)

Dates are the publication or "updated" date the page itself showed (page metadata where the visible page had none; marked). "Accessed" is the day I read it.

| # | URL | Title | Publisher / author | Publication date | Accessed |
|---|---|---|---|---|---|
| 1 | https://intel.hedonist.trading/research/golden-pocket-0-618-0-65-fib-retracement/ | Golden pocket (0.618-0.65 fib retracement): does it actually have an edge? | Hedonist Research (N-115, "Hyped & Course-Sold" series) | 2026-07-01 | 2026-12-06 |
| 2 | https://intel.hedonist.trading/tools/reality-check/s/golden-pocket-0-618-fib/ (excerpt) | Golden pocket (0.618 fib) on 100 Binance perps: honest backtest | Hedonist (Reality Check tool) | updated 2026-11-29 | 2026-12-06 |
| 3 | https://godric.io/fibonacci-bitcoin-backtest | Do Fibonacci retracements work on bitcoin? | Godric | data through 2026-10-31 | 2026-12-06 |
| 4 | https://bystock.fun/guide/fibonacci-retracement-strategy-backtest | Fibonacci Retracement Strategy: A 6-Year Backtest on 40 Crypto Perps | ByStock | updated 2026-11-30 | 2026-12-06 |
| 5 | https://secuora.net/strategy/golden-pocket | Golden Pocket Strategy: Rules, Setup & Backtest Plan (2026) | Secuora | 2026-06-12 (page metadata) | 2026-12-06 |
| 6 | https://checkedthemath.com/posts/does-fibonacci-retracement-work | Does Fibonacci Retracement Actually Work? Checked the Math | Checked the Math | 2026-09-26 (page metadata) | 2026-12-06 |
| 7 | https://ampeld.com/learn/do-fibonacci-retracements-work | Do Fibonacci Retracements Work? We Tested 22,400 Pullbacks | Ampeld | 2026-10-04 (page metadata) | 2026-12-06 |
| 8 | https://stoic.ai/blog/complete-fibonacci-trading-strategy-guide-for-cryptocurrency/ | Fibonacci Retracement in Crypto: Strategy and Real BTC Examples | Stoic (Cindicator) | 2025-11-13, updated 2026-11-10 | 2026-12-06 |
| 9 | https://orderblock.net/blog/fibonacci-retracement-evidence-crypto | Do Fibonacci Retracements Work? (summarises academic papers) | OrderBlock.net | 2026-11-26 (page metadata) | 2026-12-06 |
| 10 | https://kruegeralgorithms.com/en/research/fibonacci-zones-vs-random-walk | Fibonacci extension zones tested against a random walk | Krueger Algorithms | 2026-07-06 (page metadata) | 2026-12-06 |
| 11 | https://backtestd.com/fr/smc-golden-zone-fibonacci-tested/ | La golden zone SMC (Fibonacci): 432 versions testees (French) | Backtestd / Thomas Jamais | 2026-10-27 | 2026-12-06 |
| 12 | https://terminalgremlin.com/lab/fib/ | Fibonacci confluence: does it time trades better than chance? | TerminalGremlin | last checked 2026-10-14 | 2026-12-06 |
| 13 | https://terminalgremlin.com/lab/elliott/ | Elliott waves: do the zones and the wave trades hold up? | TerminalGremlin | last checked 2026-10-15 | 2026-12-06 |
| 14 | https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto | Does Elliott Wave Theory Work in Crypto? Testing Its Rules | Phemex Academy | updated 2026-11-16 | 2026-12-06 |
| 15 | https://github.com/baptiste-dehay/fractal-financial-markets-elliott-wave-validation | Fractality, Multifractality and Harmonic Ratios in Financial Markets: A Falsifiable Test of Elliott Wave Theory Claims | baptiste-dehay (GitHub) | final state frozen 2026-07-05 | 2026-12-06 |
| 16 | https://codexnumerica.com/golden-ratio-fibonacci-tested.html | The Golden Ratio and Fibonacci: Claims Tested | Codex Numerica | not stated | 2026-12-06 |
| 17 | https://totrieu.com/en/bitcoin-psychological-levels | Psychological levels in Bitcoin | To Trieu (totrieu.com) | 2026-11-09 | 2026-12-06 |
| 18 | https://coinskeptic.com/test/do-round-numbers-act-as-support-in-crypto | Do round numbers act as support in crypto? | CoinSkeptic | 2026-10-27 (modified 2026-11-28) | 2026-12-06 |
| 19 | https://medium.com/@fairhatch/does-bitcoin-respect-round-numbers-4-331-tests-of-1-000-price-levels-since-2020-measured-9ad381f10477 | Does Bitcoin Respect Round Numbers? 4,331 Tests of $1,000 Price Levels Since 2020, Measured | FairHatch (Medium) | 2026-11-27 | 2026-12-06 |
| 20 | https://godric.io/support-resistance-bitcoin-backtest | Does support and resistance work on bitcoin? | Godric | data through 2026-10-31 | 2026-12-06 |
| 21 | https://www.tradingview.com/chart/BTCUSDT/HEpaZian-Trading-Essentials-Round-Numbers-Magic-Levels-or-Myth/ | Trading Essentials: Round Numbers - Magic Levels or Myth? | BigBeluga (TradingView) | "Oct 29" (year not shown; data Nov 2024 to Oct 2026) | 2026-12-06 |
| 22 | https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf | Currency Orders and Exchange-Rate Dynamics: Explaining the Success of Technical Analysis (Staff Report 125) | C. L. Osler, Federal Reserve Bank of New York | 2001-03 | 2026-12-06 |
| 23 | https://onlinelibrary.wiley.com/doi/10.1111/1540-6261.00588 (excerpt, abstract only) | Currency Orders and Exchange Rate Dynamics: An Explanation for the Predictive Success of Technical Analysis | C. Osler, Journal of Finance 58(5) | 2003 | 2026-12-06 |
| 24 | https://ideas.repec.org/a/eee/riibaf/v90y2026ics0275531926002217.html (abstract only) | Strong clustering and weak barriers at round numbers in Bitcoin markets | Insu Choi, Research in International Business and Finance 90 | 2026 | 2026-12-06 |
| 25 | https://ideas.repec.org/a/eee/ecolet/v159y2017icp145-148.html (abstract only) | Price clustering in Bitcoin | Andrew Urquhart, Economics Letters 159 | 2017 | 2026-12-06 |
| 26 | https://aisel.aisnet.org/icis2019/blockchain_fintech/blockchain_fintech/12 (excerpt, abstract only) | Existence and Time Trend of the Psychological Barrier in Bitcoin Markets: Evidence from US, Europe, Hong Kong | ICIS 2019 proceedings | 2019-01-01 | 2026-12-06 |
| 27 | https://intel.hedonist.trading/research/ehlers-dominant-cycle-fourier-timing/ | Does Ehlers dominant-cycle (Fourier) timing work? | Hedonist Research (N-036) | 2025-06-01 | 2026-12-06 |
| 28 | https://nextrady.com/newforecast | BTC Forecast Comparison: FFT vs Smart Money | NEXUS Trading | not stated | 2026-12-06 |
| 29 | https://nextrady.com/btc | BTC FFT v2: Multi-Window Ensemble Forecast | NEXUS Trading | not stated | 2026-12-06 |
| 30 | https://www.tradingview.com/script/38Uds6oO-Fourier-Extrapolation-Forecast-DFT/ | Fourier Extrapolation Forecast (DFT) | ds3783 (TradingView) | "Aug 9" (year not shown) | 2026-12-06 |
| 31 | https://ideas.repec.org/a/eee/finlet/v110y2026ics1544612326011669.html (abstract only) | On Bitcoin cycles | A. Blanc Blocquel, R. Oviedo, Finance Research Letters 110 | 2026 | 2026-12-06 |
| 32 | https://quantpedia.com/how-to-design-a-simple-multi-timeframe-trend-strategy-on-bitcoin/ | How to Design a Simple Multi-Timeframe Trend Strategy on Bitcoin | QuantPedia | not stated (data Dec 2018 to Nov 2025) | 2026-12-06 |
| 33 | https://mrchief.ai/cases/btc-multi-timeframe-aligned | Multi-Timeframe Analysis on BTC: Daily, Weekly, Monthly All Aligned | Mr.Chief | 2026-02-26 (page metadata) | 2026-12-06 |
| 34 | https://stratmill.com/research/en/hypotheses/26c406b6-f20d-4df0-8043-9f76894951ad (search excerpt only; site later returned HTTP 500) | Diversified Dual-Timeframe-Confirmed Net-Directional Momentum Basket Across Majors | Stratmill | not stated | 2026-12-06 |
| 35 | https://www.fractalwave.works/how-it-works (team backup copy `raw/research/d-winter/2026-12-04-fractalwave-how-it-works.md`, scraped 2026-12-04, not re-fetched) | Here's How It Works | FractalWave (subscription signal service) | not stated | read locally 2026-12-06 |
| 36 | https://fractalwave.works/results-2019/ (team backup copy `raw/research/d-winter/2026-12-04-fractalwave-results-2019.md`, scraped 2026-12-04) | 2019 Results | FractalWave | results to 2019-12-13 | read locally 2026-12-06 |
| 37 | https://goldenmean.info/stockmkt/ and https://goldenmean.info/stockmkt/fractalpathMOU.html (team backup copies in `raw/research/d-winter/`) | Golden Path from CHAOS / Fractal Path MOU | D. Winter (goldenmean.info) | not stated (essay "SPRING 96", software section after 2008) | read locally 2026-12-06 |
| 38 | https://www.newyorkfed.org/research/epr/00v06n2/0007osle.html (excerpt, abstract only) | Support for Resistance: Technical Analysis and Intraday Exchange Rates | C. Osler, FRBNY Economic Policy Review 6(2) | 2000 | 2026-12-06 |

Not read (site error, Firecrawl tried): https://www.pumppill.org/learn/does-the-golden-zone-work-on-memecoins (Cloudflare 522 on WebFetch, curl and Firecrawl) and https://stratmill.com/research/en/strategies/96e4427c-3c21-43a3-96d0-ebf71a880125 (HTTP 500 on WebFetch, curl and Firecrawl). Neither is cited below. See the Firecrawl log.

Team files used for definitions (read only, not external sources): T1 `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` and `variants/VARIANT-W-winter-phi.md`, `VARIANT-F-fib-618.md` (M-0019 to M-0021, M-0035 to M-0037); T2 `backtests/2026-12-04-phi-designs/PREREG.md` (M-0022 to M-0025); T3 `backtests/2026-12-04-winter-cycle/PREREG.md` (M-0026); T4 `raw/research/2026-12-03-phi-crypto-test.md` (M-0030); T5 `raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md` (M-0031); T6 `raw/research/backup-phi-winter-pilot/PREREG.md` (M-0120); T7 `backtests/2026-12-03-fib-kraken-alt-swings/` (M-0038); T8 `backtests/2026-12-03-round-number-levels/AMENDMENT-2026-12-03-v1` and `-v2` and `backtests/paper-fleet/preregistration/round_number_osler.md` (M-0039); T9 `raw/research/d-winter/` backups; T10 `raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md`.

Publisher notes (hype flags, plain facts): #1 and #2 are from a lab that sells strategies and a "Reality Check" tool (#1 is in its "Hyped & Course-Sold" debunk series); #3 and #20 are a strategy-ranking site; #4 is a perps-trading content site (ByStock) that also describes an add-on "liquidation condition"; #5 is a strategy-backtesting platform that published rules only; #7 and #12/#13 are independent test sites; #8 is a crypto-signal company blog (Cindicator/Stoic); #11 sells a free newsletter and trading guides; #14 is an exchange academy page (Phemex; sign-up banner); #17 carries a partner-broker link; #19 is a token-launch platform (FairHatch, pre-mainnet) and says an AI model ran the calculations; #21 is a paid-indicator author; #28 and #29 are a bot/forecast dashboard with no live track record (#29 says so); #33 is an AI-agent marketplace page whose "backtest" is a hard-coded results dictionary in a code block, so it is treated as SIM/CLAIM, not evidence; #35 and #36 are a paid signal subscription ("first 30 days free"); #37 is D. Winter's own essay (team review, `2026-12-03-phi-d-winter-golden-ratio-markets.md`, rates the market claim as hype: no stated rule, no sample, no out-of-sample test).

---

## Golden ratio / D. Winter phi

Variant ID pools in this category (defined once here, other methods point to them): **SP-*** (spectrum / FFT / cycle-forecast rules, used by M-0019, M-0020, M-0021, M-0026, M-0031, M-0120) and **PH-*** (swing detection, ratio and time rules, nested timeframes, used by M-0022 to M-0025 and again in the Fibonacci section). Fibonacci level rules are **FR-***, round-number rules are **RN-***.

Team defaults the variants are measured against (from T1, T2, T3; read only): bars are 4h (00/04/08/12/16/20 UTC from 1h), 1d (UTC day) and 1w (Monday 00:00 UTC); closed bars only; market fill at the open of the first 1h bar after the signal; long-only; stop 2 ATR14, target 3 ATR14, time stop 30 / 20 / 8 native bars (4h / 1d / 1w); 0.5% equity risk; global cap 5 positions; costs Kraken-primary at least 1.60% round trip (T1). The team's phi flag: last W closes (128 for 4h and 1d, 64 for 1w), log returns, Hann window, rfft, peaks at or above the 75th percentile of power, two strongest peaks, ratio of bin indices within 3% of 1.618, then direction from a sine extrapolation of the strongest bin over H bars (12 / 10 / 4).

### Spectrum pool SP-* (how published sources run FFT / cycle-forecast rules)

Evidence for the whole pool, stated once: no source gives a measured, costs-included result for a phi-ratio filter on crypto. The only measured items are #27 (dominant period unstable, Sharpe 0.1, 1h bars, 30 symbols, costs applied, data window not stated) and #28 (direction accuracy 49.2% at 24 hours for a 90-day, top-10-harmonic FFT forecast; sample size not stated; vendor dashboard). Vendor "results" for the Winter-style method (#36) are hypothetical, on US stocks, and exclude commissions.

| ID | Rule (precise, codable) | Sources | Evidence |
|---|---|---|---|
| SP-WIN-200D | Window = last 200 daily closes (instead of 128). Team backup pilot used 200 days, band of periods 10 to 100 days (bins k = 2 to 20), mirroring the 200-day window in the FractalWave-style description. | T6, T9 backups | CLAIM (definition; the pilot's own result was "no edge found", underpowered, per catalog M-0120). |
| SP-WIN-90D | Window = last 90 daily closes; project 14 days; use the top 10 harmonics plus a linear trend. | #28 | CLAIM; the page's own backtest: direction accuracy at 24h 49.2% ("random"); n not stated. |
| SP-WIN-MULTI | Four windows in parallel: 30, 60, 90, 180 days. 30-day and 60-day windows use 1h klines (720 and 1,440 bars); 90-day and 180-day use 4h klines (540 and 1,080 bars). Final forecast = average target price plus majority direction vote (so "3 of 4 windows up" is stronger than "2 of 4"). | #29 | CLAIM (page says no live track record yet). |
| SP-WIN-MONTHS | Winter's own wording: spectrum of "varying window width of both price and volume". Calendar-month windows 3, 6, 9, 12 months. On weekly bars that is about 13, 26, 39, 52 weekly closes (my conversion). The team already coded 91/183/274/365 daily closes in M-0026. | #37 (MOU text), T3 | CLAIM (no result). |
| SP-INPUT-PRICE | Input series = log price, linear trend removed, Hann taper, rfft (instead of log returns). Team backup pilot (T6). | T6 | CLAIM (definition). |
| SP-INPUT-RAW | Input = last N raw closes; remove a least-squares linear trend; no taper; keep only low-frequency harmonics; add the trend back; optional shift so the forecast line starts at the last close. | #30 | CLAIM (indicator description; not a result). |
| SP-INPUT-VOL | Same spectrum on ln(1 + volume); require a strong cycle in volume within one bin of the price cycle. Team M-0026 variant 3 already does this; source of the idea is Winter's "price and volume". | #37, T3 | CLAIM. |
| SP-PEAK-NONADJ | Peak rule: the two largest local maxima of band power that are not adjacent bins; refine each peak frequency by parabolic interpolation on log power; ratio of the two interpolated periods within +/-3% of 1.618. Reason recorded by the team: without this, the top two bins are usually adjacent (Hann leakage) and give integer ratios such as 3/2, 2/1, 4/3, 5/2 (3/2 was most common on BTC), so the plain phi test never fired. | T6 | CLAIM (definition). |
| SP-PEAK-TOP3SHARE | Coherence flag = power in the top 3 bins divided by total band power (periods 10 to 100 days); flag when it is at or above q, where q = the 80th percentile of that share over the train period of that coin (no return information used). Direction: sum of the top 3 harmonics (amplitude and phase from the un-tapered detrended FFT) extrapolated; H = round(P/2) days with P = the top bin's period, clipped to 5 to 50 days. | T6 | CLAIM (definition). |
| SP-PEAK-TOL | Ratio tolerance other than 3%: +/-5% is the tolerance used for swing-amplitude ratios near 0.618, 1.618, 2.618 in #15; the team's Dec 3 time-ratio test used +/-7.5%. Grid {2%, 3%, 5%, 7.5%} is a codable sweep, not a published result for spectra. | #15, T4 | CLAIM. |
| SP-DIR-TOP3 | Direction from the sum of the top 3 harmonics extrapolated (see SP-PEAK-TOP3SHARE). | T6 | CLAIM. |
| SP-DIR-DFT8 | Direction from a truncated inverse DFT: DFT length 128, forecast 14 bars, 8 low-frequency harmonics kept (fewer = smoother). | #30 | CLAIM (author says results are sensitive to length and harmonics count; no result shown). |
| SP-DIR-TOP10 | Top 10 harmonics plus linear trend from a 90-day window, 14-day projection (fixed harmonics count). | #28 | MEASURED by the vendor only as direction accuracy 49.2% at 24h; n not stated. |
| SP-DIR-ADAPT | Number of harmonics adapts to volatility: 5 to 7 in low volatility, 15 to 22 in high volatility; each window also scales harmonics to its data length. The volatility cut-offs are not stated. | #29 | CLAIM. |
| SP-GATE-RSIMA | Confirmation gate after the FFT forecast: lower confidence when RSI(14) > 75 or < 25, or when the forecast contradicts the 50-bar moving-average position. | #29 | CLAIM. |
| SP-GATE-EHLERS | Rolling DFT or Hilbert dominant cycle: take the period with maximum spectral power, enter on inferred cycle phase (troughs long, peaks exit), 1h bars, 30 symbols, costs applied. | #27 | MEASURED (vendor-run, window and n not stated): dominant period "changes every about 30 bars"; phase-timed entry Sharpe 0.1; verdict "KILLED". |
| SP-GATE-HALVING | Halving-cycle harmonic: Fourier regression with 48-month and 24-month components on monthly returns, with the coefficients allowed to change after May 2023. Published conclusion: after controlling for S&P 500 returns the four-year component loses significance. Far too coarse for hourly or daily trades; usable only as a regime filter idea. | #31 | MEASURED (abstract only; data span not read). |
| SP-EXIT-HALF | Exit after half the dominant cycle length plus a 5% stop (team M-0026 WC-*-HALF). FractalWave's description: signals give entry date, exit date and "length of cycle in trading days" (sample rows 9 and 19), a target price, average hold 17 days; their backtests assume an initial 5% stop. | #35, #36, T3 | CLAIM (vendor description). |
| SP-EXIT-FULL | Exit after one full dominant cycle plus 5% stop (team M-0026 WC-1d-200-PHI-FULL). | T3 | CLAIM (definition). |
| SP-EXIT-MINTARGET | Only take signals whose potential profit at signal time is 3% or more; entry at next day's open; hold to target, stop (5%) or expiry date. | #36 | SIM (vendor "hypothetical", see SP-VENDOR). |
| SP-EXIT-TARGETPRICE | Exit at the extrapolated wave's own target price (the signal table has a target-price column and an anticipated % move). | #35 | CLAIM. |
| SP-TF-MIXED | Different bar size per window length (1h for 30 and 60 days, 4h for 90 and 180 days). | #29 | CLAIM. |
| SP-SIDE-SHORT | Shorts allowed (FractalWave signals include shorts; its 2019 results include longs and shorts). The team's round-2 and phi-designs sets are long-only; M-0120 v1 allowed shorts. Perpetual-futures short data is shorter than ten years (see block 1 gaps). | #35, #36, T6 | CLAIM / SIM. |
| SP-VENDOR | Reference only, not a rule: FractalWave 2019 hypothetical results, US stocks, signals with 3% or more potential target, $1,000 per trade, next-day open entry, 5% stop: 315 trades, 174 winners, 141 losers (55.2%), +$4,005 on a $15,000 account (+26.7%) for 2019 to 2019-12-13; commissions and subscription cost excluded; a leverage line says 2-to-1 leverage "could" give more. | #36 | SIM/SCREENSHOT (vendor hypothetical; hype flag). |

**How the Backtester could test the SP pool.** One engine (the team's phi flag + sine direction) with a single swept axis at a time: window {64, 90, 128, 200 closes; 30/60/90/180 days}, input {log return, log price detrended, raw detrended}, peak rule {top-2 p75, non-adjacent interpolated, top-3 share >= q}, tolerance {2, 3, 5, 7.5%}, direction rule {sine, top-3, DFT-8, top-10}, exit {2/3 ATR + time stop, half cycle + 5% stop, full cycle + 5% stop}. Keep the team's placebo-ratio control (ratio drawn from [1.30, 2.00] excluding the phi band) and the matched-random-entry control for every cell; count every cell toward the multiple-testing correction (the grid above is 4 x 3 x 3 x 4 x 4 x 3 = 1,728 combinations if crossed, so cross only a few axes at a time and register the count). Data: Coinbase/Kraken closes in `raw/history10y/` (1h, 1d; weekly built from daily). Ten-year data exists for BTC (Coinbase from 2015-07) and ETH (from 2016-05) per T4; SOL from 2021-06; the 27-coin set is mostly shorter, and the team's own rule restricts eligibility to 2022 onward in round 2 (T1) and uses a ten-year window in phi-designs (T2). Volume-based variants need the same candle files (volume is in them). Winter's cepstrum "coherence" step and critical threshold are not described anywhere, so they cannot be coded (not measured).

### M-0019 Winter phi on 4-hour bars

**Current tested definition (catalog, T1):** 4h bars, FFT window 128 closes (21.3 days), forecast horizon 12 bars, flag decluster gap 12 bars, phi flag + sine direction, stop 2 ATR, target 3 ATR, time stop 30 bars. Catalog result: "This hasn't worked so far"; holdout -$420.52 on 303 trades.

**Variants found.** Pool SP-* applies. Specific to 4h bars:

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| SP-WIN-MULTI (4h form) | 540 and 1,080 4h closes are the 90-day and 180-day windows in #29; 30 and 60 days are 180 and 360 4h closes (the source builds those from 1h bars; here they would be built from 4h bars, my conversion). | #29 | CLAIM. |
| SP-WIN-200D (4h form) | 200 days = 1,200 4h closes; band of 10 to 100 days = 60 to 600 4h bars. | T6 | CLAIM. |
| SP-DIR-DFT8 (4h form) | DFT length 128, forecast 14 bars (instead of 12), 8 harmonics. | #30 | CLAIM. |
| SP-GATE-RSIMA | RSI(14) on 4h bars above 75 or below 25 blocks the flag; or a forecast against the 50-bar MA is blocked. | #29 | CLAIM. |

Distinct variants for this method: the SP pool rows listed above (about 12 of the 25 SP rows are meaningful at 4h; the rest are daily or monthly forms). No source tests phi on 4h bars for crypto.

**How the Backtester could test it.** As for the SP pool, with the horizon axis {12 (team), 14, 24 bars} and the decluster gap equal to the horizon. Data: Coinbase/Kraken 1h in `raw/history10y/`, 4h built from four 1h bars; 10-year data exists for BTC/ETH; 4h needs 1h files (Kraken OHLCVT archive covers 1h; the team notes a public-API gap after 2026-09-30 in earlier work).

### M-0020 Winter phi on daily bars

**Current tested definition (catalog, T2/T1):** daily bars, FFT window 128, horizon 10, decluster 10, same flag and exits (time stop 20 bars). Catalog: "This hasn't worked so far, and the trade count is too small to trust."

**Variants found.** Pool SP-* applies in full. Daily-specific forms: window 200 days (SP-WIN-200D) with a 10 to 100 day band; window 90 days with 14-day projection (SP-WIN-90D); windows 91, 183, 274, 365 days (SP-WIN-MONTHS; already in M-0026); peak rule SP-PEAK-NONADJ and SP-PEAK-TOP3SHARE; horizon rule H = round(P/2) days clipped to 5 to 50 (T6) instead of a fixed 10; exits SP-EXIT-HALF and SP-EXIT-FULL (5% stop); entry at next day's open (FractalWave signals are sent after the close for next-day entry, #35, which matches the team's fill rule).

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| SP-HORIZON-HALFCYCLE | Instead of fixed H, set H = round(P/2) days, P = period of the strongest bin, clipped to [5, 50] days; exit at close t+H, no overlap (next signal only after exit). | T6 | CLAIM (definition). |

Distinct variants for this method: the SP pool rows (all 25 apply to daily bars except the 4h-only forms) plus SP-HORIZON-HALFCYCLE. Trade-count note: the team's daily set has few trades; widening the tolerance (SP-PEAK-TOL) and using the non-adjacent peak rule (SP-PEAK-NONADJ) are the two published levers that raise signal counts (T6 says the plain rule fired zero times with a 200-day window).

**How the Backtester could test it.** Same as SP pool; daily is the only timeframe with ten years of Coinbase data for BTC (2015-07) and ETH (2016-05). Report signal counts before any outcome (the team already does this in count_signals.py).

### M-0021 Winter phi on weekly bars

**Current tested definition (catalog, T1):** weekly bars (Monday 00:00 UTC), window 64 closes, horizon 4, decluster 4, time stop 8 weeks. Catalog: "Small gains showed up, far too few trades, and the gates failed."

**Variants found.** No distinct variants found for weekly bars: no source runs a spectrum or phi rule on weekly crypto bars. Only conversions of daily-window ideas: SP-WIN-MONTHS on weekly bars (13, 26, 39, 52 weekly closes), SP-DIR-DFT8 with window 64 and 4-bar forecast, SP-PEAK-TOL widened to 5% or 7.5% (the only published way to get more signals from so few windows).

**How the Backtester could test it.** Weekly closes are built from daily; ten years of BTC gives about 520 weekly bars, ETH about 500, so a 64-week window leaves about 450 eligible weeks per coin. Expect fewer than 20 trades per coin; report counts first, label as underpowered.

### M-0022 Turns at phi-spaced times

**Current tested definition (catalog, T2 section 6, "PHI-TIME"):** on 4h and daily bars, ATR zigzag N = 3.0 x ATR14; for each swing high B with the preceding swing low A, D = bars from A to B; projected turn windows centred at index(B) + f x D for f in {0.618, 1.0, 1.618, 2.618}, half-width max(1 bar, 3% of f x D); long when the lowest low since B is at bar t or t-1 and close(t) > close(t-1) inside a window; first trigger per B. Catalog: "This hasn't worked so far."

**Variants found.**

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| PH-TIME-PROJ | **Fibonacci time projection.** Same windows, other anchors or multiples: f in {0.382, 0.618, 1.0, 1.618, 2.618, 4.236} or Fibonacci-number day counts from a pivot (13, 21, 34, 55, 89 bars). The team's older DCA test M-0010 uses day gaps 13/21/34/55 already. No source found gives a measured crypto result for these. | T2, T4 (time ratios test) | CLAIM (no measured source found). |
| PH-TIME-HIT | **Hit-rate test instead of a trade.** Duration ratio of consecutive hindsight legs counts as a hit if it lies within +/-7.5% of {0.618, 1.0, 1.618}; null = random multiples drawn log-uniform from [0.4, 2.6]; only legs of 3 or more bars. The team found a density-matched null changes the answer: hits are driven by ratios near 1.0, not by phi. | T4 | MEASURED by the team (BTC/ETH/SOL; see T4). |
| PH-TIME-TOL | Tolerance for time match: 3% (team T2 for windows), 10% (team for swing-time match, because durations are integers), 7.5% (team T4); +/-5% is used for amplitude ratios in #15. | T2, T4, #15 | CLAIM. |
| PH-LEG-* | Swing definition axis, see the PH-LEG table below. | see below | see below |

Evidence from outside the team: #15 (pre-registered study on SPY, GLD, USO and BTCUSD daily data: swing ratios near 0.618, 1.618 and 2.618; tolerance +/-5%; swing = threshold 1.5 x ATR(log, 14), minimum swing distance 5 daily bars; none of the four assets reached the pre-registered 300 usable swing ratios, so the finding is "inconclusive", not "no effect"). #13 (hourly BTC/ETH/SOL futures, Jan 2021 to Sep 2026): wave-duration and size zones were no better than 4,000 random zones of the same width (counted at the time and with hindsight).

Distinct variants for this method: 3 (PH-TIME-PROJ, PH-TIME-HIT, PH-TIME-TOL) plus the PH-LEG swing axis. Time-projection rules have no measured crypto results in any source found.

**How the Backtester could test it.** Grid on multiples f (the five sets above) and tolerance (3%, 5%, 7.5%, 10%) with the team's placebo (q drawn from [1.30, 2.00] excluding the phi band). Needs only OHLC; ten-year data exists for the coins the team already uses (daily from 2015 for BTC, 2016 for ETH). Hit-rate version needs no trade engine.

### M-0023 Phi spacing between swings

**Current tested definition (catalog, T2 section 7, "PHI-SWING"):** at the confirmation bar of a swing low C, with preceding pivots B (high) and A (low): size = (B - C)/(B - A); time = (index(C) - index(B))/(index(B) - index(A)); targets {0.618, 1.618}; size match within 3%, time match within 10%; ST = both match, S = size only, T = time only; long at the close of C's confirmation bar. Catalog: "This hasn't worked so far."

**Variants found.**

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| PH-SWING-TARGETS | Ratio target sets: {0.618, 1.618} (team), {0.618, 1.0, 1.618} (team T4 time ratios), {0.618, 1.618, 2.618} (#15), Fib retracement depths {0.382, 0.5, 0.618, 0.786} as the "size" targets (T4, #6, #7). | T2, T4, #15, #6, #7 | CLAIM / see evidence. |
| PH-SWING-DEPTH | Retracement depth clustering test: depth = |B to C|/|A to B| for consecutive hindsight legs; count depths within +/-0.02 of a Fibonacci level versus adjacent bands [f-0.06, f-0.02) and (f+0.02, f+0.06]; with no effect the middle band's share is 1/3 (team T4). #6 uses "at the level" = within 1 point, "next to it" = 2 to 5 points away. | T4, #6 | MEASURED (team: BTC/ETH/SOL; #6: 36,744 stock swings and 14.7M touches: difference +0.05 points, interval -0.04 to +0.16; Bitcoin 2014-2026 at 15% swings: 59 swings, bounce 50.59% at the level vs 50.14% next to it, +0.45 points, interval -1.99 to +2.67; at 30% swings: 17 swings, 57.49% vs 58.60%, -1.11 points; six of the page's eight market rows are negative and none differs from zero). |
| PH-SWING-ELLIOTT | Elliott-style size rules (wave 2 ends 50% to 61.8% of wave 1, wave 4 about 38.2% of wave 3, wave 3 about 1.618 x wave 1) with hard-rule filters (wave 2 never below wave 1's start; wave 3 never the shortest; wave 4 not into wave 1's range). Not a catalog method in this block (M-0033 is descriptive only) but the same size ratios. | #13, #14 | MEASURED: #13: hourly BTC/ETH/SOL futures Jan 2021 to Sep 2026, first half for settings, second half to judge; zones not better than 4,000 random zones of equal width; none of seven wave trades beat random entries with the same stop and target; closest: short wave 2, medium size, +0.50% a trade vs -0.85% random, held in both halves but did not pass. #14: 29 Phemex perps Feb 2024 to Nov 2026: swings ending in the 38.2% to 61.8% zone 118 (14.9%) vs 15.3% on shuffled prices. |
| PH-LEG-* | Swing definition axis (below). | below | below |

Distinct variants for this method: 3 (PH-SWING-TARGETS, PH-SWING-DEPTH, PH-SWING-ELLIOTT) plus PH-LEG.

**How the Backtester could test it.** Grid: size tolerance {3, 5, 10%}, time tolerance {3, 7.5, 10, 15%}, target set (3 sets above) with the team's q-placebo; plus the descriptive depth-clustering test for BTC/ETH over ten years (no trading, no cost model needed). The team already found hit rates are driven by ratios near 1.0 (equal-length legs) in T4, so include a density-matched null.

### M-0024 Phi flag plus 0.618 / 1.618 price levels

**Current tested definition (catalog, T2 section 8, "PHI-CONF"):** 4h bars; the round-2 W phi condition (FFT window 128, two strongest peaks, ratio within 3% of phi) holding at any of the last 12 bars; levels from the latest confirmed up-leg A to B: L1 = B - 0.618 x leg, L2 = B - 1.618 x leg; long at the first bar after confirmation whose low reaches the level if it closes back above the level and the phi condition holds; leg age at most max(3, 3 x D) bars. Catalog: "hasn't worked so far, and the trade count is too small."

**Variants found.** Combine the SP pool (spectral flag) with the FR pool (level rules). Published combinations that are distinct from the team's:

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| PH-CONF-VWAP | Confluence of Fibonacci zones from several timeframes (zone counts as stronger when levels from two or more charts sit close together; score threshold sets how many must agree) plus an optional VWAP filter (take only zones the 1-hour move's VWAP supports); trade the reaction on a 15-minute chart; shape: first entry plus two adds, stop, three take-profit steps, stop to entry after the first. | #12 | MEASURED: BTC/ETH/SOL, Bybit candles, falling year 2025-10-08 to 2026-10-08 (BTC x0.69, ETH x0.58, SOL x0.53) vs rising year before; Fibonacci placement vs fixed-percentage placement: neither won steadily (swing shape equity x1.00/x0.78/x0.89 falling year and x0.79/x0.90/x1.06 rising year for Fibonacci; x0.87/x0.72/x1.17 and x1.08/x0.70/x0.73 for fixed); the day shape's best setting (VWAP filter, 24h hold, 15-min trigger) did not hold in the other year; Fibonacci day shape made only 5 to 13 trades a year. |
| PH-CONF-LIQ | Add a liquidation-pressure condition: require heavier estimated long liquidations below price (score below -0.3) and price not below a statistical lower band. Page result for a 0.382 entry on 4h: 578 trades, win rate 55%, profit factor 1.72 (Fib trades failing the condition 1.08; random entries 1.08). Needs liquidation data that the team's ten-year files do not contain (not measured / data not available for ten years). | #4 | MEASURED by the page (perps, 2020 to Nov 2026, 0.1% fees; survivorship noted by the page); not codable on the team's data. |
| PH-CONF-TREND | Replace the spectral flag by a trend condition: daily close above the 50-day average (ByStock), impulse of at least 6% (Hedonist), or daily trend from MACD (QuantPedia style, #32). | #4, #1, #32 | see FR pool rows. |
| PH-CONF-LEVELS | Level set variants: L1 = B - r x leg with r in {0.382, 0.5, 0.618, 0.65, 0.786} and an extension level 1.272 or 1.618 above or below; team uses r = 0.618 and (1 + r) = 1.618 below B. The "1.618" in the team's rule is 161.8% of the leg measured downward from B (a deep level), not the common 1.618 *extension* target above B. Published extension-target tests: #10 and #3 (below). | #10, #3, T2 | MEASURED (see FR-TARGET). |

Distinct variants for this method: 4 (PH-CONF-VWAP, PH-CONF-LIQ [not codable], PH-CONF-TREND, PH-CONF-LEVELS) plus the SP and FR pools; the team's own finding that the q-only placebo exposed the spectral condition as adding nothing is in T2 section 8.

**How the Backtester could test it.** Run the level rule alone, the spectral flag alone, and both, with the team's component placebos (q-only, r-only). PH-CONF-LIQ needs liquidation data; not available for ten years on free sources (not measured).

### M-0025 Nested phi cycles on several timeframes

**Current tested definition (catalog, T2 section 9, "PHI-NEST"):** at each 4h close, the round-2 W spectrum on 4h, 1d, 1w windows (128, 128, 64 closes); dominant period P = N/k* x bar hours; all three sine forecasts up; P_1d/P_4h within 3% of phi^n and P_1w/P_1d within 3% of phi^m (n, m up to 40); decluster 12 bars. Catalog: "hasn't worked so far, and the trade count is too small."

**Variants found.**

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| PH-NEST-D1H1 | **Higher-timeframe trend filter on a lower-timeframe entry (no phi).** Entry on H1: MACD(12, 26, 9) line crossing above the signal line, long-only, exit on the cross back; filter: take H1 trades only when the daily MACD line is above its signal line; exit variant: hold while hourly candles keep closing above their open, exit at the first negative candle. BTC/USD (Gemini), Dec 2018 to Nov 2025. Base 1H MACD: 2,262 trades, annual return 4.6%, Sharpe 0.33, max drawdown -23.9%; with D1 filter about 1,000 trades, annual 6.6%, Sharpe 0.80, drawdown -12.4%; with trailing exit Sharpe 1.07, Calmar 0.87. Buy and hold over the same span: over 60% a year, drawdown nearly -80%. Costs not stated. | #32 | MEASURED (costs not stated; the filtered strategy trails buy and hold on return). |
| PH-NEST-3TF | **Daily/weekly/monthly alignment score.** Daily and weekly: EMA21 vs EMA55 cross, RSI(14) above/below 50, MACD histogram sign (daily), ADX(14) above 25 and weekly close vs EMA21 (weekly); monthly: price vs 200-week MA, monthly RSI (>80 overbought, <30 oversold), halving-cycle position, realized vs market price. Sizing: all three bullish 100% of target, 2 of 3 bullish 50%, mixed 25%, all bearish 0% (exit). The page's "backtest" prints hard-coded numbers (all-3-bullish 847 occurrences about 23% of days, average hold return 127% vs 34% for random entry, win rate 78%); no trade list, no costs. | #33 | CLAIM / SIM (hard-coded dictionary in a code block; hype flag). Rule description is codable; the result is not evidence. |
| PH-NEST-DW | **Daily + weekly trend agreement, flat on disagreement.** Applied to a momentum basket across 10 majors (Binance USD-M): profit factor 1.166 on the initial backtest ("thin but real edge") in the search excerpt; rules, period and costs not read (page unreachable later). | #34 (excerpt) | MEASURED unknown (excerpt only; not read in full; site returned HTTP 500 on three fetch routes). |
| PH-NEST-WAVES | **Counts at three sizes agree?** Small (one day's typical move), medium (2.5 days'), large (6 days') wave counts on hourly BTC/ETH/SOL futures: small agreed with medium and medium with large 43% to 46% of the time; with the larger count shifted to random times they agreed 50% of the time (no more agreement than chance). | #13 | MEASURED (hourly, Jan 2021 to Sep 2026; funding not counted). |
| PH-NEST-POWERS | Power rule other than phi^n: dominant periods in simple integer ratios or Fibonacci-number ratios (2, 3, 5, 8, 13) instead of phi powers; or tolerance 5% instead of 3%. The team's placebo already uses powers of non-phi q. | T2 | CLAIM (definition). |
| PH-NEST-SIZE | Position size by agreement: 100% / 50% / 25% / 0% of target by how many timeframes agree (from #33) instead of all-or-nothing. | #33 | CLAIM. |

Distinct variants for this method: 6. Only PH-NEST-D1H1 and PH-NEST-WAVES have a read-in-full measured result; neither supports phi nesting itself.

**How the Backtester could test it.** Test the filter alone (no phi) against the phi-nested condition: D1 trend filter on 4h entries, W trend filter on D entries, and alignment scores {2 of 3, 3 of 3}. Needs 4h, 1d, 1w bars (all derivable from 1h/1d); ten-year data for BTC/ETH.

### PH-LEG swing-definition axis (shared by M-0022 to M-0025 and the Fibonacci methods)

Swing choice is the biggest hidden free choice in every Fibonacci or phi rule (#5 says so in plain words: which swing anchors the leg, wicks or closes, what counts as the entry trigger). Published definitions, all codable:

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| PH-LEG-ATR3 | ATR zigzag, threshold N x ATR14 (Wilder) through the bar before confirmation, N = 3.0 (team); round-1 grid N in {2, 3, 4}. | T1, T2, T7 | team definition. |
| PH-LEG-PCT | Percentage zigzag: swing low confirmed once price has risen X above it; grid drawn from the confirmed low to the highest close since; X = 10% (#6, daily, stocks and Bitcoin; also 15%, 20%, 30%), X = 20% daily closes for 29 crypto perps and 10% for Bitcoin (#14), X = 20% or more on Binance daily for 105 BTC swings (#8; also 15% and 25%), team Dec 3 grid 1d {10, 15, 20, 25, 30}%, 1h {3, 5, 8}% (T4, T7). | #6, #8, #14, T4, T7 | definitions. |
| PH-LEG-FRACTAL5-ATR3 | Swing high or low = the extreme of the five candles either side of it; a move counts if it spans at least 3 x ATR; level usable from the candle on which the swing could be known. 1h candles. | #7 | MEASURED-use (see below). |
| PH-LEG-FRACTAL5-WICK | Fractal lookback 5, wick to wick, 15-minute candles; leg = latest confirmed swing low to swing high. | #5 | CLAIM (rules only, results "in the queue"). |
| PH-LEG-PIVOT | Two-sided fractals with pivot_len candles each side, known only pivot_len candles later; pivot_len in {3, 5, 8}; plus a structure condition (change of character then break of structure, "need_choch" 1 or 0); legs smaller than one average daily range skipped. | #11 | MEASURED-use (432 versions, see FR). |
| PH-LEG-ATR15 | Swing threshold 1.5 x ATR(log, 14), minimum swing distance 5 daily bars. | #15 | definition. |
| PH-LEG-WINDOW | Not a swing detector: leg = highest and lowest point of the last 110 days, drawn on wicks from the older end to the newer; leg of at least 6 ATR. | #4 | MEASURED-use (see FR). |
| PH-LEG-IMPULSE | Impulse of at least 6% (H - L)/L from L to H before the zone is armed. | #1 | MEASURED-use. |

Evidence that the choice matters: #7 changed the swing definition six ways (tighter and looser pivots, smaller and larger moves) and the Fibonacci-vs-ordinary-level difference stayed between -0.7 and +0.2 points; #8 reports the same picture at 15% and 25% swings (Fibonacci held 11% and 16%, arbitrary 15% and 17%). The team's round-2 note (T1, VARIANT-F) says the round-1 values of N that its own rule selected (2.0 on daily, 4.0 on hourly) came from a process that saw the holdout, so it deliberately re-used the grid midpoint 3.0 instead.

### M-0026 Winter cycle rules (FFT cycle forecast family)

**Current tested definition (catalog, T3):** six WINTER-CYCLE variants on daily bars (200-day window, or 91/183/274/365-day windows; price and, in one variant, volume; strong top 1 to 3 cycle filter with a team-chosen threshold; frequency or swing-height ratio near 1.618; trade the direction of the rebuilt smooth wave; exit after half or one full dominant cycle plus a 5% stop) plus seven CX variants that give the phi-design entries a cycle-length exit. Catalog: "CANDIDATE or information-only pass: 0 of 13."

**Variants found.** The SP pool applies in full; rows that go beyond what T3 already coded:

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| SP-WIN-MULTI | 30/60/90/180-day windows with an ensemble vote (see pool). | #29 | CLAIM. |
| SP-DIR-DFT8, SP-DIR-TOP10, SP-DIR-ADAPT | Alternative forecast constructions (see pool). | #28, #29, #30 | CLAIM / vendor 49.2% (#28). |
| SP-EXIT-MINTARGET | Take only signals with 3% or more potential move; 5% stop. | #36 | SIM (vendor hypothetical). |
| SP-EXIT-TARGETPRICE | Exit at the extrapolated wave's own target price instead of a half-cycle clock. | #35 | CLAIM. |
| SP-GATE-EHLERS | Dominant-cycle phase entries. | #27 | MEASURED (vendor-run): unstable period, Sharpe 0.1. |
| SP-GATE-HALVING | Four-year-cycle harmonic as a regime filter. | #31 | MEASURED (abstract only). |
| SP-SIDE-SHORT | Short side of the same forecast (FractalWave signals include shorts). | #35, #36 | CLAIM / SIM. |

Distinct variants for this method beyond the six already tested: 8 (rows above plus SP-INPUT-RAW). The most checkable published statement about Winter-style rules is the team's own review (T9/T5): no measured test of the phi claim exists; the only performance numbers are the vendor's (#36).

**How the Backtester could test it.** Add the vendor-style minimum-target filter (3%) and the target-price exit to the existing WC engine; they change trade selection and exits only. Keep the 5% stop. The same controls as T3 (placebo ratio, random entry, phase surrogate).

### M-0031 D. Winter phi-market claims (Dec 3 review)

**Current tested definition (catalog, T5):** Overseer review of Winter/phi v3 as a trading claim plus a small pre-registered cell test. Catalog: "Overseers rejected Winter/phi v3 for trading at that stage."

**Variants found.** Winter's own text gives three distinct readings of "phi coherence". Each is a claim without a stated rule, sample or result (#37, team review T5):

| ID | Rule as far as the sources say | Sources | Evidence |
|---|---|---|---|
| SP-PEAK-* (spectral harmonics in phi ratio) | Predictability when the power-spectrum harmonics stand in a golden ratio; detect with FFT. Codable as SP-PEAK-TOP2 / NONADJ with a tolerance. | #37, T6 | CLAIM (no sample, no hit rate). |
| PH-AMP (successive amplitude peaks in phi ratio) | Predictability when successive wave amplitudes (swing heights) stand in a golden ratio. Codable: last three local extrema give two swing heights h1, h2; the ratio max/min within 3% of 1.618, doublings excluded (team M-0026 variant 4 already codes exactly this). | #37, T3 | CLAIM. |
| PH-DURVOL (wave duration or volume near the golden mean) | The "Elliott/Prechter" claim in Winter's essay: waves are predictable when duration or volume ratios approach the golden mean. Codable as PH-TIME-HIT / PH-SWING time rules, or the volume version of SP-INPUT-VOL. | #37 | CLAIM (team note: no citation; Prechter's published work does not credit Winter as far as the team could find). |
| SP-CEPSTRUM | "Cepstrum" (second-order power spectrum) coherence score; no formula given, not reproducible; FractalWave names "coherence indicators and precise harmonics" without defining them. | #37, #35 | CLAIM. Not codable (not measured). |
| SP-VENDOR | FractalWave 2019 hypothetical results (see pool). | #36 | SIM/SCREENSHOT; hype flag. |

Distinct variants for this method: 4 codable readings (spectral, amplitude, duration/volume, vendor-signal style) and 1 not codable (cepstrum).

**How the Backtester could test it.** Each reading as its own pre-registered cell with its own placebo ratio, since the three use different statistics; count signals before outcomes.

### M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour)

**Current tested definition (catalog, T6):** v1: 200-day FFT (log price, linear detrend, Hann), band 10 to 100 days, flag when top-3-bin power share is at or above the 80th percentile of train, extrapolate the top 3 harmonics, trade in the forecast direction long or short, exit at t + round(P/2) days (clipped 5 to 50); v2 adds a phi ratio filter between the two largest non-adjacent peaks (+/-3%); v3 is a pre-registered 4-hour, long-only, multi-window test with Binance.US costs. Catalog: "No evidence of an edge in any version; underpowered."

**Variants found.** Pool SP applies; the pilot already is the first row of the pool (SP-PEAK-TOP3SHARE, SP-PEAK-NONADJ, SP-WIN-200D, SP-INPUT-PRICE). Additional published variants of the same recipe:

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| SP-ENTRY-NEXT | Enter at the next day's open after the flag (FractalWave signals are sent after the close); the pilot entered at the close of day t. | #35 | CLAIM. |
| SP-EXIT-STOP5 | Add a 5% initial stop to the pilot's time exit (vendor backtests assume it). | #35, #36 | CLAIM / SIM. |
| SP-EXIT-MINTARGET, SP-EXIT-TARGETPRICE | See pool. | #36, #35 | SIM / CLAIM. |
| SP-WIN-MULTI, SP-DIR-ADAPT | Multi-window ensemble and adaptive harmonics (see pool). | #29 | CLAIM. |
| SP-PEAK-QUANTILE | Flag threshold q = 70th, 80th (pilot), 90th percentile of the top-3 share on train; the vendor's own threshold is private. | T6, #37 | CLAIM (grid, no source value). |

Distinct variants for this method: 6 beyond the pilot's own three versions.

**How the Backtester could test it.** Re-run the pilot with q in {70, 80, 90}, entry at close vs next open, with and without the 5% stop. Data: daily closes from Coinbase/Kraken (BTC from 2015, ETH from 2016). The pilot used BTC/ETH/SOL; SOL history starts 2021-06 (T4).

---

## Fibonacci levels and round numbers

### Fibonacci pool FR-* (how published sources run retracement entries)

The team's tested rule (T1, VARIANT-F, used by M-0035 to M-0037): after a confirmed up-leg A (swing low) to B (swing high), place a limit buy at L = B - 0.618 x (B - A); stop S = B - 0.806 x leg; target B; cancelled if price makes a new high above B first, hits S first, or after 3 x D bars; fill at the first 1h bar with low at or below L; long-only; swings from the ATR zigzag N = 3.0 (see PH-LEG). Gross reward:risk 3.29.

Evidence for the whole pool, stated once, so the rows stay short: **level-vs-control studies find no Fibonacci effect on bounce rate**, and **mechanical trade rules mostly lose after costs**, with two exceptions that are flagged as such (#4 and #1). Level-vs-control results: #7 (22,400 swings, 26 markets, 1h, about two years; Fibonacci levels 47.6% of 15,158 touches vs ordinary levels 47.6% of 19,410), #8 (BTC, 105 swings of 20% or more, Binance daily 2018 to Nov 2026: Fibonacci levels held 15% of 443 touches vs arbitrary levels 20% of 426; 61.8% alone 24% of 82; 58% and 66% 22% of 165), #6 (see PH-SWING-DEPTH), #14 (29 perps: 38.2% to 61.8% zone 14.9% vs 15.3% on shuffled prices; pullbacks that stopped there closed higher ten days later 17 of 43 = 39.5% vs 44.7% of all days), #9 (summary of an academic study of Dow, DAX and NASDAQ stocks 1968 to 2019: Fibonacci zones indistinguishable from random zones), #10 (non-crypto extensions, below).

| ID | Rule (entry / stop / target / timing) | Sources | Evidence |
|---|---|---|---|
| FR-L0382 | **Limit buy at 0.382, trend-conditioned.** Long only. Leg = highest and lowest point of the last 110 days, drawn on wicks; need up-leg (low first) and daily close above the 50-day average; leg at least 6 ATR; one entry per leg; stop 0.3 ATR below the 0.618 level; target the leg high; time exit after 15 days on 4h. 40 longest-listed Binance perps, 2020 to Nov 2026 (about 6.8 years), 0.1% fees; funding and slippage not included. Results (4h / daily / 1h): trades 755 / 588 / 2,559; win rate 53% / 49% / 53%; average R +0.20 / +0.15 / +0.16; profit factor 1.56 / 1.33 / 1.43; random entries (random time within the 7 days after each real trade, same coin, same stop and target distances) 1.02 / 0.90 / 1.05; worst year 0.70 (2022) / 0.55 (2022) / 0.81 (2025). Long-only lost or broke even in 2022 and 2026; survivorship favours longs (page's own note). | #4 | MEASURED (fees included, funding and slippage not; survivorship). |
| FR-BANDS | Bands instead of single levels: shallow 0.34 to 0.382, deep 0.618 to 0.66, last defence 0.786 (#4). Rejected in #4's first test (42 coins, 3.4 years): deep-band entries negative on daily; a tight stop just under 0.382 (20% win rate, profit factor 1.18); shorts (4h profit factor 1.17, unstable). | #4 | MEASURED (first-test numbers only as the page states them). |
| FR-L0618-STOP786 | **61.8% retracement, stop at 78.6%, sell at the high** (team is the same with stop 0.806). Bitcoin on Kraken prices, before exchange fees but with spread and slippage: 0 trades since the spot ETFs (Jan 2024) and in the last 5 years; since 2016 8 trades and +0.4% a year vs holding +61.5%. The page says pullbacks almost never reached the level before a new swing high replaced the setup (definition of "setup" not given in detail). | #3 | MEASURED (before fees; only 8 trades in ten years). |
| FR-L050-STOP618 | **50% retracement, stop at 61.8%, sell at the high.** BTC, Kraken prices: since the ETFs -2.2% a year, last 5 years -0.4%, since 2016 -3.0%; worst drop 19%; 0.3 round trips a year. | #3 | MEASURED (before fees). |
| FR-L0618-EXT1618 | **61.8% retracement, sell at the 161.8% extension.** BTC, Kraken prices: 0 trades since the ETFs and in the last 5 years; since 2016 -1.1% a year. | #3 | MEASURED. |
| FR-GP | **Golden pocket 0.618 to 0.65.** Zone = [H - 0.65 (H - L), H - 0.618 (H - L)]; arm only after an impulse of at least 6% (H - L)/L; long the first touch of the zone; setup void on a new high or a break of 0.786; stop under 0.786; target the prior high. n = 462 trades in one 84-day window: win rate 39%, mean +0.80% net per trade, profit factor 1.57, t = 2.6; train half +1.22%, test half +0.38%; random-in-uptrend control -0.18%. Universe and friction are not restated on the page ("same universe / friction / split" as the series). The page's own verdict: "marginal"; the effect looks like pullback timing inside an impulse (momentum) rather than the 0.618 number. | #1 | MEASURED (one 84-day window; universe not stated; out-of-sample half a third of the in-sample effect). |
| FR-GP-CONFIRM | **Golden pocket with a confirmation close.** Impulse = latest confirmed swing low to high (fractal lookback 5, wick to wick) on 15-minute candles; entry = the first 15-minute candle that trades into the pocket and closes back above it (not a blind limit); setup cancelled by a close beyond 0.786 before entry; stop beyond 0.786; target 2R; risk 1% per trade; 0.05% commission per side. Results not published ("engine does not ship the primitive yet"). | #5 | CLAIM (pre-registered rules, no result). |
| FR-GP-PERPS | A "golden pocket" template run as: return over 48 bars above 6% and return over 12 bars below -3.7%, long, 15m, top 100 Binance USDT perps, 2025-11-28 to 2026-11-28, 2% stop, 4% target, 48-bar max hold, taker 0.05% per side + 0.02% slippage + funding: 2,179 trades, win 33%, -0.17% net per trade, profit factor 0.88, t (Newey-West) -3.83; random entry with the same exits -0.14%; 24h-shifted placebo -0.20%; train -0.14%, test -0.31%. The tool labels this an "approximation" of a golden pocket (it is a return-based template, not a fib-level engine). | #2 (excerpt) | MEASURED (approximation, excerpt only). |
| FR-SMC | **SMC "golden zone" 50% to 61.8% (or 70.5%) after a structure break.** Downtrend turns (change of character: first close above a swing high after a bearish break), confirms (break of structure: next close above a swing high); Fibonacci from the reversal low to the highest high since the BOS; zone = 50% to 61.8% retracement; buy the first close in the zone; stop zone_hi level minus 0.25 x ATR14; target anchor_low + target_ext x leg; shorts mirror. Settings grid (432 versions): pivot_len {3, 5, 8}; zone_hi {0.618, 0.705}; need_choch {0, 1}; target_ext {1.0, 1.272, 1.618}; hold_bars {120, 48, 480}; timeframe {15m, 1h, 4h, 1d}. 30 crypto perps (OKX), 2 indices, 4 commodities, 2022-11-10 to 2025-07-09; costs 0.05% taker per side, 2 to 5 bp slippage per side, funding every 8h. Crypto: 6% of versions profitable after costs, typical -0.168 R per trade (the page's headline also says "100% lose"; the two statements are printed as given and are not reconciled on the page). Best version (pivot 8, zone 0.705, need_choch 1, target 1.618, hold 120, 15m): 1,053 trades, 22% winners, +0.005 R per trade, +5.0 R total, worst drawdown -73.1 R; failed the two-halves check (-0.05 R then +0.04 R), failed vs the market (-0.01 R per trade, t = -0.2) and on unseen 2020 to 2022 data (758 trades, -0.01 R vs the market). Video source: a TikTok chart walkthrough dated 2026-09-23. | #11 | MEASURED (costs included; the page publishes every trade). |
| FR-STOP-ATR | Stop distance options: 0.3 ATR below the 0.618 level (#4), 0.25 ATR below the zone-top level (#11), beyond 0.786 (#1, #3, #5), 0.806 (team), the wave origin (leg low) as invalidation (#13, #14). Tested explicitly by only #4 (tight stop just under 0.382: 20% win rate, PF 1.18, rejected) and #11 (stop sizes tried; "risk management changes the shape, not the sign"). | #4, #11, #1, #3, #5, #13, #14 | MEASURED (#4, #11) / CLAIM. |
| FR-TARGET | Target options: the prior swing high B (team, #1, #3, #4), 1.0 / 1.272 / 1.618 of the leg (#11), 2R (#5), three take-profit steps with the stop moved to entry after the first (#12). | #1, #3, #4, #5, #11, #12 | MEASURED (as the rows above). |
| FR-TREND | Conditioning on trend or impulse before arming: daily close above the 50-day average (#4), impulse of at least 6% (#1), leg at least 6 ATR (#4) or at least 3 ATR (#7, team 3.0), trend from the daily chart with levels from the 1h chart for the "day" shape (#12), structure break condition (#11). The one place the author says the edge came from conditioning rather than the number is #1. | #4, #1, #7, #12, #11 | MEASURED (as above). |
| FR-TIME | Time exits: 15 days on 4h (#4), 120 / 48 / 480 bars (#11), 3 x leg duration capped at 30 / 20 / 8 bars (team), 48 bars (#2), 24 hours or 8 hours for the "day" shape (#12). | #4, #11, #2, #12 | MEASURED (as above). |
| FR-SIDE | Shorts as the mirror: #4 (rejected, unstable), #11 (mirror in the grid), #13 (shorting wave 2 or 4 was the closest wave trade to passing). | #4, #11, #13 | MEASURED. |
| FR-HOLD-DEF | Definitions of "the level held / price bounced" that the Backtester can reuse as the outcome measure: 10% of the swing back before 10% of the swing beyond, symmetric bracket, touch = first close at or below the level (#6); 10% back in trend direction before 3% beyond the level, first touch (#8); 1 ATR back with the trend before 1 ATR against, first touch (#7); 0.075 x |leg| back before 0.075 x |leg| beyond (team T4); half an ATR back vs half an ATR beyond (team round-number plan). Changing the definition six ways moved the Fibonacci-minus-ordinary gap only between -0.7 and +0.2 points (#7). | #6, #7, #8, T4 | MEASURED. |
| FR-UNIVERSE | Universe and venue choices: 26 mixed markets incl. four crypto pairs (#7), 29 Phemex perps from Feb 2024 (#14), 40 Binance perps (#4), 30 OKX perps (#11), 100 Binance perps (#2), BTC/ETH/SOL (#12, #13, team), BTC only (#3, #8). Survivorship is called out in #4. | as listed | MEASURED. |
| FR-EXT | **Extension-zone rules (non-crypto).** Double bottom with an intermediate high as 1.0; after the first close above it, test (A) reaching the 1.618 extension before breaking the low, (B) pullback to 0.5, long, stop at the low, target 1.618, (C) where runs end. M5 candles on DAX, FTSE, Nasdaq-100 and Dow futures 2015 to 2026, 26,795 sequences: 1.618 reached before the low breaks 67% vs 71% expected from a driftless random walk with the same distances (pooled t = -13.5); pullback entry wins 35.5% vs 34.8% random walk (+0.020 R net, t = +1.8 on the win rate); no terminal bump at 1.618 to 2.0. Not crypto, but it gives the right benchmark for any rule with a stop and a target: the geometry alone sets the hit rate. | #10 | MEASURED (indices, 5-minute, 2015 to 2026). |

**How the Backtester could test the FR pool.** The team engine already fills a limit at L with stop and target; sweep one axis at a time: level {0.382, 0.5, 0.618, golden pocket 0.618 to 0.65}, stop {0.786, 0.806, 0.3 ATR below L}, target {B, 1.272, 1.618, 2R}, trend gate {none, close above 50-day average, impulse at least 6%}, time exit {15 days, 3 x D}. Controls: random-level placebo (team), random entry with the same stop and target (as #4 does: random time within 7 days of each real trade), and the random-walk hit-rate benchmark from #10 (p = d(stop)/(d(stop)+d(target))), which tells the Backtester how much of a "win rate" is geometry. Costs: team COST-RULE (Kraken-primary at least 1.60% round trip) as the pass/fail row. Data: OHLC only. Ten-year data exists for BTC (daily from 2015-07) and ETH (from 2016-05); the 27-coin Coinbase daily set is mostly shorter and survivorship-biased (team note T1). #4's liquidation condition (PH-CONF-LIQ) is not codable on ten years of free data.

### M-0030 Phi / Fibonacci levels (Dec 3 pre-registered test)

**Current tested definition (catalog, T4):** BTC, ETH, SOL on Coinbase, 70/30 train/holdout; causal percentage zigzag with X chosen on train (1d {10, 15, 20, 25, 30}%, 1h {3, 5, 8}%); Test 1: bounce rate at Fibonacci levels {0.382, 0.5, 0.618, 0.786} vs random levels (bounce = price moves 0.075 x |leg| toward B before 0.075 x |leg| through the level); Test 2: retracement-depth clustering within +/-0.02; Test 3: duration ratios within +/-7.5% of {0.618, 1.0, 1.618}; Test 4: limit at 0.618, stop at 0.786 + 0.02, target B, time stop 3 x leg duration, long and short. Catalog: "The pre-registered holdout did not pass."

**Variants found.** FR pool and PH pool, plus these test-design variants:

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| FR-HOLD-DEF | Other bounce measures (see FR pool). | #6, #7, #8 | MEASURED. |
| FR-NULL-NEIGHBOUR | Control levels: arbitrary levels in between (30%, 44%, 56%, 70%) (#7, #8: 30/44/56/70/85), levels 58% and 66% either side of 61.8% (#8), random draws U[0.33, 0.83] (team), fixed non-Fib set {0.33, 0.45, 0.55, 0.70} (team), density-matched time ratios (team v2). | #7, #8, T4 | MEASURED. |
| FR-RESAMPLE | Resample whole swings (touches within one swing are not independent) for the intervals, as #6 does; the team uses block bootstrap by calendar week. | #6, T4 | MEASURED. |
| PH-LEG-* | Swing definition axis. | see PH-LEG | see PH-LEG |

Distinct variants for this method: 3 test-design variants plus the FR and PH pools. Most published level-vs-control studies agree with the team's holdout result (no difference), so the more informative new test is the conditioned one (FR-L0382, FR-GP): entry only after a trend or impulse condition, compared with a random entry under the same condition.

**How the Backtester could test it.** Add a conditioned-entry cell (pullback inside an impulse; random-in-uptrend control, as #1 does) next to the team's level cells; keep Holm over the whole grid.

### M-0035 61.8% retracement bounce, 4-hour

**Current tested definition (catalog, T1):** F-4h: ATR zigzag N = 3.0 x ATR14 on 4h bars; limit buy at 0.618 of the leg, stop 0.806, target B, expiry 3 x D bars, time stop 30 bars, long-only, 27 Coinbase USD coins, 2022 to 2026. Catalog: "This hasn't worked so far."

**Variants found.** FR pool with 4h specifics: #4 4h row (limit at 0.382, 755 trades, win 53%, avg +0.20 R, PF 1.56 vs random 1.02; time exit 15 days = 90 4h bars); #4's liquidation condition (578 4h trades, win 55%, PF 1.72; not codable on ten years); #12 (4h used as the trend timeframe in the "day" shape, results mixed); #11 (4h timeframe in the 432-version grid, no profitable version). Variant axes for 4h: level {0.382, 0.5, 0.618, golden pocket}, stop {0.806, 0.786, 0.3 ATR below L}, target {B, 1.272, 1.618}, trend gate (daily close above 50-day average), leg size filter (6 ATR vs team 3 ATR), time exit (90 bars vs 30 bars).

Distinct variants for this method: 5 (FR-L0382, FR-GP, FR-STOP-ATR, FR-TARGET, FR-TREND) plus the swing axis.

**How the Backtester could test it.** FR pool with timeframe fixed at 4h; 4h bars built from four 1h bars (Kraken/Coinbase 1h in `raw/history10y/`).

### M-0036 61.8% retracement bounce, daily

**Current tested definition (catalog, T1):** F-1d: same rule on daily bars (time stop 20 bars). Catalog: "This hasn't worked so far."

**Variants found.** FR pool with daily specifics: #4 daily row (limit at 0.382, 588 trades, win 49%, avg +0.15 R, PF 1.33 vs random 0.90; worst year 0.55 in 2022); #3 (BTC daily Kraken: 0.618 with stop 0.786 has 8 trades since 2016, 0.5 with stop 0.618 loses 3.0% a year since 2016); #8 (BTC daily swings of 20% or more, 2018 to Nov 2026, 105 swings: Fibonacci levels held 15% vs arbitrary 20%); #6 (daily closes; Bitcoin 2014 to 2026 no difference); #4 first-test note that deep-band entries were negative on daily; #11 (daily timeframe in the grid, no profitable version).

Distinct variants for this method: 5 (as M-0035), same measured picture: the single published positive daily result is #4 at 0.382 with a trend gate.

**How the Backtester could test it.** FR pool, timeframe daily; BTC and ETH daily have ten years; most other coins less. Report trade counts first: #3 shows 0.618 rules can give 8 trades in ten years on BTC alone.

### M-0037 61.8% retracement bounce, weekly

**Current tested definition (catalog, T1):** F-1w: same rule on weekly bars (Monday 00:00 UTC, built from 7 daily bars; time stop 8 bars). Catalog: "This was the least-bad Fibonacci variant and still failed the gates, with only 12 to 20 trades."

**Variants found.** No distinct variants found for weekly bars: no source tests a Fibonacci retracement entry on weekly crypto bars. #6 and #8 use daily closes; #3's "since 2016" BTC row is daily. Conversions of the daily axes (level, stop, target, trend gate) to weekly are possible but have no published result.

**How the Backtester could test it.** Weekly closes give about 520 bars per coin on ten years of BTC; the weekly rule will be underpowered whatever the variant (the team's own count is 12 to 20 trades). Pooling coins is the only lever, and the team already does that.

### M-0038 Fibonacci Kraken alt swings

**Current tested definition (catalog, T7):** Dec 3 test on official Kraken OHLC for BTC, ETH, SOL with three definitions: def0 percentage zigzag (X chosen on train) and def1 ATR zigzag N x ATR14 (grid 2, 3, 4), both with the T4 trade rule (limit at 0.618, stop beyond 0.786, target B); def2 percentage zigzag with a close-confirmation bounce and a close-based exit (limit at 0.618, stop on a close 0.5% of entry back through the level, target on a close at or through B, time stop 10 bars); chosen parameters 1d: def0 0.25, def1 2.0, def2 0.3; 1h: def0 0.08, def1 4.0, def2 0.08. Catalog: "A results.md exists in the study folder"; headline holdout_pass FAIL (the team's results.md).

**Variants found.** FR and PH pools; universe variants that add real alts: #14 (29 perpetuals, Feb 2024 to Nov 2026), #4 (40 perps), #11 (30 perps), #2 (100 perps, approximation); the memecoin golden-zone page (pumppill.org) could not be read (site error), so there is no memecoin-specific variant from it (not measured). The swing axis (PH-LEG) is the main source of difference between definitions.

Distinct variants for this method: 4 universe variants plus the FR and PH rows. Evidence for alts specifically: #14 (no zone effect on 29 perps vs shuffled prices); #4 (positive at 0.382 on 40 perps with a random-entry control, long-only, survivorship noted).

**How the Backtester could test it.** Run the FR pool across the team's alt set (Kraken/Coinbase USD pairs in `raw/history10y/`) with per-coin trade counts; flag delisted coins as missing (survivorship), as the team's notes do.

### Round-number pool RN-* (how published sources run round-number rules)

The team's tested rules (T8; used by M-0039): levels are exact multiples of a step (BTC $1,000 primary with coarse subgroup $5,000 and $10,000; ETH $100 with $500 and $1,000; SOL $5 with $10 and $25); a touch is the first hourly bar whose range trades through L with the previous close strictly on one side; bounce = price moves 0.5 x ATR(14) back before it moves 0.5 x ATR(14) through L within 24 hourly bars (a bar touching both counts as a break); placebo levels at s x (k + 0.3) and s x (k + 0.7); trade rule (long only): buy a bounce at a round support when the prior daily close is above the prior 50-day SMA, entry at the open after the confirming bar, stop L - 0.25 x ATR(14), target the closer of 1.5R and the next larger round of the same step, skip if reward:risk after costs is below 1.5, time stop 48 hours. The paper fleet (T8) also trades breaks (close at or beyond L + 0.25 ATR), paper shorts, 2R target, 48-hour time stop, with a random-level control (level offset drawn U(0.2, 0.8) of a step per coin per UTC day).

Evidence for the whole pool, stated once: **every control-based study found that round numbers bounce about as often as arbitrary levels**: #18 (floors held 37% vs 38%, ceilings 41% vs 43%, four test coins 53% vs 53%; pre-set pass bar of at least 5 points better missed), #19 (4,331 round-level tests vs 17,577 random-level tests: held 54.0% to 56.7% vs 56.7% to 57.8%), #21 (156 round-level tests, 59 clean reactions, 38%, vs 175 random-level tests, 68 clean reactions, 39%; round-number grid ranked 11th of 20 shifted grids), #17 (see RN-ZONE), #24 (strong clustering, weak barriers: prices spend only marginally more time above round numbers than below, volatility in round zones barely differs, machine-learning classifiers no better than guessing; abstract only). **One source disagrees in direction:** #26 (abstract only, Coinbase, Bitstamp and Bitfinex, 2019 proceedings) reports barriers at the 1,000- and 10,000-level and clustering at the 10- and 100-level using proximity and hump tests, with no control grid and no trade rule; #25 finds no significant return pattern after round-number prices. **Clustering itself is real**: #22 (FX orders), #25, #26, #24. Whether it is *tradable* is the open question, and only #20 (below) reports trade-rule numbers for round-number breakouts.

| ID | Rule | Sources | Evidence |
|---|---|---|---|
| RN-STEP | **Which levels count as round.** $1,000 steps from $5,000 to $125,000 split into $10,000 levels, other $5,000 levels and remaining $1,000 levels, plus $500 midpoints (#19); eight $10,000-step levels $50,000 to $120,000 (#17); $60,000 to $120,000 (#21); "round prices" such as $1, $0.10, $100,000 on all coins (#18; the coin count for this test is not stated on the page); FX last-two-digit endings: 00 (the largest cluster, about 8.7% of orders on average), then 50, other 0, 5; nothing special at 25 or 75; in the simulations round numbers are defined two ways, endings 00 or 50, or 00 only (#22); BTC prices ending in 00 above 10% of prices (#25); barriers at the 1,000 and 10,000 levels and clustering at the 10 and 100 level, in Coinbase, Bitstamp and Bitfinex data (#26). Team steps in the paragraph above. | #17, #18, #19, #21, #22, #25, #26, T8 | MEASURED / see rows. |
| RN-ZONE | **What counts as a touch.** Zone of +/-1% around the level, consecutive touching days counted as one touch, daily candles 2014-09-17 to 2026-10-01 (#17; also +/-2%); within 0.01% of the level (#22, simulated rates; bounce if the rate rises (falls) over the next one or two periods); close at least 2% away then trades back to touch it, test left open after 30 days dropped (#19; also 1% and 3% distances: groups moved together, round levels never beat random ones by more than about three points); first bar trading through L (team). #17: 8 round numbers $50,000 to $120,000, 155 touches, bounce 65.2% (69.6% at +/-2%); levels offset by +3,700: 134 touches 61.9% (67.4%); offset by +6,300: 139 touches 61.2% (69.1%); five old highs 64 touches 62.5% (70.5%). | #17, #19, #22, T8 | MEASURED (#17: small samples, 120 to 160 touches per group; Yahoo data via the site's own API). |
| RN-OUTCOME | **What counts as held / bounced / clean reaction.** "Held" = no close more than 2% through the level within 5 days (#18); close returns to the same side as before the touch (#17); closes 2% back on its side before closing 2% beyond (#19); test = a daily high or low within 0.4% of the level from the other side; "clean reaction" = wick no more than 1% through the level, no daily close beyond it, and price then moves at least 3% away (#21, daily, Nov 2024 to Oct 2026); 0.5 x ATR back before 0.5 x ATR through, 24 bars (team); first-hour close back on the original side (#19: $10,000 levels 57.4%, other $5,000 61.3%, other $1,000 59.4% vs random 60.2% to 63.5%). | #17, #18, #19, #21, T8 | MEASURED. |
| RN-CONTROL | **Placebo grids.** Offsets of +3,700 and +6,300 (#17); +137, +389, +642, +871 and $500 midpoints (#19); each level +3,700 above a round number, plus 20 grids shifted in steps of 500 (#21); 10,000 sets of arbitrary levels with the same count per sub-interval (#22 simulation); density-matched k + 0.3 and k + 0.7 grids (team); random per-day offset (paper fleet). A matching control matters: the page #17 shows the bounce gap shrinks from 3 to 4 points at +/-1% to 0.5 to 2.2 points at +/-2%. | #17, #19, #21, #22, T8 | MEASURED. |
| RN-TRADE-BOUNCE | Team trade rule (see paragraph above). Variants: uptrend filter other than the 50-day SMA (impulse or MACD-style trend, FR-TREND); stop L - 0.25 ATR vs stop beyond the next level; target 1.5R vs 2R vs next level. | T8, #20 | team definition; no outside result. |
| RN-TRADE-BREAK | **Round-number breakouts.** BTC, Kraken prices, before exchange fees but with spread and slippage: "Round-number breakouts ($1,000s, then $10,000s)": since the spot ETFs +5.8% a year, last 5 years -12.8% a year, since 2016 +23.4% a year; worst drop 42% and 19 round trips a year (stated for the since-ETFs column); holding bitcoin over the same periods +20.1%, +4.9%, +61.5% a year. The exact entry and exit rule is not stated on the page beyond the label. The same page: range trading (buy within 3% above support, sell near resistance) -5.9% / -3.6% / -5.1%; weekly floor pivot, long above the pivot, +10.4% / +3.1% / +55.4% a year, worst drop 39%, 30 round trips a year; range row worst drop 33%, 10 round trips a year; holding bitcoin: 33% worst drop over the same dates. | #20 | MEASURED (before fees; rule detail not stated). |
| RN-STOPRUN | **Stop-loss orders cluster just beyond round numbers, so breaks extend.** Measured on almost 9,700 stop-loss and take-profit orders at one large FX dealing bank, 1999-09-01 to 2000-04-11: 9.3% of take-profit orders sit exactly at 00 vs 4.4% of stop-loss orders; stop-loss buys cluster just above round numbers and stop-loss sells just below; the paper concludes round numbers act as partially reflecting barriers and trends gain momentum after crossing (simulation, not observed rates). Crypto analogue measured by #19: first touch closed through the level slightly more often for round numbers than random ones; daily highs ended just under a $1,000 multiple on 9.6% of days vs 7.8% just above, daily lows just above on 9.1% vs 6.9% just below (other $100 bands ranged 7.4% to 12.9%, "not strong evidence"); #21: no clustering of swing highs below or swing lows above round numbers; team T8 plans the same stop-placement test with delta 0.25 ATR. | #22, #23, #19, #21, T8 | MEASURED (FX orders: one bank, 1999 to 2000; crypto: no strong effect). |
| RN-MILESTONE | **First-break behaviour at $10,000 milestones.** Binance daily back to August 2017, $10,000 to $120,000: 6 of 12 milestones closed above on the day first touched ($20,000, $30,000, $60,000, $70,000, $80,000, $90,000); four more within one to three days; $120,000 took 29 days; in 8 of 12 cases price closed back below within 6 days of first closing above. Page #17 on $100,000: first touch 2024-11-21, first close above 2024-12-08; the 2021 high of 68,790 took 851 days to see a close above. | #19, #17 | MEASURED (counts as the pages state; one exchange; hype flag on #19). |
| RN-OLDHIGH | **Old highs as levels instead of round numbers.** Five old highs from the page's table (68,790 on 2021-11-10; 73,750 on 2024-03-14; 109,115 on 2025-01-20; 124,457 on 2025-08-14; 126,198 on 2025-10-06): 64 touches at +/-1%, bounce 62.5% at +/-1% vs 61.2% to 61.9% at offset levels; the 2021 high alone: 29 touches, 15 crosses and 14 bounces; first close above it came 851 days after the high (2024-03-10). | #17 | MEASURED (small samples). |
| RN-STOPHYGIENE | Do not put the stop exactly on the round level (price pushed through round numbers slightly more often on first touch); base it on the setup. Same advice from #17 ("do not place your stop exactly where the crowd places theirs"). The team already puts its stop 0.25 ATR beyond the level. | #19, #17 | CLAIM (advice built on the measurements above). |

**How the Backtester could test the RN pool.** Keep the team's hourly engine and add axes one at a time: step {$1,000 only, $5,000, $10,000}, zone {touch through, +/-1%, +/-2%}, outcome {0.5 ATR / 24 bars, 2% / 30 days, 2% / 5 days}, trade rule {bounce, break, bounce + break}, trend gate {none, 50-day SMA}, stop {0.25 ATR beyond, 0.5 ATR beyond}. The control must be density-matched (k + 0.3 / k + 0.7 as in the team plan), or several shifted grids as in #21 (rank the round grid among 20 shifts). Add the old-high level family (RN-OLDHIGH) as a second level set because #17 shows it bounces about as often as round numbers. Data: Coinbase/Kraken hourly and daily OHLC; ten-year data exists for BTC (from 2015-07) and ETH (from 2016-05); SOL from 2021-06. Round-number steps must scale with price (a $1,000 step means very different distances at $300 in 2016 and $100,000 in 2025: express the step as a share of price or change the step per price band, and say which). Osler's simulation (#22) is the model for the control: 10,000 arbitrary level sets with the same level count per interval.

### M-0039 Round-number levels

**Current tested definition (catalog, T8):** the rules in the paragraph above (Spec A on hourly BTC/ETH; paper-fleet round_number_osler v1 still open as of Dec 4). Catalog: "The pre-registered holdout did not pass."

**Variants found.** The RN pool, 9 rows beyond the team's own bounce rule (RN-TRADE-BOUNCE holds the team's parameter axes): RN-STEP (coin-scaled and coarse steps), RN-ZONE (+/-1% and +/-2% zones, 2% approach distance), RN-OUTCOME (three published held/bounce definitions), RN-CONTROL (offset and shifted-grid controls), RN-TRADE-BREAK (the only outside trade-rule numbers), RN-STOPRUN (stop-loss clustering beyond the level), RN-MILESTONE, RN-OLDHIGH, RN-STOPHYGIENE.

Distinct variants for this method: 9. Measured results from outside the team (all control-based): no round-number advantage in #17, #18, #19, #21; weak barriers in #24 (abstract); barriers reported in #26 (abstract, no controls);  Osler's FX order data (#22 read in full; #23 and #38 abstracts) is the original source of the idea and covers FX dealing-bank orders in 1999 to 2000, not crypto.

**How the Backtester could test it.** As above. Report the share of touches on round vs placebo levels with per-year splits (the 2025 to 2026 period dominates #17, #19, #21 and may behave differently from 2017 to 2020).

---

## Variant counts per method

"Distinct" = rows in that method's tables that are not just pointers to another method's rows (pool rows are counted once, under the first method that uses them).

| Method | Distinct variants found | Note |
|---|---:|---|
| M-0019 | 0 beyond the pool | no source tests phi on 4h crypto bars; SP pool (25 rows) applies; about 12 are meaningful at 4h |
| M-0020 | 1 (SP-HORIZON-HALFCYCLE) | plus the SP pool (25 rows, daily forms) |
| M-0021 | 0 | no distinct variants found for weekly bars (conversions of SP rows only) |
| M-0022 | 3 | time-projection multiples, hit-rate test, time tolerance; plus PH-LEG (9 swing definitions) |
| M-0023 | 3 | target sets, depth clustering, Elliott-style size rules |
| M-0024 | 4 | one not codable (liquidation condition) |
| M-0025 | 6 | multi-timeframe filters and alignment scores; 1 excerpt-only |
| M-0026 | 8 | beyond the six already tested |
| M-0030 | 3 | test-design variants (FR-NULL-NEIGHBOUR, FR-RESAMPLE, FR-HOLD-DEF) (control levels, resampling, bounce definitions) |
| M-0031 | 4 (+1 not codable) | spectral, amplitude, duration/volume, vendor-style; cepstrum not codable |
| M-0120 | 6 | beyond the pilot's three versions |
| M-0035 | 5 | FR pool rows for 4h; FR pool (19 rows) applies |
| M-0036 | 5 | same rows, daily evidence |
| M-0037 | 0 | no distinct variants found for weekly bars |
| M-0038 | 4 | universe variants (plus FR and PH pools) |
| M-0039 | 9 | RN pool |

Pools (counted once): SP 25 rows, PH-LEG 9 rows (plus the PH time, swing, confluence and nesting rows), FR 19 rows, RN 10 rows.

Most clearly specified and testable variants (for the report; each can be coded from the row alone):
1. **FR-L0382** (ByStock): 0.382 limit, up-leg with daily close above its 50-day average, leg at least 6 ATR, stop 0.3 ATR below 0.618, target the leg high, 15-day time exit on 4h; published 4h profit factor 1.56 vs random 1.02 on 40 Binance perps (fees yes, funding and slippage no, survivorship); needs only OHLC.
2. **FR-GP** (Hedonist): golden pocket 0.618 to 0.65 after an impulse of at least 6%, first touch, stop under 0.786, target the prior high, compared with a random-in-uptrend control (published +0.80% net per trade vs -0.18%, n = 462 in one 84-day window); tests whether the edge is the impulse condition, not the level.
3. **FR-SMC** (Backtestd): 50% to 61.8% (or 70.5%) zone after change of character then break of structure, stop zone-top minus 0.25 ATR, target 1.0, 1.272 or 1.618 of the leg; the page publishes the full 432-version grid and every trade; its own verdict is no edge after costs.
4. **RN-ZONE / RN-CONTROL** (totrieu, FairHatch, BigBeluga): round-number levels against several offset-grid controls with a held/bounce definition; shows how much of any bounce rate is level-agnostic.
5. **PH-NEST-D1H1** (QuantPedia): daily-trend filter on an hourly entry; a plain, codable alternative to phi nesting; published BTC 2018 to 2025: Sharpe 0.33 to 0.80 with the filter (costs not stated, below buy and hold on return).

---

## Firecrawl log

Cap for the whole job: 60 credits (single-page `firecrawl_scrape` only; free tools first). Calls in this block (in order), with running total:

| # | Tool | URL | Reason | Result | Credits | Running total |
|---|---|---|---|---|---:|---:|
| 1 | firecrawl_scrape | https://stratbase.ai/en/blog/turtle-trading-strategy-modern | Full-read block 1 source #44 (seen only as a search excerpt) after the free routes (WebFetch, curl) failed | tool error SCRAPE_SSL_ERROR (certificate error); no content; credits not reported in the error, counted as 1 to stay safe; `skipTlsVerification` was NOT used (it would switch off certificate checking) | 1 (counted) | 1 |
| 2 | firecrawl_scrape | https://www.pumppill.org/learn/does-the-golden-zone-work-on-memecoins | Full-read the memecoin golden-zone page (search excerpt only) after the free routes (WebFetch, curl) failed | page returned Cloudflare "522 connection timed out" error text; no article content | 1 (reported) | 2 |
| 3 | firecrawl_scrape | https://stratmill.com/research/en/strategies/96e4427c-3c21-43a3-96d0-ebf71a880125 | Full-read a Stratmill strategy page (search excerpt only) after the free routes (WebFetch, curl) failed | page returned "Internal Server Error"; no content | 1 (reported) | 3 |

Total counted: **3 of 60 credits.** No retries (the three sites fail for every route, so another scrape would not help). No crawl, map, search, extract, agent, deep research or batch calls were made. All other pages (including the block 1 excerpt-only items listed in the errata file) were read with WebFetch, curl and pdftotext at no Firecrawl cost.

Not reached (site down on every route, Firecrawl tried once): the pumppill memecoin golden-zone article and the stratmill strategy page above. #34 is a search excerpt of a Stratmill hypotheses page and could not be re-read.

## Coverage notes and gaps

- Methods in this block: M-0019 to M-0026, M-0030, M-0031, M-0035 to M-0039, M-0120 (16 tested methods). M-0027 to M-0029 (queued) and M-0032 to M-0034 (descriptive only) were skipped by rule; Elliott and time-cycle material appears only where it gives a measured ratio or swing result for a tested method (#13, #14, #15).
- Excerpt-only in this block: #2, #23, #24 to #26, #31, #34, #38 (abstracts or search excerpts). Everything else numbered 1 to 37 was read in full (page or PDF text) or from the team's saved copy (#35 to #37).
- Not measured / not available: any measured, costs-included result for a phi-ratio spectral filter on crypto; any published result for Fibonacci retracement entries on weekly crypto bars; ten-year funding or liquidation history for the liquidation-condition variant (#4); Winter's critical power threshold and cepstrum coherence formula; historical Kraken spreads for 2017 to 2021.
- Overlap warning for the Backtester: #3, #4, #12 and #20 use Bybit, Binance or Kraken prices over partly the same 2024 to 2026 window as the team's holdouts, so agreement between them is not independent confirmation.
- Block 1 corrections from full reads done while preparing this block are in `2026-12-06-method-variants-block1-errata.md` (separate file so block 1's hash is unchanged).

**Next block starts at M-0040** (the next tested method after M-0039 in catalog order; confirm in the catalog before starting, because M-0040 onward was not opened in this job).
