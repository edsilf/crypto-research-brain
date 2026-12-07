# M-0147 Throwaway funding-chain veto v2 (MELT dev wallets)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **tested**

## CFO's note

This is a planned negative filter on new pump.fun coins: it would flag a launch when the developer wallet was funded only seconds before the token was created, or when that wallet and its two funders are all brand-new and first seen together. The idea is that a throwaway funding chain may mark a higher-risk launch. It is a classification screen only (does a flagged coin end up high-risk more often?), not a money book, and it hasn't been run yet. Review cleared a backtest-only screen that cannot produce a money verdict, and the later check is expected to have too few flagged cases to judge well. There are no results to report.

| Field | Detail |
|---|---|
| Also known as | throwaway-funding-veto; 2026-12-06-throwaway-funding-veto; TFV-F1; TFV-F2; funded just before launch; throwaway chain at launch |
| What it is | A negative filter on new pump.fun coins: veto when the dev wallet was first funded 0 to 600 seconds before the mint (F1), or when the dev wallet and its two funders are all fresh (<= 15 signatures at mint time) and first seen within 600 seconds of each other (F2 at launch). Classification only: does a flagged coin end up high-risk more often. Holm m = 3; unknown wallets are their own row and never counted clean; VETO+UNKNOWN sensitivity row. |
| Where the idea came from | Backup Researcher whale note (ranked item 2); Dec 3 plan kept by hash 9dc8bd0f, with the hindsight F2 replaced. |
| Suggested by | the Owner via the Crypto Backtester (CB-1 resume), Dec 6, 2026; Overseer 3 review b68f65ab74fa0d83 |
| Pre-registered / locked | PREREG 5f73e9b8bb74 logged Dec 6, 2026 3:04 PM MST; Overseer 3 clearance with conditions 3:11 PM MST (review b68f65ab74fa0d83); pull files logged 4:22 PM MST (label-blind); CODE LOCK row 4:23 PM MST (CODE-HASHES 0b7cd894); Overseer 3 post-lock row and Lead Brain row Dec 6 4:32 to 4:34 PM MST (review 52b0e5ffe31b6cf1) |
| Run dates | Dec 6, 2026 4:33 PM MST (one run; first and only label read) |
| PREREG file(s) | backtests/2026-12-06-throwaway-funding-veto/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** holdout flagged 46 of 74 measured (under 100): INSUFFICIENT SAMPLE; measured sample 245 of 565 devs; mint-day mood mostly Rising (SOL trailing 90-day)
- **In plain words:** CLASSIFICATION SCREEN, DEX tokens, NOT EXECUTABLE BY the Owner, money verdict BLOCKED. Backtest only. Result: INSUFFICIENT SAMPLE (holdout flagged 46, needs 100; no verdict). v2 counts: 565 devs traced (85 re-traced with Helius free tier), F1 147, F2 at launch 9, VETO 152, unknown for F1 22, VETO unknown 319 (56% of devs lack a complete chain). Measured VETO sample 245: flagged tokens are 85.5% high-risk vs 90.3% of unflagged (risk ratio 0.95, 0.86 to 1.04, placebo p 0.88); holdout 1.12 and first 70% 0.88 (descriptive only). 130 of 214 high-risk tokens flagged, 22 of 31 not-high tokens flagged. No verdict (INSUFFICIENT SAMPLE); the descriptive risk ratio 0.95 is not a claim either way. The F2_HIND row (1 flagged dev) is not meaningful. The Dec 3 figure 95 was a hindsight union. What-if and fee tables: NOT APPLICABLE (no trades). Helius credits assumed 1 per call (4,970), not checked on the dashboard.
- **On disk now (backtests/2026-12-06-throwaway-funding-veto):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-06-throwaway-funding-veto/results.md; backtests/2026-12-06-throwaway-funding-veto/results.json; backtests/2026-12-06-throwaway-funding-veto/results/per-trade-flags.csv; backtests/2026-12-06-throwaway-funding-veto/COUNTS-v2.json; backtests/2026-12-06-throwaway-funding-veto/data/EXTENSION-MANIFEST.json; backtests/2026-12-06-throwaway-funding-veto/PREREG.md; backtests/2026-12-06-throwaway-funding-veto/LOCK-NOTE-for-O3.md; raw/reviews/overseer-3/2026-12-06-cb1-postlock-review.md; backtests/STATUS-CB1-2026-12-06.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0146](M-0146-pulse-taker-flow-veto-and-fading-set-v2.md) Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH) (tested); [M-0051](M-0051-unique-wallet-growth.md) Unique-wallet growth (tested); [M-0052](M-0052-wallet-concentration.md) Wallet concentration (descriptive only)

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-06-throwaway-funding-veto/results.md</summary>

