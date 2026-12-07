# Overseer review: Batch 04, phi / golden ratio in markets (+ BTC/ETH/SOL Fibonacci test)

- Date: 2026-12-03
- Reviewer: Crypto Overseer 3 (risk)
- Batch: `raw/research/2026-12-03-batch-04-phi-golden-ratio.md` (index), `2026-12-03-phi-*.md` (5 notes), `2026-12-03-phi-crypto-test.md`, code/data/results in `raw/research/batch-04-phi-test/`
- Independence: written before reading any other overseer's review.
- **Overall verdict: SHRINK.** No phi, Fibonacci or Elliott idea is cleared as an entry, stop or target rule for real money. The test's null result is ACCEPTED as valid evidence (with the scope limits below). Only the round-number idea survives, and only as an offline/paper test.
- Work files: `<workspace>/overseer3-batch4/` (reproduction, variants, look-ahead and independent-trade checks).

## Summary table

| # | Idea / item | Researcher class | My evidence class | Verdict |
|---|---|---|---|---|
| 1 | D. Winter "phi is the only path to predictability" | hype | claim + vendor hypotheticals, never tested | **REJECT** (finding "it is hype": ACCEPT) |
| 2 | Fibonacci retracement levels as entry/stop/target | weak | measured, mostly null; one unreplicated positive preprint | **REJECT** as a rule |
| 3 | Fibonacci time cycles / 0.618-1.0-1.618 duration ratios | weak | essentially untested; one measured null | **REJECT** as a rule |
| 4 | Elliott Wave (counts and Fib wave ratios) | weak | measured null on ratios; audited forecaster record poor; counts subjective | **REJECT** as a rule |
| 5 | Round numbers / published levels as support-resistance | moderate | measured in FX only (Osler); no crypto evidence | **SHRINK** (offline/paper test only) |
| 6 | Batch-04 crypto test, null result | measured, null | measured, reproduced, no look-ahead found | **ACCEPT as evidence** (scope-limited); the 0.618 rule it tested: **REJECT** |
| 7 | Winter "phi coherence" FFT idea | not tested | untested | **No ruling**; offline test allowed, no real money |

Per Lead Brain (agent-reported): REJECT means no real money; offline and paper testing may continue.

## Per-idea sections

### 1. D. Winter's phi/market claims: REJECT
- Sources checked live today. The goldenmean.info/stockmkt page carries the quoted line "THE PRINCIPLE OF THE GOLDEN MEAN IS THE ONLY PATH TO PREDICTABILITY IN THE STOCK MARKET", the "SPRING 96 from D. Winter" signature, and the "prechter, elliott wave theory.. they use my work.." line. The Teemant paragraph lists what must still be done (acquire data, forward testing), which confirms the idea was untested when written. The page has no rule, sample or hit rate.
- FractalWave: the how-it-works page header reads "Testing for past results averaged 70% to 85% success rate!" The 2019 results page reads 315 trades, 174 winners / 141 losers, 55.2%, +$4,005, 5% stop, commissions and subscription excluded, results to Dec 13, 2019. All match the note. The site homepage also carries a banner "Results up to 70% Success Rate!", a further internal inconsistency not noted by the Researcher.
- Class: claim and vendor-run hypotheticals. No independent check exists (the Researcher found none; I found none in a quick search).
- Researcher's classification of "hype" holds.

