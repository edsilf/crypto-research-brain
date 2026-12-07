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
  "rr_ci": [
   1.1336246245818775,
   1.2164181406202914
  ],
  "mh_or": null,
  "mh_ci": [
   null,
   null
  ]
 },
 "VETO strict high-vs-low": {
  "n": 224,
  "flagged": 138,
  "unflagged": 86,
  "base_rate": 0.9553571428571429,
  "flag_share": 0.6160714285714286,
  "confusion": {
   "tp": 130,
   "fp": 8,
   "fn": 84,
   "tn": 2,
   "precision": 0.9420289855072463,
   "recall": 0.6074766355140186,
   "fpr": 0.8,
   "base_rate": 0.9553571428571429,
   "flagged": 138
  },
  "risk_ratio": 0.9644582470669427,
  "rr_ci": [
   0.9149528890240382,
   1.016642191629827
  ],
  "mh_or": 0.33860386879730864,
  "mh_ci": [
   0.07014371418497635,
   1.634538194857405
  ]
 },
 "VETO funder-cluster removal (5 most frequent hop-1 funders removed)": {
  "n": 196,
  "flagged": 103,
  "unflagged": 93,
  "base_rate": 0.8724489795918368,
  "flag_share": 0.5255102040816326,
  "confusion": {
   "tp": 87,
   "fp": 16,
   "fn": 84,
   "tn": 9,
   "precision": 0.8446601941747572,
   "recall": 0.5087719298245614,
   "fpr": 0.64,
   "base_rate": 0.8724489795918368,
   "flagged": 103
  },
  "risk_ratio": 0.9351595006934813,
  "rr_ci": [
   0.8409111703238041,
   1.0399710725694538
  ],
  "mh_or": 0.5611949283268747,
  "mh_ci": [
   0.22315003958828564,
   1.411336283698956
  ]
 },
 "VETO leave-one-funder-out": {
  "5tzFkiKscXHK5ZXCGbXZxdw7gTjjD1mBwuoFbhUvuAi9": 0.9428013392857143,
  "G2YxRa6wt1qePMwfJzdXZG62ej4qaTC7YURzuh2Lwd3t": 0.952468487394958,
  "H8sMJSCQxfKiFTCfDR3DUMLPwcRbM61LGFJ8N4dK3WjS": 0.9425675675675675,
  "AC5RDfQFmDS1deWZos921JfqscXdByf8BKHs5ACWjtW2": 0.9436720997123682,
  "7Y4QkndjxnkmieQLpTqHAvgYiNZvbkkhiy2qRLiu89Cw": 0.9447619047619048
 },
 "cex_dead_end_share": 0.3433628318584071,
 "invisibility_share (unknown for F1)": 0.03893805309734513
}
```

Rerun: `bash run.sh run` (refused without both keys after the CODE LOCK row; a second run is refused by results/RUN.LOCK).

---
## POST-RUN REPORT (added by report/postrun_report.py; reads results.json, results/per-trade-flags.csv and SOL daily closes; no number above was changed) 

### Conditions from Overseer 3 post-lock review 52b0e5ffe31b6cf1 (F1 to F6)
- F1 Disclosures. The Helius pass: 85 too-active dev wallets (more than 3,000 signatures on the public RPC) were re-traced with the Helius free plan, label-blind, before any label opened; 66 wallets moved from unknown to measured (unknown for F1 went from 88 to 22; 16 devs stay incomplete past 60,000 signatures and 3 have no SOL-increasing transaction). Helius use was 4,970 calls in total, assumed at 1 credit per call and NOT checked on the Helius dashboard. The exclusion of very active wallets (public RPC 3,000 signatures; Helius 60,000) is a HINDSIGHT selection: activity is counted as of the pull date, after launch. The earlier '95' was the Dec 3 hindsight union on the old 376-dev sample, not a v2 count; v2 counts are in COUNTS-v2.json (F1 147, F2 9, VETO 152, unknown for F1 22).
- F2 G1 needs 100 flagged and 100 unflagged in the measured sample AND in the holdout. Holdout flagged is 46 for VETO (42 for F1, 6 for F2), under 100, so every row prints INSUFFICIENT SAMPLE (no verdict, no risk ratio as a claim). G1 was not lowered. Risk ratios in results.json are descriptive numbers only.
- F3 Unknown stays its own row: F1 22, F2 428, VETO 319 (56.5% of the 565 traced devs; F2 and VETO are unknown when the funding chain is incomplete). Unknown is never counted clean; the VETO+UNKNOWN row (every unknown treated as flagged) is descriptive only.
- F4 DSR N read from PREREG-LOG at launch: N_log = 3348 (not 371); N_log + own configs (3) = 3351 (not 374). DSR is not applicable to a classification study (no return series); the N is printed because the log value moves with every set launched.
- F5 What-if: NOT APPLICABLE (above): a classification study of launches, no position, no equity curve, no number invented.
- F6 `bash run.sh run` was the first and only label read (results/RUN.LOCK); the label join happened only after the two-key guard and code-lock check passed.

### Classification table (measured sample; positive = MELT label 'high' (high-risk); not-high = medium or low; INSUFFICIENT SAMPLE, so descriptive, no verdict)

| flag | segment | measured n | flagged / unflagged | high-risk tokens flagged (TP) | not-high tokens wrongly flagged (FP) | high-risk missed (FN) | not-high correctly kept (TN) | base rate high | high rate flagged | high rate unflagged | risk ratio (95% CI) | placebo p | Holm p (m=3) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | full | 540 | 147 / 393 | 125 | 22 | 335 | 58 | 85.2% | 85.0% | 85.2% | 0.998 (0.921 to 1.080) | 0.6441779110444777 | 1 | INSUFFICIENT SAMPLE |
| F1 | holdout | 162 | 42 / 120 | 40 | 2 | 104 | 16 | 88.9% | 95.2% | 86.7% | 1.099 (0.997 to 1.211) | 0.11044477761119441 | 1 | INSUFFICIENT SAMPLE |
| F1 | first70 | 378 | 105 / 273 | 85 | 20 | 231 | 42 | 83.6% | 81.0% | 84.6% | 0.957 (0.861 to 1.063) | n/a | 1 | INSUFFICIENT SAMPLE |
| F2 | full | 136 | 9 / 127 | 7 | 2 | 111 | 16 | 86.8% | 77.8% | 87.4% | 0.890 (0.624 to 1.270) | 0.9610194902548725 | 1 | INSUFFICIENT SAMPLE |
| F2 | holdout | 42 | 6 / 36 | 5 | 1 | 32 | 4 | 88.1% | 83.3% | 88.9% | 0.938 (0.644 to 1.365) | 0.8960519740129935 | 1 | INSUFFICIENT SAMPLE |
| F2 | first70 | 94 | 3 / 91 | 2 | 1 | 79 | 12 | 86.2% | 66.7% | 86.8% | 0.768 (0.344 to 1.716) | n/a | 1 | INSUFFICIENT SAMPLE |
| VETO | full | 245 | 152 / 93 | 130 | 22 | 84 | 9 | 87.3% | 85.5% | 90.3% | 0.947 (0.863 to 1.039) | 0.879560219890055 | 1 | INSUFFICIENT SAMPLE |
| VETO | holdout | 74 | 46 / 28 | 44 | 2 | 24 | 4 | 91.9% | 95.7% | 85.7% | 1.116 (0.948 to 1.314) | 0.12243878060969515 | 1 | INSUFFICIENT SAMPLE |
| VETO | first70 | 171 | 106 / 65 | 86 | 20 | 60 | 5 | 85.4% | 81.1% | 92.3% | 0.879 (0.783 to 0.987) | n/a | 1 | INSUFFICIENT SAMPLE |

Unknown rows (own row, never clean): F1: 22 devs, high rate after join 86.4%; F2: 428 devs, high rate after join 84.3%; VETO: 319 devs, high rate after join 83.1%.
VETO+UNKNOWN sensitivity (descriptive): 469 flagged of 562, risk ratio 0.932.
Rugs avoided vs good tokens wrongly flagged (VETO, full measured sample): 130 high-risk tokens flagged out of 214 high-risk in the sample (60.7% recall); 22 not-high tokens flagged out of 31 (71.0% of the not-high tokens); precision 85.5% against a base rate of 87.3%. 'Rug' here means the MELT label 'high', a post-migration rule, not a verified rug list.
Trade metrics (win rate, total return, max drawdown, Sharpe, t) are NOT APPLICABLE: classification study, nothing trades. Before-and-after-fee and cheapest-five-venue tables are NOT APPLICABLE: no equity curve or trade P&L exists (DEX costs were not measured; money verdict BLOCKED).

### Why it failed (one line)
No verdict (INSUFFICIENT SAMPLE); the descriptive risk ratio 0.95 is not a claim either way. Counts only: in this MELT sample 87.3% of measured tokens are labelled high-risk; the 152 flagged tokens are 85.5% high-risk against 90.3% of the 93 unflagged (descriptive risk ratio 0.95, interval 0.86 to 1.04, placebo p 0.88); the holdout figure is 1.12 and the first 70% figure is 0.88. The holdout has only 46 flagged (needs 100). 56% of devs have no complete funding chain, so the measured sample is 245 of 565.

### Market conditions (hindsight labels, REGIME-RULE view 1 on SOL: trailing 90-day move of SOL's Coinbase daily close up to the day before the mint; Rising > +15%, Sideways within +/-15%, Falling < -15%)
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

## Corrections per O3 1caaadb2 (2026-12-06, text only; added below the filed report)

O3 results review `raw/reviews/overseer-3/2026-12-06-cb1-results-whatif-fc-review.md` (sha256 1caaadb2025a935f7a0f44a9927fa9ce6e7121dc5bbeb0a8cd148f462fa9b9aa). Wording only. results.json and the locked code are unchanged. The 16:39 MST logged sha of this file was 9b58dad9717c0bd656ac6746a56c4ef5ed8e2afd272ff114cfd737fc37e8b4f5.

- W4: The earlier "Why it failed" line began "The flag does not separate bad from good launches" and ended "Nothing here supports using the flag." That draws a conclusion from an INSUFFICIENT SAMPLE result. The line now reads: no verdict (INSUFFICIENT SAMPLE); the descriptive risk ratio 0.95 is not a claim either way. No conclusion is drawn about whether the flag separates launches.
- W5: The F2_HIND descriptive row (1 flagged dev) is not meaningful and must not be quoted as a count or a rate.
