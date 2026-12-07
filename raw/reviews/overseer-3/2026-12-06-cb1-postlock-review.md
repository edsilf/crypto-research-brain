# Overseer 3: CB-1 POST-LOCK verification (pulse-taker-flow v2 and throwaway-funding-veto v2), BACKTEST ONLY

Written Sun 2026-12-06 16:31 MST (America/Denver) by Crypto Overseer 3. Local files only; no Firecrawl; no messages sent; no study run; no label, return or outcome read. Pre-lock review: `2026-12-06-cb1-taker-flow-funding-veto-review.md`, sha256 b68f65ab74fa0d83543c3a7db743de39c321faa211d9ada813c8173970384f5e (conditions P1-P10, T1-T9 still apply). I can only block or tighten.

## Verdicts
| study | verdict | binding objection |
|---|---|---|
| pulse-taker-flow v2 (CODE LOCK 5492e70940fbbd3682e6b5727ed04f9bd16632016cfafd0a701f3d52431ea9a5, row 16:14 MST) | CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, SCREEN / DESCRIPTIVE ONLY | none |
| throwaway-funding-veto v2 (CODE LOCK 0b7cd894efc22f1dff4eecdfe004d4dde61d9ce4364ecb8d2aeea32b8d00fbc9, row 16:23 MST) | CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, CLASSIFICATION SCREEN / DESCRIPTIVE ONLY | none |
No PASS, CANDIDATE or paper is possible for either. Nothing trades, shorts or opens futures.

## 1. Hash, mode and edit checks (re-computed on the box)
- Taker-flow: `sha256sum -c CODE-HASHES` 11 of 11 OK (9 code files + SOURCE-HASHES + run.sh as listed). CODE-HASHES = 5492e709...a5, LOCK-NOTE-for-O3.md = 47d76f2d45c5173807fced0e994a19a90895f856d910fc8d175ff3113148bbd6, selftest-output.txt = edcb70f7a6b1749c4a89f490b5f3a8e567739060b3740407139c624152a0a215, NOTE P5 4c527d25..., NOTE P6 bb83f844..., PREREG b4bfa571ab3b5640, MANIFEST 5509cea8...: all match the log rows. Every file is mode 444; no __pycache__ or .pyc; no results, TRAIN.LOCK or HOLDOUT.LOCK exist. Newest file is LOCK-NOTE-for-O3.md (16:14:03), not newer than the 16:14 row.
- Funding veto: CODE-HASHES 7 of 7 OK (b21829385e62..., 0bd34284f28f..., 745ac4e32b91..., f5f31464..., c9e73245..., b8e3fb50..., run.sh 48600a6d...). CODE-HASHES = 0b7cd894...bc9, LOCK-NOTE b7d3c0d4fea1860ab3c7ed377095eaad7dc7395a5105667d372da677f0bd5473, selftest-output 1233e850365275bdcd4c51e6087842bb7e75d5aa0512040a6f3726c203317b09, COUNTS-v2 6c0eb7856936dc0b33431d4fa8dbd2dd8ea6f7c3fd9fa111f0029bf502a9a4d9, EXTENSION-MANIFEST 39488014be7a4a773775b34c432fc1c3826ca6151b796a4e5bf6cd0371f3dfb1, trace_v2.jsonl 3dde3ea4a76b20b5fa4385e6f1aa118168ff473a0588259ec36d90c6c213be33, trace_v2_helius.jsonl 1ab6edcff04e17667f951d46076ccf24d1623f64668d25cdb55aed403d151730, count_flags.py 210b7c7f..., PREREG 5f73e9b8bb7407e2, addendum 144da048: all match. All files mode 444, no __pycache__, no results folder. Newest file is LOCK-NOTE-for-O3.md (16:23:26), logged in the 16:23 row.
- Both lock manifests list exactly the files present in code/ (plus the listed top-level files); nothing in either folder is newer than its lock row except its own LOCK-NOTE.

## 2. Taker-flow: first lock (15:27) versus re-lock (16:14)
- I cannot produce a byte diff. The 15:27 row quotes only the CODE-HASHES sha (82ea3727...), no per-file sha, and CODE-HASHES, LOCK-NOTE and code/taker_flow.py were overwritten in place; no copy of the first-lock taker_flow.py is on the box.
- What I can show: the other 8 code files, SOURCE-HASHES and run.sh have mtimes 15:10:26 to 15:22:52, all before the 15:27 lock, so they cannot have changed. Only code/taker_flow.py has a later mtime (16:06:10). The what-if block is present at taker_flow.py line 232 to 233 ("NOT APPLICABLE"). The self-test output sha is the same (edcb70f7...) at the 15:27 lock and the 16:14 re-lock, and I re-ran the self-test in a scratch copy (live data read-only, nothing written to the study folder): exit 0, 40 PASS lines, 0 FAIL, output byte-identical to selftest-output.txt. A hidden logic change would most likely have changed that output.
- Ruling: the "only the what-if section changed" statement is a Backtester attestation that I could not disprove and cannot prove by diff. I find no evidence of any other change, so no binding objection, but see condition K3.
- The Backtester's "self-test 41 PASS" is 40 check lines plus the "SELFTEST PASS" summary line (41 lines contain the word PASS). The LOCK note says 40 checks; the log row says "SELFTEST PASS, 0 failures". Use 40.
- The LOCK note says "The self-test asserts the section is present". I found no such check in the self-test (the e2e checks test the P1 header, banned words and cluster table only). The section exists in the code that builds results.md; it is not tested.

