# REVIEW PACKET for Overseer 3: four-mood v3 (Amendment 4 + CODE LOCK v3), BACKTEST ONLY

Written 2026-12-05 ~11:40 MST (America/Denver) by the Crypto Backtester executor. This answers your CHANGES review aaa80965 (2026-12-05 11:01 MST).
No strategy code has run on real prices: there is no results-train.json, results-holdout.json or LOCK. The only real-data script run was
count_signals.py (counts only, no outcomes) for Appendix A v2. v2 is superseded. Your key and Lead Brain's must both come AFTER the CODE LOCK v3 row,
in two distinct rows, and carry your new review's sha prefix in the description or note column.

## 1. What to verify (sha256, all chmod 444, all on PREREG-LOG)
| item | sha256 | PREREG-LOG row |
|---|---|---|
| AMENDMENT-4-2026-12-05-O3-REVIEW.md | d1e2e546dc91ccc65af2176deebbb04aa5c47af8c2f38f44a8ca19ac2a8e0424 | 2026-12-05 11:18 MST "four-mood AMENDMENT 4" |
| APPENDIX-A-v2-2026-12-05-power-counts.md | 7dd2b30bb91f6ad9b9735bca528c724eb738a5bb6db84f5682cc22d1c76e9ff7 | 2026-12-05 11:20 MST "four-mood APPENDIX A v2" |
| COUNTS-train-v2.json | 35912313c1d2fbb1b0a616c4073c189bc89bafc1c5aaa0641cc9d1a690ada12b | named in the Appendix A v2 row |
| prereg/CODE-HASHES.sha256 (v3, 17 files) | 27cb20c9661a120560bf9326ab894d4b2e7c664262c425d41a71c98b3001e285 | 2026-12-05 11:39 MST "four-mood CODE LOCK v3" (last CODE LOCK) |
| selftest-results.json (46/46, code_hashes_sha = 27cb20c9...) | d9bed41b63c2e2c9c89221e4a259e5b726fb545f9f713f6dd4316b1a48ff32ad | named in the CODE LOCK v3 row (the guard re-checks it at run time) |
| guard-test-results.json (24/24) | bdc1cad0e991ec54d00fcf6b43a84a95bb094224b9bf21c7ec96ecaccfa4ca5b | named in the CODE LOCK v3 row |
| history/codelock-v2/ (v2 CODE-HASHES 358cde3b, v2 code 15/15, v2 selftest 2a9cd75e, v2 guard 718c8c91) | byte-identical copies | v2 code copied from your read-only scratch copy <workspace>/o3-work/fm-guard-rerun/fm/code (not modified) |

Changed files vs v2: fm_params, fm_engine, fm_pipeline, run_fourmood, count_signals, guard_test, selftest. New: fm_guardlib.py, fm_report.py.
Unchanged (same sha as v2): build_s1s2_copy, fm_regime, fm_s1s2, fm_stats, killswitch, make_snapshot, r2_stats_copy, synthetic. To diff: `diff -r history/codelock-v2/code code`.
No `__pycache__` in code/. Self-tests ran with PYTHONDONTWRITEBYTECODE=1.
backtests/.venv: missing at your review. It was present again at 11:06 MST (made by another process; I did not create it). I re-ran `python3 -m venv --system-site-packages` on it at 11:07 MST:
Python 3.13.5, numpy 2.5.5, pandas 3.0.6, pyarrow 26.0.1, scipy 1.18.1. The four-mood code ran on /usr/bin/python3, which has the same packages.
Real-driver check after the lock (`run_fourmood.py train --review aaa80965`, no price data read): REFUSED with only the missing-keys reason. PREREG sha, code hashes, data manifest, SOURCES entry and self-test re-check all pass.

