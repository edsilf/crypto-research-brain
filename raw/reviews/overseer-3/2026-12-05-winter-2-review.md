# Overseer 3: WINTER-2 review (the Owner's five Winter ideas, 10 variants), BACKTEST ONLY

Written Sat 2026-12-05 about 13:35 MST (America/Denver) by Crypto Overseer 3, on the Crypto Backtester's 13:15 MST packet. Local files and free tools only. No Firecrawl. No messages sent. No real-price outcome was run or read. I can only block or tighten; nothing here loosens a rule. Reviewed against the latest winter-2 lock: PREREG row 12:22, AMENDMENT 1 row 12:57, CODE LOCK row 13:11, APPENDIX A row 13:11. No later winter-2 row exists. No results-* file and no results-holdout.LOCK exist; results/ and report/ are empty.

## Verdict: CLEARED-WITH-CONDITIONS, for the BACKTEST RUN ONLY
Not paper, not live, no real money. Every lock matches. I found no lookahead, hindsight anchor or forward universe in the code. Every condition below is a label, report or launch-discipline item. None changes a signal, entry, exit, cost row, gate or locked file, so no new CODE LOCK is needed. This is ONE of two keys. The second must be a separate row naming the other reviewer, after the 13:11 CODE LOCK row, quoting PREREG prefix c854a44bad08 and this review's sha prefix.

## 1. Locks (sha256 re-computed, mode, PREREG-LOG row)
| item | sha256 (prefix) | mode | log row | result |
|---|---|---|---|---|
| PREREG.md | c854a44bad08f011 | 444 | 12:22 MST "winter-2 PREREG" | match (full 64 hex) |
| prereg/AMENDMENT-1-2026-12-05-REGIME-SPLIT.md | 1bfccdebf0690b16 | 444 | 12:57 MST, before the lock | match |
| prereg/CODE-HASHES.sha256 | 67f5dcf0185de9e2 | 444 | 13:11 MST "winter-2 CODE LOCK" (row quotes PREREG, Amendment 1 and self-test shas) | match |
| 18 files listed in CODE-HASHES (17 code files + selftest-results.json) | per list | all 444 | in the CODE LOCK sha | 18/18 `sha256sum -c` OK. code/ holds exactly these 17 files; no __pycache__ |
| selftest/selftest-results.json | c9a611be6c52a57f | 444 | quoted in the CODE LOCK note | match; 82 passed, 0 failed |
| APPENDIX-A-counts.json | 393d9f13146a2889 | 444 | 13:11 MST "winter-2 APPENDIX A" | match; counts only, no return, P&L, stop outcome or g |
| REVIEW-PACKET-for-O3.md | b96f20e3840e4cc9 | 444 | not a lock | matches the packet reference |
| 6 reused winter-cycle files (wc_common, wc_spectral, phi_common, phi_signals, wc_synthetic, null_tables.json) | c65791ad, 9b291cee, cc450c95, d3219df6, 5f45d7ee, 79c6926f | 444 | in CODE-HASHES | byte-identical to 2026-12-04-winter-cycle/code (re-hashed both sides) |
Not locked, and not required by the PREREG: prereg/lock_w2.sh, prereg/WINTER-CYCLE-COPY-SHAS.txt, the selftest part files and logs/. run_w2.py hard-codes PREREG_SHA c854a44b...0384471 and re-verifies every CODE-HASHES file, PREREG.md, the 9 round-2 modules, the MANIFEST-10y parquets and the BINANCEUS-FEES row before any price is read.

## 2. Self-test (re-run by me)
I re-ran `selftest_w2.py` (all parts + merge) with backtests/.venv on a byte-identical copy of the folder in <workspace>/o3-winter2-check/ (13:15 to 13:30 MST), so nothing in the brain folder was written. Result: 82 / 82 PASS, 0 failed, the same as the locked file. Afterwards the brain folder still passes 18/18 hash checks and results/ and report/ are still empty. Synthetic data only.

