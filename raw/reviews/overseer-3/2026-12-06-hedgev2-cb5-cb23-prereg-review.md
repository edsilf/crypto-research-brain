# Overseer 3 review: HEDGE-V2, CB-5 trend harness, CB-23 TA/Fib preregs (prereg review, NOT a key)
Written 2026-12-06 17:20-17:35 MST (America/Denver) by Crypto Overseer 3. Read-only review; nothing run, traded or moved. These verdicts are prereg reviews. They are NOT clearance keys: keys come only after each study's CODE LOCK row and an O3 post-lock verification row quoting this review's sha prefix (16 hex) and the lock sha.

## 0. Hash verification (recomputed with sha256sum, 2026-12-06 ~17:20 MST)
| item | quoted | recomputed | result |
|---|---|---|---|
| PREREG-HEDGE-V2.md | 95379f7bbae11314 | 95379f7bbae1131423d6d7e5cbfe0ee0fcd1c5402797c6fc3774843c51d560b0 | OK |
| REVIEW-PACKET-HEDGE-V2-for-O3.md | fbf96c1eff9e50fb | fbf96c1eff9e50fbba3fb2d6e0e9dea3431216a7c4cb2df7d638efeca27d8fc6 | OK |
| HEDGE v1 PREREG-HEDGE.md | aea3a93c | aea3a93cbea67883... | OK |
| my H1-H5 review 2026-12-05-shorts-futures-v2-review.md | eed0a9f8482a1d42 | eed0a9f8482a1d42634c29a7... | OK |
| raw/sources NOTES / MANIFEST.tsv | b2a6b52fbb21e6d1 / 5819ddd910ee85e2 | same | OK |
| Kraken pages (Oct 1 / Jul 27 / Jul 28 copies) | c4443758... / 8ec918c8... / 260e3c0c... | same | OK |
| references/SOURCES.md first 631 lines | fb9a6ca1b7507755 | fb9a6ca1b7507755f315... | OK (full file now 679 lines, sha f20a8d43696abd77, later append-only additions; first 304 lines still 9fb28085bac4d500) |
| shorts-futures data MANIFEST.sha256 | b6c3b733 | b6c3b733becfcbae... | OK |
| CB-5 REVIEW-PACKET-for-O3.md | c0572ac362ff6b45 | c0572ac362ff6b4574369dee... | OK |
| PREREG-HX-COMMON.md | 233eae65f7500400 | 233eae65f7500400b91995ce... | OK |
| PREREG-EMA-DONCHIAN.md | 6a56be513db1a198 | 6a56be513db1a198fdb3672f... | OK |
| PREREG-TSMOM.md | 0989f985c96fdc60 | 0989f985c96fdc604d87e5a6... | OK |
| _harness/CODE-HASHES.sha256 (v2) | d981747bfed07c23 | d981747bfed07c23a51bd5c1... | OK; `sha256sum -c` 11/11 OK, files 444 |
| _harness/tests/CODE-HASHES-v1.sha256.txt | 5eed63b3 | 5eed63b3bebade3b... | OK (superseded) |
| _harness/tests/selftest-results.json | 9acfa037383ae311 | same | OK: 44/44; R3 1/200, R3b 0/200, R4 170/200 (Wilson 79.4-89.3%) as claimed |
| CB-5 NOTE harness v2 / NOTE 2 | fcc59a82 / 51513e06 | same | OK |
| CB-5 APPENDIX-A-counts.json | bc84f11c | same | OK; EMA min 116, DON80-LF 87, DON120-LF 49, TSMOM min 170 confirmed |
| STATUS-CB5-2026-12-06.md | f99f97ed | same | OK |
| CB-23 REVIEW-PACKET-for-O3.md | af39cee0cc8758ad | af39cee0cc8758adf32b60cc... | OK |
| CB-23 SUPPLEMENT-1 | e31d69290087fe4a | same | OK |
| COMMON / TL / CH / WT / DOW / VR / FIB | d9710fe8 / df5f6786 / 9d2ddd5c / 8fbf342b / 81e41bde / fc012317 / af5d8567 | same | all OK |
| NOTE 1 / NOTE 2 | 71163e6c / 4713a8a5 | same | OK |
| CB-23 APPENDIX-A-counts.json | ee9e9679 | same | OK; TL 76, CH 190, WT 40, DOW 48 (2 censored), VR 36, FR-L0382 44, FR-GP 45 confirmed; code hashes inside it match the current code files |
| CB-23 selftest results | 5897493a | same | OK, 63/63 |
| venue file references/2026-12-03-venue-alternatives.md | 730a93c1 (row 352) | same | OK (NOTE 2 row 351 carries placeholder "8e1f"; corrected by row 352) |
Hash mismatches: NONE on any quoted sha. Text-level stale references (not mismatches): HX-COMMON sec 1/6 still cite v1 harness 5eed63b3 (NOTE row says read as v2); HX-COMMON cost example 4.248 bps vs rule max 5.6828 bps (NOTE 2); CB23-COMMON ETH start 2016-05-21 vs 2016-05-23 (NOTE 1).

