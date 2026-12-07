# Batch 07 summary (updated 2026-12-03 23:53 MST, America/Denver; write-up and plan amendments only, no holdout re-run)
Overseer 2 confirmed FAIL on all 10 (`raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md`). Overseer 3 asked for the documentation in `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md`. Binding pass/fail cost: batch Amendment 1, Kraken PF (BTC 164.96 bps, ETH 162.60 bps, SOL/alts 160 bps fee-only lower bound on the spent holdouts; plus 2x). The 23:22 MST “Kraken primary” steering is **agent-relayed via Lead Brain** (Amendment 1 already says “the parent agent relaying the Owner at 23:22 MST”; that hashed file was not silently edited). Sensitivity columns only: S_FLOOR70 (70 bps) and S_BA14 (14 bps for BTC/ETH primaries and item 10; 18 bps for SOL primaries; item 3 S_BA14 is 18 bps on the whole book). Holm over 11 batch primaries (every Holm p = 1.0). t on items 3 and 10 is weekly excess (not position-entries). Details in each folder’s results.md / results.json. All 10 holdouts are spent and were not recosted again.

| item | folder / label | primary | holdout n | gross bps | net 70 bps (t) | net 14/18 bps (t) | net Kraken PF (t) | Holm p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | b07-stablecoin-supply | USDC_BTC | 28 | -53.33 | -123.33 (−0.98) | -67.33 (14; t −0.53) | -218.29 (−1.73) | 1.0 | FAIL (insufficient sample). F2 (this primary) is SHELVED as a money arm. |
| 2 | b07-coinbase-premium — Coinbase vs OKX global BTC-USDT | A_W7 | 17 | 220.91 | 150.91 (0.63) | 206.91 (14; t 0.87) | 55.95 (0.24) | 1.0 | CONTEXT ONLY (OKX global is not an allowed venue). FAIL / insufficient sample of the draft-spec run. |
| 3 | b07-xs-momentum J1K1 | co-primary | 314 entries / 104 wks | 56.27 /wk excess | 8.52 (0.13) | 43.99 (18 whole-book; t 0.67) | -52.87 (−0.80) | 1.0 | FAIL |
| 3 | b07-xs-momentum J2K2 | co-primary | 332 entries / 104 wks | -27.40 /wk excess | -50.24 (−1.03) | -33.28 (18 whole-book; t −0.68) | -79.60 (−1.62) | 1.0 | FAIL |
| 4 | b07-fear-greed | SOL_H7 | 5 | -730.89 | -800.89 (−2.72) | -748.89 (18; t −2.54) | -890.89 (−3.02) | 1.0 | FAIL (insufficient sample) |
| 6 | b07-15m-reversal | U_SOL (no-filter arm) | 13724 | 0.16 | -69.84 (−210.93) | -17.84 (18; t −53.87) | -159.84 (−482.75) | 1.0 | FAIL. Net ≤ 0 at PF, 2x and 14/18 on all arms; not at 4 bps for T_ETH / T_SOL. |
| 9 | b07-mstr-8k | event_24h | 68 | -13.16 | -83.16 (−3.48) | -27.16 (14; t −1.14) | -178.12 (−7.44) | 1.0 | FAIL (insufficient sample). Calendar split was 23 / 68 events. |
| 10 | b07-ethbtc-rotation | ETH_20_100 | 28 switches / 161 wks | 7.68 /wk excess | -3.81 (−0.16) | 5.38 (14; t 0.23) | -19.21 (−0.78) | 1.0 | FAIL (insufficient sample) |
| 11 | b07-liquidation-proxy | SOL_liq_proxy_24h | 72 | -35.37 | -105.37 (−2.31) | -53.37 (18; t −1.17) | -195.37 (−4.29) | 1.0 | FAIL (insufficient sample) and DISALLOWED as a buy/primary (no stop). |
| 12 | b07-hash-ribbons | ribbon_H90 | 8 | -437.10 | -507.10 (−0.59) | -451.10 (14; t −0.52) | -602.05 (−0.70) | 1.0 | FAIL (insufficient sample) |
| 13 | b07-sol-dex-volume | solana_dexvol_7d | 29 | -83.32 | -153.32 (−0.77) | -101.32 (18; t −0.51) | -243.32 (−1.23) | 1.0 | FAIL (insufficient sample) |

