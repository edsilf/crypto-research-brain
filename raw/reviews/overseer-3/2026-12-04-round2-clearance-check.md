# Overseer 3: round-2 clearance check (Amendments 2-4, ten-year snapshot, locked code)

Written Fri 2026-12-04 ~15:00 MST (America/Denver) by Crypto Overseer 3. Local files only. No Firecrawl. No messages sent. No real-data outcome was run. I can only ACCEPT / SHRINK / REJECT; nothing here loosens a rule.
Reviewed under backtests/round2-2026-12/.

## 0. Verdict: CLEARED, for the BACKTEST RUN ONLY (train, then holdout once), with 6 conditions (section 9)
Not paper, not live, not any real money. CLEARED means the pre-registration, data and code are sound enough to run and read as a SCREEN. Every result stays "candidate, viewed window, forward confirmation required" at best. No escalation to Overseers 1/2 is needed (backtest only; no money, no go-live, no funds).
Two-key note: the master says "CLEARED by Overseer 3 and Lead Brain". My row is ONE key. The code guard cannot tell who cleared (section 6), so the Backtester must wait for Lead Brain's own CLEARED row before launching.

## 1. Hash and file check (all done this session)
| item | result |
|---|---|
| Master 2041b0eb, variants W/F/P/B, Amendment 1, Appendix A | sha match PREREG-LOG |
| AMENDMENT-2 2349cf27...95aa | match |
| AMENDMENT-3 b5739a10...9609 | match |
| AMENDMENT-4 b61b8e29...1212 | match |
| APPENDIX-B 39cfa4aa...29d7 | match |
| coin-start-dates.csv 650d56e5...05c8 | match (found at data-snapshot-10y/aux/, not the folder top level) |
| MANIFEST-10y.tsv 4fdab7a7...4fb | match |
| code-hashes.txt 8010891c...c950 / code-hashes-v4.txt 144ab5e1...a0e9 | match; 10 + 6 listed files all OK, all mode 444 |
| selftest-v4-results.json 63e5e5e0...b116 | match; 86 checks, 86 PASS (read check by check) |
| 54 parquet files | sha, row counts, last bars OK; last 1h bar 2026-12-04 06:00 UTC; END_EXCL 1796367600 |
| AUX-MANIFEST-10y (9 entries), raw/history10y/MANIFEST.sha256 | 9/9 and 62/62 OK |
| PREREG-LOG round-2 rows | 22 of 22 rows (21 Backtester rows plus my 13:14 CHANGES row) match their files |
Independent re-run: I copied code/ to /tmp and re-ran `self_test_v4.py v4` (synthetic only, 1 s): 13/13 PASS, same as the log. The folder itself was not touched; no results-*.json or LOCK file exists. I did not re-run the 30-minute full synthetic suite; I relied on the hashed results file and read every check name.

## 2. Amendment 2: my 5 fixes
| # | fix | status | evidence |
|---|---|---|---|
| 1 | holdout mask >= | MET | common_v2.py: train `close < SPLIT`, holdout `close >= SPLIT`; v4 tests V1 1h/4h/1d "none lost", disjoint and complete (|A| 61,353 h, |B| 25,623 h); slices use >= too |
| 2 | vol deciles per block | MET (code-read; no dedicated test) | controls.vol_matched_entry takes cut points from `eligible_bars(..., block)` per coin, so within the block. No self-test isolates it; it is exercised in T14 and T8 P-4h. Not a blocker |
| 3 | risk-compliant P-veto re-run | MET | pipeline.run_pveto_rc: fresh $1,000 book per UTC calendar year, full risk block, gated = executed ungated list minus vetoed; `gated_added_trades_check` must be 0 and T14 asserts it. Years are UTC, not Denver: disclose |
| 4 | zero-trade p=1; R:R tolerance; Amendment 1 supersedes master 4.8/7.4 | MET | T10 zero trades p=1; engine RR_EPS=1e-9, T6 3.0/2.0 not skipped and 2.9/2.0 skipped; supersession text in Amendment 2 D4 |
| 5 | rename; BTC/ETH/SOL secondary; survivorship tag; B3 not measured | MET with one stale file | UNDERPOWERED-BY-COUNT used in Amendment 2, Appendix B, count_signals_v4. Stale: Appendix A (13:08, locked) and count_signals.py still print UNDERPOWERED-CONFIRMED; superseded, not used for the run. BTC_ETH_SOL and ex-8 secondaries in pipeline; SURV tag is on every result record (pipeline lines 32/128/154). B3 "NOT MEASURED (parked)", reserved slot p=1 in Holm m=12 |
Note: the tag is in the result records. The human verdict lines must also carry it (condition 3).

