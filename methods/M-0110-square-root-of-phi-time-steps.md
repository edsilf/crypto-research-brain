# M-0110 Square-root-of-phi time steps

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **descriptive only**

## CFO's note

This is a lower-priority Winter idea: space cycle timing by the square root of the golden ratio (about 1.272) instead of 1.618. The idea is that a milder spacing might fit market turns better. It was mentioned in a review as a lower-priority idea only and has not been run. It hasn't been tested yet.

| Field | Detail |
|---|---|
| Also known as | sqrt(phi) steps; 1.272 time ratio |
| What it is | A lower-priority Winter idea: use sqrt(phi) = 1.272 as the spacing ratio for cycle timing. |
| Where the idea came from | references/2026-12-05-d-winter-fractal-economics-review.md |
| Suggested by | the Owner's Winter review, Dec 5, 2026 |
| Pre-registered / locked | not locked (idea note only; not in the WINTER-2 PREREG) |
| Run dates | not run |
| PREREG file(s) | not in files (no prereg) |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not applicable
- **In plain words:** Not run; mentioned in the Winter review as a lower-priority idea only.
- **Results files listed:** references/2026-12-05-d-winter-fractal-economics-review.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested)

### Numbers pulled verbatim from the result files

<details><summary>Top of references/2026-12-05-d-winter-fractal-economics-review.md (research note; first 40 lines)</summary>

# D. Winter's market ideas compared with what the team has tested

Written 2026-12-05, about 12:20 PM MST (America/Denver). Research only: no trades, no PREREG, PREREG-LOG, FINDINGS or backtests file was touched. Free sources only. Wording is descriptive on purpose: it says what has or hasn't worked so far and what seems untested, not what to do.

## 1. What was read

| Site | Result 2026-12-05 | How |
|---|---|---|
| https://www.fractaleconomics.net/ (also http:// and http://www. tried) | https works; the two http:// variants returned HTTP 500 | WebFetch, curl |
| https://www.goldenmean.info/ and /stockmkt/ | works | WebFetch |
| https://goldenmean.info/coincidence/ | works | WebFetch |
| https://www.fractalfield.com | works | WebFetch |
| fractalwave.works (how it works, 2019 results) and the MOU / PDFs | re-read from the Dec 4 saved scrapes | local files |
| fractalwaveforecast.com, fractalpathways.com | no response | curl |
| goldenmean.info market/money/timing page search | only the three stock-market pages already known | one Firecrawl map call |

Firecrawl: 1 call (a map, no page scrapes). Everything else was WebFetch, curl or the Dec 4 scrapes in `raw/research/d-winter/`. Wayback was not needed. SOURCES.md has the new entries (appended).

**Main finding about the sources:** Winter's own sites hold one real market method (the FFT cycle forecast, section 2, ideas 1–8). fractaleconomics.net is about money and sharing philosophy and states no trading or timing rule. The "fractality in time" pages state no market dates or day counts. So there is less to test than the sites' size suggests, and most of the testable material was already used by WINTER-CYCLE.

## 2. Every testable market idea, with the source and how it compares

Source key: ESSAY = goldenmean.info/stockmkt (signed "Spring 96", later expanded); MOU = fractalpathMOU.html; PDF = FractalStockAnalysis.pdf / fractalstock2.pdf (2009–2010 charts); VIDEO = 2014 FractalWAVE talk (Winter and Roger Green, YouTube VobGOe-RHqg, uploaded March 8, 2014); FW = fractalwave.works (the licensed signal service).

Numbers below for WINTER-CYCLE are from `results-train.json` (train block only, Kraken costs). The final winter-cycle results.md did not exist at writing time, and a holdout run had started (results-holdout.LOCK present). The phi-designs numbers are from its results.md.

