# M-0104 BTC stablecoin-supply filter

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Filters and vetoes** · Status: **descriptive only**

## CFO's note

This is a later, filter-only version of the stablecoin-supply idea: instead of trading Bitcoin from supply growth, it would only stand aside or allow trades as a filter. The idea is the same “dry powder” story, used more cautiously. The earlier money-making version was shelved, and this later filter plan was withdrawn as a single filter. It hasn't been measured. There is not enough data to say whether the filter would have helped.

| Field | Detail |
|---|---|
| Also known as | stablecoin-supply-btc-filter; F2 filter (later prereg) |
| What it is | A later single-filter version of stablecoin supply as a BTC filter, after F2 was shelved as a money arm. |
| Where the idea came from | Reuse of the Batch 07 stablecoin idea as a filter only. |
| Suggested by | Dec 3–4 veto preregs |
| Pre-registered / locked | backtests/preregs/2026-12-04-stablecoin-supply-btc-filter-prereg.md (F2 withdrawn amendment) |
| Run dates | B07-SUMMARY: F2 start 2026-12-05 is collection-only (scoring shelved) |
| PREREG file(s) | backtests/preregs/2026-12-04-stablecoin-supply-btc-filter-prereg.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data. The money-arm primary was shelved; the later filter prereg was withdrawn as a single filter in the amendment filename.
- **Results files listed:** raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0093](M-0093-stablecoin-supply-growth.md) Stablecoin supply growth (tested)

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md (research note; first 40 lines)</summary>

# Overseer 1 verdict: eight veto/filter pre-registrations (2026-12-04 set)
Reviewer: Crypto Overseer 1 (independent). Written 2026-12-03 ~23:50 MST (box clock, America/Denver).
Authority: block or shrink only; never loosen. Unknown on a safety check = REJECT.
Independence: I did not open any Overseer 2 or Overseer 3 file. The "USDC-only variant is blocked" fact in point 3 is quoted from the frozen batch-07 item 1 text (bytes above the File freeze, sha 8c826062...), not from an O3 review file.
Scope: preregs, PREREG-LOG rows (23:36 MST), the two cost amendments, F1/F2, item 1/17/19 text, loggers. No code was run by the Researcher; I ran none either except sha256sum and read-only inspection.

## A. Integrity checks (measured by me)
### A1. sha256 of every logged file (PREREG-LOG.md rows 94-102 vs files on disk)
| file | logged = on disk |
|---|---|
| common clauses | 05680bea14b404624baa50e450cd3d2b75f99ce79eed7143d8303bb640ca8f21 MATCH |
| (a) rug-dev | 0d6591b70c4fce124bcd77f5e20c1042ad5de14c75b586d242914f828f4d606a MATCH |
| (b) launch-bundle | a61db038e08d8cc41e7ed5ea635b3487907eddb8aa913ed0ffec7b786974b4dd MATCH |
| (c) pump-group | 07c9056238ceae1d82c0fae4d3df6fb6b069bf2c8ce1fba50974b40ffb2d9e6b MATCH |
| (d) macro | 925f13164b4237a22427fab448a62a8d357e88baf3a901365186acaaa0efee7f MATCH |
| (e) unlock | 00f81874f22db9719bbe288c3b2c2ace858969ce4f3547920d7355b0ac5cde71 MATCH |
| (f) Binance.US depth | 82dfa5e6330aa558e677128091f0567f7a545566022ab4ededb5b1b64cba9a56 MATCH |
| (g) stablecoin BTC | b2cc59e6f44457ee72f942c2e60ace8d7796a0bc318c7b8a994a4a84fc4404e4 MATCH |
| (h) F&G spread | c67527f2c9f26f1077fc615249d411640234d65614f6144bf70a287174151eee MATCH |
All nine: MATCH, chmod 444, file mtimes 23:35-23:36 MST = log time 23:36. The S1-S9 block is byte-identical (after blank-line strip) across all eight specs and the common file.
Also matched: Kraken-primary CEX amendment 1660d5a2a9a94fa6...3295650c; DEX measured-components amendment d8f115a3bbe94fe7...5e10c; 22:20 rule 924edd281658997d...c64b6b; forward windows eba36322...ac495; batch-07 freeze marker 8c8260624686710660a60c01d0f7d753b11ac1ef047908c3bcdfbd153f982d90 (bytes above "## File freeze", lines 1-419; the whole-file hash 9ac5a11a... differs because the freeze section is appended, as designed); DEPTH10 amendment 6cf0457c...; LOGGER amendment bac8f956...; macro plan and Amendments 1-4 (69a081eb, 07419490, 472e0542, 3db5eadc, 90d2fc80); trend_momentum 7051f946...; universe.json 951043c5...; live_event_check.py 219b4779...; MELT/bundle/clean/throwaway/stablecoin plans; exchange_account.txt; graveyard csv.
Two reference drifts (not integrity breaks): (i) (c) cites "Overseer 1 hash on file d09f5fdc..." for raw/research/2026-12-03-backup-whale-coordinated-pump-groups.md; the file on disk now hashes 027901b65c06..., so that note changed after my review (see C16). (ii) The DEX amendment file is named "...-2340-..." but was written/logged 23:33 MST; a file name that carries a later time than its log row is cosmetic but should be explained.

