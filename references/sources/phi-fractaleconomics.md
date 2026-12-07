# Gist: D. Winter's market method, from the sites the Owner confirmed

Written: 2026-12-04, about 10:20 PM MST (America/Denver). Scraped with Firecrawl after the Owner confirmed his sources at 10:07 PM MST. Auto-captions from the 2014 video can misspell words. This is what the sources claim, not a team verdict.

## The three sources the Owner confirmed

- [FractalWAVE Forecast Stock Market Software](https://www.youtube.com/watch?v=VobGOe-RHqg) — D. Winter speaking, uploaded by Roger Green on March 8, 2014, 7:12 long. Transcript: [raw/research/d-winter/2026-12-04-fractalwave-forecast-video-transcript.md](../../raw/research/d-winter/2026-12-04-fractalwave-forecast-video-transcript.md) (English auto-captions).
- [Golden Path from CHAOS, the stock-market essay](https://www.goldenmean.info/stockmkt/) — signed "Spring 96 from D. Winter," later expanded. Raw: [2026-12-04-goldenmean-stockmkt.md](../../raw/research/d-winter/2026-12-04-goldenmean-stockmkt.md).
- [fractaleconomics.net](https://www.fractaleconomics.net/) — the Owner said this is "where he goes over all that stuff." Raw: [2026-12-04-fractaleconomics-net.md](../../raw/research/d-winter/2026-12-04-fractaleconomics-net.md).

Related pages linked from those, also scraped this turn:

- [Fractal Path Software MOU](https://goldenmean.info/stockmkt/fractalpathMOU.html) — the most concrete write-up of the algorithm.
- [FractalStockAnalysis.pdf](https://goldenmean.info/stockmkt/FractalStockAnalysis.pdf) and [fractalstock2.pdf](https://goldenmean.info/stockmkt/fractalstock2.pdf) — chart examples from 2009–2010.
- [FractalWave, how it works](https://www.fractalwave.works/how-it-works) and [2019 results](https://fractalwave.works/results-2019/) — the later signal service named as Winter's invention.

## What the method claims, in plain words

Winter says a market is a living wave, like a heartbeat. Most of the time the wave is messy, or "chaotic," and he would not make a call. Sometimes the wave "comes out of chaos": its ups and downs line up in a tidy, self-similar way. He says that tidy shape is the golden ratio, about 1.618, the same pattern he claims shows up in a coherent heartbeat. When that happens, he says the next move becomes predictable.

[fractaleconomics.net](https://www.fractaleconomics.net/) is mostly this same philosophy applied to money and sharing, not a trading manual. It argues that healthy distribution has a golden-ratio, rose-like geometry. A December 20, 2016 note mentions Bitcoin as a more efficient way to share than some governments, but it gives no buy or sell rule.

The trading method lives on the essay, the MOU, the video, and the FractalWave service.

## How it uses phi, and how it times buys and sells

There are two layers.

**The phi / golden-ratio layer (the essay).** Look at a stock's price or volume wave and ask two questions: are the main cycle frequencies in golden ratio to each other, and are successive swing heights in golden ratio? A second-order spectrum (cepstrum) is used as a "coherence" score. The essay says this is how you know the wave has become predictable. In the 2014 video Winter never says the words "golden ratio," "phi," or "Fibonacci." He talks about "internal phase coherence" and "what those ratios looked like" among the first, second and third harmonics. The MOU is the place that names the golden-mean ratio as the filter to use, and credits IdentiPHI software (the Owner Kunkle) for looking at harmonic ratios "which are not powers of 2… like golden mean ratio."

**The timing layer (the MOU and the video).** This is a cycle forecast:

1. Run a frequency analysis (FFT) on a rolling, or "walking," window of price and volume. The video uses windows on the order of 3, 6, 9 and 12 months. One PDF example uses 200 days of prices.
2. Keep only cases where the top harmonics (the first, second and third) are strong enough to pass a "critical threshold." If the wave looks chaotic, make no prediction.
3. Optionally keep cases where those harmonic ratios look like the golden ratio, not plain doublings (2, 4, 8).
4. Rebuild a smooth wave from those main cycles (inverse FFT), line it up in phase with the real price, and read the next move off that rebuilt wave.
5. **Buy** when the rebuilt wave is turning up. **Sell or exit** when the cycle says the wave will turn down. The exit time is known at entry, because the cycle length is already measured. The later FractalWave service emails a next-day entry, a target price and an exit date (average hold about 17 trading days). Its own backtest note uses a 5% stop. It also allows short trades.

## Concrete rules and parameters we could test

These are stated in the sources. The exact "critical threshold" and some software steps are still called proprietary.

- Windows: 3, 6, 9 and 12 months (video), or 200 days (fractalstock2.pdf). Use more than one window width (MOU).
- Inputs: price and volume, not price alone (MOU).
- Entry filter: top 1–3 harmonics above a fixed power threshold; skip chaotic windows.
- Phi filter: ratio of the top harmonic frequencies within a tight band of 1.618, and/or successive swing heights near 1.618; ignore plain power-of-2 ratios.
- Direction: trade in the direction of the rebuilt (inverse-FFT) wave.
- Exit: at half or one full dominant-cycle length, set at entry. Optional 5% stop, as FractalWave does.
- Universe: the PDF example scanned 500 stocks and kept the "top 20" that looked harmonic. On crypto this would be a point-in-time coin list, not a 2026 list applied backward.
- Placebo: run the same rule with fake ratios (for example 1.3–2.0) so a golden-ratio result is not just "any tidy cycle."

The FractalWave 2019 page reports 315 hypothetical trades, 174 wins / 141 losses (**55.2%**), with a 5% stop, $1,000 per trade, commissions and the subscription fee excluded. That figure conflicts with a "70% to 85%" headline on the same site. It is a vendor hypothetical, not an audited record.

## What this means for PHI-TIME, PHI-SWING, PHI-CONFLUENCE and PHI-NEST

- **PHI-TIME** (turns at phi-spaced times after a swing): Winter's own exit is the length of the dominant cycle, not a 0.618 / 1.618 / 2.618 multiple of the time since a high or low. A closer test would add a "cycle-length exit," using half or one full cycle from entry.
- **PHI-SWING** (phi spacing between swing highs and lows, in time and in size): this is the closest of the four to the essay's "golden ratio between amplitude peaks." Keep it, and consider adding volume swings, not only price swings.
- **PHI-CONFLUENCE** (the round-2 cycle-ratio flag plus 0.618 / 1.618 price levels): Winter's confluence is harmonic-ratio *plus* amplitude-peak phi *plus* a coherence (cepstrum) score, and he uses volume as well as price. Fibonacci retracement levels are not what he describes. A closer version would combine the cycle-ratio flag with the amplitude-peak flag and a volume-harmonic flag, and drop the retracement overlay or keep it only as a separate extra.
- **PHI-NEST** (phi-nested cycles agreeing on 4-hour, daily and weekly charts): this is close to the video's walking FFT across 3-, 6-, 9- and 12-month windows. A closer test would require the same directional rebuilt wave on more than one window length at once, not only on our usual 4-hour / daily / weekly chart set.

Round 2's W-4h / W-1d / W-1w test (two strongest cycles about 1.618 apart, then buy in that direction) is a fair first cut of the harmonic-ratio idea. It is not the full method: it did not rebuild the wave for an exit time, did not use volume, and did not use several window widths at once.

## 2014 video, short summary

Winter, with Roger Green, says he first measured "heart coherence" with a second-order power spectrum (cepstrum). He then applied the same idea to markets, which he calls a "biologic oscillator." The method is a walking FFT on price (and, he notes, forex) over 3 to 12 months. If the first, second and third harmonics pass a threshold, you read the rebuilt wave for both direction and duration, so you know when to get in and when to get out. If the wave is chaotic, you make no call. He claims strong (unnamed) results on stocks and then on EURUSD, and invites viewers to look at data on fractalwaveforecast.com. He does not give numbers, and he does not say "phi" or "golden ratio" in the spoken transcript. Auto-captions retrieved 2026-12-04, 10:20 PM MST.