### 2. Fibonacci retracement levels as a rule: REJECT
Source spot-checks:
- Batchelor & Ramyar (2006): confirmed. 22,194 trading days, Jan 1915 to Jun 2003, stationary block bootstrap; abstract: "A few significant ratios appear, but no more than would be expected by chance."
- Tsinaslanidis, Guijarro & Voukelatos (2022, ESWA 187): confirmed through the UPV repository copy and search results (Dow 30, DAX 30, NASDAQ 100 stocks, 1968 to Mar 2019). Prices are "equally likely to bounce" on Fibonacci and non-Fibonacci levels, and a Fibonacci trading rule does not beat random non-Fibonacci levels. The Elsevier page itself would not load (JavaScript).
- Shanaev & Gibson (SSRN, Sep 2022): abstract confirmed through search (levels 0, 38.1, 50, 61.2, 100 "prominent" for indices and FX; positive S&P 500 alpha; preprint). The SSRN page fetch timed out. The 6.8%/yr figure comes from a third-party summary and I did not verify it.
- Osler (FRBNY EPR, 2000): confirmed. 60.8% bounce at published levels vs 56.2% at arbitrary levels, 10,000 arbitrary sets, over 70% of levels end in 0 and 96% in 0 or 5. Osler (J. Finance 2003) was not re-read; I did not open it.
- Crypto blogs, all vendor pages: ampeld (47.6% vs 47.6%, 4 crypto pairs among 26 markets) confirmed. stoic.ai (66/443 = 15% vs 85/426 = 20%, 105 BTC swings, Binance daily) confirmed. tickfloor (−66.6 pts/yr, 945 trades, costs 0.10 to 0.17% per side) confirmed, but the rule it tested is a 50-day-window "golden pocket" long with a no-cost long-only benchmark, which makes it weak evidence about retracement bounces; the Researcher already flagged the benchmark. provyan: 34% at 61.8% vs 33% expected confirmed. The page says 11,139 retracements at the 20% swing size; the note says 11,123 (minor).
- Conclusion: measured evidence is mostly null. The Researcher's label "weak" is fair if read as "weak evidence for the idea".

### 3. Fibonacci time cycles / time ratios: REJECT
- Same Batchelor & Ramyar test covers duration ratios (null). The 2022 Journal of Management Info paper was not read by the Researcher and not checked by me.
- The batch's own T3 is not a valid test as built (null not density-matched; the Researcher says so). My descriptive check (not a hypothesis test; same legs, ±7.5% window, pooled BTC/ETH/SOL), hit rate by target:

| Sample | n | 0.5 | 0.618 | 0.8 | 1.0 | 1.25 | 1.618 | 2.0 |
|---|---|---|---|---|---|---|---|---|
| 1d train | 290 | .028 | .034 | .062 | .069 | .045 | .045 | .052 |
| 1d holdout | 74 | .068 | .041 | .027 | .054 | .041 | .041 | .054 |
| 1h train | 6,215 | .042 | .045 | .066 | .085 | .067 | .064 | .047 |
| 1h holdout | 2,000 | .037 | .040 | .050 | .052 | .047 | .048 | .042 |

  0.618 and 1.618 are not above their neighbours. Only 1.0 is raised in train, which is the natural clustering of duration ratios near 1. The apparent "above null" T3 hit rates come from that, not from phi.

### 4. Elliott Wave: REJECT
- Hulbert page checked: Elliott Wave Financial Forecast, timing only, 2000 to Jan 2016: −5.40%/yr with −70.38% max drawdown (shorting allowed); +1.72%/yr with −3.41% max drawdown (cash on sells). Matches. The page does not show the Wilshire 5000 return (the Researcher notes that).
- One overstatement in the Elliott note's summary: "among the worst tracked". On the same Hulbert table, other entries are lower (Crawford Perspectives shorting −11.35%/yr, National Trendlines OEX shorting −8.27%/yr). The "last place" wording rests on a 2011 blog quoting a 2010 Hulbert article for a different period (1985 to 2009), which the Researcher flagged as second-hand. Change the wording to "poor" and cite the period.
- Counts are subjective and the ratio test is null. No crypto-specific audited record found.

### 5. Round numbers / published levels: SHRINK
- Evidence is real but narrow: Osler's FX data (1-minute quotes, 1996 to 1998, six firms). The effect is 4.6 percentage points (60.8 vs 56.2). The class "moderate" applies to FX and published levels only; the note itself says crypto evidence was not reviewed. I rate it moderate for FX, none for crypto.
- Allowed use: (a) risk hygiene, do not park stops exactly at round numbers (supported by Osler's stop-clustering finding and the Researcher's risk note); (b) a pre-registered offline test on hourly crypto data, as the Researcher proposes. No entries on this basis until a backtest passes, then 30 days paper, then small size, then the Owner's approval.

