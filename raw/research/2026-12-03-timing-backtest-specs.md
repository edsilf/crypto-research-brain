# Pre-registered backtest specs: Batch 01 timing ideas

- **Date:** 2026-12-03
- **Status:** revised-after-overseer-review (pre-registered before looking at results)
- **Author:** Crypto Researcher (for the Owner)
- **For:** Backtester. Do not run, and do not peek at results, until this file is treated as locked.
- **Scope:** three tests only: (1) hour-of-day / weekday *direction*, (2) scheduled macro event windows, including the live Dec 4 NFP, Dec 9 FOMC and Dec 10 CPI, (3) funding extremes (research only).
- **Not in this file:** ETF-flow leading rules, CME-gap fill, Korean-listing entries, unlock shorts. Those stay rejected or veto-only. A New York-clock *activity* calendar (volume/volatility, not direction) may be estimated as a side output of Test 1 but is not a buy signal.

These specs were written after the overseer reviews and before any of these tests are run. Fit-period statistics must not be used to change the rule, the windows, or the pass line.

## Standing constraints (apply to every spec)

1. **Venue and instrument.** Primary prices: Binance.US spot, BTC and ETH first, run and reported separately. Binance / Bitstamp / Coinbase / Kraken results are not substitutes; they may be shown only as a robustness appendix. Evidence in the research notes is BTC-centric and does not extend to memecoins or unlisted alts. If a symbol is not TRADING on Binance.US, it is out of the test.
2. **Fee and spread model (locked).** Use Binance.US Advanced Spot published rates as of 2026-12-03, from https://www.binance.us/fees: **0% maker and 0.02% taker on all pairs other than Tier 0** (Tier 0 is currently BNB/USD, 0% / 0.01%). The 0.02% taker rate falls to 0.01% at $500 million of 30-day volume; unless the Owner's actual 30-day volume is confirmed at or above that threshold, use 0.02% taker. Paying fees in BNB is a 5% discount; assume it is **off** unless confirmed. VIP 1 headline rates on the same page are 0% / 0.0190% on non-Tier-0 pairs with the BNB discount applied; still use 0% / 0.02% unless the Owner's tier is confirmed. **Buy/Sell/Convert (built-in spread) is out of scope.** Every fill is a taker fill unless the test is explicitly a rest-on-book limit that is only filled if the limit would have been touched; say which. Add a measured Bid-Ask half-spread by hour (Test 1) or by event window (Test 2), estimated from Binance.US book or trade data in a sample that does **not** include the holdout. A result reported without fees and spread is a fail, not a pass.
3. **No look-ahead.** Every input to a signal or split must be known at the entry timestamp. No same-day "up-day/down-day" labels, no same-day flow prints, no future funding interval, no in-sample window or threshold selection. F7 (Shek, s3.2) confirms that "the sign of the BTC daily return" on the event day is look-ahead; that paper's +3.62 pp gap and Sharpes are contaminated.
4. **Sample and significance (directional / alpha claims).** At least **100 independent** trades or events after any overlap filter, **t-statistic above 3 after costs**, and a confidence interval for the mean after-cost return that excludes zero. Independence: non-overlapping holding periods, or a block bootstrap that blocks by day (Test 1) or by event (Test 2/3).
5. **Holdout.** Fit (if any parameters are estimated) through 2025-12-31. Test 2026-01-01 onward, untouched. Additionally report a post-publication window when the data exist (for the 21-23 UTC idea, after 2023-06-30 is the first clean holdout vs Quantpedia; also report 2026-09-01 onward). Do not retune on the holdout.
6. **Multiple-testing correction.** 24 hours × 7 weekdays = 168 cells for Test 1, plus two assets. Use Bonferroni or Benjamini-Hochberg FDR at 5% across the pre-declared cell set. Do not add cells after seeing results. Test 2 pools FOMC, CPI and NFP unless a sub-type is pre-declared as exploratory (not for the pass line).
7. **Pipeline.** These specs are research. Nothing auto-advances to 30-day paper trading. Test 3 (funding) cannot enter paper trading without a new overseer review. Team limits if anything later reaches paper: 0.5% risk per trade, 1x max exposure, reward:risk at least 1.5, 2% daily loss stop, max 5 open positions, a stop with every buy. A restriction rule may only tighten those limits.

---

## Test 1 — Hour-of-day and weekday direction

**Question.** After costs, is there a directional edge in any pre-declared UTC hour, New York hour, or weekday on Binance.US BTC or ETH spot? The 21:00-23:00 UTC "buy at 21:00, sell at 23:00" rule is included as one pre-declared cell, not as a privileged discovery.

