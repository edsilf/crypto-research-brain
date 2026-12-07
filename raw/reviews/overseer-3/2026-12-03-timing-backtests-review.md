# Overseer review: Backtester results for the Batch 1 timing ideas

- Reviewer: Crypto Overseer 3 (risk)
- Date: 2026-12-03 (America/Denver, MST)
- Scope: `<brain-root>/backtests/2026-12-03-{time-of-day, macro-fomc-cpi-nfp, funding-rate-windows, quiet-vol-breakout}`, plus `COST-RULE-2026-12-03-2220.md`, `PREREG-LOG.md`, Amendments 1 and 2, and `debug_placeholder_cost/`.
- Method: I re-ran the code and compared against `results.json`. I reimplemented the headline numbers independently. I read the cost, selection and split code. I did not read other overseers' reviews.
- Overall verdict: **REJECT for money on all four. The four FAIL results are accepted as valid, with the caveats in section 3.** No path to paper trading, small size or the Owner's approval exists for any of these four.

## 1. Verdict per strategy

| Strategy | Money verdict | Is the FAIL valid evidence? | Context-only use that survives |
|---|---|---|---|
| Time-of-day (UTC windows; BTC A_utc14 primary) | REJECT | Yes. Mechanics verified. The hourly gross edge is 0 to 5 bps against a 70 bps floor, and it also fails at the 14 bps sensitivity. | None for entries. |
| Macro FOMC/CPI/NFP, directional fade | REJECT | Mechanics yes. Informative about profitability only weakly (n=7 holdout; the design has no passing path). | The volatility spike from t to t+60m as a **risk filter** (SHRINK, see below). |
| Funding bottom-decile, long spot 24h | REJECT | Yes. Reproduced exactly. The gross edge decays: +31.1 bps (fit) to +2.9 (2026) to -75.6 (2026-09 on). | Hyperliquid/Kraken funding as an info-only input. The Owner buys spot manually on a spot venue (per owner), so no perps. |
| Quiet-vol 4h breakout | REJECT | Yes as "net negative and n < 100". It is under-powered, so it is **unproven, not disproven**. | None. |
| Macro avoid-window (derived from 2A) | SHRINK, not a trade | n/a (a risk filter, not a strategy) | Block new entries from 30 min before to 4h after FOMC, and from 30 min before to 60 min after CPI/NFP. This is my Batch 1 rule and it is stricter than the data. |

Note on the avoid-window: 2A supports elevated volatility only for t to t+60m. 2B (does avoiding entries reduce stop-outs?) is inconclusive, with a CI that includes 0. Overseers may only tighten, so I keep the stricter Batch 1 window as a precaution. I do not claim the data prove it.

## 2. Verification log

### 2.1 Re-runs
All four `run_backtest.py` files were re-run in a scratch copy at `/tmp/ov3/`.
- Time-of-day, macro and funding: `results.json` matches the original exactly.
- Quiet-vol: one difference, `holm_four_tests`. The scratch copy lacked the sibling funding `results.json` that the block reads, so this is a copy artifact and not a discrepancy.

### 2.2 Independent reimplementation
I did not reuse the Backtester's functions. Results match to the printed precision.

| Check | My result | Backtester |
|---|---|---|
| Time-of-day BTC A_utc14 holdout | n 337, gross -0.06 bps, net -70.06, t -18.58 | same |
| Funding Hyperliquid BTC, hourly, 180d strictly-prior mid-rank, bottom decile, entry T+2h, 24h non-overlapping blocks | fit n 201 (gross +31.1, net -38.9, t -2.04); holdout n 119 (gross +2.9, net -67.1, t -3.09); 2026-09+ n 30 (gross -75.6, net -145.6) | same |
| Quiet-vol BTC L=20 | dev n 33 (gross 147.3, net 77.3, t 0.86); holdout n 18 (gross -58.0, net -128.0, t -2.09, gross t -0.95) | same |
| Quiet-vol ETH L=10 | dev n 46 (net 1.2); holdout n 22 (gross 53.6, net -16.4, t -0.25, gross t 0.82) | same |
| Macro 2A holdout vs control ratios, BTC [t,t+30m] | FOMC 2.49, CPI 3.27, NFP 2.35 (2020-2025); 2026: FOMC 2.00, CPI 2.14, NFP 2.42 | same |
| Macro 2C sign-switch fractions and p-values | exact binomial recompute | same |
| DSR/PBO (funding) | DSR 1.8e-8, PBO 0.398, n_trials 128, gates G1..G5 all false | same |

