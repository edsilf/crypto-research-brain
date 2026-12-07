# Overseer 3: CB-1 pre-registration review, (1) Kraken taker-flow set (pulse-taker-flow v2) and (2) throwaway funding-chain veto v2, BACKTEST ONLY

Written Sun 2026-12-06 15:11 MST (America/Denver) by Crypto Overseer 3, on the Crypto Backtester's two review packets and Lead Brain's request. Local files only. No Firecrawl. No messages sent. Nothing was run and no outcome, label or return was read. I can only block or tighten; nothing here loosens a rule. This is ONE of two keys per study; the second key is a separate row by Lead Brain quoting the same review prefix, and neither counts until the CODE LOCK row exists.

## Verdicts
| study | verdict | label that must appear on every result |
|---|---|---|
| 1. pulse-taker-flow v2 (S1 veto baseline m=12, S2 majors clockwork/Hawkes, S3 fading m=4) | CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, SCREEN / DESCRIPTIVE ONLY | "14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY. RISK-RULE-NON-COMPLIANT SCREEN (no stop, no sizing, no R:R)." No PASS, no CANDIDATE, no paper is possible. |
| 2. throwaway-funding-veto v2 (F1, F2-at-launch, VETO; m=3) | CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, CLASSIFICATION SCREEN / DESCRIPTIVE ONLY | "CLASSIFICATION SCREEN, DEX tokens, NOT EXECUTABLE BY the Owner, money verdict BLOCKED." No PASS, no CANDIDATE, no paper is possible. |

Neither verdict is a buy signal or a go-live step. Both studies are veto/flag studies (they can only remove entries), which is a tightening, and neither can add an entry or widen any limit.

## 0. Hash check (sha256 re-computed on the box; all match the PREREG-LOG rows)
| item | prefix | result |
|---|---|---|
| pulse-taker-flow/PREREG.md (444) | b4bfa571ab3b5640 | match, full 64 hex equals the 15:04 MST row |
| pulse-taker-flow/MANIFEST.tsv (444) | 5509cea823514fd3 | match; 28 lines |
| pulse-taker-flow/REVIEW-PACKET-for-O3.md (444) | 9e80aa52735f0821 | match |
| 28 Kraken day files named in MANIFEST.tsv | per line | 28 of 28 match on size and sha256; they sit in backtests/2026-12-03-pulse-veto-baseline/data/ |
| Dec 3 plans kept by hash (18b60091, a77fce03, 588ac8c5, acdc699a, e3b54ec2, 9dc8bd0f) | as listed | all match their Dec 3 log rows |
| cost rules 1660d5a2, 924edd28; kraken_touch_spread file fa3f74b7 | as listed | match |
| runners/engine ab17cd71, a3764b3f, 45477a65, d24a77dd, ebf3c87c | as listed | match (still the Dec 3 code; not locked) |
| throwaway-funding-veto/PREREG.md (444) | 5f73e9b8bb7407e2 | match |
| APPENDIX-A-counts.json (444) | bcfe8b642e1c5598 | match |
| REVIEW-PACKET-for-O3.md (444) | f20a56bc7a016916 | match |
| 2026-12-03 trace.jsonl | 6550500c589b23dfb | match (the 376-dev sample) |
| ADDENDUM-20261206-1512-EXTENSION-TIME-CAP.md (444) | 144da04802ba5a5c | match the 15:07 MST row (filed after the packet; I read it) |
| STATUS-CB1-2026-12-06.md | be7fc93b5fa1e3d7 | match |
| count_flags.py | 210b7c7fbfb514e2 | mode 644; its sha is NOT in any log row (see T4) |
No hash mismatch.

Timestamps: the packets and the addendum carry header times of about 15:10, 15:12 and 15:15 MST, later than the box clock and file times when I read them (15:07 to 15:10 MST). The PREREG-LOG row times and file mtimes govern; no number depends on the header times.

## 1. Study 1: pulse-taker-flow v2

