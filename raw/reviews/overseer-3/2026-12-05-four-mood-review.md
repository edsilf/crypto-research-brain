# Overseer 3: four-mood clearance review

Written Sat 2026-12-05 ~11:05 MST (America/Denver) by Crypto Overseer 3. Local files only. No Firecrawl. No messages sent. No real-data outcome was run. I formed this verdict from the locked files and code before reading any other overseer's view. I can only block or shrink; nothing here loosens a rule.

## Verdict: CHANGES (numbered below). Not approved to run.
Backtest only in every case: no paper, no live, no real money. The idea, the family, the costs and the guard are sound. Two things that change which trades are taken break team limits (the 3% daily stop and the missing 0.5% risk sizing), and one entry type (RANGING) has no R:R check. Those need code, so this is CHANGES, not CLEARED-WITH-CONDITIONS. After the changes are amended and re-locked I will diff-check them and file a new row. This row gives no key.

## 1. Lock check (all pass)
| item | sha256 (prefix) | mode | PREREG-LOG row |
|---|---|---|---|
| PREREG.md | c1f7654e...692a | 444 | row 191, 2026-12-04 21:41, match |
| AMENDMENT-1 (zero-ATR guard, SOURCES cite) | f4d7fc48...9d38 | 444 | row 209, 22:10, match |
| AMENDMENT-2 (source line) | f2a1c9fe...506a | 444 | row 210, 22:11, match |
| AMENDMENT-3 (BUS_TT rows) | 0190a77c...7172 | 444 | row 216, 22:30, match |
| CODE LOCK v2 (prereg/CODE-HASHES.sha256) | 358cde3b...53a7 | 444 | row 222, 22:57, match; it is the LAST four-mood CODE LOCK. v1 a74c5e82 (row 207) is superseded |
| all 15 files listed in CODE-HASHES | sha256sum -c: 15/15 OK | all 444 | n/a |
| selftest-results.json | 2a9cd75e...2a52 | 444 | named in row 222; 31/31 PASS, code_hashes_sha inside = 358cde3b |
| guard-test-results.json | 718c8c91...03d3 | 444 | named in row 222; 14/14 |
| APPENDIX-A | a12045bf...97e3 | 444 | row 208, match (counts only) |
| data-snapshot/MANIFEST.tsv | 914c5ad0...25ff | 444 | named in row 191; equals the guard's frozen MANIFEST_SHA |
| BINANCEUS-FEES.md | f4f003b1...ff551 | 444 | row 221 (22:48) supersedes the f996d59c sha that Amendment 3 cites. Only a machine line was added (BUS_BASE_TAKER_PCT: 0.02%); the value used is the same. The code hard-codes 0.0004, so the file is not a run-time input |

- Order is right: Amendment 3 (row 216, 22:30) then CODE LOCK v2 (row 222, 22:57). No four-mood CLEARED or CHANGES row exists after it yet except this one.
- Data: all 54 snapshot parquets (1h and 1d, 27 coins) compared value by value (ts, o, h, l, c, v, placeholder) against round2-2026-12/data-snapshot-10y: 54/54 identical. No results file exists (no results-train.json, no LOCK).
- The Owner's approval of the Binance.US cost row: decisions.md line 87, "2026-12-04 22:26 MST: The Owner approves Binance.US fees as a cost row". It says a Binance.US cost row, Kraken stays primary. Amendment 3 matches it (sensitivity only, no Binance price data). I did not re-fetch the Binance.US fee page myself; it is a sensitivity row and the Backtester logged the page check at 22:25:55.
- Clerical, not blocking: every locked file has an mtime of 23:14-23:16 on Dec 4, after its logged lock time (PREREG.md was locked at 21:41). The same is true of my own review files, so this looks like a box-wide copy or restore. Hashes govern, and they match. Also Amendments 1 and 2 cite SOURCES.md lines 148-154; the entry is now lines 185-191 (file grew).

## 2. Sources
Real and dated enough for a backtest. SOURCES.md section 6 (lines 185-191, plus 264-271): "a publicly posted 'quant prompt' from an X article the Owner read (screenshot shared Dec 4, 2026); author and link not found. The Owner rates it a good idea worth testing." Dated, but no author or link. That is a weak source; I disclose it and do not block a backtest on it. It also means nothing here can support a paper or live decision on the source's say-so. The source's own 3% daily kill number is not a team limit (see change 1).

## 3. Lookahead and overfitting
- No lookahead found. fm_regime.py uses only rolling windows ending at bar i; ATR percentile uses the 2,159 prior bars; hysteresis is causal; the signal is on bar i's close and the fill is at bar i+1's open; stop and target scans start at the fill bar, stop first on a tie, gap-through fills at the open. The self-test perturbs every bar after k (k = 12000, 20000, 27000) and finds features, labels, regimes, intents and trades unchanged. The S1 and S2 copies reproduce lookback trades exactly with the filter off (800 and 230 trades).
- Thresholds: there is no tuning step (everything frozen from the prompt). The plateau test (G7) is real: it re-runs the whole pipeline (re-classifying regimes, re-running the engine and kill switch) at 0.8x and 1.2x of each parameter, 44 perturbed configs for FM-FULL, and needs every perturbed config to have mean net > 0 and the median t at least half the base t. Walk-forward and PBO use the same re-run configs. Machinery check passed on synthetic data (planted edge: t 12.1, p 0.001 on both controls; null arm: 0 false passes in 60 cells).
- Soft point: up to 45 configs per variant are evaluated, but the DSR gate uses n_trials 25. The cumulative 227 DSR is computed but not gated (change 8).

