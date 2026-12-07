---
reviewer: Crypto Overseer 2
date: 2026-12-03
review_of: Timing-batch backtests (Crypto Backtester; all four reported FAIL)
inputs:
  - <brain-root>/backtests/2026-12-03-time-of-day/ (results.md, results.json, test_plan.md, amendments 2215 and 2225, Coinbase 1h candles)
  - <brain-root>/backtests/2026-12-03-macro-fomc-cpi-nfp/ (results.md, results.json, amendments, live_event_check.py)
  - <brain-root>/backtests/2026-12-03-funding-rate-windows/ (results.md, results.json, amendments)
  - <brain-root>/backtests/2026-12-03-quiet-vol-breakout/ (results.md, results.json, test_plan.md, amendment 2225)
  - <brain-root>/backtests/COST-RULE-2026-12-03-2220.md
  - <brain-root>/backtests/test_plan-amendment-20261203-2225-COST-RULE.md
  - <brain-root>/backtests/PREREG-LOG.md
  - <brain-root>/backtests/LEDGER.md
independence: verdict formed without reading any other overseer's review or transcript of these backtests. Only overseer-2/ was listed or written under reviews/.
ignored: debug_placeholder_cost/ (not results, per brief and Amendment 2).
reproduction: algebra on results.json (net = gross − 70 bps; t = mean / (sd/√n)) plus a direct recompute of ToD A_utc14/A_utc21 gross means from data/coinbase_BTC-USD_1h.csv; exact binomial p for 12/47 and 14/47 (no scipy; two-sided sum of probabilities ≤ observed). Scripts were not re-run end-to-end.
---

# Overall verdict

**All four entry strategies FAIL and are REJECT as trades. The FAILs hold at the looser adopted Advanced defaults (BTC/ETH 0.14% RT), because gross edges are a few basis points or less, and sometimes negative. The only thing that stays is the macro no-entry veto (tighten-only), informed by 2A volatility multipliers, not by the fade rule.**

- Headline numbers in results.md/results.json match the ledger and reproduce from the files (details below). No numeric mismatch that changes a verdict.
- The 0.70% RT floor is much tighter than measured BUS all-in (BTC 8.96 bps, ETH 6.60 bps) and than the adopted 14 bps default. Tighten-only is fine. It is inconsistent with Amendment 1 ("the old 0.70% default is not used") and it flipped the ToD primary from A_utc21 to A_utc14. That switch does not matter here: nothing passed at either cost.
- Holdout contamination is real for time-of-day and funding (v0 results were seen; v1 was also run on a placeholder cost model before Amendment 2). It does not rescue a FAIL. It would bar a later PASS on the same 2026 window.
- Amendment 2 hashes were logged before the reported reruns (sha256 values match the files). Time-of-day and funding original plans are marked RETROACTIVE in PREREG-LOG.md.

# Per-strategy verdict table

Costs used for pass/fail: BUS = 70.00 bps RT (the 0.70% floor; measured fee+p90 spread+2×p90 slippage at $10k on the Kraken book was 8.96 bps BTC and 6.60 bps ETH). KT1 = 164.96 bps BTC / 162.60 bps ETH. 2x hurdle on top. Sensitivity S_BA14 = 14.00 bps, never pass/fail. Prices are Coinbase Exchange (proxy); no Binance data. Runs recorded 2026-12-04 05:27–05:28 UTC (2026-12-03 22:27–22:28 America/Denver).