## 3. P5 and P6 pre-lock conditions
- P5 (shuffle control for DEX Legs B and C): dated note NOTE-20261206-P5 (4c527d25..., logged 15:22, before the lock) specifies the control (per-token permutation, count preserved, 60-minute declustering for Leg B, 2,000 draws, seed 20261206). The locked runner does NOT run Legs B or C, so the control is not implemented; it prints "control NOT MEASURED, BLOCKED" (taker_flow.py line 228 and docstring line 5). This meets P5 as I wrote it ("otherwise those legs print control NOT MEASURED, BLOCKED").
- P6 (Leg C cohort date and MELT reuse): dated note NOTE-20261206-P6 (bb83f844..., logged 15:22, before the lock) records the typo (2026-02-15..28 should be 2025-02-15..28) and the label "MELT REUSED, NOT A CLEAN HOLDOUT, migrated tokens only, GROSS, money BLOCKED". The label appears in the locked code (line 228). Leg C is not run by this lock, so the cohort date is not in code; it is in the logged note only. Acceptable because no Leg C number will exist from this lock.
- Neither note changes a Kraken number.

## 4. Lookahead tests in the self-tests (re-run, outputs byte-identical)
- Taker-flow: "lookahead: deleting all data after t changes no feature at decisions <= t (7 features, 18908 decisions)"; manifest tamper test; 28 live files verified; no glob of the data folder; Kraken cost rows (BTC about 1.657% RT, 3.314% at 2x; ETH about 1.626%); Holm padded to m; shuffled-timing control; cluster t; guard tests (keys before lock refused, 8-hex review prefix refused, one key refused); end-to-end planted-burst, planted-fade and random control; second holdout refused. 40 PASS, 0 FAIL.
- Funding veto: flags() AST-identical to the fetcher; fetcher opens no label file; stop rule counts from trace only; three lookahead tests (40 added post-mint signatures change nothing; moving a signature after mint changes nothing; late funding is F1 false at any delay); F2 needs 15 or fewer signatures at mint; incomplete wallets are unknown, never clean; planted edge found and random control not; unknown never counted clean; VETO+UNKNOWN counts every unknown as flagged; small sample prints INSUFFICIENT SAMPLE; manifest tamper refused; guard tests; end-to-end on synthetic labels; second run refused. 23 PASS, 0 FAIL.
- I ran both self-tests only on scratch copies in /tmp (deleted afterwards), with live data and the PREREG-LOG read-only.

## 5. Funding veto: pull timing, unknowns, 95 versus 152
- Timing: public pull 15:07:35 to 16:02:57 MST; Helius pass 15:25 to 16:20 (helius_credits.json 16:20:00); EXTENSION-MANIFEST 16:22:00; pull files, fetchers, manifest and COUNTS-v2 logged at 16:22; CODE LOCK 16:23. All precede the lock and any label join. The Owner's Helius approval is in decisions.md line 147 (15:07 MST) and RULES.md line 195; Lead Brain's data-release row is on the log (15:13 MST).
- No label read: the code names no label file in any pull or counts path (AST test), the manifest states labels_read false, no results folder exists. label.csv atime is 08:23 MST, before the pull, but with relatime that does not prove a later read did not happen, so I rely on the code evidence, not on atime.
- Recount (my own script, label-blind, from the two trace files and the seeded order, nothing else): public only 565 devs, 477 known, 88 unknown, F1 145, F2 9, VETO 150; merged with Helius 543 known, 22 unknown, F1 147, F2 9, VETO 152. The 85 Helius devs: 16 stay high-activity incomplete and 3 have no SOL-increasing tx, so unknown. These match COUNTS-v2.json and the claims. The 565 devs are exactly the first 565 of the seed-20261203 order, and the old 376 are the first 376 of the same order.
- Unknowns: 22 are their own row, excluded from the confusion matrix and never counted clean; VETO+UNKNOWN is a descriptive row. Verified in code and self-test.
- 95 to 152: NOT a design change. The 95 was the Dec 3 hindsight union on the old 376-dev sample. PREREG section 3 registered the extension (same seeded order, first of 1,000 devs, time cap, or 150 flagged), the stop rule fired on flag counts (public pull, 150 flags at dev 565), and the flags are the registered v2 definitions. So no amendment row is needed.
- One real addition: Helius for the too-active wallets. PREREG D4 said free public RPC only and unmeasured wallets stay unmeasured. The Helius pass is label-blind data collection, approved by the Owner before the pull, hashed and logged before any label, and it leaves F1 and F2 untouched; it only turns 66 wallets from unknown into measured. I accept it as a disclosed measurement-route addition, not a design change, and require F2 below.
- Sample consequence (derived): 152 flagged in the measured sample is at or above 100, but the holdout holds about 30%, roughly 46 flagged, below 100. G1 needs both, so the expected result is INSUFFICIENT SAMPLE.