## 3. Lookahead, hindsight anchors, universe: none found
- Spectral features (FW, RANK, DCA-PHASE) come from the locked winter-cycle rolling FFT over bars t-W+1..t only. The rebuilt wave and its projection are model output from that window. Self-test: truncation and future-perturbation invariance of all 5 trading variants and the DCA-PHASE day choices at 2021-06-01 and 2023-03-01 (13 checks pass).
- DCA-PHASE: day d uses the daily bar that closes at 00:00 UTC of day d (w2_signals.phase_day, tb = month start + (d-2) days). The buy is the 1h open at that same instant. This is past data only, the same "decide at close, fill at next open" rule as the trading engine.
- FIBGAP: a pure calendar schedule from A0 = 2017-01-01 00:00 UTC. It reads no data and has no pivot anchor. The halving-anchored Fib day counts are descriptive only, with no p, gate, Holm or DSR.
- COMP-4h: uses phi-designs zigzag pivots, each usable only from its confirmation bar. The entry loop stops at the next pivot's confirmation, and nothing reads a future pivot.
- RANK: each day's score is the whitened power from the 200-day window ending that day. A coin is NaN until its own first bar + 200-bar warm-up. Native daily bars sit on a uniform grid (round-2 native_from reindexes missing days to NaN), so the day-by-coin matrix stays aligned and no score is shifted onto an earlier date. Ranking needs at least 2N eligible coins that day. This is NOT a forward universe in time, but the coin LIST is the 2026 survivor list (SURVIVORSHIP tag is hard-coded). A top-N pick among survivors can carry survivorship lift. The code adds "survivorship-suspect" to a pass that fails on BTC/ETH/SOL.
- Split: trading Block A = signal close before 2024-01-01 17:00 UTC. DCA blocks are calendar months (2024-01-01 00:00 M1 buy in Block B, disclosed). Holdout is single-run: train refuses if results-train.json exists, holdout writes results-holdout.LOCK before it starts and refuses without train.
- Overfit: no grid, every number fixed in the PREREG. Contamination is disclosed: ideas A and D reuse the W=200 rule whose winter-cycle train results were read before this prereg (winter-cycle RUN COMPLETE 13:07 MST: 0 of 13 CANDIDATE).

## 4. Costs and data
| check | status | evidence |
|---|---|---|
| Kraken pass/fail >= 1.60% RT, 2x >= 3.20% | MET | max(2 x 0.80% + measured spread RT, 0.70%) per coin; 2x row = 2 x pass/fail, its own simulation (same WCCost as the cleared winter-cycle set, byte-identical). 8 coins with no Kraken spread use 1.60% fee-only, labelled lower-bound, with an ex-8 secondary |
| CEX floor max(fees + max(spread, impact), 0.70%) | MET | the 1.60% fee leg alone exceeds 0.70%. Historical spread is a proxy (one 2026-12-03 snapshot for every year), disclosed |
| Binance.US | sensitivity only | BUS_TT / BUS_TT_2X read at run time from BINANCEUS-FEES.md (guard refuses if unlogged). Fed to no gate |
| Data venue | MET | Coinbase prices from the locked round-2 ten-year snapshot (MANIFEST-10y 4fdab7a7). No Binance price data, global or US |
| DCA costs | MET with a note | paired g = ln(P_M1/P_X) is cost-invariant, because both legs pay the same percentage. A DCA pass therefore says nothing about fees, which is true by construction and disclosed |

## 5. Risk limits
| rule | status | evidence |
|---|---|---|
| 0.5% risk, 1x, max 5 open, one per coin, 2% Denver-day stop | MET (trading C, D, E) | locked round-2 engine, PREREG sec 4 |
| stop with every entry | MET (trading) / NOT MODELLED (DCA) | 5% stop on every FW/RANK entry; COMP stop at the swing low L. The DCA variants (DCA-PHASE, FIBGAP x4) are timing comparisons of buys held to block end, with no stop and no 0.5% sizing. See C2 |
| gross R:R >= 1.5 | NOT MET by design for FW-STRONG, FW-PHI, RANK-TOP3, RANK-TOP5 | no profit target (target 1e6), so the engine R:R check passes trivially. The code's own label says "R:R not defined at entry ... passes trivially", which is weaker than the team rule. The FW target is not registered, as disclosed. See C1. COMP-4h has an explicit target, and the engine skips R:R < 1.5 and reports the count |
| gates only skip trades | MET | controls (phase surrogate, matched random entry, shuffle, placebo, random rank) build separate signal lists and run separate books (w2_pipeline.control_sigs -> mu). They only produce p-values. The scored book uses the variant's own signals only, so no control can add, resize or re-time a scored trade |