| # | Strategy | Verdict | Main reason |
|---|---|---|---|
| 1 | Time-of-day / weekday direction (primary A_utc14, also Vojtko 21–23 UTC and 24 NY-hour cells) | **REJECT** (entry). Activity calendar from the research review is unchanged and was not the pass/fail claim here. | BTC holdout n=337, gross −0.06 bps, BUS net −70.06 bps, t=−18.58. 0/48 family-A+C cells pass on BUS. Vojtko B holdout gross −1.16 bps, net −71.16, t=−21.80. At 14 bps, A_utc14 holdout net is still −14.06 bps, t=−3.73. The largest holdout gross I read in family A or C is 7.5 bps (ETH A_utc19), which is still below 14 bps. |
| 2 | Macro: 2C FOMC fade (enter t+6m, exit t+246m, opposite the 5-minute reaction) | **REJECT** as an entry. Keep exploratory. | Holdout n=7 (bar is n≥100). BTC BUS gross +6.4 bps, net −63.6 bps, t=−2.21. ETH net −65.8, t=−2.28. All gates false. Residual-on-initial regression is insignificant (BTC slope −0.105, t=−0.23, n=54). |
| 2A | Macro volatility multipliers vs matched controls | **ACCEPT as a no-entry risk rule only** (tighten; no new entries around the print). Does not authorize a window length, a size-up, or a wider stop. | Description-sample 30-minute multipliers are about 2–3× (BTC FOMC 2.49 [1.88, 3.17] n=47; CPI 3.27 [2.24, 4.58] n=71; NFP 2.35 [1.87, 2.91] n=71; pooled 2.73 [2.24, 3.30] n=185). 2026 holdout pooled 30-minute CI excludes 1 (BTC 2.22 [1.44, 3.16] n=29); FOMC alone includes 1 (n=7). After t+60m the substitute window's holdout CI includes 1. Event-minute spread is not measured, so 2B cannot pass (event-minus-control net CI includes 0). |
| 2C-primary | Sign-switch / "persistence" (fraction of FOMC events with sign(ret(t, t+Nh)) ≠ sign(r5)) | **REJECT** as a signal. Stays exploratory. | ETH 2020–2025 1h: 12/47 = 0.255, binomial p=0.0011 (reproduced 0.0010885), permutation p=0.002. This is the initial move still being in the 1-hour cumulative return, which the file itself calls "partly mechanical." By 4 hours BTC is 20/47 = 0.426, p=0.382 (no difference from 0.5). 2026 n=7 has no power. A fade trade is the opposite bet and lost after costs. |
| 3 | Funding-extreme 24h spot long (Hyperliquid BTC, locked Test 3 rule) and RohOnChain (a) fade | **REJECT** | Holdout n=119, gross +2.88 bps, BUS net −67.12 bps, t=−3.09, DSR 1.79e-08 (ledger 0.0000), PBO 0.398, n_trials=128, placebo p=0.244. All four dataset/asset BUS holdouts fail (ETH gross +7.07, net −62.93, t=−2.21, n=114; Kraken BTC gross −2.05). At 14 bps the Hyperliquid BTC holdout is still net −11.12 bps, t=−0.51; even the fit period only reaches net +17.15 bps, t=0.90. RohOnChain tuned tails also fail (best long q=1% holdout gross −18.9 bps). Not executable as funding capture on Binance.US spot in any case. |
| 4 | Quiet-vol 4h breakout, long-only (BTC L=20, ETH L=10) | **REJECT** | Holdout n=18 BTC, gross −58.0 bps, BUS net −128.0 bps, t=−2.09. ETH n=22, gross +53.6, net −16.4, t=−0.25. Both below 100 trades ("insufficient sample" = FAIL per the plan). Quiet-minus-control CIs include 0. At 14 bps: BTC holdout net −72.0, t=−1.17; ETH +39.6, t=0.60 — still short of n and t. |

# Reproduction and number check

All checked headlines match results.json, results.md and LEDGER.md. Algebra on the json matches to machine precision. Candle recomputes match the ToD table.

