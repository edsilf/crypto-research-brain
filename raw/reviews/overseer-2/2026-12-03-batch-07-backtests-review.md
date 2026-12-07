---
reviewer: Crypto Overseer 2
date: 2026-12-03 (America/Denver, MST)
subject: Batch 07 backtests (10 testable items + forward designs F1–F4)
inputs: <brain-root>/backtests/2026-12-03-b07-_batch/B07-SUMMARY.md; per-item folders 2026-12-03-b07-<name>/ (results.json, results.md, exports/*.csv, test_plan.md); PREREG-LOG.md; COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md; test_plan-amendment-20261203-2326-KRAKEN-COST.md; test_plan-FORWARD-WINDOWS.md
independence: written before reading any other overseer's verdict on these backtests
meaning of ACCEPT here: OK to continue a pre-registered, read-only collection or a veto logger. Never trade. Tighten-only.
---

# Overall

Headline: I confirm the Backtester's FAIL on all 10 testable items. Holm p = 1.0 on all 11 primaries. Nothing moves to paper or live. No reproduction mismatch on the headline numbers (net = gross − cost, t = mean / (sd / √n), and the amendment hash).

No item would pass the older 70 bps floor or the Binance.US Advanced 14/18 bps sensitivity rows either. Most primaries have a negative or near-zero gross edge, so they fail at any cost. The two items that clear n ≥ 100 (3 and 6) fail even before a meaningful cost is applied (item 3 weekly gross-excess t = 0.86; item 6 gross +0.16 bps).

## Amendment hash and timing

- Batch Amendment 1 file `test_plan-amendment-20261203-2326-KRAKEN-COST.md` sha256 is **52139e3f508906e48be987a823b0bb0383eba23e81afe1057ed226abaef8648e**, matching PREREG-LOG and the Backtester's claim. File mtime 2026-12-03 23:23:29 MST. Logged in PREREG-LOG at 23:23 MST.
- Forward-windows file sha256 is **eba36322b078b8dd0ddd515128075d39f4633c01721eb29858a3098caddac495**, also matching. Same mtime 23:23:29 MST. Logged "before any forward data is read".
- First PF-70 holdout scores for items 1, 2, 4, 9, 10, 11, 12, 13 are in `run_PF70_superseded.log` at 23:18–23:20 MST, before the amendment. That is the first look, and the amendment discloses it.
- Recosted `results.json` / `results.md` / `batch_holm.json` were written at 23:33:21 MST, after the amendment. Primaries are unchanged between `results_PF70_superseded.json` and `results.json` on all eight of those items (I compared them).
- Items 3 and 6 have no PF-70 log. Item 6 `run.log` is 23:25:30 MST; item 3 `run.log` is 23:30:21 MST. First evaluation after the amendment, as claimed.
- Plan files were chmod 444 at 23:10:01 MST; the first price files appear at 23:10:44 MST. The "~23:15" / "2335" / "2326" clock labels in plan filenames are wrong, as the Backtester already says; PREREG-LOG times (23:10, 23:16, 23:23) are the ones I used.
- Process nit: `fit_selection.json` for the eight recosted items is timestamped 23:24, after the 23:18 holdout logs that already name the primary. The selection rule (highest fit gross t) does not use the holdout, and primaries did not change after recost, but the "write fit_selection, then score holdout" order in the COMMON plan was not reflected in the file times.

## Why the Kraken Pro cost (~160 bps) is used

The COMMON plan (23:10 MST) used the 22:20 rule: PF = max(Binance.US taker 4 bps + measured spread + slippage, 70 bps), plus the 2x hurdle. Amendment 1, citing a the Owner decision relayed by Lead Brain at 23:22 MST, makes Kraken Pro the primary venue and sets CEX PF = max(Kraken Pro taker 0.80%/side × 2 + measured Kraken touch p90 spread + 2 × p90 $10k slippage, 70), plus 2x.

That is 164.9564103876148 bps for BTC and 162.59595426304983 bps for ETH at the $10k clip, from `_shared/cost_model.json` (measured 22:18:27 MST). I checked the arithmetic: 160 + 1.94910826939417 + 3.0073021182206094 = 164.9564103876148 (BTC); 160 + 0.660330872222097 + 1.9356233908277563 = 162.59595426304983 (ETH). Assets without a measured Kraken book (SOL, alts) use 160 bps fee-only as a **lower bound**; a PASS on those would be BLOCKED. Item 3 applies 160 to every name, which the amendment discloses (BTC/ETH true PF is 2–5 bps higher).

This is tighter than the old 70 bps floor, so it is tighten-only for pass/fail. The Owner has also been described as buying manually on Binance.US. I do not reconcile the two venue statements; I treat Kraken as the batch's binding PF because that is what the hashed amendment says, and I report the 70 bps and 14/18 bps sensitivity rows so the Binance.US path is visible. Nothing passes those rows either.

The 2x hurdle remains. SOL/alts 160 is a lower bound, not a full all-in. The cost model's p90 comes from 20 snapshots 5 seconds apart; that sample is thin, but changing it would not flip any FAIL here.

## Reproduction

I rebuilt mean gross, mean net, t, and one-sided p from `exports/trades_all_variants.csv` (items 1, 2, 4, 6, 9, 11, 12, 13) and from the weekly CSVs (items 3 and 10). For every simple item, `net_bps_PF = gross_bps − pf_rt_bps` holds (max abs residual ~5e-13). t = mean / (sd / √n) with sample sd (ddof=1) matches the reported t to floating-point noise (~1e-15, item 6 t residual 3e-13). Holm over the 11 reported p-values: the smallest p is 0.40857 (item 2); 0.40857 × 11 = 4.49, so every Holm p is 1.0, matching `batch_holm.json`.

Headline numbers vs my rebuild (holdout, PF):

| item | primary | n (claimed / rebuilt) | gross bps | net bps (Kraken PF) | t | mismatch |
|---|---|---|---|---|---|---|
| 1 | USDC_BTC | 28 / 28 | −53.33 | −218.29 | −1.73 | none |
| 2 | A_W7 | 17 / 17 | +220.91 | +55.95 | +0.24 | none |
| 3 | J1K1 | 314 entries / 104 wks | +56.27 /wk excess | −52.87 /wk excess | −0.80 | none |
| 3 | J2K2 | 332 entries / 104 wks | −27.40 /wk excess | −79.60 /wk excess | −1.62 | none |
| 4 | SOL_H7 | 5 / 5 | −730.89 | −890.89 | −3.02 | none |
| 6 | U_SOL | 13,724 / 13,724 | +0.16 | −159.84 | −482.75 | none |
| 9 | event_24h | 68 / 68 | −13.16 | −178.12 | −7.44 | none |
| 10 | ETH_20_100 | 28 switches / 161 wks | +7.68 /wk excess | −19.21 /wk excess | −0.78 | none |
| 11 | SOL_liq_proxy_24h | 72 / 72 | −35.37 | −195.37 | −4.29 | none |
| 12 | ribbon_H90 | 8 / 8 | −437.10 | −602.05 | −0.70 | none |
| 13 | solana_dexvol_7d | 29 / 29 | −83.32 | −243.32 | −1.23 | none |

Item 3 weekly excess is `(strat − bench)` in decimal; × 10,000 gives the reported bps. Implied excess cost is 109.14 bps/week (J1K1; turnover_cost 120.81 minus benchmark 11.67) and 52.19 bps/week (J2K2). Item 4's run.log also prints a pooled H7 diagnostic n=23 / 9 clusters (BTC 9 + ETH 9 + SOL 5); item 11's log prints pooled n=316 holdout (BTC 118 + ETH 126 + SOL 72). Those are not the primary metrics. The primaries are n=5 and n=72, as in the summary.

PBO and DSR were not recomputed. Item 3's PBO 0.0286 looks low for a failed holdout; treat it as unverified. It does not change the FAIL.

## Would any item pass at 70 bps or at 14/18 bps?

No primary, and no other variant I scored, would pass n ≥ 100, net > 0, and t > 3 at S_FLOOR70 or at S_BA14 (14 bps BTC/ETH, 18 bps SOL).

- Gross ≤ 0 on the primary: items 1, 4, 9, 11, 12, 13, and item 3 J2K2. These fail at zero cost.
- Item 2 A_W7: gross +220.91, n=17. At 70 bps net +150.91, t=0.63; at 14 bps net +206.91, t=0.87; at 4 bps t=0.91. Fails t and n at every row. (Matches the PF-70 log.)
- Item 3 J1K1: at 70 bps, weekly net excess +8.52, t=0.13 (matches `cost_rows.S_FLOOR70`). At the Backtester's S_BA14 row, which uses 18 bps for the whole book, net +43.99, t=0.67. At 4 bps, t=0.82. At zero cost, t=0.86. Fails t at every row, including no cost.
- Item 6 U_SOL: at 70 bps net −69.84, t=−210.93; at 18 bps net −17.84, t=−53.87; at 4 bps net −3.84, t=−11.59. The unfiltered arms U_BTC and U_ETH are the same story (gross −0.13 and +0.13). T_SOL holdout n=113, gross +4.42, is the only other n ≥ 100 with a positive gross; it is still negative at 18 bps (t=−3.79) and is not the primary. T_ETH gross +5.71, n=76, also fails 14 bps and n.
- Item 10 primary gross excess +7.68 bps/week, t_gross=0.33. The unselected ETH_50_200 and SOL variants have positive net excess at PF (t 0.29 to 0.67) and are not close to t > 3.

So the binding-cost change is not what produced the FAILs. The edges are not there.

## Double-viewed holdouts

Items 1, 2, 4, 9, 10, 11, 12, 13 had their holdout scored at 70 bps (23:18–23:20) and again at the Kraken PF (23:33), after primaries were already chosen by fit gross t. That is a second look at the same trades. The amendment discloses it, and nothing was re-selected (verified). Those holdout windows are spent. Any later retest of the same rule needs a new, pre-registered window (F2 and F3 already do this for items 1 and 9). Do not tune, drop, or re-rank variants on these holdouts.

Items 3 and 6 were scored once, at the Kraken PF. Their holdouts are also now viewed and should not be re-opened.

## Item 2 OKX proxy

Pre-registered in the item 2 plan: Binance BTC-USDT is forbidden, reference = OKX public BTC-USDT daily (1Dutc), with a Kraken XBTUSDT fallback. `data_source.md` records 3,250 OKX rows, 2018-01-11 to 2026-12-04, confirm flag 1 only. `results.md` is titled "Coinbase vs OKX premium (CryptoQuant uses Binance; not identical)". That disclosure is adequate. The series is a substitute, not CryptoQuant's index, and not Binance.US. The FAIL does not depend on the last few bps of basis.

## Item 3: 200 re-sims and survivorship

- `run.py` draws 200 full random-quintile re-simulations per co-primary on the same universe ("each draw is a full re-simulation"). J1K1 holdout `rand_p` = 0.12437810945273632 = 25/201, i.e. the (k+1)/(N+1) form. 200 draws are adequate to show the strategy does not beat random picks at p < 0.05; they are not a high-resolution p-value. I did not rerun the 200 draws.
- Universe: 483 Coinbase USD products after exclusions (12 names dropped: plan-list stables/wrapped, plus MUSD and USD1 as pegged-USD by median 0.97–1.03 and CV < 2%). Product list is Coinbase `/products` at 23:10 MST, including 98 status `delisted`. Eligibility is point-in-time: ≥ 365 daily bars before the Sunday rank date, a bar on the eve, and an open on the rank day; top 20 by trailing 30-day quote volume; weeks with < 10 names are skipped (66 invalid weeks, all in fit). Delisted names exit at the last available close. Holdout weeks all have n_univ = 20.
- Residual survivorship: names that Coinbase has fully removed from `/products` would never appear. I cannot count those from this snapshot. The 98 still-listed delisted products show the Backtester tried to include dead names. That residual is not enough to overturn a FAIL whose gross-excess t is 0.86.
- Independent unit for t is the weekly excess series (104 weeks), not 314 position-entries. That is the right unit. The original plan's wording ("n for the bar = position-entries") is looser than what was computed; keep weeks as the unit.
- Cost uses 160 bps for every name (lower bound). S_BA14 in `cost_rows` is 18 bps on the whole book, not 14. That is conservative relative to a BTC/ETH 14 bps row and still fails.

## Forward designs F1–F4

Hashed and logged at 23:23 MST, before any forward data. Binding cost = Amendment 1. The plan says no paper trading, no orders, no messages.

- **F1** (item 17 depth veto): `depth_logger.py` is read-only public REST (Kraken Depth count=500 and Coinbase level=2, no auth, no orders, no Binance). Process appears to have started 23:24:57 MST. First rows in `forward/depth10_log.csv` are stamped 2026-12-04 06:24:58 UTC (23:24:58 MST on 2026-12-03), after the 23:23:29 MST prereg. The file's mtime 23:34:58 MST reflects later rows. Venue is Kraken + Coinbase, which matches this plan (and the "no Binance price data" team rule), not Binance.US. ACCEPT as a veto logger only; do not score it until the frozen 60-day window and the pre-registered bar (≥ 100 vetoed independent hours, Welch t > 3, Holm over 2 horizons) are complete. Threshold 0.5 is fixed now; no tuning.
- **F2** (item 1 frozen USDC_BTC spec): registered, first entry dates from 2026-12-05. No collector script was in the forward folder at review time. The plan already says expected n is far below 100 per year and will be reported as insufficient sample. If it runs, snapshot each DefiLlama pull with its fetch time, as written.
- **F3** (item 9 event study): registered, first Monday 2026-12-07. Record-only until ≥ 50 forward events. Same: no collector was in the folder at review time.
- **F4** (item 8): context logging only; no Deribit (ToS, US use); no test registered. Correct.

Items 16 and 19 remain unmeasured. No result from them.

## Verdicts (tighten-only)

All of the following are FAIL for trading and for paper promotion. ACCEPT is used only for the F1 veto logger.

1. **Stablecoin supply (USDC_BTC) — FAIL.** n=28, gross −53.33 bps (fails any cost). Selected on fit; some unselected holdout variants (e.g. USDT_BTC gross +228.78, n=26, t_gross 1.70) are still far from t > 3 and below n=100. Holdout already viewed twice; further tests only on F2, with no re-tuning.
2. **Coinbase premium (A_W7, OKX ref) — FAIL.** n=17, gross +220.91, t=0.24 at PF and 0.87 at 14 bps. OKX substitute is pre-registered and labelled. Rule B holdout gross is largely negative, consistent with the vendor table I flagged in the research review. Holdout viewed twice.
3. **Cross-sectional momentum — FAIL (both co-primaries).** The only other n-bar in the batch besides item 6. J1K1 gross excess +56.27 bps/week, t=0.86 with no costs; net t=−0.80 at 160 and +0.13 at 70. J2K2 gross already negative. 200 random-quintile re-sims are adequate; rand_p=0.124. Residual API survivorship noted, not decisive.
4. **Fear & Greed (SOL_H7) — FAIL.** n=5, gross −730.89. The plan's "highest fit gross t" picked the only slightly positive fit variant (fit gross t 0.19) among nine, all near zero or negative. Holdout viewed twice. Not an entry rule.
6. **15-minute reversal (U_SOL) — FAIL.** n=13,724, gross +0.16 bps, net −159.84, t=−482.75. The pre-registered "net ≤ 0 at the cost" prediction is confirmed at PF, at 70, at 18, and at 4 bps. Arm T used a shortened window, as the plan allowed if the fetch could not finish: BTC 2026-11-02 to 11-06 00:30 UTC (386 bars), ETH to 11-14 12:00 (1,200 bars), SOL to 11-18 19:30 (1,614 bars), versus the planned 30 days to 2026-12-02. T_ETH / T_SOL 4 bps residuals (+1.71 and +0.42) are not results: T_ETH n=76, and both are negative at 14/18 bps. Manual 15-minute trading is also not feasible. Do not spend more Backtester time on this control.
9. **MSTR 8-K (event_24h) — FAIL.** Trading-rule holdout n=68, gross −13.16, t=−7.44 at PF and −3.48 at 70 bps. The separate event study (91 events vs 210 controls; 24h diff −25.56 bps, Welch t −0.65, Holm p=1.0) also does not support an edge. Primary was fixed by the plan, not selected. Holdout viewed twice. F3 is the only later look, record-only until 50 new events.
10. **ETH/BTC rotation (ETH_20_100) — FAIL.** 28 switches, 161 weeks, gross excess +7.68 bps/week, t_gross 0.33. Holdout viewed twice.
11. **Liquidation-proxy (SOL_liq_proxy_24h) — FAIL.** n=72, gross −35.37. BTC and ETH holdout gross also negative (n=118 and 126). Holdout viewed twice. Falling-knife entry; keep at most as a veto context, and do not re-score this window.
12. **Hash ribbons (ribbon_H90) — FAIL.** n=8, gross −437.10. Holdout viewed twice. Cannot meet n=100.
13. **SOL DEX volume — FAIL.** n=29, gross −83.32. Ethereum-volume placebo on SOL is also negative in holdout (gross −128.77). Holdout viewed twice.
8, 16, 19. **Not measured.** Item 8 correctly stands as F4 context only (no Deribit). No verdict to change.
17. **ACCEPT as F1 veto logger only.** Pre-registered, read-only, collecting. No return claim until the frozen window is complete.

## Required fixes for the Backtester

1. Put gross bps and the S_FLOOR70 and S_BA14 (and S_BA4) rows in `B07-SUMMARY.md`, not only in each `results.md`. A reader of the summary cannot see that the FAILs survive the looser costs.
2. Treat the eight double-viewed holdouts, and the item 3 and 6 holdouts, as spent. No re-cost, re-cut, or variant drop on those windows. New tests go through a new hashed window (F2/F3 already exist for 1 and 9).
3. Clean leftover "70 floor" / "SOL measured all-in not measured (70 floor)" wording in item 1 and item 13 `results.md` Notes. After Amendment 1, SOL/alts PF is 160 fee-only, a lower bound.
4. Label item 3's S_BA14 row as 18 bps on the whole book, and keep weeks (not position-entries) as the t unit in the plan wording.
5. Keep the item 2 "Coinbase vs OKX, not Binance / not CryptoQuant" label on the summary line, not only the results title.
6. Do not present item 6 Arm T 4 bps residuals, or the shortened T windows, as a near-miss. If Arm T is ever rerun, finish the pre-registered 30-day window first and hash that rerun; this holdout stays as is.
7. Start F2 and F3 collectors on their registered dates (2026-12-05 and 2026-12-07) if Lead Brain still wants them; snapshot DefiLlama and EDGAR pulls with fetch times. F2 should be expected to end as insufficient sample. F1 stays record-only until the 60-day window and the pre-registered bar are done.
8. Write `fit_selection.json` before the holdout is printed, so the file times match the COMMON plan. This batch's primaries did not depend on that order, but the next one should.

No number in the summary table needed a correction.