DSR log max: the highest N on PREREG-LOG at review time is 3474 (line 360, pulse-taker-flow RUN COMPLETE "N_log plus own configs 3474"); 3348 is the highest N_CUM row (line 331). Raise-only reading for every study below: launch N >= the highest N figure on the log at launch, currently 3474.

## A. HEDGE-V2 (shorts-futures set) — verdict: CLEARED-WITH-CONDITIONS (BACKTEST RUN ONLY); NOT EXECUTABLE BY the Owner / research only
The Owner is Binance.US spot only: no shorts, margin or perps. Nothing in this study can reach paper or live for the Owner unless a later filing shows a venue he can actually use; every output line carries NOT EXECUTABLE BY the Owner, research only.

H1-H5 check:
- H1 exposure: ANSWERED. One $1,000 book, 0.5 spot + 0.5 cash; cash is the only collateral; hedge N <= free collateral and spot + all hedges <= equity at every open; hourly gross asserted/reported. Accepted rule: <= 1.0x at every hedge open, drift between opens reported (count of hours > 1.0x and max ratio printed), not rebalanced.
- H2 stop: ANSWERED. 2 x ATR14d stop (closed bars), 0.5% risk sizing, 1.5R target, 2% daily book stop, 24 h + regime-reset re-entry, max 3 open hedges (<= 5). A partial hedge from 0.5% risk sizing is acceptable as the scored design; the STOP-NON-COMPLIANT descriptive path is not needed.
- H3 margin/liquidation: ANSWERED, with conditions. Sources real and dated (Kraken support pages Oct 1, Jul 27, Jul 28 2026, fetched 15:12 MST, copies hashed; I re-read the copies: 40% liquidation, 80% call, 2% liquidation fee/spread with no trading fee, conversion 1.5%/2.5%/5%, BTC 0.0100%, ETH 0.020%, SOL 0.020% open/rollover all present). One 2% charge not stacked: accepted (the pages describe one charge). Scored rollover at the Pro-range top: accepted (conservative). 1h swap high as index proxy: accepted with label (OKX swap, not CF Benchmarks). Conversion order: highest fee first maximises conversion fees, so it is the conservative cost choice; but it also sells the most volatile sleeve first, which can lower later drawdown and flatter G8, so see HV4.
- H4 labels/stats: ANSWERED (NOT EXECUTABLE BY the Owner, FUNDING PROXY OKX, Holm m 8, INSUFFICIENT SAMPLE under 100 segments). DSR: n = max(log max at launch, 379); at today's log that is >= 3474, not 379.
- H5 process: ANSWERED in order, subject to HV2 (folder).