**Data.**
- Binance.US 1-hour (and, if needed to time 21:00/23:00 exactly, 1-minute) OHLCV for BTCUSD or BTCUSDT and ETHUSD or ETHUSDT, 2019-01-01 (or listing date) through the run date. Timestamp in UTC; also convert to America/New_York for the NY-hour view.
- Do not use the 28-day Coinbase S10 file as the test data; that file is a sanity check only (`batch-01-timing-data/`).

**Pre-declared rules (locked).**
- A. For each hour h = 0..23 UTC: long from the open of hour h to the open of hour h+1 (24 cells).
- B. The Vojtko rule: long 21:00-23:00 UTC only, every day (one cell). A weekday-conditioned version (Friday / Thursday / Saturday / Sunday only) is **exploratory** and cannot pass on its own, because those weekdays were selected after seeing Quantpedia's graphs.
- C. The same 24 cells in New York local time (DST-aware). A NY-hour result must survive splitting winter vs summer.
- D. Weekday open-to-close (Mon..Sun, NY or UTC calendar — declare UTC dates) as seven additional exploratory cells, not in the pass set.
- Signed-return profiles, volume and |return| by hour are side outputs (execution calendar), not pass/fail.

**Metric.** Mean return after fees and half-spread, annualized only as a supplement. Also: hit rate, max drawdown, number of round trips, Calmar. Two round trips a day for rule B must pay two taker fees plus two half-spreads unless a limit-fill rule is pre-declared.

**Split.** In-sample / fit through 2025-12-31; holdout 2026-01-01 onward. Also report 2023-07-01 onward as the first clean holdout vs the Quantpedia sample that ends 2023-06-30, and 2026-09-01 onward as a short post-publication window. Parameters: none for rules A and B (fixed clock). If a volatility or trend filter is tried, it is exploratory and must use only data known at 00:00 UTC that day (Quantpedia's 00:00 check), and it cannot move a fail to a pass.

**Success (pass line).** In the 2026 holdout, after costs, for a pre-declared cell: n ≥ 100 independent trades, t > 3, and the multiple-testing-adjusted p-value (across the 24 UTC cells, or across the 24 NY cells, run as two families) still significant at 5%. The result must also have the same sign in the 2023-07-01 to 2025-12-31 window. **Expected result, from the research notes, is a fail.** A fail means no directional entry from this idea. Side-output activity peaks do not constitute a pass.

**Costs.** As in Standing constraints. If hourly half-spreads cannot be measured on Binance.US, the test is incomplete (not a pass).

---

## Test 2 — Macro event windows (FOMC, CPI, NFP)

**Question.** (2A) By what multiplier do 30- and 60-minute absolute returns and spreads rise after scheduled US releases, versus same-weekday, same-clock-time controls? (2B, restriction rule) Does a no-new-entry window around the print reduce stop-outs, slippage, or loss per trade on a pre-declared dummy entry process? (2C, exploratory only, downgraded) Does the first FOMC 5-minute move switch sign over the next four hours more often than chance? 2C cannot pass the idea as a directional signal. M2's own 4h fraction (0.63 of N=30, about 19/30) is not distinguishable from a coin flip (two-sided binomial p ≈ 0.20, my calculation, not the paper's).

**Upcoming live events, pre-registered here (do not resize or add a directional rule after seeing them).**
- NFP (Employment Situation for November 2026): Friday 2026-12-04, 08:30 ET (06:30 Denver MST). Source: https://www.bls.gov/schedule/news_release/empsit.htm
- FOMC statement: Wednesday 2026-12-09, scheduled 2:00 p.m. ET (12:00 Denver MST); press conference scheduled 2:30 p.m. ET (12:30 Denver), from federalreserve.gov/json/calendar.json fetched 2026-12-03. Re-check the Fed release page on Dec 8. If the official statement time differs, use the official time and footnote the change; do not change the window length.
- CPI (November 2026): Thursday 2026-12-10, 08:30 ET (06:30 Denver MST). Source: https://www.bls.gov/schedule/news_release/cpi.htm

Record 5-minute, 30-minute and 60-minute signed and absolute returns, volume and a spread proxy on Binance.US BTC and ETH from t−60m to t+180m for each of these three events, versus the same clock window on the same weekday in the prior four non-event weeks. This is a pre-registered out-of-sample log, not a pass test by itself (n=3).

**Data.**
- Event list: FOMC statement times (Fed calendar / calendar.json / the statement page after the fact), CPI and NFP (BLS, 08:30 ET unless a specific release says otherwise), 2019-01-01 through the run date. Anchor to New York clock, not fixed UTC. Drop overlapping same-day CPI/FOMC/NFP from the pooled pass sample, or pre-declare a single "clustered event" tag and keep them out of the unclustered mean.
- Prices: Binance.US 1-minute BTC and ETH spot. Spreads: 1-minute bid/ask if available, otherwise high-low as a last-resort proxy (label it).