## 3. Amendment 3 / 4 checks
- Window: 2017-01-01 07:00 UTC start; frozen end 2026-12-04 07:00 UTC (end of Denver day 12-03). The Owner's window is 2017-01-01 to 2027-01-01: the frozen end is inside it (CAP_END 2027-01-01 07:00 UTC asserted `END_EXCL <= CAP_END`). The data cannot extend past today, so ending early is consistent. The last 26 days of the Owner's window do not exist. Disclose: Block B is 29.5% of the span, not 30%.
- Split: 70% of the CAPPED span = 2024-01-01 16:36 UTC, rounded to the hour = 17:00 UTC. Mechanical. Fixed without peeking at round-2 outcomes: no round-2 outcome exists (no results file). The instant first appeared at 13:27 MST in the DCA/lookback amendments, before any ten-year lookback result (13:33-13:40). Amendment 3's Monday-aligned split (2024-01-01 00:00 UTC) was replaced at 14:16, after the lookback (DCA, B&H) outcomes existed. Those are different strategies and the move is 17 hours. ACCEPTED, but disclose the history in the run report (condition 4).
- Block B: INFORMATION-ONLY / SCREEN, fully seen. Block A is mixed: 2022-01-01 to the split seen earlier; pre-2022 "not known to be seen, not verified". Amendment 4 sec 3 says this. A Block A pass that overlaps the seen 2022-23 data is no stronger than SCREEN; best status stays master 8.3 "candidate, viewed window, forward confirmation required". Say it on every verdict line (condition 3).
- Trades not exited by the split are dropped as right-censored and counted (as in master 2).
- Code: `round2_v4.py` asserts it is imported before common_v2/engine/variants/controls/pipeline/synthetic, then sets constants (window, CAP, SPLIT, END_EXCL, snapshot path) on the modules and replaces variants.f_setups, controls.phi_placebo_rho and pipeline.slices. No locked file is edited (all 444, hashes match). Call sites resolve these by attribute or module global (variants line 107, pipeline line 59), so the replacements take effect. Self-test V1-V4 prove it.