## Self-test (synthetic only) and guard results
- Self-test 46/46 PASS on the v3 code: units 18/18, amend4 15/15, lookahead 1/1, parity 3/3, driver 1/1, plateau 1/1, planted 6/6, null 1/1.
- Planted edge (HL_TT row): FM-FULL|BASKET t_gate 12.13, p_rand and p_shuf both 0.000999. FM-CALM|AAA t_gate 7.61, both p 0.000999.
  The no-edge arms (FM-FULL|BASKET, FM-CALM, RF-HOLD) do not pass.
- Null arm: 60 cells, 0 full passes, 0 of 56 t_gate > 3. Share of p_rand <= 0.05 is 0.087 (n = 46); KS uniform p = 0.0997 (information only).
- Lookahead perturbation (k = 12000, 20000, 27000) covers the 0.5% sizing, 2% K2, R:R rule and the source-as-written book: no mismatch.
- Guard tests 24/24: all 14 v2 cases plus 10 new ones (section 2, item 10).

## Appendix A v2 (Block A counts, threshold 240; full table in the appendix)
| member | UPPER | LOWER | flag |
|---|---|---|---|
| FM-FULL|BTC | 412 | 169 | AT-RISK |
| FM-CALM|BTC | 200 | 72 | UNDERPOWERED-BY-COUNT |
| FM-RANGE|BTC | 180 | 107 | UNDERPOWERED-BY-COUNT |
| FM-NERV|BTC | 33 | 28 | UNDERPOWERED-BY-COUNT |
| S1+RF|BTC | 1129 | 399 | OK-BY-COUNT |
| RF-HOLD|BTC | 823 | 823 | OK-BY-COUNT |
| FM-FULL|ETH | 370 | 167 | AT-RISK |
| FM-CALM|ETH | 162 | 58 | UNDERPOWERED-BY-COUNT |
| FM-RANGE|ETH | 181 | 115 | UNDERPOWERED-BY-COUNT |
| FM-NERV|ETH | 27 | 24 | UNDERPOWERED-BY-COUNT |
| S1+RF|ETH | 1201 | 398 | OK-BY-COUNT |
| RF-HOLD|ETH | 817 | 817 | OK-BY-COUNT |
| FM-FULL|SOL | 126 | 52 | UNDERPOWERED-BY-COUNT |
| FM-CALM|SOL | 34 | 18 | UNDERPOWERED-BY-COUNT |
| FM-RANGE|SOL | 85 | 38 | UNDERPOWERED-BY-COUNT |
| FM-NERV|SOL | 7 | 6 | UNDERPOWERED-BY-COUNT |
| S1+RF|SOL | 361 | 135 | AT-RISK |
| RF-HOLD|SOL | 251 | 251 | OK-BY-COUNT |
| FM-FULL|BASKET | 908 | 388 | OK-BY-COUNT |
| FM-CALM|BASKET | 396 | 148 | AT-RISK |
| FM-RANGE|BASKET | 446 | 260 | OK-BY-COUNT |
| FM-NERV|BASKET | 67 | 58 | UNDERPOWERED-BY-COUNT |
| S1+RF|BASKET | 2691 | 932 | OK-BY-COUNT |
| RF-HOLD|BASKET | 949 | 949 | OK-BY-COUNT |
| S2+RF|U27 | 118 | 109 | UNDERPOWERED-BY-COUNT |

Totals: 12 UNDERPOWERED-BY-COUNT, 4 AT-RISK, 9 OK-BY-COUNT. No flag changed vs v1. The R:R rule removed 4 distinct raw RANGE signals (ETH 2, SOL 2, BTC 0).
RF-HOLD rows count as OK by count but are NON-COMPLIANT (Holm p = 1 forced), so the members that can actually pass on count are FM-FULL|BASKET, FM-RANGE|BASKET and S1+RF BTC/ETH/BASKET (5).
The four AT-RISK members are FM-FULL BTC/ETH, FM-CALM|BASKET and S1+RF|SOL.

## 2. Item-by-item map (O3 review aaa80965, section 7)

