# Classic chart strategies: public-source study (2026-12-06)

Written 2026-12-06, about 3:15 PM MST (America/Denver) by Lead Brain, for the crypto team. Research and paper ideas only. Nothing here is cleared for real money, and nothing here is a signal to place a trade.

This page explains a set of classic chart-reading tools using **free public sources** (broker and education sites such as Investopedia, StockCharts ChartSchool, Fidelity and Schwab, plus crypto education and test pages such as Binance Academy and Godric). The Owner asked for this study after the usage reset. The original study pages stay private; this file has **no book text and no page content**.

Wording is descriptive: "this hasn't worked so far in our tests," or "sources report this seems to do well in trending markets." There are no buy / skip / do / don't lists.

**Firecrawl calls for this study: 2** (Binance Academy, "Trend Lines Explained"; Fidelity, "What Is A Fibonacci Retracement?"). Everything else used ordinary web search and page fetches.

Catalog entries for the untested items are **M-0125 through M-0141**, status **descriptive only**. The catalog's allowed status words are tested, running, queued, forward paper, and descriptive only. It has no separate "candidate" or "not tested" status, so untested ideas are filed as descriptive only until a prereg exists.

---

## At a glance

| Strategy | In one line | In our catalog |
|---|---|---|
| Dow Theory confirmation | Two related market averages are expected to make new highs or lows together before a trend change is treated as confirmed. | **New.** M-0125. |
| Failure swings (price) | A failed attempt to exceed the last peak (or hold the last low), then a break of the swing in between, is treated as a reversal. | **New.** M-0126. Not the same as RSI "failure swings." |
| Support and resistance, with role reversal | Prior highs and lows act as a ceiling or a floor; once broken, that level often flips and acts the other way. | **Mostly new.** M-0127. Cousin: M-0039 round numbers (tested, did not pass). M-0114 STH cost basis is a data-specific S/R idea and is not runnable yet. |
| Trendline bounce and break | A line under rising lows (or over falling highs); dips to the line, or a close through it, are the usual decision points. Two points are tentative; a third touch is the usual confirmation. | **New as a drawn-line rule.** M-0128. M-0011 (trend-and-momentum) is a different system and has not worked so far after fees. |
| Fan principle | After a first trendline breaks, flatter lines are drawn from the same area; a break of the third line is treated as the reversal. | **New.** M-0129. Not the same as Fibonacci fans. |
| Trendline slope / 45-degree lines | A slope near 45 degrees is often treated as a "healthy" trend; very steep lines are often short-lived, very flat ones are often treated as weak. | **New.** M-0130. |
| Trend channels | A parallel "return" line is drawn opposite the basic trendline; price often travels in the band. Falling short of the far line is widely treated as a warning; a break of the basic line as a reversal; a break of the far line as acceleration. | **New.** M-0131. |
| Classic percentage retracements (1/3, 1/2, 2/3) | After a move, pullbacks are often described as stopping near one-third, one-half, or two-thirds of that move. | **New as a 1/3–1/2–2/3 set.** M-0132. Related to, but broader than, our 61.8% Fib tests. |
| Fibonacci retracements (38 / 50 / 62) | The same idea, with lines at 38.2%, 50%, and 61.8% (Fidelity also plots 23.6% and 100%). | **Partly tested.** M-0133 covers the zone and the 38/50 lines. A single 61.8% bounce has already been run as M-0035 / M-0036 / M-0037 and has not worked so far. |
| Speed resistance lines | From the start of a trend, lines are drawn through the 1/3 and 2/3 marks of the vertical move and used like dynamic support or resistance. | **New.** M-0134. |
| Internal trendlines | A line cut *through* the price action, touching as many highs and lows as possible, later watched as support or resistance. | **New.** M-0135. |
| Reversal days and selling climaxes | A wide-range day that closes the other way from the prior trend, especially on heavy volume; a heavy-volume bottom of this kind is often called a selling climax. | **New as a bar-chart rule.** M-0136. Our pulse/volume methods are a different idea. |
| Double tops and double bottoms | Two similar peaks (or lows); the pattern is widely treated as confirmed only when price closes through the neckline in between. | **New.** M-0137. |
| Point-and-figure signals | Prices are plotted as columns of X (up) and O (down), ignoring time; a column that exceeds the prior one is the usual signal. 45-degree lines are standard on 3-box charts. | **New.** M-0138. |
| Multi-timeframe and degrees of trend | A major (long), secondary (intermediate), and near-term trend can run at once; weekly and monthly charts are used to read the larger one. | **New as a filter.** M-0139. |
| Volume and open-interest confirmation | Volume (and, on futures, open interest) is often expected to expand in the direction of the main trend and on breaks. | **New as a confirmation filter.** M-0140. |
| Logarithmic-scale trendlines | Equal *percentage* moves take equal space on a log chart; long-range trendlines often sit differently than on an arithmetic chart. | **New as a setting to test alongside the line rules.** M-0141. |

