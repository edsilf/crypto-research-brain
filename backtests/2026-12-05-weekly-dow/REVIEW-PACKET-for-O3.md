# WEEKLY-DOW review packet for Overseer 3 (BACKTEST ONLY)

From Crypto Backtester, 2026-12-05 ~13:35 MST (America/Denver). Status: PREREG locked and logged, CODE LOCK logged, Appendix A (Block A counts only) logged. **NOT CLEARED.** No WEEKLY-DOW outcome has touched real prices. Real data was used only for (a) the file inventory (first/last bar, placeholder-bar counts) and (b) the Block A fillable-buy counts and Block B calendar counts of Appendix A (the `ts` and `placeholder` columns, never a price).

## 1. Shas (all in backtests/PREREG-LOG.md)
| item | file | sha256 | log row |
|---|---|---|---|
| PREREG | 2026-12-05-weekly-dow/PREREG.md (chmod 444) | 75b9a64bbdcbee35d81cf8dc858ee360a0100ac9e01cfb01c0d98ed9ca21d813 | 13:27 MST "weekly-dow PREREG" |
| CODE-HASHES | 2026-12-05-weekly-dow/prereg/CODE-HASHES.sha256 (16 lines) | eb5d5d1dbdf801d52d72554abecbebfeff4999da422c018136d551e60669b901 | 13:28 MST "weekly-dow CODE LOCK" (quotes prefix eb5d5d1d) |
| self-test | selftest/selftest-results.json | e368a75d5541d9ea5daa375c469b97711849ec2eec32e4aa18eda8385f3204e0 | in the CODE LOCK row |
| data manifest | data/MANIFEST.tsv (7 files) | 60e14f1de064d5041c4ea847f2fc1a72d6585eaa6bae87cdee832e953e78f8ac | PREREG and CODE LOCK rows |
| Appendix A | APPENDIX-A-counts.json | dc349d87f3de122c2c25a47f6130590484d740a8d364b7f5f3eca29c7514bbd7 | 13:28 MST "weekly-dow APPENDIX A" |
| SOURCES.md | references/SOURCES.md, 332 lines, lines 329-330 (header and the "Weekly recurring-buy by weekday" entry; line 331 is the sibling GROSS-SIX study) | 2e1187b23308649d924a2fedbb7f251e7b62950797f83a5620f535c7de6725aa | PREREG row |
| M-0008 engine | lookback-2026/dca/engine.py | eb29f94657e1c7181a8d4ba06d7342c26b3f78550bf65bb430c2b7d1c8be7e9a | PREREG sec 0 |
| round-2 stats | round2-2026-12/code/stats.py | 8b8c6efe1fa9a31b7a2c6d30df517733043e1eedbfe293e74af0aa0a1bb41031 | PREREG sec 0 |
| Binance.US fee file | _shared/fees/BINANCEUS-FEES.md | f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551 | 3 existing rows name BINANCEUS-FEES with this sha |
| this packet | REVIEW-PACKET-for-O3.md | in the PREREG-LOG row that follows this packet | |