## 4. Data
- coin-start-dates.csv: 27 coins from Coinbase Exchange public keyless candles; the driver asserts no binance/deribit URL; Kraken is a report-only cross-check. First bars agree with the parquet. SOL starts 2021-06-17; before that it is NOT MEASURED, no back-fill, no proxy. POL is POL-USD only, no MATIC splice.
- 8 removed suspension runs match suspensions-removed.csv and the manifest: BCH 1h 2 runs (79+45=124), XRP 1h 3 runs (21,413+215+91=21,719), BCH 1d 4 bars, ETH 1d 2 bars, XRP 1d 904 bars. Removal leaves NaN rows on a uniform grid; W windows, ATR and signals skip NaN, so no feature spans a gap (the F zigzag was the only one that did; see ruling 2).
- Placeholder bars kept: 1,307 hourly + 1 daily (matches the log's 1,307). Skipping fills on them would tighten; affects ~0.1% of bars. Non-blocking, disclosed.
- Venue per series: Coinbase for every tradable series. No global Binance. No OKX. Binance.US not used. OK.
- Survivorship: universe is the 2026 list of 27 coins (delisted coins absent), eligibility is point-in-time (listing start + warm-up). The tag says so. This inflates results, never deflates them. Acceptable only for a SCREEN. It is not fixable with free data without a back-fill, which the Owner banned.
- 2017 bad prints on thin coins are noted, not corrected. 2017-2019 has only 4 to 8 coins: thin for the cap-5 book and for cluster counts.

## 5. Power (Appendix B)
R = 1067.58 / 2556.42 = 0.41761; ceil(100/R) = 240. Checked. UNDERPOWERED-BY-COUNT: W-1d (69), W-1w (30), F-1d (167), F-1w (12). AT-RISK: P-1d (231-454). Not flagged: W-4h, F-4h, P-4h, P-veto. The four underpowered variants cannot reach 100 trades in Block B and cannot pass G1. They run for the record and are reported as underpowered, not as failed edges. Signals only, no outcomes. W-1w falling from 47 to 30 flags is explained (the old window held 27 coins; 2017-21 held 4 to 18).

## 6. Run guard (run_round2_v4.py)
I ran `python run_round2_v4.py train` (it does not read prices before the guard). It printed: "REFUSED: PREREG-LOG has no CLEARED row for ['master','amend2','amend3','amend4'] ... Nothing was read." No results file was created. The guard needs, for each of master, A2, A3, A4, a log row that contains CLEARED (and not NOT CLEARED) plus the first 8 hex of the sha, and a TEN-YEAR RE-SNAPSHOT row with a hash. Weaknesses (not blockers; operational conditions): (a) it is a substring test, so any row that contains the word CLEARED and a hash prefix opens it; (b) it cannot tell Overseer 3 from Lead Brain, so one key opens it, against the master's two-key rule. The holdout is single-run (lock file) and needs results-train.json first. Good.

## 7. Rulings
1. W placebo exclusion band 1.52378 to 1.71812: ACCEPT. Be clear on direction, because it is not what I would call "stricter". The band is phi*0.97/1.03 to phi*1.03/0.97: exactly the ratios whose 3% flag window overlaps phi's. A placebo that overlaps phi is not a placebo; those draws were inflating the placebo book to look like phi. Removing them makes the null a true non-phi null. Under no edge the p-value stays uniform, so the false-positive rate is unchanged. When an edge is real the p-value drops (a power gain). So it does not tighten any threshold and it does not loosen one: p <= 0.05 and Holm m=12 are unchanged. It was derived analytically from the 3% flag rule and tested on synthetic data only (100,000 draws, none in the band); no real data was used. Accepted as a validity fix.
2. F swings restart at every data gap: ACCEPT, a correctness fix only. Locked zigzag joined a pre-gap low to a post-gap high (V3b), spanning a 400-day gap once; per-segment version does 0. On gap-free data the leg lists are identical (V3). Warm-up of 40 bars per segment makes it slightly stricter. Gaps in the real data: XRP 2021-23, BCH 2018 only.
3. 2x cost gate (G3): STAYS. It may be near-unreachable at 4h; that is the finding, not a defect. Reports must say: "failed the 2x-cost gate = not robust to cost doubling". Self-test T8 shows a moderate planted edge fails it by design.
4. Controls: the code already requires all of them. stats.gates G5 = every control p <= 0.05 (primary placebo, random-entry, shuffle, plus time-shift for P) over a non-empty set; `passed` = G1..G6 all true, including Holm m=12 on the primary placebo. T8 no-edge series is not detected. So one control passing alone is never a pass. I REQUIRE this as written: no report may call a single-control pass anything but a failed G5.
5. P-veto mechanics only: ACCEPT as a labelled SCREEN, "mechanics-checked, effect untested". Evidence: veto flag matches an independent recomputation on 400 random times (T16); signal-level and RC re-run run end to end; RC asserts gated is a subset of ungated (never adds a trade); S1 parity 69,831/69,831. There is no planted-effect known-answer test of D, p or t. Therefore a P-veto result may only be reported as RESEARCH-ONLY / SCREEN and must not feed any decision about S1 until a planted known-answer test is added and logged.
6. Clerical slips: all confirmed, none changes a number. (a) "23 of 1,000" should be 22 of 1,000, p = 23/1001 = 0.022977: Appendix B erratum; Amendment 4 sec 6.2 is locked and stays wrong. (b) Amendment 3's 70% date string was wrong (epoch right): Amendment 4 sec 9 corrects it. (c) Parity result files carry "Amendment-3 (2024-01-01)" labels from locked parity_s1.py; the cut uses 17:00 UTC (Appendix B and the log say so). Also: Amendment 4 header says 14:20 but mtime and log are 14:16; Appendix A and count_signals.py still use UNDERPOWERED-CONFIRMED and the 245 threshold (superseded by Appendix B / 240). Carry all of these as errata in the run report.

## 8. What I did not check
Real-data signal behaviour beyond the parity file (by design). The 30-minute full synthetic suite (hash and check list only). Any price in the parquet files other than hash, rows and edges. The Owner's own wording of the 10-year window (the executor has not seen it either; relayed by Lead Brain).

## 9. Conditions (the run is cleared only on these)
1. Lead Brain's own CLEARED row must be in PREREG-LOG before any launch (two keys).
2. Run exactly `run_round2_v4.py train`, save results-train.json, then `holdout` once. No re-run, no edit of locked code, no parameter change after seeing train.
3. Every verdict line carries: label (SCREEN or INFORMATION-ONLY; "candidate, viewed window, forward confirmation required" at most), the survivorship tag, BTC/ETH/SOL secondary, cluster count beside t, and "Block A mixed: 2022-23 seen, pre-2022 not verified". Nothing is "confirmed". Any 2x-gate failure is worded "not robust to cost doubling".
4. The run report discloses: split history (Monday 00:00 UTC to 17:00 UTC at 14:16), frozen end before 2027-01-01 (Block B 29.5%), placeholder bars, UTC years in the RC re-run, thin 2017-19 universe, the errata in 7.6, and that the four underpowered variants are reported as UNDERPOWERED-BY-COUNT, not as failures.
5. P-veto is reported as RESEARCH-ONLY / SCREEN, mechanics-checked only.
6. Overseers 1/2 are told only if someone proposes paper, live, real money, or fund movement. Nothing here does.