# CLASSIFICATION SCREEN, DEX tokens, NOT EXECUTABLE BY the Owner, money verdict BLOCKED

Throwaway funding-chain veto v2 (F1 funded just before launch, F2 throwaway chain at launch, VETO = F1 or F2). Negative filter only; nothing here trades. Pending Overseer review; never self-approved. GROSS and net: net is not measured; no Kraken or Binance.US cost row applies.

Verdict: INSUFFICIENT SAMPLE (flagged < 100 or unflagged < 100 in the measured sample or the holdout for at least one hypothesis); no verdict, no risk ratio as a claim

Dev identity: the dev wallet is the MELT mint&swap trader taken from the token's first transactions (mint-time data); the MELT creator field is a constant and unused. Source of traces: Solana public RPC (and Helius free plan for the too-active wallets: 85 devs). Extension manifest: stop reason flag_stop 150 >= 150; trace sha256 3dde3ea4a76b20b5fa4385e6f1aa118168ff473a0588259ec36d90c6c213be33.
Counts (registered v2 definitions; the earlier 95 was the Dec 3 F2-hindsight union): {"devs_traced": 565, "F1_known": 543, "F2_chain_evaluable": 137, "unknown_for_F1": 22, "F1_flagged": 147, "F2_at_launch_flagged": 9, "VETO_flagged": 152, "F2_HIND_descriptive": 1, "helius_traced_devs": 85}. Cumulative N on the log at launch >= 3348; n_trials 3.

Unknown wallets (T3) are their own row, never counted clean; the exclusion of very active wallets (public RPC: more than 3,000 signatures; Helius pass: more than 60,000 signatures) rests on activity as of the pull date (after launch), a hindsight selection. 85 too-active devs were re-traced with Helius free tier, label-blind.

| hypothesis | measured n | flagged | unflagged | base rate | flag share | risk ratio (95% CI) | MH OR (95% CI) | placebo p | Holm p | holdout flagged / unflagged | unknown row (count, share, high rate after join) | gates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 540 | 147 | 393 | 0.852 | 0.272 | INSUFFICIENT SAMPLE | | | | 42 / 120 | 22, 0.039, 0.864 | INSUFFICIENT SAMPLE |
| F2 | 136 | 9 | 127 | 0.868 | 0.066 | INSUFFICIENT SAMPLE | | | | 6 / 36 | 428, 0.758, 0.843 | INSUFFICIENT SAMPLE |
| VETO | 245 | 152 | 93 | 0.873 | 0.620 | INSUFFICIENT SAMPLE | | | | 46 / 28 | 319, 0.565, 0.831 | INSUFFICIENT SAMPLE |

## What if I had started ($1,000 on Dec 6 2025, Dec 6 2021 and Dec 6 2016, latest close, after fees, beside buy-and-hold)

NOT APPLICABLE. This is a classification study of a negative filter on pump.fun tokens (MELT window 2024-12-09 to 2025-02-28): it holds no position and has no equity curve, and the data do not reach Dec 2025, Dec 2021 or Dec 2016. No money figure is produced (money verdict BLOCKED).

