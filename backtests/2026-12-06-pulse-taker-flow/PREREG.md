# PRE-REGISTRATION: PULSE TAKER-FLOW SET v2 (Kraken BTC/ETH taker flow: veto baseline, lengthening-gaps fading, majors clockwork/Hawkes)
Filed 2026-12-06 (America/Denver) by Crypto Backtester (resumed after the usage reset). STATUS: PRE-REGISTERED, NOT RUN, NOT CLEARED. BACKTEST ONLY: no paper, no live, no real money, no fund movement, no orders. Pulse signals are VETO / FLAG studies only, never buy triggers (the Owner's scope decision of Dec 3; the Owner's 12:41 MST Dec 4 backtest-only allowance for pulse BUY variants is covered by round 2 and the pulse set, not by this file).
Run gate: no real-data run of this set (`train` or `holdout`) may start until backtests/PREREG-LOG.md holds TWO separate CLEARED rows for it: one whose description column names OVERSEER 3 and one that names LEAD-BRAIN, each quoting this file's sha256 prefix (12 hex) and the same review prefix (>= 8 hex). Neither key alone suffices; one row cannot serve as both (same guard family as round-2 AMENDMENT-5 and the pulse-set driver). The Backtester does not run `train` without both rows.

## 0. What this file is, and what it supersedes (nothing is edited)
The three Dec 3 plans below were registered and logged before any outcome was computed, were NEVER run (no results.md exists for any of them; engine crash-tests on partial ETH data produced outputs that were not inspected, per the log rows), and pre-date the Kraken-primary cost rule, the two-key guard, Holm/controls/DSR bookkeeping and the 5-year rule. Their DEFINITIONS (conditions, grids, outcomes, declustering, selection rule) are kept verbatim by hash; this file adds the current gates, costs, controls, trial counts, window disclosure and run gate. Where this file and a Dec 3 plan conflict on gates or costs, this file wins; where they conflict on a definition, the Dec 3 plan wins.
| item | file | sha256 |
|---|---|---|
| S1 veto baseline plan | backtests/2026-12-03-pulse-veto-baseline/test_plan.md | 18b60091769ff0d6db2098ee91bf1ca15fe54c6a805963cbf111b04713fa9caf |
| S1 dated addendum (window, costs, gates of Dec 3) | backtests/2026-12-03-pulse-veto-baseline/test_plan-amendment-20261203-2215.md | a77fce03db6ac4f054fc406eb81d55354117e84293ea46d475181e87fd55e067 |
| S2 majors clockwork / Hawkes plan (Researcher spec 2) | backtests/2026-12-03-pulse-majors-clockwork-hawkes/test_plan.md | e3b54ec28bb2a03a967814882ae810542cd2fb3e03323edcd85e98374117c26a |
| S3 fading plan (Overseer 2 spec; Researcher spec 7) | backtests/2026-12-03-pulse-lengthening-gaps-fading/test_plan.md | 588ac8c56ec4c78fda297852c5f068e3c2832c939e848fbf7fbb2f34902bc24 |
| S3 dated addendum (window, costs, Leg C) | backtests/2026-12-03-pulse-lengthening-gaps-fading/test_plan-amendment-20261203-2215.md | acdc699a9f1bbc6c5e0ac344bc3ce4b7c47e86abf28fdaeed5805e4487308760 |
| cost rule (Kraken primary) | backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md | 1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c |
| cost rule base | backtests/COST-RULE-2026-12-03-2220.md | 924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b |
| Kraken touch spread / $300 walk file | round2-2026-12/data-snapshot-10y/aux/kraken_touch_spread_2026-12-03.csv | fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581 |
| data manifest (28 Kraken day files) | 2026-12-06-pulse-taker-flow/MANIFEST.tsv | 5509cea823514fd3d3817416edcf6b6fa85db9a7c87a15d5438f672529415993 |
| engine / runners (existing code, to be re-locked after review) | _shared/pulse_engine.py ab17cd71...; run_veto.py a3764b3f...; run_majors.py 45477a65...; run_fading.py d24a77dd...; run_legC.py ebf3c87c... | see CODE LOCK row (to be filed after review) |
Items of the same family already finished and therefore NOT repeated here: candle-proxy pulse entries and the P-veto (round 2, M-0040/41/42); candle-proxy pulse set VS/QL/DV (pulse set, 0 of 8 pass, TK not measured); jittered-bot simulation (M-0055); fresh-token AUC and unique buyers on MELT (M-0051). Different object, not superseded: the Backup Researcher's live-logger rush-order test (M-0119, needs >= 20 live-logged UTC days of mid quotes; separate Holm family).