Chart types themselves (line, bar, candlestick) are the canvas, not separate methods. Candlesticks appear here only as a way to plot open and close; named candle patterns (doji, hammer, and so on) are in "Other strategies worth trying."

---

## 1. Dow Theory confirmation — M-0125

**Public rules.** Investopedia and StockCharts ChartSchool both describe Dow Theory as requiring the Dow Industrials and the Dow Transports to confirm each other. An uptrend is a series of higher highs and higher lows; a downtrend is the reverse. A new high or low in one average is not treated as a confirmed primary-trend signal until the other average follows. Volume is expected to expand in the direction of the primary trend. The trend is assumed to continue until a clear, confirmed reversal. StockCharts notes that a non-confirmation is a warning, not by itself a signal to flip, and that signals can arrive after the turn has already begun. Secondary pullbacks are often described as lasting weeks to months and retracing about one-third to two-thirds of the prior move (see also §8).

**Variations.** Writers apply the same confirmation idea to other pairs (S&P 500 with a second index, and so on). There is no fixed number of days the second average is given to confirm.

**On crypto.** There are no Industrials and Transports. Public crypto writing, including pieces at TheDowTheory.com, often treats Bitcoin as one "average" and Ethereum as the confirming series, and has discussed both confirmed signals and later false ones. A BTC/ETH (or BTC/"total alt") confirmation rule is the workable analog.

**Our catalog.** New. Not the same as M-0011.

**Backtest ideas.** A mechanical rule: define swings on daily closing prices of BTC and ETH; a long is allowed only when both have made a confirmed higher high after a higher low; exit when both confirm a lower low (and the reverse for a short, if shorts are in scope). Compare with a BTC-only swing rule and with monthly recurring buys (M-0001). Try weekly bars as a slower variant.

---

## 2. Failure swings (price) — M-0126

**Public rules.** In the older Dow / Edwards-and-Magee sense, a *bearish* failure swing is a peak that fails to exceed the prior peak, followed by a break of the intervening low. A *bullish* failure swing is a low that holds above the prior low, followed by a break of the intervening high. That is a price-pattern rule, not an oscillator rule.

**Variations and a common mix-up.** Welles Wilder later defined "failure swings" on RSI (a move through 70 or 30, a pullback, a weaker retest, then a break of the inner swing). StockCharts and many articles use that RSI meaning. The two ideas rhyme but are not the same test. A "nonfailure" swing bottom is simply a regular higher low whose break of the inner high is the signal, without a failed new-low first.

**On crypto.** The price-pattern version is discussed less often than RSI failure swings. Because crypto makes large, fast swings, a close-through-the-inner-swing rule is easy to code and easy to over-trade on short bars.

**Our catalog.** New. Phi "spacing between swings" (M-0023) is a different, ratio-based idea and has not worked so far.

**Backtest ideas.** Daily and weekly bars, BTC/ETH; signal on a close beyond the inner swing after a failed (or, as a second variant, a non-failed) retest; exit on an opposite swing or a fixed stop beyond the failed extreme. Keep the RSI version in the "other strategies" list, not in this method.