The pooled 2A ratio from my unclustered check was 2.76 against the Backtester's 2.73. The difference is the 4 clustered events the Backtester excludes.

### 2.3 Cost application
The cost rule is applied correctly and was never lowered.
- Formula in `bt_stats.py`: BUS = max(4.0 + p90 spread + 2 x p90 slippage per side at $10k, 70) bps. KT1 = max(160.0 + same measurement, 70) bps. The measurement is Kraken BTC 1.949 bps spread plus 2 x 1.504 bps slippage, which is about 4.96 bps.
- The floor binds on BUS, so BUS = 70.00 bps round trip for both BTC and ETH.
- `bt_stats.py` is byte-identical in all four folders. `cost_model.json` is identical in all four (sha256 ff778816...). The cost rule file hash matches the `PREREG-LOG.md` row (sha256 924edd28...4b6b).
- **No double counting.** Net minus gross is exactly 70.0 per trade in every table I checked.
  - Time-of-day: gross -0.06, net -70.06.
  - Funding: +2.9 to -67.1.
  - Quiet-vol: -58.0 to -128.0.
  - Macro fade: +6.4 to -63.6.
  - B_vojtko 2h: -1.16 to -71.16.
- The 2x hurdle (G5) is applied (BUS2x 140 bps). It is reported separately and fails.
- Sensitivity rows (Binance.US Advanced 14 bps, Kraken maker/mixed, Coinbase Intro) are labelled never-pass/fail and do not decide anything.
- **A FAIL from a cost bug is ruled out.** The FAILs also survive the 14 bps sensitivity:
  - Time-of-day: gross is about 0.
  - Quiet-vol BTC holdout at 14 bps: net -72.0 (t -1.17).
  - Funding at 14 bps: about -11 bps net (2.9 - 14), still negative. Gross t is 0.13.
- Residual cost-input gaps. None changes a verdict, because the floor binds:
  1. The Binance.US 4 bps round-trip fee, the Kraken T1 1.60% round trip and the Coinbase Intro 1.80% are taken from the cost model. I did not verify them against official fee pages.
  2. Spread and slippage come from 20 snapshots, 5s apart (about 100s), measured 2026-12-03 22:18 MST. That is a single off-peak moment on the Kraken book. It is a proxy for the Binance.US book and does not describe the hourly or event-minute spread.
  3. The hourly spread profile was not measured, as the Backtester says. `spread_logger.py` is accumulating it.

### 2.4 Holdout separation and lookahead
- **Quiet-vol and funding signals use only strictly prior data.** Quiet-vol rank is against the prior 2,190 four-hour bars (>= 500 valid). Funding rank is against the prior 180 days, with a 2h entry lag. Breakouts are read at the close of bar t and entered at the open of t+1. Exits are at the next-bar open.
- **Parameters are fit on the development window only.** Quiet-vol chooses L on the first 70%. Funding Test 3 uses a locked rule (L=180, q=10) with no tuning on the holdout.
- **The holdout is not clean.**
  - The legacy v0 holdout was evaluated more than once (Amendment 1 discloses this).
  - Time-of-day and funding preregistrations are RETROACTIVE (`PREREG-LOG.md`, 22:10 MST for time-of-day).
  - The macro and quiet-vol plans were logged before results.