## 1. Disclosures (read with every result)
- D1 No outcome of these rules has been computed. Kraken day files for 2026-11-19..2026-12-02 (BTC, ETH) were fetched as DATA ONLY on Dec 3 and are listed with sha256 in MANIFEST.tsv; no flag, return or price statistic was read from them.
- D2 5-YEAR RULE (the Owner, Dec 4: lookback Jan 1 2022 to Jan 1 2027): NOT MET for S1-S3 Leg A. Kraken public trade history is paginated at 1,000 trades per call (BTC about 170,000 trades per day, about 170 calls per day at about 1 call per second), so a five-year rebuild is not obtainable with free public access. The window is therefore 14 days (below). Consequence: every S1/S3-A/S2 result is labelled SHORT-WINDOW / SCREEN (information only); none can be called "confirmed" or "works". Whether a short-window screen satisfies the standing rule is a question for Lead Brain and the Owner (the Owner alone changes the rule); this file does not claim it does. MELT legs (S3 B, C) use their own public window (2024-12-09 to 2025-02-28).
- D3 Single regime: one 14-day window in Nov-Dec 2026; no regime coverage. The market-conditions split (View 1 of REGIME-RULE) is reported descriptively where trade-level data exist and is not a gate.
- D4 BTC/ETH only for S1-S3 Leg A (the rule "test on BTC, ETH, SOL and smaller coins" is not met; SOL and smaller coins are not measured on taker data here).
- D5 MELT legs: migrated tokens only (survivorship); DEX costs not measured; DEX results are gross, classification-only; no net or pass result counts (DEX rule, Jupiter priority fee/tip components unmeasured).
- D6 The Dec 3 plan used 15 bps per side and its dated addendum used Binance.US and Kraken T1 rows; both are superseded for pass/fail by section 5.

## 2. Window, split, data
- Kraken `GET https://api.kraken.com/0/public/Trades` XBTUSD and ETHUSD, UTC days 2026-11-19 to 2026-12-02 inclusive (14 days, contiguous, both pairs complete per MANIFEST.tsv). Records sharing (timestamp, side) are collapsed into one aggressor order before any gap/burst statistic (backup-note data fix; raw to merged record counts are reported).
- Decisions every 10 s after a 24 h warm-up (decision days 2026-11-20..2026-12-02); first 70% of the decision span by time = train; last 30% = holdout, run ONCE; in-sample decisions within 3,700 s of the cut are purged; fills at the first aggressor order at least 1 s after the decision. No lookahead: every feature uses data at or before the decision time.
- Walk-forward: thresholds fit on the first 50% of the decision span, evaluated on 50-70% (inside train).
- R1 GAP-RULE (box incident windows) does not apply: these are exchange-side historical trades, not box-logged quotes.

## 3. Studies and hypotheses
- S1 VETO BASELINE (definitions: plan 18b60091...): six conditions (BUY_BURST, SELL_BURST, ANY_BURST, CLOCKWORK, HAWKES_INTENSITY, CONCENTRATION) x grids (48 configs per pair), per pair; claim: flagged windows precede WORSE 5-minute adverse excursion (MAE5) than matched unflagged windows. In-sample selection (minimum Welch t, >= 100 declustered events), frozen, ONE holdout run. Hypotheses = 6 conditions x 2 pairs = 12 = Holm family m = 12.
- S2 MAJORS CLOCKWORK / HAWKES (plan e3b54ec2...): descriptive, no gate, no verdict beyond DESCRIPTIVE; Hawkes with clock-aware baseline (60 minute-of-hour bins + session dummies) only; no Hawkes without a clock-aware baseline is reported.
- S3 FADING (plan 588ac8c5... + addendum acdc699a...): Leg A majors (Kraken), Leg B MELT pre-migration windows, Leg C Researcher's locked spec-7 definition on the MELT cohort; claim: forward 15-minute return after a FADE flag is LOWER than after matched non-flag times; skip/exit use only. Hypotheses: Leg A 2 pairs x chosen config = 2; Leg B 1; Leg C 1 = 4, Holm family m = 4 (Leg C is a locked definition, not selected).
- Plan-defined controls and baselines (hour- and volatility-matched, trailing-count matched) are kept; ADDED required control: SHUFFLED TIMING (flag times permuted within the same UTC day preserving the count of flags per day and the declustering gap), 2,000 draws.