Binding objections (fix as dated, hashed NOTE files before the HEDGE-V2 lock row):
- HV1 Funding mismatch. Margin, liquidation and rollover follow Kraken spot-margin terms, but the PRIMARY credits OKX perp funding to the short. A Kraken spot-margin short does not receive perp funding. Scored PRIMARY must credit no funding received (funding paid by shorts is still charged); full two-way OKX funding is a sensitivity row only; no-funding row stays descriptive.
- HV2 pretrain_clean refuses 2026-12-05-shorts-futures-set (results/SA/results.md exists). No exception to pretrain_clean. HEDGE-V2 code, data links and results go in a new study folder (e.g. backtests/2026-12-06-hedge-v2/) that pretrain_clean accepts; the prereg is re-cited from there by sha.
- HV3 "What if I had started" output plan missing. Add: $1,000 started 1 year (Dec 6, 2025), 2.5 years (Jun 6, 2024), 5 years and 10 years ago, after fees, hedged book vs same-sleeve unhedged vs buy-and-hold. Data start 2022-01-17: 5y and 10y read NOT APPLICABLE (no history), not back-filled.
- HV4 Conversion order sensitivity: also run lowest-fee-first; G8 and d_MDD must hold under the worse of the two orders; label "order-of-preference page not fetched; assumption".

Conditions:
1. Status ceiling "CANDIDATE (SCREEN), viewed window, forward confirmation required"; Block B information-only; "confirmed" never used.
2. Gates as registered G1-G8 on both blocks; G1 >= 100 segments per variant per block else INSUFFICIENT SAMPLE (v1 counts were HG-FF BTC 23, ETH 25, SOL 39, BASKET 87 before the new stop/re-entry rules, so INSUFFICIENT SAMPLE is likely; say so in results).
3. Realised segment losses above 0.5% of equity (gap fills through the stop, liquidation, conversion) are counted and printed; self-test 3 must test the no-gap case and report gap cases, not assert <= 0.5% on gaps.
4. Costs: Kraken primary and PF_2X as registered; Binance.US spot row for the spot sleeve only, labelled (shorts not available on Binance.US); before-fee beside after-fee on every net figure.
5. Rates of 2026-12-06 applied to 2022-2026 labelled an assumption on every line.
6. Self-test 12/12 plus the HV1 and HV4 cases before the CODE LOCK row; pretrain_clean first; PYTHONDONTWRITEBYTECODE=1; nice -n 19, <= 2 workers.
7. Keys: O3 post-lock row and a separate Lead Brain row after the CODE LOCK, each quoting the HEDGE-V2 prereg sha and this review's 16-hex prefix. HEDGE v1 keys never reused.

## B. CB-5 trend harness (HX-COMMON, EMA-DONCHIAN, TSMOM) — verdict: CLEARED-WITH-CONDITIONS (BACKTEST RUN ONLY), SCREEN
Long/short configs: NOT EXECUTABLE BY the Owner / research only. Long/flat configs: RISK-RULE-NON-COMPLIANT (no stop) SCREEN; they cannot go to paper; a stop-and-0.5%-risk version would need its own prereg. Sources: Masters (2020) and neurotrader888/mcpt for gates, Moskowitz-Ooi-Pedersen for TSMOM, cited with SOURCES.md lines; accepted.

