# M-0031 D. Winter phi-market claims (Dec 3 review)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This is an early review of D. Winter’s phi-market claims, plus a small pre-registered cell test. The idea, as in the later cycle tests, is that golden-ratio timing and harmonics might forecast turns. The small test found no passing cell and was underpowered (about 15 to 75 trades), and overseers rejected that version for trading at that stage. The fuller later tests are M-0019 through M-0026 and M-0120. This early look did not find a working edge, and the sample was small.

| Field | Detail |
|---|---|
| Also known as | Winter v3; phi-d-winter-golden-ratio-markets |
| What it is | Overseer review of Winter/phi v3 as a trading claim, plus a small pre-registered cell test. |
| Where the idea came from | D. Winter golden-ratio market writings. |
| Suggested by | D. Winter material; Dec 3 research |
| Pre-registered / locked | not in files as a later Round 2 / WINTER-CYCLE lock |
| Run dates | Dec 3, 2026 (review / early test) |
| PREREG file(s) | raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** underpowered (n=15–75)
- **In plain words:** Overseers rejected Winter/phi v3 for trading at that stage. The pre-registered test found no passing cell and was underpowered (n=15–75). Later Round 2, phi-designs, and WINTER-CYCLE are the fuller tests (M-0019–M-0026).
- **Results files listed:** raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0019](M-0019-winter-phi-on-4-hour-bars.md) Winter phi on 4-hour bars (tested); [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested)

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md (research note; first 40 lines)</summary>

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



</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0031.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

NOT APPLICABLE because this is a review of published claims with no trades.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested as a claims review; there are no trading rules to simulate

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0031.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

NOT APPLICABLE because this is a review of published claims; it has no trading rule and no trades to label.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-phi-winter-primary-sources.md` | mentions 1 line(s): L8; e.g. “- Builds on: `2026-12-03-phi-d-winter-golden-ratio-markets.md` (batch 04). That note already covers the 1996” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-04-phi-golden-ratio.md` | mentions 1 line(s): L21; e.g. “/ `2026-12-03-phi-d-winter-golden-ratio-markets.md` / Winter claims phi is "the only path to predictability ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-crypto-test.md` | mentions 1 line(s): L157; e.g. “- **No phi spectral or "coherence" test.** D. Winter's specific FFT idea was not tested here; see `2026-12-03” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-04-phi-golden-ratio-review.md` | mentions 1 line(s): L7; e.g. “- 2026-12-03-phi-d-winter-golden-ratio-markets.md, phi-fibonacci-retracements, phi-fibonacci-time-cycles, ph” |
| 2026-12-04 | Research note | `raw/research/2026-12-04-crosscheck-backup-deep-dives.md` | mentions 1 line(s): L43; e.g. “- Winter v3 pre-registered results and v2 phi-peak placebo (not re-run: 4-hour bars, a 454-second run; assign ” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-phi-coherence-fft/test_plan.md` | mentions 1 line(s): L4; e.g. “Does D. Winter's "phi coherence" idea — a golden-ratio relationship between the top two frequencies in a roll” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/phi-d-winter.md` | mentions 1 line(s): L26; e.g. “Read from: `raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md`, `raw/research/2026-12-03-backup-p” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 3 line(s): L71, L73, L264; e.g. “Team files used for definitions (read only, not external sources): T1 `backtests/round2-2026-12/PREREG-round2-” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L280, L287; e.g. “### D. Winter phi-market claims” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L123; e.g. “- **Related pages:** [round 2 phi variant](../backtests/round2-2026-12/variants/VARIANT-W-winter-phi.md) · [ro” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1237; e.g. “/ Phi / D. Winter phi-market claims / not enough data / Overseers rejected Winter/phi v3 for trading. The pre” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L71, L589; e.g. “/ M-0031 / D. Winter phi-market claims (Dec 3 review) / tested; underpowered (n=15–75) / Overseers rejected W” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L107; e.g. “/ M-0031 / D. Winter phi-market claims (Dec 3 review) / tested / tested as a claims review; there are no trad” |

Trail size: 14 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×2; Overseer review / clearance ×1; PREREG / plan ×1; Research note ×5; Results ×1; SOURCES.md line ×1; Study file ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
