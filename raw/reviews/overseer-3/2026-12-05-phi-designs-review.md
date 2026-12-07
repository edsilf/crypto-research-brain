# Overseer 3 review: PHI-DESIGNS prereg (backtest only)
Reviewer: Crypto Overseer 3. Written 2026-12-05 about 11:03 MST (America/Denver). Asked by Lead Brain at 10:55 MST. Independent verdict, formed before reading the other overseers' verdicts. Nothing real-priced was run. No Firecrawl. No message sent. BACKTEST ONLY: no paper, no live, no real money.

## VERDICT: CLEARED-WITH-CONDITIONS (7 label/report conditions, listed in section 10; the paperwork items in condition 6 are filed before the train run). No rule loosened.
Why not CHANGES: I found no use of an unconfirmed pivot, no lookahead, and no cost or risk-limit gap in the locked code. The weak points are the trial count in the coded DSR gate and the twin relationship with winter-cycle. Both are tightened by report-time rules that need no change to locked code. Why not plain CLEARED: the coded DSR gate (209) is below the highest cumulative count on record (314), and the CX twin issue needs a standing rule.
This clearance is one key. It is not a license to run: the driver also needs a separate Lead Brain row after the CODE LOCK.

## 1. Locks (all re-computed by me this session)
| item | expected | found | mode | PREREG-LOG row |
|---|---|---|---|---|
| PREREG.md | 6ac2bd78... | 6ac2bd786b9905522b86499d9152dc0fd78e8e348bd177439142972590707c71 | 444 | 2026-12-04 22:42 MST, same full sha |
| CODE-HASHES.sha256 | f770bc55... | f770bc55bc37c5daaa3f3e62d8947c343b9d165e417aab74608cdc256c859e23 | 444 | 2026-12-05 00:05 MST CODE LOCK, same full sha |
| the 9 files it lists (8 code + selftest-results.json) | per file | `sha256sum -c`: 9/9 OK | 444 each | covered by the lock row |
| selftest-results.json | 106/106 | n=106, passed=106, banner "SYNTHETIC DATA ONLY"; sha 155468251ea1... matches the CODE-HASHES line | 444 | covered by the lock row |
| APPENDIX-A-counts.json | acac9849... | acac984973f8266fdf84c4f941c04fe3fad71c3951f7841d202de9b926e41bfe | 444 | 2026-12-05 00:10 MST, same full sha |
| _shared/fees/BINANCEUS-FEES.md | f4f003b1... | f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551 | 444 | 2026-12-04 22:48 MST, same full sha |
| REVIEW-PACKET-for-O3.md | d4bb6154... | d4bb61543155f4e2a151295ec52a90babae93622ff12182dc0d8c8d642e6e851 | 444 | not a lock (packet) |
| data-snapshot/MANIFEST-10y.tsv | 4fdab7a7... | 4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb; all 54 parquet files hash to their manifest line (0 mismatches) | n/a | cited in PREREG and checked by the driver |
| kraken spread CSV | fa3f74b7...1581 | fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581 (in AUX-MANIFEST) | n/a | see condition 6c |
- Order of events is clean: PREREG lock 22:42, fee file 22:48, CODE LOCK 00:05, Appendix A 00:10 (counts only, after both). Counts were made from locked code after the PREREG lock.
- No later phi-designs amendment or lock: no phi-designs row after 00:10 MST in PREREG-LOG (checked again just before filing mine), and no AMENDMENT file in the folder. The only later rows are other sets' and two of my own for other sets.
- Mtime oddity, benign: PREREG.md and the code files carry mtime 23:16 MST, later than the 22:42 lock row, and PREREG line 2 calls the mtime "authoritative". Dozens of unrelated files and PREREG-LOG backups carry the same 23:14-23:16 stamp (a box-wide touch). The current sha equals the 22:42 logged sha, so the content is what was logged. I treat the sha as authoritative, not the mtime. State this in the report header.
- The log is mode 644 (append-only by convention, not enforced); the .bak files show the history. Unchanged from the other sets.

## 2. Sources: real and dated (met)
- PREREG 0b cites references/SOURCES.md section 3 plus the Owner's 22:07 MST confirmation. I checked the live links today: the 2014 video https://www.youtube.com/watch?v=VobGOe-RHqg exists (title "FractalWAVE Forecast Stock Market Software"; the uploading channel is Roger Green / FSS, a software vendor, not a trading record); goldenmean.info/stockmkt returns 200 (last-modified Oct 2020, essay signed "Spring 96"); fractaleconomics.net returns 200.
- The source is an idea, not evidence. SOURCES.md already carries the team verdict "REJECT as a rule (hype, untested)" and the vendor's own page shows 55.2% wins against a 70-85% headline. PREREG 0b says the four designs are the team's specs, not Winter's literal method; a result speaks only to these specs. Keep that sentence in the report header.
- The cited SOURCES.md sha at lock (f70d2903...) cannot be re-checked: the file is add-only and now hashes 9fb28085..., and no copy of the old file exists. I rely on the 22:41 text in PREREG 0b matching section 3 as it stands; it does.

