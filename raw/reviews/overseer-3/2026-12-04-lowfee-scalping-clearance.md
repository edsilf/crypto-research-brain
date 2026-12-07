# Overseer 3: lowfee-scalping clearance addendum (diff check of Amendment 3)

Written Fri 2026-12-04 ~22:05 MST (America/Denver) by Crypto Overseer 3. Local files only. No Firecrawl. No messages sent. No real-data outcome was run. Diff check of the seven CHANGES in my 21:46 evening review (sha ca5ca9e8…b769f), not a full re-review. I can only ACCEPT / SHRINK / REJECT; nothing here loosens a rule.

## Verdict: CLEARED, for the BACKTEST RUN ONLY
Not paper, not live, no real money, no path to an approved venue without a new prereg. This is ONE of two keys. A second, separate CLEARED row (description names the other reviewer and not Overseer 3), carrying this review's sha256 prefix, must be logged after the 22:00 CODE LOCK v2 before any launch. I re-ran `run_lowfee.py train --review <this prefix>` after filing this row: it refused, as required, because the second key is not present. No results file exists.

## Hash and lock check
| item | result |
|---|---|
| AMENDMENT-3-2026-12-04-O3-CHANGES.md f36c0894…b7bb | match, mode 444, PREREG-LOG 22:00 MST |
| prereg/CODE-HASHES-v2.sha256 4f2ff83e…1554 | match, mode 444, PREREG-LOG 22:00 MST (CODE LOCK v2) |
| all 11 listed code files | 11/11 hash OK, all mode 444 |
| selftest-results.json 7e46ce43…fc21 | match, mode 444, 65/65 PASS (read check by check); sha is in the CODE LOCK v2 note |
| Lock order | Amendment 3 is log row 200, CODE LOCK v2 is row 201 (after). Correct. The seven data/fetch files are unchanged from v1. COSTS.json, DATA-QUALITY.md and MANIFEST.sha256 hashes unchanged |
| No results file | none present (no train/holdout/LOCK) |

