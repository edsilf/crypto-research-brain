# Overseer 3: review of the round-2 prereg (master + variants + Amendment 1 + Appendix A)

Written Fri 2026-12-04 ~13:25 MST (America/Denver) by Crypto Overseer 3. Local files only. No Firecrawl. No messages sent. I can only ACCEPT / SHRINK / REJECT; nothing here loosens a rule.
Reviewed under backtests/round2-2026-12/. Line numbers refer to the files as hashed.

## 0. Verdict: CHANGES (5 small required changes, one dated amendment). No BLOCK.
The prereg is a real pre-registration now. Every one of my 14 changes is met or partly met (13 met, 1 partly met, 0 not met). I found no look-ahead in the signal rules. The five items below are defects I found on this pass; none needs a redesign. When a dated amendment covers them (and the engine hash is logged, item 5), I will mark CLEARED from the file and hash check without a second full review. Until then the master is **not cleared by Overseer 3** and nothing may run.

## 1. Hash checks (all computed this pass)
| file | expected | result |
|---|---|---|
| PREREG-round2-2026-12-04.md | 2041b0eb…739d | MATCH (444) |
| variants/VARIANT-W-winter-phi.md | d9fe01ce…e91e | MATCH (444) |
| variants/VARIANT-F-fib-618.md | bec22fc4…d7bd | MATCH (444) |
| variants/VARIANT-P-pulse.md | 944582cd…d61e | MATCH (444) |
| variants/VARIANT-B-whos-buying-FORWARD-ONLY.md | 4359a485…6159 | MATCH (444) |
| AMENDMENT-1-…-PVETO-SIGNAL-LEVEL-BASE.md | 7d79354b…2b49 | MATCH (444) |
| APPENDIX-A-…-signal-counts-and-power.md | 9db736b7…087ff | MATCH (444) |
| data-snapshot/MANIFEST.tsv | bc6d429a…a22 | MATCH (full: bc6d429ab31eb7fcaefef56b1db2e0606acdd50a216ff75c789a06750d1eaa22) |
- Other hashes in master section 14 re-computed: AUX-MANIFEST a3e36afc…, INVENTORY c862a26f…, COST-RULE 2326 1660d5a2…, decisions 1241 5cf9c8c5…, decisions 1110 1aa342df…, phi test_plan e5301be8…, Fib test_plan c4ef3d67…, S1 prereg 7051f946…, smart_money_shadow prereg 17c63266…, Kraken fee snapshot 5efa6d1d…, and my 1 PM review 9698375d…: **all match**.
- All 54 parquet snapshot files: sha256 of each file equals MANIFEST snap_sha256 (54/54); row counts equal; the last bar of every file is 2026-12-03 23:00 UTC, i.e. before END_EXCL 1796342400 (0 files reach the end); each snapshot equals the first N rows of its source file (54/54), and the sources have not changed since the snapshot (0 changed). Dropped rows: 19 per hourly file x 27 = 513, as master line 31 says.
- PREREG-LOG rows 153 to 162 (13:05 master, 4 variants, 3 manifests; 13:07 Amendment 1; 13:08 Appendix A): **10/10 hashes match the files**, all chmod 444. Appendix A's own table of code and COUNTS file hashes (code/*.py, 8 COUNTS files + veto json + tsv): 0 mismatches.
- Order of events is clean: manifests and inventory (12:57 to 12:58, bar counts only) and signal-only code (13:03 to 13:04) came before the 13:05 master hash; the signal counting ran at 13:07, after it. No outcome code exists: engine_stub, controls_stub and stats_stub are NotImplemented stubs.