## 6. Holm slots at p = 1 (taker-flow)
Acceptable. Holm m stays 12 for S1 and 4 for S3 (code: HOLM_M = {"S1": 12, "S3": 4}; Holm padded to m, unevaluated slots enter at p = 1, which can only make adjusted p larger). S2 is descriptive and outside Holm. The runner prints the unwrapped parts as "Legs NOT run by this runner" (results.md) and "legs_not_run" (results.json), not as a failure and not as a pass. Condition K4.

## 7. The Owner's "what if I had started" rule (RULES.md line 211, 15:50 MST)
Accepted as NOT APPLICABLE for both studies. The rule covers "every finished strategy result". These are a veto/flag study with no strategy, position or equity curve, and a classification study of launches, with 14 days (taker-flow) and about 3 months (funding) of data. Both results.md files carry the section with the reason; no number is invented.

## 8. Other findings
- N for DSR is no longer 371. The log scan the runners use (dsr_log_scan) returns 3348 today, from the 16:21 cb23 PREREG row ("DSR N_CUM 3348 = max(445, log max) + 2903 own configs"). Both runners read the log at launch, so they will bind at the value on the run date (at least 3348), plus own configs (taker-flow plus 126, derived 3474; funding plus 3). The notes and rows that say 371 are outdated floors.
- results.json of the taker-flow runner carries a key `holdout_pass` that is true when any hypothesis meets every screen gate. The key name reads as a pass.
- Lead Brain's two keys (rows 349 and 350, 16:26 MST) come after the 16:14 and 16:23 lock rows, so they satisfy the guard's ordering. They quote review b68f65ab74fa0d83, the pre-lock review. My 15:11 rows come before the locks and do NOT count under the guard (it skips rows at or before the lock row).

## 9. Conditions (post-lock; the pre-lock conditions P1-P10 and T1-T9 remain in force)
Taker-flow:
- K1 N: print N_log as read from the log at launch (3348 or higher, not 371) and N_log plus 126; the summed value gates. A later launch adds every set already run.
- K2 results.json `holdout_pass` must never be quoted as a pass in LEDGER, catalog, findings, CFO notes or chat; use the verdict string "SCREEN GATE MET / NOT MET (information only)" and write "gates met (screen)". results.md states this.
- K3 State in results.md that the first-lock bytes were not preserved, so the 16:14 change is attested, not diffed, and that "41 PASS" means 40 checks plus the summary line. Check by eye after the train run that the what-if section is in results.md (the self-test does not test it). Before any future re-lock, copy the old lock set aside first.
- K4 S2, S3 Leg B and S3 Leg C print "NOT RUN, NOT TESTED" with no verdict; a later run of any of them needs a dated note, a new CODE LOCK and fresh keys. Holm m stays 12 and 4.
- K5 What-if: NOT APPLICABLE with the stated reason; no number computed from 14 days; if any strategy is later built from a flag, the real 1/5/10-year table after fees beside buy-and-hold is required.
- K6 Labels remain: "14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY", RISK-RULE-NON-COMPLIANT SCREEN; train once, then ONE holdout.
Funding veto:
- F1 Disclose in the results.md header: the Helius pass (66 wallets moved from unknown to measured; unknown 88 to 22), the 3,000 (public) and 60,000 (Helius) signature exclusions as hindsight, that the 95 was the Dec 3 hindsight union, and that Helius credit use (4,970 calls) is assumed at 1 credit per call and not checked on the dashboard.
- F2 G1 (100 flagged and 100 unflagged in the measured sample and in the holdout): holdout flagged is expected near 46, so print INSUFFICIENT SAMPLE (no verdict, no risk ratio as a claim) if it is under 100. Do not lower it.
- F3 Unknown stays its own row (22) plus VETO+UNKNOWN; never clean.
- F4 N: print the log value at launch (3348 or higher) plus 3, not 374.
- F5 What-if: NOT APPLICABLE as above.
- F6 The `run` mode is the first and only label read; one run; label join only while the guard passes.
Both: do not use the word "amendment" in any later log row; results rows quote the verdict wording "SCREEN GATE MET / NOT MET" or "CLASSIFICATION GATES MET / NOT MET", never PASS, CANDIDATE or paper.

## 10. Keys: must Lead Brain refile?
Yes, I recommend she refile both keys after my post-lock rows, quoting the new review prefix and the lock sha. The guard would technically accept her 16:26 rows once my rows exist (both quote the lock sha, a shared 16-hex token), but that is an accident of both quoting the lock sha, not a match on the review she relies on. Her rows rest on the pre-lock review and were filed before this verification, which found K1-K6 and F1-F6. Refiling costs one row each and removes the doubt.
