# M-0146 Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **tested**

## CFO's note

This planned screen would use Kraken Bitcoin and Ethereum taker-flow flags — bursts, clockwork gaps, burst-intensity scores, concentration, and lengthening gaps — only as vetoes or skips, not as buy signals. The idea is that those flags might precede worse short-term outcomes, so a book could stand aside. It hasn't been run yet. Review cleared a backtest-only, descriptive screen that cannot lead to paper trading, and the window is short (14 days, two coins), so a later check is expected to have too few events for a firm verdict. There are no results to report.

| Field | Detail |
|---|---|
| Also known as | pulse-taker-flow; 2026-12-06-pulse-taker-flow; PTF-S1; PTF-S3A; taker-flow veto baseline; lengthening-gaps fading (taker flow) |
| What it is | Kraken BTC and ETH taker-flow conditions (burst, clockwork gaps, Hawkes intensity, concentration; lengthening gaps = fading) used only as VETO or skip flags: do flagged windows precede worse 5-minute adverse excursion or weaker 15-minute return than matched times. Holm m = 12 (S1) and m = 4 (S3); Kraken-primary cost with 2x hurdle; shuffled-timing control; cluster t by UTC day. |
| Where the idea came from | Researcher batch 03 pulse notes (inter-trade gaps, Hawkes) and Overseer 2's lengthening-gaps test; Dec 3 plans kept by hash. |
| Suggested by | the Owner via the Crypto Backtester (CB-1 resume), Dec 6, 2026; Overseer 3 review b68f65ab74fa0d83 |
| Pre-registered / locked | PREREG b4bfa571ab3b logged Dec 6, 2026 3:04 PM MST; Overseer 3 clearance with conditions 3:11 PM MST (review b68f65ab74fa0d83); CODE LOCK re-lock row 4:14 PM MST (CODE-HASHES 5492e709); Overseer 3 post-lock row and Lead Brain row Dec 6 4:32 to 4:34 PM MST (review 52b0e5ffe31b6cf1) |
| Run dates | Dec 6, 2026 4:33 PM MST train (one run); 4:34 PM MST holdout (the one) |
| PREREG file(s) | backtests/2026-12-06-pulse-taker-flow/PREREG.md; backtests/2026-12-06-pulse-taker-flow/LOCK-NOTE-for-O3.md; backtests/STATUS-CB1-2026-12-06.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** 14 days (holdout 4.2 days); 7 of 12 S1 cells and both S3 Leg A cells under 100 holdout events (INSUFFICIENT SAMPLE); all holdout days Falling mood
- **In plain words:** 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY; RISK-RULE-NON-COMPLIANT SCREEN. Backtest only; nothing trades. Result: INSUFFICIENT SAMPLE for 7 of 12 S1 cells and both S3 Leg A cells (n 90 and 68: INSUFFICIENT SAMPLE, no verdict); the other 5 S1 cells: SCREEN GATE NOT MET (information only). Bursts and Hawkes spikes are followed by larger 5-minute drops (ETH Hawkes intensity: excess adverse move -0.07%, Welch t -3.12, cluster t -9.72, Holm p 0.006, meets gates G1 to G6, fails G7 DSR about 0.0001 at N_log 3348 plus 126 own configs), but 14 days, 2 coins and one Falling mood cannot show more. No gross edge survives any venue cost (Leg A gross 15-minute mean about -0.04%; cheapest round trip 0.14%). S2 majors and S3 Legs B and C: NOT RUN, NOT TESTED. What-if table: NOT APPLICABLE (no strategy or equity curve). The Leg A holdout ceiling is about 100 events per pair at the measured 4.2 days, not the 94 (3.9 days x 24) printed in the runner disclosures line (correction per O3 1caaadb2). 5-year rule not met. Do not quote the results.json key holdout_pass as a success.
- **On disk now (backtests/2026-12-06-pulse-taker-flow):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-06-pulse-taker-flow/results.md; backtests/2026-12-06-pulse-taker-flow/results.json; backtests/2026-12-06-pulse-taker-flow/results/per-trade-train.csv; backtests/2026-12-06-pulse-taker-flow/results/per-trade-holdout.csv; backtests/2026-12-06-pulse-taker-flow/PREREG.md; backtests/2026-12-06-pulse-taker-flow/LOCK-NOTE-for-O3.md; backtests/2026-12-06-pulse-taker-flow/MANIFEST.tsv; raw/reviews/overseer-3/2026-12-06-cb1-postlock-review.md; backtests/STATUS-CB1-2026-12-06.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0147](M-0147-throwaway-funding-chain-veto-v2.md) Throwaway funding-chain veto v2 (MELT dev wallets) (tested); [M-0040](M-0040-volume-and-range-burst-4-hour.md) Volume-and-range burst, 4-hour (tested); [M-0041](M-0041-volume-and-range-burst-daily.md) Volume-and-range burst, daily (tested); [M-0042](M-0042-pulse-as-a-skip-filter-on-s1.md) Pulse as a skip filter on S1 (tested); [M-0055](M-0055-jittered-bot-simulation.md) Jittered bot simulation (tested)

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-06-pulse-taker-flow/results.md</summary>

