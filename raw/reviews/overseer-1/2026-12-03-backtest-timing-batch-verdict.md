# Overseer 1 verdict: Crypto Backtester timing batch (2026-12-03)

**Overall: REJECT.** All four studies FAIL under the binding cost rule. Nothing here is a usable edge, an entry, or a promotion to paper. I can only block or shrink; this batch does not loosen the Batch-01 calendar / no-entry event windows / unlock filter, and it also does not newly validate them.

Reviewer: Crypto Overseer 1. Date: 2026-12-03, America/Denver. Other overseers' verdicts were not read. Backtester files were not modified. Every figure below was read from `results.json` / `results.md` or recomputed from those files or from the cached price/event CSVs.

Binding cost rule (source `backtests/COST-RULE-2026-12-03-2220.md`, sha256 `924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b`, verified): CEX pass/fail = max(taker both legs + measured p90 full spread + 2× p90 per-side slippage at $10k, 0.70% RT), plus the 2× hurdle. Sensitivity rows never decide pass/fail.

---

## Hashes and rerun timing

Recomputed sha256 values match `PREREG-LOG.md` exactly:

| file | sha256 |
|---|---|
| `COST-RULE-2026-12-03-2220.md` | `924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b` |
| `test_plan-amendment-20261203-2225-COST-RULE.md` | `bfab44afbbf9b9753c714a52c8d93039801baaaeec5c652388ded47d064f69cb` |
| time-of-day `test_plan.md` | `3dcb00651fbdb86739661aa46e49f2f9dcae80d0c39b02d6d60f57b0fe8439d9` |
| time-of-day Amendment 1 | `9afb33d48c0f34e2e97df6dcea79027614778568953f04a87148c5ad047d3e80` |
| time-of-day Amendment 2 | `e0edf041103521196b96f6df55099ab42851d5f6f4a10877675a67d4d31075e5` |
| funding `test_plan.md` | `4b652a0e02f8795380d5aed79859a633dd3316bdb4b2e77cd7590daa269a163f` |
| funding Amendment 1 | `d4a7730db2c85a07a7e859bb15fa894c4edfdbac9486ac1a8f419615bbcfd850` |
| funding Amendment 2 | `723dae82e28bc534a31cd27cdf2c27c50711df1215fcada7ad20eae27c185f64` |
| macro `test_plan.md` | `69a081eb909eee1b6ce50a3b50e527b439728ae677684d9fd4a3f6df88901540` |
| macro Amendment 1 | `07419490da29c8fea57608aa0d8a17a3c57272deb7c70d4a439ae61ee38f0df1` |
| macro Amendment 2 | `472e0542bfe62e74798426ac8ad0fa0a6c6142a5683d5eeb61d9d3d668b30f2e` |
| quiet-vol `test_plan.md` | `5f91007d5cb87466620592148731d858d32c2b28ac094346041ee84ecf332374` |
| quiet-vol Amendment 2 | `e0edf041103521196b96f6df55099ab42851d5f6f4a10877675a67d4d31075e5` (byte-identical to time-of-day Amendment 2) |

Amendment 2 file mtimes are 2026-12-03 22:21:40 America/Denver. The four `results.json` files are later: macro 22:27:44, funding 22:27:58, quiet-vol 22:28:23, time-of-day 22:29:24. That is consistent with the claim that Amendment 2 was hashed before the binding-cost reruns. `PREREG-LOG.md` itself was later appended (mtime 22:30:18) so I cannot independently prove the log *row* was written at 22:21, only that the amendment file hashes and the later result mtimes line up.

Time-of-day and funding original plans are correctly marked RETROACTIVE (legacy v0 results already existed: time-of-day `results_v0_legacy.json` mtime 21:56:50, funding 22:04:19). Macro original plan and quiet-vol plan were hashed before those tests' results existed. Amendment 1 discloses that the 2026 holdout for time-of-day and funding overlaps the legacy holdout that was already viewed, including during bug fixes. I treat 2026 as a contaminated holdout for those two studies. It does not change the FAILs.

