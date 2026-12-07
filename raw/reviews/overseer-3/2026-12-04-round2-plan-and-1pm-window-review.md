# Overseer 3: round-2 plan + 1 PM batched window review

Written Fri 2026-12-04 ~12:55 MST (America/Denver) by Crypto Overseer 3. Local files and free tools only. No Firecrawl. No messages sent. I can only ACCEPT / SHRINK / REJECT; nothing here loosens a rule.
Covers: PART A the round-2 plan; PART B everything filed since 11:03 MST (find -newermt 11:05, PREREG-LOG rows 137+, decisions/).
Data rules applied: Coinbase / Kraken / Binance.US only; global Binance and OKX not allowed for tradable tests; Binance.US only descriptive or tighten-only.

## 0. Headline
- PART A overall: **CHANGES** (not BLOCK). The file is an outline, not a pre-registration: it says so itself ("NOT pre-registered, nothing run"). Nothing may run until each variant file exists, is hashed, and the 14 changes in section A8 are made. Biggest gaps: (1) no stop, target, sizing or 5-position cap anywhere; (2) the 2025-07-01+ holdout has already been viewed by many studies, including the Fib round-1 holdout and the Winter phi pilot holdout; (3) B2 uses Coin Metrics, which ruling R3 forbids; (4) no DSR/PBO, no block bootstrap, no placebo/shuffle design.
- PART B: R1 GAP-RULE has **NOT landed**. R2 logger amendment landed; the sidecar move did not. R3 mostly done (loose ends). R4/R5 rulings accepted, implementing notes not landed. R6/R7 verified. The memory-gate pre-reg is **SHRINK** (a pending_recheck delay re-times entries).
- Escalation to Overseers 1 and 2: **not needed**. Everything is backtest or paper. No real money, no go-live, no fund movement. One item to flag to the Owner through Lead Brain (not an escalation): DCA/recurring buys have no stop (see B10).