## 4. Fees and slippage
Primary row KRK_PF = max(2 x 0.80% + measured Kraken RT, 0.70%): BTC 1.657%, ETH 1.626%, SOL 1.630% RT; gates use it plus the 2x with one-bar-delay row. Maker, HL and BUS_TT rows are sensitivity only and never rescue a fail. Costs are a flat per-side charge; the stop fills at the stop price (or the open on a gap). Spread is one 2026-12-03 snapshot used as a proxy for ten years (disclosed). Note for the report: 1.6% RT is several times the initial risk of a 1-hour-ATR stop, so net R:R will be far below the gross R:R; report cost in R (change 4).

## 5. Answers to the six questions
1. Does every entry have a hard stop? FM entries: yes. CALM E - 2 ATR, NERVOUS E - 3 ATR, RANGING LL - 0.5 ATR (fm_engine.run_book, stop set at fill, `stop_wrong_side` and `fill_outside_bracket` skips, scanned every bar). S1+RF and S2+RF: yes (S1 bracket, S2 2 ATR stop, from lookback.py). RF-HOLD: NO. It is exposure on/off by regime, with no stop, no kill switch and no daily stop (run_rfhold). Four family members. See change 5.
2. RANGING R:R at entry? NOT enforced. The engine skips only if the fill is at or beyond the target or at or below the stop. Gross R:R at the signal close, with the band W ATRs wide, close d ATRs above the low (d <= 0.15 W), stop 0.5 ATR below the low, target the midpoint: R:R = (0.5 W - d) / (d + 0.5). At the top of the zone this is below 1.5 whenever W < 6 ATR (W = 5 gives 1.40, W = 4 gives 1.27, W = 3 gives 1.11) and the real fill is the next open, which can be worse. The band cap is 10 ATR and there is no floor, so entries below 1.5 will be taken. CHANGE 3.
3. Daily stop: K_DAILY = 0.03 in fm_params.py, tested at 3% in the self-test. Team limit is 2%. CHANGE 1. (S1+RF and S2+RF books already use their own 2% stop.)
4. Family complete, no hidden forks? Yes. PR.family() builds 6 variants x 4 units + S2+RF = 25 and asserts len == 25; Holm m = 25; DSR n_trials 25; cumulative 227 = 76 + 126 + 25 (adds up). Sensitivity rows, the regime-stratified control (info only), the full-window slices, the unfiltered S1/S2 references and B&H sit outside m and outside any gate. The plateau configs are not separate verdicts. Only the soft DSR point in section 3. The 12 underpowered members enter Holm with p = 1 (conservative). Underpowered by count: 12 of 25; at risk: 4; OK: 9.
5. Guard two-key? Yes. I re-ran code/guard_test.py on a scratch copy (<workspace>/o3-work/fm-guard-rerun, not the locked folder): 14/14 pass, including one combined row refused, Overseer-only and lead-brain-only refused, rows before the lock refused, wrong prefix refused, NOT CLEARED refused, tampered code/data hashes refused, holdout before train refused. The real driver (no price data read) refuses with only the missing-keys reason, so the integrity checks (PREREG sha, code hashes, data manifest, SOURCES entry, SOURCES amendment row) all pass. Weak points to fix in the re-lock (change 10): the word UNCLEARED is not excluded; a clearance row only has to come after the CODE LOCK, not after a later Amendment row; the review prefix can match anywhere in the row; the self-test sha is not re-checked at run time.
6. Disclosures present? Yes, in the PREREG and in the code's LABELS dict (survivorship, mixed Block A, Block B information-only, the 14:16 split move, SOL before 2021-06-17 not measured, interim until 2027-01-01, Kraken-cost proxy). The code writes them once at the top of results JSON; the PREREG promises them on every verdict line (change 9).

## 6. Risk limits table
| limit | status |
|---|---|
| 0.5% risk per trade | NOT MET for FM: 1 unit = 100% of equity (1/3 per coin in the basket), so risk = stop distance, uncapped. S1+RF and S2+RF books use 0.5%. RF-HOLD none. CHANGE 2 |
| 1x max exposure | met (notional capped at cash; basket 3 x 1/3; NERVOUS half) |
| R:R >= 1.5 gross | RANGING not enforced (change 3); CALM and NERVOUS have a trailing exit and no target, so it cannot be tested at entry (change 4); S1 enforced by its book |
| 2% daily stop | NOT MET in FM (3%). CHANGE 1. RF-HOLD has none |
| max 5 open | met (FM cap is 3, S1 book 5). Cross-variant caps are not modelled, since each variant is its own book; disclose |
| stop with every buy | met except RF-HOLD (change 5) |
| holdout bar | H3 uses t > 2; team bar is t > 3. CHANGE 7 (same as my lowfee ruling) |
| 100+ trades, t > 3, Holm | met in design (G1, G3, G4). 12 of 25 members underpowered, disclosed |