`debug_placeholder_cost/` is present in all four folders and was not treated as results.

---

## Cost application (all four studies)

The raw measured Binance.US BTC row in `cost_model.json` is only 8.9564103876 bps RT (fee 4.0 + p90 spread 1.9491082694 + 2× p90 per-side slip 3.0073021182 at $10k on the Kraken book, used as a Binance.US proxy). ETH measured BUS is 6.5959542630 bps. The 4.0 bps fee is exactly 0.02% taker × 2 legs.

The binding 70 bps floor **was applied** in `bt_stats.rt_bps` (`FLOOR_BPS = 70.0`) and in every pass/fail net I checked: `net = gross - cost`, to numerical noise (~1e-14). Pass/fail RT used:

- BUS BTC/ETH: 70.0 bps
- KT1 BTC: 164.9564103876 bps
- KT1 ETH: 162.5959542630 bps
- 2× hurdle: 140.0 / 329.9128207752 (BTC) / 325.1919085261 (ETH)

`S_BA14` is 14.0 bps (0.14% RT), sensitivity only.

`S_CBA_intro` is constructed correctly as 180 bps (0.90% taker × 2) plus Coinbase-book p90 spread + 2× p90 $10k slip: BTC 181.5155627418, ETH 183.0162540594, matching `results.json`. The Backtester still labels this rate "unverified". It is now verified from `references/snapshots/2026-12-03-2222MST-coinbase_fees.txt` (sha256 `10362695eb5dcc2b56d7c2848179457240c429c4267ca663490f13e8ec363b91`): Intro, maker 0.50%, taker 0.90%, no promotion, 30-day volume 0, next tier at $10k. Snapshot file mtime is 22:20:45 America/Denver vs the `2222MST` filename (two-minute label mismatch; hash is what matters). Cite the snapshot going forward; do not loosen anything (Intro 1.80% RT + measured is a sensitivity row only).

Prices are Coinbase Exchange candles used as a Binance.US proxy, as disclosed. The cost-model spread/slippage is a single 20-snapshot session (2026-12-03 22:18:27 America/Denver), not a historical or hourly profile.

---

## 1) Time-of-day / weekday — REJECT

Headline numbers reproduce, including an independent open-to-open recompute from `data/coinbase_BTC-USD_1h.csv` and `ETH-USD` (timestamp = bar open, UTC hour = `ts // 3600 % 24`, NY hour via `America/New_York`, DST-aware). Equity-curve inversion of the 337 holdout trades also matches net mean, SD, t, win rate and total return exactly.

BTC primary `A_utc14`, BUS (pass/fail 70 bps), values in bps/trade:

| segment | n | gross | net | t | win | total |
|---|---:|---:|---:|---:|---:|---:|
| fit (2019-01-01..2025-12-31) | 2,557 | −1.1224244206 | −71.1224244206 | −40.2074124923 | 12.63% | −100.00% |
| holdout (2026-01-01..2026-12-03) | 337 | −0.0567287218 | −70.0567287218 | −18.5845692505 | 13.95% | −90.7206675476% |

Buy-and-hold over the same holdout: −40.1303129683%. Reported “−90.7% (B&H −40.1%)”, win 13.9%, t −18.6, net −70.1, gross −0.06, IS net −71.1 / t −40.2 all match the rounding of these figures.

ETH `A_utc14` BUS (from `results.md` and confirmed by candle recompute; not stored in the top-level `rows` object of `results.json`):

| segment | n | gross | net | t |
|---|---:|---:|---:|---:|
| fit | 2,557 | −2.4003010356 | −72.4003010356 | −33.229610 |
| holdout | 337 | −3.2517827563 | −73.2517827563 | −15.725983 |

Cells passing the pre-declared pass line: BUS 0/48, KT1 0/48 (families A and C, 24+24). All G4/G5 gates fail. DSR 0, PBO 0, n_trials 264 (I did not recompute DSR/PBO; the daily-return matrix is not fully exported).