**Pre-declared windows.** t = official release timestamp. Measure |return| and signed return over [t, t+30m], [t, t+60m], [t−60m, t], and [t+60m, t+24h]. Control: the same clock window on the same weekday in non-event weeks (Bitcoin.com-style). Provisional no-new-entry window for 2B, until 2A replaces it: **t to t+60 minutes**. Do not widen stops in any simulation; stops stay where the dummy strategy placed them.

**Metric.**
- 2A: ratio of event-window mean |return| (and mean half-spread) to the control, with a block-bootstrap confidence interval by event. Report FOMC, CPI and NFP separately and pooled.
- 2B: a dummy, already-specified long-only process (for example: a daily 00:00 UTC BTC long with a pre-set stop, or whatever entry process the team already uses — the Backtester must name it before running). Compare stop-out rate, realized slippage, and after-cost loss per trade when new entries in [t, t+60m] are blocked vs not blocked, in the holdout. Report how many entries the rule blocks.
- 2C (exploratory, downgraded): for FOMC only, follow M2's documented method (s2.2.1, Table 1): take the initial 5-minute return after the statement; report the fraction of events where price has switched sign at t+1h, t+2h, t+3h and t+4h; test that fraction against 0.5 with a binomial or permutation test (M2 reported no significance test). Also report the sign-aligned cumulative path (multiply the path by −1 when the initial 5-min move is negative). The regression ret(t+5m, t+4h) on ret(t, t+5m) is a supplement only (that regression was my earlier design, not M2's table). Do not include CPI in 2C (M2: CPI days show no abnormal returns). Low power (~8 meetings/year; M2 had N=30 through 2022-11-14). This cannot pass a directional rule.

**Split.** Event-level: use 2019-2025 events as the description sample for 2A multipliers; hold out 2026 events, including the three live dates above. For 2B, evaluate only in 2026 (and, if n is small, state that the restriction rule is still provisional). Pooling FOMC, CPI and NFP is required to approach usable event counts; FOMC alone is about 8 per year and will not meet 100 events.

**Success.**
- 2A is a measurement, not an entry pass. A multiplier whose holdout CI excludes 1 can inform a tightening of the no-entry window; it does not authorize a trade.
- 2B passes as a *restriction* only if, in the holdout, the blocked-entry version shows a lower stop-out rate or lower after-cost loss per trade with a CI that excludes zero, and the report states how many entries were blocked. It must not increase size or loosen a stop.
- 2C has no pass line as a trade. Even a holdout fraction above 0.5 after costs does not promote the idea; it stays a log-only context line. M2 ended Nov 2022 and did not test significance.

**Costs.** Standing fee model, plus event-minute slippage (the first 1-5 minutes after the print). If event-minute spread cannot be measured, 2B cannot pass.

---

## Test 3 — Funding extremes (research only)

**Question.** After an extreme negative funding print, is the next 24-hour Binance.US *spot* return positive after costs? This is a replication of Memon et al. (F6), not a trade. The Owner has no perps on Binance.US, so the test cannot be promoted to paper trading without a new overseer review.

