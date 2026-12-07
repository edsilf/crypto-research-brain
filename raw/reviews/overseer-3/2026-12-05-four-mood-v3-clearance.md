# Overseer 3: four-mood v3 clearance addendum (diff check of Amendment 4)

Written Sat 2026-12-05 ~11:45 MST (America/Denver) by Crypto Overseer 3. Local files only. No Firecrawl. No messages sent. No real-data outcome was run. Diff check of the 11 CHANGES in my 11:01 review (sha aaa80965…00c7) plus Lead Brain's 11:14 correction, not a full re-review of the idea. I formed this verdict from the locked files and the v2-to-v3 diff before reading any other overseer's view. I can only block or shrink; nothing here loosens a rule.

## Verdict: CLEARED-WITH-CONDITIONS, for the BACKTEST RUN ONLY
Not paper, not live, no real money, no path to an approved venue without a new prereg and the Owner's own approval. This is ONE of two keys. A second, separate CLEARED row (description names the other reviewer and not Overseer 3), with CLEARED in the description column, carrying this addendum's sha256 prefix, must be logged after the 11:39 CODE LOCK v3 before any launch. I will re-run `run_fourmood.py train --review <this prefix>` after filing this row: it must refuse, as required, because the second key is not present. No results file exists.

## Hash and lock check
| item | result |
|---|---|
| AMENDMENT-4-2026-12-05-O3-REVIEW.md d1e2e546…0424 | match, mode 444, PREREG-LOG 11:18 MST (row 245) |
| APPENDIX-A-v2-2026-12-05-power-counts.md 7dd2b30b…9ff7 | match, mode 444, PREREG-LOG 11:20 MST (row 246); COUNTS-train-v2.json 35912313…a12b matches the log note |
| prereg/CODE-HASHES.sha256 27cb20c9…e285 | match, mode 444, PREREG-LOG 11:39 MST (row 248, CODE LOCK v3). This is the last four-mood CODE LOCK. v1 a74c5e82 and v2 358cde3b are superseded and kept as history |
| all 17 listed code files | 17/17 hash OK, all mode 444 |
| selftest-results.json d9bed41b…32ad | match, mode 444, 46/46 PASS (read check by check); sha and all-pass are named in the CODE LOCK v3 note; code_hashes_sha inside = 27cb20c9 |
| guard-test-results.json bdc1cad0…ca5b | match, mode 444, 24/24 (locked file). I re-ran guard_test.py on a scratch copy: 24/24. The locked file's "real log" case had a CODE-HASHES / selftest sha mismatch because it was run just before the 11:39 log row. The re-run against the current log refuses only on missing keys |
| REVIEW-PACKET-for-O3-v3.md 36dcac54…40e0 | match, mode 444 (not a lock file; used as a map) |
| data-snapshot/MANIFEST.tsv 914c5ad0…25ff | unchanged, mode 444 |
| PREREG.md c1f7654e…692a and Amendments 1–3 | unchanged, mode 444 |
| Lock order | Amendment 4 (11:18) then Appendix A v2 (11:20) then CODE LOCK v3 (11:39). Correct. Both CLEARED rows must come after 11:39 |
| v2 archive | history/codelock-v2/ CODE-HASHES, selftest and guard shas match the v2 lock. sha256sum -c 15/15. Byte-identical to the v2 code I reviewed at 11:01 |
| No results file | none present (no train/holdout/LOCK) |

Files that differ vs v2: count_signals.py, fm_engine.py, fm_params.py, fm_pipeline.py (report fields only), run_fourmood.py, guard_test.py, selftest.py, plus new fm_guardlib.py and fm_report.py. Unchanged vs v2 (hash-equal): build_s1s2_copy, fm_regime, fm_s1s2, fm_stats, killswitch, make_snapshot, r2_stats_copy, synthetic. Costs, split, family m = 25, Holm m = 25, data and primary KRK_PF row are unchanged. Nothing in the diff loosens a gate, cost, or sample rule.