| # | Winter idea (quote or close paraphrase) | Where | Compared with our tests | How it did so far |
|---|---|---|---|---|
| 1 | Walking FFT of price **and volume** over windows of "3, 6, 9 to 12 months" ("walk that fft forward"); one PDF example uses 200 days | VIDEO, MOU 2a, PDF | **Tested, similar.** WINTER-CYCLE 1d, 200-day windows, plus MULTI on 91/183/274/365 days; demeaned log price, Hann, random-walk-whitened | 200-day variants: PHI-HALF 62 train trades (mean −0.03% per trade), PHI-FULL 67, STRONG-HALF 503. MULTI produced 1 signal. None positive after costs on a meaningful count |
| 2 | Keep a cycle only if its first, second, third harmonics pass a "critical threshold"; if the wave is chaotic, make no call | VIDEO, MOU 2b | **Tested differently.** Winter keeps his threshold private; the team used a stand-in (TAU = ln 100, about the 99% point of a whitened bin, top 3 kept) | The stand-in is the team's, not Winter's. Strong-cycle windows alone gave 503 train trades with mean about −0.02% per trade |
| 3 | Golden ratio between harmonics: ratios "not powers of 2 … like golden mean ratio" | MOU 2c, ESSAY | **Tested the same way in spirit.** WC PHI variants (pair of kept cycles within 3% of 1.618, doublings excluded); round-2 W; PHI-CONF; PHI-NEST | PHI-HALF and PHI-FULL: about 60–70 trades each in train, mean slightly negative. PHI-CONF-4h 71 train trades, −12.5%; PHI-NEST-4h 67, −7.4% |
| 4 | Golden ratio between amplitude peaks ("TWO: golden ratio between amplitude peaks") | ESSAY | **Tested differently.** WC-AMP (swing heights of the rebuilt wave) and PHI-SWING-S (price leg ratio) | WC-AMP 24 train trades (mean +0.03%, t 0.15, too few). PHI-SWING-S 250 train trades, −41%, t −4.9 |
| 5 | Same math on **volume** as on price ("both the volume change and price change") | ESSAY, MOU 2a | **Tested, too thin.** WC-PV (volume cycle must line up with a price cycle) | 4 train trades; can't be judged. Volume swings as phi-ratio legs are untested |
| 6 | Cepstrum (second-order spectrum) as the "coherence" score that says the wave is leaving chaos | ESSAY, VIDEO | **Not tested.** Prereg lists it as "no computable rule in the sources" | seems untested |
| 7 | Inverse-FFT the main harmonics, overlay in phase on price, "the rebuilt waveform … point[s] significantly to where its next predicted move is"; buy when it turns up, exit when it turns down, exit time known at entry | MOU 2d, VIDEO, FW | **Tested.** Rebuilt wave from top 3 cycles; enter when rising off below the midline; exit half or one full dominant cycle; 5% stop; long only | See 1–3. Median hold in WC-PHI-HALF was 3 days, much shorter than FW's average of 17 |
| 8 | Combine only the first two harmonics ("COMBINING 2 harmonics in inversing"; "amplitude of the first 2 harmonics" as the predictive size) | PDF | **Not tested** in that form (WC keeps the top 3 and uses the wave's direction, not its predicted amplitude as a target) | seems untested |
| 9 | Scan many markets, keep the "top 20 of 500" that look harmonic | PDF (fractalstock2) | **Tested differently.** Every coin is tested every day against a fixed threshold; no cross-coin ranking | seems untested as a rank |
| 10 | FractalWave signals: next-day entry, a target price, an expiry date, cycle lengths 9–19 trading days in the sample, average hold about 17 days, "potential profit of 3% and greater," 5% stop in its backtests, shorts allowed | FW | **Partly tested.** WC used the 3% projected-move filter and 5% stop; long only; windows of 200+ days; no price target | Windows that produce 9–19 day cycles (roughly 40–90 days) were not run. Shorts: spot long-only in WC; the shorts-futures set did not mention Winter in its files |
| 11 | Walk-forward only: "we can only use the data up to the point in time we are looking at" (Merrill Teemant) | ESSAY | **Followed** (causal windows, tested for lookahead) | n/a |
| 12 | Elliott/Prechter link: stock volume waves "whose duration and or volume approached golden mean" become predictable | ESSAY, /coincidence | **Tested differently.** PHI-SWING-T (time ratio), -S (size), -ST (both) on price legs | PHI-SWING-ST 36 trades, T 511 (−61%), S 250. Volume-based duration/size ratios untested |


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0110.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0110.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-phi-winter-physics-basis.md` | mentions 1 line(s): L22; e.g. “/ "Planck Length (1.616252 x 10^-35 meter) x Golden Ratio (1.618033989) ^ 116 power = .282537 Angstrom - The F” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 1 line(s): L214; e.g. “/ Coinbase BONK-USD / 10,000 / 21.4% / 7,860 / 1.272 / 26 /” |
| 2026-12-04 | Research note | `raw/research/2026-12-04-crosscheck-backup-deep-dives.md` | mentions 1 line(s): L216; e.g. “/ WT5 / Physics: Planck length (1.616255e-35 m) × phi^N = 0.28254 Å (N=116), 0.45716 Å (117), 0.73969 Å (118);” |
| 2026-12-05 | Overseer review / clearance | `references/2026-12-05-d-winter-fractal-economics-review.md` | listed in the catalog (results_path); mentions 2 line(s): L44, L84; e.g. “/ 16 / Time "is now quantized and predictable – you can set your calendar"; a "spiral calendar" at the square ” |
| ~2026-12-05 12:27 | Results | `backtests/2026-12-04-pulse-set/results.md` | mentions 1 line(s): L72; e.g. “/ DV-1d / -0.000527836 (t -0.872377, n 150) / -0.00109413 (t -1.81637, n 150) / -0.00166043 (t -2.76417, n 150” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | mentions 6 line(s): L202, L320, L322, L330, L353, L448; e.g. “/ PH-CONF-LEVELS / Level set variants: L1 = B - r x leg with r in {0.382, 0.5, 0.618, 0.65, 0.786} and an exte” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L659; e.g. “/ M-0110 / Square-root-of-phi time steps / descriptive only / descriptive-only entry: no locked rule set or co” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L177; e.g. “/ M-0110 / Square-root-of-phi time steps / descriptive only / descriptive-only entry: no locked rule set or co” |

Trail size: 8 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Idea / reference note ×1; Overseer review / clearance ×2; Research note ×2; Results ×2; Study file ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