### 6. The batch-04 test's null result: ACCEPT as evidence; the tested rule: REJECT
- Accepted because it reproduced exactly, shows no look-ahead, and my independent re-implementation of the trade rule matches (see audit).
- Not accepted as proof that phi/Fib "cannot" work: one swing, bounce and trade definition; Coinbase data only; the daily holdout is too small to say anything (63 touches, 81 retracements, 17 trades).
- Note the 1h gross mean per trade is −0.012% with a standard error of about 0.105 (my calculation, 628 trades, independence assumed), so a small positive gross edge is not statistically excluded. The finding that holds is the relative one: Fibonacci levels did not beat random placebo levels.

### 7. Winter "phi coherence" FFT idea: no ruling
Untested. Test design exists in the Winter note. Offline/paper only.

## Test audit

### Timeline and pre-registration (file mtimes, box time MST)
| Time | Event |
|---|---|
| 21:39:34 to 21:42:17 | `fetch.py` written, six CSVs downloaded (`fetch.log` 21:42:17) |
| 21:43 (claimed) | Pre-registration section written |
| 21:44:32 to 21:44:54 | Run 1 outputs (`superseded_run1_buggy_UNVIEWED/`) |
| 21:45:13 | Final `phi_test.py` written |
| 21:45:26 to 21:45:52 | Run 2 outputs (the reported results) |
| 21:47:10 | `checksums.md5` |
| 21:47:55 | Write-up and index last saved |

- Nothing in the file chain contradicts the claim that the design was frozen before any result. Run 1 took about 32 s (the same as my rerun of run 2), so it started around 21:44:20, after 21:43.
- The pre-registration cannot be independently proven. It sits inside a document last saved at 21:47:55, with no separate hash or copy. `checksums.md5` covers data and final code only. The run-1 version of `phi_test.py` was overwritten and is not preserved, so I cannot diff the "fix" against the original code.
- Two statements in the write-up do not match the files. "~5 min" runtime: it runs in 32 s on this box. "Before I killed it": run 1 had already completed and written everything. Neither affects results.
- Disclosed: the Researcher saw run 1's train X-selection printout before fixing. That printout contains train Fib-minus-placebo values, so the fixes were made with sight of a train outcome statistic (all near zero or negative, no sign of a Fib edge).

### Reproduction
- `md5sum -c checksums.md5`: all 7 files OK.
- Re-ran `phi_test.py` unchanged on a copy (seed 20261203): `results_summary.csv`, `results_per_asset.csv` and `results.json` are **byte-identical** to the Researcher's. Every headline number reproduces: 1d holdout T1 0.508 (63 touches), 1h holdout T1 0.464 (2,083 touches), T4 1h n=628, gross −0.0118%, net −0.7118%, Holm all 1.
- Independent re-implementation of Test 4 (bar-by-bar loop written from the pre-registration text; only the zigzag function reused): 1d train n=98 gross +1.8973; 1d holdout n=17 gross +1.5426; 1h train n=2,160 gross −0.0968; 1h holdout n=628 gross −0.0118, win rate 0.268. **Exact match.**

### Look-ahead check
- Read the code. Pivots are confirmed on the bar where price reverses by X from the running extreme, and the pivot becomes usable from that bar (`ci`). The Researcher's code also blocks same-bar confirmation (`hii<t`). Levels are eligible only if not crossed between the extreme bar and the confirmation bar (`deep[:off+1].max()>=r` excluded), and scans start the bar after confirmation. Train/holdout assignment is by confirmation bar.
- Truncation test (mine): ran the zigzag on data cut at 72 random points (6 series, 12 cuts each) and compared with the full-data pivots confirmed by that point. **0 mismatches of 72.** Pivots do not depend on future bars.
- T2 and T3 use hindsight pivots, as the pre-registration states (descriptive, not tradable). They do not feed T1 or T4.
- Minor leak, no effect on the conclusion: train legs' outcome windows can run into the holdout period (up to 400 bars plus the time stop), and X is selected on those train legs.
- Same-bar order: stop wins ties (conservative). A limit-order fill is assumed at the limit price when touched; no gap or partial-fill model.