## 4. Gates (every one required for PASS; otherwise FAIL / INSUFFICIENT SAMPLE / BLOCKED)
Per hypothesis, on the HOLDOUT (train is SCREEN only):
- G1 n >= 100 declustered flagged events (< 100 prints INSUFFICIENT SAMPLE, no verdict).
- G2 t < -3 (S1: Welch t of MAE5, flagged vs unflagged grid, negative = worse for a long; S3: Welch t of RET_15 flagged vs matched, negative = weaker).
- G3 hour-matched permutation p < 0.01 AND Holm-adjusted p < 0.05 within the family (m = 12 for S1; m = 4 for S3; the hour-matched p enters Holm).
- G4 volatility-matched p <= 0.05 and shuffled-timing p <= 0.05 and trailing-count-matched p <= 0.05 (the three controls).
- G5 walk-forward segment (50-70% of train) has the same sign and t < -2.
- G6 SECOND-ORDER, S1 veto-value only (reference long entry every 15 min, with and without the veto): kept mean net return > all mean net return at the Kraken pass/fail cost AND at 2x that cost (the saved fee cancels between kept and all because the same cost is charged per trade; reported, not double counted).
- G7 DSR (report-only gate on the S1 veto-value day series and S3 flagged-return series): computed at N = max(371, highest N on PREREG-LOG at the launch row, raise-only) PLUS this set's own configs (S1 96 in-sample configs, S3 Leg A 20, Leg B 10); the larger value binds; DSR >= 0.95 required for a PASS label, otherwise "DSR FAIL" is printed. PBO: not applicable to flag statistics (no config-by-period return matrix); where the veto-value series exists, CSCV (S = 16) across a condition's configs is reported descriptively. Holm and N are written to results.json and the LEDGER row.
- DEX legs (S3 B, C): G1-G5 computed on gross, cost-independent outcomes (min_ratio, high-risk rate, gross return_ratio); money verdict BLOCKED (no measured DEX components); classification verdict stated separately.
- Max label for any S1/S3-A result: SCREEN / information-only (D2, D3). Verdicts are never self-approved; pending Overseer review.

## 5. Costs (strictest rule wins; Kraken is the primary venue)
- CEX pass/fail round trip = max(2 x Kraken Pro Tier-1 taker 0.80% per side + measured Kraken touch spread + size-aware slippage from the Kraken public book, 0.70%), costs read from kraken_touch_spread_2026-12-03.csv through the locked round-2 CostModel (expected BTC about 1.657%, ETH about 1.626%, as in the pulse-set results; recomputed at run time and printed); and the result must pass at 2x that cost. 15 bps/side from the Dec 3 plans is NOT used for any pass/fail.
- Sensitivity only (never pass/fail), logged as cost_sensitivity: Binance.US Advanced all-in 0.14% RT BTC/ETH and its 2x (0.28%); Kraken mixed 1.20% and maker-maker 0.80% RT; Coinbase Advanced Intro 0.50% maker / 0.90% taker per side; Binance.US Buy/Convert not measured. No Binance price data is used anywhere.
- DEX legs: no default; per COST-RULE-2340 a leg is null when priority fee / Jito tip / MEV components are unmeasured; net and pass results do not count; gross labelled GROSS.
- results.json carries cost_passfail and cost_sensitivity, venue ("Kraken spot public trades (flow data)"), cost_model, n_trials (S1 96, S3 30), n_cum_at_launch, dsr, pbo (null with reason), holm_m, controls, verdict, blocked_reasons.

## 6. Outputs required
results.md (hypothesis, source notes, data and manifest check, method, tables for train and holdout separately, baselines, controls, Holm, DSR at both N values, costs rows, verdict), results.json, a per-event file for every flagged event (time, pair, condition, outcome, matched outcomes), regime split (descriptive) where possible, LEDGER row, a PREREG-LOG RUN COMPLETE row quoting the results sha. One-command rerun documented in results.md.

## 7. Process
1. This file is chmod 444 and logged with its sha256. 2. Existing code is adapted to sections 2-5 (cost wrapper, shuffled-timing control, Holm, DSR, guard, MANIFEST check), self-tested on synthetic data, CODE-LOCKed and logged. 3. A review packet goes to Overseer 3; Overseer 3 and Lead Brain each file a CLEARED row. 4. Only then `train`, then ONE `holdout`. Any change to this file is a new dated file, hashed and logged before the affected number exists.
