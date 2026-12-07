---
reviewer: Crypto Overseer 3
reviewed: 2026-12-03 23:45 MST (America/Denver, UTC-7)
subject: Backtester batch-07 results, <brain-root>/backtests/2026-12-03-b07-_batch/B07-SUMMARY.md and 2026-12-03-b07-*/ (10 testable items, 11 batch primaries)
formed before reading: Overseer 1 and Overseer 2 reviews of these results (not opened)
work files: <workspace>/overseer3-b07/ (re-runs of all 10 run.py scripts against the Backtester's stored data)
---

# Verdict

**Overall: REJECT for money on every tested item. The FAIL results are ACCEPTED as valid evidence (no edge found), with 6 fixes to the paperwork and the forward plan.**

| item | what was tested | evidence verdict | money verdict |
|---|---|---|---|
| 1 stablecoin supply (USDC_BTC) | FAIL accepted | ACCEPT as evidence | REJECT |
| 2 Coinbase premium (A_W7) | FAIL accepted, but wrong reference venue (OKX global) | SHRINK (context only) | REJECT |
| 3 XS momentum J1K1, J2K2 | FAIL accepted | ACCEPT | REJECT |
| 4 Fear & Greed (SOL_H7) | FAIL accepted, n = 5 | ACCEPT (no information, not a finding) | REJECT |
| 6 15m reversal (U_SOL) | FAIL accepted; cost-control result | ACCEPT | REJECT |
| 9 MSTR Monday 8-K (event_24h) | FAIL accepted | ACCEPT | REJECT |
| 10 ETH/BTC rotation (ETH_20_100) | FAIL accepted | ACCEPT | REJECT |
| 11 liquidation proxy (SOL) | FAIL accepted | ACCEPT | REJECT |
| 12 hash ribbons (ribbon_H90) | FAIL accepted, n = 8 | ACCEPT (no information) | REJECT |
| 13 SOL DEX volume | FAIL accepted | ACCEPT | REJECT |
| 8, 16, 17, 19 | not measured | n/a | REJECT until forward data exists (17 stays veto-only) |

# What I checked and found

## 1. Numbers reproduce
- I copied every `run.py` plus the shared code to `<workspace>/overseer3-b07/` (data folder symlinked, so same stored data) and re-ran all 10. Each one re-produced the primary, trade count, gross, net, t and verdict exactly. For items 1, 2, 4, 6, 9, 10, 11, 12, 13 the whole `rows` block in results.json is byte-identical in JSON form. Item 3 re-ran to 314 entries / 104 weeks / -52.87 bps / t -0.80 (J1K1) and 332 / 104 / -79.60 / t -1.62 (J2K2), matching the summary.
- The only differences are gate G5 (null in a fresh run, filled in by `batch_holm.py` afterwards). That is expected.
- Trade CSVs vs summary (primary, holdout, recomputed from `exports/trades_all_variants.csv`): item 1 n 28 / gross -53.33 / net -218.29 / t -1.73; item 2 17 / +220.91 / +55.95 / 0.24; item 4 5 / -730.89 / -890.89 / -3.02; item 6 13,724 / +0.16 / -159.84 / -482.75; item 9 68 / -13.16 / -178.12 / -7.44; item 11 72 / -35.37 / -195.37 / -4.29; item 12 8 / -437.10 / -602.05 / -0.70; item 13 29 / -83.32 / -243.32 / -1.23. All match the summary table.
- Holm: the smallest one-sided p across the 11 primaries is 0.4086 (item 2). Times 11 is above 1, so every adjusted p is 1.0 whatever the correction. The Holm column is correct and not informative.

## 2. Cost
- `cost_model.json` (measured 2026-12-03 22:18 MST): Kraken BTC p90 spread 1.949 + 2 x 1.504 slippage = 4.956 bps; ETH 0.660 + 2 x 0.968 = 2.596 bps. PF = 160 + measured = 164.956 (BTC) and 162.596 (ETH). Matches the summary and amendment 52139e3f…648e.
- SOL and other alts have no measured Kraken book: PF = 160 fee-only, labelled a lower bound. That is above the 0.70% (70 bps) floor and the amendment says any PASS would be downgraded to BLOCKED. PF2x = 2 x PF is computed and shown for every item (BTC 329.91, ETH 325.19, alts 320). The 70 bps floor is shown only as sensitivity.
- Cost is applied as `net = gross - RT` per trade (half per side), so net t is just the gross t shifted by a constant. Every item also fails at the old 70 bps floor, at 2x, and at the Binance.US sensitivity figures where those are shown. Gross-only t at the holdout is also small: item 1 -0.42, item 2 +0.93, item 9 -0.55, item 11 -0.78, item 12 -0.51, item 13 -0.42, item 6 +0.49. The failures are not a cost artifact; there is no gross signal either.
- Stale text, minor: item 1 and item 13 `spec_notes` still say "SOL measured all-in cost not measured (70 floor)". The PF actually used is 160. Fix the note.
- Request: measure Kraken SOL/USD (touch spread and $10k slippage). `depth10_log.csv` already has Kraken SOL books now, so this is cheap. It removes the "lower bound" label for SOL items and item 3 alts.

## 3. Look-ahead and overfitting (code read)
- Daily DefiLlama / mempool series dated D are used at the open of D+2; alternative.me at D+1; price signals trade at the next bar open; all rolling windows use only prior data (`shift(1)` on the quantile and median in item 11; rolling windows end at D in items 1, 4, 12, 13). I found no look-ahead in the signal construction.
- Item 9: entry bar = first hourly open at or after max(09:00 ET, EDGAR acceptance), so strictly after the filing. Amendment 1 (8-K table classification) was logged at 23:16 before any item-9 return statistic.
- Primary chosen by highest fit GROSS t, so cost can't change which variant is primary. Holdout is 30% by time, scored in a single script run. Within-item families are small (6 to 9 variants) and DSR / PBO are reported; item 1 PBO 0.628 and DSR 0.009 say the fit-selected winner did not generalise, which the holdout confirms (fit gross +329.9 bps, holdout -53.3).
- Limits that matter for what these results mean:
  - Item 2 holdout n = 17 gross +220.9 bps (t 0.93, random-entry p 0.27) is the only positive net at PF (+55.95 bps, t 0.24). It is -109.0 bps at PF2x. n is far below 100.
  - Items 1, 2, 4, 9, 10, 11, 12, 13: n or independent weeks too small for the 100+ / t>3 gate by design. Item 4 t -3.02 on n = 5 and item 11 t -4.29 on a net-of-cost shift are not independent negative findings; they come from the cost constant.
  - Item 3: 314 / 332 "entries" are 4 correlated names per week; the real sample is 104 weeks. Gross excess +56.3 bps/wk (J1K1) against 120.8 bps/wk of turnover cost. At 70 bps floor it is +8.5 bps/wk, t 0.13. Phase and reversal secondaries are all within noise.
  - Item 6: t -482.75 is mechanical (sd of 38.8 bps per trade, constant 160 bps cost). It carries no information beyond "gross is 0.16 bps". Gross t is +0.49 and random-entry p 0.15.
  - State machine in `b07engine.machine` skips re-entry on the bar where a trade exits (`continue`), so on consecutive red bars item 6 skips every other trigger. Effect on gross is nil here (0.16 bps) but it deviates from "long at next open after each trigger". Disclose.
  - DefiLlama history (items 1, 13) is pulled once and may be revised. D+2 lag reduces but does not remove the risk. F2 stores each pull with its fetch time, which fixes it going forward.
  - None of the 10 rules includes a stop. The team rules require a stop with every buy at 0.5% risk and R:R 1.5. A PASS would not have been deployable as coded (the R:R >= 1.5 rule is measured gross, planned target distance over planned stop distance, and needs a stop to exist). All are FAIL so it does not change a verdict, but it should be stated in B07-SUMMARY.

## 4. Pre-registration and hashes
- All 14 b07 hashes in `PREREG-LOG.md` re-computed and match the files: COMMON 49aca66b…, 10 item plans, item 9 amendment 73bcb2ed…, batch Amendment 1 52139e3f508906e48be987a823b0bb0383eba23e81afe1057ed226abaef8648e, F1–F4 eba36322b078b8dd0ddd515128075d39f4633c01721eb29858a3098caddac495. Plan files are chmod 444 with mtime 23:09–23:10 (COMMON 23:09:16, item plans 23:10:01); amendment and F1–F4 23:23:29. Data files start 23:10–23:11, so the plans were frozen before the first fetch finished, but only by seconds. I accept it; note it.
- Clock labels: the plans say "Written ~23:15" and the item 9 amendment file is named "2335"; PREREG-LOG times are authoritative, as the summary says.
- **Spec lineage gap (needs a fix).** COMMON cites the draft spec sha256 2958bbcc… (22:59 draft). The Researcher's frozen revision is 8c8260624686710660a60c01d0f7d753b11ac1ef047908c3bcdfbd153f982d90 (file frozen 23:15; the file now on disk still ends with that "bytes above" line). The 10 item plans were written against the draft. I diffed the "Falsifiable rule" lines (draft copy in `<workspace>/overseer3-batch7/sweep.md` vs the frozen file): all 10 items changed. What was tested differs from the frozen spec in these ways:
  - Item 1: frozen = one BTC-only filter on total stablecoin supply with extra lag and a stop; tested = 9-variant family, primary USDC_BTC, no stop.
  - Item 2: frozen = comparison venue must be Kraken or Binance.US, variant B dropped; tested = OKX BTC-USDT (global OKX, USDT-quoted) and variant B kept.
  - Item 3: frozen = point-in-time Binance.US-listed universe with a Binance.US liquidity screen; tested = Coinbase USD top 20 by 30d volume.
  - Item 6: frozen = negative control, no pass/fail row; tested = pass/fail rows on 6 variants.
  - Items 9 to 13: frozen = event study / not a tradable rule / stop required; tested = no-stop trading rules.
  So these FAILs are valid evidence on the draft rules. They do not test the frozen rules, and the summary should say so. The frozen versions that matter are being tested forward in the Researcher's 2026-12-04 preregs.
- Item 2 data rule: OKX global is not on the allowlist (Coinbase, Kraken, Binance.US). Reference should have been Kraken BTC-USD or Binance.US BTC-USD. Flag; item 2 is context only.

## 5. Double holdout viewing
- Confirmed in the files: `results_PF70_superseded.json` and `run_PF70_superseded.log` (23:18–23:20) exist for items 1, 2, 4, 9, 10, 11, 12, 13; items 3 and 6 have none (first viewed at the Kraken cost, 23:25–23:30). The disclosure is accurate.
- Compared old vs new for all 8: same primary, same n, same gross, same FAIL. Only the cost changed (70 -> 160+), and a higher constant cost can only lower net. At the 70 bps view none passed either (t70: item 1 -0.98, item 2 +0.63, item 4 -2.72, item 9 -3.48, item 10 -0.16, item 11 -2.31, item 12 -0.59, item 13 -0.77).
- Ruling: FAIL-to-FAIL cannot inflate an edge and nothing was re-selected. The double view does not matter for these results. It would matter only for any retest, which needs fresh data, and forward windows F2/F3 provide that.

## 6. Forward loggers and plans
- `forward/depth_logger.py`: public REST only (Kraken `/0/public/Depth`, Coinbase Exchange `/products/<id>/book`), no key, no account, no order endpoint. `depth10_log.csv` has data from 06:24:58 UTC (23:24 MST). Process running (PID 578868). I called Kraken Depth live: 500 levels cover 294 bps (BTC bid) to 1,666 bps (SOL), so "depth within 10 bps" is not truncated by the count cap. Coinbase level 2 returns the full book. Good.
- `_shared/spread_logger.py` is also keyless public REST but has `MAX_HOURS = 72` (started 22:10 on 12-03; stops about 22:10 on 12-06). F1 says spread logging "continues via the already-running spread_logger". It does not continue past 72 hours. The depth logger also logs touch spread, so no data is lost, but the plan text is inaccurate. Fix by amendment.
- Both loggers are plain `nohup` Python with no supervisor. A box replacement or a crash silently ends collection, and F1 needs 7 warm-up days plus 60 days. Add a restart check (gap detector on timestamps) and say so in the plan.
- F1 holdout bar (100 vetoed independent hours, Welch t > 3, Holm over 2) is stated before data and is fine. F2 freezes USDC_BTC, which was the weakest of the 9 on holdout; freezing the fit-selected variant is the correct pre-registered choice, but expected n is under 100 per year, so F2 is record-only and cannot reach the bar. F3 needs 50 forward events at a weekly rate (about a year). Item 1 forward collection daily and item 9 on Mondays are as pre-registered in F2/F3. No account, funds or orders anywhere in these plans.

## 7. Binance.US correction (already sent to the Backtester; recorded here)
- F1 section text ("NOT the Binance.US depth10 logger output (team rule: no Binance price data)"), COMMON line 10 and Kraken amendment line 14 all misread the data rule. The team rule bans only GLOBAL Binance. Coinbase, Kraken and Binance.US data are allowed, and Binance.US is the venue the Owner trades on, so it is relevant to the depth veto. This corrects a misread rule and loosens no limit.
- Scope, per Lead Brain's written approval (`decisions/2026-12-04-lead-brain-written-approvals.md`): Binance.US keyless public quotes and depth may be logged forward as descriptive data or as a tighten-only veto input, labelled "Binance.US". It is never a cost source and never feeds a Kraken verdict. Kraken Pro stays the pass/fail cost venue (batch Amendment 1). So the Binance.US depth arm can only block or shrink a Kraken-venue entry; it cannot make a Kraken result pass, and its 14/18 bps figures stay sensitivity rows.
- Technical note for the fix: the stored Binance.US depth10 file (`raw/quotes/binanceus/depth10/2026-12-04.csv.gz`) keeps only 10 levels, which the Researcher's prereg 82dfa5e6... measured as about 4.2 to 4.6 bps of mid for BTC and 6.6 to 7.9 bps for ETH. The "depth within 10 bps" metric is censored on that file for BTC/ETH. Use the Researcher's D10 dollar-depth metric for Binance.US (`preregs/2026-12-04-binanceus-depth-veto-prereg.md`, logged 23:36) or add a keyless Binance.US REST depth call with limit 500 or more. F1's Kraken/Coinbase arm stays the primary-venue test. Keep the arms in separate Holm families, as the Researcher's file does. F1 is immutable, so the correction goes in a dated, hashed amendment (deadline from the Backtester instruction: 2026-12-05 00:00 UTC, before any forward data is read).

# Fixes requested (all documentation or plan changes; none loosens a rule)
1. B07-SUMMARY: state that tests ran on the draft spec (2958bbcc…) rules and list the differences from the frozen file 8c826062… (section 4 above).
2. Item 2: relabel as context only; reference was OKX global BTC-USDT, not an allowed venue. A compliant retest uses Kraken or Binance.US BTC-USD and needs unseen data.
3. Fix stale "(70 floor)" notes in items 1 and 13; measure Kraken SOL/USD book (cost_model) and relabel SOL PF as measured.
4. Disclose the `machine()` no-re-entry-on-exit-bar behaviour (item 6) and that no rule had a stop.
5. Item 6: write that net <= 0 is confirmed at PF, PF2x and S_BA14 for all arms, but NOT at S_BA4 (fees only) for the two taker-filter arms: T_ETH +1.71 bps (n 76) and T_SOL +0.42 bps (n 113) gross-minus-4. S_BA4 omits spread and slippage and is sensitivity only. Also state that the primary U_SOL is the no-taker-filter arm (chosen by fit gross t because n is large); the spec's taker rule is the T arms with 30 days requested and only about 4.0 (BTC), 12.5 (ETH) and 16.8 (SOL) days of Kraken trades fetched (windows in results.json `arm_T_windows`).
6. F1 amendment (dated, hashed, before data is read): Binance.US correction framed as descriptive / tighten-only veto, never a cost source (section 7), spread_logger 72-hour limit, restart/gap check for both loggers.

# Not checked
- Raw 8-K classification regex for item 9 (91 purchase Mondays) was not independently re-derived; re-run reproduces the Backtester's counts from the stored EDGAR files only.
- Data were not re-fetched; the re-runs use the Backtester's stored snapshots. Vendor data revisions are not testable now.