## 7. Required changes (all must be in a dated Amendment 4 plus a new CODE LOCK v3 before I clear)
1. Daily-loss stop 2% is binding. Set K_DAILY = 0.02. The 3% value may be run only as a separate, labelled sensitivity pass ("kill switch 3%: not the team limit"), never a gate and never in Holm. Re-do the K2 self-test at 2% (no trigger at 0.985 of day-start equity, trigger at 0.98, DST days kept).
2. 0.5% risk sizing is binding in every FM book: notional = min(unit x size x equity, 0.005 x equity / stop_fraction, cash), where stop_fraction = (E - initial stop) / E. This only lowers size, never raises it; 1x stays. NERVOUS half size stays as a further cap. Report per FM variant the entry-risk distribution (median, max, share of entries cut by the cap) and the share of entries sized below 1 unit. Add a self-test for it.
3. RANGING R:R: at the actual fill E, skip the entry unless (target - E) / (E - stop) >= 1.5 - 1e-9 (round-2 tolerance), with a counted skip reason "rr_below_1_5". File Appendix A v2 (counts only, no outcomes) re-counting the RANGE legs of FM-RANGE and FM-FULL with this rule; the power flags can only get worse, and any member that falls under the 240 threshold enters Holm with p = 1.
4. CALM and NERVOUS (and S2+RF, which has a stop but no target): label "R:R NOT ENFORCED AT ENTRY (trailing exit, no target); no path to paper without a new prereg that adds an entry-time R:R rule". Report, per sub-strategy, gross R-multiples against the initial risk (mean win in R, mean loss in R, payoff ratio, share of exits by stop, trail, target, time) and the KRK_PF cost in R (RT cost divided by initial stop fraction, median).
5. RF-HOLD (all 4 units): label "NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% sizing)". It can never be a tradable or paper candidate on this prereg. Report its worst segment, 1st percentile segment and max drawdown.
6. S1+RF is long and short as registered, and the short side has no borrow or funding cost and cannot be done on US spot. Report long-only and short-only n, mean net and total net for S1+RF. A label better than "SCREEN (shorts unmeasured)" needs the long side alone to have mean net > 0 and total net > 0 on KRK_PF in the same block.
7. Holdout bar t_gate > 3 (not 2) for H3, in the code (aggregate G3 for mode holdout) and in the label rule.
8. DSR: the label "SCREEN PASS" needs DSR >= 0.95 at n = 25 AND at the team's cumulative trial count on the run day (never below 227; for example 244 if pulse-set or phi report first, per the Backtester's own note). Report effective trials (up to 45 configs per variant).
9. Results report: write results .md files (the PREREG promises them) that put the survivorship tag, the mixed Block A note, the Block B information-only note, the split-move note, the SOL note and "interim until 2027-01-01" on every verdict line, and use the PREREG wording "SCREEN PASS (viewed window, Coinbase prices / Kraken-cost proxy)" or "FAIL" or "INSUFFICIENT SAMPLE". Never "confirmed". Report the number of days with a daily loss of 2% or more, per variant.
10. Guard: port the lowfee guardlib hardening. UNCLEARED and NOT CLEARED do not count; a clearance row must come after the latest of the last CODE LOCK row and any later four-mood AMENDMENT row; the review prefix must be in the description or note of the row of the same key; re-check selftest-results.json sha against the CODE LOCK row. Add tests for each. Keep the two-distinct-rows rule.
11. Lock hygiene: Amendment 4 (hashed, 444, logged) describing 1-10; selftest re-run on synthetic data (with new checks for 1-3, 6-8, 10); new CODE LOCK v3 row after it; Appendix A v2 logged; keep v1 and v2 as history; both CLEARED rows must come after CODE LOCK v3 and carry the new review's sha. Do not edit locked files. Also fix the cite of SOURCES.md line numbers (185-191) in Amendment 4 and note that the fee-file sha moved to f4f003b1 (row 221).

## 8. Conditions that stay (from the PREREG, restated; none are loosened)
Backtest only; Kraken KRK_PF primary; HL, maker and BUS_TT rows sensitivity only; Block B information-only; run train first, holdout once; no edit of locked files; nothing is "confirmed". Any pass still needs 30 days of paper on a risk-compliant book and the Owner's own approval before small size. The Owner buys manually on a spot venue (per owner).

## 9. What I did not do
No real-data run, no Firecrawl, no message sent. The guard-test re-run was synthetic, on a scratch copy at <workspace>/o3-work/fm-guard-rerun. The PREREG-LOG row for this review is a CHANGES row; it carries no key.