- Time-of-day and funding cells are fixed rules, so the contamination cannot create a false FAIL.
- **Funding: the 2026 holdout lies inside the source paper's own sample.** The only post-publication window is 2026-09 on, n=30, with gross -75.6 bps. That does not support persistence.
- **Quiet-vol: the `debug_placeholder_cost/` folder is mislabeled.** `results_run2.*` (22:27:19) is not a placeholder-cost run. It was produced after `cost_model.json` (22:26:05), and it differs from the final `results.json` (22:28:23) only near the end of the file (the Holm-over-4 block, which reads the funding results). The folder name implies a placeholder, but the content is a real-cost run. The quiet-vol amendment text does not name this run. The quiet-vol holdout was therefore seen at least twice. The rules did not change between runs.
- Data venue: Coinbase candles stand in for Binance.US, and Kraken/Coinbase books stand in for Binance.US costs. Hyperliquid funding is an input only. All tradable legs are spot. The Owner cannot trade perps on Hyperliquid, and none of the tests rely on it.

### 2.5 Multiple testing
- Time-of-day: 56 specs, n_trials 264. Funding: n_trials 128. Macro: 44. Quiet-vol: 24.
- DSR is about 0 everywhere. PBO is 0.00 (time-of-day) and 0.40 (funding).
- The correction was applied. No cell clears even before correction.

### 2.6 Time-of-day: the A_utc21 to A_utc14 switch (forking paths)
- Amendment 1 sets the primary to the family-A cell with the highest **fit net t**. After the 70 bps floor, that ranking is driven by variance rather than edge.
  - Hour 14 is selected because its SD is larger. Its fit gross is -1.12 bps.
  - UTC21 has the best fit **gross** (+5.15 bps, t 3.63) but a holdout gross of only +0.88 bps.
- The switch followed the rule. It is still arbitrary: net t under a constant cost ranks hours by noise.
- Verdict impact: none. Every cell fails: 0 of 48 pass, and the best gross hour is +0.88 bps in the holdout.
- Defect: the selection-aware gates G1 and G3 for BTC refer to the best-gross-t hour (UTC21). They do not refer to the reported A_utc14 primary. Report them against the cell they gate.
- D_wdMon holdout gross +52.27 bps (n=48), net -17.73 at the floor. It is exploratory, so I treat it as noise. It would need its own preregistration.

### 2.7 Macro event study and the 2C "persistence" result
- Holdout fade n=7 (BTC net -63.6, t -2.21; ETH -65.8, t -2.28). Seven events cannot power a test, and the design has no passing path (n < 100 by construction). The FAIL is valid but says little about profitability.
- 2C sign-switch fractions are reproduced exactly: ETH 0.255 (p 0.0011) at 1h, and 0.43 (BTC) / 0.34 (ETH) at 4h.
- **2C is context only, not an edge.** The cumulative return from t includes the first 5 minutes. Its signed size (about 59-83 bps) is roughly the mean absolute 5-minute move (69.4 bps BTC, 88.5 bps ETH), so a low sign-switch fraction follows from the construction. Continuation after the reaction (return from t+5m) is null or negative. The regression slope of post-reaction on initial move is -0.142 (BTC, t -0.29) and -0.483 (ETH, t -0.58).
- A valid follow-up test needs all of the following:
  1. A tradable entry at t+5m or later on a Binance.US-executable venue (spot only; a long entry needs a signal for that side).
  2. Returns measured from that entry, not from t.
  3. A non-mechanical null (random-sign or matched-control entries).
  4. n >= 100 events (pooling 2020-2026 gives 218) with the rule fixed before the result is seen.
  5. The full cost floor, the 2x hurdle and a fresh preregistration.
  6. At least 30 days of paper afterward, per the pipeline.
- The vol multiplier in 2A is the only part that survives. Pooled BTC [t,t+30m] is 2.73x (2020-2025) and 2.22x (2026, CI 1.44 to 3.16). It fades by t+60m (pooled holdout 0.80). For FOMC, [t+60m,t+4h] was 1.90x historically and 1.06x in 2026 (n=7).
- 2B (a no-entry window in the [t,t+60m] dummy process): the difference is -19.8 bps [-61.9, 23.6] for BTC. The CI includes zero, so no demonstrated benefit.