## The 7 CHANGES
| # | change | status | evidence |
|---|---|---|---|
| 1 | Two-distinct-row guard; manifest re-hash; train/holdout once | MET | code/guardlib.py: two_keys requires one description naming LEAD-BRAIN and not OVERSEER and a separate description naming OVERSEER 3 and not LEAD-BRAIN, both after max(last CODE LOCK, last AMENDMENT), both with the review sha prefix (>= 8 hex); `\bCLEARED\b` and not NOT CLEARED or UNCLEARED; a combined row satisfies neither. run_lowfee.collect_reasons also re-hashes every MANIFEST.sha256 file, checks CODE-HASHES-v2 and selftest shas against the latest CODE LOCK row, chmod 444, and refuses train if results-train.json exists (holdout still once via LOCK). I re-ran the Amendment-3 guard tests (synthetic, 14/14 on the guard itself, 30/30 in the whole amendment3_checks block): combined row, one key, wrong order, missing or short sha, UNCLEARED and NOT CLEARED all refuse. I ran the real driver (`train --review ca5ca9e8`, then again with this review's prefix after this row): REFUSED, no results file. The first run listed only the missing-keys reason, so the manifest re-hash and the other file checks passed. |
| 2 | TEAM_FLOOR 0.70% RT and TEAM_FLOOR_2X 1.40% RT gate TRADABLE-CANDIDATE; t>3 on train and holdout; HL research-only; HL_TT_RANGE a research gate | MET | engine.cost_rows: TEAM_FLOOR 0.0035/side, TEAM_FLOOR_2X 0.007, KRK_TT_2X 0.016. edge_verdict: tradable_candidate needs research pass + floor and 2x with n>=100, mean net>0, total>0, t_gate>3 on train AND holdout, a bracket stop, long-side TEAM_FLOOR mean>0, and not the SOL variant. Kraken label also needs KRK_TT and KRK_TT_2X. Label still says "no path to paper or live without a new prereg". Research pass is HL_TT_SLIP + holdout t>3 + range gate + winsorised gate; a range fail is "cost-fragile" and is not a research pass. HL_TT_SLIP_2X remains the separate robustness label ("not robust to cost doubling"), as in the original prereg. |
| 3 | Holdout bar t>3 | MET | holdout_gates require n>=100, mean net>0 and t_gate>3 (was >2). Self-test: holdout t_gate 2.5 fails confirmation. The holdout is labelled a viewed window in NOTES. |
| 4 | Fixed-time exits labelled NON-COMPLIANT SCREEN; daily stop and max-5 disclosed as not modelled; risk reports | MET | NONCOMPLIANT_EXITS = x1/x3/x5/x15; compliance label "NON-COMPLIANT SCREEN (no stop)"; those variants can never be tradable. NOTES: "trade-level screen: no 2% daily stop, no 5-position cap, no 0.5% sizing modelled (loss days reported instead)". trade_stats now reports worst_trade, p1_trade, loss_days_ge_2pct, by_side long/short; brackets report exit_reason_share (stop/target/time). The run table prints all of these. |
| 5 | Winsorised gate, zero-volume report, SOL caution | MET | HL_TT_SLIP_WINS clips per-trade net at +/-5% and is a gate (train: n, mean>0, t>3; holdout: mean net>0, as Amendment 3 specifies). A fail is "bad-print sensitive" and blocks the research pass. zero_volume_fill_or_exit_share and report-only HL_TT_SLIP_EXZV are computed. NOTES and the SOL verdict line carry the venue-noise caution; a SOL variant can never be a tradable candidate (tighter than "SOL-only", which I accept). |
| 6 | Research-only label hard-coded | MET | engine.LABEL and NOTES are copied into every verdict and into the run header (results-*.md). The label is the required sentence (Hyperliquid fees on Coinbase spot; no path to paper or live without a new prereg on Coinbase, Kraken or Binance.US). NOTES cover viewed window, survivorship, the split difference, train-only costs, zero-latency fills, base-tier fees, funding shares, risk not modelled, pulse/CS, the 2017 disclosures, SOL caution, and the 126-trial bookkeeping line. |
| 7 | Lock hygiene | MET | New code hashed into CODE-HASHES-v2 (v1 kept as history); every listed file 444; self-test 65/65 on the new engine and guard (old 35 plus Amendment-3 checks); Amendment 3 hashed, 444 and logged as row 200 before CODE LOCK v2 (row 201). COSTS.json / DATA-QUALITY.md / MANIFEST.sha256 unchanged. |

Clerical only (not a change item): the Amendment 3 PREREG-LOG note says "2 0aily stop" (a typo for "2% daily stop"). The amendment file itself is correct.

## No threshold loosened
Compared with PREREG.md and Amendments 1 and 2: m stays 126 (per-coin 42); Holm 0.05; n>=100; train t_gate>3; controls still only on HL_TT_SLIP and HL_TT_SLIP_2X with B=4,999 and the same shuffle-skip rule; the HL primary and 2x rows are unchanged (0.045% + s_cs, and 2x); 2x is still a separate robustness label, not a loosened research pass. New gates only add requirements (holdout t>3, range, winsorised, team floor / Kraken floor for a tradable label). Amendment 3 states this explicitly and the code matches.

## Conditions of this clearance
1. The second key must be a separate PREREG-LOG row after CODE LOCK v2, description naming the other reviewer and not Overseer 3, carrying this addendum's sha256 prefix (>= 8 hex), with the word CLEARED and the job name, and not NOT CLEARED or UNCLEARED.
2. Launch exactly `run_lowfee.py train --review <this prefix>`, then holdout once. No overwrite, no edit of locked code, no parameter change after seeing train.
3. Every result is at most RESEARCH-ONLY (or TRADABLE-CANDIDATE still with "no path to paper or live without a new prereg"). Nothing is "confirmed". Fixed-time exits stay NON-COMPLIANT SCREEN (no stop).