### A2. Retroactive-preregistration check (timestamps vs results files)
- (a),(b),(e),(f),(h): no results file exists for any of them. (f) data: the Backup logger has written Binance.US depth10 since about 23:11 MST Dec 3 (depth10/2026-12-04.csv.gz exists); the spec excludes everything before 2026-12-05 00:00 UTC and discloses one level-span snapshot (about 06:24 UTC) as the only look. No depth statistic or outcome was computed. Clean.
- (c): no results for the pump-group plan exist (folder holds data only). Clean at write time. The 14-day registered plan's window (2026-11-19 to 2026-12-02) lies inside (c)'s holdout; (c) already requires disclosure if that plan runs first.
- (d): results already existed before 23:36: macro results.md (23:05 MST) with the 2A multipliers and 2B stop-out rates. The spec discloses this: historical arm "PARTLY CONTAMINATED"; veto-value metrics on D1 full history and D2 were not seen. I accept that disclosure; the historical arm cannot be a clean test and the forward arm is the only clean one.
- (g): results already existed before 23:36 (b07-stablecoin-supply results.md final at 23:33 MST, 9 variants, holdout 2024-10-04 to 2026-12-03). The spec declares all history contaminated and registers forward only. Acceptable. But it quotes superseded numbers (see (g) and C11).
- (h): b07-fear-greed results exist (23:33) for a different question (extreme-fear entries); (h) is forward and descriptive. Clean.
No case of a result computed after the fact and presented as pre-registered.

### A3. Cost rule (point 5, details)
- Both amendment hashes match their files (A1). Both were logged in PREREG-LOG before the specs (rows 92, 93 vs 94-102).
- Binding CEX rule as relayed to me: max(taker both legs + measured p90 spread + 2x p90 slippage at $10k, 0.70% RT), then a 2x hurdle. Under the Kraken-primary amendment the taker leg is 2 x 0.80% = 160 bps, so the 0.70% floor can never bind while Kraken taker is 0.80%/side. It stays in the formula in all eight S1 texts: PASS on that point.
- The numbers in use are consistent with the p90 rule: _shared/cost_model.json gives Kraken BTC spread p90 1.949 bps, $10k slippage p90 1.5037 bps/side -> 160 + 1.949 + 2 x 1.5037 = 164.956 (ETH 160 + 0.660 + 2 x 0.9678 = 162.596). These match the 164.956/162.596 quoted in S1.
- GAP 1 (text): the amendment 1660d5a2 and S1 say "measured Kraken touch spread + size-aware slippage"; they do not say p90 or "2x p90 at $10k". The p90 / 2x p90 form lives only in the Backtester's batch amendment (test_plan-amendment-20261203-2326-KRAKEN-COST.md). The strictest rule wins, so p90 + 2x p90 applies; S1 must say so (C1).
- GAP 2 (sample): the cost model is 20 snapshots 5 s apart (about 100 s, evening, 22:18 MST). A p90 of 20 points is not a day-wide p90. It is harmless while the 160 bps fee basis dominates, but it cannot be quoted as a measured p90 for event minutes or thin hours (C1).
- Hurdle: 1.40% is 2 x the 0.70% floor. Under Kraken-primary the 2x hurdle is 2 x pass/fail, about 3.30% for BTC (2 x 164.956 bps). S1 says "must also pass at 2x the pass/fail cost": that is correct and stricter than a fixed 1.40%. State that 1.40% is the minimum, never the binding value (C1).
- DEX: amendment d8f115a3 gives per leg max(quote cost + network cost + MEV allowance, 2%), round trip = entry leg + exit leg (4% at the floor), 2x = twice that, null if a component cannot be measured. That equals max(measured, 2% per side) per leg: PASS. Caveats: the sources it names (Jupiter public quote, Jito tip floor, GeckoTerminal tape) are not on the S7 allowlist and S1 itself says they need Lead Brain's confirmation; the MEV term is a lower-bound heuristic with unknown recall. Neither can lower the 2% floor. (a) and (b) use "2% provisional floor when unmeasured", which is NOT the amendment's rule (null / BLOCKED); it is acceptable only because both specs also say every money verdict is BLOCKED (C3).