S_BA4 (4 bps, sensitivity only; from the same results.json rows, not a new run): item 1 −57.33 (t −0.45); item 2 216.91 (0.91); item 3 J1K1 53.54 /wk (0.82), J2K2 −28.71 /wk (−0.59); item 4 −734.89 (−2.49); item 6 U_SOL −3.84 (−11.59); item 9 −17.16 (−0.72); item 10 7.03 /wk (0.30); item 11 −39.37 (−0.86); item 12 −441.10 (−0.51); item 13 −87.32 (−0.44). No primary passes n ≥ 100, net > 0 and t > 3 at 70 bps, at 14/18 bps, or at 4 bps. (T_ETH and T_SOL are not primaries; see item 6 below.)

Not measured, needs forward collection: items 8 (context logging only; Deribit out, ToS), 16, 17 (F1 depth logger running, unscored until the frozen window closes), 19.

## (I) Tests ran on the draft spec, not the frozen file
The 10 item plans and COMMON cite the draft research spec sha256 `2958bbcc1b7075e827456251579b51f6bd8315f17ceaed09a10b43c5c0c7d32e` (22:59 draft). A hash-verified copy is at `archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` (sha256 re-verified at copy time). The Researcher’s frozen revision is claimed as `8c8260624686710660a60c01d0f7d753b11ac1ef047908c3bcdfbd153f982d90`. The live research file at archive time was `9ac5a11a7de515202e8f2926deff8e9fd3d2c323f4f50ae21d8e591f3dfe13e1` and still ends with that “bytes above File freeze” line; that freeze hash was not re-derived from the live file (the live text has changed since the freeze line was written). These FAILs are valid evidence on the **draft** rules. They do not test the frozen rules. Rule differences (Overseer 3 section 4), especially:

- Item 1: frozen = one BTC-only filter on total stablecoin supply with extra lag and a stop; tested = 9-variant family, primary USDC_BTC, no stop.
- Item 2: frozen = comparison venue must be Kraken or Binance.US, variant B dropped; tested = OKX BTC-USDT (global OKX, USDT-quoted) and variant B kept.
- Item 3: frozen = point-in-time Binance.US-listed universe with a Binance.US liquidity screen; tested = Coinbase USD top 20 by 30d volume.
- Item 6: frozen = negative control, no pass/fail row; tested = pass/fail rows on 6 variants.
- Items 9 to 13: frozen = event study / not a tradable rule / stop required; tested = no-stop trading rules.

## (J) Item 2 is context only
OKX global is not an allowed venue. Item 2 is context only (results relabelled). A retest needs **Kraken BTC-USD on unseen data** (this holdout is spent). Binance.US as a comparison venue waits on the Owner and is not used here.

## (K) SOL book (no “70 floor”; holdouts not recosted)
Stale “70 floor” SOL wording in items 1 and 13 was already removed. A short-session Kraken SOL/USD book was measured and recorded; spent holdouts stay at the 160 bps fee-only lower bound and were not recosted.

- Live public Depth(500) walk, 12 snaps ~5s apart at 2026-12-03 23:47–23:48 MST: numpy.percentile p90 spread 2.94933 bps, p90 slip/side 1.98734 bps, measured all-in 6.92402 bps, implied PF = 166.924 bps. File: `_shared/cost_model_kraken_SOL_2026-12-03-2347.json`. Sample is thinner than the 20-snap BTC/ETH cost_model from 22:18 MST.
- `forward/depth10_log.csv` Kraken SOL, n=6 pre-restart snaps (2026-12-04 06:24:58–06:49:58 UTC): spread min 1.4681, median 1.4878, p90 2.21485, max 2.9373 bps. The log has touch spread and 10-bps dollar depth, not $10k slippage, so PF cannot be taken from the log alone. File: `_shared/cost_model_kraken_SOL_depth10_log_2026-12-03-2352.json`.