## 2. My 14 changes (from 2026-12-04-round2-plan-and-1pm-window-review.md, A8)
| # | change | status | evidence |
|---|---|---|---|
| 1 | delete B2 | MET | master l.25 "B2 (Coin Metrics) DROPPED, ruling R3"; B file status table l.8 |
| 2 | B1/B3 out of the Holm family; restate m | MET | master l.23-24, section 3 l.41-45; B file l.6-9; m restated as 9 historical / 12 conservative (ruled in section 3 below) |
| 3 | holdout labelling and contamination table | MET | master l.14-25 labels, section 10 l.115-124 (same table as my A1), l.126 |
| 4 | fixed end date; snapshot and hash | MET | master l.30-31; verified 54/54 (section 1) |
| 5 | variant files with entry, exit, stop, target, time stop, min hold, cooldown, all values, alignment, fill | MET (see defect D1) | W l.8-31, F l.8-40, P l.18-24; master 4.1-4.5 l.46-60 (constants table); every value numeric, no "TBD" |
| 6 | risk block, global cap 5 with tie-break, min notional | MET | master 4.6-4.7 l.61-65, section 5 l.66-73 |
| 7 | primary statistic and p-value per variant | MET | master 7.5 l.87-93 |
| 8 | controls (B&H, matched random, shuffle, phi placebo, Fib placebo, vol-matched); >=1,000 draws; seeds | MET (see defect D2) | master 8.1 l.99-104, 7.6 l.94 (seeds), W l.37-38, F l.37-39, P l.22-24 |
| 9 | DSR with cumulative n_trials, PBO, block bootstrap, clustered t | MET | master 7.2 l.84 (cluster t and 10,000-resample block bootstrap, 7/14/28-day blocks), 7.3 l.85 (DSR, n_trials 9 and 76, gate uses 76 and DSR >= 0.95), 7.4 l.86 (PBO CSCV, S=16, 12,870 splits; family-level, since there is no parameter selection) |
| 10 | cost block with numbers, proxy and lower-bound labels | MET | master section 6 l.74-80: cost_c = max(2x0.80% + measuredRT_c, 0.70%), always >= 1.60%; 2x row >= 3.20%; proxy and lower-bound disclosures l.79 |
| 11 | power flag at 245; expected holdout n; n < 100 = insufficient | MET | master l.26, section 11 l.128-133; Appendix A table |
| 12 | point-in-time universe or BTC/ETH/SOL primary | **PARTLY MET** | master l.35-36: first-bar-plus-warm-up eligibility is point-in-time for listing, so no coin signals before it has data. But the 27 coins are the 2026 snapshot (not top-N by trailing volume) and BTC/ETH/SOL is only a secondary. Survivorship is disclosed but not repaired. See ruling R-6 |
| 13 | pulse entries cite the ruling, BACKTEST-ONLY; P-veto skip-only gated vs ungated | MET | P l.5-6 (ruling 5cf9c8c5, BACKTEST-ONLY, not eligible for paper/live; skip-only: "never add, resize up, move or delay one"), P l.30 (gated list = ungated list minus vetoed, no re-simulation); master l.8, l.21-22 |
| 14 | header time fixed; chmod 444, hash, log before any code | MET | master l.2 "13:04" = file mtime 13:04; PREREG-LOG 13:05 |

## 3. Rulings on the deviations the Backtester flagged
**R-1. m (9 historical, 12 gate): ACCEPT.** Checked that m=12 truly gates and m=9 only reports:
- master 7.7 l.95: "Holm ... at m = 9 and m = 12 ... Adjusted p < 0.05 required (m = 12)".
- master 8.2 l.105: G4 "Holm-adjusted primary p < 0.05 at m = 12".
- master section 3 l.43: "The gate uses (b), the stricter. (a) is reported."
- P file l.34: FILTER-PASS needs Holm-adjusted p < 0.05 (m = 12).
- grep for "m = 9" in the variant files, Amendment 1 and Appendix A: no gate uses it.
- Arithmetic: padding the 9 observed p-values with 3 reserved slots at p = 1 makes Holm's multipliers 12, 11, 10... for the real p-values, which is exactly Holm at m=12. It is stricter than m=9. Good. One gap: the rule for a variant with zero trades or a null p is not written (defect D4).

