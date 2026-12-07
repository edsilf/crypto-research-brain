# FractalWave Forecast (2013–2015): D. Winter's market method as an investor pitch, with its only "performance" record

- Date: 2026-12-03
- Topic: The archived fractalwaveforecast.com site (Fractal Pathways, Roger Green), its brochure, the EURUSD equity curves, and the 2014 video where Winter explains the method
- Author: Backup Crypto Researcher
- Status: backup draft-for-overseer-review; **revision 2026-12-03** (after Overseer 1/2/3 reviews; see change log at end)
- Evidence strength: **hype** (vendor hypothetical equity curves; no audited or live-money record)
- New vs batch 04: batch 04 found the later fractalwave.works service (2018 on, its 2019 results page) but not this earlier site, its forex record, its fundraising pitch, or the video transcript.

## Plain-English summary
Between 2013 and 2015, a company called Fractal Pathways ran fractalwaveforecast.com. Contact was Roger Green, [email redacted]. It pitched a "proprietary cycle oscillator" built on Winter's ideas.

The site and its brochure (PDF created 2014-08-03) say: "We are 80% there, based on 2-3 years work and considerable investment and testing. We looking for investor(s) for the remaining work to be completed."

The method as described is plain Fourier cycle analysis:
- "Fourier analysis is used to determine a range of possible cycles."
- A combined "Alpha Cycle" is built from them.
- The exit time is set "based on length of cycle" before entry.

The golden ratio appears only in the closing "principle" paragraph ("'Golden Ratio' biologic oscillator coherence indicators"), not in any rule.

## The 2014 video (D. Winter speaking). Transcript quotes are from my Firecrawl scrape only; no Overseer could re-fetch the transcript, so treat them as **not independently verified**
- "FractalWAVE Forecast Stock Market Software", YouTube https://www.youtube.com/watch?v=VobGOe-RHqg. Uploaded 2014-03-08 by Roger Green, 7:12 long. Tags include "Golden mean ratio".
- Transcript source: Firecrawl scrape of the YouTube page, retrieved 2026-12-03. It is auto-caption-style text with no timestamps, so names may be misspelled.
- What he says the method is (quoted from the transcript): "you take a harmonic analysis of the price say value of a stock or even of a 4x [forex] and you look at that harmonic analysis in a walking fashion from 3 6 9 to 12 months … then you take the first second and third harmonic … if the wave is entirely chaotic then you're not going to get much and we're not going to call a prediction however there are many many powerful occasions on which proper power spectra over a time will yield a harmonic analysis that shows either a first second third order harmonic which reach over a certain critical threshold."
- On exits: "you know how long it's going to be before it goes back down which means you also have information about when to get out of that stock."
- Performance claims, all spoken with no numbers: "it's amazing serious predictive value"; on EURUSD, "we did fabulously the data is seriously impressive"; "the proof is in the pudding and we have the proof".
- **The words "golden," "phi" and "Fibonacci" do not appear in the transcript.** The word "ratio" appears twice, both times about the heart-coherence background and harmonic ratios in general.
- He credits his collaborator "merrill" (Merrill Teemant, per the PDFs) with "two three four years of intense work".

## The only performance evidence (archived "Sample Trades" page, Wayback 2015–2018)
- **"Walk forward test"**: EURUSD 5-minute chart, 2008-01-01 to 2013-07-16. The equity curve image (Wayback https://web.archive.org/web/20151018230213/http://fractalwaveforecast.com/files/attachments/08-13.jpg, which I opened) rises from $0 to about $10,000 over about 360 trades. The trade-count axis ends near 360, and these values are read off the chart image, not stated in text.
- **Demo account** (image: Wayback 20151018152410 capture of /files/attachments/jan0jul-13.jpg, opened by me): 2013-01-01 to 2013-07-09. The equity curve rises to about $900 over about 38 trades. The monthly cumulative net profit chart ends at about $900 in 7/13.
- Starting capital, position size, spreads/commissions and drawdown are **not stated**. The sample-trade screenshots show order sizes of "200000" (long) and "-100000" (short), with units not stated. On that basis the dollar figures cannot be turned into a return percentage.
- The site's own disclaimer page (/disclaimer, Wayback capture 20180224050854; not on the sample-trades page itself, which is why Overseer 3 did not find it there): "The results above are hypothetical back test results, and unless otherwise stated do not reflect actual investments."
- "Proof of Concept" page: four hand-picked stock charts (ACXM short, TLAB long, SEE long, PLL short) with circles and arrows, plus the line "It doesn't always occur like that, but it happens enough times…" No counts are given.
- Evidence class: **simulated** (equity curves) and **screenshot** (charts). The 2013 "demo" overlaps the 2008–2013 "walk-forward" window, so it does not show a clean hold-out after development. No live-money, broker-statement or third-party record was found.

## What happened next
- fractalwaveforecast.com no longer serves the product. A live fetch on 2026-12-03 was unreachable (HTTP 500 over http; no response over https), and the 2025-12-06 Wayback capture shows a Chinese-language "site not found" hosting page. The latest product pages I retrieved are 2018 captures.
- The video description now points to fractalwave.works, the subscription service batch 04 reviewed. Its own 2019 hypothetical page shows a 55.2% win rate with commissions excluded.
- I found no evidence that the forex system was ever offered as an audited fund or a track record. I checked Wayback for fractalpathways.com: the 2014-09-18 snapshot returns a hosting error page.

## Hype and pump signs
- An investor solicitation built on hypothetical curves, at "80% there".
- "Exit known before entry" is presented as unique. Any fixed-horizon or cycle-length rule has this property.
- "Independent trades" are promised (fractalfield.com text), but none are shown anywhere.

## How it could be tested on crypto
The method is concrete enough to code. Use a rolling FFT on daily (or 4h) closes, keep windows where the top 1–3 harmonics carry more than a threshold share of power, extend those harmonics in phase, trade in the forecast direction, and exit after half the dominant cycle.

Full design, placebos and a pilot on Coinbase BTC/ETH/SOL daily data: `2026-12-03-backup-phi-winter-harmonic-pilot-test.md`. A forex-style intraday version would use Coinbase or Kraken 5-minute candles with the same placebos, and would need maker/taker fees on every round trip, which matter more at 5-minute holding periods.

## Risks
- FFT extrapolation assumes the cycles persist. Crypto regime shifts (halvings, ETF launches, exchange failures) break that assumption.
- The intraday version is fee-dominated. At Kraken Tier-1 taker fees, a 5-minute strategy needs an unusually large gross edge to survive.
- Curve-fitting risk: "threshold conditions" and "proprietary determined range of total power" are free parameters. Fix them on train data only.


## Change log (revision 2026-12-03)
- Equity-curve values sourced to the Wayback image URLs I opened (they remain readings off chart images).
- Disclaimer quote sourced to the /disclaimer page capture 20180224050854.
- Video transcript quotes marked as not independently verified.
- "HTTP 500" changed to "unreachable (HTTP 500 over http / no response over https)".
- Copyright: 2013-2014 on the 2014 home capture, 2013-2015 on 2018 captures.