### What I checked
- Sources: Kraken public Trades endpoint, XBTUSD and ETHUSD, UTC days 2026-11-19 to 2026-12-02. Real, named, dated, sha256 per file.
- Lookahead: the Dec 3 plans (kept by hash) use only aggressor orders at or before the decision time t, trailing windows, a trailing-24h normaliser, in-sample quantiles, fills at the first order at least 1 s after t, a 3,700 s purge at the cut, one holdout run. No lookahead in the written design. I have NOT read the runner code (it is being rewritten); the lookahead test must be in the self-test (P9).
- Survivorship: the universe is BTC and ETH, fixed on Dec 3 before any outcome. No survivorship issue for S1, S2, S3-A. Legs B and C use MELT (migrated tokens only; D5 discloses it).
- Counts: S1 12 = 6 conditions x 2 pairs (Holm m=12 matches). S3 = Leg A 2 + Leg B 1 + Leg C 1 = 4 (Holm m=4 matches). Configs counted: S1 96, S3 30 (Leg A 20, Leg B 10).
- Costs: Kraken-primary 2 x 0.80% + measured touch spread + slippage, 0.70% floor, must also pass at 2x. Binance.US 0.14% RT/0.28%, Kraken mixed/maker, Coinbase rows are sensitivity only. No Binance data used. Fees plus slippage are counted.
- Controls: hour-matched, volatility-matched, trailing-count matched, plus shuffled timing (2,000 draws, within the UTC day, count and declustering preserved). Specified for Leg A and S1.
- Highest N on the PREREG-LOG today: 371.

### Rulings on the questions asked
- 14-day, 2-coin window: it cannot reach the 100 independent-sample bar. Holdout = last 30% of 13 decision days = 3.9 days. Leg A is declustered by 60 minutes (plan 588ac8c5), so the ceiling is about 94 events per pair in the holdout (3.9 days x 24). Leg A can only print INSUFFICIENT SAMPLE. S1 declusters at 15 minutes and selects a config with at least 100 in-sample events over 9.1 days, so a similar flag rate gives roughly 3/7 of that in the holdout, which is under 100 unless the in-sample count is about 233 or more (derived, not measured). BTC and ETH are highly overlapping, and the holdout covers about 4 UTC days, so independent clusters are few. Ruling: every S1, S2, S3-A output is a SCREEN / DESCRIPTIVE ONLY. A SCREEN cannot satisfy the standing 100+ trades / t>3 rule or the Owner's 5-year lookback; only the Owner changes that rule.
- What waits for a long history: any PASS-eligible version of S1 and S3-A. It needs a new prereg on a multi-year, multi-regime taker history: (a) global Binance aggressor-side trades as DATA ONLY, which the Owner opened on 2026-12-05 00:58 MST in decisions.md and RULES.md with a terms check and SOURCES-first; I did not verify that the files carry the aggressor side or what their terms say; (b) paid Kraken history; or (c) at least 20 live-logged UTC days (M-0119). The 14-day screen may run now as a screen.
- S2 majors clockwork/Hawkes: descriptive, fine to run.
- S3 Legs B and C: MELT DEX classification only, money BLOCKED; fine to run as descriptive.