**R-2. Amendment 1 (P-veto on a signal-level S1 series): ACCEPT as a SCREEN-ONLY measurement, with a condition.**
- Reason is sound: the compounding S1 book starved after 2022 (1,240 of 1,288 entries in 2022), so it cannot give a veto sample. Disclosed honestly, including that the motive came from reading entry dates (no returns) of the known lookback list. It was filed 13:07 after the 13:05 hashes and before any outcome code, and it edits no hashed file. Skip-only is kept: gated list = ungated list minus vetoed, no refill, resize or delay (amendment item 2; P l.30). Per-trade risk is $5 on a fixed $1,000 (0.5%), notional cut to 1x of the reference, a stop on every trade, R:R 1.5. It breaches the 5-position cap and the 2% daily stop by design and says so.
- It is not a risk-compliant book, and **a FILTER-PASS on it means only "the veto removes worse S1 trades in an independent-trade series".** It may never be quoted as "works", never support a paper change, and must carry the label SIGNAL-LEVEL, NOT RISK-COMPLIANT, RESEARCH-ONLY.
- **Any pass must be re-run on a risk-compliant book before it means anything.** I require that re-run be pre-specified now (defect D3), not invented after the signal-level result: fresh $1,000 books per calendar year (as lookback-2026 did, because S1's compounding book is exhausted after 2022), global cap 5, 0.5% risk of marked equity, 1x, 2% daily stop, $10 minimum; the gated book is the ungated executed list minus vetoed trades, with sizing recomputed on the gated equity path only (so the gate cannot add a trade that the ungated book skipped for lack of a slot). Same D, t and bar.
- The new S1 implementation needs its parity check (amendment item 3) written to results.json before the veto is scored. If it does not match lookback.py's signal list, every difference is listed and I review it.

**R-3. Underpowered variants (W-1d, W-1w, F-1d, F-1w; P-1d at risk): ACCEPT; the rule is mechanical.**
- master l.26: "fewer than 100 scored trades in a block gives the verdict 'insufficient sample', never 'pass'"; 8.2 l.105 G1 (>= 100 scored trades per block); 8.3 l.106 (fewer than 100 = insufficient sample; INFORMATION-ONLY can never carry more than "information-only pass: no weight"); section 11 l.129-132 (245 rule, UPPER/LOWER counting bounds, flag names); master l.113 / section 9 (the uncapped signal-level series is research-only, never a pass).
- Appendix A (train counts, signals only): W-1d 55 (expected holdout 22/16), W-1w 47 (19/10), F-1d 179 (73/45), F-1w 16 (6/6) = UNDERPOWERED-CONFIRMED; P-1d 446 raw, UPPER 380, LOWER 147 (155/60) = AT-RISK; W-4h LOWER 267 (holdout about 109), F-4h 662, P-4h 859, P-veto vetoed UPPER 4,662 / LOWER 636 = not flagged. Note W-4h is close to the 100 line (109 under the lower bound): it can still end "insufficient sample".
- Defect D4 (small): the p-value to carry into Holm for a variant that ends "insufficient sample" (zero trades, null p) is not written. Write it: such a variant keeps its p in Holm as computed, or p = 1 if there are no trades. Both are conservative.
- Flag name: "UNDERPOWERED-CONFIRMED" uses the banned word. Rename it (for example UNDERPOWERED-BY-COUNT) so nothing in the round says "confirmed" (defect D5).

**R-4. No 2018-2021 backward check: ACCEPT.** It was an optional item (my A1 item 5); the omission is disclosed in master l.126 and the snapshot has no data before 2020-10. It can only be added by a dated amendment before any round-2 code runs.

**R-5. 12-03 spread proxy; 8 coins on the 1.60% fee-only lower bound: ACCEPT with disclosure.** Verified: the Kraken measurement CSV (paper-fleet/data/kraken_touch_spread_2026-12-03.csv) covers 19 of the 27 coins; the eight without a measurement are exactly APT, ATOM, ETC, FIL, HBAR, NEAR, POL, SHIB, as master l.79 says. The proxy is the largest value per coin (strict), a $300 clip, one snapshot for all five years; fee tiers are not modelled. These eight are cheaper than reality, which is permissive; they are labelled per coin and in results.json. Recommended (not required): repeat each headline excluding the eight lower-bound coins as a secondary line.

**R-6. Universe not top-N, BTC/ETH/SOL only secondary (my change 12): ACCEPT as a deviation that cannot be repaired from free data, with a wording condition.** Survivorship biases long-only results upward (Fib is long-only). Condition (in the amendment): every verdict line must show the BTC/ETH/SOL secondary beside the 27-coin result, and a pass that exists only on the alts is labelled "survivorship-suspect".

**R-7. No untouched window exists: ACCEPT (it is a fact).** It is handled by the labels: INFORMATION-ONLY (F-*, W-4h, W-1d), SCREEN (W-1w, P-4h, P-1d, P-veto), FORWARD-ONLY (B1, B3). Best possible holdout label is "candidate, viewed window". No file in the round says "confirmed" except the flag name in D5 (grep checked).

## 4. Confirmations requested
| check | result | evidence |
|---|---|---|
| every variant has stop, target, R:R >= 1.5, 0.5% sizing, 1x, 2% daily stop, global max 5, one per coin | YES | W l.28, F l.26-32, P l.20: ATR stop 2.0 / target 3.0 (R:R 1.5) for W and P; Fib stop 0.806 leg, target B, R:R 3.29; master section 5 l.66-73, 4.6-4.7 l.61-65. An entry with R:R < 1.5 is skipped. See D4 note on float tolerance |
| P-veto skip-only | YES | P l.6, l.30; Amendment 1 item 2 (gated list = ungated minus vetoed) |
| pulse entries backtest-only | YES | P l.5; master l.8, l.21; Appendix A last section; never paper/live without the Owner |
| Kraken costs >= 1.60% RT, 2x >= 3.20% | YES | master l.75-76; G3 needs net > 0 on both rows |
| DSR, PBO, block bootstrap, matched controls | YES | master 7.2-7.4, 8.1 |
| point-in-time universe | PARTLY | eligibility is point-in-time; membership is a 2026 list (R-6) |
| no lookahead | YES for signals and universe membership; two minor findings | see D1, D2. Signals use closed bars only (master 4.1-4.2); fill is the next 1h open (4.3); Fib swings use ATR through t-1 and are usable only from the confirmation bar (F l.20-23); the Fib level-crossed-before-confirmation check is present (F l.25); veto uses only 4h bars whose close <= the 1h signal close (P l.28; code/count_signals.py searchsorted on T - 4h); a coin's eligibility is first bar + warm-up, known at the time |
| nothing labelled "confirmed" | NO, one flag name | UNDERPOWERED-CONFIRMED (master l.133, Appendix A); rename (D5). Other uses ("confirmed up-legs", "confirmation bar") are swing terminology, not verdicts |

## 5. Required changes (one dated amendment; hash and log it before any engine or run)
- **D1. Holdout boundary defect in code/common.py block_slice.** The holdout mask is `close > TRAIN_END_EXCL`; the train mask is `close < TRAIN_END_EXCL`. A native bar that closes exactly at 2025-07-01 00:00 UTC (the 4h 20:00 bar and the daily bar of 2025-06-30) falls in neither block, although master section 2 (l.34) puts any entry fill at or after that instant in the HOLDOUT. Use `>=`. The Appendix A counts are train only and are not affected. The engine must use the corrected rule; the existing file is chmod 444 and hashed in Appendix A, so file a corrected copy and say so.
- **D2. P-4h/P-1d volatility-matched control uses whole-run deciles.** P l.22: deciles of ATR14/close are "computed within coin over its eligible bars of the full run". That puts holdout-period volatility into the cut points used for the TRAIN control, and train data into the holdout one, before the holdout is scored (no returns used, but it breaks "holdout not inspected before its single run"). Compute the deciles within each block (train bars for train, holdout bars for holdout).
- **D3. Pre-specify the risk-compliant re-run for P-veto** (ruling R-2): the per-calendar-year fresh $1,000 books, the skip-only gated book definition and the label SIGNAL-LEVEL, NOT RISK-COMPLIANT, RESEARCH-ONLY on any signal-level result. State that FILTER-PASS on the signal-level series is not a pass for anything until the re-run also meets the bar.
- **D4. Close mechanical gaps:** (a) a variant or control book with zero trades: p = 1 for the variant in Holm, and a control book with zero trades counts with mean net 0; (b) compute R:R with a tolerance (3.0/2.0 can evaluate to 1.4999999999999998 in floating point and would skip every ATR entry): skip only if R:R < 1.5 - 1e-9; (c) the sentence in master l.31 and Amendment 1 about which P-veto text is in force: Amendment 1 wins for P-veto; say that master 4.8, master 7.4 ("gated S1 book series") and file P's "P-veto" sections are superseded as written, not just "where it conflicts".
- **D5. Wording:** rename UNDERPOWERED-CONFIRMED (no "confirmed" anywhere); add the BTC/ETH/SOL secondary and the survivorship-suspect tag to every verdict line (R-6); mark B3 as NOT MEASURED, no data path, in the status table, unless Lead Brain and the Lead Technician name an allowed source. Today smart_money_shadow's GeckoTerminal feed is frozen (fleet/config.py: "GeckoTerminal dropped 2026-12-03 23:50 MST", "no new GeckoTerminal or DexScreener calls"), so "forward-only via smart_money_shadow" has no data.
- **Condition (not a defect): engine, controls and stats code.** They are stubs now (master section 13). File their sha256 in PREREG-LOG before the train run (step 4.9 i), with a synthetic-data self-test (known answers for Holm at m=12, cluster t, DSR, one hand-checked Fib fill), and send me the hashes. I review the code against the sections it implements before the train run. The holdout stays single-run.
- Still owed from my 1 PM review, not part of this verdict: the R1 GAP-RULE amendment (master section 2 has an interim rule; at writing no interval touches the snapshot, to be re-checked at run time and written to results.json).

## 6. Other observations (no action required)
- The holdout will have few clusters for the slow variants (1w: 28-day blocks over 521 days is about 19 clusters). The cluster-t gate t > 3 is nominal; fine, it is stricter than a t-distribution would be, but report the cluster count beside every t.
- W exits: forecast horizon H (12/10/4 bars) differs from max hold (30/20/8). It is a fixed, disclosed choice, not a fork.
- PBO is family-level over 9 series, several of which will be near-zero for underpowered variants; it is a flag, not a gate.
- B1 forward protocol: Dec 9, 2026 no-entry day is included (B file l.18).

## 7. Escalation
Not needed. Backtest only: no real money, no go-live, no fund movement, nothing loosened.