**Primary switch to `A_utc14`:** Amendment 1 pre-declared the headline primary as “the family-A UTC cell with the highest FIT-period net t.” Under the 70 bps floor that rule is pathological: almost every cell’s net mean is ≈ gross − 70, so “highest net t” prefers the noisiest hour, not the best mean. On BTC BUS fit, `A_utc14` has the *worst* of the two named means (−71.12 vs `A_utc21` −64.85) but the least-negative t (−40.21 vs −45.77) because its SE is larger. `A_utc21` is the hour with a positive fit *gross* mean (+5.146407 bps, t_gross ≈ 3.63, which is also the G1 “observed max t 3.63”). The switch is therefore the Amendment 1 rule plus the Amendment 2 cost floor, not a newly invented cell after seeing the holdout — but it is still a cost-floor artifact and must be flagged. It does not change the FAIL: `A_utc21` also FAILs (holdout net −69.12, t −31.19).

A further inconsistency: G1 and the walk-forward selector use *gross* t (`maxt` / `argmax(mu/sd)`), not the net-t rule that names the primary. G1 can fire on `A_utc21`’s gross edge while the reported primary is a negative-gross hour. After costs, G2/G4/G5 still fail, so this is not a hidden PASS.

**Lookahead:** 1h cells enter at the scheduled bar open and exit at the next open; the clock is the only input. I did not find lookahead in the bar logic. Family C is DST-aware. The 2025-12-31 23:00 fit trade exits at the 2026-01-01 00:00 open; that is a boundary cross, not lookahead.

**Robustness:** FAIL cannot flip to PASS under any cost I checked, including zero. On the 2026 holdout, the best UTC-hour gross t is BTC hour 19 (gross +3.536 bps, t 1.57) and ETH hour 19 (gross +7.504 bps, t 2.37). Both are below the t > 3 bar. At the S_BA14 14 bps sensitivity cost, `A_utc14` holdout net is BTC −14.0567 (t −3.73) and ETH −17.2518 (t −3.70). At 0, 14 and 70 bps, 0 of 24 family-A holdout cells pass the n ≥ 100, t > 3, net > 0 line.

Hourly spread is still unmeasured. Per the spec the test cannot end PASS. The written verdict FAIL is the tighter of FAIL/BLOCKED and is accepted. There is no directional edge to use even as a calendar overlay.

---

## 2) Macro FOMC / CPI / NFP — REJECT (as a trade or new rule)

FOMC 5-minute-reaction fade (enter open of minute t+6, exit open of t+246, opposite the t→t+5m sign, unclustered statements) is the gated candidate. Numbers reproduce (`net = gross − 70`, t from mean/SD):

| asset / row | segment | n | gross | net | t | placebo p |
|---|---|---:|---:|---:|---:|---:|
| BTC BUS | fit | 45 | +17.031297 | −52.968703 | −1.300773 | 0.248 |
| BTC BUS | holdout | 7 | +6.426024 | −63.573976 | −2.211743 | 0.459 |
| ETH BUS | fit | 45 | +13.837354 | −56.162646 | −1.011066 | 0.338 |
| ETH BUS | holdout | 7 | +4.158707 | −65.841293 | −2.280573 | 0.481 |

Claimed “IS BTC n=45 net −53.0, t −1.30; holdout n=7 net −63.6, t −2.21” matches. n = 7 cannot meet n ≥ 100. All four asset/row gates fail; 2× hurdle also fails. Gross is modestly positive and is more than wiped by the 70 bps floor. This is not an entry.

**2C sign-switch (exploratory, FOMC only, no pass line):** recomputed from `results.json` `sign_switch`:

- 2020-2025, n=47: 1h BTC frac 0.297872 (k=14, binomial p 0.007943), ETH 0.255319 (k=12, p 0.001089). Bonferroni threshold 0.05/8 = 0.00625: only ETH 1h clears; BTC 1h does not.
- 4h: BTC 0.425532 (p 0.3817), ETH 0.340426 (p 0.03999). Neither clears Bonferroni. The “p .040” on ETH 4h is the unadjusted binomial p.