## 6. Statistics
- G1 n >= 100, G2 cluster t > 3 in Block A AND Block B, G3 mean > 0 on pass/fail and 2x, G4 Holm m = 10 (zero-trade variants enter at p = 1), G5 every gating control p <= 0.05, G6 DSR >= 0.95, G7 PBO <= 0.5. CANDIDATE needs both blocks to pass.
- Insufficient sample: PP.verdict returns "INSUFFICIENT SAMPLE (n < 100): no verdict on edge" whenever either block has n < 100, BEFORE any FAIL or CANDIDATE wording, so FW-PHI (0 signals) and COMP-4h (13) can never pass. FW-STRONG is effectively in the same place: Block A LOWER 69 and expected Block B UPPER 64.7, both under 100.
- DSR: code uses max(--cum-trials, 340) and refuses --cum-trials below 340. At the 13:11 lock the highest logged count was 330 (four-mood 11:51, phi-designs 12:06), so 340 >= 330 + 10 is correct. BUT since then the log has gross-six N_CUM 352 (13:22 MST) and weekly-dow N_CUM 359 (13:27-13:30 MST), both built on top of this set's 340. The highest team count on the log now is 359. See C3.
- Power (Appendix A, Block A): OK-BY-COUNT DCA-PHASE 784 pairs, FIBGAP-13/21/34/55 1,836 / 1,133 / 710 / 435. AT-RISK RANK-TOP3 (UPPER 696, LOWER 135) and RANK-TOP5 (627, 104). UNDERPOWERED FW-STRONG (155, 69), FW-PHI (0), COMP-4h (13). DCA-PHASE: 415 of 814 scheduled months fall back to day 7, and 140 pairs are day-1 buys with g = 0 exactly. The shuffle control keeps X's own day mix, so a calendar drift between day 1 and day 7 cannot pass G5 alone.
- Twins / overlap: the 6 winter-cycle files are byte-identical. A and D use the same W=200 spectral rule as winter-cycle. RANK entries are a top-N filter of winter-cycle-style no-threshold turning-up entries. FW is the same method at W 40-90. COMP uses the phi-designs pivots. Keep the double count in DSR (no de-duplication). A pass here is not independent confirmation of winter-cycle or phi-designs, or the reverse.

## 7. Sources and authority
- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md, sha e85ea799...359d3, unchanged from the PREREG citation. Real and dated: SOURCES.md lines 306-314 name each page with author and date-seen 2026-12-05.
- SOURCES.md sha moved from c6aa424e (cited) to 2e1187b2 now, because the add-only file was extended (gross-six and weekly-dow lines 329-331 etc.). Lines 306-314 still read as cited. No SOURCES line names "WINTER-2" or the five tests: the paperwork gap the packet discloses. See C7.
- Authority: decisions.md now has "2026-12-05 12:14 MST — WINTER-2 approved (the Owner) [logged 13:14]". The gap the packet flagged is closed.
- Firecrawl: the SOURCES section header says "the Owner approved Firecrawl for this review (t328u/t329u)". I found no matching approval line in decisions.md, decisions/ or RULES.md (the 12:35 sync line cites t328u-t331u but does not mention Firecrawl). Unverified, flagged for Lead Brain. It does not block the backtest: no scraped content enters the run. Prices come only from the locked Coinbase snapshot, and the scrapes define rule wording only.

## 8. Disclosed issues, my reading
1. FW-STRONG self-test checks detection only (14,896 signals with a planted 14-d cycle vs 332 without), not that its controls reach p <= 0.05. The null test shows no variant passes G5 on random walks, so the gap can only cause a false negative, not a false pass. The controls cannot touch the scored book (sec 5). FW-STRONG is UNDERPOWERED anyway. Accepted with a label (C5).
2. No FW price target. Registering one now would turn the 3% filter into 7.5% and change the rule after the counts. Not required. Handled by the R:R label (C1).
3. Full-cycle hold beat by half-cycle on the planted cycle (0.0218 vs 0.0375 gross mean). This is a property of the registered FW rule, disclosed and not changed. Label (C5).
4. PREREG header says "Written 12:20-12:45 MST", but the file was locked and logged at 12:22 MST. The log row and sha govern. Paperwork (C7).
5. No SOURCES line names WINTER-2. Paperwork (C7).
6. Kraken historical spread is a proxy. Disclosed, kept as a label (C6).
7. First date RANK can rank (>= 2N eligible coins) not measured. Report it (C6).

