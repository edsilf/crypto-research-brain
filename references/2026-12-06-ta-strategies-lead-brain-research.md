# Chart/technical-analysis strategies M-0125 to M-0141: public-source research (Lead Brain job, 2026-12-06)

Research only. No trades, no posts, no messages. Free tools only (WebSearch, WebFetch, curl on public pages). **Firecrawl credits used: 0 of the 40-credit cap** (log at the end). John J. Murphy's *Technical Analysis of the Financial Markets* is mentioned only by title, as one of the standard textbooks that other public pages cite; only public web pages were used.

Companion files already in `references/`: `2026-12-06-technical-analysis-strategies.md` (the names and short descriptions), `2026-12-06-ta-strategies-code-ready-rules.md` (code-ready rules and 60 earlier sources, "CR-S#" below), and the Overseer 3 review `raw/reviews/overseer-3/2026-12-06-researcher-variant-catalogs-review.md` (id `da2a346daed7846e`, "O3 review" below). This file adds, for each of the 17 methods: (1) a definition that only uses closed bars, (2) stop/exit/target conventions, (3) published evidence, (4) other ways it is run, (5) origin, and (6) practitioner tips kept apart from the evidence. Generated method pages and `ops/methods_entries.json` were not touched.

**Evidence tags.** TESTED = a backtest or study with numbers given (sample period stated where the source gives one). CLAIM = stated without data (or only a headline with no sample). SIM = a simulation, a screenshot, a hand-picked example or a vendor/platform demo. "Vendor" means the page also sells a tool. Where only a search excerpt was read, the source line says "excerpt only". Results from other people's data (Binance, Kraken, stocks, FX) are background, not results on the team's Coinbase/Kraken data and not net of the team's fees unless stated.

**Wording.** Everything below describes what sources say or what happened in their samples. None of it is a recommendation.

---

## Summary table