The 1h test is partly mechanical, as the Backtester stated and as the code confirms: the N-hour return is `ret(t, t+60N)` and therefore includes the initial 5-minute move. A low switch fraction at 1h is not evidence of a fade that can be traded after the 5-minute print. The actual fade *trade* uses the subsequent window `ret(t+6m, t+246m)` and loses after costs. 2C does not authorize an entry, and it is not enough to authorize a new veto/no-entry window.

**2B no-entry dummy (2026 holdout only):** event-window net is worse than same-clock controls (BTC BUS diff −19.83 bps, CI −61.92 to +23.57; ETH BUS −32.17 bps, CI −89.04 to +26.76). Both CIs include 0. Event-minute spread is not measured, so 2B cannot pass. This study does not statistically confirm that a no-entry window reduces loss or stops. Batch-01’s existing calendar / no-entry windows are not loosened and are not expanded here.

**2A:** some 2026 holdout volatility multipliers have CIs excluding 1 (e.g. BTC [t, t+30m] CPI/NFP and pooled), but the test is a description of realised range, not a trade, and the event-minute book is unmeasured.

**Timezone / DST:** `events.csv` stores `time_et`; `windows.csv` `t0_utc` matches `ZoneInfo("America/New_York")` for all 218 windowed events (spot checks: FOMC 2020-01-29 14:00 ET → 19:00Z; NFP 2020-03-06 08:30 ET → 13:30Z before the 2020-03-08 DST change; CPI 2020-03-11 and NFP 2020-04-03 08:30 ET → 12:30Z). The only events in `events.csv` without windows are the three future live-OOS dates (NFP 2026-12-04 08:30 ET, FOMC 2026-12-09 14:00 ET, CPI 2026-12-10 08:30 ET). FOMC 2026-12-09 14:00 ET is explicitly unverified in the events file; until confirmed on federalreserve.gov, the whole of 2026-12-09 ET remains a no-new-entries day under the existing Batch-01 calendar, not because this backtest proved it.

**Live OOS:** pre-registering those three events is fine as a log. Each is n=1. A single print cannot meet n ≥ 100, t > 3, or a holdout bar. Do not treat a live check as pass/fail.

2019 events were not fetched (disclosed). `[t+60m, t+24h]` was replaced by a labelled `[t+60m, t+4h]` substitute.

---

## 3) Funding-rate windows — REJECT

Confirms the Batch-01 REJECT of funding windows as entries. Locked rule: long spot 24h after bottom-decile Hyperliquid (or Kraken) funding, 180d strictly-prior mid-rank, entry at open of bar T+2h (`LAG = 2`), non-overlapping blocks. Percentile code excludes the current rate (`sliding_window_view(...)[:-1]`). S1/S2 splits use only information known at the stamp; F7 same-day sign was not used, as disclosed. I did not find lookahead in the ranking or the T+2 entry.

Headline Hyperliquid BTC BUS, reproduced (`net = gross − 70`):

| segment | n | gross | net | t |
|---|---:|---:|---:|---:|
| fit | 201 | +31.149457 | −38.850543 | −2.035862 |
| holdout | 119 | +2.878151 | −67.121849 | −3.089309 |

Holdout placebo p (random entries) = 0.244, matching the write-up. DSR = 1.792e-08 (~0), PBO = 0.39837 (reported 0.40), n_trials = 128. Gross +31.1 bps in fit is real and is more than consumed by the 70 bps floor; holdout gross is only +2.9 bps.

All 8 dataset/asset/cost rows FAIL (recomputed nets and t-stats all match `gross − cost`):