### 2.8 Dec 9 FOMC time and paper-only live OOS
- The Fed calendar JSON (checked earlier in Batch 1) gives the Dec 9, 2026 statement at 2:00 p.m. ET (press conference 2:30 p.m. ET). That is 12:00 MST (12:30 MST for the press conference) and 19:00 UTC.
- `events.csv` still labels this row "14:00 ET is the convention, unverified". Update it to verified.
- BLS dates are confirmed from the cached BLS 2026 schedule:
  - NFP: Fri Dec 4, 08:30 ET = 06:30 MST.
  - CPI: Thu Dec 10, 08:30 ET = 06:30 MST.
- `live_event_check.py` is **record-only**. It fetches public Coinbase 1-minute candles. It writes `live_log.md` and `results.json['live_events']`. It has no order code, no keys and no sizing. It is paper-only in the sense that it trades nothing. The header says "no trade, no rule, no sizing".
- Live OOS has n=3 hit/miss checks and no pass test. It cannot validate or loosen anything. `live_log.md` does not exist yet, which is expected before the first event.
- The R prediction (reversal after t+5m) has a historical base rate near 0.5, so a hit rate from 3 events carries no information.

## 3. Caveats on accepting the FAILs

- **Time-of-day net t (-18.6) is dominated by the constant 70 bps cost.** Gross t and the 14 bps sensitivity are the informative numbers. Both say there is no usable hourly edge.
- **Macro is a FAIL by construction.** Accept it as "no deployable rule", not as "the effect is absent".
- **Quiet-vol FAILs on sample count (n=18, n=22) and on sign.** ETH holdout gross is +53.6 bps with gross t 0.82, so a small positive gross cannot be excluded. It is unproven. The not-quiet control is also negative (BTC net -85.6), and the placebo p is 0.782. There is no basis for money.
- **Funding's gross edge decays** across the three windows (+31.1, +2.9, -75.6 bps).
- The holdouts are not clean (section 2.4). That affects only how much weight a future PASS would get, and not the FAILs.

## 4. Fixes requested (all tighten, none loosen)

1. Rename or relabel `quiet-vol-breakout/debug_placeholder_cost/` and add a line to the quiet-vol amendment/README that the holdout was viewed in `results_run2` (22:27:19 MST) and again in the final run (22:28:23 MST), with the same rules.
2. Time-of-day: fix the primary-selection rule so it does not rank by net t under a constant cost. Rank by gross t (or by gross effect above the fee) and register it before any new run. Report G1 and G3 against the reported primary cell. Add a note that UTC21 is the best-gross hour and that its holdout gross is +0.88 bps.
3. Verify the fee inputs (Binance.US, Kraken Pro tier 1, Coinbase Advanced Intro) against official fee pages and record the page and date in `cost_model.json`. Verdicts do not depend on them while the floor binds.
4. Measure the hourly spread profile (`spread_log.csv` is accumulating) and the event-minute spread at NFP/FOMC/CPI. Do not use any measured all-in below the floor.
5. Macro: reword the verdict to "no passing path / uninformative on profitability". Label the 2C result as context only, with the mechanical-construction explanation above. Update the FOMC row in `events.csv` to verified.
6. Quiet-vol: mark the status as "insufficient sample (unproven)". Any retest must use a fresh preregistration, at least 100 trades (pool assets or timeframes) and forward data only. The 2026 holdout is burned for this family.
7. Funding: keep Hyperliquid/Kraken funding labelled info-only (no perps for the Owner). A retest should use post-2026-08 data only, with the cost floor and 2x hurdle.
8. Live OOS (NFP 2026-12-04 06:30 MST, FOMC 2026-12-09 12:00 MST, CPI 2026-12-10 06:30 MST): keep `live_event_check.py` record-only. Run it after t+4h31m. Do not use the 3 events as evidence to relax any gate.
9. Keep the cost floor (CEX max(all-in, 0.70% RT) plus the 2x hurdle) unchanged for all follow-up work.
