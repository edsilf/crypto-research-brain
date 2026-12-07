# AMENDMENT 4 (2026-12-05): four-mood changes required by the Overseer 3 review, BACKTEST ONLY

Written Sat 2026-12-05, 11:18-11:25 MST (America/Denver, box clock) by the Crypto Backtester executor. Answers the Overseer 3 review
`raw/reviews/overseer-3/2026-12-05-four-mood-review.md` (sha256 aaa809658f510e81df46f2cd513ff2d96d70ec741fe383aea47a1643329c00c7, PREREG-LOG
row "four-mood clearance: OVERSEER 3 REVIEW (status CHANGES ...)", 2026-12-05 11:01 MST). It also records Lead Brain's (CFO) correction relayed
2026-12-05 11:14 MST (section B). It does not edit PREREG.md (c1f7654e...692a) or Amendments 1-3. Where this file differs from them, this file
governs. Nothing here loosens a rule. No strategy code has run on real prices: there is no results-train.json, results-holdout.json or LOCK file.
Where an item was ambiguous I took the stricter reading and say so ("STRICTER READING").

## A. The 11 Overseer 3 items

1. **Daily-loss stop 2% binding.** K_DAILY = 0.02 in the scored book (fm_params.BASE). The 3% value appears only in the descriptive
   "source as written, not team limits" book in section B, which carries the label "kill switch 3%: not the team limit". It is never a
   gate and never in Holm. The K2 self-test is redone at 2%: no trigger at 0.985 of day-start equity, trigger at 0.98, on the spring-forward
   (2026-03-08) and fall-back (2026-11-01) Denver days. There is also an engine-level test: a 1.9% day loss does not flatten, a 2.1% loss does.
2. **0.5% risk sizing binding in every FM book.** notional = min(unit x size x equity, 0.005 x equity / stop_fraction, cash / (1 + c)), with
   stop_fraction = (E - initial stop) / E. This only lowers size. 1x stays. NERVOUS half size stays as a further cap. "E" is the actual fill
   (next open). The fee reserve cash / (1 + c) is unchanged from the PREREG. An entry with stop_fraction <= 0 is skipped ("stop_wrong_side").
   The report gives, per FM variant, the entry-risk distribution (median, max, share cut by the cap) and the share sized below one full
   fee-adjusted unit. NERVOUS half-size entries count as below one unit. Self-tests check the formula on both sides of the cap, the NERVOUS cap,
   and every entry of a synthetic book at <= 0.5% risk.
3. **RANGING R:R.** At the actual fill E: skip unless (target - E) / (E - stop) >= 1.5 - 1e-9, with skip reason "rr_below_1_5". The check runs
   after the existing fill_outside_bracket check. Appendix A v2 recounts every member with this rule (counts only, no outcomes). The power flags
   can only get worse. Any member under 240 enters Holm with p = 1 (that rule is unchanged: such members fail the screen and get p = 1).
4. **CALM / NERVOUS / S2+RF R:R not enforced.** These carry the label "R:R NOT ENFORCED AT ENTRY (trailing exit, no target); no path to paper
   without a new prereg that adds an entry-time R:R rule": FM-CALM, FM-NERV, S2+RF, and FM-FULL for its CALM and NERVOUS legs. Per
   sub-strategy (CALM, RANGE, NERV, S1, S2), the report gives gross R-multiples against the initial risk |E - initial stop| (mean win in R, mean
   loss in R, payoff ratio, exit shares by stop / trail / target / time / other) and the median KRK_PF round-trip cost in R (RT cost / initial
   stop fraction). A stop exit above the initial stop counts as "trail".
5. **RF-HOLD.** All 4 units carry O3's label exactly: "NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% sizing)". It can never be a
   tradable or paper candidate on this prereg. No stop was added to it (see section B). STRICTER READING: RF-HOLD stays in m = 25 because the
   PREREG counts it, its controls are not computed, and it enters Holm with p = 1 forced. That keeps m at 25 and can only make Holm harsher on
   the others. The report gives its worst segment, 1st-percentile segment and max drawdown.
6. **S1+RF long and short apart.** The report gives long-only and short-only n, mean net and total net (KRK_PF). Label rule: "SCREEN (shorts
   unmeasured)" unless the long side alone has mean net > 0 and total net > 0 on KRK_PF in the same block. If all gates pass but the long side
   alone does not, the verdict reads "SCREEN (shorts unmeasured) (gates met; ...)", not SCREEN PASS. Short borrow and funding are not measured.
   Shorts cannot be done on US spot.
7. **Holdout bar t_gate > 3** (not 2): G3 uses > 3 in both modes in run_fourmood.aggregate, which makes PREREG H3 t_gate > 3. Holdout SCREEN
   PASS also needs that member's train verdict to be SCREEN PASS (G1-G10).