| Claim | File | Independent check | Result |
|---|---|---|---|
| ToD BTC A_utc14 holdout n=337, net −70.1 bps, t −18.6 | results.json `rows.BUS.holdout`: n=337, mean_net=−70.0567, mean_gross=−0.0567, t=−18.5846 | net = gross − 70 exactly; t = mean/(sd/√n) differs by 3.6e-15; 337 = calendar days 2026-01-01..2026-12-03 inclusive; candle file, entry at 14:00 UTC open, exit at 15:00 UTC open, same window: n=337, gross −0.056728721760075325 | Match |
| 0/48 cells pass | `assets.*.cells_passing.BUS = 0`; family A tables 24/24 FAIL each asset | Family C BUS tables: 24/24 FAIL BTC and ETH | Match (48 = 24 UTC + 24 NY, BUS) |
| Primary A_utc14 by fit net t | results.md: "highest fit net t in family A"; BTC fit t=−40.21 vs A_utc21 −45.77 | From the BUS family-A table, A_utc14 has the highest (least negative) fit net t. A_utc21 has the highest fit *gross* (BTC +5.146 bps from candles; table −64.85 + 70 = 5.15). G1 "observed max t 3.63" equals A_utc21's fit gross t (5.146 / (64.85/45.77) ≈ 3.63) | Match; see primary-switch note |
| FOMC fade holdout n=7, net −63.6 | `by_asset_row.BTC\|BUS.holdout`: n=7, gross=6.426, net=−63.574, t=−2.212 | net = gross − 70; t from sd=76.049 reproduces exactly | Match |
| 2C ETH 1h 0.255, p=0.0011 | results.md: 12/47, binomial p=0.001 | Two-sided exact binomial vs 0.5: p=0.0010885 (rounds to 0.0011). BTC 14/47 p=0.0079427 (file 0.0079 / 0.008) | Match |
| Funding holdout n=119, net −67.1, t −3.09, DSR~0, PBO 0.40 | json: n=119, gross=2.878, net=−67.122, t=−3.089, dsr=1.792e-08, pbo=0.39837, n_trials=128 | net = gross − 70; t reproduces exactly | Match (PBO "0.40" is rounding) |
| Quiet-vol holdout n=18, net −128.0 | json: n=18, gross=−58.016, net=−128.016, t=−2.086 | net = gross − 70; t reproduces exactly | Match |

No reproduction mismatch.

# Primary switch (A_utc21 → A_utc14)

Amendment 1 pre-declared the headline candidate as "the family-A UTC cell with the highest FIT-period net t." Under the 70 bps floor that rule picks A_utc14, the noisiest loser (fit net −71.12, t=−40.21), not the best fit mean. A_utc21 has the best fit gross (+5.15 bps, t_gross ≈ 3.63) and a better fit net mean (−64.85). Subtracting a large constant cost inflates |t| more for low-variance hours, so net-t ranking flips.

At the adopted 14 bps default the ranking flips back: implied fit net t is about −8.55 for A_utc14 (matches S_BA14) and about −6.24 for A_utc21, so A_utc21 would be the primary. The switch is a cost-floor artifact, not a holdout-tuned rule change. It would matter only if a cell had passed. None did, at 70 bps or at 14 bps. The Backtester should still say this in results.md and should not use net t under a flat floor to pick a "winner" among losing cells.

# Holdout contamination and pre-registration

**What Amendment 1 actually says** (time-of-day and funding, word-for-word on the disclosure line): results of the earlier 70/30, 10 bps + 5 bps plan "were computed before this amendment was written (files kept as `results_v0_legacy.*`); they were seen, so the 2026 holdout in this amendment overlaps the legacy holdout that was viewed." It does not use the phrase "evaluated more than once during bug fixes." The v0 files exist in the time-of-day and funding folders.

**Amendment 2** (hashed 22:21 MST, sha256 values below, before the reported 22:27–22:28 MST reruns): v1 scripts for time-of-day, funding and macro were run in development with a placeholder cost model (FAKE: fee + 0.3 bps); those outputs were moved to `debug_placeholder_cost/` and are not results; "no rule or parameter was changed after seeing them (other than formatting/column fixes)." The Amendment 1 legacy-v0 disclosure "still applies."

Together, the 2026 holdout for time-of-day and funding was viewed at least twice before the reported run (v0, then placeholder v1). Macro and quiet-vol have no `results_v0_legacy.*`. Macro's Amendment 1 nonetheless copies the same v0 disclosure; that sentence is false for macro (PREREG-LOG.md says the original macro plan was logged before any macro results existed). Quiet-vol's `test_plan.md` copies the same false v0 sentence. Quiet-vol does have `debug_placeholder_cost/results_run2.*`.