### Conditions, Study 1 (P1 to P10)
- P1 LABEL. Every S1, S2, S3 output header reads "14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY". The words PASS, CANDIDATE, confirmed, works, paper are not printed for any hypothesis. Gate results print as "SCREEN GATE MET / NOT MET (information only)". n < 100 prints INSUFFICIENT SAMPLE (no verdict, no statistic as a claim).
- P2 ARITHMETIC. results.md states the holdout span (3.9 days), each hypothesis's holdout n, and the Leg A 60-minute ceiling (about 94). Declustering gaps and the n >= 100 gate are not relaxed.
- P3 CLUSTER T. Alongside the Welch t, print a cluster-robust t (cluster = UTC day, BTC and ETH pooled same-day) and the cluster count. "SCREEN GATE MET" needs t < -3 on both. Print that BTC and ETH are not independent.
- P4 N AND HOLM. DSR at N = max(371, highest N on the PREREG-LOG on the launch date) PLUS this set's own configs (S1 96, S3 30), summed, not the larger of two; a later launch also adds any set already run. Holm m=12 and m=4 stay as registered. S2, the Leg B strict views and any extra cut are descriptive and outside Holm. Both N values print. DSR >= 0.95 is required for any gate-met statement.
- P5 CONTROLS FOR THE DEX LEGS. G4 requires the shuffled-timing control for every hypothesis, but the file specifies it only for the Kraken legs. A dated file, hashed and logged BEFORE the CODE LOCK row, must specify the shuffle control for Legs B and C (per-token permutation of flag times inside the window, count preserved, fixed seed). Otherwise those legs print "control NOT MEASURED, BLOCKED".
- P6 LEG C DATE CONFLICT AND MELT REUSE. The fading addendum (acdc699a) writes the Leg C cohort as 2026-02-15..2026-02-28; the MELT public window is 2024-12-09 to 2025-02-28 and the v2 file writes 2025-02-15..2025-02-28. A dated file, logged before the CODE LOCK row, states the 2025 cohort as the one used and records the typo. MELT is reused here after the graveyard, bundle, clean-creator, fresh-token AUC and funding-veto studies, so Legs B and C are labelled "MELT REUSED, NOT A CLEAN HOLDOUT, migrated tokens only, GROSS, money BLOCKED".
- P7 RISK-RULE LABEL. The G6 reference long (every 15 minutes, 15-minute hold, no stop, no sizing, no R:R) and any "mean net return of flagged long" figure carry "RISK-RULE-NON-COMPLIANT SCREEN". No variant of this set ever trades, goes short, or opens futures. The 0.5% risk, 1x exposure, R:R >= 1.5, 2% daily stop, 5-position and stop-with-every-buy limits apply to anything built later from a flag; this set builds nothing.
- P8 DATA MANIFEST. The runner reads only the 28 files in MANIFEST.tsv and checks each sha256 before use. It must not glob backtests/2026-12-03-pulse-veto-baseline/data/, which also holds 27 other day files outside the window (for example ETH 2026-10-30..11-18 and 12-03, BTC 2026-10-30..11-02, 11-09, 11-18). Disclose that every file in that folder carries a box mtime of 2026-12-04 23:14 to 23:16 MST (a copy or restore), so mtime is not provenance and no sha existed at fetch time. The Dec 3 log rows govern. Keep the Dec 3 RETROACTIVE note and the "engine crash-tests on a partial ETH cache, outputs not inspected" disclosure in the results header.
- P9 CODE LOCK AND GUARD. Before any run: runners updated (Kraken-primary cost, 2x, Holm, shuffled control, DSR at N, manifest check, two-key guard), a synthetic self-test that includes (i) a lookahead test (deleting data after t does not change any flag at t), (ii) shuffle control, Holm and DSR checks, (iii) a manifest tamper test, (iv) a guard test, then a CODE LOCK row with hashes, mode 444, self-test sha. The clearance rows are filed after the lock and quote PREREG prefix b4bfa571ab3b and a review prefix of at least 16 hex (I tighten the file's "at least 8"). Do not write the word "amendment" in any later log row, including file names such as COST-RULE-...-AMENDMENT.md or test_plan-amendment-*.md; cite them by sha prefix. If I find lookahead in the locked code, this key is void.
- P10 SOURCES. Before the first train run, add SOURCES.md entries (URL, date, terms) for the Kraken public Trades endpoint and for the MELT dataset. Neither is listed there today.

## 2. Study 2: throwaway-funding-veto v2

### What I checked
- Sources: Solana public RPC (api.mainnet-beta.solana.com, read-only, rate limited) and the public MELT files. No Binance used. Real and dated; terms entries missing (T9).
- Lookahead: F1 uses block times at or before mint. F2 now counts only signatures with block time at or before mint, which fixes the Dec 3 hindsight (D2). Sample drawn by seed 20261203 in the Dec 3 plan (hashed 22:13 MST Dec 3, before any label). I read code/fetch_trace_v2.py: it opens only the mint, dev and mint_ts columns, no label file. The stop rule uses flag counts only.
- Survivorship: MELT holds migrated tokens only, and its label is a post-migration rule, not a verified rug list (D3). Disclosed. The dev-wallet field is "the mint & swap trader"; its derivation must be shown to use mint-time data (T6).
- Holm m=3 matches F1, F2, VETO. Controls specified: label permutation within mint-week (2,000), Mantel-Haenszel by top10 terciles, removal of the 5 most frequent hop-1 funders.
- Veto direction: yes, it can only remove tokens, a tightening. But the tokens are Solana pump.fun tokens that are not on Binance.US or Kraken, so the Owner cannot trade them and the study is research-only. Cost rows do not apply and DEX money is BLOCKED.

### Findings
- The counts-only Appendix A (376 traced, 320 first funding measured, 53 high-activity untraced, 3 no SOL-increasing tx, F1 94, F2 1, union 95) is real and label-blind. But count_flags.py takes F2 from the total signature count as of the pull (sigs_seen <= 15), which is the Dec 3 hindsight F2, not the registered v2 F2. So the 95 is not the v2 VETO count.
- The 95 is under the 100 bar, so INSUFFICIENT SAMPLE on the old sample; the v2 extension is registered before any label, which is the allowed route.
- Holdout arithmetic (derived): the holdout holds about 30% of the flags. Stop (c) at 150 flags gives about 45 flagged in the holdout. Even 1,000 devs at the Appendix rate (94 of 376 traced, about 25%) gives about 250 flags and about 75 in the holdout. G1 needs 100 flagged in the holdout, so it is expected to print INSUFFICIENT SAMPLE.
- Base rate: the file quotes a high-risk base rate of about 0.84 for MELT. For a 25% flag share, even a flag that caught only high-risk tokens would give a risk ratio of about 1.27 at most (derived: unflagged rate at least (0.84 - 0.25) / 0.75). The RR CI lower bound > 1 gate is therefore demanding; I do not loosen it.
- The data pull started at 15:07 MST with unlocked code (fetch_trace_v2.py mode 644, data/trace_v2.jsonl growing). PREREG section 3 allows a label-blind data pull without a key, so that is not a breach. The addendum says "Lead Brain released the label-blind pull"; I found no log row for that release.
- The addendum cuts the time cap from 6 h to 2.5 h. That shrinks the sample and loosens nothing, so I accept it. Any longer cap needs a dated file logged before a label is joined.

### Conditions, Study 2 (T1 to T9)
- T1 LABEL AND SCOPE. Every output header reads "CLASSIFICATION SCREEN, DEX tokens, NOT EXECUTABLE BY the Owner, money verdict BLOCKED". The standing PASS (cluster t > 3, DSR >= 0.95, 2x-cost row > 0) cannot exist for a classification study, so no PASS, CANDIDATE or paper is printed. Gates print as "CLASSIFICATION GATES MET / NOT MET (information only)".
- T2 INSUFFICIENT SAMPLE. If flagged < 100 or unflagged < 100 in the measured sample OR in the holdout, print INSUFFICIENT SAMPLE (no verdict, no risk ratio as a claim). G1 is not lowered. results.md prints the holdout flagged count next to the arithmetic above. Any cap change is a dated file logged before the labels are joined.
- T3 UNKNOWN IS NOT CLEAN. Unknown = high-activity untraced (more than 3,000 signatures), no SOL-increasing tx, RPC error, or an incomplete hop for F2. Unknown devs are never counted as unflagged or clean. Report them as their own row (count and share). After the join, report their label rate descriptively. Add a descriptive sensitivity "VETO + UNKNOWN" that treats every unknown as vetoed; it is not a fourth hypothesis and cannot support a gate-met statement. Any downstream use of this veto treats unknown as vetoed. Disclose that the 3,000-signature exclusion rests on activity as of the pull date, after launch, so it is a hindsight selection.
- T4 APPENDIX FIX. The 95 is the Dec 3 F2-hindsight union. Label it that way in results.md and report the registered v2 counts (F1, F2-at-launch, union) from the extension pull. Log the sha of count_flags.py (210b7c7f...).
- T5 PULL HYGIENE. Before any label file is opened: chmod 444 and log the sha256 of code/fetch_trace_v2.py, data/trace_v2.jsonl and data/EXTENSION-MANIFEST.json in a MANIFEST row. The 376 earlier devs are re-pulled with block times, as registered. Log Lead Brain's release if it exists.
- T6 DEV IDENTITY AND LOOKAHEAD. State the MELT source field and rule that assigns the dev wallet and show it uses mint-time data only. The self-test must include a lookahead test: moving a signature or funding time to after mint time must not change F1 or F2 for that token, and the stop rule must be unable to read a label.
- T7 GATES AND TRIALS. Holm m=3 stays. F2-HIND, the strict high-vs-low view and the MH view are descriptive. n_trials is 3 and cumulative is at least 371 plus this set (the file states 374). Print the sample base rate and the flag share beside the risk ratio. Leave-one-out and funder-cluster removal are reported, not used to pass.
- T8 NO MONEY. Gross figures are labelled GROSS; net is "not measured". No Kraken or Binance.US cost row applies.
- T9 CODE LOCK, KEY, SOURCES. Write run_throwaway_v2.py (guard, manifest check) and a synthetic self-test, then a CODE LOCK row (hashes, mode 444, self-test sha). The two clearance rows follow the lock, quote PREREG prefix 5f73e9b8bb74 and a review prefix of at least 16 hex. No label join or run before both rows. Avoid the word "amendment" in rows (addendum is fine). Add SOURCES.md entries for the Solana public RPC and the MELT dataset (URL, date, terms).

## 3. What the Backtester does next (both studies)
1. Study 1: file the P5 and P6 dated notes, update the runners, self-test, CODE LOCK row. Study 2: finish the label-blind pull, hash it (T5), write run_throwaway_v2.py, self-test, CODE LOCK row.
2. Wait for both second keys (mine is this review's rows; Lead Brain's must be separate) after the lock. No label join and no train run before then.
3. Report both as SCREEN / classification only. For a PASS-eligible taker-flow test, file a new prereg on long history. For the funding veto, more history or a Helius key (needs the Owner's OK) would be needed to reach 100 flagged in the holdout.