---

## 3. Support and resistance, with role reversal — M-0127

**Public rules.** Fidelity's Trading Strategy Desk describes support as the area where demand is strong enough to stop a decline, and resistance as the area where supply is strong enough to stop a rise, and states the role-reversal rule: a broken support level often becomes resistance, and a broken resistance level often becomes support. Investopedia's support-and-resistance and "role reversal" pages say the same, and treat more tests of a level as making it more significant. Schwab's education library has a beginner lesson, "Use Support and Resistance to Read Stock Charts" (Dec 24, 2024), and a "Getting Started with Technical Analysis" lesson that includes support, resistance, candle construction and timeframes. Binance Academy's support-and-resistance lesson uses the same floor-and-ceiling language for crypto charts.

**Variations.** Horizontal levels at prior swing highs/lows; zones rather than exact prices; round numbers; volume at the level; waiting for a close through the level rather than a wick.

**On crypto.** 24/7 trading and long wicks, especially on thinner alts, make "touches" noisier than on stocks. Education sites still present the same rules. Our own round-number test is one narrow slice of this idea.

**Our catalog.** M-0039 (round-number levels) was tested and did not pass (934 trades, return −100% in that holdout). M-0114 (short-term-holder cost basis as S/R) is descriptive only and is blocked on data. Drawn swing-high / swing-low levels with a role-reversal retest have not been run.

**Backtest ideas.** Mark swing highs and lows on daily bars; after a close through a level, watch for a retest of that level from the other side; enter in the direction of the break if the retest holds, exit if the level is recaptured. Compare zones of 1% / 2% around the level, and BTC vs a small alt set, because wick noise may differ.

---

## 4. Trendline bounce and break — M-0128

**Public rules.** StockCharts ChartSchool: it takes two points to draw a trendline and a third to confirm it. An up line is drawn under rising reaction lows; a down line over falling rally highs. Investopedia's trendline pages treat a bounce at the line as a continuation area and a break as a possible reversal or weakening, and they note that a low-volume break is often less convincing, so some people wait a day or two for a close. Binance Academy (June 1, 2026 lesson, read with Firecrawl) says the same two-then-three-point rule, treats the up line as dynamic support and the down line as dynamic resistance, and notes that crypto's volatility can force more breaks and redraws. It also flags arithmetic vs semi-log scale (see §17). Schwab's thinkorswim drawing-tools lesson covers drawing trendlines, price levels and Fibonacci retracements.

**Variations.** Using the full bar's range versus the close only; ignoring one intraday poke and waiting for a close; redrawing after a steep line breaks (sometimes only a slower trend, not a reversal); volume confirmation on the break.

**On crypto.** A free public Godric backtest on Kraken bitcoin prices, through Oct 31, 2026, reported that a *falling-trendline breakout* (buy a close above a falling line; exit at the support line or after 60 days) made +35.7% a year since the ETF start, against +20.1% for holding, and +25.2% vs +4.9% over the last five years, but *trailed* holding over the full 2016–2026 window (+39.3% vs +61.5%). The same page says a one-day change in the swing setting made the result clearly worse, so it may be luck. Those figures are *before* exchange fees, with some spread and slippage assumed. This is not our test and is not a reason to trade it.

**Our catalog.** New as a drawn-line rule. M-0011 (trend-and-momentum, long and short) is a different system and has not worked so far after Kraken fees (ten-year net about −$990 on $1,000). M-0092 (quiet-vol 4-hour breakout) is a different breakout rule and did not pass.

**Backtest ideas.** Lock the swing definition (for example, a 5-day or 10-day pivot) *before* the run; require three touches; enter on a close through a down line (and, as a second family, on a bounce at a confirmed up line); exit on a close back through the line or after N days. Run on arithmetic and log scale, daily and weekly, with Kraken fees. Include a sensitivity table for the swing window, because the public bitcoin test looked fragile to that setting.

---