**RETROACTIVE plans:** PREREG-LOG.md marks the original time-of-day and funding `test_plan.md` hashes as retroactive (v0 already computed, 21:55–22:05 MST). Macro original plan and quiet-vol original plan were hashed before results. Amendment 2 hashes, verified on disk:

- time-of-day `test_plan-amendment-20261203-2225.md`: e0edf041103521196b96f6df55099ab42851d5f6f4a10877675a67d4d31075e5
- quiet-vol same file contents and **the same sha256** (the quiet-vol amendment 2 is a copy of the time-of-day cost amendment, including the sentence about "v1 scripts for time-of-day, funding and macro")
- funding: 723dae82e28bc534a31cd27cdf2c27c50711df1215fcada7ad20eae27c185f64
- macro: 472e0542bfe62e74798426ac8ad0fa0a6c6142a5683d5eeb61d9d3d668b30f2e
- COST-RULE-2026-12-03-2220.md: 924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b

Contamination does not change these FAILs. It would prevent treating a later PASS on the same 2026 (or 70/30) window as a clean holdout. A new unseen window would be required.

# 2C "persistence": lookahead and mechanical bias

No lookahead in the definition: r5 = ret(t, t+5m) and the N-hour return are both measured from the release time, on FOMC statements only, description sample 2020–2025 vs holdout 2026. The prior-day / same-day funding split issue from the research review does not apply here.

There is a mechanical bias, and the file states it: "The N-hour return includes the initial move, so low fractions at 1h are partly mechanical." Sign agreement between a 5-minute move and a 1-hour cumulative move that contains it is not evidence of a fade, and it is not a trade. The Bonferroni threshold they give (0.05/8 = 0.00625) is met by ETH 1h (p=0.0011) and not by BTC 1h (p=0.0079). At the 4-hour horizon the BTC fraction is 0.426 (p=0.382). The supplement that is an actual trade (fade the 5-minute move from t+6m to t+246m) has a small positive gross and a large negative net, with n=7 in holdout. Keep 2C exploratory; do not promote "persistence" to a rule.

# Live OOS checks (NFP Dec 4, FOMC Dec 9, CPI Dec 10)

Properly pre-registered in Amendment 1 (logged 2026-12-03 22:10 MST, hash 07419490…, "logged before the v1 test code ran") and implemented in `live_event_check.py`. Frozen times match the earlier research review and the BLS/Fed calendars used there:

- NFP Friday 2026-12-04 08:30 ET (13:30 UTC, 06:30 America/Denver)
- FOMC statement Wednesday 2026-12-09 14:00 ET (19:00 UTC, 12:00 America/Denver) — still pattern-based; the script and the results.md both say to use the official time if it differs and footnote it
- CPI Thursday 2026-12-10 08:30 ET (13:30 UTC, 06:30 America/Denver)

Predictions V (event |ret30| > mean of four same-weekday controls) and R (FOMC 2C sign flip; also logged for NFP/CPI) are binary hit/miss, n=3, no pass test. Protocol is measurement only: no trade, no sizing, no directional rule.

The check has not been run: `results.json` has no `live_events` key, and `live_log.md` does not exist. As of this review (2026-12-03 evening America/Denver) NFP has not printed, so that is correct.

Two process issues, neither of which is a peek so far:

1. The script appends into `results.json` after the hashed backtest run. That mutates the result artifact. Score into `live_log.md` (and optionally a side file), not into `results.json`.
2. An early run before t+4h31m will still score V and write it. Wait until t+4h31m before running, and confirm the FOMC clock from the Fed release page first.

# Cost rule vs adopted defaults

The reported runs follow COST-RULE-2026-12-03-2220.md and Amendment 2: pass/fail = max(taker both legs + measured p90 spread + 2×p90 per-side slippage at $10k, 0.70% RT), plus the 2x hurdle; S_BA14 0.14% RT is sensitivity only. Binance.US simple Buy/Convert remains null.

Inconsistency to record, not a reason to loosen a FAIL:

- Measured BUS all-in on the snapshot is 8.96 bps (BTC) and 6.60 bps (ETH), then the 70 bps floor binds.
- The adopted Advanced defaults I have been using (BTC/ETH 0.14% RT, SOL 0.18% RT, with a 2x hurdle) sit between the measurement and the floor. The files label 0.14% as "below the floor, so a loosening shown only as sensitivity," which is accurate.
- Amendment 1 said the old 0.70% default is not used; Amendment 2 reinstated it as a floor. That is a documented rule change, hashed before the reruns.
- Tighten-only relative to 14 bps is acceptable. Headlines should keep showing the 14 bps net next to the 70 bps net so the FAIL is not mistaken for a floor-only result. Every entry strategy here also fails at 14 bps (ToD and funding on net mean and t; macro and quiet-vol also on n).

# Conditions before anything advances

Path to live is unchanged: backtest → 30 days paper → small size → the Owner's approval. Nothing in this batch is at the backtest-pass stage.

1. No time-of-day, funding, quiet-vol, or FOMC-fade entry goes to paper.
2. The scheduled-event no-entry window stays as a tighten-only risk rule (no new entries; do not widen stops; do not size up). Live measurement of Dec 4 / Dec 9 / Dec 10 is the next useful step, scored after t+4h31m, not as a trade.
3. Unlock and listing vetoes from the Batch 01 research review are untouched by these tests.
4. Existing limits unchanged: 0.5% risk per trade, 1x max exposure, reward:risk ≥ 1.5, 2% daily loss stop, max 5 open positions, a stop with every buy.
5. If any of these ideas is ever retested for a PASS, it needs a holdout that has not already been viewed (after 2026-12-03), 100+ trades, t>3 net of the binding cost and of the 2x hurdle, and the 14 bps sensitivity reported beside it.

# Open questions / required fixes for the Backtester

1. **State the A_utc21 → A_utc14 switch in results.md.** Rank on fit gross t (or pre-declare the cell) when a flat cost floor is large relative to the gross edge. Do not pick a "primary" by least-negative net t among cells that all fail.
2. **Remove or amend the copied v0-legacy disclosure** on macro Amendment 1 and quiet-vol `test_plan.md` (no such files exist there). Do not edit the hashed files; use a dated amendment. Quiet-vol Amendment 2 should not be a byte-for-byte copy of the time-of-day amendment.
3. **Live scorer:** write to `live_log.md` (or a side json), not `results.json`. Run only after t+4h31m. Confirm the Dec 9 FOMC clock from the Fed release page and footnote any change.
4. **Put S_BA14 (14 bps) net and t in the headline rows**, not only in the sensitivity block, so a reader can see that the FAIL is not an artifact of the 70 bps floor.
5. **Any later retest** of time-of-day or funding must use a new unseen holdout. The 2026 window has been viewed in v0 and in placeholder v1.
6. **2C:** if reported again, add the residual sign test sign(ret(t+5m, t+Nh)) vs sign(r5), so the mechanical overlap is not the headline. Keep it exploratory.

# Short note for Lead Brain (CFO)

The Backtester's four FAILs check out. I reproduced the headline nets, t-stats and the 12/47 sign-switch p-value from the files; the time-of-day 14:00 and 21:00 UTC gross means also match a direct pass over the Coinbase hour candles. Gross edges are about zero to a few basis points, so the strategies still fail at the 0.14% Advanced cost, not only at the 0.70% floor. The switch of the time-of-day headline from the 21:00 UTC hour to 14:00 UTC is a cost-floor ranking artifact and does not change the outcome: 0 of 48 hour cells passed. The FOMC "persistence" figure is partly mechanical and is not a trade; the fade rule lost money after costs with only seven holdout events. What remains is the tighten-only no-entry window around the jobs report (Dec 4, 08:30 ET / 06:30 Denver), the Dec 9 FOMC (14:00 ET / 12:00 Denver, still to be confirmed on the Fed page), and CPI (Dec 10, 08:30 ET / 06:30 Denver).