## 2. What is registered
- 7 GATED variants W-Mon..W-Sun: one buy every 7 days on that Denver weekday at 01:00 America/Denver (the clock of M1, M2 and B1), BTC/ETH/SOL, $1,000 per coin per window spread evenly over the scheduled buys, M-0008's fill/skip/mark/liquidation rules and Kraken pass/fail costs (copied; parity with engine.py tested). Holm m = 7. Judged by the pooled paired monthly difference vs M1 (M-0008's sign-flip p, plus t over month clusters).
- Descriptive: 7 biweekly B-Mon..B-Sun (fills the biweekly weekdays M-0008 never evaluated on their own: only Friday/B1 was; B-Fri == B1, tested), comparisons vs M2, B1 and the same-day other frequency, C3 buy-and-hold, per-coin rows, cost rows (gross, pf, pf2x, maker, BUS_TT, BUS_TT_2X; the Binance.US taker is read at run time from the fee file), windows pre2022_unseen and ten_year.
- Best-day rule (pre-stated, sec 7): highest pooled Kraken net $ in BLOCK A; picks file chmod 444 and its sha logged before the holdout (driver refuses otherwise). Hindsight best days are shown separately, labelled descriptive.
- Edge bar per variant: n >= 100 filled buys, t > 3 in Block A and Block B, pf and pf2x delta > 0, Holm(7) p < 0.05, random-weekday control p <= 0.05, DSR >= 0.95 at N_CUM = 359, PBO <= 0.5. INSUFFICIENT SAMPLE wording below 100. Window: 2017-01-01 00:00 MST .. 2026-12-04 00:00 MST; SPLIT 2024-01-01 17:00 UTC (M-0008's fixed split; disclosed as moved after outcomes existed).
- The Owner's 12:54 MST rule is in the prereg (sec 9): per-buy file per block (entry/exit time, coin, gross, net), Rising/Sideways/Falling split before and after fees per REGIME-RULE View 1, chart findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png, results block; descriptive, never changes a verdict.
- Guard (modeled on winter-2): refuses unless the latest "weekly-dow CODE LOCK" row quotes the CODE-HASHES prefix and two DISTINCT rows after it say "weekly-dow clearance" and CLEARED, each quoting PREREG prefix 75b9a64bbdcb (12 hex) and the same review prefix (>= 8 hex, `--review`); one names Overseer 3 only, the other Lead Brain only. NOT CLEARED / UNCLEARED rows never count; rows before the lock or before a "weekly-dow AMENDMENT" row never count. At run time it re-hashes the 16 CODE-HASHES files (7 code files, self-test results, data MANIFEST and the 7 data files), PREREG, the round-2 stats.py and the BINANCEUS-FEES sha. The train step runs once (writes picks), the holdout step runs once behind results-holdout.LOCK and a logged picks sha, `final` merges.

## 3. Self-test (synthetic only): 98 / 98 PASS (selftest/selftest-results.json; log logs/selftest-final.log)
| part | checks | what |
|---|---:|---|
| units | 35 | all 14 weekday schedules (weekday, 01:00 Denver, 7/14-day spacing across DST, first-occurrence), B-Fri == B1, Holm padded, cost rows incl. BUS parsing and "not measured", accounting identities, placeholder skip, sum of monthly differences = delta net, SOL start rule, random-weekday schedule, regime labels, per-buy rows and bucket sums |
| parity | 8 | M1, M2, B1, weekly and biweekly lists identical to M-0008's engine (3 windows); cost rows identical to lookback.rt_frac; simulate() matches engine._simulate_with_marks and simulate_net on synthetic bars (2 coins x 2 blocks x 5 schedules x 4 rows, every daily mark); C3 matches bh10.book |
| lookahead | 5 | after two cut dates, perturbing all later bars changes no earlier fill, fill price, daily mark or regime label (17 schedules x 3 coins); the perturbation does change later outcomes; truncation invariance |
| planted | 16 | 10% cheaper opens on Wednesday 01:00 Denver: W-Wed has the largest t (A 3.69, B 3.96), sign-flip p <= 0.01, random-weekday p <= 0.05, picked as best weekly and best biweekly day in both blocks, the other six days not detected, G1-G5 and G7 pass |
| null | 2 | 8 random-walk markets x 7 weekdays = 56 variants: none passes the gates; raw p < 0.05 share 0.089 (nominal 0.05, limit 0.20) |
| guard | 23 | 19 two-key cases (single, combined, both-Overseer, before-lock, after-amendment, NOT CLEARED, UNCLEARED, 8-hex prefix, mismatched review, review only in sha column, other job's rows, short review prefix, missing 'clearance', later CODE LOCK resets); the driver refuses now with no price read and nothing written; --cum-trials below 359 refused; code-order checks |
| e2e | 9 | train/holdout/final on a synthetic market in a temp folder: step window split, per-buy files, results.md/json, DSR raised by --cum-trials, regime chart and bucket sums, verdict wording, Appendix A counts via the ts-only loader |
Self-test draws are reduced (planted 150 draws / 3,000 resamples; null 60 / 1,500); the real run uses 1,000 / 10,000.

## 4. Appendix A counts (Block A counts only; no price read)
| variant | Block A scheduled (pooled) | Block A fillable (pooled) | Block B scheduled (calendar, pooled) | per coin Block A fillable (BTC/ETH/SOL) | per coin Block B scheduled | flag |
|---|---:|---:|---:|---|---|---|
| W-Mon | 865 | 865 | 456 | 366/366/133 | 152/152/152 | OK-BY-COUNT |
| W-Tue | 862 | 861 | 459 | 365/364/132 | 153/153/153 | OK-BY-COUNT |
| W-Wed | 862 | 862 | 459 | 365/365/132 | 153/153/153 | OK-BY-COUNT |
| W-Thu | 863 | 862 | 459 | 365/365/132 | 153/153/153 | OK-BY-COUNT |
| W-Fri | 863 | 862 | 456 | 364/365/133 | 152/152/152 | OK-BY-COUNT |
| W-Sat | 863 | 863 | 456 | 365/365/133 | 152/152/152 | OK-BY-COUNT |
| W-Sun | 865 | 865 | 456 | 366/366/133 | 152/152/152 | OK-BY-COUNT |
| B-Mon..B-Sun (descriptive) | 432-433 | 432-433 | 228-231 | 183/183/66-67 | 76-77 each | OK-BY-COUNT (pooled) |
| M1 / M2 / B1 | 201 / 399 / 433 | 201 / 399 / 433 | 105 / 210 / 228 | | | |
All 7 gated variants clear the n >= 100 gate by count in both blocks (pooled). Per coin, Block B biweekly (76-77) is under 100: per-coin rows are descriptive and carry INSUFFICIENT SAMPLE wording where n < 100.

## 5. Points for your review (disclosed before any outcome)
1. **DSR gate design.** var_sr over the 7 weekday series makes a lone standout inflate its own deflation: the self-test planted effect (t 3.7-4.0) gets DSR 2e-7 / 0.005 with var_sr over all 7 and 0.9999 / 0.9993 with var_sr of the other six. The gate is kept as the team states it (DSR >= 0.95 at N_CUM); the leave-one-out figure is a descriptive column. Please say if you want another basis, by dated amendment, before the run.
2. **N_CUM = 359, not 340.** The brief said 340; the PREREG-LOG now shows 352 (gross-six PREREG row, 13:22 MST, "340 + 12"). Following the winter-2 convention (highest on the log + this set), N_CUM = 352 + 7 = 359, raise-only (`--cum-trials`). DSR is also reported at 340, 352 and 7.
3. **PREREG header time slip.** The header says "Written 13:30-13:55 MST"; the file was hashed and logged at 13:27 MST (box clock). The log time is authoritative; the file is locked and not edited.
4. **CODE LOCK row text slip.** The row says "15 files chmod 444 (7 code + selftest-results + MANIFEST + 7 data files)"; the actual CODE-HASHES has 16 lines (7 code, selftest-results, MANIFEST, 7 data files). prereg/CODE-HASHES.sha256 is authoritative.
5. **decisions.md** has no dated row for the Owner's 1:12 PM request; authority is Lead Brain's relayed message (Brain Architect -> Lead Brain). Flagged in the PREREG.
6. **M-0008 reading.** The author read methods/M-0008-dca-day-and-hour-grid.md, which lists Block B net $ and Holm p of M-0008's picks; the weekday set here is the Owner's (all 7 weekdays), not chosen from that page. Disclosed in PREREG sec 13.
7. **M1 is not a neutral yardstick.** It buys on the 1st, whatever weekday that is; in the planted test M1 beat the six non-planted weekdays because it sometimes lands on the planted day (t about -2.2 to -3.7). Weekly vs M1 is also not frequency-matched (weekly spreads buys more evenly). The random-weekday control (frequency-matched to weekly) and the same-day biweekly comparison are the checks; both are reported.
8. **Not measured:** pooled max drawdown and Sharpe (defined per coin only, since SOL joins in 2021); historical Kraken spreads and fee tiers (2026-12-03 snapshot proxy); SOL before 2021-06-17; the other 14-day phase; B1u, B2, C0 (other clocks; M-0008 holds them); BUS rows if the fee file gave no value (it parses to a value now, read at run time).
9. **ETH 1d**: ten-year/data's ETH 1d file differs from raw/history10y's (sha 85b70646... vs 4c821e57...). 1d is only used for regime labels; REGIME-RULE names raw/history10y, so that copy is used.
10. `round2-2026-12/code/__pycache__` (from 11:06 MST, not made by this work) exists; this folder's code/ has no __pycache__ (checked before the lock).

## 6. To clear (backtest only)
Two rows after the CODE LOCK row in PREREG-LOG, description containing "weekly-dow clearance" and CLEARED, quoting `75b9a64bbdcb` and your review prefix (>= 8 hex) in the description or note; yours names Overseer 3 only, Lead Brain's names Lead Brain only. Then: `cd backtests/2026-12-05-weekly-dow && nice -n 19 python3 -B code/run_wd.py train --review <hex8+>` (add `--cum-trials N` if the log has a higher cumulative count by then).
