# D. Winter: the golden ratio (phi) applied to stock markets

- Date: 2026-12-03
- Topic: What D. Winter (goldenmean.info, fractalfield.com, Implosion Group) claims about phi and markets, and what evidence exists
- Status: draft-for-overseer-review
- Evidence strength: **hype** (no measured test of his phi market claim exists, his own or anyone else's)

## Plain-English summary
D. Winter is a self-described "fractal field" physics author. He sells and teaches sacred geometry, "heart coherence" and "implosion" ideas; his physics is not accepted in the mainstream.

His market claim, in his own words, is that "THE PRINCIPLE OF THE GOLDEN MEAN IS THE ONLY PATH TO PREDICTABILITY IN THE STOCK MARKET." His reasoning: a market is a "biological oscillator." It becomes predictable ("self-aware") at the moments its price or volume waves show golden-ratio "recursion," as phi ratios either between harmonics in a power spectrum or between successive amplitude peaks. He says this explains why Elliott Wave works ("Prechter, elliott wave theory.. they use my work..").

Later (2008 onward), the idea became a software project. It looks for "coherence" in price and volume with FFT power spectra and the cepstrum (a "2nd order power spectrum"). A stock signal service, FractalWave (fractalwave.works), now sells subscriptions and names "coherence indicators and precise harmonics." Its pages do not mention phi.

**His market material is thin.** It is one essay page plus two chart-screenshot PDFs. There is no stated trading rule, no sample, no hit rate, and no out-of-sample test of the phi idea. The only performance numbers anywhere come from the commercial FractalWave signal service. They are hypothetical, exclude commissions, and contradict each other.

## Exactly what he claims, and where

| Claim | Source (dated) | Evidence class |
|---|---|---|
| "The principle of the golden mean is the only path to predictability in the stock market". This "PHI wave of perfect recursive embeddedness" is "the only wave geometric path from chaos… to self-awareness". | https://goldenmean.info/stockmkt/ (essay later expanded). The lines "SPRING 96" and "from D. Winter" appear in the raw HTML of that page, re-checked 2026-12-03 (`SPRING 96<br />` then `from D. Winter`). They were missed in one overseer fetch of the rendered text. | claim |
| Prechter's Elliott Wave found markets predictable when wave duration/volume "approached golden mean"; "they use my work". | same page, 1996 essay section | claim (no citation; Prechter's published work does not credit Winter as far as I could find) |
| A stock's wave becomes predictable when its power-spectrum harmonics, or its successive amplitude peaks, are in golden ratio. Detect this with FFT/cepstrum and "IdentiPhi" software (with the Owner Kunkle, biowaves.com). | same page, "Golden Path from CHAOS: New solution to Stock Market Analysis" section (undated, after 2008) | claim |
| His programmer (Merrill Teemant) outlines what is *needed* to test viability: get data, walk-forward testing, FFT fitting, "which will help determine if the theory is valid." | same page | admission that the theory was **untested** at the time of writing |
| "FractalStockAnalysis.pdf": 21 pages of daily charts for about 12 US stocks (AYE, BLL, CHRW, EXPD, EXPE, LEN, MAS, MEE, NOVL, NWSA, RDC, WAG, ADI), Sep 2009 to Aug 2010, with FFT "inverse sine" overlays and software screenshots. | https://goldenmean.info/stockmkt/FractalStockAnalysis.pdf (charts dated 2009–2010; PDF itself undated) | screenshot (no forecast-vs-outcome statistics, no out-of-sample marking) |
| "Our FRACTAL PATHWAYS: Negentropy in the STOCK MARKET Software, Update April 2017". "5 year programming work"; his role in the film *Pi* "uniquely symbolizes" it. | https://www.implosiongroup.com/ (section dated April 2017) | claim |
| FractalWave service: "Testing for past results averaged 70% to 85% success rate!" | https://fractalwave.works/how-it-works/ — re-checked 2026-12-03: the sentence sits in the page body under the heading "Bringing Clarity and Richness to Stock Analysis," just above the "View Our Results" link (sample signals on the same page are dated May 2020). One overseer fetch did not see this line; it is in the HTML. The site homepage also carries a banner, "Results up to 70% Success Rate!" (re-checked 2026-12-03), a second internal inconsistency with both the 70–85% line and the 55.2% 2019 page. | claim (no method shown) |
| FractalWave's own 2019 page: 315 hypothetical trades, 174 wins / 141 losses (**55.2%** win rate), +$4,005 on $1,000 per trade, 5% stop, **commissions and subscription excluded**. | https://fractalwave.works/results-2019/ (covers Jan 1 to Dec 13, 2019; charts uploaded Nov 2020) | simulated (vendor-run, not audited). The 55.2% figure contradicts the "70–85%" headline on the same site. |

## Has anyone independently checked it?
- Not that I found. Searches for D. Winter + stock market + golden ratio (Firecrawl, web) return only his own sites, re-posts, and sacred-geometry forums. I found no academic citation, no audit (e.g. Hulbert), and no third-party backtest.
- The FractalWave page links the software to Winter's "original invention." Its results pages are vendor hypotheticals with no costs. Whether Winter still runs it is not stated.
- **Related independent tests do exist** for the general idea he leans on, that markets turn at golden-ratio proportions. They are negative: Batchelor & Ramyar (2006) on the Dow, and Tsinaslanidis et al. (2022) on three equity markets. See `2026-12-03-phi-fibonacci-retracements.md` and `2026-12-03-phi-elliott-wave.md`.

## How to test his specific idea (if anyone wants to)
1. Define "phi coherence" mechanically. For example, in a rolling window (say 128 daily bars), take the power spectrum of log returns or volume. Flag a window when the ratio of the top two spectral peak frequencies is within ±3% of 1.618, or when successive swing amplitudes are in ratio 1.618 ± 3%.
2. Test whether flagged windows are followed by more predictable returns than unflagged ones. Measure this as better out-of-sample directional accuracy or lower forecast error of a simple AR or sine-extrapolation model.
3. Placebo: the same flag at random ratios (1.3–2.0). Walk-forward only, with costs.
4. Note: on random-walk data, spectral peak ratios near 1.618 will appear by chance at a predictable rate, so the placebo ratio comparison is essential.

This was **not** run in batch 04 (time). The batch-04 crypto test covers the simpler Fibonacci-level and phi-time versions of the idea instead.

## Risks
- Unfalsifiable framing ("self-aware market," "implosion," "phase conjugation"). As written, the essay cannot fail a test.
- Commercial conflict: the theory feeds a paid signal service whose own numbers are hypothetical and pre-cost.
- Spectral methods on short windows produce spurious peaks, so phi ratios between peaks will show up by chance.
- Authority signals (the *Pi* movie credit, "famous for inventing heart coherence") are not evidence about markets.