## (L) machine() and stops
`b07engine.machine()` skips re-entry on the exit bar (`continue` while a position is open; “no same-bar re-entry”). For item 6 (1-bar holds) consecutive triggers skip every other bar. **No tested batch-07 rule has a stop.** Item 11 is therefore DISALLOWED as a buy rule or money primary (holdout numbers retained as context only).

## (M) Item 6 net ≤ 0, primary, and windows
U_SOL is the no-taker-filter arm and is the primary (fit gross t). Net ≤ 0 holds on every arm at the Kraken PF, at PF2x, and at S_BA14 (14/18 bps). It does **not** hold at the S_BA4 (4 bps fees-only) row for T_ETH (n=76, net +1.71 bps) or T_SOL (n=113, net +0.42 bps). S_BA4 omits spread and slippage and is sensitivity only. The primary U_SOL is still net negative at 4 bps (−3.84, t −11.59). Those 4 bps residuals are not a near-miss. Kraken Arm T trade windows were about 4.0 days (BTC, 386 bars, 2026-11-02 to 2026-11-06 00:30 UTC), 12.5 days (ETH, 1,200 bars, to 2026-11-14 12:00 UTC) and 16.8 days (SOL, 1,614 bars, to 2026-11-18 19:30 UTC), versus the planned 30 days.

Second computation (existing outputs, primary not re-selected): Arm U random-entry p at N=10,000 (the run used 1,000 because n>5,000). U_SOL holdout rand_p = 0.1250874912508749 (was 0.15384615384615385). Still not significant. File: `2026-12-03-b07-15m-reversal/recompute_armU_10000.json`.

## Item 3 second computation
On existing outputs, primaries not re-selected, 2026-12-03 23:46 MST: N=10,000 random-quintile draws and PBO S=16 (the run used 200 draws and S=8). J1K1 holdout rand_p = 0.11898810118988101 (was 0.12437810945273632). J2K2 holdout rand_p = 0.8306169383061693 (was 0.8208955223880597). PBO S=16 = 0.046775446775446775. The S=8 check is still 0.02857142857142857; Overseer 2 called that S=8 figure unverified. S=16 is the plan-count figure and is still not a pass. File: `2026-12-03-b07-xs-momentum/recompute_plan_counts.json`.

## Item 9 split
Calendar 70/30 of the eligible window produced 23 fit / 68 holdout events, not a 70/30 event-count split of the 91 events (~64 / 27). Amendment 2, sha256 `2b7daacffa0cc0c98e3ee002641c579a3cfd02e2333ebda12d18b9ba75fcca60`. Holdout spent, not re-cut.

## F2 shelved; item-1 trial log; collectors
Amendment 3, sha256 `c83e166b1e7ac4b143905b2c06c9531f3203e68aab8aa86857d3aabfc855451c`: F2 (USDC_BTC) is SHELVED — no scoring, no money arm. The single permitted item-1 forward filter is the Researcher’s (g) (Holm m=2 as registered). (g) is not coded or scored here. Daily DefiLlama pulls continue. Item-1 trial log: 9 historical variants + F2 (shelved) + L1/L2; sha256 `be3a05124ab363369117900d785bfe830a07ce10aa9acf1599272d09ad8a9396`.

Collectors (dry-run 2026-12-03 23:50 MST, no forward-log writes; they refuse to write before the start date, exit 2):

- `<brain-root>/backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.py` — start 2026-12-05 00:00 America/Denver.
- `<brain-root>/backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py` — start Monday 2026-12-07 00:00 America/Denver.