8. **DSR.** "SCREEN PASS" needs DSR >= 0.95 at n_trials = 25 (m) AND at the cumulative count. Cumulative count = max(314, 227, --cum-trials N,
   314 - 25 + effective configs evaluated). 314 is the highest cumulative count on PREREG-LOG today (shorts-futures preregs, rows of
   2026-12-05 00:49 MST). --cum-trials can only raise it. STRICTER READING of "report effective trials": I also gate on it. Effective configs =
   per member 1 base + every plateau config run + 1 source-as-written book (FM members). The report shows the effective count. The operator must
   pass --cum-trials with the team's count on the run day if it is higher than 314.
9. **Results report.** run_fourmood writes results-train.md and results-holdout.md. Every verdict line carries all disclosures: survivorship,
   mixed Block A, Block B information-only, split move, SOL before 2021-06-17 not measured, interim until 2027-01-01, Kraken-cost proxy, team
   limits. The wording is "SCREEN PASS (viewed window, Coinbase prices / Kraken-cost proxy)", "FAIL (gate list)" or "INSUFFICIENT SAMPLE".
   Never "confirmed". Each line also gives days with a daily loss of 2% or more, per variant.
10. **Guard hardening.** New code/fm_guardlib.py, ported from 2026-12-04-lowfee-scalping/code/guardlib.py (sha256
    0b144e9a253c2114cec83adfa1f850e4bc4211ef7fe3fc1bb1d312aa9f0cd0b5). Rules:
    - UNCLEARED and NOT CLEARED anywhere in a row mean the row never counts.
    - A clearance row must come after the latest of the last "four-mood CODE LOCK" row and the last four-mood AMENDMENT row (any description
      naming four-mood and AMENDMENT).
    - STRICTER READING: the word CLEARED must be in the description column, not only in the note.
    - The review prefix must be in the description or note column of the same row (not the path or sha column).
    - Two distinct rows are still required: Overseer 3 without Lead Brain, and Lead Brain without Overseer.
    - Run-time re-check: selftest-results.json's sha must equal the sha that the last CODE LOCK row names ("selftest-results.json <sha256>"), its
      code_hashes_sha must equal the current CODE-HASHES.sha256, and it must be all-pass.
    guard_test.py adds a test for each rule.
11. **Lock hygiene.**
    - This file is hashed, chmod 444 and logged.
    - The self-test is re-run on synthetic data, with new checks for items 1-3, 4-10 and section B.
    - CODE LOCK v3 is logged after this row. Appendix A v2 is logged.
    - v1 (a74c5e82) and v2 (358cde3b) stay as history. The byte-identical v2 code and test outputs are in history/codelock-v2/. The v2 code was
      copied from O3's read-only scratch copy and verified 15/15 against the v2 CODE-HASHES.
    - Both CLEARED rows must come after CODE LOCK v3 and carry the new review's sha.
    - Citation fix: the four-mood SOURCES.md entry is now lines 185-191 (Amendments 1-2 cited 148-154; the file grew).
    - The fee file sha moved to f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551 (PREREG-LOG row 2026-12-04 22:48 MST, which
      supersedes the f996d59c... that Amendment 3 cites). The value is the same (0.02%/side), and the code hard-codes 0.0004 RT.

## B. Lead Brain's correction (relayed 2026-12-05 11:14 MST; it supersedes her earlier note asking for a stop on RF-HOLD)
- **Primary scored book = team-limit version.** It has the 2% daily stop, 0.5% risk sizing from the stop distance, the R:R >= 1.5 check on
  RANGING, and RF-HOLD labelled per O3. This book carries the gates and Holm (m = 25, unchanged). No RF-HOLD stop variant exists. An interim
  draft with one was removed before any lock or hash.
- **Descriptive comparison: "source as written, not team limits".** This is the PREREG's original rule set for the 16 FM members: 3% daily kill,
  1 unit = full equity (no risk cap), and no RANGING R:R check (fm_params.SOURCE_AS_WRITTEN). It runs on rows KRK_PF, KRK_PF_2X_D1 and GROSS,
  on the same blocks. It reports trades, win rate, mean net, total net and return, max DD, Sharpe, t, days with a loss of 2% or more, and entry
  risk. It has no gate, no p-value, no Holm slot, and it does not count toward m. It is counted in the effective-trials number for DSR (item 8,
  stricter). S1+RF and S2+RF already run on their own 0.5% / 2% book, and RF-HOLD has no sizing rule, so none of them gets this book.
  results-*.md write the two books side by side in plain words. A pass on the descriptive book never rescues a FAIL.

## C. Unchanged
Everything else in PREREG.md and Amendments 1-3 is unchanged: data, split, blocks, regimes, entries, exits, cost rows (KRK_PF primary;
HL, maker and BUS_TT sensitivity only), controls, plateau, walk-forward, PBO, power threshold 240, the two-key rule (hardened above), Block B
information-only, and backtest only. Any pass still needs 30 days of paper on a risk-compliant book and the Owner's own approval.