## 5. Fan principle — M-0129

**Public rules.** Education pieces on the "fan principle" (for example Traders.com Advantage, and later summaries) describe successive trendlines drawn from the same starting area as a trend slows. After the first line breaks, a second, flatter line is drawn; after that breaks, a third. The break of the *third* line is treated as the trend reversal. The earlier, broken lines are often watched as flipped support or resistance. This is *not* the same as Fibonacci fans, which Fidelity and StockCharts draw through 38.2 / 50 / 61.8% retracement points.

**On crypto.** Little dedicated backtesting turned up. The rule is mechanical enough to code if the swing anchor is locked in advance.

**Our catalog.** New. Fibonacci fans would be a separate variant, closer to our already-tested Fib levels.

**Backtest ideas.** From a confirmed swing origin, redraw a flatter line after each close through the current line; treat a close through the third line as the reversal signal. Compare with a simple one-line break (M-0128) to see whether the "wait for the third line" delay helps or hurts on BTC/ETH.

---

## 6. Trendline slope and 45-degree lines — M-0130

**Public rules.** On point-and-figure charts, StockCharts draws bullish support and bearish resistance at 45 degrees by construction. On ordinary bar charts, a 45-degree "healthy trend" idea is associated with Gann-style geometry and with technicians who treat a very steep line as unsustainable and a very flat line as weak. Investopedia's Gann overview warns that the angle depends on the chart's scale and scaling choices, which makes this more fragile than a touch-count rule.

**On crypto.** Parabolic rises are common. A "too steep" filter might simply stand aside during the fastest runs — which is where a lot of the long-run return has been. That is a reason to test it, and a reason to be cautious about the result.

**Our catalog.** New.

**Backtest ideas.** Measure the slope of a confirmed trendline in percent per day (scale-free) rather than literal screen degrees; compare results when trades are taken only if the slope is inside a mid band, versus all confirmed lines. Pair with the log-scale variant (M-0141).

---

## 7. Trend channels — M-0131

**Public rules.** StockCharts' price-channel page: the main trendline needs at least two points; a parallel channel (return) line is projected from the opposite swing. In an up channel, falling short of the upper line is described as the first warning of a change; a later break of the lower (basic) line as a trend change; a break of the upper line as acceleration. The mirror applies in a down channel. Semi-log scaling is mentioned as often fitting the highs and lows better. Binance Academy describes a channel the same way. Some traders treat touches of the basic line as continuation entries and touches of the far line as a place to take profits.

**On crypto.** Multi-month BTC swings often *look* channel-like on weekly log charts, which is a visual impression, not a result. Godric's related "20-day regression channel breakout" on bitcoin trailed a simple falling-trendline break and trailed holding since the ETFs (+17.1% vs +20.1% a year) in that same public test.

**Our catalog.** New. M-0092 is a volatility-breakout cousin and did not pass.

**Backtest ideas.** After a 3-touch main line, project a parallel line from the first opposite swing; variants: (a) fade a failure to reach the far line and exit on a basic-line break, (b) enter with the trend at the basic line, (c) enter on a close through the far line as acceleration. Daily and weekly, arithmetic and log, with fees.

---

## 8. Classic percentage retracements (1/3, 1/2, 2/3) — M-0132

**Public rules.** Dow Theory writing, and StockCharts' Fibonacci page, both note that the widely used 50% retracement comes from Dow's observation that averages often give back about half of the prior move, not from the Fibonacci sequence. Secondary reactions are often described as retracing about 33% to 66% (one-third to two-thirds). The "minimum / typical / maximum" framing is one-third, one-half, two-thirds.

**On crypto.** Deep, fast pullbacks are common, so a 50% line may be hit more often than in a milder stock trend — or blown through. This is untested in our catalog as a 1/3–1/2–2/3 *set*.

**Our catalog.** New as a set. Close cousin of the Fib tests below.