## The 11 CHANGES
| # | change | status | evidence |
|---|---|---|---|
| 1 | 2% binding daily stop; 3% sensitivity only | MET | fm_params.BASE K_DAILY = 0.02. 3% is only K_DAILY_SENS / SOURCE_AS_WRITTEN (descriptive book). Self-test K2 retitled for 2%: no trigger at 0.985, trigger at 0.98, DST days kept; engine test: 1.9% does not flatten, 2.1% does. Re-ran amend4: both pass |
| 2 | 0.5% risk sizing from stop distance | MET | fm_engine: notional = min(unit x size x equity, RISK_CAP x equity / stop_fraction, cash / (1+c)); stop_fraction <= 0 skipped; only lowers size; NERVOUS 0.5 is a further cap. risk_frac, risk_cut, below_unit logged. Report: median/max risk, share cut, share below 1 unit. Self-test: formula on both sides of the cap, NERVOUS cap, every entry of a 61-trade synthetic book at <= 0.5% (max 0.5000000000000001, float) |
| 3 | RANGING skip if R:R < 1.5 at fill; Appendix A v2 | MET | After fill_outside_bracket, skip unless (target - E) / (E - stop) >= 1.5 - 1e-9, reason rr_below_1_5. count_signals.py uses the same rule. Appendix A v2: counts only, no outcomes; 4 distinct raw RANGE signals removed (ETH 2, SOL 2); UPPER/LOWER stayed the same or fell by 1; flags unchanged (12 underpowered, 4 at risk, 9 OK). Self-test: 2.0 and exact 1.5 enter, just-below and 1.2 skip |
| 4 | R-multiple and cost-in-R reporting; CALM/NERVOUS/S2 label | MET | fm_report.r_report: mean win in R, mean loss in R, payoff ratio, exit shares (stop / trail / target / time), median KRK_PF cost in R. Applied to every non-RF-HOLD member. FM-CALM, FM-NERV, S2+RF and the CALM/NERVOUS legs of FM-FULL carry the required "R:R NOT ENFORCED AT ENTRY..." label. Hand-value self-test passed |
| 5 | RF-HOLD NON-COMPLIANT label; never tradable | MET | Exact label on all 4 units. screen_pass forced off; controls p = 1, no plateau; Holm p = 1 forced (m stays 25, which can only make Holm harsher on the others); survivors exclude it; a met-gates case is rewritten to "screen gates met (not a pass)", never SCREEN PASS. Report: worst segment, 1st percentile, max DD |
| 6 | S1+RF long-only and short-only reporting | MET | side_split n / mean net / total net on KRK_PF. Verdict becomes "SCREEN (shorts unmeasured) (gates met; ...)" unless the long side alone has mean net > 0 and total net > 0. Cannot be SCREEN PASS without that |
| 7 | Holdout t_gate > 3 | MET | aggregate G3 uses > 3 in both modes. Holdout SCREEN PASS also needs the train verdict to be SCREEN PASS. Self-test: t = 2.5 fails G3, t = 3.5 passes |
| 8 | DSR at 25 AND at the cumulative count (>= 227; now 314) | MET | G9 needs both DSRs >= 0.95. n_cum = max(314, 227, --cum-trials, 314 - 25 + effective configs). --cum-trials is raise-only (cli 100 stays 314; cli 400 becomes 400). Effective configs include base, plateau configs and the source-as-written book, which only raises the count. Self-test: a case with DSR_m = 0.99 and DSR_cum = 0.93 fails G9 |
| 9 | Labels on every verdict line in results .md | MET | run_fourmood writes results-train.md and results-holdout.md. Every verdict line carries the survivorship, mixed Block A, Block B information-only, split-move, SOL, interim, Kraken-proxy and team-limit disclosures, plus days with a loss of 2% or more. Wording is "SCREEN PASS (viewed window, Coinbase prices / Kraken-cost proxy)", "FAIL (gate list)" or "INSUFFICIENT SAMPLE". Never "confirmed". Driver-smoke self-test: 25 verdict lines, all labels, 16 side-by-side rows |
| 10 | Guard hardening | MET | fm_guardlib.py: UNCLEARED and NOT CLEARED anywhere never count; floor is the latest of the last CODE LOCK and last four-mood AMENDMENT; CLEARED must be in the description column; the review prefix must be in the description or note of the same row (path and sha columns do not count); two distinct rows (Overseer 3 without Lead Brain without Overseer); selftest-results.json sha re-checked against the CODE LOCK row, code_hashes_sha and all-pass. I re-ran 24/24 on a scratch copy, including UNCLEARED, a later amendment, prefix-only-in-sha, CLEARED-only-in-note, and self-test sha mismatch |
| 11 | Lock hygiene | MET | Amendment 4 hashed, 444, logged before CODE LOCK v3; Appendix A v2 logged; self-test 46/46 on synthetic data with new checks for items 1–10 and section B; v1/v2 kept; SOURCES.md lines 185–191 and fee-file sha f4f003b1 noted. No locked file was edited |

## Lead Brain's 11:14 correction (team-limit book is the only scored book)
MET, and it does not loosen anything. The scored book is PR.BASE (2% daily stop, 0.5% sizing, RANGING R:R check). Gates, Holm, controls, plateau, walk-forward, PBO, screen, survivors and verdicts use only that book.

The "source as written, not team limits" book (K_DAILY=0.03, RISK_CAP=None, RR_CHECK=False) runs only for the 16 FM members, on KRK_PF / KRK_PF_2X_D1 / GROSS, and is stored under report.source_as_written with gate=None and holm=None. It has no p-value, no Holm slot, and is not in m. It is counted only as +1 effective config per FM member, which raises the DSR bar. results-*.md prints it side by side and says it never rescues a FAIL. I found no path from that book into aggregate(), screen_pass, controls, plateau, survivors or a SCREEN PASS label. A self-test shows a 1.2 R:R ranging trade is taken only in that book, and that its 3% kill does not fire at a 2.5% day loss.

RF-HOLD has no stop variant (an interim draft was removed before lock, per Amendment 4). That matches my item 5.

## Conditions of this clearance
1. The second key must be a separate PREREG-LOG row after CODE LOCK v3 (11:39, sha 27cb20c9…e285), description naming the other reviewer and not Overseer 3, with the word CLEARED in the description column, carrying this addendum's sha256 prefix (>= 8 hex), naming four-mood, and not containing NOT CLEARED or UNCLEARED.
2. Launch exactly `run_fourmood.py train --review <this prefix>`, then holdout once. If the team's cumulative trial count on the run day is above 314, pass `--cum-trials N` (raise-only). No overwrite, no edit of locked code, no parameter change after seeing train.
3. Every result is at most a screen on a viewed window (Coinbase prices / Kraken-cost proxy). Nothing is "confirmed". RF-HOLD stays NON-COMPLIANT SCREEN and can never be a paper candidate on this prereg. The source-as-written book is descriptive only. Any later pass still needs 30 days of paper on a risk-compliant book and the Owner's own approval before small size.

## What I did not do
No real-data run, no Firecrawl, no message sent. Guard tests 24/24 and self-test parts units 18/18 and amend4 15/15 were re-run on a scratch copy at <workspace>/o3-work/fm-v3-rerun (not the locked folder). I did not re-run the planted (~11 min) or null arms; I checked the locked 46/46 file against the CODE LOCK v3 sha instead.