## (H) Pump-pattern overlap with (c)
Amendment to (c), sha256 `112766c77f33ab0e26e83e12124353e571c04a85819a06c573711e54cc27fa95`, filed before any run of (c). The 14-day pump-pattern window 2026-11-19 00:00 UTC to 2026-12-02 24:00 UTC sits inside (c)’s holdout (2026-10-10 to 2026-12-02) and is labelled **CONTAMINATED**. What was viewed: plan sha256 87c80378…c1c3 logged 22:13 MST; 160-pair Coinbase 1-min pull (universe 22:15:14 MST, fetch.log completed 23:02:58 MST); a crash-test of `run_pump.py` on 38 of 160 pairs whose outputs were deleted and not used for any choice (`deviations.md`); no results.md / results.json / LEDGER row. (c) was not run or scored. This amendment does not change the “no Binance data” rule.

## (N) F1 amendment and loggers
Amendment 4, sha256 `908a07b2ec611fb3fb2c537d1e6505187c69bae550983e3615fd8fd653670678`, logged 2026-12-03 23:50 MST, before any F1 score. Collection on the Kraken+Coinbase logger had already started at 2026-12-03 23:24:58 MST (disclosed, not hidden). The SOL book measurement is a cost record, not an F1 score.

- Binance.US depth is **descriptive context only**: never a cost source, never a veto input, never deciding a Kraken verdict (Lead Brain 23:35 / written approvals 23:45). Whether it can be a tighten-only veto waits on the Owner and is **not allowed yet**. Spec (f) is not coded or scored. The “no Binance data” rule is not narrowed to open a Binance.US veto or global Binance.
- Stored Binance.US depth10 files are truncated at about 4–5 bps for BTC, so a “depth within 10 bps” metric on that file is censored for BTC. If Binance.US depth is logged as context, use the D10 dollar-depth metric (prereg sha256 82dfa5e6…) or a deeper keyless REST call. F1 itself already uses Kraken Depth count=500 and Coinbase level=2.
- `spread_logger` 72-hour stop removed. Both loggers now use a pid/lock file (a second copy exits 3) and write a restart/gap line. Restarted once, old processes stopped first, exactly one of each running: spread pid 609045 (gap 91 s from last row 2026-12-04 06:51:08 UTC, started 23:52:38 MST); depth pid 609079 (gap 164 s from last row 2026-12-04 06:49:58 UTC, started 23:52:41 MST). Depth end remains first snapshot + 70 days (2027-02-12 06:24:58 UTC) so a restart does not extend the window.

F1 remains record-only until the warm-up (through 2026-12-10 23:24:58 MST) and the frozen 60-day window (to 2027-02-08 23:24:58 MST) close and the pre-registered bar is applied once. F3 first Monday 2026-12-07. F2 start 2026-12-05 is collection-only (scoring shelved).

## Other standing disclosures (unchanged)
Holdouts of items 1, 2, 4, 9, 10, 11, 12, 13 were first evaluated at PF 70 and re-costed once after Amendment 1 (`results_PF70_superseded.json` kept). Primaries are picked by gross t, which does not depend on cost, so the re-run selected nothing new. Approximate clock labels inside plan files (“~23:15”, “~23:35”, file names 2335/2326) are wrong; PREREG-LOG times are authoritative. Standing rule (Amendment 2, sha256 f0260a298095ae8d8d07e254a0274739bdcd044ce4f11658d9a9b80fbe60e0e5): `fit_selection.json` is written before any holdout is printed. This batch’s file times did not follow that order on the eight recosted items (disclosed; primaries unchanged).

## Waiting on the Owner
- Whether Binance.US depth may be a tighten-only veto input (not allowed yet).
- Whether “no Binance data” may be narrowed to global Binance only (not done).
- Whether Binance.US may be an item-2 comparison venue (retest specified here as Kraken BTC-USD on unseen data).

(f) and (g) are not coded or scored. No messages, no trades, no paper trading.