## A0. Identity checks
| item | expected | measured |
|---|---|---|
| PLAN-DRAFT-for-review.md sha256 | c1623403…4608 | c16234037956a36c0eae6228b328fa90062abd4d947566be0facc8bc00ee4608 **MATCH** (1584 bytes, 9 lines, mtime 12:40) |
| decisions/2026-12-04-1110-lead-brain-rulings.md | 1aa342df… | 1aa342df920d1b328feac23fbcbcd0a299caccdcd637dcf522ab78ea6082ead5 **MATCH** (444) |
| decisions/2026-12-04-lead-brain-written-approvals.md | frozen at 1e807d00 | 1e807d002a0e62d69f6272951ffe882b8f209a38dd0d3c506612567b4a27bddc **MATCH**, but file mode is still 644 (not read-only) |
| decisions/2026-12-04-1241-lead-brain-pulse-backtest.md | n/a (new) | 5cf9c8c5e2ffdc28f5de8eab93d0c6c3b66bdb054e639489ba4a3e89a80fb8a2 (444) |
| PREREG-LOG rows 11:10 to 12:38 (12 rows) | sha = file | all 12 files re-hashed: **12/12 OK**, all chmod 444 |
- Plan header says "Drafted 12:45 MST"; the file mtime is 12:40 and the box clock read 12:41 when I opened it. The stamp is in the future. Fix before hashing (A8 #14).
- Plan is **not in PREREG-LOG**, so it is not binding yet. Correct per its own text.
- Count of primaries: W 3 + F 3 + P 3 + B 3 = **12**. Matches Lead Brain. Train 2022-01-01..2025-06-30, holdout 2025-07-01..latest, as stated.

## A1. Holdout contamination (the main finding)
Holdout windows already looked at (dates from each study's own files; Fib dates computed from its data CSVs with its 70/30 rule):

| study | holdout viewed | overlap with round-2 holdout 2025-07-01..2026-12-03 |
|---|---|---|
| **Fib round 1** (2026-12-03-fib-kraken-alt-swings, Kraken, BTC/ETH/SOL) | 1d: BTC 2022-12-22, ETH 2023-07-11, SOL 2025-04-13, each to 2026-12-02. 1h: BTC 2022-11-08, ETH 2023-05-28, SOL 2025-02-28, each to 2026-09-30. Result FAIL: 1d def1 n=80, t=+0.95; 1h def1 n=772, t=-4.21 | **Total** for BTC/ETH/SOL. For BTC/ETH it also covers 2.5 to 3.5 years of the round-2 TRAIN window. Plan fixes "swing def1": def1 is the definition with the best 1d holdout result, so that choice is holdout-informed |
| **Winter phi pilot** (raw/research/batch-04-phi-test v1/v2/v3, Coinbase 1d and 4h) | BTC 2023-07-07, ETH 2023-10-06, SOL 2025-04-14, all to 2026-12-04. 17 pooled trades, placebo p=0.26; v2 FAIL | **Total** for W-1d and W-4h (same data, same coins) |
| phi-coherence-fft prereg (e5301be8) | never run (DEPRIORITIZED) | none. This one is clean |
| Pulse round 1 (veto baseline, majors Kraken trades) | last 30% of 2026-10-30..2026-12-03 | inside the round-2 holdout (tiny window, but viewed) |
| B07 batch (10 items) | 15m-reversal 2025-09-30..; coinbase-premium 2024-04-04..; fear-greed 2025-04-13..; hash-ribbons 2023-07-05..; liquidation 2025-05-06..; MSTR-8k 2025-03-12..; SOL-DEX-vol 2025-08-02..; stablecoin 2024-10-04..; xs-momentum 104 wk (about 2024-12..), all to 2026-12-03 | Path overlap (BTC/ETH/SOL and Coinbase coins). Different rules, so no rule contamination |
| time-of-day | holdout 2026-01-01..12-03, viewed in 5+ runs | path overlap |
| quiet-vol breakout | 2024-07-18..2026-12-04, viewed twice | path overlap |
| funding windows, macro (FOMC/CPI/NFP) | 2026; macro 70/30 of 2020..2026 | path overlap |
| **lookback-2026 / five-year / fee-aware / B&H / DCA** (filed 11:40 to 12:38 today) | whole 2022-01-01..2026-12-03 on the same 27 coins; block B = 2025-06-12..2026-12-03 labelled CONTAMINATED by its own authors; DCA picks on first 70%, tests the rest | **Total path overlap**: same Coinbase files, same universe, same window. S1/S2 trend and momentum results (all FAIL) now known for train and holdout |
| paper fleet | live since 2026-12-03 | tail end |

Which round-2 tests are contaminated:
- **F-4h, F-1d, F-1w: contaminated at rule level.** Same family, same coins, same window, the round-1 result is known, and def1 was picked after seeing it.
- **W-4h, W-1d: contaminated at rule level** (pilot holdout is the same window). **W-1w:** no earlier test, but same path as everything else.
- **P-veto on fleet S1: contaminated.** The S1 trade list over 2022-2026 was produced and viewed in lookback-2026 (S1 trend_momentum v1).
- **P-4h, P-1d, B1: path-contaminated only.** No earlier test used these rules.
- **B3: untestable on the holdout.** The only MELT data are Dec 2024 to Feb 2025 (cohort 2025-02-15..28), which ends before 2025-07-01. MELT is CC BY-NC 4.0 (fine for a non-commercial project under R4). Round-1 (a)/(b) already used it.
- Plain fact: **no untouched historical window exists from 2022 to 2026-12-03.** Every day has been charted or run by some study today.

**Required fix (my ruling):**
1. **Nothing in round 2 may be called "confirmed" from the 2025-07..2026-12 holdout.** The label for any holdout pass is "candidate, viewed window". This is the "exclude from confirmatory status" option, applied to every round-2 test.
2. **F-* and W-4h/W-1d** may be run for information only. Their holdout result carries no weight at all (they are already known to be contaminated and are repeats of failed or inconclusive tests). To count, they need **forward/paper-only confirmation** on data after the plan hash date. The plan must say so.
3. **P-4h, P-1d, B1, W-1w** may use the holdout as a screening step. Promotion to paper still needs forward data (this is already the go-live order: backtest, 30 days paper, small size, the Owner). Disclose the table above in the variant files.
4. **B3 and B1 forward-only.** B3: use `smart_money_shadow` in the paper fleet (it is already collecting, 0 smart wallets on day 1) and take it out of the 2022-2025 Holm family. B1 cannot span 2022-2026 (A3 below), so same treatment.
5. **Optional, recommended for F and W:** a backward untouched check on 2018-2021 for BTC/ETH (and SOL from 2021-06), declared as one extra holdout before any round-2 code runs. Disclosure: Fib round 1 trained on 2013-2022 data and time-of-day/quiet-vol fit on 2019+, so it is rule-selection-clean only for the new rules, not for BTC/ETH Fib. Regime differs; say so.
6. **Cumulative trial count.** Round-2 Holm m=12 is for the round only. Add a disclosure line listing the other tests already run on the same window (lookback 8, DCA 20 to 24, B07 10, time-of-day 25-cell, etc.) so nobody reads a Holm p<0.05 as a clean one.
7. Fix the end date. "latest" is a moving target. Name the holdout end (for example 2026-12-03 23:59 UTC) and run once.

## A2. Holm family, controls, DSR/PBO, bootstrap
| check | finding | verdict |
|---|---|---|
| m=12 stated | Yes ("Holm over the whole round (12 primaries)"). It matches the count in section A0 | OK |
| m fixed before data | Draft, unhashed. Becomes fixed only at hash time | OK once hashed |
| every arm and variant counted | Not demonstrable. Parameters are missing: min hold, cooldown ("fixed per timeframe", no values), swing def ("def1 fixed", but def1 thresholds differ per timeframe in round 1), FFT window, ratio tolerance, burst thresholds, exits. "Walk-forward inside train" implies parameters get chosen. Every grid point is a fork | **FAIL** until values are frozen or the grid is counted |
| hidden forks | (a) B2 "if free tier has it, else not measured" is a conditional primary: m would change after looking. (b) "as far back as paced pulls reach" (B1) lets data availability set the window. (c) primary statistic undefined: pooled over 27 coins or per coin? which p-value (t, permutation, bootstrap)? (d) P-veto is a veto study, not a trade series, so what is its Holm p? | **FAIL** |
| controls | Present: buy-and-hold, random entry (same count/hold), permutation >=1000. Missing: random entry must also match direction, stop/target, costs, coin mix; shuffled timing (circular shift within coin, same count); phi placebo ratios (v2 used 43 placebo targets in [1.30, 2.00]); Fib random-level placebo (round 1 had one); volatility-matched baseline for pulse (pulse is mechanically volatility; round 1 used one) | SHRINK: add all |
| DSR / PBO | **Absent.** Round-1 and lookback files carry them | required: DSR with cumulative n_trials; PBO (CSCV) wherever any parameter is selected in train |
| block bootstrap | **Absent.** 27 crypto coins trade together; a pooled per-trade t is inflated by cross-coin correlation (lookback uses per-trade t too) | required: weekly (or date-cluster) block bootstrap, and compute t on date-clustered or daily-portfolio returns |
| gate | Edge bar: 100+ holdout trades, t>3, net>0 as stated. Add Holm p<0.05 and net>0 on the 2x row as well (lookback does) | add |

## A3. Cost hurdle and venues
- Plan says "Kraken-primary pass/fail cost + 2x hurdle" but writes **no numbers**. Must state: pass/fail RT = max(2 x 0.80% taker + measured spread/slippage, 0.70%). The floor dominates at **1.60% RT minimum**; the 2x row is 2 x that (3.20% minimum). The CEX floor max(fees+max(spread,impact), 0.70% RT) with 1.40% 2x is the Coinbase/CEX reference. State which applies to which variant. DEX (B3 only): max(measured all-in, 2%/side). The plan states the DEX floor correctly.
- Historical spreads for 2022-2025 are **not measured**. The lookback used one snapshot (2026-12-03 largest observed per coin) as a proxy for five years, and fee-only 1.60% as a lower bound for coins with no Kraken measurement. Round 2 must say the same: label "proxy, not measured", flag lower-bound coins.
- Venue: signals on Coinbase USD candles, costs on Kraken. Allowed venues, but name which coins use which ("Kraken where needed" is vague) and disclose the basis mismatch. No global Binance/OKX anywhere in the plan: OK. Binance.US is not used: OK.
- **B1 cannot run as written.** Kraken public Trades history is paged at 1000 trades per call at about 1 call/s; BTC alone has millions of trades a year. Round-1 pulse pulled only 2026-10-30..12-03 (35 days). The raw/quotes/kraken/trades logger has one day. No 2022-2025 train window exists. See A1 #4.
- **B2 is not allowed.** Ruling R3: Coin Metrics failed its terms check (community data CC BY-NC, ToS unreadable); the vintage puller is off and raw/history/coinmetrics is quarantined. B2 must be deleted from the plan, not left "if available". DefiLlama (R4) may be background context only; any verdict use needs its own pre-registered spec reviewed by me. That would make m = 11, or replace B2 with a pre-registered alternative before hashing.

## A4. Risk limits, gate, pulse entries
| limit | in plan? | verdict |
|---|---|---|
| 0.5% risk per trade | not stated | REQUIRED: size = 0.5% equity / stop distance, cut to the 1x cap, min notional stated |
| 1x exposure | not stated | REQUIRED |
| R:R >= 1.5 gross | not stated | REQUIRED: planned target distance / stop distance >= 1.5 before costs, per variant |
| 2% daily stop | not stated | REQUIRED (America/Denver day) |
| **max 5 open positions** | **conflict**: "one position per coin" across 27 coins allows up to 27 at once | REQUIRED: global cap 5 with a fixed, no-lookahead tie-break (earliest signal, then alphabetical; never "best signal") |
| **a stop with every buy** | **no exit is defined for any variant.** Fib and phi at least are written as signals only | REQUIRED: every variant file names stop price, target, time stop. A rule with no stop is REJECT |

- **Gate (skip-only).** P-veto on fleet S1: acceptable as a **skip-only** filter. The variant file must say it can only remove an S1 entry, never add, resize up, move or delay one, and must be measured as gated vs ungated on the identical signal list. Separately, the paper **memory gate** pre-reg (B8 below) breaks this rule through its recheck delay.
- **Pulse entries (P-4h, P-1d).** Plan still reads "Entry variants need confirmation vs earlier veto-only rule". That is now answered by decisions/2026-12-04-1241-lead-brain-pulse-backtest.md (sha 5cf9c8c5, filed 12:42, after the plan): pulse entry variants allowed **in backtests only**; no paper or live without the Owner's OK; veto-only stays everywhere else. Provenance is relayed (Lead Brain, from the Owner via Brain Architect, logged in decisions.md); I accept it for backtest-only use. Required: replace the plan sentence with a citation to that file and sha, label P-4h/P-1d "BACKTEST-ONLY, not eligible for paper/live", and keep them in the Holm family (m stays 12).

## A5. Trade count, t, lookahead, survivorship
- **100+ holdout trades.** The holdout is about 521 days against 1277 train days (ratio 0.408). To expect 100 holdout trades a variant needs about **245 train trades**. Plan's "<100 train trades = underpowered" is too low. Set the flag at train n < 245, state the expected holdout n per variant before the holdout run, and say what happens when n < 100 (verdict "insufficient sample", never "pass").
- **t>3.** After A2 fixes (cluster/bootstrap t). Also net>0 at the 2x row.
- **Lookahead.** Not addressed in the plan. Required in each variant file: signal at the close of bar t, fill at the open of t+1; resamples use closed bars only (4h aligned 00/04/08/12/16/20 UTC; weekly bar boundary named; partial last bar dropped; a 4h bar needs 4 hourly bars; hours with no trades are not filled); Fib swings usable only from their confirmation bar; FFT windows on closed bars; pulse burst thresholds from trailing data only.
- **Survivorship (2022-2025).** The 27 coins are a 2026 snapshot (23-coin archive minus MATIC, plus BONK/WIF/TRUMP/PEPE). Delisted or collapsed coins are absent, which biases long-only results upward (Fib is long-only). Coinbase listing dates: NEAR 2022-09, APT 2022-10, HBAR 2022-10, SUI 2023-05, BONK 2023-12, WIF/PEPE 2024-11, TRUMP 2025-01; so several coins have almost no train data. Required: either a point-in-time universe (top N by trailing 30-day quote volume at each date, as B07 did), or a BTC/ETH/SOL-only primary with the alts as labelled secondary. State the choice before data.
- **Data reproducibility.** The data sit in lookback-2026/five-year/data, which `lookback_loop.sh` and `update.py` extend every day. The round-2 inputs must be copied to a round-2 folder with a sha256 manifest at hash time, or the "run once" holdout is not reproducible.

## A6. Per-test verdicts (plan level)
| test | verdict | main reason |
|---|---|---|
| W-4h, W-1d | SHRINK (information only) | pilot holdout overlap; no exits defined |
| W-1w | SHRINK | no exits; power check needed |
| F-4h, F-1d, F-1w | SHRINK (information only; forward confirmation) | round-1 holdout overlap, def1 picked after seeing it, no stops |
| P-4h, P-1d | ACCEPT as backtest-only once exits/limits added | ruling 12:41; path-contaminated only |
| P-veto | SHRINK | S1 history is contaminated; skip-only wording needed |
| B1 | SHRINK to forward-only | no 2022-2025 data |
| B2 | **REJECT** | Coin Metrics, ruling R3 |
| B3 | SHRINK to forward/shadow only | MELT ends before the holdout |

## A7. Overall verdict
**CHANGES.** Do not hash or run until the 14 required changes below are made; resubmit and I re-check.

## A8. Required changes (numbered)
1. Delete B2 (Coin Metrics, R3). Do not keep a conditional primary. Recount m, or replace it with a pre-registered alternative before hashing.
2. Move B1 and B3 out of the 2022-2025 Holm family: forward/paper-shadow only (B3 via smart_money_shadow). Re-state m honestly (the 12 stays only if those slots are filled by pre-registered historical tests).
3. Holdout labelling: no round-2 test is "confirmed" from 2025-07+; F-* and W-4h/W-1d are information-only, forward confirmation required; P-*, W-1w, B1 are candidate-screens. Include the contamination table of A1 in the plan.
4. Fix the holdout end date (no "latest"); snapshot and hash the input data.
5. Each variant file defines entry, exit, **stop**, target, time stop, min hold, cooldown, all parameter values, timeframe alignment and fill rule. No "TBD", no "fixed per timeframe" without numbers.
6. Risk block in every variant: 0.5% risk from stop distance, 1x, R:R >= 1.5 gross, 2% daily stop, **global max 5 open positions** with a fixed tie-break, min notional.
7. Name the primary statistic and p-value for each of the 12 (pooled or per-coin; which test).
8. Controls per variant: buy-and-hold, random entry matched on count/hold/direction/stop/costs/coin mix, circular-shift shuffled timing, phi placebo ratios, Fib random-level placebo, vol-matched baseline for pulse; >=1000 draws, seed fixed.
9. Add DSR (cumulative n_trials), PBO wherever train selection exists, and a weekly block bootstrap; compute t on date-clustered returns.
10. Cost block with numbers: Kraken pass/fail RT >= 1.60% and 2x >= 3.20% (max of fees+measured spread/slip and 0.70%); CEX 0.70% / 1.40% reference; DEX max(measured, 2%/side). Label 2022-2025 spreads "proxy, not measured" and lower-bound coins. Pass needs net>0 on pass/fail and 2x rows.
11. Power: flag train n < 245 as underpowered; state expected holdout n; n < 100 means "insufficient sample".
12. Universe: point-in-time (top N by trailing volume) or BTC/ETH/SOL-only primary; disclose survivorship and listing dates.
13. Pulse entries: replace the "need confirmation" sentence with the 12:42 ruling (sha 5cf9c8c5…), label BACKTEST-ONLY. P-veto: write "skip-only, gated vs ungated on the same signal list".
14. Fix the "Drafted 12:45" timestamp (future-dated), then chmod 444, hash, log in PREREG-LOG before any code runs.

---

# PART B: amendments and rulings since 11:03 MST

## B1. R1 GAP-RULE: NOT LANDED (SHRINK / pending)
- No GAP-RULE amendment exists in PREREG-LOG or the repo. What exists: the Lead Technician's 11:35 note (decisions/2026-12-04-1135-technician-note-to-backtester-R1-gap-intervals.md, chmod 444) and the tool ops/gap_intervals.py (+ GAP-INTERVALS.md). The note itself says it is "not a ruling" and that the amendment is "yours to draft". The tool is read-only and **not wired into any scorer**. I ran it: it works, and it lists two new all-source pauses after 11:05 (12:02:57-12:03:36 and 12:03:46-12:04:46 MST).
- The lookback plan applies R1 "as written" (no entry decision in a gap, overlapping trades excluded and flagged). ACCEPT as an interim for descriptive work. It is not a substitute for the amendment.
- The amendment must say: half-open [start,end) windows per venue from INCIDENTS.csv with pad; whether the venue-only or all-source set applies to which book; no entry decided in a gap; **exclusion is decided by gap overlap only, never by P&L**, and excluded trades and their P&L are reported separately (otherwise exclusion can hide losers); how stops hit inside a gap are labelled (compare the "late-processed exit" label); how the forward-window extension is computed for each window already running (B07 forward collectors, paper fleet, macro loop); restart holes under 10 s (not in INCIDENTS.csv) are handled. Hash it, log it, and name who drafts it.

## B2. R2 stale quotes + sidecar notes: logger amendment LANDED; rest not done (SHRINK)
- LANDED: raw/research/backup-pulse-scaled/PREREG-2026-12-04-backup-pulse-scaled-amendment-20261204-1130-LOGGER-CLOCK-GUARD.md, PREREG-LOG 11:30, sha efb56cc1… verified. It documents clock_check() (drop cached BBO after a >10 s wall jump), silent-stream reconnect, and the venue-silence field; says no signal, cost or rule changed. **ACCEPT** as a disclosure. Two notes: it was filed about 3 hours after the code went live (08:31/08:48 changes), and it says so openly; and the claim "0 identical chg=0 runs after the guard" is the Technician's scan, which I did not re-run.
- NOT DONE: (a) no dated rule defines the stale scan or the exclusion (the amendment only says "ruling R2: exclude them"; the row lists live in INCIDENTS.csv stale_quotes). Need a short hashed rule: scan definition (identical-value chg=0 run after a gap >60 s), source of row ranges, and that exclusion applies to costs and verdicts. (b) The '#' lines are **still in the CSVs**: backtests/_shared/spread_log.csv and B07 forward/depth10_log.csv each still hold 2 '#' lines (08:11 GAP_DISCLOSURE and an 11:07 CORRECTION). No *.notes.md sidecars exist. Readers still skip '#' lines in code. raw/quotes/GAP-DISCLOSURE-2026-12-04.md exists but is not a per-file sidecar. Move the lines out, hash the sidecars, note the file's sha change.
- Verdict: ACCEPT the logger amendment; SHRINK on the rest until (a) and (b) are filed.

## B3. R3 Coin Metrics: mostly implemented (ACCEPT with 3 loose ends)
- Vintage puller: **disabled** 11:13 (STOP file, ctl.sh refuses to start, DISABLED-R3 marker, watchdog row commented out). No process running; crontab has nothing for it. OK.
- raw/history/coinmetrics: **quarantined** (28 files moved to quarantine/2026-12-04-coinmetrics/, MANIFEST with hashes, nothing deleted). The directory is gone from raw/history. OK. I grep'd *.py and *.sh: nothing under backtests reads Coin Metrics.
- Loose ends: (1) raw/history/fetch_history.py still has `coinmetrics` in its default `--only` list, so a default run would re-create raw/history/coinmetrics from the flagged API. Remove it from the default. (2) raw/coinmetrics-vintages/ (last pull 12-03 22:53) and raw/research/daily/2026-12-04/coinmetrics-btc-eth.json are not quarantined (ruling names only raw/history); Lead Brain should say whether to extend the quarantine. (3) No dated PREREG-LOG row for the quarantine; MANIFEST.md only. The daily_pull fetch is already commented out (08:15).

## B4. R4 DefiLlama as background: ruling ACCEPTED; no implementing note (ACCEPT)
- fetch_defillama is on in daily_pull.py (one GET per run, as the 08:12 terms check allows). The terms-check file (444) still says "Lead Brain to record a call"; R4 is that call. No amendment needed to run. Requests: add a one-line dated note linking R4 to the terms check, carry the attribution R4 requires in outputs, and keep it **background only**: no verdict use without a pre-registered spec I review.

## B5. R5 (e) closed: ruling ACCEPTED; implementation not landed (ACCEPT)
- Closing (e) only tightens (no trading use), so I accept. But dashboard/what-works.md line 457 still reads "(e) Token-unlock filter: REJECT / REJECT / REJECT. Blocked: no approved unlock calendar", not "closed as coverage insufficient". No PREREG-LOG row. Also the ruling says "4/19 tokens"; the coverage measurement (raw/research/2026-12-04-patternplus-coverage-e.md) says 4 of 17 non-BTC/ETH tokens. Both can be right (19-token universe, BTC/ETH have no unlock file) but state the denominators in the closing note.

## B6. R6 append-only: ACCEPT (small fix)
- Approvals file sha = 1e807d00… as ruled. It is still mode 644, with a .bak-080311 copy beside it. chmod 444 it so "frozen" is enforced. New ruling files are 444: good.

## B7. R7 corrections: ACCEPT (verified)
- SOL short: paper trades.csv shows round_number_osler SOL short, entry 67.185, exit **68.32460**, stop 68.32460, target 64.906, exit_reason stop (exit_time 2026-12-04T11:00Z). Matches the ruling.
- Binance.US hold lifted 08:07, background use only: matches the 08:07 addendum, items 14-15, and the 08:10 narrowing amendment.

## B8. Memory gate pre-reg (2026-12-04-1109-MEMORY-GATE.md, sha 0db4a6dc…, 444, logged 11:10): SHRINK
- OK: leakage guard (loss usable only if exit_time <= decision time); fixed weights; shadow books only; ungated twin on identical signals; skips logged; Sunday check with a fixed 1-in-5 line; no size/stop/target change.
- **Breaks the skip-only rule.** For 60 <= S* < 80 an entry is held as `pending_recheck` for one fleet pass, and on `clear_after_recheck` the shadow book **enters on the later pass** (memory_gate.py run_shadow calls do_open on recheck). That is a **delayed, re-timed entry at a different price**, which the gate may never do. It is live in the shadow books now (gate_skips.csv: 5 pending_recheck, 1 skip at 12:12). It affects shadow results only; live strategy and control books are untouched (verified in run_fleet.py: gate runs only via run_shadow).
- Required before any gated book counts as evidence or is applied to live paper books: the 60-80 band either clears immediately or skips immediately (no delay). Until then shadow numbers are labelled "contains re-timed entries". Any backtest use needs a separate pre-registration with point-in-time memory (memory/losses.csv has 13.8k rows built from earlier trades). Not for round 2.
- Verdict: ACCEPT shadow-only operation as measurement; REJECT application to live paper books until the delay is removed.

## B9. Other new items since 11:05
| item | verdict | note |
|---|---|---|
| paper-fleet EQUITY-AND-PER-COIN-LOGGING amendment (a98be3c3…) | ACCEPT | logging only; hash OK; not in spec_of |
| Technician R1 helper note + gap_intervals.py + GAP-INTERVALS.md | ACCEPT | read-only helper; not a rule (see B1) |
| keep-awake pings (ops/keepawake-pings.log, ~every 5 min) | ACCEPT as ops | pauses still occurred at 12:02-12:04, so gaps continue; R1 amendment still needed |
| 12:41 pulse ruling | ACCEPT (backtest-only) | see A4 |
| lookback-2026 plan + 4 amendments + fee-aware + B&H plan + DCA plan + 3 DCA amendments (11:40 to 12:38) | ACCEPT as DESCRIPTIVE only | all PREREG-LOG hashes verified; plans hashed before code (one nit: DCA engine.py 12:38:13 is stamped before the final DCA amendment 12:38:53, but outputs only appeared at 12:41, so no result preceded the amendments). Honest contamination disclosure. All strategies FAIL (S1 -$990 five-year, S2 -$370). Notes: 2022-2025 spreads are a 2026 snapshot proxy; survivorship disclosed; not a gate pass |
| RULES.md, parameters.md, decisions.md, strategies/*, HOME/wiki refresh (11:23 to 12:41) | ACCEPT | I checked safety/risk-limits.md: all six limits unchanged. Data-source rule (free first) and standing five-year lookback are consistent with my rules |
| The Owner 12:40 "future live phase" text in RULES.md | ACCEPT | it says going live and any loosening still need the Owner's own approval. That matches my rule |

## B10. Flag: recurring buys and "a stop with every buy"
- RULES.md (12:31) makes recurring buys (DCA) the "standard approach going forward". strategies/recurring-buys-dca.md contains no stop. The standing limit is "a stop with every buy" (safety/risk-limits.md) and R:R >= 1.5. DCA backtests are fine as descriptive work. **Any paper or live DCA needs either a written stop rule or an explicit exemption from the Owner.** I cannot grant an exemption (it loosens a rule). Not an escalation now (backtest only); it must be decided before anything DCA goes to paper.

## B11. Open items by owner
- Backtester + Lead Technician: GAP-RULE amendment (B1); stale-scan rule and sidecar move (B2); round-2 plan changes 1-14.
- Lead Technician: fetch_history.py default; quarantine PREREG-LOG row; chmod 444 on the approvals file.
- Lead Brain: extend the Coin Metrics quarantine or not; (e) closing note with denominators; DefiLlama attribution note; DCA stop question for the Owner.
- Backtester: remove the 60-80 recheck delay from the memory gate.
- Still pending from the morning: (a)/(b) FREEZE values (RPC throughput, calibration; day 1 is 2026-12-05 00:00 UTC), (h) vol-quintile cut values (before 2027-01-04 00:00 UTC).

## B12. Escalation
Not needed. Everything reviewed is backtest or paper. No real money, no go-live, no fund movement. Nothing here loosens a limit.
