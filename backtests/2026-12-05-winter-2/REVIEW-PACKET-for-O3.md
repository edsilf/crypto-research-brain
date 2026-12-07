# WINTER-2 review packet for Overseer 3 (BACKTEST ONLY)

From Crypto Backtester, 2026-12-05 ~13:15 MST (America/Denver). Status: PREREG locked and logged, Amendment 1 logged, CODE LOCK logged, Appendix A logged. NOT CLEARED. No WINTER-2 strategy has touched real prices for outcomes (real data used only for the Block A signal counts of Appendix A).

## 1. Shas (all in PREREG-LOG)
| item | file | sha256 | log row |
|---|---|---|---|
| PREREG | 2026-12-05-winter-2/PREREG.md | c854a44bad08f0111050b6b3269c823d80ab7458d2df3d57ad1335be70384471 | 12:22 MST "winter-2 PREREG" |
| Amendment 1 (regime split, descriptive) | prereg/AMENDMENT-1-2026-12-05-REGIME-SPLIT.md | 1bfccdebf0690b1672744127c1c17e9e32d3de727b6cc26b94f5cc8784ec177f | 12:57 MST "winter-2 AMENDMENT 1" (before the lock) |
| CODE LOCK | prereg/CODE-HASHES.sha256 (18 files, 444) | 67f5dcf0185de9e27f61c002714392fc4e9b470efc9fe8b98c04e89a21ca9ce1 | 13:11 MST "winter-2 CODE LOCK" |
| self-test | selftest/selftest-results.json | c9a611be6c52a57f0d24ffe09ec39e66ea0ac0573507c9b0ce11ac7b5860a5a5 | in the CODE LOCK row |
| Appendix A | APPENDIX-A-counts.json | 393d9f13146a2889e28c3ce73636aa8c2e9abcfd7482b256d40b70ab4530b0b0 | 13:11 MST "winter-2 APPENDIX A" |
| reused copies | 6 byte-identical winter-cycle files (wc_common, wc_spectral, phi_common, phi_signals, wc_synthetic, null_tables.json) | match winter-cycle CODE-HASHES dd1b06a8 (prereg/WINTER-CYCLE-COPY-SHAS.txt) | - |
| new synthetic null table | code/null_tables_w2.json (W 40-90) | 4be2ddcd399c8e2031154196e96be5eae8f85136f10a261ad3ba8186538f268d | in CODE-HASHES |

Clearance rows needed (after the 13:11 CODE LOCK row): description containing "winter-2 clearance" and CLEARED, PREREG prefix **c854a44bad08** and the same review sha prefix (>= 8 hex) in description or note; one row naming Overseer 3 only, one naming Lead Brain only.

## 2. Authority and sources
- The Owner, 12:14 MST: "try literally all five", relayed by Lead Brain. decisions.md has no row for it (checked 12:19 MST, sha de683de0); please have Lead Brain log it if required.
- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (e85ea799...), sec 4 short list A-E.
- SOURCES.md: section "D. Winter market-theory review sources — added 2026-12-05 12:15 MST", lines 306-314, file sha c6aa424ee4c0291ec5d156356f63249cf7a1e1dcc3f85fd1cdc2704d67d1871a. No SOURCES line names "WINTER-2" or the five tests by name (the section links the review that defines them). If you require a named line, Brain Architect adds it and I cite it by amendment before any run.

## 3. Variants (Holm m = 10; all SCREEN)
| # | variant | unit | rule | Appendix A (Block A) | power |
|---|---|---|---|---|---|
| 0 | W2-A-DCA-PHASE | paired buy vs M1 | first day 1-7 whose 200-d rebuilt wave turns up (strong cycle), else day 7; 27 coins point-in-time | 784 pairs (140 on day 1; rule qualified in 399 of 814 months); Block B calendar 870 | OK-BY-COUNT |
| 1 | W2-B-FIBGAP-13 | paired buy vs M1 of its month | every 13 d from 2017-01-01 | 1,836 pairs; B 2,038 | OK-BY-COUNT |
| 2 | W2-B-FIBGAP-21 | same | every 21 d | 1,133; B 1,267 | OK-BY-COUNT |
| 3 | W2-B-FIBGAP-34 | same | every 34 d | 710; B 771 | OK-BY-COUNT |
| 4 | W2-B-FIBGAP-55 | same | every 55 d | 435; B 473 | OK-BY-COUNT |
| 5 | W2-C-FW-STRONG | trade 1d | windows 40/50/60/70/80/90 d, strong dominant cycle 9-19 d, turning up, 3% filter, hold one full cycle, 5% stop | raw 252, UPPER 155, LOWER 69 | UNDERPOWERED-BY-COUNT |
| 6 | W2-C-FW-PHI | trade 1d | + phi pair | 0 | UNDERPOWERED-BY-COUNT |
| 7 | W2-D-RANK-TOP3 | trade 1d | top 3 by dominant-cycle strength (W 200, no threshold) among >= 6 eligible coins, turning up, 3% filter, half cycle, 5% stop | raw 1,288, UPPER 696, LOWER 135 | AT-RISK |
| 8 | W2-D-RANK-TOP5 | trade 1d | top 5 among >= 10 | raw 1,162, UPPER 627, LOWER 104 | AT-RISK |
| 9 | W2-E-COMP-4h | trade 4h | 3 zigzag swings each 0.618 +- 10% of the last, long on close above the last swing high; stop at last low, target = first swing | 13 | UNDERPOWERED-BY-COUNT |
Anchored Fibonacci day counts (BTC halvings + 21..377 d): descriptive only, no gate.