## 3. LOOKAHEAD: the focus check (met; no unconfirmed pivot is used)
I read code/phi_signals.py line by line, then ran my own independent test.
Zigzag (`zigzag_pivots`): the state machine uses h[t], l[t] and the ATR through t-1 only (`thr = N*atr[t-1]`). Every pivot is a 4-tuple (kind, pivot index, value, conf index) and conf index > pivot index (self-test P3 asserts it; I confirmed in code). Pivots are computed in one batch per segment, so the safety rests on every consumer gating on the confirmation index. I checked each consumer:
- PHI-TIME: setup = confirmed high B with the preceding confirmed low A (A's confirmation precedes B's). The loop starts at iB+1, but `if t < cB ...: continue` blocks any trigger before B is confirmed. B's index and D = iB-iA are used only from cB on. The setup ends at the next pivot's confirmation (`end = piv[j+1][3]`, exclusive): this reads a future pivot only to decide that a bar t < end has no newer confirmed pivot yet, which is knowable at t. The trigger (lowest low since B at bar t or t-1, close up) uses bars <= t. One entry per leg, `break` after the first.
- PHI-SWING: signal bar is cC, the confirmation bar of low C. size = (B-C)/(B-A) and time use iA, iB, iC, vA, vB, vC, all confirmed by cC (vC is the running low at confirmation, which excludes bar t's own new low since a new low would have kept the state unconfirmed). Fill is the next 1h open after the native bar.
- PHI-CONF: legs come from `up_setups` (high B confirmed at cB). Fib levels from A and B; the level-already-crossed test uses lows through cB; the first touch loop starts at cB+1. The phi condition is any of the last 12 bars' spectral ratio at bars <= t; each FFT window ends at t. Truncation by the next leg's confirmation is "not yet confirmed at t", which is knowable.
- PHI-NEST: for 1d and 1w the latest bar with close <= the 4h close (searchsorted side="right" minus 1); self-test L3 checks 800 random cases against a slow recompute with 0 mismatches.
- Signal timing: signal at native-bar close, market fill at the first 1h open of the next bar; the engine skips a missing fill bar after 6 h.
Self-test coverage: L1 compares, for every variant at three cut times, signals due <= tau on full data vs truncated data vs data whose future is replaced by an unrelated random path. Signal counts are non-trivial (for example PHI-TIME-4h 350, SWING-T 103 at the third cut). One cell is empty (PHI-NEST at the 2019 cut, 0 signals), but PHI-NEST has 12 and 15 signals at the other two cuts. L2 repeats it for the placebo generators.
My independent re-run (synthetic data only, the snapshot disabled, my own script <workspace>/overseer3-phi-review/o3_lookahead.py, nothing written to the locked folder, 9/9 CODE-HASHES still OK afterwards): 4 synthetic markets (seeds 4242, 11, 77, 2026), 78 random cut times, all 7 variants each, three views (full, truncated, future-perturbed with a harsher 2% vol path). 23,902 signals compared, 0 mismatches. Result: no lookahead found by reading or by test.
Residual note: the hand-picked cut times in L1 do not cover the NEST zero cell; my random cuts did (it fired at other cuts). Not a defect.

## 4. Design, overfitting, family
- Seven primaries, Holm m=7 per block on the primary placebo p. No grid and no tuning on either block. Every free choice is "FIXED HERE" from the Researcher's spec, before any count. The 10% time tolerance and the 3 ATR zigzag are disclosed.
- Placebos (non-phi q on both size and time targets, joint q and r for CONF with GATING q-only and r-only controls, matched random entry, circular shuffle) are all required at p <= 0.05. The CONF component control came from a synthetic failure found before the lock: good practice. Disclosed conservative bias (x1.0 window and wider time tolerance push the placebo toward the phi book).
- Contamination is disclosed (section 10): round-2 W/F results overlap PHI-CONF and PHI-SWING-S, hence INFORMATION-ONLY labels. The author opened no round-2 outcome file. Fine.
- The designs are theory-first from the Owner's idea, not mined from results.

## 5. Costs (met)
Pass/fail row = max(2 x 0.80% Kraken taker + measured spread, 0.70%), at least 1.60% round trip, which meets the team floor; the 2x row (at least 3.20%) is its own simulation; maker and Binance.US rows are sensitivity only. I parsed the logged fee file with the locked `parse_bus_taker`: 0.0002 per side, so BUS_TT is about 0.04% plus spread and cannot rescue a failure. Disclosed: historical spreads are a Dec 3 2026 proxy; 8 coins use the fee-only 1.60% (labelled lower bound); Coinbase prices with Kraken costs.
Small mismatch: PREREG names the machine line `BUS_BASE_TAKER_PER_SIDE_PCT`; the file's line is `BUS_BASE_TAKER_PCT`. Rule 1 does not match, rule 2 ("2 x 0.0002 = 0.0004 round-trip fee") does and gives 0.0002. Value correct. See condition 6b.

## 6. Risk limits against the locked round-2 engine (constants read from engine.py)
| limit | status |
|---|---|
| 0.5% risk per trade | MET: RISK = 0.005 of marked equity |
| 1x exposure | MET: 1x gross cap in the engine |
| R:R >= 1.5 gross | MET exactly: stop 2.0 ATR, target 3.0 ATR; engine skips any entry under 1.5 ("rr_below_1_5"). Net of the 1.60% cost the real R:R is lower; see condition 5 |
| 2% daily stop | MET and modelled: DLS = 0.02, Denver-day flatten and block |
| max 5 open | MET: MAX_OPEN = 5, one per coin |
| stop on every buy | MET: every variant has the ATR stop; long-only |
Backtest to 30-day paper to small size to the Owner's approval is stated in PREREG section 0.

## 7. Statistics, power, holdout
- Gates G1-G7 per block: 100+ trades, cluster t > 3 in Block A AND Block B, net > 0 on pass/fail and 2x, Holm(7) < 0.05, every control <= 0.05, DSR >= 0.95, set PBO <= 0.5. Holdout runs once with a lock file and is information-only (Block B is fully viewed by earlier work; it can only fail a variant). Under 100 trades is "insufficient sample" and FAIL, mechanical.
- Underpowered by count (threshold 240 train trades): PHI-TIME-1d 238/194, PHI-SWING-4h-ST 36/36, PHI-CONF-4h 75/70, PHI-NEST-4h 92/51 (upper/lower). Expected Block B upper bounds are 99.4, 15.0, 31.3 and 38.4, all under 100, so these four cannot meet G1 in Block B except by luck. OK by count: TIME-4h 1607/990, SWING-S 252/246, SWING-T 533/470. Expected Block B upper for SWING-S is only 105.2, so it is near the line too. I require no change: the mechanical rule decides, and none of the four may be dropped to shrink m (that would loosen Holm).

## 8. The two sets: winter-cycle CX is the same entry rules tested twice
- Facts I checked: winter-cycle/code/phi_common.py and phi_signals.py are byte-identical to phi-designs/code (sha cc450c95... and d3219df6...). The winter-cycle prereg (section 5) says CX entries are exactly the 7 phi-designs entries. Appendix A raw and UPPER counts are identical for all 7 (1614/1607, 238, 36, 253/252, 533, 75, 92); only LOWER differs. The exits differ (CX: 5% stop, no target, hold = half the measured cycle; phi-designs: 2 ATR stop, 3 ATR target, 30/20-bar hold).
- Conclusion: same entry rules, different exit, tested in two sets. Trade outcomes are correlated, not independent.
- DSR counts: phi-designs gates at n_trials 209 (76 earlier + 126 scalping + 7) and reports 7. Winter-cycle gates at 264 (it counts round-2's 9 separately, which phi's 76 already includes under the other convention, plus four-mood 25, pulse 8, winter 13 including the 7 CX). Shorts-futures prereg uses 314 (= 264 + 10 prediction-market + 40). Its FC-2 draft shows 323 set-wide (not locked). So phi's 209 is lower than the highest count on record by 105. Lower N makes DSR easier, so phi's coded gate is the loosest of all sets.
- I cannot loosen, so I do NOT de-duplicate: counting the CX twins as one would lower N and ease the DSR. I keep the double count (the stricter treatment), consistent with the winter-cycle review (no de-duplication of trial counts, now or later). I report an "effective" count (7 distinct entry sets) only as information.
- The coded G6 stays at 209 in locked code; I do not ask for a code change. It becomes a floor, with the binding test at the highest count in condition 1.

## 9. Guard
- run_phi.py `guard_text`: after the last "phi-designs CODE LOCK" row quoting the CODE-HASHES prefix, it needs two different rows whose event column starts with "phi-designs clearance", contains CLEARED (not "NOT CLEARED" or "UNCLEARED"), quotes 6ac2bd78 and f770bc55, one naming Overseer 3 and not Lead Brain in the event column, the other Lead Brain and not Overseer. A combined row satisfies neither key. It also re-hashes all 9 listed files, PREREG and the 54 snapshot files, and refuses if the fee file's sha is not logged. I tested `guard_text` offline on in-memory copies of the log (nothing written to the real log): zero rows refuses; my row alone, Lead Brain's row alone, and one combined row naming both are each refused; two distinct rows pass; a CHANGES row plus a Lead Brain row is refused.
- It does not check the review sha prefix (the packet asks for one). Not a defect in a tightening-only sense; my row carries it anyway.
- It does not re-hash the Kraken spread CSV at run time; the file matches the logged sha today. See condition 6c.

## 10. Conditions (all tighten; none loosens; all are label/report or pre-run filing)
1. DSR at the highest cumulative count. The coded G6 (209) is a floor. Before the train run, file and log a small script (its sha in PREREG-LOG) that reads only the saved equity_daily_returns CSVs and the set's var_sr and calls the locked stats.dsr at N*. N* = the highest cumulative n_trials stated in any PREREG-LOG row or logged prereg/amendment on the report date (314 today; 323 if the FC-2 amendment locks), counting the CX twins without de-duplication. results.md must show DSR at 209 labelled "floor", and DSR at N*. A variant that passes G1-G7 at 209 but has DSR < 0.95 at N* is reported "FAIL (DSR at N*)", never CANDIDATE.
2. Twin rule. Every PHI-* line and every CX-* line carries the sentence "same entries as the other family, differs only in exit; not independent confirmation". A pass in one set is never cited as confirming the other. The report gives entry overlap and trade overlap with the CX twin from the saved trade files (counts only). A CANDIDATE claim for a twin pair must also survive Holm over all 20 variants (13 + 7) computed from the saved p-values. No de-duplication of trial counts, now or later. (Matches the winter-cycle review.)
3. Underpowered variants. TIME-1d, SWING-ST, CONF and NEST print "insufficient sample" and FAIL if Block A or Block B has under 100 scored trades. Holm m stays 7. Holm, DSR and PBO are penalised by the near-empty series: print PBO with those series flagged.
4. Header lines in results.md and any message: BACKTEST ONLY; Block B was viewed by earlier work and is information-only; Block A is mixed; survivorship; the 14:16 MST split move; "the four designs are the team's specs, not Winter's literal method"; the Dec 3 spread proxy. The words "confirmed" and "validated" do not appear in a verdict.
5. R:R in net terms. Gross R:R is exactly 1.5 (the minimum). Report, per variant and block, the median stop distance in percent, the pass/fail cost in R (cost divided by stop distance) and the mean R multiple net of cost. Counts and ratios only; not a gate.
6. Paperwork before the train run: (a) log or lock APPENDIX-A-counts-script.json (sha d244e214..., mode 644, not in the log) and APPENDIX-A-counts.tsv; (b) record in the run log that the fee value came from parser rule 2 (0.0002 per side) because the machine-line name differs from the file; (c) the operator hashes the Kraken spread CSV before the run and puts fa3f74b7...1581 in the run log; (d) record the SOURCES.md sha at run time next to the cited f70d2903; (e) state the mtime-versus-log note from section 1.
7. Order and scope. Train first, then the single holdout, then final. If the cumulative count rises before the run, N* in condition 1 follows it. If the cost rule, the fee file, or any locked file changes, this clearance lapses and I re-review.

## 11. Disclosures checked in the locked text and code
Survivorship (tag SURV on every verdict), mixed Block A, information-only holdout, the 14:16 MST split move, historical-spread proxy, SOL before 2021-06-17 not measured, 8 lower-bound-cost coins, round-2 contamination, and the unregistered "closer to Winter" versions (kept out; they would add trials). All present. Labels: PHI-SWING-S and PHI-CONF are INFORMATION-ONLY (best status "no weight"); the others are SCREEN (best status "CANDIDATE (SCREEN), viewed window, forward confirmation required").

## 12. Other items seen, outside this review
- Winter-cycle CX uses a 5% stop and no profit target, so the gross R:R >= 1.5 rule cannot be checked for CX. That belongs to the winter-cycle review; the winter-cycle review row already carries an R:R label condition.
- The recurring DCA buys still have no stop, and Hyperliquid terms are unreviewed (older open items, unchanged).