| dataset | asset | row | holdout n | net | t | DSR | PBO |
|---|---|---|---:|---:|---:|---:|---:|
| hyperliquid | BTC | BUS | 119 | −67.121849 | −3.089309 | 1.79e-08 | 0.398 |
| hyperliquid | BTC | KT1 | 119 | −162.078259 | −7.459714 | 0 | 0.047 |
| hyperliquid | ETH | BUS | 114 | −62.930578 | −2.207280 | 1.24e-04 | 0.132 |
| hyperliquid | ETH | KT1 | 114 | −155.526532 | −5.455069 | ~0 | 0.023 |
| kraken | BTC | BUS | 106 | −72.051138 | −3.073503 | 6.40e-08 | 0.718 |
| kraken | BTC | KT1 | 106 | −167.007548 | −7.124082 | 0 | 0.282 |
| kraken | ETH | BUS | 120 | −65.107673 | −2.306278 | 7.46e-06 | 0.536 |
| kraken | ETH | KT1 | 120 | −157.703627 | −5.586261 | ~0 | 0.208 |

**Kraken holdout is not a true holdout.** Kraken Futures history is ~365 days from 2025-12-03; after the 180-day lookback, fit n = 0 on all four Kraken rows. The 2026 “holdout” is the only post-warmup sample. Still FAIL (nets ≈ −65 to −167 bps). Label it as such.

RohOnChain (a) fade, all sides/tails: every listed holdout net is negative; no row meets n ≥ 100, t > 3, net > 0, placebo p < 0.05. The “Holm p = 1.0” values also appear in the quiet-vol `holm_four_tests` object (funding fade p-values 0.49 / 1.0, Holm-adjusted 1.0). The −1.85 t on the Kraken BTC long q=5% *fit* tuning row is a development figure, not a holdout pass, and was correctly not used as a locked-rule result.

Nothing would flip to PASS at the binding cost: even the best headline gross (+31.1 fit, +2.9 holdout) is below 70 bps, and holdout t at 70 bps is already ≤ −2.2 on every BUS row.

---

## 4) Quiet-vol 4h breakout — REJECT

Holdout numbers reproduce (`net = gross − cost`):

| asset / row | L (chosen on first 70%) | holdout n | gross | net | t |
|---|---:|---:|---:|---:|---:|
| BTC BUS | 20 | 18 | −58.015659 | −128.015659 | −2.085638 |
| BTC KT1 | 20 | 18 | −58.015659 | −222.972069 | −3.632673 |
| ETH BUS | 10 | 22 | +53.592387 | −16.407613 | −0.250712 |
| ETH KT1 | 10 | 22 | +53.592387 | −109.003568 | −1.665598 |

Claimed “BTC holdout n=18 net −128.0; ETH holdout n=22 net −16.4; Holm p 1.0” matches. Holm-adjusted placebo p-values in `results.json` are all 1.0. n = 18 and 22 are far below 100; the article’s own rule scores this FAIL (insufficient sample), which I accept.

BTC in-sample / tuning (from `results.md` only; **not present** in `results.json` `by_asset_row`, which stores holdout only): L=20, n=33, net +77.3 bps, t 0.86. That matches the claimed IS figure. It is a development-set number after choosing L from {10, 20, 40} on the first 70% (BTC L=40 had net +120.0 bps, n=19, t not measured; ETH chose L=10 at net +1.2 over L=40 at +207.9, n=12, t not measured). A positive IS t of 0.86 would not have cleared t > 3 even if n were large. The holdout then goes the wrong way on BTC (gross −58 bps before costs).

**Lookahead:** 4h bars; breakout level is `shift(1).rolling(L).max/min` (prior bars only); volatility rank uses a strictly prior window; entry is the *next* bar open after the close signal (`e = i + 1`). I did not find lookahead. Holdout starts 2024-07-18 (70/30 time split), which is cleaner than the contaminated 2026 window on time-of-day/funding, but the sample is too small and the holdout fails.

FAIL is robust: BTC holdout gross is already −58 bps, so no lower cost can make net positive. ETH holdout gross +53.6 bps would still be net negative at the 70 bps floor and has t = −0.25; n=22 cannot pass the bar in any case.

---

## Holdout integrity (cross-cutting)