Rulings on the 13 disclosed points:
1. v1 control run killed for a bug: ACCEPTED. Partial log kept as DISCARDED, NOTE row before the v2 run, regression U18 added, only 2 files changed. Condition B-c1.
2. Planted power 85.0%, Wilson low 79.4%: ACCEPTED on the point estimate, labelled "harness power marginal (lower bound under 80%)". Affects missed edges, not false passes. Must be re-checked under B-o1.
3. Gate constants chosen by the Backtester: ACCEPTED because they were fixed before controls and are not tunable; label "gate constants set by Backtester, source qualitative". No change after lock.
4. Permutation ignores volatility clustering: SAY SO. Every bar-permutation p prints "i.i.d.-bar permutation; volatility clustering not preserved". T7 circular-shift control (preserves clustering) stays a required gate. A stationary block bootstrap may be ADDED as an extra AND gate in a pre-lock note (block length fixed in that note before any real data); it can never replace a gate.
5. Holm at coin level with B4 = 200: OBJECTION B-o2.
6. Counts: ACCEPTED as counts only. I read appendix_a_counts.py: it writes counts, bar counts and flags only (returns are formed in memory to build trades, never written or printed). DON80-LF 87 and DON120-LF 49 print INSUFFICIENT SAMPLE if picked; AT-RISK configs will likely be under 100 in Block B (B/A bar ratio ~0.42).
7. Pooled additive cost approximation: ACCEPTED (T1-T3 use exact per-trade numbers).
8. Flat sleeves in the equal-sleeve mean: ACCEPTED as conservative; label it.
9. Single cost snapshot: ACCEPTED with label "one-day 2026-12-03 Kraken spread snapshot applied to all years; unmeasured coins fee-only LOWER BOUND"; 2x hurdle stays binding.
10. Block B seen: information-only; ACCEPTED.
11. DSR N: 445 is superseded. Launch N = max(371, log max at launch) + 74, which at today's log is >= 3474 + 74 = 3548. Stated in the run row.
12. decisions.md row: Lead Brain files it before her key.
13. 4h/1h, high/low Donchian, stops, risk-compliant sizing: stay unregistered; any of them is a new prereg.