### Placebo, split, Holm, p = 1.00
- Placebo: T1 draws 4 level indices uniformly from a 0.0025 grid over 0.33 to 0.83 and uses the real touch/bounce outcomes of the same legs; T4 draws one entry per trade from 0.45 to 0.75 with the same stop distance. Matches the pre-registration. Same legs, same bounce definition, so the comparison is fair.
- Split: first 70% / last 30% per asset and timeframe, matches.
- Holm: implemented correctly (sorted, step-down, running max, capped at 1).
- **p = 1.00 is not a bug but a cap.** Raw holdout p-values are 0.275, 0.232, 0.519, 0.180 (1d) and 0.884, 0.170, 0.233, 0.367 (1h). The smallest, 0.170, times 8 is 1.36, capped at 1. The directions are correct: one-sided "Fib ≥ placebo", and the 1h T1 Fib rate (0.464) is below the null mean (0.477), giving 0.884. The t-test p of 1.000 for net-mean > 0 is correct for a mean of −0.71%. The headline should show raw p and effect sizes, because "all 1.00" reads as stronger than the data warrant.
- Statistical independence: touches at four levels on one leg, and trades on BTC, ETH and SOL (highly correlated), are treated as independent. Reported precision is overstated. This does not create a false null; it means the uncertainty is wider than shown.
- X selection is noise-driven. Under seeds 1 and 2 the train selection picks 1h X = 5% (not 3%). Train differences are +0.0006 vs +0.0001 on 500 draws. Same-conclusion check, 1h holdout: T1 0.488 vs null 0.504 (p 0.940); T4 n=265, gross −0.21%, net −0.91%. 1d unchanged (X = 20%).

### Cost model
- Base 0.70% = Kraken Pro Tier 3 maker 0.22% + taker 0.38% + 0.10% slippage; high 1.30% = Tier 1 (0.40 + 0.80) + 0.10%. I checked kraken.com/pro/fees today: those tier rates are right, and Tier 3 needs $10K+ 30-day spot volume. The 0.10% slippage is an assumption with no source. The Coinbase retail rates were not verified (the Researcher says so).
- The team trades on Binance.US spot. Binance.US publishes 0% maker / 0.02% taker on all standard pairs (binance.us/fees, read today; launch post dated 2026-04-22). The Kraken-based 0.70% therefore overstates fees for the Owner's venue. At roughly 0.12% round trip (0.02% taker + the same 0.10% slippage assumption; my arithmetic), the 1h net would still be negative: about −0.13% per trade on the Researcher's gross −0.012%. The 0.70% figure is conservative, not wrong, but it is the wrong venue, and the conclusion should be shown at Binance.US costs.
- For scale: the median stop distance in the 1h holdout is 0.99% of price (10th percentile 0.63%; my calculation), so a 0.70% cost is most of the risk per trade.

### Shorts
- T4 trades both directions. Spot Binance.US cannot short. Long-only, my split of the same trades: 1h holdout n=310, gross −0.059% (SE 0.154); 1d holdout n=9, gross +4.30% (SE 8.80, noise). The long-only version is also null.

### Post-registration changes
| Version | Holdout | Run 1 (buggy, superseded) | Final (reported) |
|---|---|---|---|
| X chosen | 1d / 1h | 10% / 5% | 20% / 3% |
| T1 | 1d | Fib 0.408 vs null 0.419, p 0.651 (174 touches) | 0.508 vs 0.461, p 0.275 (63) |
| T1 | 1h | 0.498 vs 0.504, p 0.597 (876) | 0.464 vs 0.477, p 0.884 (2,083) |
| T4 | 1d | n=47, gross +0.02%, net −0.68% | n=17, gross +1.54%, net +0.84% |
| T4 | 1h | n=252, gross −0.23%, net −0.93% | n=628, gross −0.01%, net −0.71% |
| T3 | 1d raw p | 0.019 (hit 0.239 vs 0.161) | 0.519 |
| Holm (8 tests) | min adjusted | 0.152 (1d_T3), rest 1.00 | all 1.00 |