- Time-of-day and funding original preregs are RETROACTIVE. Legacy v0 used a 70/30 split and a 10+5 bps cost; those holdout numbers were seen, including more than once during fixes (Amendment 1 disclosure). The Amendment 1/2 2026 window overlaps that viewed period. I do not treat 2026 as a clean first look for those two studies.
- Amendment 2 itself is a cost-and-reporting change, and the file mtimes support “hashed before the reruns.” Rules were not re-tuned on the holdout after Amendment 2 in a way that created a PASS (there is no PASS).
- Macro and quiet-vol plans were hashed before their results. Macro 2026 is a genuine calendar holdout but is underpowered (fade n=7; 2B 29 events). Quiet-vol’s 70/30 holdout is underpowered (n=18/22).
- Kraken funding “holdout” is the entire post-warmup sample (fit n=0).
- Selecting `A_utc14` by fit net t after imposing a 70 bps floor is a specified but degenerate rule; it is not holdout-peeking, and it does not create an edge.

---

## Overall verdict: REJECT

All four tests FAIL the pre-declared bar under the binding cost (and at 2×). Time-of-day and funding FAILs remain even at the 14 bps sensitivity cost; time-of-day family A cannot pass the holdout bar even at *zero* cost. No study claims a usable edge in the write-ups I read; the Backtester’s FAIL calls are correct and are not to be softened.

This batch does not authorize paper trading, a live size, or any new entry. It does not loosen Batch-01 (calendar and no-entry windows around NFP/CPI/FOMC, including NFP 2026-12-04 08:30 ET, all of 2026-12-09 ET until the FOMC time is confirmed, CPI 2026-12-10 08:30 ET; unlock filter; funding not an entry). It also does not provide new statistical support to widen or formalize those no-entry windows (2B CIs include 0; event-minute spread unmeasured).

---

## Required corrections for the Crypto Backtester

1. **Cite the Coinbase fee snapshot.** `S_CBA_intro` math is already correct (180 bps + Coinbase-book spread/slip). Stop calling the Intro rate “unverified.” Point to `references/snapshots/2026-12-03-2222MST-coinbase_fees.txt`, sha256 `10362695eb5dcc2b56d7c2848179457240c429c4267ca663490f13e8ec363b91` (Intro 0.50% maker / 0.90% taker, no promo, 30-day volume 0). This is a citation fix, not a change to pass/fail.

2. **Put complete metrics in `results.json`.** Time-of-day ETH primary fit/holdout (n, gross, net, t, win, SD) are only in `results.md`. Quiet-vol IS/tuning and fit stats are only in `results.md`. An audit should not have to infer ETH net at 70 bps from the BUS2x row or from markdown.

3. **Label the Kraken funding 2026 sample as the only post-warmup sample** (fit n=0 after the 180-day lookback on a ~365-day history), not as a holdout.

4. **Flag the `A_utc14` selection explicitly in the write-up as a 70 bps-floor artifact** of “highest fit net t” (high-variance hours win). Report the Vojtko B cell and the max-gross-t cell (`A_utc21` on BTC fit) alongside. Align G1 and the walk-forward selector with the same criterion as the primary, or label them as gross-t tests.

5. **Do not promote any of these four tests to paper or to a live logger-as-strategy.** A finished hourly-spread log is a prerequisite for any *future* time-of-day rerun even to be eligible, and the current holdout gross already fails the t > 3 / net > 0 bar at zero added cost.

6. **Treat the live macro prints (NFP 2026-12-04, FOMC 2026-12-09, CPI 2026-12-10) as a pre-registered log, not a pass/fail test.** n=1 is not meaningful. Keep the FOMC 2026-12-09 14:00 ET time unverified until federalreserve.gov confirms it.

7. **Export cell-level and trade-level series in `results.json`** (or a sidecar) on the next rerun so net, t and placebos can be recomputed without parsing markdown or re-running code that overwrites results.

8. **Do not reuse `debug_placeholder_cost/` outputs as results** (already followed; keep it that way).