Binding objections (dated, hashed NOTE files before the cb5 CODE LOCK row):
- B-o1 Controls at the rule cost: rule is the max snapshot (BTC RT 1.656828%) but controls ran at 1.64248%. Re-run R3, R3b, R4 (200 trials) at 1.656828% and with any changed B (B-o2) before the CODE LOCK; same bars (R3/R3b <= 5%, R4 >= 80%). A missed bar labels the harness NOT VALIDATED.
- B-o2 Coin-level Holm. Raw 1%/5% per-coin thresholds with Holm reported only "descriptive" is looser than the team Holm rule, and coin-level passes feed the family gate. Choose one in the note: (a) raise B2 and B4 so the Holm-adjusted per-coin p (m = coin x family tests, 15) can fall below each registered threshold, i.e. B >= 2,000 for both (15/2001 = 0.0075 < 0.01), and the Holm-adjusted p is the pass condition; or (b) keep B4 = 200, make the per-coin chain descriptive only, and the family requirement "at least one series passes gates 1-4" can then not be met (no family can reach CANDIDATE).
- B-o3 "What if I had started" table missing from HX-COMMON sec 8/10: add $1,000 started 1, 2.5 (Jun 6, 2024), 5 and 10 years ago, after fees, beside buy-and-hold, per family pick; window starts 2017-01-01, so the 10-year row starts at the window start (or the coin's first bar) and says so; coins without the history read NOT APPLICABLE.
- B-o4 Fees/venues (the Owner 16:16 rule): before-fee beside after-fee on every net figure and the five-cheapest-venue descriptive table on the same trade log, with Binance.US shown as a full descriptive row (the Owner buys on a spot venue (per owner) spot); Kraken-primary stays pass/fail.

Conditions:
B-c1 The cb5 CODE LOCK row cites harness v2 d981747bfed07c23 explicitly; the driver verifies v2 hashes; v1 5eed63b3 is never loaded.
B-c2 _harness/__pycache__ (16:11) is present now; pretrain_clean must clear it before lock and launch; PYTHONDONTWRITEBYTECODE=1.
B-c3 Labels on every verdict line: SCREEN; survivorship (2026 list); Block B information-only; cost snapshot; permutation note; RISK-RULE-NON-COMPLIANT; NOT EXECUTABLE BY the Owner for L/S.
B-c4 n < 100 in a block: "INSUFFICIENT SAMPLE (n < 100): no verdict on edge". t > 3 = min(trade t, 14-day cluster t). Holm m = 3 family, PBO <= 0.5, DSR >= 0.95 at launch N.
B-c5 Netflow overlay stays out (superseded). Nothing goes to paper from this study.

## C. CB-23 (TL, CH, WT, DOW, VR, FR-L0382, FR-GP) — verdict: CLEARED-WITH-CONDITIONS (BACKTEST RUN ONLY), SCREEN; 6 of 7 primaries expected INSUFFICIENT SAMPLE
Long-only spot designs; executable in kind on spot, but every no-stop config is RISK-RULE-NON-COMPLIANT and nothing goes to paper from this study.

Counts seen only as counts: CONFIRMED. appendix_a_counts.py reads Block A only (truncate_a=True), counts complete trades by exit-bar index (column 2 of sim_market rows is the exit bar, not a return), and writes only counts, flags, bar dates and code hashes; no return, win or statistic is written or printed. Counts logged at 16:21 after the rule rows. No objection on this point.

Your decision stands and is adopted: BTC/ETH daily primaries stay as registered and report INSUFFICIENT SAMPLE where n < 100; any 27-coin or 4h widening is a separate reviewed extension file, counted in DSR, never swapped in.

Binding objections (dated, hashed NOTE files before the cb23 CODE LOCK row):
- C-o1 2.5-year what-if window (the Owner, 17:16 MST rule): sec 10 has 1/5/10 years only; add Jun 6, 2024, after fees, beside buy-and-hold.
- C-o2 Binance.US footnote-only: NOTE 2 says a Dec 5 team rule makes Binance "data-only, never a trading venue". RULES.md's Dec 5 rule says bots may use Binance data with no accounts/trades by bots; it does not say the Owner cannot buy there, and my brief says the Owner buys manually on a spot venue (per owner). Show Binance.US Advanced as a full descriptive row in the venue table (same trade log, published fee with tier and date, touch where measured), labelled with its funding status from the venue file. Kraken-primary stays pass/fail. Lead Brain to confirm the Owner's current venue.
- C-o3 hx_event.py controls: same as B-o1 and B-o2. Controls at BTC 1.656828% / ETH 1.625796%, and coin-level Holm handled by option (a) (B >= 2,000 with m = 14 coin x primary tests, Holm-adjusted p is the pass condition) or (b) (coin chain descriptive only; G cannot be met).
- C-o4 No TL grid reduction. The counts have been seen and the logged grid (1,479) is counted at full size; a smaller grid now would lower N. DSR N = max(445, log max at launch) + 2,903, raise-only (>= 3474 + 2903 = 6377 at today's log).
- C-o5 widening-feasibility/ (explore_split.py, explore_universe.py, created 17:17 MST, not logged): I read both; they use timestamps and bar counts only, no prices. Before anything else is run from that folder, log and hash both scripts. Any extension keeps the 2024-01-01 split unless the extension file justifies a change from counts only and I review it; no outcome read; counted in DSR.

Conditions:
C-c1 Labels: SCREEN; Block B information-only; PUBLISHED-RESULT-INFORMED where noted; FR-GP "beside the M-0036 0.618 level that failed on overlapping data"; RISK-RULE-NON-COMPLIANT for no-stop configs; Coinbase-only volume for VR.
C-c2 Unregistered items stay out: CH-PAR pivot exits, M-0011 weekly filter base, S31 absorption proxy.
C-c3 Gates as registered: T1 >= 100, T2 min(trade t, 14-day cluster t) > 3, T3 net > 0 at 1x and 2x, T4 Holm m 7, T5 DSR >= 0.95, T6 PBO <= 0.5, T7 placebo p <= 0.05; before-fee/after-fee and venue table per NOTE 2 as amended by C-o2.
C-c4 Bar-permutation p labelled as in B point 4.
C-c5 pretrain_clean first; code files are 644 now and must be 444 and hashed in the CODE LOCK row with hx_event.py and its control results; decisions.md row by Lead Brain before her key.

## D. Common
- Risk limits for anything later: 0.5% risk per trade, 1x max exposure, R:R >= 1.5, 2% daily loss stop, max 5 open positions, stop with every buy. Path: backtest -> 30 days paper -> small size -> the Owner's own approval. None of these three studies can enter paper as registered.
- Nothing touches real money; no escalation to Overseers 1 and 2 needed.