# 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY. RISK-RULE-NON-COMPLIANT SCREEN (no stop, no sizing, no R:R).

Pulse taker-flow set v2: S1 veto baseline and S3 Leg A fading on Kraken BTC/ETH taker flow. Veto/flag study only; nothing here trades, shorts or opens futures. Pending Overseer review; never self-approved.

Overall: INSUFFICIENT SAMPLE for at least one hypothesis; remaining hypotheses: SCREEN GATE NOT MET (information only)

## Disclosures
- D2 5-year rule NOT MET (14 UTC days, 2026-11-19..2026-12-02, one regime); BTC and ETH only; BTC and ETH are NOT independent (highly correlated, same days).
- Retroactive: the Dec 3 plans were registered and the Kraken day files fetched on Dec 3 (RETROACTIVE note kept); the Dec 3 engine crash-tests on a partial ETH cache were run and their outputs were not inspected.
- Data: only the 28 files named in MANIFEST.tsv were read, each sha256-checked before use (no glob of the data folder). All 55 files in that folder carry a box mtime of 2026-12-04 23:14 to 23:16 MST (a copy or restore), so mtime is not provenance and no sha existed at fetch time; the Dec 3 log rows govern.
- Legs NOT run by this runner: S2 majors clockwork/Hawkes, S3 Leg B, S3 Leg C (MELT; 'MELT REUSED, NOT A CLEAN HOLDOUT, migrated tokens only, GROSS, money BLOCKED'; Leg B/C shuffle control NOT MEASURED, BLOCKED until a locked runner implements the dated P5 note). Their Holm slots are reserved at p = 1.
- DSR N: N_log = 3348 (max(371, highest N on PREREG-LOG)) and N_log + own configs (S1 96, S3 30) = 3474; both printed per hypothesis; the summed value gates (a later launch adds any set already run).
- Holdout span: 4.2 days (BTC), 4.2 days (ETH). Leg A declusters by 60 minutes, so its ceiling is about 94 events per pair in the holdout (3.9 days x 24); S1 declusters by 15 minutes. n < 100 prints INSUFFICIENT SAMPLE.
- Costs (Kraken-primary, pass/fail and 2x hurdle): {"BTC": {"venue": "Kraken Pro T1 taker-taker 0.80%/side", "measured_touch_walk_rt": 0.00056828, "passfail_rt": 0.01656828, "hurdle_2x_rt": 0.03313656, "floor_rt": 0.007}, "ETH": {"venue": "Kraken Pro T1 taker-taker 0.80%/side", "measured_touch_walk_rt": 0.00025796, "passfail_rt": 0.016257960000000002, "hurdle_2x_rt": 0.032515920000000004, "floor_rt": 0.007}}. Sensitivity rows (never gates): {"binance_us_advanced_allin_rt": 0.0014, "binance_us_advanced_allin_2x_rt": 0.0028, "kraken_t1_mixed_rt": 0.012, "kraken_t1_maker_maker_rt": 0.008, "coinbase_adv_intro_maker_per_side": 0.005, "coinbase_adv_intro_taker_per_side": 0.009, "binance_us_buy_convert": null, "note": "sensitivity only, never pass/fail; no Binance price data used"}.
- G6 reference long (every 15 minutes, 15-minute hold, no stop, no sizing, no R:R) and every 'net return of a long' figure are a RISK-RULE-NON-COMPLIANT SCREEN.