**Backtest ideas.** After a swing high and low, place entries at 33%, 50%, and 66% (separately, and as a 33–66% zone), with a stop beyond the 66% or 78% mark, and an exit back at the prior extreme. Compare with the Fibonacci grid on the same swings so the only difference is the levels.

---

## 9. Fibonacci retracements (38 / 50 / 62) — M-0133

**Public rules.** StockCharts and Fidelity (Fidelity page read with Firecrawl) plot horizontal lines at 23.6%, 38.2%, 50%, 61.8%, and 100% between two extremes. 38.2% and 61.8% come from the Fibonacci sequence; 50% is the Dow halfway retracement. StockCharts treats these as *alert zones*, not hard turning points, and describes 38–50% as a moderate correction and 61.8% as a deeper "golden" retracement. Binance Academy teaches the same tool for crypto charts.

**On crypto.** Godric's public Kraken-bitcoin test through Oct 31, 2026: buying the 61.8% retracement, stop at 78.6%, sell at the prior high, made 0.0% a year since the ETFs (it never traded in that window, because pullbacks did not reach 61.8% before a new high reset the setup) and +0.4% a year from 2016–2026 on 8 trades, against +61.5% for holding. A 50% variant was −2.2% a year since the ETFs. Those figures are before exchange fees. This lines up, in spirit, with our own 61.8% bounce tests.

**Our catalog.** Already tested in a close form: **M-0035** (4-hour), **M-0036** (daily), **M-0037** (weekly) 61.8% bounce. Those have not worked so far; official gates failed. Weekly was the least-bad and still failed, with only 12–20 trades. **M-0030** and **M-0024** (other Fib/phi price levels) also have not worked so far. **M-0010** (Fibonacci *day gaps* for recurring buys) is a time rule, still queued, and is not this.

**Backtest ideas.** Only if we want a *different* question than M-0035–M-0037: a 38% or 38–50% *zone* bounce, or a 50% line with the same stops we use elsewhere, on daily/weekly bars, compared side by side with a rerun of 61.8% on the same locked swings. A straight rerun of 61.8% alone would be a low priority.

---

## 10. Speed resistance lines — M-0134

**Public rules.** StockCharts ChartSchool (Edson Gould): unlike ordinary trendlines, the first line runs from the start of the move to the end, and further lines are drawn from the origin through the 1/3 and 2/3 marks of that vertical distance. In an uptrend the lower and middle speedlines are watched as support; a break of the lower line is treated as enough weakness to consider a reversal, after which the line may act as resistance. The mirror applies in a downtrend. Lines can be redrawn if the trend extends to a new extreme. StockCharts says they are not meant as a stand-alone system.

**On crypto.** No solid public crypto backtest turned up in this pass. The 1/3–2/3 split is close to classic retracements, but the lines *fan through time*, so the same percentage is a rising or falling level, not a horizontal one.

**Our catalog.** New. Related in spirit to M-0132 and to Fibonacci fans (not tested).

**Backtest ideas.** After a swing pair is locked, draw 1/3 and 2/3 speedlines; variants: bounce at the 2/3 line, exit on a close through the 1/3 line; or treat a close through the 1/3 line as a reversal. Daily and weekly, BTC/ETH.

---

## 11. Internal trendlines — M-0135

**Public rules.** Some charting courses describe internal trendlines as lines drawn *through* the price action so that they touch as many highs and lows as possible, rather than only the extremes. They are then watched the same way as ordinary support or resistance.

**On crypto and in our catalog.** New. More subjective than a two-then-three-touch exterior line, so a backtest would need a very tight, pre-locked fitting rule (for example, a best-fit line through the last N swings) or it will not be repeatable.

**Backtest ideas.** Only worth running if the fitting rule is mechanical and locked first. Otherwise this stays a descriptive note.

---

## 12. Reversal days and selling climaxes — M-0136

**Public rules.** A reversal day is commonly defined as a session that makes a new high (or low) and then closes in the opposite direction, often on a wide range. Interactive Brokers' traders' insight series treats buying and selling climaxes as exhaustion patterns: a selling climax is a wide, heavy-volume drop as weak holders give up, often followed by a bounce. Investopedia's volume-and-bottoms writing looks for heavy volume at a decline's end as one clue, not a complete system. The wider the range and the heavier the volume, the more weight these sources give the day.