| Method | Real-time definition found? | Stop / exit rule found | Evidence level | Crypto (BTC/ETH) evidence |
|---|---|---|---|---|
| M-0125 Dow-style confirmation | Yes, as a rule built from closing-price pivots with a confirmation lag (no source gives a single published rule) | No stop in Dow's own writing; the opposite confirmation is the exit | TESTED for Hamilton's 1902–1929 editorial calls (stocks, positive risk-adjusted result); CLAIM for crypto | CLAIM only (TheDowTheory.com BTC/ETH write-ups, CR-S21 to S24); no numbers |
| M-0126 Failure swings (price) | Yes: lower high or higher low, trigger on a close through the swing point between | Beyond the failed peak/low; target = pattern height | CLAIM (one explainer; no numbers); closest tests are double top/bottom | None specific; nearest are the double top/bottom crypto rows (#25, #26) |
| M-0127 Support/resistance and role reversal | Yes: level = highest high or confirmed pivot as of the prior bar, zone in ATR, break = close beyond | Just beyond the level (TEP: level + 0.25 ATR, at least 1 ATR from entry); 2R target | TESTED (crypto and FX) | Yes: Godric BTC range trading −5.9%/yr since ETFs; 2,740 trades on 29 coins, 31% won; 158 BTC/ETH touches, 47% bounced |
| M-0128 Trendline bounce and break | Yes (CR rules, plus StockCharts validity rules) | Beyond the last opposite pivot plus buffer; line break; 1.5R to 2R | TESTED (crypto, several samples, mostly platform pages) | Yes (CR-S1 Godric daily BTC, CR-S9, CR-S10); not re-opened here |
| M-0129 Fan principle | Yes in words; each new line can only be drawn after the previous break and a new confirmed pivot | Not standardised; third-line break is itself the signal | TESTED on EURUSD only | None |
| M-0130 Slope / 45-degree lines | Partly: slope is measured in price-per-bar units (ATR or percent), because a visual angle depends on chart size | None given | CLAIM (opinion pages); no tests | None |
| M-0131 Trend channels | Yes for the regression channel when the fit is stored as of the prior bar; the Raff version and the CH-PAR "falls short of far line" test need a pivot-confirmation rewrite (section below) | Beyond the basic line; middle line; fixed 2 ATR in the CR rule | TESTED for regression channels (CR-S12 to S15); none for the fade arm | Yes for regression channels (CR sources, not re-opened); none for parallel-line fade |
| M-0132 1/3, 1/2, 2/3 retracements | Yes, if the swing endpoints are confirmed pivots | Beyond the next level or the swing origin | TESTED (distribution of pullback depth; level-attraction tests) | Yes: 11,156 retracements on 94 coins; 344 BTC/ETH pullbacks since 2017 |
| M-0133 Fibonacci 38/50/62 | Yes, same as above | Beyond the next level (usually the 61.8% or 78.6% line) | TESTED (several large studies; earlier M-0035/36/37 in team tests) | Yes: same studies, no attraction of price to the levels beyond neighbouring depths |
| M-0134 Speed resistance lines | Yes: from a confirmed low and high, lines at 1/3 and 2/3 of the vertical move | Break of the middle/outer line is the exit/target logic (StockCharts) | None found | None |
| M-0135 Internal trendlines | Only with a rule: close-based pivots or a stated spike filter; the by-eye version is drawn with hindsight | Same as trendline rules | None found for the internal version; close-based line break is TESTED (CR-S1) | Close-based version only (CR-S1) |
| M-0136 Reversal days and selling climaxes | Yes: bar rules use only the signal bar and prior bars; volume average excludes the signal bar | Signal-bar low, or a 2:1 reward-to-risk exit; 5-bar time exit in one crypto page | TESTED (6-market bench; crypto platform pages) | Yes: key reversal on daily crypto 43.1% rose in 10 bars vs 43.5% random; 2:1 trade hit 31.0% vs 34.3% |
| M-0137 Double tops and bottoms | Yes: confirmed when a close passes the middle peak/trough; pivots known only k bars late | A penny beyond the pattern extreme (Bulkowski); pattern-height target; 3%/3-day filter | TESTED (stocks, large; crypto, small) | Yes: daily crypto double bottom 389 cases, 2:1 trade hit 39.6% vs 27.0% random; double top 162 cases, 10.0% vs 9.6% |
| M-0138 Point-and-figure signals | Yes: box size and reversal count define it; the current column is unfinished until it reverses | Not standardised in free sources; price objectives by counts | TESTED (S&P futures 1990–98; BTC site simulation) | Yes (SIM-level): P&F double-top play on BTC +41.1%/yr vs hold +50.5% since 2014 |
| M-0139 Multi-timeframe / degrees of trend | Yes, if only the last closed higher-timeframe bar is used | None intrinsic | TESTED (MA-style filters) | Yes: BTC MA filter cut max drawdown from −76.6% to −52.2% (p 0.015 before multiple-test correction) |
| M-0140 Volume and open-interest confirmation | Yes, with the average excluding the signal bar and OI in coin units | None intrinsic | TESTED (several) | Yes: mixed. Breakout +9.15% vs +5.26% (10 perps); another 20,980-breakout study ran the other way |
| M-0141 Log-scale lines | Yes: fit and measure on ln(price) | Same as line rules | CLAIM/SIM (chart examples); no measured comparison | None measured |

**Methods where nothing useful on evidence was found:** M-0129 (crypto), M-0130, M-0134, M-0135 (internal version), M-0141 (no measured arithmetic-vs-log comparison). M-0126 has only a single explainer.

---

# Method sections

Format for each: **(1) Real-time definition**, **(2) Stops, exits, targets**, **(3) Evidence** (tagged), **(4) Other ways it is run**, **(5) Origin**, **(6) Practitioner tips** (kept separate; tips are what traders say, not evidence). Numbers in square brackets such as [#24] point to the numbered source list at the end. "CR-S#" and "B2#" point to the earlier files, whose pages were **not re-opened** in this job (figures are quoted as printed there; the O3 review spot-checked CR-S1, S4, S21, S26, S27 and S28).

Shared note on closed-bar definitions used below. A swing high is a bar whose high is the highest of the *k* bars on each side; it is only known after the *k*-th bar to its right has closed [#66 excerpt; CR "Shared definitions"]. On a Reddit thread about pivot code, one reply says many pivot implementations "reference future bars to decide where the pivot 'was'" and so produce "perfect-looking backtests but invalid" ones [#56]. The definitions below therefore say on which bar each level or signal first exists.

---

## M-0125 Dow-style confirmation (BTC with ETH)

**(1) Real-time definition.** Dow's own trend test uses closing prices of two related averages: an uptrend is considered in force until a lower low forms and the following decline takes out the previous low; a downtrend is considered in force until a higher low forms and the next advance passes the previous reaction high [#2]. A change of trend counts as confirmed when both averages do it, and the signal date is the later of the two [#2: in the 1998 example the transports made a reaction low on July 31 and the industrials confirmed two days later]. Dow and Hamilton wrote no numeric rule: StockCharts notes they "did not make specific references to trend lines" and that daily fluctuations were treated as unreliable [#2]. Brown, Goetzmann and Kumar classified Hamilton's *editorials* by hand (255 editorials, 1902–1929) and used a neural net to approximate his calls, which means no crisp published rule exists [#45]. A closed-bar version that fits the sources:
- state is "undetermined" until the first confirmed signal (the O3 review notes the start state was undefined in the earlier rule);
- a secondary reaction extreme is the most recent *confirmed* closing-price pivot (k bars late), or, for the ATR-zigzag alternative, a pivot that is known only on the bar where a reversal of at least the stated ATR multiple completes, never on the bar of the extreme itself;
- bull signal = on the close when the second of the two series closes above its own latest secondary-reaction high; mirror for bear.
Dow's secondary reactions are said to last from "a few weeks to a few months" and retrace one-third to two-thirds, 50% typical [#2]; Wikipedia gives 10 days to 3 months and 33–66% [#3].

**(2) Stops, exits, targets.** None in the Dow sources: the trend is "assumed valid until proved otherwise" and the opposite confirmation is the exit [#2]. The earlier rule file proposes a robustness variant with a 3 ATR disaster stop (a proposal, not from a source).

**(3) Evidence.**
- TESTED (US stocks): Hamilton's 1902–1929 Dow Theory calls produced "high Sharpe ratios and positive alphas" once risk was adjusted for; the paper reviews Cowles (1934), who had concluded the opposite [#45]. This is Hamilton's judgement in editorials, not a mechanical rule.
- CLAIM (crypto): newsletter write-ups of BTC/ETH confirmation, with three hand-picked cases and no counted false signals (CR-S21 to S24, as printed in the earlier file's DW-V1/V2).
- No source gives a measured result for a BTC-with-ETH confirmation rule (earlier file DW-V5).

**(4) Other ways it is run.** BTC with ETH, or with ETHE (the Grayscale trust) [CR-S24]; Hamilton-style "line" breakouts of a 2–3 week range (earlier file DW-V6); daily closes or weekly closes. Stocks use industrials and transports, with volume as a confirming statistic only [#2].

**(5) Origin.** Charles Dow developed it from late-19th-century market analysis and was part-owner and editor of the Wall Street Journal until his death in 1902; S.A. Nelson wrote a book on it and Hamilton refined it in Wall Street Journal editorials 1902–1929; Robert Rhea organised it in 1932 in *The Dow Theory* from 252 editorials by Dow (1900–1902) and Hamilton [#2; #52]. The term "Dow Theory" is credited to Nelson in the StockCharts text [#2]. Wikipedia adds that Dow himself did not advocate it as a trading strategy [#52].

**(6) Practitioner tips (not evidence).**
- StockCharts: a high-volume washout day "is not a buy signal, but rather an indication to monitor price action a little closer" [#2].
- A non-confirmation (one average makes a new high and the other does not) is described as "a warning sign" that does not change the trend by itself [#2].
- Crypto adaptation described on the Dow-theory newsletter pages: BTC with ETH as the pair, and a bull signal counted when both break their secondary-reaction highs [CR-S21, CR-S24]; crypto's short history is flagged by the author as making the read "preliminary" [CR-S24].

---

## M-0126 Failure swings (price)

**(1) Real-time definition.** Bearish price failure swing, as one explainer defines it: a high (point 1), a low (point 2), then a rally that stops below point 1 (point 3); it is complete when a candle on the working timeframe closes below point 2. The bullish version is the mirror: a higher low, then a close above the intervening high [#34]. On closed bars: points 1 and 3 are confirmed pivots (so the pattern is not known until k bars after point 3 and, in practice, the trigger is the first close below point 2, which can happen before or after point 3 is confirmed); the "failure" is visible only after price has turned from point 3. The same page says a failure swing needs time, "no less than 30%" of the duration of the preceding trend (a CLAIM with no data) [#34]. Note on naming: the better-known "failure swing" is an RSI/oscillator pattern attributed to J. Welles Wilder, which is a different thing [#35 excerpt].

**(2) Stops, exits, targets.** Not given in the explainer. The nearest standardised rules are the double-top ones (stop beyond the failed peak; target the pattern height projected from the trigger) [#7, #14]; a failed second peak is the same shape as a double top whose second peak is lower [#34].

**(3) Evidence.** CLAIM: the explainer says the pattern is found on "a good half of reversals" and gives a ">50% probability" claim for good ones, with no data [#34]. The closest tests are for double tops and bottoms (see M-0137), which include the case of a second peak slightly below the first: crypto daily double top 162 cases, 10-bar move down in 43.8% against 54.4% on random bars [#26]. No crypto test of this exact pattern was found.

**(4) Other ways it is run.** Any timeframe M1 to monthly in the explainer [#34]; strict (second peak must be lower) or tolerant (within a percentage of the first, as StockCharts allows 3% for double tops) [#7].

**(5) Origin.** No originator found in the pages read for the price-chart version; the idea sits inside Dow-style swing analysis (a failed new high followed by a lower low is the Dow downtrend test) [#2]. Wilder introduced the term for the RSI [#35 excerpt].

**(6) Practitioner tips.** The explainer says the shape of the move matters: a fast fall from point 1 to point 2, a slow rise to point 3, then a fast fall that closes under point 2 [#34].

---

## M-0127 Support and resistance, with role reversal

**(1) Real-time definition.** StockCharts: support is set at previous reaction lows and resistance at previous reaction highs; once broken, a support level "can turn into" resistance and the reverse; precise levels are hard to set, so levels are zones and brief poke-throughs happen [#4]. Closed-bar versions in the sources:
- Backtestd: resistance = highest price of the previous 20 days; a touch that closes back below is a *bounce*, a close above is a *break* [#32].
- Trading Education Platform (TEP): a level touched by at least 3 *confirmed* swings within 0.5 ATR of each other over the last 200 candles, then a candle that tests it and closes back away with a rejection wick [#31].
- Godric: "buy within 3% above support, sell near resistance" (range trading) and round-number breakouts [#30].
The level exists from the bar after its last anchor pivot is confirmed (k bars late). Role reversal is only usable after a close beyond the level, with the retest coming later.

**(2) Stops, exits, targets.** TEP's frozen rule: stop at the level plus 0.25 ATR and at least 1 ATR from entry; target 2R; time limit 60 four-hour candles [#31]. Bulkowski-style pattern stops sit a penny beyond the pattern extreme [#14]. Godric exits "near resistance" (not a fixed R) [#30].

**(3) Evidence.**
- TESTED, crypto: Godric, Kraken BTC/USD, data to 2026-10-31, before exchange fees (spread and slippage included): range trading −5.9% a year since the ETFs, −3.6% over five years, −5.1% since 2016, against holding +20.1%, +4.9%, +61.5%; 10 round trips a year; round-number breakouts +5.8%, −12.8%, +23.4% (19 round trips a year); weekly floor pivot +10.4%, +3.1%, +55.4% (30 round trips a year). The page says the range rule "trailed it in every period" [#30].
- TESTED, crypto: TEP, 2,740 trades on 29 coins, 4-hour candles, 2020-06-09 to 2026-09-20, costs 0.14% round trip plus funding: average −12.4% of risk per trade (95% range −18.3% to −6.2%), 31% won against 36% needed to break even; held-back last two years: 492 trades, −4.3% (range −19.5% to +10.5%) [#31]. TEP is a site that publishes pattern verdicts; the rules were written before results, per the page.
- TESTED, crypto, descriptive: Backtestd, 158 touches of a 20-day high on BTC and ETH: 47% closed back below (bounce), 53% closed above (break) [#32] (an educational video site; sample period not stated).
- TESTED, FX: Osler (New York Fed, 2000): published support/resistance levels from six firms, Jan 1996 to Mar 1998, on the mark, yen and pound; the Fed summary reports that the levels predicted intraday trend interruptions better than simulated levels, "effective" in the author's conclusion [#33, excerpt and summary only; numbers not read].

**(4) Other ways it is run.** Pivot levels (weekly floor pivot), round numbers, prior swing extremes, 20-day highs [#30, #32]; zone widths in ATR (TEP 0.5 ATR) or percent (Godric 3%) [#30, #31]; two-close confirmation of a role flip (earlier file, CR-S7 casoon).

**(5) Origin.** No single originator found. Early chart-pattern books such as Edwards and Magee, *Technical Analysis of Stock Trends* (1948), are the usual public reference for these ideas [#52]; the role-reversal idea is described in StockCharts [#4] without a named originator.

**(6) Practitioner tips (not evidence).**
- r/algotrading, "How do you detect support/resistance lines?" (2022-06-11): the poster wants to code a commodity-book breakout and asks whether a "proven working way" of locating levels exists "or if it is still matter of debate" [#57, post text only].
- Binance Academy (crypto education): trend-line and level validity improves with repeated touches; crypto volatility "may make trend lines break and redraw more frequently" [#17].
- Backtestd's own summary line: "A level is a place where something may happen, not a wall" [#32].

---

## M-0128 Trendline bounce and break

**(1) Real-time definition.** StockCharts: an uptrend line joins two or more successive higher lows, a downtrend line joins lower highs; two points draw it and a third confirms it; points should be reasonably spaced; steeper lines are less reliable; a break is "a warning" that should be validated with other tools such as horizontal levels or peak-and-trough analysis [#1]. Closed-bar rule in the earlier file: pivot k=5 on highs/lows, line through the two most recent confirmed pivot highs (or three touches), buy a close beyond the line by m ATR, enter next open (CR section A1). The line exists only after the second anchor pivot is confirmed (k bars late); a bar's close can break the line on the bar it is computed, and wicks do not count in the earlier rule.

**(2) Stops, exits, targets.** Earlier file: structure stop beyond the last opposite confirmed pivot plus 0.25 ATR (a proposal) or 2 ATR; exit on a close back through a rising line through the last two pivot lows, a 60-day cap (Godric), a first-anchor target, or fixed R (PickMyTrade 1.5R, Tori Trades 2R) [CR A1]. TEP's S&R rule uses the level plus 0.25 ATR and a 2R target [#31].

**(3) Evidence (all from the earlier file unless a [#] is given; not re-opened).**
- TESTED, crypto: Godric falling-line break on daily Kraken BTC (CR-S1): +35.7% a year since Jan 2024, +25.2% over five years, +39.3% since 2016 against hold +20.1%, +4.9%, +61.5%, before exchange fees; 70 trades 2016–2026; the same page's swing-window check (3 to 7 days) gave +10.8% to +26.2% since the ETFs, the 5-day setting was the best of five, and the page calls the result "looks like luck" territory. The O3 review confirmed these numbers (review da2a346daed7846e, row 26).
- TESTED, crypto, one year: QuaTick marketplace backtest 2025-11-01 to 2026-11-01: BTCUSDT 1h 54 trades −13.2%, profit factor 0.64; ETHUSDT 1h 18 trades −8.0% (CR-S9, vendor).
- TESTED, exploratory: Backtestify, Tori-Trades rules on BTCUSDT 4h: 18 trades, +2.6%, profit factor 1.22 (CR-S10; the report says too few trades to judge).
- SIM: PickMyTrade SOLUSDT 1h screenshot 118 trades, profit factor 1.55, window and costs not stated (CR-S8, vendor).

**(4) Other ways it is run.** Two-point versus three-touch lines; close versus wick breaks; two confirming closes; angle caps; log or arithmetic scale; daily, 4h, 1h (earlier file TL-V1 to V13). The Trendline Letter and similar pages describe waiting for a close "decisively" through the line and a retest as the more selective entry [#68, excerpt]. A simple long-horizon BTC rule on a finance site: "buy when the downtrend breaks, sell when the uptrend breaks" on log charts with a candle close needed [#20] (CLAIM, no numbers).

**(5) Origin.** Trend lines are treated in Edwards and Magee (1948), a standard early reference [#53]; StockCharts notes Dow and Hamilton "did not make specific references to trend lines" [#2].

**(6) Practitioner tips (not evidence).**
- StockCharts: semi-log scale makes highs and lows line up better on long trend lines; on AMZN (2000–2001) two false breaks above the downtrend line on the arithmetic chart did not appear on the semi-log chart [#1].
- StockCharts: "it is best not to force the issue" when lows or highs do not match up; a break "should serve merely as a warning" [#1].
- r/technicalanalysis, 2026-03-19: a poster waiting for a downtrend-line breakout hesitated to enter "because of the wicks, especially the long wick that moved back into the structure" [#55, post text only; 29 comments not read].
- Binance Academy: most analysts require at least three touch points; keep one scale for consistency; "technical analysis is inherently subjective" so two analysts can draw different lines [#17].

---

## M-0129 Fan principle

**(1) Real-time definition.** After the first trendline breaks, a flatter line is drawn from the *same origin* through the next pivot; when that breaks, a third, flatter still; a decisive break of the third line is read as the end of the move [#21, #22, #23]. On closed bars each line can only be drawn after (a) the previous line has been broken by a close and (b) a new pivot has been confirmed (k bars late); the origin is the confirmed extreme where the trend began. LuxAlgo notes the fan lines are "ordinary trendlines redrawn from real pivots", unlike fixed-angle fans [#22].

**(2) Stops, exits, targets.** No standard in the pages read. Nattrade's test used a stop and a target in R with a 96-candle time limit (H1) [#21]; the fan principle's own "signal" is the third-line break [#22, #23].

**(3) Evidence.**
- TESTED, FX (not crypto): Nattrade, EURUSD (bid), 2025-06-01 to 2026-09-25, entry at the close of the third-line break. H1: 315 trades, win rate 35.6% against 31.2% for random entries, target hit 26.3% against 29.5%, average −0.035R (random −0.082R), chance probability 4.6% on win rate; H4: 98 trades, 36.7% against 32.7%, average −0.042R. The page concludes a third-line break "has not been shown" to be a usable reversal signal; 11.4% of H1 trades ended at the time limit against 2.1% for random [#21].
- CLAIM/SIM: a Traders.com article walks through a three-fan example on the S&P 500, hand-picked [#23].
- No crypto test found.

**(4) Other ways it is run.** Rising fan under an uptrend or falling fan under a downtrend; a TradingSim page says the lines should originate at the same point and the third break is the one acted on [#70, excerpt only]. An IBKR/CMT Association author describes trends as often defined by "three successively steeper trendlines", the third parabolic, which is the same shape from the other side [#29].

**(5) Origin.** LuxAlgo calls it part of the classical trendline canon "preserved in the standard references", naming Murphy's book (by title) as the best-known modern statement [#22]. No dated originator found.

**(6) Practitioner tips (not evidence).** Role reversal on retests of each broken line is mentioned as part of the method [#22]; the origin anchor is described as the swing that began the trend [#22]; fan lines are noted as different from pre-set fans such as speed lines or Gann fans [#22].

---

## M-0130 Trendline slope and 45-degree lines

**(1) Real-time definition.** A visual angle depends on the chart's size and scale: StockCharts says "short and wide charts are less likely to have steep trend lines than long and narrow charts" [#1]. A real-time version therefore measures slope in price units per bar: ATR per bar, percent per bar, or ln(price) change per bar (the earlier file uses atan(slope per bar / ATR14), with ≤7.5° called flat; CR S6, number for the maximum angle not read). Point-and-figure charts have a built-in 45-degree line because boxes are square [#9].

**(2) Stops, exits, targets.** None attached to slope; it is a validity filter. StockCharts: as steepness increases "the validity of the support or resistance level decreases", and a steep line "is unlikely to offer a meaningful" level even with three valid points [#1].

**(3) Evidence.** None found. CLAIM only: StockCharts states steep lines are more likely to break [#1] without data. Gann angles (1×1 is 45 degrees) are described by Wikipedia as taught by W.D. Gann, with "legitimacy... seriously questioned" [#51]. The smart-lab article (CR-S6) codes a normalised angle and gives no performance.

**(4) Other ways it is run.** Chart-scale-independent angle in ATR units (CR-S6); P&F 45-degree lines on a 3-box chart [#9]; log scale versus arithmetic changes the apparent slope of the same line [#1].

**(5) Origin.** Gann angles from W.D. Gann (course dated 1935 in the Wikipedia summary) [#51]. The 45-degree "healthy trend" idea is attributed generally to classical charting; no dated originator found in the pages read.

**(6) Practitioner tips (not evidence).** StockCharts says the amount of data displayed and chart size affect the angle you see [#1].

---

## M-0131 Trend channels

**(1) Real-time definition.**
- Regression channel: OLS line through the last N closes, bands ±k standard deviations of the residuals; signal = close beyond the *previous* bar's band (earlier file CH-REG; Quant Arena, Phemex, Godric all use this family). The O3 review notes that a regression refit with later bars repaints, so the fit used on bar t must be the one computed with closes up to t−1 and stored.
- Raff regression channel (Gilbert Raff): linear regression through closes between two chosen points (a low and a high), with width set by the high or low furthest from the regression line; an uptrend reverses when price breaks below the channel extension [#50]. Because the width depends on the furthest extreme between the two anchors, it is only known after the anchors are confirmed.
- **CH-PAR "falls short of the far line" test (hindsight-free form).** The by-eye version ("price failed to reach the far line, so a reversal is coming") is only recognised after the turn. A closed-bar form that the sources' pieces support: at the bar when a confirmed pivot high (k bars late) is recognised, compute the far-line value *as drawn on the pivot bar*; the pivot "fell short" if its high is at least x ATR below that value. The trade or exit is then taken on the close of the confirmation bar, k bars after the extreme, so the lag cost is part of the rule. Alternatively use a close back through the middle line as the trigger (no pivot needed). No source gives a performance number for either (earlier file CH-V6 to V8).

**(2) Stops, exits, targets.** Regression break arm: exit on a close below the middle line (Godric) or inside the bands below the previous fitted endpoint (Quant Arena); optional 10% stop and 11% take-profit in one TradingView script (CR A2). Phemex bounce arm measured 5, 10 and 20 closes after the signal with no stop (CR-S12 as printed). Parallel-line trades: basic-line bounce with stop beyond the line; failure to reach the far line as a warning (StockCharts per the T0 file).

**(3) Evidence (earlier file numbers, not re-opened).** TESTED, crypto: Godric 20-day regression-channel break on daily BTC: +17.1% / +3.5% / +22.4% a year (since ETFs / five years / since 2016) against hold +20.1% / +4.9% / +61.5%, 138 trades, before exchange fees (CR-S1). Phemex: 22 perps, 435 signals, 51.4% higher 10 closes later against 46.3% of all days (CR-S12). Quant Arena TREND-14: five-year window ETH CAGR 6.1% against hold −19.3%, BTC 5.1% against −1.6%; beat buy-and-hold on 3 of 10 markets; no trading costs (CR-S13). SIM: a TradingView script screenshot with profit factor 4.8 and 2.6% drawdown, sizing and commission not stated (CR-S15). No measured result for parallel-line (basic line plus return line) channel rules.

**(4) Other ways it is run.** N = 20, 50, 100; k = 2 or 2.3; 8h or daily; break arm versus bounce arm; Raff extremes versus standard deviation bands [#50; CR A2].

**(5) Origin.** Channels as parallel lines are classical charting (Edwards and Magee, 1948, is the usual early reference [#53]); the Raff regression channel is credited to Gilbert Raff (no date in the StockCharts page) [#50].

**(6) Practitioner tips (not evidence).** Binance Academy: trend lines in crypto break and redraw more often because of volatility [#17]. StockCharts: Raff's channel is based on closing prices for the regression and the furthest high or low for the width [#50].

---

## M-0132 Classic percentage retracements (1/3, 1/2, 2/3)

**(1) Real-time definition.** Anchor on the last confirmed swing low and swing high (both pivots confirmed k bars after they occur); retracement depth at bar t = (high − current low or close) ÷ (high − low). The 1/3, 1/2 and 2/3 lines are known the moment the second anchor is confirmed. Dow-theory wording: secondary reactions retrace one-third to two-thirds, 50% typical [#2]; Wikipedia 33–66% [#3]; StockCharts uses 42% in its 1997 example [#2].

**(2) Stops, exits, targets.** The ampeld page says how deep pullbacks usually go "is worth knowing when you place a stop", and describes the usual use of the tool as stops placed just beyond the lines [#40]. StockCharts: retracement levels are "alert zones" and not hard reversal points; traders add candlesticks, patterns, oscillators or moving averages [#6].

**(3) Evidence (depth, then level attraction).**
- TESTED, 26 markets: ampeld, 22,400 swings. Share of swings where the pullback reached at least this depth before the trend resumed: 23.6% in 97%, 38.2% in 88%, 50% in 79%, 61.8% in 70%, 78.6% in 58% [#40]. This shows how deep pullbacks run; it does not show they stop at the lines.
- TESTED, crypto, daily: Provyan, 11,156 completed retracements on 94 coins, daily since 2017 (5,408 pullbacks after a rise, 5,748 bounces after a fall). Share of endings within 2 points of each level: 23.6% 31%, 38.2% 32%, 50% 33%, 61.8% 34%, 78.6% 33%, against about 33% expected from neighbouring strips; the page says none of the levels attracted more endings than prices beside it [#39].
- TESTED, 15 markets × 4 timeframes: Turnmarks, 26,482 pullbacks measured on the half of each market's history the model never saw; ratio of endings at a level to the same-width neighbouring strips 0.99 (38.2%), 0.93 (50%), 1.02 (61.8%) [#38].
- TESTED, BTC/ETH: AlgoSys, 344 pullbacks since 2017 (Binance daily): pullbacks ended at the three Fibonacci levels about as often as at nearby control levels, and price reacted to them no better than to controls [#41].
- All four are site-run studies (not peer reviewed). Provyan, Turnmarks and AlgoSys reach the same shape of result.

**(4) Other ways it is run.** Swing definitions by zigzag percentage (a DailyWiz test of BTC/USDT 4h used an 8% zigzag on closes [#71, excerpt only]) or by fractal pivots; levels as zones (± 1 to 2 points) or exact lines.

**(5) Origin.** Dow and Hamilton's secondary-reaction observation (1/3 to 2/3, 50% typical) [#2, #3]. StockCharts notes the 50% line in Fibonacci tools "stems from Dow Theory", not from the Fibonacci numbers [#6].

**(6) Practitioner tips (not evidence).**
- r/Trading (2025-03-26, one reply): "Of course most continuations happen from support between 30 and 65 percent. Of course 60 to 65 is going to look like a good buy" [#60]. This is a reply's opinion that matches the depth-distribution result above.
- r/BitcoinMarkets (2014-04-13, one reply, 14 points): retracement levels as "dressing up guesses to look like evidence-based predictions" [#59] (opinion).

---

## M-0133 Fibonacci retracements (38 / 50 / 62)

**(1) Real-time definition.** Same anchor logic as M-0132: confirmed swing low L and high H; level = H − r × (H − L) for r = 0.382, 0.5, 0.618 (23.6% and 78.6% also plotted) [#6, #41]. Because the swing endpoints are pivots, the lines exist from the bar when the later pivot is confirmed.

**(2) Stops, exits, targets.** StockCharts: "alert zones" confirmed with other tools [#6]; ampeld: the usual use is stops just beyond the lines [#40]. Earlier team tests of the 61.8% bounce are M-0035/36/37 (did not pass, per the T0 file).

**(3) Evidence.** The four studies in M-0132 [#38, #39, #40, #41] cover Fibonacci levels directly: no more attraction than neighbouring depths and no better resumption of the trend at a level than just short of it (Turnmarks table: at 38.2%, 83.9% resumed at the level, 88.0% just short, 83.7% just past) [#38]. Provyan's "if you waited at the level" table shows deeper levels stop more pullbacks only because fewer pullbacks remain to pass through them; Fibonacci levels stop 1.2% to 18.1% of those reaching them against 2.3% to 24.7% for plain levels in the same table [#39]. Stocks: an OrderBlock page reports 160 Dow 30, DAX 30 and Nasdaq 100 stocks, January 1968 to March 2019, with a bounce probability of 49.08% for exact levels, but the excerpt is cut off and does not show which level or what the comparison is [#72, excerpt only]. TESTED crypto in the team's own data is in the M-0035/36/37 pages, not re-run here.

**(4) Other ways it is run.** "Golden pocket" between 0.618 and about 0.65 (named on Phemex and reddit threads; excerpt only), zones instead of lines, extensions (1.618) for targets [#41], and combination with candlesticks or oscillators [#6].

**(5) Origin.** Leonardo of Pisa (Liber abaci, 1202) for the sequence; R.N. Elliott's Educational Bulletin of 1 October 1940 linked the Fibonacci series to market waves [#41]. The 61.8% and 38.2% ratios are derived from the sequence, 23.6% likewise, 50% from Dow [#6].

**(6) Practitioner tips (not evidence).**
- r/CryptoCurrency (2023): "Sometimes yes, especially the golden pocket... If you apply the fib you often can see how the price bounces off the golden pocket (until it doesn't). but you should never rely on only 1 single indicator" [#58, one top comment].
- r/technicalanalysis (2024-08-15): a reply says "I was taught to NEVER use Fibonacci with log-scale charts" because the sequence already scales, citing Constance Brown, *Fibonacci Analysis* [#19]. Others in the same thread use log for long-term overviews only.

---

## M-0134 Speed resistance lines

**(1) Real-time definition.** From a confirmed swing low to a confirmed swing high (or high to low), lines are drawn from the start of the move through the 1/3 and 2/3 points of the vertical range: in a downtrend, 2/3 point = High − (High − Low) × 0.667 and 1/3 point = High − (High − Low) × 0.333; mirrored for an uptrend [#5]. The lines exist once both anchors are confirmed.

**(2) Stops, exits, targets.** StockCharts: used like ordinary trend lines; in an uptrend a break below the middle line targets the lower/inner line, and a break through the outer line indicates a reversal; a break above the middle line targets the upper line [#5].

**(3) Evidence.** None found (neither tested nor claimed with numbers in the pages read).

**(4) Other ways it is run.** Same lines applied from a pivot to the next pivot, uptrend and downtrend versions [#5]; related fixed-angle tools are Fibonacci fans and Gann fans [#22].

**(5) Origin.** Edson Gould, a market technician who became well known for market calls in the 1960s and 1970s [#5].

**(6) Practitioner tips.** None found on Reddit or the finance sites searched.

---

## M-0135 Internal trendlines

**(1) Real-time definition.** StockCharts: internal trend lines "ignore price spikes to a reasonable degree"; examples draw the S&P 500 line through lows from July 1996, Sep 1998 and Oct 1998 that StockCharts says "were formed with selling culminations", or use price clusters instead of spikes (KO 1998–2000) [#1]. Both are drawn after the fact and by eye, so they carry hindsight. A closed-bar version has to state the spike filter in advance: close-based pivots (as in Godric's trendline test, which uses closing prices [CR-S1]), or a rule such as "ignore a pivot whose range exceeds x ATR".

**(2) Stops, exits, targets.** Same as trendline rules (M-0128). StockCharts adds that a trend line break "should serve merely as a warning" [#1].

**(3) Evidence.** None found for the internal-line version. The close-based trendline test is the nearest (M-0128, CR-S1).

**(4) Other ways it is run.** Lines through closes only; lines through price clusters; a line fitted through all swing points (regression), which is a different method (M-0131).

**(5) Origin.** Described in StockCharts' trend-line article; no originator named. The same page lists Greg Morris, "On Trendlines", as additional reading [#1].

**(6) Practitioner tips.** StockCharts: if highs or lows are out of line, the angle too steep or the points too close together, one or two points can be ignored to form a fitted trend line; with volatility, prices "can overreact and produce spikes that distort the highs and lows" [#1].

---

## M-0136 Reversal days and selling climaxes

**(1) Real-time definition.** Bar rules use only the signal bar and bars before it, so they are closed-bar by construction if the volume average excludes the signal bar. Versions found:
- Key reversal bar (PatternsWizard code): bullish = an outside bar (higher high and lower low than the previous bar) that makes the lowest low of the previous 10 bars, is at least as wide as their average, and closes above the previous two closes; bearish is the mirror [#24].
- Capitulation (ChartCrypto): RSI(14) below 32, volume at least 50% above the 20-bar average, close in the upper half of the bar's range; fills at the next bar's open [#49].
- Volume climax (MarginPad): close below open, volume above 3 × SMA(20) of volume, RSI(14) below 35, leave after 5 bars at most [#48]. The page does not say whether the SMA includes the signal bar; two other volume studies state the average as the *previous* 20 bars [#36 (median of previous 20 bars), #37 (previous 20 days)].
- Wyckoff selling climax (SC): wide-range bar on heavy volume after a prolonged decline, followed by an automatic rally (AR) and a secondary test (ST) of the climax area [#27]. SC, AR and ST are labels given after the sequence is visible, so the sequence itself has to be coded as separate closed-bar events; the SC bar can be known on its close only as "a climax candidate".

**(2) Stops, exits, targets.** PatternsWizard: a 2:1 reward-to-risk trade as the benchmark (the page draws entry, stop loss and 2:1 target on the median pattern shape; the stop-placement details were not read in full) [#24]. MarginPad: 5-bar time exit, no stop stated [#48]. ChartCrypto: exit when RSI rises above 50 or price undercuts the prior 10-bar low (thesis failed) [#49]. Earlier file: stop below the signal bar's low (a proposal), 5/10/20-day holds [CR A5].

**(3) Evidence.**
- TESTED, 6 markets: PatternsWizard, bullish key reversal bar, 23,281 daily occurrences across 2,216 assets (stocks, crypto, forex, ETFs, indices, commodities), data updated 2026-11-23. Share moving the expected way 10 bars later: all markets 54.0% against 53.2% on random bars; **crypto 43.1% against 43.5%**; 2:1 trade hit its target: all markets 36.0% against random dates, **crypto 31.0% against 34.3%**. On crypto 4-hour bars the page rates the bullish version +0.11R, "not proven". Volume above 1.5 × the 20-day average reached the 2:1 target 36.8% of the time against 39.3% on normal volume (bull) and 26.0% against 28.1% (bear); the page says no market or timeframe passed its multiple-testing correction in the expected direction [#24].
- TESTED, platform page (vendor), crypto daily: MarginPad volume-climax rule: +23.9% return over the page's sample against holding +622%, Sharpe 0.56, max drawdown −6.5%, win rate 74.5%, 110 trades; stocks −3.8% on 59 trades, win rate 32.2%; results to 2026-11-15, sample start date not stated [#48].
- CLAIM: ChartCrypto states "roughly 10-15 entries per 1000 daily bars on majors" for its three-condition rule [#49]; no results on the page.
- TESTED, futures (excerpt only): a platform reports NQ futures 15-minute key reversal bars, 805 trades 2024-10-08 to 2026-10-07, 35.7% won, −1,541.75 points before commission and slippage [#69].
- Earlier file (not re-opened): rlxbt "BTC 1H Capitulation Bottom Reversal" listed as rejected (CR-S30, excerpt only); Stratmill volume-climax pages unread (CR-S29).

**(4) Other ways it is run.** Key reversal versus outside-day close above the prior high; N-day low windows of 10, 20 or 60; close in top third or upper half of the range; RSI filters of 30, 32, 35; daily UTC close versus a New York 17:00 close (earlier file); hold 5/10/20 bars or exit on an RSI cross [#24, #48, #49; CR A5].

**(5) Origin.** Selling-climax concept: Richard D. Wyckoff, who founded a school in the 1930s that became the Stock Market Institute [#27]; the buying/selling climax sequence (PD, SC, jurisdiction, AR, ST) is laid out in a CMT Association article on IBKR Campus [#29]. Dow-theory texts also mention high-volume washout days at lows [#2]. No originator found for the "key reversal day" label.

**(6) Practitioner tips (not evidence).**
- IBKR/CMT Association: climaxes "typically occur in extremely extended markets that have trended a long while", often with extreme sentiment and oscillator readings; "very few patterns set up as they would in textbooks" [#29].
- r/Daytrading, "Capitulation": a reply describes capitulation as the point where the market "closes their positions en masse to end the torture", after which "there are finally no more sellers" [#61, one top comment, excerpt].
- r/Daytrading (2025-09-01, 12 points): a reply says volume bars coloured to candles "can be misleading because every candle is full of buys and sells"; what matters is "the price the volume happens at" [#62, excerpt].
- ChartCrypto's reasoning for the close-in-the-upper-half condition: a bar can be oversold on huge volume and still close on its lows [#49].

---

## M-0137 Double tops and double bottoms

**(1) Real-time definition.** StockCharts: two roughly equal peaks (a peak within 3% of the previous high is described as adequate), one to three months apart as the norm, with a trough between that declined at least 10%; the pattern is complete only when support at the lowest point between the peaks breaks, ideally on expanding volume; price and time filters (3% beyond support, or holding for three days) are mentioned [#7]. Bulkowski: a double bottom is confirmed once price closes above the peak between the two valleys; the rise between bottoms should measure at least 10%; bottoms within about 0% to 4% of each other, usually 2 to 7 weeks apart (median 23 days) [#14]. PatternsWizard's code: second trough within 10% of the pattern height of the first, at least 3 ATR tall, at least 3 bars between swing points, a prior decline, and a close above the peak within half the pattern duration [#25]. On closed bars the second trough is only a candidate; the first bar on which the pattern exists is the close that passes the middle peak, so the signal never uses pivots that need later bars to confirm (the neckline break is itself the confirmation).

**(2) Stops, exits, targets.** Bulkowski's studies put the stop a penny below the lower of the two bottoms, with the target the pattern height measured from the break [#15, #16]; StockCharts: target = distance from the support break to the peak, projected [#7]. PatternsWizard uses a 2:1 reward-to-risk benchmark [#25].

**(3) Evidence.**
- TESTED, stocks (Bulkowski, bull-market "perfect trades"): Eve & Adam double bottom, 759 perfect trades: break-even failure rate 12%, average rise 42%, throwback rate 67%, 72% meet the price target [#14]; Adam & Adam 16% / 39%, Adam & Eve 12% / 43% (1,020), Eve & Eve 12% / 50% (952) per a secondary summary [#15]. Bulkowski says "perfect trades" and an average rise measured to the ultimate high mean the chance of duplicating such a rise "is probably zero" [#73]. Pattern-pair trading rules on 495 stocks (July 1991 to April 2021, 11,954 trades, no fees, penny-below-bottom stop): one pairing (exit on a broadening-bottom breakout) won 29% of 160 trades with an average +31%; removing the stop raised that to +70% per trade [#16].
- TESTED, 6 markets (PatternsWizard, code-detected, no hand-picking): double bottom, 6,422 daily occurrences: 10-bar move −0.15% versus the market ("too close to call"); the textbook target was reached 61.6% of the time against 60.4% on random dates; the 2:1 trade hit 21.0% against 22.2% on random dates. **Crypto, daily: 389 occurrences, 51.8% rose over 10 bars against 45.1% on random bars; 2:1 trade hit 39.6% against 27.0%**, about +0.4R per trade on the page's headline box ("not proven"; the page's cost treatment for that figure was not confirmed). Crypto 4-hour: 2,337 occurrences, 44.2% against 47.4%; 2:1 22.6% against 22.1% [#25].
- TESTED, 6 markets (PatternsWizard): double top, 7,951 daily occurrences, "too close to call" (−0.03% versus the market). **Crypto, daily: 162 occurrences (70 on the page's second count), 43.8% moved down over 10 bars against 54.4% on random bars; 2:1 trade hit 10.0% against 9.6%**, −0.10R. Crypto 4-hour: 1,584 occurrences, 49.4% against 51.9% [#26].
- The crypto daily double-bottom cell has 389 occurrences across many coins and the page treats it as not proven; the double top cell has 162.

**(4) Other ways it is run.** Eve/Adam bottom shapes [#14]; within 3% (StockCharts), 0–4% (Bulkowski) or 10% of height (PatternsWizard) for equal peaks; confirmation by close, by 3% price filter, by a three-day time filter, or by a retest of the neckline [#7, #67 excerpt]; triple tops/bottoms and head-and-shoulders as relatives (StockCharts list) [#8 context].

**(5) Origin.** Edwards and Magee, *Technical Analysis of Stock Trends* (1948), described as a seminal work on trend analysis and chart patterns [#52]; Bulkowski's *Encyclopedia of Chart Patterns* (3rd ed.) supplies the statistics [#14].

**(6) Practitioner tips (not evidence).**
- StockCharts: "Perhaps the most important aspect... is to avoid jumping the gun. Wait for support to be broken with an expansion of volume"; a trough decline under 10% may not show real selling pressure [#7].
- A crypto education page describes the "ideal volume signature" as heavy volume on the first trough, lighter volume on the second, and a sharp expansion on the neckline break, and calls a false neckline break "the most common failure mode", typically on low volume [#67, excerpt only; vendor blog].
- r/Daytrading beginners' guide thread: double bottoms described as "quite reliable" (CLAIM, excerpt only) [#74].

---

## M-0138 Point-and-figure signals

**(1) Real-time definition.** X columns for rising prices and O columns for falling prices; a new column starts only when price reverses by the reversal count (usually 3 boxes); time is ignored [#8, #9]. Signal definitions in the sources: bullish double-top breakout = the current X column rises at least one box above the top of the previous X column; bearish double-bottom breakdown = the current O column falls at least one box below the previous O column [#12]. The chart construction matters for closed-bar use: the rightmost column is unfinished until a reversal prints [#11]; the "high-low" method uses daily highs and lows, so a box can fill intraday; BeThePuck acts on the close of the day the box fills [#12]. Box size can be fixed dollars, a percentage (BeThePuck 2%; vike.io's BTC box at 3.88% of the close) or ATR-based (an ATR(20) box of $363 made BTC's history before 2017 vanish from the chart) [#11, #12, #13]. A 3-box reversal on BTC means "nearly 12% of price committed before the chart will concede that the trend changed" at a 3.88% box [#11].

**(2) Stops, exits, targets.** No standard stop in the free sources read; BeThePuck exits on the opposite signal (double-bottom breakdown) and sits in T-bills between [#12]. Price objectives come from counts: StockCharts lists a breakout-and-reversal method plus vertical and horizontal count methods [#8].

**(3) Evidence.**
- TESTED, S&P 500 futures 1990–1998: Anderson and Faff, eight objective P&F rules, ultra-high-frequency data, 3/4/5-box reversals at two box sizes (the table's "$100PPB" and "$200PPB" columns); results "mixed" in significance after bootstrapping; profits generated before costs, with several rules turning negative after a $100-per-trade cost (for example one rule's 3-box, "$100PPB" column: gross +1,463,200, net −364,600 on 18,278 trades) [#10].
- TESTED/SIM, BTC (site simulation, vendor-style): BeThePuck, P&F double-top breakout with 2% boxes and a 3-box reversal, after costs: since 2014 +41.1% a year against hold +50.5%; last five years +3.3% against +1.2%; worst drawdown −73.8% against −83.4%; 13.2 switches a year; right on 63 of 161 closed calls (39%) [#12]. The page itself cites a 155-year stock study finding no significant edge for moving-average timing in the second half of the record [#12].
- CLAIM: horizontal-count targets of $233,291 to $454,619 for BTC on a 10% box, 3-box chart, written in October 2020 [#13]; outcome not checked here.

**(4) Other ways it is run.** Box size by ATR, percent or fixed table (Dorsey's classic box table is mentioned) [#12, #13]; 1-box, 3-box or 5-box reversal (a vike.io example shows the same 60 candles as 8, 5 or 1 columns for 1, 3 or 5 boxes) [#11]; 45-degree trend lines on square-box charts [#9]; patterns such as catapults, triangles and traps [#8].

**(5) Origin.** Price recording in columns developed from "fluctuation charts"; the first book devoted to P&F was by Victor de Villiers (1933), Chartcraft popularised it in the 1940s and A.W. Cohen wrote on the three-point reversal method in 1947 [#9]; BeThePuck credits A.W. Cohen and Thomas J. Dorsey for its play [#12].

**(6) Practitioner tips (not evidence).** Vike.io: "the parameters are the strategy"; any result quoted off a P&F chart is "a result about its box and its reversal count first" and a tall X column "is a record of what already happened rather than a forecast" [#11]. Charts For Freedom (BTC): "I will always default to the log scale on Bitcoin and equivalent charts"; an ATR-sized box hides old history [#13].

---

## M-0139 Multi-timeframe and degrees of trend

**(1) Real-time definition.** The filter is read from the last *closed* higher-timeframe bar only. Public pages describe the main leak: joining daily to intraday data by date lets every 15-minute bar "see that day's daily close, which will not exist until the day ends"; with the filter aligned to when the information existed, "the same strategy loses money" in the example [#65, excerpt]. An r/algotrading thread raises the same point for weekly bias: "are you looking at the full current week from your candle data but it's only Monday" [#63, excerpt]. Because crypto trades 24/7, the week boundary is a choice (for example Monday 00:00 UTC) that the definition has to state; this is an observation of this file, not from a source.

**(2) Stops, exits, targets.** None intrinsic; the filter gates another rule. In Elder's design the first screen is a trend indicator on the largest timeframe (for example a simple moving average), the second an oscillator such as stochastic, and the third a support/resistance entry point [#54].

**(3) Evidence.**
- TESTED, crypto (site-run, nulls and multiple-testing): PyraTime, long/cash with 10 bps per flip, nine years of BTC/ETH/BNB/XRP/ADA daily plus S&P 500, DJI, SPY and gold. On BTC: a 150-day average filter cut max drawdown from −76.6% to −52.2% (the filter's rotated-timing null averaged −70.8%; p = 0.015); a 50-day average earned Sharpe 1.05 against buy-and-hold's 0.69 (null 0.47; p = 0.020). Across 30 comparisons, 2 were at p ≤ 0.05 (about 1.5 expected by chance) and none survived Benjamini-Hochberg correction. On equities and gold the filter lost to holding (S&P 500 Sharpe 0.47 against 0.57) [#44].
- Earlier file (excerpt-only, not re-opened): weekly-gated daily BTC pages (CR-S16, S17; Stratmill site errors), FMZ weekly 20-EMA filter (CR-S18), Bull Market Support Band (CR-S19). B2#32 QuantPedia and B2#33 Mr.Chief multi-timeframe sources were listed in the earlier file; a fresh fetch of the QuantPedia page returned 404.

**(4) Other ways it is run.** Weekly trend (20-week SMA or EMA) gating a daily rule; 200-day SMA regime on daily; Elder's weekly, daily and 4-hour or 1-hour screens [#54]; primary/secondary/near-term "degrees" of trend in Dow's wording [#2].

**(5) Origin.** Dow's primary, secondary and daily movements [#2]; Elder's Triple Screen, first presented in 1986 in *Futures* magazine [#54].

**(6) Practitioner tips (not evidence).** r/Daytrading (2025-09-03, 69 points, 65 comments): a poster notes "very few" people in the sub reference timeframes above the daily [#64, post text only]. DailyForex's Elder summary: for a long-term trader the first screen is the weekly chart, the second the daily and the third a 4-hour or 1-hour chart [#54].

---

## M-0140 Volume and open-interest confirmation

**(1) Real-time definition.** Volume of the closed signal bar compared with an average that excludes it (comparand: median of the previous 20 bars, high = above 1.5×; AlgoSys: signal-day USDT turnover divided by the average of the previous 20 days) [#36, #37]. Open interest: use coin-denominated changes over closed intervals; a dollar-denominated change already contains the price move, which makes the test circular [#43]. Daily or hourly OI snapshots are aligned to the closed bar; Coinbase volume is single-venue (earlier file).

**(2) Stops, exits, targets.** None intrinsic.

**(3) Evidence (crypto).**
- TESTED: comparand, 10 Binance perps (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, BNB, TRX), Sept 2019 (or listing) to 2026-10-19, daily 20-bar-high breakouts: on volume above 1.5 × median, average move over the next 10 days +9.15% (844 cases) against +5.26% (567 cases) on normal volume; medians +2.47% and +1.06%; the page says a few huge runs lift the averages and that it did not measure whether high-volume breakouts fail less often [#36].
- TESTED: AlgoSys, 514 Binance perps, daily, 2024-12-01 to 2026-12-01, 20,980 breakouts above the 20-day closing high: the heavier the breakout-day volume, the lower the median change over the next 7 days: under 1× usual −1.6%, 2–3× −3.5%, 5× or more −7.6% (any day −2.4%); after 30 days under 1× −7.1% and 5× or more −16.6% (any day −8.6%). High-volume breakouts closed back under the level within a week less often (56.6% at 5× or more against 73.6% under 1×), but only because they had moved further from the level; the page says altcoins mostly fell in both years and the coin list is today's Binance list, so delisted coins are missing [#37].
- TESTED: MarketTrace, 136,000 hours of Binance BTC/ETH/SOL (2020/2021 to 2026-09-15), four price-and-OI combinations: price continued in the same direction 43% to 53% of the time; after a long buildup BTC kept rising over 72 hours in 51.9% of episodes against 52.5% after a short-covering rally [#43].
- TESTED: Godric, Bybit BTC open interest from July 2020: after the tenth of days with the biggest 30-day OI rise (227 days) the median next-30-day change was +3.8% (higher 56% of the time) against +1.6% after any day (55%); after the biggest OI fall +1.9% (56%) [#42].
- TESTED, 6 markets: high-volume key reversal bars did slightly worse, not better, than normal-volume ones (see M-0136) [#24].

**(4) Other ways it is run.** Volume multiple m from 1.5× to 5×; median versus mean average; on-balance volume (OBV) and its divergences [#28]; price-and-OI four-cell tables (long buildup, short covering, short buildup, long unwinding) [#43]; CME premium-and-OI in a K33 article (search excerpt only: BTC averaged +0.65% the next day after a day of rising premium and OI on CME) [not opened].

**(5) Origin.** Dow: volume as a confirming statistic only [#2]; Wyckoff: effort versus result, with volume on the supply/demand balance [#27]; Joe Granville introduced OBV in *Granville's New Key to Stock Market Profits* (1963), on the theory that volume precedes price [#28]. Open-interest confirmation is taught in futures courses; MarketTrace quotes CME's course: increasing OI is typically a confirmation of the trend [#43].

**(6) Practitioner tips (not evidence).** Binance Academy: rising price on declining volume may signal a weakening trend, and strong volume on a trend-line breakout may suggest the move is more likely to continue [#17]. MarketTrace lists what common guides say about each OI cell and notes the tables "turn a description of who did what into a forecast" without a test [#43]. The r/Daytrading volume reply is in M-0136 [#62].

---

## M-0141 Logarithmic-scale trendlines

**(1) Real-time definition.** Fit and measure on ln(price): a straight line on a semi-log chart is a constant percentage growth rate; channel widths and tolerances are percentages; ATR tolerances are expressed as ATR ÷ price at the anchor (the earlier file's `scale` switch). StockCharts: semi-log "displays incremental values in percentage terms" and high and low points "appear to line up better" on long-term lines or after large price changes [#1]. The scale is chosen in advance, so there is no hindsight in the choice itself.

**(2) Stops, exits, targets.** Same as the line rules (M-0128, M-0131).

**(3) Evidence.** None measured (no comparison of break signals on arithmetic versus log lines for BTC/ETH found). SIM: StockCharts examples: on AMZN (weekly, 2000–2001) two false breaks above a downtrend line on the arithmetic scale did not occur on the semi-log scale (the stock lost 60% of its value three times); on EMC three arithmetic lines were needed where one semi-log line fit [#1]. Hand-picked examples, not a sample.

**(4) Other ways it is run.** Log for daily and weekly bars, arithmetic for intraday (earlier file default); both overlays at once (a Reddit reply, below); arithmetic only with Fibonacci tools (another reply) [#18, #19].

**(5) Origin.** No originator found; semi-log scaling is a standard chart setting described by StockCharts and Binance Academy [#1, #17].

**(6) Practitioner tips (not evidence).**
- r/technicalanalysis (2023-02-07), "Trendlines on log charts or normal charts?": "Always on log chart my friend"; "Both is ideal. That way you are ahead of the price action (when there's a break in a linear chart you have the first signal and vice versa)"; "You do not really need a log chart on lower timeframes"; "Daily over years and higher time frames better to use log I think" [#18].
- r/technicalanalysis (2024-08-15), "linear vs log charts": "Logarithmic counts the moove in price in % while the linear in $... LOG will be more acurate" with high volatility; another reply: "price going from 10-1000 definitely requires log scale, while price that's gone from 200-400 doesn't"; and "I was taught to NEVER use Fibonacci with log-scale charts" (Constance Brown) [#19].
- Binance Academy: semi-log "is generally more useful for assets that have experienced large price swings over longer periods, such as cryptocurrencies"; arithmetic suits short timeframes; consistency in scale choice helps compare charts [#17].
- A personal-finance site draws its BTC long-term trendline on log scale "to focus on percentage changes" [#20].

---

# Hindsight-free forms of the rules the O3 review shrank (DOW-CONF, CH-PAR fade, WY-D, VR-SC)

Each row says when the signal first exists using only closed bars, and what stop the sources attach. These are descriptions assembled from the sources above; the earlier code-ready file still holds the rule parameters, and every parameter here would be a counted trial in any prereg.

| Rule | O3 concern | Closed-bar form found in or built from sources | Stop / exit in sources | Evidence |
|---|---|---|---|---|
| DOW-CONF (M-0125) ATR-zigzag alternative and start state | Zigzag pivots repaint; start state undefined | A zigzag pivot exists only on the bar where the reversal of m ATR completes (it is labelled with that bar's date, not the extreme's); start state "undetermined" until the first confirmed signal; fractal-pivot version labels a pivot k bars late [#2, #45, #56 for the repaint point] | None in Dow sources; opposite confirmation exits [#2] | CLAIM (crypto), TESTED for Hamilton's calls (stocks) [#45] |
| CH-PAR fade arm (M-0131) | "Failure to reach the far line" is known only after a turn | Evaluate at the bar when a pivot is confirmed (k bars late): far-line value as drawn on the pivot bar versus the pivot extreme; or trigger on a close back through the middle line; the Raff width needs both anchors confirmed [#50] | Beyond the basic line plus buffer; or close back through the line (earlier file) | None measured |
| CH-REG (M-0131) | Refit with later bars repaints | Store the fit computed on closes up to t−1 and compare the close at t with that stored band [CR A2; O3 review item 3] | Middle line, fitted endpoint or 2 ATR (earlier file) | TESTED (CR-S1, S12, S13) |
| WY-D spring (idea-level B7; relates to M-0136/0137) | "Bottom of the range" undefined; true low inside the last 6 bars is unconfirmed | Range = highest high and lowest low of the previous N bars *ending the bar before the signal* (Hedonist uses a 96-bar range no wider than 5%; Backtesting Arena a 20-bar range with a 6-bar confirmed pivot low at its bottom); spring bar undercuts the range low (Hedonist: low within 1% below it) and closes back above it; entry at that close, never at the low [#46, #47]. Wyckoff phases A–E, SC, AR and ST are labels given in hindsight; the tutorial itself lists them as events seen after the fact [#27] | Hedonist: stop under the spring wick, 2R target, 12-hour cap [#46] | TESTED, crypto: Hedonist n = 2,058, 33% won, mean net −0.21% per trade, profit factor 0.59, t = −10.5 [#46]; Backtesting Arena: 10 coins, daily, listing to 2026-06-30, 332 events, price after a spring did 1.18% worse than an average bar over 5 days (bootstrap interval −2.26% to −0.10%), −1.06% over 10 days, −0.86% over 20 days (interval crosses zero); an RSI-cross placebo showed no difference; no result survived the deflated-Sharpe correction across 12 tests [#47] |
| VR-SC (M-0136) | Average may include the signal bar; absorption proxy peak undefined | Volume average over the 20 bars *before* the signal bar (comparand median, AlgoSys 20-day average) [#36, #37]; the MarginPad page does not state whether its SMA(20) includes the signal bar [#48]; the "peak" for any pullback measure is a pivot confirmed k bars late | Signal-bar low; prior 10-bar low (ChartCrypto); 5-bar time exit (MarginPad); 2:1 benchmark (PatternsWizard) [#24, #48, #49] | TESTED, crypto: #24 (43.1% against 43.5%), #48 (vendor, +23.9% against holding +622%) |

**Stops in the primary TA tests (O3 item 7).** For the idea-level entries named in the O3 review (DMA-D, RSI-D, MACD-D, DON-W), this job did not research those entries. The stop conventions practitioners attach to the 17 methods in this file are listed in section (2) of each method: structure stops beyond the last opposite pivot or the level plus 0.25 to 0.5 ATR (trendline, S&R), a penny beyond the pattern extreme (double top/bottom), the signal-bar low (reversal days, spring), none in Dow-theory (opposite confirmation exits), and R multiples of 1.5R to 2R for targets.

---

# Sources (numbered; all accessed 2026-12-06 America/Denver unless noted)

"Read as": **full** = page text read; **excerpt** = search-result excerpt only; **post** = Reddit post text through the free page fetch, without comments; **top comments** = comment text shown in a search excerpt (the thread was not read in full). Reddit could not be fetched directly from the box (the old.reddit.com request was refused with 403 and curl returned a block page), so Reddit content is from search-result excerpts or from post text only.

| # | URL | Title | Publisher / author | Published | Read as |
|---|---|---|---|---|---|
| 1 | https://chartschool.stockcharts.com/table-of-contents/chart-analysis/trend-lines | What Are Trend Lines, How Are They Used, and Why Are They Important? | StockCharts ChartSchool | not stated (page last updated about 2 years before access) | full |
| 2 | https://chartschool.stockcharts.com/table-of-contents/market-analysis/dow-theory | Dow Theory | StockCharts ChartSchool | not stated | full (key sections) |
| 3 | https://en.wikipedia.org/wiki/Dow_theory | Dow theory | Wikipedia | live page at access | excerpt of text |
| 4 | https://chartschool.stockcharts.com/table-of-contents/chart-analysis/support-and-resistance | Support and Resistance | StockCharts ChartSchool | not stated | full (key sections) |
| 5 | https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/speed-resistance-lines | Speed Resistance Lines | StockCharts ChartSchool | not stated | full |
| 6 | https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements | Fibonacci Retracements | StockCharts ChartSchool | not stated | full (key sections) |
| 7 | https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-patterns/double-top-reversal | Double Top Reversal | StockCharts ChartSchool | not stated | full |
| 8 | https://chartschool.stockcharts.com/table-of-contents/chart-analysis/point-and-figure-charts (and /point-and-figure-basics, /classic-patterns, /p-and-f-price-objectives) | Point and Figure Charts: basics, classic patterns, price objectives (index pages) | StockCharts ChartSchool | not stated | full (index text) |
| 9 | https://en.wikipedia.org/wiki/Point_and_figure_chart | Point and figure chart | Wikipedia | live page at access | excerpt of text |
| 10 | http://point-and-figure.technicalanalysis.org.uk/AndersonFaff2006.pdf (also https://papers.ssrn.com/sol3/papers.cfm?abstract_id=264717) | Point and Figure charting: a computational methodology and trading rule performance in the S&P 500 futures market | J.A. Anderson and R.W. Faff | accepted 2004-08-10; journal issue 2008 per RePEc | excerpt (abstract and Table 1 in the search result) |
| 11 | https://vike.io/learn/candlestick-patterns/point-and-figure | Point and Figure Chart: The Column Rule Our Engine Runs | vike.io | not stated (examples dated 2026) | excerpt |
| 12 | https://bethepuck.com/stocks/btc-usd/pf-double-top-breakout/ | P&F Double Top on BTC: the play says out | Be The Puck | live page, last data Nov 23, 2026 | excerpt |
| 13 | https://chartsforfreedom.substack.com/p/bitcoin-update-102520 | Bitcoin update (Charts For Freedom) | Charts For Freedom (Substack) | about 2020-10-25 (from URL) | excerpt |
| 14 | https://www.thepatternsite.com/eadb.html | Eve & Adam Double Bottoms | Thomas Bulkowski, thepatternsite.com | updated 2025-08-04 | excerpt |
| 15 | https://www.gemral.com/edge/trading/double-bottom-w-pattern-bullish-reversal-confirmation-rules | Double Bottom Pattern Rules: Confirmation & Statistics | Gemral (secondary summary of Bulkowski) | 2026-11-15 | excerpt |
| 16 | https://www.thepatternsite.com/ppEADB.html | Trading Eve & Adam Double Bottoms (pattern pairs) | Thomas Bulkowski | initial release 2021-12-08 | excerpt |
| 17 | https://www.binance.com/en/academy/articles/trend-lines-explained | Trend Lines Explained | Binance Academy | not stated | excerpt |
| 18 | https://www.reddit.com/r/technicalanalysis/comments/10w3txf/trendlines_on_log_charts_or_normal_charts/ | Trendlines on log charts or normal charts? | r/technicalanalysis (u/_Yesfilter and replies) | 2023-02-07 | top comments |
| 19 | https://www.reddit.com/r/technicalanalysis/comments/1esm425/linear_vs_log_charts/ | linear vs log charts | r/technicalanalysis (u/amazingpacman and replies) | 2024-08-15 | top comments |
| 20 | https://www.stopsaving.com/technical-analysis-course/trendlines-explained/ | Trendlines Explained: How To Use Them For Better Trading | StopSaving | not stated | excerpt |
| 21 | https://nattrade.com/en/learn/technical-analysis/fan-lines.php | Fan Lines in Technical Analysis: Does a Third Break Work? | Nattrade | data 2025-06-01 to 2026-09-25 | excerpt |
| 22 | https://www.luxalgo.com/library/concept/fan-principle/ | Fan Principle: Definition & Indicators | LuxAlgo Library | not stated | excerpt |
| 23 | https://technical.traders.com/tradersonline/display.asp?art=4113 | Fan Lines: The Fan Principle On The S&P 500 | Traders.com Advantage | not stated | excerpt |
| 24 | https://patternswizard.com/key-reversal-bar-pattern/ | Key reversal bar pattern: tested on 6 markets | PatternsWizard | data updated 2026-11-23 | full |
| 25 | https://patternswizard.com/double-bottom-pattern/ | Double bottom pattern: tested on 6 markets | PatternsWizard | data updated Nov 2026 | full (key tables) |
| 26 | https://patternswizard.com/double-top-pattern/ | Double top pattern: tested on 6 markets | PatternsWizard | data updated Nov 2026 | full (key tables) |
| 27 | https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial | The Wyckoff Method: A Tutorial | StockCharts ChartSchool | not stated | full (key sections) |
| 28 | https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/on-balance-volume-obv | On Balance Volume (OBV) | StockCharts ChartSchool | not stated | full |
| 29 | https://www.interactivebrokers.com/campus/traders-insight/securities/technical-analysis/reversal-bar-patterns-part-3-buying-and-selling-climaxes/ | Reversal Bar Patterns Part 3: Buying and Selling Climaxes | CMT Association on IBKR Campus | not stated | full (first part) |
| 30 | https://godric.io/support-resistance-bitcoin-backtest | Does support and resistance work on bitcoin? | Godric | data through 2026-10-31 | full |
| 31 | https://tradingeducationplatform.com/patterns/support-resistance | Support and resistance bounce: does it work after costs? | Trading Education Platform | tested 2026-10-08 | full |
| 32 | https://backtestd.com/en/learn/04-levels/ | Do support and resistance hold? | Backtestd | not stated | full |
| 33 | https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf | Support for Resistance: Technical Analysis and Intraday Exchange Rates | Carol Osler, Federal Reserve Bank of New York | 2000 (Economic Policy Review 6(2)) | excerpt |
| 34 | https://investinglive.com/Education/trading-failure-swing-pattern-20220425/ | Trading Failure Swing Pattern | investingLive | 2022-04-25 | full |
| 35 | https://thepatternsite.com/failswing.html | Failure Swings | Thomas Bulkowski | not stated | excerpt (naming attributed to Wilder) |
| 36 | https://comparand.xyz/blog/does-volume-confirm-breakouts | Does volume confirm a crypto breakout? 1,411 tested | Comparand | data to 2026-10-19 | full |
| 37 | https://algosys.ai/academy/trading/volume-breakout-test | Breakouts on volume: what happened a week and a month later. 21,000 breakouts on Binance | AlgoSys | data 2024-12-01 to 2026-12-01 | full |
| 38 | https://turnmarks.com/fibonacci | Do Fibonacci retracements work? 26,482 pullbacks say no | Turnmarks | not stated | full |
| 39 | https://provyan.com/fibonacci/ | Do crypto prices turn at Fibonacci levels? | Provyan | not stated (daily since 2017) | full |
| 40 | https://ampeld.com/learn/do-fibonacci-retracements-work | Do Fibonacci Retracements Work? We Tested 22,400 Pullbacks | Ampeld | not stated | full (first part) |
| 41 | https://algosys.ai/academy/harmonic-patterns/fibonacci-retracement-extension | Fibonacci Retracements: Origin and a Test on Bitcoin | AlgoSys | 2026-12-05 (report) | full (first part) |
| 42 | https://godric.io/does-rising-open-interest-predict-a-bitcoin-move | Does rising open interest predict a bitcoin move? | Godric | published 2026-11-06, data through 2026-12-06 | full |
| 43 | https://markettrace.ai/blog/open-interest-analysis | What Does Open Interest Indicate? We Tested 136,000 Hours | MarketTrace | window to 2026-09-15 | full (method and summary) |
| 44 | https://www.pyratime.com/research/moving-average-trend-filter | Does a moving-average trend filter cut drawdowns? We tested it against a fair null | PyraTime Research | not stated | full |
| 45 | https://depot.som.yale.edu/icf/papers/fileuploads/2439/original/98-86.pdf | The Dow Theory: William Peter Hamilton's Track Record Reconsidered | Brown, Goetzmann, Kumar | 1998-03-13 working paper | full (abstract, introduction) |
| 46 | https://intel.hedonist.trading/research/wyckoff-spring-accumulation-range-false-break/ | Wyckoff spring (accumulation-range false break), verdict "KILLED" | Hedonist Research | 2026-07 | full |
| 47 | https://tradingstrategies.work/blog/wyckoff-spring-tested-no-edge | The Wyckoff Spring, Backtested: We Locked the Rules First | Backtesting Arena | 2026-07-28 | full (first part) |
| 48 | https://marginpad.io/strategies/volume-climax/ | Volume Climax Reversal Strategy | MarginPad (vendor) | results to 2026-11-15 | full |
| 49 | https://chartcrypto.app/backtesting/capitulation-reversal | Capitulation Reversal Crypto Strategy Backtest | ChartCrypto (vendor) | not stated | full |
| 50 | https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/raff-regression-channel | Raff Regression Channel | StockCharts ChartSchool | not stated | full |
| 51 | https://en.wikipedia.org/wiki/Gann_angles | Gann angles | Wikipedia | live page at access | excerpt of text |
| 52 | https://en.wikipedia.org/wiki/Technical_analysis | Technical analysis | Wikipedia | live page at access | excerpt of text |
| 53 | https://en.wikipedia.org/wiki/Trend_line_(technical_analysis) | Trend line (technical analysis) | Wikipedia | live page at access | excerpt of text (reference list cites Edwards and Magee 1948) |
| 54 | https://www.dailyforex.com/forex-articles/2020/09/elder-triple-screen-system/151378 | Elder Triple Screen Trading System: A Confirmation Plan | DailyForex | 2020-09 | full |
| 55 | https://www.reddit.com/r/technicalanalysis/comments/1rxuicg/correct_way_to_trade_this_setup_short_side/ | Correct way to trade this setup? (Short side) | r/technicalanalysis (u/maggiemasalaa) | 2026-03-19 | post (excerpt) |
| 56 | https://www.reddit.com/r/algotrading/comments/1ni1pse/what_are_you_using_for_pivot_point_calculation/ | What are you using for pivot point calculation? | r/algotrading (post and reply u/FetchBI) | reply 2025-09-16 | post (page fetch) plus reply excerpt |
| 57 | https://www.reddit.com/r/algotrading/comments/v9rm9m/how_do_you_detect_supportresistance_lines/ | How do you detect support/resistance lines? | r/algotrading (u/aaron_j-ix) | 2022-06-11 | post |
| 58 | https://www.reddit.com/r/CryptoCurrency/comments/116hkp9/do_fibonacci_retracements_really_work/ | Do Fibonacci Retracements really work? | r/CryptoCurrency | date not shown in excerpt (about Feb 2023 from thread id) | top comments |
| 59 | https://www.reddit.com/r/BitcoinMarkets/comments/22xtrq/eli5_fibonacci_retracements/ | ELI5 Fibonacci retracements | r/BitcoinMarkets (u/rokkocockko; reply u/coelomate) | reply 2014-04-13 | top comments |
| 60 | https://www.reddit.com/r/Trading/comments/1jk8e9c/how_to_use_fibonacci/ | How to use Fibonacci | r/Trading (reply u/Environmental-Bag-77) | reply 2025-03-26 | top comments |
| 61 | https://www.reddit.com/r/Daytrading/comments/v886ux/capitulation/ | Capitulation | r/Daytrading | date not shown in excerpt | top comments |
| 62 | https://www.reddit.com/r/Daytrading/comments/1n5joho/how_exactly_does_anyone_make_sense_of_volume/ | How exactly does anyone make sense of Volume? | r/Daytrading (reply u/zmannz1984) | reply 2025-09-01 | top comments |
| 63 | https://www.reddit.com/r/algotrading/comments/1ry6h3y/something_real/ | Something Real? | r/algotrading | date not shown in excerpt (thread id suggests March 2026) | top comments (excerpt) |
| 64 | https://www.reddit.com/r/Daytrading/comments/1n7i08g/why_do_so_many_traders_neglect_higher_time_frames/ | Why Do So Many Traders Neglect Higher Time Frames? | r/Daytrading (u/Select_Instruction92) | 2025-09-03 | post (excerpt) |
| 65 | https://pythonparatrading.com/en/python-trading-course/level-1/multi-timeframe-analysis-without-look-ahead/ | 1.7.4 Multi-timeframe analysis without look-ahead | PythonParaTrading | not stated | excerpt |
| 66 | https://www.luxalgo.com/library/concept/swing-high-low/ | Swing High/low: Definition & Indicators | LuxAlgo Library | not stated | excerpt |
| 67 | https://www.tradegatehub.com/en/blog/crypto/double-bottom-pattern-crypto/ | Double Bottom Pattern in Crypto: Spot the Reversal | TradeGateHub (vendor blog) | not stated | excerpt |
| 68 | https://autonomoustrendlinetrading.com/blog/trendline-break-confirmation | What Is a Trendline Break? How to Confirm It Is Not a Fake-Out | The Trendline Letter | not stated | excerpt |
| 69 | https://cemarketsolutions.com/research/strategies/key-reversal-bar | Key reversal bar Backtest: NQ & ES Results (2024-2026) | CE Market Solutions | data 2024-10-08 to 2026-10-07 | excerpt |
| 70 | https://www.tradingsim.com/blog/fan-principle | 4 Tips for Trading with the Fan Principle | TradingSim | not stated | excerpt |
| 71 | https://dailywiz.blog/en/learn/are-fibonacci-retracements-special-btc-4h | BTC/USDT 4H: Do Swings Really Turn at 0.382, 0.5 and 0.618? | DailyWiz | data Nov 2022 to Oct 2026 | excerpt |
| 72 | https://orderblock.net/blog/fibonacci-retracement-evidence-crypto | Do Fibonacci Retracements Work? | OrderBlock | not stated | excerpt (cut off) |
| 73 | https://thepatternsite.com/DoubleBottomTypes.html | Double Bottom Types | Thomas Bulkowski | not stated | excerpt |
| 74 | https://www.reddit.com/r/Daytrading/comments/11yec7t/learning_for_beginners_a_guide_to_double_top_and/ | Learning for Beginners: A guide to Double Top and Double Bottom Chart Patterns | r/Daytrading | date not shown | post (excerpt) |

**Unread or thin pages.** Excerpt-only pages: #10, #11 to #13, #14 to #16 (Bulkowski tables are quoted from the excerpts), #17, #20 to #23, #33, #35, #55, #63 to #74. Failed fetches, none retried through Firecrawl: edgoro.com 200-day MA page (HTTP 402), QuantPedia multi-timeframe page (404), old.reddit.com (403), investopedia.com Dow page (JavaScript shell with no text), Wikipedia "Key reversal" page (404). Earlier-file pages that were not re-opened here: CR-S1 to S31 and B2#3, #4, #6 to #9, #22, #23, #32, #33, #38; figures from them are quoted as printed in `2026-12-06-ta-strategies-code-ready-rules.md`.

**Hype and vendor flags.** BeThePuck (#12), MarginPad (#48), ChartCrypto (#49), TradeGateHub (#67), CE Market Solutions (#69) and the earlier-file vendor pages sell tools or subscriptions. The site-run studies (#24 to #26, #30 to #32, #36 to #44) are not peer reviewed; their samples are mostly Binance perpetuals or Kraken spot, not the team's Coinbase/Kraken data, and they are not net of the team's fees unless a page says so.

---

# Firecrawl log

Cap for this job: 40 credits (single-page scrapes only; no crawl, map, search, extract, agent, deep research or batch).

| # | Tool | URL | Reason | Result | Credits | Running total |
|---|---|---|---|---|---|---|
| (none) | | | Every page needed was read with free tools (curl on public pages, WebSearch excerpts, free WebFetch on reddit.com post pages); the pages that failed were not retried through Firecrawl, in line with the "no second route" rule of Dec 6, 2026 | | 0 | 0 of 40 |

*End of file.*
