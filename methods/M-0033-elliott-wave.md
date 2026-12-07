# M-0033 Elliott Wave

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **descriptive only**

## CFO's note

Elliott Wave is a classic chart language that describes prices as a pattern of five-wave advances and three-wave pullbacks. The idea is that those wave counts can hint at whether a move is still unfolding or ending. It hasn't been given a finished test of its own in this catalog, so there is not enough data to say how it would have done. Related Fibonacci and phi tests are catalogued separately.

| Field | Detail |
|---|---|
| Also known as | phi-elliott-wave |
| What it is | Elliott Wave claims, researched in the Dec 3 ledger. |
| Where the idea came from | Elliott Wave literature. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | not in files |
| Run dates | not a finished backtest in the files |
| PREREG file(s) | raw/research/2026-12-03-phi-elliott-wave.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger verdict: not enough data. No results.md was found for a dedicated Elliott Wave study.
- **Results files listed:** raw/research/2026-12-03-phi-elliott-wave.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-phi-elliott-wave.md (research note; first 40 lines)</summary>

# Elliott Wave (5 waves up, 3 down; Fibonacci wave ratios)

- Date: 2026-12-03
- Topic: Predictive power of Elliott Wave and its best-known forecasters
- Status: draft-for-overseer-review
- Evidence strength: **weak** (the Fibonacci ratio claim fails a rigorous test; the flagship forecaster's audited timing record is poor; wave counts are subjective)

## Plain-English summary
Elliott Wave says markets move in a repeating 5-up, 3-down pattern at every time scale. Wave lengths are said to relate by Fibonacci ratios (wave 2 retraces 50–61.8% of wave 1, wave 3 is 1.618× wave 1, and so on). D. Winter claims Elliott/Prechter's success comes from his golden-ratio principle.

Two problems:
1. Analysts can re-label waves after the fact, so the theory is hard to falsify.
2. When tested, the Fibonacci wave ratios do not show up more than chance, and the audited market-timing record of *The Elliott Wave Financial Forecast* (Elliott Wave International) is poor over the periods Hulbert measured (see table). That Hulbert series is the newsletter, not a personal track record labelled as Robert Prechter's own account.

## Evidence

| Source | Finding | Class |
|---|---|---|
| Batchelor & Ramyar, "Magic numbers in the Dow," Cass Business School, Sept 2006. https://openaccess.city.ac.uk/id/eprint/16276/1/magic%20numbers%20in%20the%20dow.pdf | Directly tests Elliott/Fibonacci price and time ratios on DJIA 1915–2003; no more clustering at Fibonacci ratios than chance. | measured |
| Hulbert Financial Digest, via Mark Hulbert, "Stock Market Timing Study" (2000 to Jan 2016). https://hulbertratings.com/stock-market-timing-study/ | *The Elliott Wave Financial Forecast* (not *The Elliott Wave Theorist*, and not a personal Prechter account), timing only: traders (short on sells) **−5.40%/yr, max drawdown −70.38%**; investors (cash on sells) **+1.72%/yr**, max drawdown −3.41%. The Wilshire 5000 total return over the same window is not stated on that page. Other newsletters on the same table were lower (e.g. Crawford Perspectives shorting −11.35%/yr). Commissions excluded. | measured (independent audit) |
| Hulbert, AAII Journal, April 1999. https://www.aaii.com/journal/article/can-investment-newsletters-successfully-time-the-market- | *Elliott Wave Theorist*, investors (cash on sells), 1984–1998: **10.7%/yr**, risk-adjusted 90.6 vs Wilshire 5000 = 100, so it underperformed on a risk-adjusted basis. | measured |
| MarketWatch (Tomi Kilgore), June 18, 2015, quoting Hulbert. https://www.marketwatch.com/story/why-you-should-care-that-robert-prechter-is-warning-of-a-sharp-collapse-in-stocks-2015-06-08 | Over ~35 years, cash-on-sell Prechter timing gave **7%/yr vs 11.5%/yr** buy-and-hold. | measured (reported) |
| Blog quoting Hulbert (wavesnaps.blogspot.com, Feb 2011; quotes a 2010 article). http://wavesnaps.blogspot.com/2011/02/lousy-track-record-for-robert-prechter.html | Prechter trading advice 1/1985–5/2009: **−15.4%/yr** vs Wilshire +9.7%/yr; the blog's "last place" wording is a second-hand quote of a 2010 Hulbert article for that period, not a claim about the 2000–2016 table. On the 2000–2016 Hulbert table, other newsletters were lower (e.g. Crawford Perspectives shorting −11.35%/yr, National Trendlines OEX shorting −8.27%/yr; figures from Overseer 3's check of the same page). The verified 2000–2016 trader record (−5.40%/yr, −70.38% max drawdown) is **poor**, not uniquely the worst in that table. | measured (2000–2016 figures verified on Hulbert's page; 1985–2009 "last place" is second-hand) |
| ResearchGate "Efficacy of Elliott Wave Theory… A Retrospective Review" (2026). https://www.researchgate.net/publication/403528355 | Per the search summary: rule-based wave detection shows modest above-chance results in some tests, and practitioners agree only moderately on counts. I did not read the full text and could not verify the numbers. | claim (unverified) |

## How to test
- Ratio claim: objective swings, then test Fibonacci clustering of wave ratios against a bootstrap or placebo (done by Batchelor & Ramyar; batch 04 does a crypto version for retracement depth and duration).
- Forecasting claim: score dated, published forecasts out of sample (the Hulbert approach). Do not score after-the-fact re-counts.
- Subjectivity: give several analysts the same unlabeled chart and measure agreement (Cohen's kappa) and accuracy. Not measured in any source I could verify.

## Risks
- Relabeling: "alternate counts" make most outcomes compatible with the theory.
- Survivorship bias: famous calls (Prechter 1987) are remembered, misses are not.
- Crypto: Elliott counts are very popular on crypto X/YouTube, with no audited track records found.



</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0033.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0033.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-phi-winter-primary-sources.md` | mentions 1 line(s): L24; e.g. “/ 1 / goldenmean.info/stockmkt/stockmkt.html, "THE PRINCIPLE OF THE GOLDEN MEAN IS THE ONLY PATH TO PREDICTABI” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-04-phi-golden-ratio.md` | mentions 3 line(s): L4, L24, L55; e.g. “- Topic: D. Winter's phi-market claims; Fibonacci retracements, time cycles, Elliott Wave; a crypto test on B” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md` | mentions 3 line(s): L11, L22, L33; e.g. “His market claim, in his own words, is that "THE PRINCIPLE OF THE GOLDEN MEAN IS THE ONLY PATH TO PREDICTABILI” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-elliott-wave.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 7 line(s): L1, L4, L9, L13, L20, L21 (+1 more); e.g. “# Elliott Wave (5 waves up, 3 down; Fibonacci wave ratios)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-04-phi-golden-ratio-verdict.md` | mentions 3 line(s): L26, L42, L126; e.g. “/ Elliott Wave / weak / **ACCEPT the negative finding; REJECT for trading** / Hulbert figures verified. Counts” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-04-phi-golden-ratio-review.md` | mentions 6 line(s): L7, L32, L102, L110, L111, L146; e.g. “- 2026-12-03-phi-d-winter-golden-ratio-markets.md, phi-fibonacci-retracements, phi-fibonacci-time-cycles, ph” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-04-phi-golden-ratio-review.md` | mentions 4 line(s): L17, L27, L54, L55; e.g. “/ 4 / Elliott Wave (counts and Fib wave ratios) / weak / measured null on ratios; audited forecaster record po” |
| 2026-12-04 | Research note | `raw/research/d-winter/2026-12-04-goldenmean-stockmkt.md` | mentions 3 line(s): L157, L251, L256; e.g. “The WHY behind Prechter & Elliott Wave...” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | mentions 1 line(s): L16; e.g. “/ PHI-TIME / as above; also section 3 "Elliott Wave, Fibonacci time cycles, round-number levels" (Fibonacci ti” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-researcher-variant-catalogs-review.md` | mentions 1 line(s): L145; e.g. “- Wyckoff phases, Elliott waves, trendline parallel/Raff, CH-PAR fade arm, S31 absorption proxy, DOW zigzag al” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | mentions 3 line(s): L42, L43, L44; e.g. “/ 13 / https://terminalgremlin.com/lab/elliott/ / Elliott waves: do the zones and the wave trades hold up? / T” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | mentions 1 line(s): L43; e.g. “/ B2#15 / https://github.com/baptiste-dehay/fractal-financial-markets-elliott-wave-validation / Fractality, Mu” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/algosys-fib.txt` | mentions 2 line(s): L224, L225; e.g. “How Elliott wave theory uses the same ratios is described on our page about” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/db-wiki.txt` | mentions 1 line(s): L118; e.g. “Elliott wave principle” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/dow-wiki.txt` | mentions 1 line(s): L251; e.g. “Elliott wave principle” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/fib-sc.txt` | mentions 2 line(s): L15, L73; e.g. “Elliott Wave Principle” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/fib-wiki.txt` | mentions 3 line(s): L53, L81, L123; e.g. “Elliott wave principle” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/fibfan-sc.txt` | mentions 2 line(s): L12, L81; e.g. “Elliott Wave Principle” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/fibret-sc.txt` | mentions 2 line(s): L15, L73; e.g. “Elliott Wave Principle” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/pf-wiki.txt` | mentions 1 line(s): L204; e.g. “Elliott wave principle” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/sr-wiki.txt` | mentions 1 line(s): L229; e.g. “Elliott wave principle” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/ta-wiki.txt` | mentions 4 line(s): L221, L789, L1344, L1620; e.g. “Elliott wave theory” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/tl-wiki.txt` | mentions 1 line(s): L107; e.g. “Elliott wave principle” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/tps-fs.txt` | mentions 1 line(s): L19; e.g. “Elliott Wave” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/wy-sc.txt` | mentions 1 line(s): L178; e.g. “Elliott Wave Analysis Articles” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L297, L303; e.g. “### Elliott Wave” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 4 line(s): L132, L133, L134, L309; e.g. “### Elliott Wave, Fibonacci time cycles, round-number levels” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1239; e.g. “/ Phi / Elliott Wave / not enough data / — / raw/research/2026-12-03-phi-elliott-wave.md /” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L591; e.g. “/ M-0033 / Elliott Wave / descriptive only / descriptive-only entry: no locked rule set or code that opens pos” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L109; e.g. “/ M-0033 / Elliott Wave / descriptive only / descriptive-only entry: no locked rule set or code that opens pos” |

Trail size: 30 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×15; Overseer review / clearance ×4; PREREG / plan ×1; Research note ×5; Results ×1; SOURCES.md line ×1; Study file ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