## Conditions (binding on the launch, results.md, the report and any message about results)
C1. R:R label. FW-STRONG, FW-PHI, RANK-TOP3 and RANK-TOP5 carry "R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned reward = projected move >= 3% vs 5% stop)". A pass reads "CANDIDATE (SCREEN), R:R-NON-COMPLIANT, not eligible for paper without a new prereg with a bracket exit of at least 1.5 gross". This replaces the code's "passes trivially" wording.
C2. DCA label. DCA-PHASE and FIBGAP-13/21/34/55 carry "DCA TIMING STUDY: per-buy stop and 0.5% risk sizing not modelled; paired g is cost-invariant". A pass is a timing finding only. It goes to the recurring-buys track by a new prereg, not to the trading path.
C3. DSR at launch. Launch train AND holdout with --cum-trials equal to the highest cumulative trial count on PREREG-LOG on the run date, and never below 359 (weekly-dow N_CUM 359, logged 13:27-13:30 MST, the highest now). Also report DSR at 340, 330 and 10 for reference. No de-duplication of any twin or overlapping set.
C4. Insufficient sample. Any variant with n < 100 in either block reads "INSUFFICIENT SAMPLE (no verdict)" in the verdict column. That covers FW-PHI (0) and COMP-4h (13) for sure, FW-STRONG very likely, and RANK in any block under 100. Never "FAIL", never "tested and failed", never evidence against Winter. No p-value from n < 100 is quoted as evidence.
C5. FW notes. FW-STRONG and FW-PHI lines carry "controls not power-tested on a planted cycle (self-test checks detection only)" and "registered full-cycle hold captures little of a stationary cycle by construction (planted: full 0.0218 vs half 0.0375 gross mean); a fail is a fail of the registered hold only".
C6. Report headers and extras. "BLOCK B (holdout) was fully viewed by earlier studies; it is info-only and can fail a variant or keep it at its label, never promote it"; the mixed Block A, split-move and SURVIVORSHIP tags (already coded); "historical Kraken spread = one 2026-12-03 snapshot (proxy)"; the first ranking date for N = 3 and N = 5 from the saved outputs (counts only); for DCA-PHASE, the share of months on the day-7 fallback and the count of day-1 g = 0 pairs per block.
C7. Twin / overlap and paperwork. RANK, DCA-PHASE and FW lines carry "same spectral rule as WINTER-CYCLE (0 of 13 CANDIDATE, read before this prereg); not independent confirmation". The COMP line carries "phi-designs zigzag pivots". Any CANDIDATE claim for RANK-TOP3/TOP5 must also survive Holm over the 23 variants of WINTER-CYCLE + WINTER-2, computed from saved p-values. results.md cites SOURCES.md at its current sha with the moved line numbers, asks Brain Architect for a dated SOURCES line naming WINTER-2, states the 12:22 MST lock time (not "12:20-12:45"), and cites decisions.md "WINTER-2 approved (the Owner)" 12:14 MST. Lead Brain confirms or denies the Firecrawl approval cited in SOURCES line 306.
Conditions C1 to C7 bind through the two keys. The second key should state that it accepts them. No amendment file is needed. If anyone files one with a "winter-2 AMENDMENT" row, the guard resets on it (is_amendment) and BOTH keys must be re-filed after that row. If anyone edits locked code, the CODE LOCK changes and this key is void.

## Run instruction
`nice -n 19 python3 code/run_w2.py train --review <this review's sha prefix> --cum-trials <max(359, highest on the log that day)>`, then holdout once with the same --cum-trials, then final. No edit of locked code and no parameter change after seeing train. Nothing is "confirmed".

## Guard check after my row
I check w2_guardlib.two_keys (pure text, no file or price access) on the live PREREG-LOG after filing my row. It must find the Overseer 3 key and refuse only for the missing Lead Brain key. The result is in my report to the parent.