</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0104.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0104.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` | mentions 1 line(s): L5; e.g. “The single permitted item-1 forward filter is the Researcher's (g) total-supply BTC filter with a stop (`backt” |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/stablecoin-supply-btc-filter-prereg-amendment-20261203-2348-SINGLE-FILTER-F2-WITHDRAWN.md` | mentions 4 line(s): L2, L3, L4, L14; e.g. “id: stablecoin-supply-btc-filter-amendment-20261203-2348-SINGLE-FILTER-F2-WITHDRAWN” |
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L101` | filter spec (g) item 1 frozen BTC-only total-supply filter L1/L2 m=2 (sha b2cc59e6f444) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L114` | DATED AMENDMENT (g): Amendment to (g) BTC stablecoin-supply filter: single item-1 filter, F2 withdrawn, current Kraken-primary numbers, record-only (sha c8bd413558d9) |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 1 line(s): L21; e.g. “/ stablecoin-supply-btc-filter (differs from the Backtester's F2, which is the USDC_BTC variant) / top-tercile” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-stablecoin-supply-btc-filter-prereg.md` | listed in the catalog (prereg_path); mentions 2 line(s): L2, L3; e.g. “id: stablecoin-supply-btc-filter” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` | listed in the catalog (results_path) |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 2 line(s): L29, L117; e.g. “/ (g) stablecoin-supply-btc-filter / 2026-12-04-stablecoin-supply-btc-filter-prereg.md / b2cc59e6f44457ee72f94” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` | mentions 1 line(s): L17; e.g. “/ (g) stablecoin-supply-btc-filter / b2cc59e6f44457ee72f942c2e60ace8d / match /” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 1 line(s): L25; e.g. “/ Other frozen preregs that mention Jupiter only as part of the shared DEX cost wording (444; not a fee table)” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-stablecoin-supply/item1_trial_log.md` | mentions 1 line(s): L8; e.g. “3. L1 / L2 under the Researcher's (g) total-supply BTC filter with a stop (`preregs/2026-12-04-stablecoin-supp” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L422, L459; e.g. “### BTC stablecoin-supply filter” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1253; e.g. “/ Other / BTC stablecoin-supply filter / not enough data / — / raw/reviews/overseer-1/2026-12-04-veto-filter-p” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L141, L653; e.g. “/ M-0093 / Stablecoin supply growth / tested; insufficient sample (n=28) / Failed the pre-registered holdout a” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L171; e.g. “/ M-0104 / BTC stablecoin-supply filter / descriptive only / descriptive-only entry: no locked rule set or cod” |

Trail size: 15 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×2; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×1; Overseer review / clearance ×3; PREREG / plan ×2; PREREG-LOG row ×1; PREREG-LOG: amendment ×1; Results ×1; Study file ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