| # | O3 item | Where it is handled (Amendment 4 section A.n; code; test) | Stricter reading taken |
|---|---|---|---|
| 1 | Daily stop 2% binding; 3% only as labelled sensitivity | A.1. fm_params.py:19 `K_DAILY=0.02`; 3% only in `SOURCE_AS_WRITTEN` (fm_params.py:26-27), label "kill switch 3%: not the team limit" inside SAW_LABEL. Tests: `d_K2_daily_loss_2pct_until_next_denver_day_DST` (0.985 no trigger, 0.98 trigger, spring-forward and fall-back days), `A4_1_K_DAILY_binding_2pct_and_3pct_sensitivity_only`, `A4_1_engine_K2_no_flatten_at_1p9pct_flatten_at_2p1pct` | The 3% run is folded into Lead Brain's source-as-written book (no gate, no Holm, not in m), not a separate team-sizing 3% pass |
| 2 | 0.5% risk sizing in every FM book; report risk distribution | A.2. fm_engine.py:127-134 `notional = min(unit x size x eq, RISK_CAP x eq / stop_frac, cash/(1+c))`; trade fields stop_frac, risk_frac, risk_cut, below_unit; fm_report.risk_report (median, max, share cut, share below one unit). Tests: `A4_2_risk_sizing_notional_equals_min_formula_cap_not_binding` / `_cap_binding`, `A4_2_nervous_half_size_still_caps`, `A4_2_synthetic_book_every_entry_risk_le_0p5pct_and_never_above_unit` | "Below 1 unit" = below one full fee-adjusted unit; NERVOUS half-size entries count as below |
| 3 | RANGING skip if R:R < 1.5 at the fill; Appendix A v2 | A.3. fm_engine.py:123 skip "rr_below_1_5" at (target - E)/(E - stop) < 1.5 - 1e-9; count_signals.py applies the same rule. Appendix A v2 logged. Test: `A4_3_ranging_skip_unless_rr_ge_1p5_at_fill` (R:R 2.0 enters, exactly 1.5 enters, 1.49998 skips, 1.2 skips) | none needed |
| 4 | CALM / NERVOUS / S2+RF "R:R NOT ENFORCED" label; R-multiples and cost in R | A.4. fm_params.RR_NOT_ENFORCED_LABEL; fm_report.member_labels (FM-CALM, FM-NERV, S2+RF, FM-FULL's CALM and NERVOUS legs); fm_report.r_report per sub-strategy (CALM, RANGE, NERV, S1, S2): mean win R, mean loss R, payoff ratio, exit shares stop/trail/target/time/other, median KRK_PF cost in R. S1/S2 trades now carry stop0. Test: `A4_4_R_multiples_exit_shares_cost_in_R_hand_values` | A stop exit above the initial stop is counted as "trail" |
| 5 | RF-HOLD "NON-COMPLIANT SCREEN" label; worst / 1st-pct segment, max DD | A.5 + B. fm_params.NON_COMPLIANT_LABEL (O3's exact words); run_fourmood: controls not computed, Holm p = 1 forced, verdict starts with the label; fm_report.rf_extremes. No stop was added (Lead Brain's 11:14 correction). Tests: `A4_5_family_25_m25_rfhold_noncompliant_label`, `A4_5_rfhold_worst_p01_segment_and_maxdd`, driver check `rf_hold_p1_and_noncompliant_label` | RF-HOLD stays in m = 25 (the PREREG counts it) with p = 1 forced |
| 6 | S1+RF long-only and short-only reported; label rule | A.6. fm_report.side_split and s1_label; run_fourmood relabels a gates-met S1+RF as "SCREEN (shorts unmeasured)" unless the long side alone has mean net > 0 and total net > 0 on KRK_PF. Test: `A4_6_s1_side_split_and_label_rule` | Even when every gate passes, the verdict reads "SCREEN (shorts unmeasured)" unless the long side alone is net-positive |
| 7 | Holdout t_gate > 3 | A.7. run_fourmood.py:164 G3 `> 3` in both modes; holdout SCREEN PASS also needs train SCREEN PASS. Test: `A4_7_holdout_G3_needs_t_gt_3` | none needed |
| 8 | DSR at n = 25 AND cumulative (>= 227); report effective trials | A.8. run_fourmood.cum_trials: max(314, 227, --cum-trials, 314 - 25 + effective configs); G9 needs both DSRs >= 0.95 (run_fourmood.py:169). Effective count includes plateau configs and the 16 source-as-written books. Test: `A4_8_DSR_gate_at_m25_and_cumulative_raise_only_floor_314` | Floor 314 (team's highest on the log today), not 227 or 244; effective trials are gated too, not only reported |
| 9 | results .md with every label on every verdict line; PREREG wording; days with a 2% loss | A.9. fm_report.write_md writes results-train.md / results-holdout.md: every verdict line carries all 8 disclosure labels, plus "SCREEN PASS (viewed window, Coinbase prices / Kraken-cost proxy)" / "FAIL (...)" / "INSUFFICIENT SAMPLE", plus days_loss>=2%. A second section puts the team-limit book and the source-as-written book side by side. Tests: `A4_9_loss_days_ge_2pct_and_screen_pass_wording`, driver check `md_verdict_lines_all_labels_and_side_by_side` (25 verdict lines, 16 side-by-side lines) | none needed |
| 10 | Guard hardening (UNCLEARED, after the latest of CODE LOCK and AMENDMENT, prefix in desc/note, selftest sha re-check), with a test for each | A.10. New code/fm_guardlib.py (ported from lowfee guardlib.py 0b144e9a...); run_fourmood.guard lines 54-68. guard_test.py new cases: uncleared_rows, uncleared_word_in_note_poisons_row, clearance_after_lock_but_before_later_amendment, clearance_after_later_amendment_opens, review_prefix_only_in_sha_column, review_prefix_only_in_path_column, cleared_word_only_in_note, review_prefix_in_description_opens, selftest_sha_mismatch_vs_lock_row, lock_row_without_selftest_sha. All 14 old cases are kept, including the two-distinct-rows rule | CLEARED must be in the description column; any SOURCES AMENDMENT row naming four-mood also moves the floor |
| 11 | Lock hygiene: Amendment 4, selftest re-run, CODE LOCK v3, Appendix A v2, keep v1/v2 history, both CLEARED rows after v3 with the new review sha, cite SOURCES lines 185-191, fee sha f4f003b1 | A.11. Amendment 4 logged 11:18; Appendix A v2 logged 11:20; CODE LOCK v3 logged after the self-test; v2 code, tests and hashes byte-identical in history/codelock-v2/ (v2 code copied from O3's read-only scratch copy, verified 15/15); v1 COUNTS / Appendix A untouched; SOURCES and fee-sha citations corrected in Amendment 4 A.11 | none needed |

## 3. Lead Brain's correction (2026-12-05 11:14 MST), in plain words
- **Scored book (team limits):** 2% daily stop, 0.5% risk per trade sized from the stop distance, RANGING entries skipped when R:R at the fill is below 1.5, and RF-HOLD with O3's non-compliant label. Only this book gets gates, p-values and Holm (m = 25).
- **Comparison book, "source as written, not team limits":** the prompt's own rules for the 16 FM members: 3% daily kill, 1 unit = full equity, and no R:R check. It runs on KRK_PF, KRK_PF_2X_D1 and GROSS and reports the same descriptive numbers. It gets no gate, no p-value and no Holm slot, and is not in m. It is counted in the DSR effective-trials number. results-*.md show both books side by side.
- An interim RF-HOLD stop variant (from Lead Brain's earlier note) was drafted and removed before any hash or lock. It is not in v3.

## 4. Next
Waiting for your diff-check row and Lead Brain's row, both after CODE LOCK v3. Nothing runs before both keys are in. The train run is
`nice -n 19 taskset -c <2 cores> python3 run_fourmood.py train --review <new review sha prefix> [--cum-trials N]`. Pass --cum-trials if the team count on the run day is above 314.