## Descriptive rows (not gates)
```
{
 "VETO_plus_UNKNOWN (every unknown treated as vetoed; sensitivity only)": {
  "n": 562,
  "flagged": 469,
  "unflagged": 93,
  "base_rate": 0.8523131672597865,
  "flag_share": 0.8345195729537367,
  "confusion": {
   "tp": 395,
   "fp": 74,
   "fn": 84,
   "tn": 9,
   "precision": 0.8422174840085288,
   "recall": 0.824634655532359,
   "fpr": 0.891566265060241,
   "base_rate": 0.8523131672597865,
   "flagged": 469
  },
  "risk_ratio": 0.9324550715808712,
  "rr_ci": [
   0.8631752903052742,
   1.0072953550482038
  ],
  "mh_or": 0.5335668449197862,
  "mh_ci": [
   0.2506475312406693,
   1.1358323642306105
  ]
 },
 "F2_HIND (Dec 3 hindsight; descriptive only; not meaningful, 1 flagged dev)": {
  "n": 540,
  "flagged": 1,
  "unflagged": 539,
  "base_rate": 0.8518518518518519,
  "flag_share": 0.001851851851851852,
  "confusion": {
   "tp": 1,
   "fp": 0,
   "fn": 459,
   "tn": 80,
   "precision": 1.0,
   "recall": 0.002173913043478261,
   "fpr": 0.0,
   "base_rate": 0.8518518518518519,
   "flagged": 1
  },
  "risk_ratio": 1.1742919389978215,


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0147.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

NOT APPLICABLE because it is a classification screen on pump.fun DEX tokens (NOT EXECUTABLE BY the Owner; none of the five the Owner's jurisdiction spot venues lists them), with no fills; result INSUFFICIENT SAMPLE (no verdict). Source: `backtests/2026-12-06-throwaway-funding-veto/results.md`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested Dec 6, 2026 (CB-1): result INSUFFICIENT SAMPLE (holdout flagged 46, needs 100), counted as a failed result (no verdict); no $1,000 what-if because it is a classification screen on a pump.fun DEX token cohort (NOT EXECUTABLE BY the Owner), not a continuous Coinbase or Kraken price series

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-06-throwaway-funding-veto/results.md`, section "Market conditions (hindsight labels, REGIME-RULE view 1 on SOL: trailing 90-day move of SOL's Coinbase daily close up to the day before the mint; Rising > +15%, Sideways within +/-15%, Falling < -15%)" (descriptive only; quoted as written).

Mood labels of all 565 traced devs' mint days: Falling 35, Rising 437, Sideways 93. Measured VETO sample only, split by mint-day mood and by mint month:

| mood | measured n | flagged | unflagged | high rate flagged | high rate unflagged | difference (flagged minus unflagged) |
|---|---|---|---|---|---|---|
| Falling | 13 | 5 | 8 | 100.0% | 100.0% | +0.0 points |
| Rising | 190 | 116 | 74 | 81.0% | 89.2% | -8.2 points |
| Sideways | 43 | 31 | 12 | 100.0% | 83.3% | +16.7 points |

| month | measured n | flagged | unflagged | high rate flagged | high rate unflagged | difference (flagged minus unflagged) |
|---|---|---|---|---|---|---|
| 2024-12 | 50 | 31 | 19 | 67.7% | 94.7% | -27.0 points |
| 2025-01 | 135 | 83 | 52 | 88.0% | 86.5% | +1.4 points |
| 2025-02 | 61 | 38 | 23 | 94.7% | 91.3% | +3.4 points |