## What if I had started ($1,000 on Dec 6 2025, Dec 6 2021 and Dec 6 2016, latest close, after fees, beside buy-and-hold)

NOT APPLICABLE. This is a veto/flag study: it builds no strategy, holds no position and produces no equity curve, so there is no account value to compare with buy-and-hold. The data are 14 days of Kraken taker flow (2026-11-19 to 2026-12-02), which also cannot reach back to Dec 2025, Dec 2021 or Dec 2016. Nothing here is a statement about what $1,000 would have become.

## S1 hypotheses

| hypothesis | holdout n | Welch t | cluster t (UTC day, BTC+ETH pooled) | clusters | Holm adj p | gates | DSR at N_log / N_log+own |
|---|---|---|---|---|---|---|---|
| XBTUSD:BUY_BURST | 129 | -2.76 | -4.57 | 5 | 0.1014 | SCREEN GATE NOT MET (information only); not met: ['G2_welch_t<-3_and_cluster_t<-3', 'G3_hour_p<0.01_and_holm<0.05', 'G4_controls_p<=0.05(vol,shuffled,count)', 'G5_walkforward_same_sign_t<-2', 'G6_kept>all_at_cost_and_2x (RISK-RULE-NON-COMPLIANT SCREEN)', 'G7_DSR>=0.95'] | 0.000 / 0.000 |
| XBTUSD:SELL_BURST | 88 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| XBTUSD:ANY_BURST | 91 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| XBTUSD:CLOCKWORK | 110 | 0.75 | 0.28 | 5 | 1 | SCREEN GATE NOT MET (information only); not met: ['G2_welch_t<-3_and_cluster_t<-3', 'G3_hour_p<0.01_and_holm<0.05', 'G4_controls_p<=0.05(vol,shuffled,count)', 'G5_walkforward_same_sign_t<-2', 'G6_kept>all_at_cost_and_2x (RISK-RULE-NON-COMPLIANT SCREEN)', 'G7_DSR>=0.95'] | 0.000 / 0.000 |
| XBTUSD:HAWKES_INTENSITY | 84 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| XBTUSD:CONCENTRATION | 114 | 1.10 | 0.52 | 5 | 1 | SCREEN GATE NOT MET (information only); not met: ['G2_welch_t<-3_and_cluster_t<-3', 'G3_hour_p<0.01_and_holm<0.05', 'G4_controls_p<=0.05(vol,shuffled,count)', 'G5_walkforward_same_sign_t<-2', 'G6_kept>all_at_cost_and_2x (RISK-RULE-NON-COMPLIANT SCREEN)', 'G7_DSR>=0.95'] | 0.000 / 0.000 |
| ETHUSD:BUY_BURST | 132 | -2.48 | -4.57 | 5 | 0.1014 | SCREEN GATE NOT MET (information only); not met: ['G2_welch_t<-3_and_cluster_t<-3', 'G3_hour_p<0.01_and_holm<0.05', 'G4_controls_p<=0.05(vol,shuffled,count)', 'G6_kept>all_at_cost_and_2x (RISK-RULE-NON-COMPLIANT SCREEN)', 'G7_DSR>=0.95'] | 0.000 / 0.000 |
| ETHUSD:SELL_BURST | 67 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| ETHUSD:ANY_BURST | 92 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| ETHUSD:CLOCKWORK | 51 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| ETHUSD:HAWKES_INTENSITY | 120 | -3.12 | -9.72 | 5 | 0.005997 | SCREEN GATE NOT MET (information only); not met: ['G7_DSR>=0.95'] | 0.000 / 0.000 |
| ETHUSD:CONCENTRATION | 56 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |

Cluster t by UTC day, S1 XBTUSD:BUY_BURST (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 3 | -0.00037 | -0.00042 |
| 2026-11-29 | 33 | -0.00135 | -0.00092 |
| 2026-11-30 | 43 | -0.00143 | -0.00114 |
| 2026-12-01 | 28 | -0.00147 | -0.00099 |
| 2026-12-02 | 22 | -0.00111 | -0.00090 |

Cluster t by UTC day, S1 XBTUSD:SELL_BURST (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 4 | -0.00036 | -0.00042 |
| 2026-11-29 | 36 | -0.00147 | -0.00088 |
| 2026-11-30 | 17 | -0.00127 | -0.00112 |
| 2026-12-01 | 16 | -0.00134 | -0.00099 |
| 2026-12-02 | 15 | -0.00168 | -0.00093 |

Cluster t by UTC day, S1 XBTUSD:ANY_BURST (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 2 | -0.00027 | -0.00042 |
| 2026-11-29 | 35 | -0.00146 | -0.00083 |
| 2026-11-30 | 32 | -0.00163 | -0.00106 |
| 2026-12-01 | 12 | -0.00171 | -0.00094 |
| 2026-12-02 | 10 | -0.00180 | -0.00093 |

Cluster t by UTC day, S1 XBTUSD:CLOCKWORK (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0146.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

NOT APPLICABLE because the screen measures forward 5- and 15-minute returns after flagged taker-flow windows used as veto or skip flags; there is no round-trip trade log to re-price, and the result is INSUFFICIENT SAMPLE (no conclusion). Source: `backtests/2026-12-06-pulse-taker-flow/results.md`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested Dec 6, 2026 (CB-1): result INSUFFICIENT SAMPLE, counted as a failed result (no verdict); no $1,000 what-if because it is a 14-day Kraken BTC/ETH taker-flow veto screen (holdout 4.2 days) with no multi-year data and no standalone book

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-06-pulse-taker-flow/results.md`, section "Market conditions" (descriptive only; quoted as written).

Per findings/market-regimes/REGIME-RULE.md view 1 (trailing 90-day move of the coin's own Coinbase daily close up to the day before; Rising > +15%, Sideways within +/-15%, Falling < -15%; hindsight descriptive labels): the 5 holdout days are Falling for BTC and Falling for ETH. So the holdout is ONE mood (Falling); a Rising / Sideways comparison cannot be made from 14 days, and no result here says what happens in other moods. Fees are not mood-split because no Leg A or S1 cell has a gross edge to compare (see the fee table). The by-day tables above give the day-level split; Same-sign train and holdout is gate G5.

| UTC day | BTC trailing 90-day mood | ETH trailing 90-day mood | in holdout |
|---|---|---|---|
| 2026-11-19 | Sideways (-13.7%) | Falling (-23.7%) | no (train) |
| 2026-11-20 | Falling (-21.0%) | Falling (-30.2%) | no (train) |
| 2026-11-21 | Falling (-23.7%) | Falling (-33.1%) | no (train) |
| 2026-11-22 | Falling (-22.7%) | Falling (-31.7%) | no (train) |
| 2026-11-23 | Falling (-22.6%) | Falling (-30.7%) | no (train) |
| 2026-11-24 | Falling (-22.1%) | Falling (-30.1%) | no (train) |
| 2026-11-25 | Falling (-24.4%) | Falling (-33.1%) | no (train) |
| 2026-11-26 | Falling (-24.8%) | Falling (-32.7%) | no (train) |
| 2026-11-27 | Falling (-22.3%) | Falling (-30.9%) | no (train) |
| 2026-11-28 | Falling (-23.5%) | Falling (-32.4%) | yes |
| 2026-11-29 | Falling (-23.6%) | Falling (-31.9%) | yes |
| 2026-11-30 | Falling (-23.7%) | Falling (-32.9%) | yes |
| 2026-12-01 | Falling (-23.1%) | Falling (-31.2%) | yes |
| 2026-12-02 | Falling (-22.7%) | Falling (-30.3%) | yes |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-hawkes-intensity.md` | listed in the catalog (research_path) |
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-inter-trade-gaps.md` | listed in the catalog (research_path) |
| 2026-12-06 | Study file | `backtests/2026-12-06-pulse-taker-flow/NOTE-20261206-P5-dex-legs-shuffle-control.md` |  |
| 2026-12-06 | Study file | `backtests/2026-12-06-pulse-taker-flow/NOTE-20261206-P6-legC-cohort-date.md` |  |
| 2026-12-06 | Study file | `backtests/STATUS-CB1-2026-12-06.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-cb1-postlock-review.md` | listed in the catalog (results_path) |
| ~2026-12-06 15:03 | Code lock / hashes | `backtests/2026-12-06-pulse-taker-flow/MANIFEST.tsv` | listed in the catalog (results_path) |
| ~2026-12-06 15:04 | PREREG / plan | `backtests/2026-12-06-pulse-taker-flow/PREREG.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); spec file |
| 2026-12-06 15:04 | PREREG-LOG row | `backtests/PREREG-LOG.md#L305` | pulse-taker-flow DATA MANIFEST (28 Kraken day files, XBTUSD and ETHUSD 2026-11-19..2026-12-02; data only, no outcome read) (sha 5509cea82351) |
| 2026-12-06 15:04 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L306` | pulse-taker-flow PREREG v2 (S1 veto baseline m=12, S2 majors clockwork/Hawkes descriptive, S3 fading m=4; Kraken taker flow BTC/ETH 14-day window; BACKTEST ONLY; veto/fla (sha b4bfa571ab3b) |
| ~2026-12-06 15:05 | Review packet for Overseer 3 | `backtests/2026-12-06-pulse-taker-flow/REVIEW-PACKET-for-O3.md` |  |
| 2026-12-06 15:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L309` | pulse-taker-flow REVIEW PACKET for Overseer 3 (shas, registered design, 7 disclosed points; NOT a clearance; no code lock yet) (sha 9e80aa52735f) |
| 2026-12-06 15:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L311` | CB-1 STATUS memo: which Dec 3 pulse/whale items are done, superseded or open (no result, rule or file edited; nothing run) (sha be7fc93b5fa1) |
| 2026-12-06 15:11 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L313` | pulse-taker-flow clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, SCREEN/descriptive; PREREG prefix b4bfa571ab3b5640; review sha prefix b6 (sha b68f65ab74fa) |
| ~2026-12-06 15:22 | Study file | `backtests/2026-12-06-pulse-taker-flow/run.sh` |  |
| 2026-12-06 15:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L319` | pulse-taker-flow dated note P5: shuffled-timing control specified for DEX Legs B and C (per-token permutation, count preserved, seed 20261206); otherwise control NOT MEAS (sha 4c527d25c624) |
| 2026-12-06 15:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L320` | pulse-taker-flow dated note P6: Leg C cohort is 2025-02-15..2025-02-28 (typo 2026 in the Dec 3 fading file acdc699a recorded); MELT REUSED label (sha bb83f8446cd0) |
| ~2026-12-06 15:27 | Study folder (grouped) | `backtests/2026-12-06-pulse-taker-flow/code/` | 10 files (code, logs, data, results csv, charts) |
| 2026-12-06 15:27 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L327` | pulse-taker-flow CODE LOCK (S1 veto baseline + S3 Leg A runner code/taker_flow.py and helpers, run.sh; mode 444; guard, Kraken-primary cost and 2x, Holm, shuffled timing, (sha 82ea37274f4e) |
| ~2026-12-06 16:06 | Self-test | `backtests/2026-12-06-pulse-taker-flow/selftest-result.json` |  |
| ~2026-12-06 16:13 | Code lock / hashes | `backtests/2026-12-06-pulse-taker-flow/CODE-HASHES` |  |
| ~2026-12-06 16:13 | Self-test | `backtests/2026-12-06-pulse-taker-flow/selftest-output.txt` |  |
| ~2026-12-06 16:14 | Study file | `backtests/2026-12-06-pulse-taker-flow/LOCK-NOTE-for-O3.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-06 16:14 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L330` | CODE LOCK (re-lock) pulse-taker-flow v2 runner, supersedes the 15:27 lock; no train or holdout run (sha 5492e70940fb) |
| 2026-12-06 16:26 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L349` | pulse-taker-flow clearance: LEAD-BRAIN (CFO) SECOND KEY (status CLEARED, BACKTEST RUN ONLY; PREREG prefix b4bfa571ab3b5640; CODE LOCK 5492e70940fbbd36) (sha 5492e70940fb) |
| 2026-12-06 16:32 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L354` | pulse-taker-flow O3 POST-LOCK CLEARED: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, SCREEN, no PASS/CANDIDATE/paper; PREREG prefix b4bfa571ab3b56 (sha 5492e70940fb) |
| ~2026-12-06 16:33 | Study folder (grouped) | `backtests/2026-12-06-pulse-taker-flow/logs/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:34 | Results | `backtests/2026-12-06-pulse-taker-flow/results.json` | listed in the catalog (results_path) |
| ~2026-12-06 16:34 | Study folder (grouped) | `backtests/2026-12-06-pulse-taker-flow/results/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:34 | Study file | `backtests/2026-12-06-pulse-taker-flow/results/per-trade-holdout.csv` | listed in the catalog (results_path) |
| ~2026-12-06 16:34 | Study file | `backtests/2026-12-06-pulse-taker-flow/results/per-trade-train.csv` | listed in the catalog (results_path) |
| 2026-12-06 16:34 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L356` | pulse-taker-flow clearance: LEAD-BRAIN (CFO) POST-LOCK SECOND KEY (status CLEARED, BACKTEST RUN ONLY, SCREEN, no PASS/CANDIDATE/paper; PREREG prefix b4bfa571ab3b5640; CODE LO (sha 5492e70940fb) |
| ~2026-12-06 16:38 | Study file | `backtests/2026-12-06-pulse-taker-flow/report/postrun_report.py` |  |
| 2026-12-06 16:38 | PREREG-LOG row | `backtests/PREREG-LOG.md#L358` | pulse-taker-flow POST-RUN REPORT SCRIPT (appends K1-K6 wording, tables, why-it-failed and market-condition split to results.md; reads results.json and per-trade-holdout.c (sha aba6404c71f7) |
| 2026-12-06 16:39 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L360` | pulse-taker-flow RUN COMPLETE (one train 16:33, ONE holdout 16:34 MST; 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY; verdict: INSUFFICIENT SAMPLE for 7 of 12 S1 cells and both (sha 16a6426b9e29) |
| 2026-12-06 17:22 | PREREG-LOG row | `backtests/PREREG-LOG.md#L365` | pulse-taker-flow RESULTS O3 REVIEW, NOT a key (results.md 16a6426b9e2938a4, results.json edcffbaa77a3056b; verdict ACCEPT AS FILED as 14-DAY, 2-COIN SCREEN / DESCRIPTIVE  (sha 1caaadb2025a) |
| ~2026-12-06 17:26 | Results | `backtests/2026-12-06-pulse-taker-flow/results.md` | listed in the catalog (results_path); spec file |
| 2026-12-06 17:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L378` | pulse-taker-flow results.md text corrections per O3 1caaadb2 (W1 drop n<100 S3 t-values; W2 by-day flagged means descriptive only, do not quote; W3 S3 short columns NOT E (sha 44936c5cdd38) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (research_path); mentions 2 line(s): L633, L635; e.g. “### Updates (append-only) — 2026-12-06 MST: data sources for CB-1 (pulse-taker-flow v2 and throwaway-funding-v” |

Trail size: 39 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Code lock / hashes ×2; Overseer review / clearance ×1; PREREG / plan ×1; PREREG-LOG row ×8; PREREG-LOG: CODE LOCK ×2; PREREG-LOG: PREREG ×1; PREREG-LOG: clearance ×4; PREREG-LOG: run complete ×1; Research note ×2; Results ×2; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Self-test ×2; Study file ×8; Study folder (grouped) ×3.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