**Data.**
- Funding history for BTCUSDT and ETHUSDT perpetual contracts on a public venue (Binance USDⓈ-M preferred, because that is F6's venue), including the interval actually in force (8h / 4h / 1h). Use the interval in force at each timestamp (1h-at-cap since 2025-05-02; revert to 4h after 16 calm hourly cycles since 2026-01-02).
- Forward returns: Binance.US spot BTC/ETH, so the return series is the one the Owner could have held. Do not credit perp funding received or paid (he cannot collect it).
- Sample: 2019-09-10 (F6 start) or the Binance.US listing date, through the run date.

**Pre-declared event rule (no look-ahead).** At each settlement timestamp t, compute the current funding rate's mid-rank percentile in the preceding 180 calendar days of settlements for that contract, using only rates strictly before t. Extreme negative = bottom decile (F6). Do **not** split by whether the calendar day of t was an "up day" or "down day" as a primary or pass-line rule. F7 s3.2 now confirms that split is look-ahead: "For each event, I define market direction as the sign of the BTC daily return," with no lag. The +3.62 pp gap and the Sharpe 3.11 / 8–10 figures are look-ahead-contaminated and must not be used as expected-effect sizes or as a pass benchmark. An exploratory direction split, if run at all, must use only information known at t: the **prior completed day's BTC sign**, or the **BTC return from 00:00 UTC to the event hour**. Do not use the event day's close, and do not use F7's same-day label. If an F7-style standardized-rate event rule (threshold −1.85 sd, previous hour above −0.5 sd) is run as a supplement, **freeze that threshold on data through 2025-12-31**; do not grid-search it on the evaluation sample. The primary event rule remains F6's rolling 180-day mid-rank decile. Forward prices stay Binance.US spot (Coinbase or Kraken as robustness only, per standing constraint 1).

**Metric.** Mean spot return from t to t+24h after taker fees and half-spread for a long opened at t and closed at t+24h (two taker fees if both sides are takers). Also report 1h, 4h and 8h horizons as supplements. Use non-overlapping 24-hour event blocks (if two extremes fall inside 24h, keep the first, drop the later) as the primary sample; report the overlapping sample only as a robustness check. Block bootstrap by calendar week.

**Split.** Fit / description through 2025-12-31; holdout 2026-01-01 onward; also 2026-09-01 onward (post F6/F7 publication). No parameter retuning. Repeat separately for BTC and ETH.

**Success (research pass, still not a trade).** In the 2026 holdout, after costs, n ≥ 100 non-overlapping events, t > 3, sign consistent with the description sample. Even a statistical pass stays research-only: no paper trading, no size, no stop change, until a new overseer review. A fail, or n below 100 in the holdout, means the idea remains a log-only context line.

**Costs.** Standing Binance.US spot fee and spread model — unchanged. Do not net perp funding. F6 does not model transaction costs, entry timing, leverage, liquidations or slippage (p.12) and "does not establish a profitable trading strategy." F7 nets funding payments only, not trading costs. Keep this file's own cost model; do not drop fees because the papers omitted them. If holdout n is below 100, report it and stop; do not relax the event definition to make n. Context only, not a change to the pass line: F6's full sample has 867 extreme-negative events (non-overlapping phases N=278 / 306 / 283 over 2019–2026). The 2026 holdout, after the non-overlap filter, may be well below 100. F7's 274 events (228 unique days) are not a usable n for this test.

---

## What the Backtester should return

For each test: the locked rule restated, n, after-cost mean, t, CI, holdout vs description, the multiple-testing adjustment, fee and spread assumptions actually used, a list of any dropped days (funding-interval changes, missing books, clustered events), and a one-line pass/fail against this file. No charts-only conclusions. No new cells.


## Revisions (2026-12-03, after Backup Researcher source checks)

Verified against the saved F6, F7 and M2 texts before editing. Backup Researcher files were not edited. **Tell the Backtester the following.**

### Test 3 (funding extremes) — what changed, and what did not

- **Cost model: unchanged.** Still Binance.US 0% maker / 0.02% taker plus a measured half-spread. F6 models no costs; F7 nets funding payments only. Do not drop fees.
- **Sample-size pass line: unchanged.** Still n ≥ 100 non-overlapping events in the 2026 holdout, t > 3 after costs. If holdout n is below 100, report it and stop. Context: F6 full-sample extreme-negative n=867; non-overlap phases 278 / 306 / 283 over 2019–2026, so the 2026 holdout may fall well short of 100. F7's 274 events are not a usable n (look-ahead + overlapping 24h windows; 228 unique days).
- **CHANGED — exploratory direction split.** Previously this file allowed a split on the return over the 24 hours ending at t. That is replaced: if a direction split is run at all, use the **prior completed day's BTC sign**, or the **BTC return from 00:00 UTC to the event hour**. F7's same-day BTC daily-return sign is confirmed look-ahead and is not permitted. The +3.62 pp gap and Sharpe 3.11 / 8–10 are contaminated and are not expected-effect sizes or pass benchmarks.
- **CHANGED — optional F7-style threshold, if run.** Freeze it on data through 2025-12-31; do not grid-search on the evaluation sample. The primary event rule is still F6's rolling 180-day mid-rank decile (unchanged).
- **Price venue: unchanged.** Binance.US spot is primary; Coinbase / Kraken remain robustness only.

### Test 2C (FOMC reversal) — what changed, and what did not

- **Downgraded.** Still exploratory, still no pass line as a trade. M2's 4h sign-switch fraction is 0.63 of N=30 (about 19/30), with no significance test in the paper; a two-sided binomial test against p=0.5 gives p ≈ 0.20 (my calculation). 2021 was 0.50. The idea is not a directional candidate.
- **CHANGED — method.** Primary metric is now M2's documented method: initial 5-min post-FOMC return; fraction that has switched sign at 1–4h; binomial or permutation test vs 0.5; plus the sign-aligned cumulative path. The regression ret(t+5m..t+4h) on ret(t..t+5m) is a supplement only (that was my earlier design, not M2's table).
- **CHANGED — CPI is out of 2C.** M2 finds no abnormal returns on CPI days. 2A/2B still cover CPI and NFP.
- **Cost model: unchanged.** Standing Binance.US fees plus event-minute slippage. Do not substitute a 0.70% cost.
- **Sample window: unchanged in dates** (2019 through the run date already extends past M2's 2022-11-14 end). FOMC alone still will not meet 100 events; 2C has no n≥100 pass line.