**On crypto.** Selling-climax language is common in Bitcoin commentary, including Wyckoff-style reads of crash days with volume many times the recent average. Those are narrative examples, not locked tests. Crypto's 24/7 session means the "day" has to be defined (UTC close, New York close, or a rolling 24-hour bar).

**Our catalog.** New as a bar-chart rule. Pulse / volume-buying methods (the M-004x family and others) study wallet or trade-flow timing, not this one-bar pattern.

**Backtest ideas.** Define a daily bar (UTC) as a candidate if it makes a 10-day low, closes in the top third of its range, and volume is at least 2× or 3× a 20-day average; exit after N days or on a new low. Mirror at highs. Compare UTC vs New York closes. This will probably produce few trades; that is useful information by itself.

---

## 13. Double tops and double bottoms — M-0137

**Public rules.** Investopedia and crypto education pages (including Altfins' 2026 pattern guide) describe a double top as two peaks at roughly the same price after an uptrend, confirmed only when price *closes* below the neckline (the low between the peaks). A double bottom is the mirror, confirmed on a close above the neckline. Peaks or troughs are often allowed to differ by about 2–3%. Volume is sometimes described as lighter on the second peak, or heavier on a bottom breakout. A common measured objective is the pattern's height added to or subtracted from the neckline. Altfins notes that false breakouts and long wicks are more common on thin altcoins than on BTC or ETH.

**On crypto.** The pattern is widely used in crypto writing. A CoinDesk mention of a late-February 2026 bitcoin double-bottom watch is an example of the language, not a performance study. Godric's nearby public test of *head and shoulders* on bitcoin (a related reversal pattern) trailed holding in every period they showed (−13.4% a year since the ETFs vs +20.1% for holding). That is not a double-top result, but it is a caution about classic reversal patterns on BTC.

**Our catalog.** New.

**Backtest ideas.** Require a prior trend, two extremes within 3%, and a *close* through the neckline; stop beyond the second extreme; target one times the pattern height. Run on daily and weekly BTC/ETH only first, then a broader set, because alt wicks may inflate false breaks.

---

## 14. Point-and-figure signals — M-0138

**Public rules.** Investopedia and StockCharts: point-and-figure charts plot rising prices as a column of X and falling prices as a column of O, and ignore time and small moves. A typical default is a 3-box reversal. A common buy signal is a column of X that exceeds the prior X column (a P&F double-top break); a common sell is a column of O that breaks the prior O column. On 3-box charts, trendlines are often drawn at 45 degrees (bullish support / bearish resistance). Some writers treat these signals as more clear-cut than bar-chart patterns because the chart is already filtered.

**On crypto.** Usable on BTC and ETH if box size is set as a percent (so it does not go stale as price rises). No high-quality public crypto P&F backtest turned up in this pass.

**Our catalog.** New.

**Backtest ideas.** Percent box size (for example 1% or 2%) with a 3-box reversal on daily BTC/ETH; trade double-top and double-bottom P&F signals, long-only first; compare with and without a 45-degree bullish-support filter. Fees matter if box size is small and signals are frequent.

---

## 15. Multi-timeframe and degrees of trend — M-0139

**Public rules.** Dow Theory and later education sites describe three degrees of trend at once: a major or primary trend (often measured in many months to years), a secondary or intermediate correction, and a near-term or minor swing. Weekly and monthly charts are the usual way to read the larger trend; daily (or shorter) charts are used for timing inside it. Schwab's intro lesson lists timeframes alongside support, resistance and candle construction. Binance Academy's weekly/monthly use is the same idea applied to crypto.

**On crypto.** Because crypto trends can run for a year or more, a "only trade daily signals in the direction of the weekly trend" filter is a natural fit and is untested in our catalog.

**Our catalog.** New as a filter. We do have weekly *recurring-buy* tests (M-0123) and a weekly Fib bounce (M-0037), which are not this filter. M-0121 (results by market condition) describes how *already-run* methods behaved in rising, sideways and falling windows; it does not itself trade a higher-timeframe rule.

**Backtest ideas.** Define the weekly trend by higher highs and higher lows (or by a weekly trendline, or by a weekly moving average as a simpler cousin). Allow an existing or new daily rule only when it agrees with that weekly direction. First candidates to wrap: a trendline bounce (M-0128), a channel bounce (M-0131), and, as a control, the already-tested S1 rule (M-0011) to see whether the filter changes that book's poor after-fee result.

---

## 16. Volume and open-interest confirmation — M-0140

**Public rules.** Dow Theory (Investopedia, StockCharts): volume is expected to expand with the primary trend and shrink on pullbacks. Investopedia's trendline-break page treats a break on light volume as less convincing. On futures charts, open interest is often read the same way: rising open interest with the trend is treated as confirmation; falling open interest as a sign the move may be tiring. Binance Academy also tells readers to watch volume on trendline breaks.

**On crypto.** Spot volume is available on the major exchanges we already use. Perpetual-futures open interest is available for BTC and ETH from free public sources the team has already looked at in other studies. 24/7 flow and wash-prone prints mean volume rules need a venue choice locked in advance (for example Kraken spot volume only).

**Our catalog.** New as a confirmation filter. Pulse and whale-volume methods are different questions.

**Backtest ideas.** Take any break or reversal rule above and add a gate: the signal bar's volume must be above its 20-day average (or open interest must have risen over the prior N days). Report with and without the gate. Venue and the volume series must be in the prereg.

---

## 17. Logarithmic-scale trendlines — M-0141

**Public rules.** On an arithmetic chart, equal vertical distances are equal *price* amounts. On a log (semi-log) chart, they are equal *percentages*. StockCharts' channel page and Binance Academy's trendline lesson both say long-range lines often fit better on a log scale, and Binance Academy says that is generally more useful for assets with large multi-year swings, such as cryptocurrencies. A line that looks clean on one scale can look wrong on the other.

**Our catalog.** New as a systematic setting. It is a switch to run on top of M-0128, M-0131, M-0130 and M-0139, not a stand-alone signal.

**Backtest ideas.** Every drawn-line test should be run twice, arithmetic and log, with the same locked swings, so we can see whether the scale changes the after-fee result.

---

## Other strategies worth trying

These turned up in the public reading and are **not** in the study pages above. Each is a possible later test, not a recommendation.

- **Moving-average crossovers / an average as a trend filter.** Binance Academy links moving averages as a next lesson after trendlines, and many education sites use a 50- or 200-day average as a stand-in for the larger trend. This is simpler to lock than a hand-drawn line. Our M-0011 is a trend-and-momentum system, not a published MA-crossover book; a plain dual-average variant on daily BTC/ETH would be a new, very testable cousin, especially as a weekly-direction filter (see M-0139).
- **RSI and MACD.** These are the usual oscillator companions to the chart tools above (for example, an RSI reading used to confirm a trendline break, or Wilder's RSI failure swing, which is not the price failure swing in M-0126). Binance Academy has lessons on MACD. We have not run a plain RSI or MACD crossover book. M-0027's queued cycle method mentions RSI only as a side detail.
- **Head and shoulders.** The classic reversal pattern that education sites usually place next to double tops. Godric's public bitcoin test of this pattern trailed holding in every period they showed (−13.4% a year since the ETFs vs +20.1%). That is one public book, not ours; it still makes this a lower-priority check than trendline breaks, unless we want a direct comparison with M-0137 on the same data.
- **Donchian or N-day high/low breakouts.** A fully mechanical cousin of drawn channels: enter when price closes above the last N days' high. Our M-0092 (quiet-vol 4-hour breakout) is a related idea and did not pass. A slower daily or weekly Donchian on BTC/ETH would still be a new variant.
- **Bollinger Bands.** Also in Binance Academy's "further reading" after trendlines. A band-walk in a strong trend, or a close back inside the bands after a tag, is a common education-site rule and is untested in our catalog.
- **Wyckoff accumulation / distribution.** Selling-climax language (M-0136) is one piece of this larger framework. The full playbook (climax, automatic rally, test, spring) shows up often in bitcoin commentary and would need a very tight mechanical definition before a test.
- **Ichimoku cloud.** A packaged set of dynamic support/resistance lines. Uncommon in the older classic-chart chapters, very common on crypto charting platforms, and untested in our catalog.

---

## Public sources used

- Investopedia: [Dow Theory](https://www.investopedia.com/terms/d/dowtheory.asp), [Support and Resistance Basics](https://www.investopedia.com/trading/support-and-resistance-basics/), [Support and Resistance Reversals](https://www.investopedia.com/articles/trading/06/supportresistancereversal.asp), [The Utility of Trendlines](https://www.investopedia.com/articles/trading/06/trendlines.asp), [How to Successfully Trade Broken Trendlines](https://www.investopedia.com/articles/trading/07/broken-trendlines.asp), [Point and Figure](https://www.investopedia.com/articles/technical/03/081303.asp), [Gann Indicators](https://www.investopedia.com/articles/trading/08/gann-indicator.asp), [Use Market Volume Data to Determine a Bottom](https://www.investopedia.com/articles/active-trading/090115/use-market-volume-data-determine-bottom.asp)
- StockCharts ChartSchool: [Dow Theory](https://chartschool.stockcharts.com/table-of-contents/market-analysis/dow-theory), [Trend Lines](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/trend-lines), [Price Channel](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-patterns/price-channel), [Fibonacci Retracements](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements), [Speed Resistance Lines](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/speed-resistance-lines), [P&F Trend Lines](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/point-and-figure-charts/point-and-figure-basics/p-and-f-trend-lines)
- Fidelity: [Support and Resistance](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/support-and-resistance), [Fibonacci Retracement](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/fibonacci-retracement) (Firecrawl), [Fibonacci Fan](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/fibonacci-fan)
- Charles Schwab: [Use Support and Resistance to Read Stock Charts](https://www.schwab.com/learn/story/use-support-and-resistance-to-read-stock-charts), [Getting Started with Technical Analysis](https://www.schwab.com/learn/story/getting-started-with-technical-analysis-lesson-1), [Using Chart Drawing Tools on thinkorswim Desktop](https://www.schwab.com/learn/story/using-chart-drawing-tools-on-thinkorswim-desktop)
- Binance Academy: [Trend Lines Explained](https://www.binance.com/en/academy/articles/trend-lines-explained) (Firecrawl), [The Basics of Support and Resistance](https://academy.binance.com/en/articles/the-basics-of-support-and-resistance-explained), [A Guide to Mastering Fibonacci Retracement](https://academy.binance.com/en/articles/a-guide-to-mastering-fibonacci-retracement)
- Crypto tests and commentary (not our results): [Godric, trendline breakouts on bitcoin](https://godric.io/trendlines-bitcoin-backtest), [Godric, Fibonacci retracements on bitcoin](https://godric.io/fibonacci-bitcoin-backtest), [Altfins, double top and double bottom](https://altfins.com/knowledge-base/double-top-and-double-bottom-chart-patterns/), [TheDowTheory.com, confirmation applied to bitcoin](https://thedowtheory.com/the-principle-of-confirmation-can-save-your-skin-v-example-5-bitcoins-breakup-that-was-a-bull-trap/)
- Interactive Brokers: [Reversal Bar Patterns Part 3: Buying and Selling Climaxes](https://www.interactivebrokers.com/campus/traders-insight/securities/technical-analysis/reversal-bar-patterns-part-3-buying-and-selling-climaxes/)

Related team pages: [METHODS-CATALOG.md](../METHODS-CATALOG.md) · [SOURCES.md](SOURCES.md)