The split tables count 246 measured devs against 245 in the main table: one measured dev has no label row in the join and is dropped by the runner but kept in this file. Fees are not mood-split: a classification study has no trade P&L. Cells under about 30 tokens are noise and are shown only so nothing is hidden.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-whale-deep.md` | listed in the catalog (research_path) |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-bloodline-sort-audit.md` | listed in the catalog (research_path) |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-worked-lineage-traces.md` | listed in the catalog (research_path) |
| 2026-12-06 | Amendment / addendum | `backtests/2026-12-06-throwaway-funding-veto/ADDENDUM-20261206-1512-EXTENSION-TIME-CAP.md` |  |
| 2026-12-06 | Study file | `backtests/STATUS-CB1-2026-12-06.md` | listed in the catalog (results_path); mentions 1 line(s): L14; e.g. “/ Throwaway funding-chain veto (backup whale 2) / OPEN, never run on labels. NEW PREREG v2 filed 15:04 MST, sh” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-cb1-postlock-review.md` | listed in the catalog (results_path) |
| ~2026-12-06 15:02 | Appendix A (counts) | `backtests/2026-12-06-throwaway-funding-veto/APPENDIX-A-counts.json` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-06-throwaway-funding-veto/count_flags.py` |  |
| ~2026-12-06 15:04 | PREREG / plan | `backtests/2026-12-06-throwaway-funding-veto/PREREG.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); spec file |
| 2026-12-06 15:04 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L307` | throwaway-funding-veto APPENDIX A counts only (376 traced devs; F1 94, F2 1, F1 or F2 95; labels NOT read) (sha bcfe8b642e1c) |
| 2026-12-06 15:04 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L308` | throwaway-funding-veto PREREG v2 (F1, F2-at-launch, union; Holm m=3; classification only; DEX money BLOCKED; BACKTEST ONLY) (sha 5f73e9b8bb74) |
| ~2026-12-06 15:05 | Review packet for Overseer 3 | `backtests/2026-12-06-throwaway-funding-veto/REVIEW-PACKET-for-O3.md` |  |
| 2026-12-06 15:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L310` | throwaway-funding-veto REVIEW PACKET for Overseer 3 (shas, registered design, counts-only appendix, 5 disclosed points; NOT a clearance; no code lock yet) (sha f20a56bc7a01) |
| 2026-12-06 15:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L311` | CB-1 STATUS memo: which Dec 3 pulse/whale items are done, superseded or open (no result, rule or file edited; nothing run) (sha be7fc93b5fa1) |
| 2026-12-06 15:07 | PREREG-LOG row | `backtests/PREREG-LOG.md#L312` | throwaway-funding-veto dated addendum: extension time cap 6 h to 2.5 h (stop rules (a) and (c) and all definitions unchanged; logged before the pull started) (sha 144da04802ba) |
| 2026-12-06 15:11 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L314` | throwaway-funding-veto clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, CLASSIFICATION SCREEN/descriptive; PREREG prefix 5f73e9b8bb7407e2; (sha b68f65ab74fa) |
| 2026-12-06 15:28 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L328` | throwaway-funding-veto count_flags.py (Appendix A counts script, Dec 3 hindsight F2 version; sha logged per O3 T4) (sha 210b7c7fbfb5) |
| ~2026-12-06 15:34 | Study file | `backtests/2026-12-06-throwaway-funding-veto/run.sh` |  |
| ~2026-12-06 16:04 | Study folder (grouped) | `backtests/2026-12-06-throwaway-funding-veto/data/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:22 | Code lock / hashes | `backtests/2026-12-06-throwaway-funding-veto/CODE-HASHES` |  |
| ~2026-12-06 16:22 | Counts (Appendix A input) | `backtests/2026-12-06-throwaway-funding-veto/COUNTS-v2.json` | listed in the catalog (results_path) |
| ~2026-12-06 16:22 | Study folder (grouped) | `backtests/2026-12-06-throwaway-funding-veto/code/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:22 | Code lock / hashes | `backtests/2026-12-06-throwaway-funding-veto/data/EXTENSION-MANIFEST.json` | listed in the catalog (results_path) |
| ~2026-12-06 16:22 | Self-test | `backtests/2026-12-06-throwaway-funding-veto/selftest-output.txt` |  |
| ~2026-12-06 16:22 | Self-test | `backtests/2026-12-06-throwaway-funding-veto/selftest-result.json` |  |
| 2026-12-06 16:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L339` | throwaway-funding-veto PULL FILE: public-RPC extension trace (565 devs, stop rule c reached) (sha 3dde3ea4a76b) |
| 2026-12-06 16:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L340` | throwaway-funding-veto PULL FILE: Helius free-tier trace of the 85 too-active dev wallets (3,380 calls this pass, 4,970 assumed credits in total at 1 credit per call, und (sha 1ab6edcff04e) |
| 2026-12-06 16:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L341` | throwaway-funding-veto PULL CODE: public-RPC fetcher (sha b21829385e62) |
| 2026-12-06 16:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L342` | throwaway-funding-veto PULL CODE: Helius fetcher (reads key from the env file, redacts errors) (sha 0bd34284f28f) |
| 2026-12-06 16:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L343` | throwaway-funding-veto PULL MANIFEST: pull numbers, public and Helius trace shas, list of the 85 wallets traced with Helius, call and credit counts (sha 39488014be7a) |
| 2026-12-06 16:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L346` | throwaway-funding-veto REAL v2 COUNTS (label-blind; run_throwaway_v2.py counts; labels_read false): 565 devs, F1 flagged 147 of 543 known, F2-at-launch 9, VETO 152, unkno (sha 6c0eb7856936) |
| ~2026-12-06 16:23 | Study file | `backtests/2026-12-06-throwaway-funding-veto/LOCK-NOTE-for-O3.md` | listed in the catalog (results_path) |
| 2026-12-06 16:23 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L348` | CODE LOCK throwaway-funding-veto v2 runner (fetchers, run_throwaway_v2.py, guard, stats, run.sh); no label opened, no run (sha 0b7cd894efc2) |
| 2026-12-06 16:26 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L350` | throwaway-funding-veto clearance: LEAD-BRAIN (CFO) SECOND KEY (status CLEARED, BACKTEST RUN ONLY; PREREG prefix 5f73e9b8bb7407e2; CODE LOCK 0b7cd894efc22f1d) (sha 0b7cd894efc2) |
| 2026-12-06 16:32 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L355` | throwaway-funding-veto O3 POST-LOCK CLEARED: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, CLASSIFICATION SCREEN, no PASS/CANDIDATE/paper; PREREG  (sha 0b7cd894efc2) |
| ~2026-12-06 16:33 | Study folder (grouped) | `backtests/2026-12-06-throwaway-funding-veto/logs/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:33 | Results | `backtests/2026-12-06-throwaway-funding-veto/results.json` | listed in the catalog (results_path) |
| ~2026-12-06 16:33 | Study folder (grouped) | `backtests/2026-12-06-throwaway-funding-veto/results/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:33 | Study file | `backtests/2026-12-06-throwaway-funding-veto/results/per-trade-flags.csv` | listed in the catalog (results_path) |
| 2026-12-06 16:34 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L357` | throwaway-funding-veto clearance: LEAD-BRAIN (CFO) POST-LOCK SECOND KEY (status CLEARED, BACKTEST RUN ONLY, CLASSIFICATION SCREEN, no PASS/CANDIDATE/paper; PREREG prefix 5f73 (sha 0b7cd894efc2) |
| ~2026-12-06 16:38 | Study file | `backtests/2026-12-06-throwaway-funding-veto/report/postrun_report.py` |  |
| 2026-12-06 16:38 | PREREG-LOG row | `backtests/PREREG-LOG.md#L359` | throwaway-funding-veto POST-RUN REPORT SCRIPT (appends F1-F6 wording, tables, why-it-failed and market-condition split to results.md; reads results.json, per-trade-flags. (sha 4500fc8c0024) |
| 2026-12-06 16:39 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L361` | throwaway-funding-veto RUN COMPLETE (ONE run 16:33 MST, first and only label read; CLASSIFICATION SCREEN, DEX tokens; verdict: INSUFFICIENT SAMPLE, holdout flagged 46 und (sha 9b58dad9717c) |
| 2026-12-06 17:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L366` | throwaway-funding-veto RESULTS O3 REVIEW, NOT a key (results.md 9b58dad9717c0bd6, results.json a4f7de24c667eaaa; verdict ACCEPT AS FILED as INSUFFICIENT SAMPLE (no verdic (sha 1caaadb2025a) |
| ~2026-12-06 17:26 | Results | `backtests/2026-12-06-throwaway-funding-veto/results.md` | listed in the catalog (results_path); spec file |
| 2026-12-06 17:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L379` | throwaway-funding-veto results.md text corrections per O3 1caaadb2 (W4 no verdict, INSUFFICIENT SAMPLE, descriptive risk ratio 0.95 is not a claim; W5 F2_HIND 1 flagged d (sha 65c995d6ee48) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (research_path); mentions 2 line(s): L633, L638; e.g. “### Updates (append-only) — 2026-12-06 MST: data sources for CB-1 (pulse-taker-flow v2 and throwaway-funding-v” |

Trail size: 47 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×1; Appendix A (counts) ×1; Code lock / hashes ×2; Counts (Appendix A input) ×1; Overseer review / clearance ×1; PREREG / plan ×1; PREREG-LOG row ×12; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: clearance ×4; PREREG-LOG: run complete ×1; Research note ×3; Results ×2; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Self-test ×2; Study file ×6; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