## 4. Gates and statistics
G1 n >= 100; G2 t > 3 in Block A AND Block B (trading: 14-d / 7-d cluster t; DCA: month-cluster t of g = ln(P_M1/P_X)); G3 mean > 0 on pass/fail and 2x (DCA g is cost-invariant, disclosed); G4 Holm m = 10 on the primary control; G5 every gating control p <= 0.05 (1,000 draws); G6 DSR >= 0.95 at N = 340 (330 highest on log at lock + 10; raise-only via --cum-trials; also shown at 330 and 10); G7 PBO <= 0.5 per group (trading 5 daily series; DCA 5 monthly mean-g series). n < 100 in a block -> "INSUFFICIENT SAMPLE (n < 100): no verdict on edge". Costs: Kraken pass/fail max(1.6% + measured, 0.70%) + 2x hurdle; BUS_TT and BUS_TT_2X sensitivity from BINANCEUS-FEES.md (f4f003b1, guard refuses if unlogged). Split 2024-01-01 17:00 UTC (DCA: calendar months, the 2024-01-01 00:00 M1 buy in Block B, disclosed). Holdout once.

## 5. Self-test 82 / 82 PASS (synthetic only; planted/structural 200 draws, null 100, e2e 5)
- units 27: null tables and 9-19 d bins, TAU, Holm m 10, month blocks 84/35, Fib instants, phase-day rule, fills (placeholder skip, 6 h limit), pairing, month-cluster t, BUS and pass/fail rows, top-N ranking ties, 6 crafted compression cases, DCA book arithmetic, regime label rule and split arithmetic (Amendment 1).
- lookahead 13: truncation AND future-perturbation invariance of all 5 trading variants and of the DCA-PHASE day choices at 2021-06-01 and 2023-03-01.
- planted 5: DCA-PHASE on a 40-d cycle mean g 0.0317, month-cluster t 14.21, all 3 controls p 0.005; FIBGAP-21 on the same market random-day p 0.652 (no false phase edge); RANK-TOP3 picks the 4 planted of 12 coins in 99.4% of signals, pf mean 0.0137, t 16.08, all 4 controls p 0.005; FW-STRONG 14,896 signals with a planted 14-d cycle vs 332 without.
- structural 1: on that planted cycle the registered FULL-cycle hold earns a lower gross mean (0.0218) than a half-cycle hold (0.0375). The FW rule as registered (Winter/FractalWave "hold one full cycle") captures little of a stationary cycle by construction; flagged for your attention, no rule changed.
- null 10: no variant passes G5 on pure random walks (one single control, FIBGAP-13 anchor offset, p 0.0099 alone; the primary random-day p 0.594).
- guard 18: 16 two-key cases (incl. 8-hex PREREG prefix refused, keys before lock or before an amendment refused, combined row refused, NOT CLEARED / UNCLEARED refused, winter-cycle rows refused, clearance row mentioning "amendment" does not reset the floor) + driver refuses on the real log and writes nothing + --cum-trials below 340 refused.
- e2e 8: driver block runner and final report on a synthetic market in a temp folder: 10 variants x 2 blocks, Holm 10, DSR 340 raised to 345 by --cum-trials, INSUFFICIENT SAMPLE wording, per-trade files for every variant and block, regime buckets sum to totals (overall and per block), chart + results.md block written, verdicts unchanged.

## 6. Amendment 1 (the Owner's standing rule 12:54 MST)
Every run writes results/<variant>/per-trade-<block>.csv (entry/exit time, coin, variant, gross, net Kraken, Binance.US-like, return on equity, regime). Final writes the Rising / Sideways / Falling split (REGIME-RULE.md View 1, eb9264e7) before and after fees, chart findings/market-regimes/charts/winter-2_regime_split.png, block in results.md. Descriptive, never changes a verdict. DCA rows hold each buy to the block-end sale.

## 7. Choices to review (team readings, not Winter's)
1. DCA universe = 27 coins point-in-time (BTC/ETH/SOL secondary); BTC/ETH/SOL alone would be about 191 Block A pairs (under the 240 bar).
2. DCA scored unit g = ln(P_M1/P_X) per buy, month clusters; for FIBGAP each buy is paired with the M1 buy of its own month (same-month timing difference).
3. FW price target NOT registered (engine R:R >= 1.5 with a 5% stop would need >= 7.5% projected moves); FW uses calendar days for FW's "9-19 trading days".
4. RANK needs >= 2N eligible coins per day (first ranking date per N: not measured in this packet).
5. COMP tolerance 10%, 4h only (no 1h native bars in the locked engine); volume-swing and expanding-gap versions not registered.
6. PREREG header says "Written 12:20-12:45 MST"; it was actually locked at 12:22 MST (the 12:45 end was an estimate written before locking).
7. Self-test deviation from PREREG sec 9: the planted FW-STRONG test checks detection only (signal count vs no-cycle walks), not 'all gating controls p <= 0.05'; given the structural finding above, the full-cycle hold is not expected to pass controls on that market. Disclosed, not changed after the lock.

## 8. Not done / not measured
- No real-price outcome run (needs both keys). Historical Kraken spreads: proxy only. Short side: not measured. Pivot-anchored Fibonacci counts: not measured. decisions.md row for the Owner's 12:14 approval: absent.