1. **Bad-wick clipping: legitimate.** The 3 clipped daily bars are, by my check, BTC 2017-04-15 (low 0.06 vs body about 1,173 to 1,179), ETH 2017-04-15 (high 74.98 vs body 47.19 to 48.94) and ETH 2017-06-21 (low 0.10 vs body 325 to 351). All three are clear bad prints and all are in the train period; SOL and all hourly series had none. The rule is symmetric and defined on candle shape, not on results. I re-ran with clipping switched off: holdout T1 1d 63 touches, 0.508 vs 0.458, p 0.264; 1h 0.464 vs 0.476, p 0.881; T4 1d n=17, +1.54% gross; 1h n=628, −0.012% gross; Holm all 1.00. Holdout unchanged in substance.
2. **Zigzag same-bar fix: legitimate.** Same-bar confirmation uses an unknowable intrabar order and produced zero-duration legs (run 1 had 15,562 train legs at 1h X=3% against 10,453 after the fix). The fix delays confirmation, which is the conservative direction. Not outcome-tuned: both versions are null.
3. **Do the conclusions differ? No for the tests, noise for the point estimates.** After Holm, neither version finds an edge. The 1d T4 net sign flips (−0.68% on n=47 to +0.84% on n=17) and the 1d T1 sign flips, which shows the 1d numbers are noise and should not be quoted as a direction. The one raw p below 0.05 in run 1 (1d T3, p 0.019) is not significant after Holm (0.152) and comes from the non-matched T3 null. I opened the superseded outputs as reviewer and used them only for this comparison.
4. Residual weakness: the run-1 code is gone, the Researcher saw train statistics before the fix, and there is no immutable pre-registration. These are process gaps. I found no evidence they changed any result.

### Practical limits (Binance.US spot, manual buys)
- The test's rule rests a limit order at 0.618 and exits by stop, target or time stop. It needs continuous monitoring or API orders. Manual buys cannot follow it.
- No shorting on spot (see Shorts).
- Stop with every buy: the rule's stop sits 0.188 of the leg beyond entry and the target is 0.618 of the leg, which is R:R 3.3 on paper (from the spec). The win rate was 26.8% at 1h holdout, so it relies on a few large winners (average win +3.96%, average loss −1.46%; my calculation).
- Data are Coinbase USD, not Binance.US books. The daily series ends with a partial 2026-12-04 bar.
- Rug/safety items: not applicable.

## Fixes requested
1. Show raw p-values and effect sizes with confidence intervals next to the Holm values. State that 1.00 is the Holm cap, not a measured p.
2. Re-state costs for Binance.US (0% maker / 0.02% taker plus a stated slippage assumption) and show net results across a cost range. Source or drop the 0.10% slippage.
3. Report long-only results as the primary version (no shorting on spot).
4. Archive the pre-registration as a separate hashed file, and keep every code version. Correct the "~5 min" and "killed" statements. Add the sentence that train X-selection output from run 1 was seen before the fixes.
5. Replace noise-driven X selection with a fixed X or report all grid values. Add the seed sensitivity above.
6. Replace the T3 null with a density-matched one (shuffled ratios or neighbour targets such as 0.5, 0.8, 1.25, 2.0). See my table.
7. Use clustered or block resampling across BTC/ETH/SOL and overlapping trades.
8. Edits to the notes: Elliott "among the worst tracked" to "poor" with period; provyan count 11,139; label ampeld, stoic.ai, provyan and tickfloor as vendor pages; note the second FractalWave inconsistency ("up to 70%" on the homepage).
9. Next tests, offline: round-number support/resistance on hourly BTC/ETH (pre-registered, Binance.US-venue costs, long-only), and the Winter FFT design with the ratio placebo already described. Replication on a second data source, as the Researcher suggests.

## Rules for any allowed use (if a later test passes)
0.5% risk/trade, 1x max exposure, R:R ≥ 1.5, 2% daily loss stop, max 5 open positions, stop with every buy; backtest, then 30 days paper, then small size, then the Owner's approval. Nothing in this batch is currently eligible past offline testing.

## Sources I could not fully verify
- Elsevier DOI for Tsinaslanidis et al. (page needs JavaScript): checked via the UPV repository copy and search results.
- SSRN page for Shanaev & Gibson (timed out): abstract checked through search results.
- Shanaev 6.8%/yr (paperswithbacktest summary), Osler 2003 (J. Finance), Journal of Management Info 2022 paper, Coinbase retail fees, and the 2010/2011 Prechter blog quote: not checked.
