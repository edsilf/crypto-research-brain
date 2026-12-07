# M-0039 Round-number levels

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Fibonacci levels** · Status: **tested**

## CFO's note

This rule trades bounces or breaks at round psychological prices, such as $20,000 or $50,000. The idea is that many people watch those numbers, so they might act as real turning points. The set-aside check did not pass: 934 trades, a 3% win rate, and a total return of −100%, while buy-and-hold was about +201% in the same comparison. A small paper-trading book was also slightly behind after a handful of trades, far too few for a new verdict. This hasn't worked so far, and later research on published studies often found round numbers bouncing about as often as arbitrary levels.

| Field | Detail |
|---|---|
| Also known as | round-number-levels; round_number_osler; phi-round-numbers-self-fulfilling |
| What it is | Trade bounces or breaks at round psychological prices. |
| Where the idea came from | Self-fulfilling round-number level claims. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | Dec 3, 2026 |
| Run dates | Dec 3, 2026 (backtest); paper fleet still open as of Dec 4, 11:12 PM MST |
| PREREG file(s) | raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md; paper: backtests/paper-fleet/preregistration/round_number_osler.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** The pre-registered holdout did not pass. 934 trades; win rate 3.0%; return −100.00%; buy-and-hold +200.73%; Sharpe −0.45; t=−64.64. A paper-fleet CEX book was still open as of Dec 4, 11:12 PM MST: open 2, closed 3, return −3.59%, equity $964.14 (far too few paper trades for a verdict).
- **On disk now (backtests/2026-12-03-round-number-levels):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-round-number-levels/results.md; results.json
- **Charts:** not in files

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0039-T1:** changes more than timing — not a pure timing variant: Zone and outcome definition
- **M-0039-T2:** changes more than timing — not a pure timing variant: Held-level outcome
- **M-0039-T3:** changes more than timing — not a pure timing variant: Outcome definition
- **M-0039-T4:** changes more than timing — not a pure timing variant: Rule detail not stated on the page

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-round-number-levels/results.md</summary>

# Results: Spec A — Osler-style round-number clustering (hourly BTC/ETH)

Test plan: `AMENDMENT-2026-12-03-v2-align-spec-A.md` (hashed and logged before any bounce or trade statistic).
Researcher locked spec: `batch-04-phi-test/backtest-specs.md` sha256 `32945505a4cd4d8437f337a5c6750ccd3f86bcc46d342f737b0e3634938c8ee3`.
Planted-effect power check (written first): `power_check.md`.
Price data: Kraken official OHLCVT, Coinbase Exchange public candles, and Binance.US public klines (`api.binance.us` only; not global Binance).
Pass/fail (COST-RULE-2026-12-03-2220.md, sha256 924edd28...4b6b): max(taker both legs + measured full spread + size-aware slippage, 0.70% RT), and the trade rule must also pass at 2x that cost. fees.md line 467 is ignored.
Sensitivity only (never pass/fail): Binance.US Advanced interim all-in 0.14% RT BTC/ETH and 0.18% RT SOL; Binance.US simple Buy/Convert = not measured; Kraken T1 mixed maker/taker 1.20% RT + spread/slippage; Kraken T1 maker-maker 0.80% RT + spread/slippage; Coinbase Advanced Intro taker-taker 1.80% RT + spread/slippage.
Sharpe is annualized as mean(daily simple equity returns) / sample SD × sqrt(365), rf=0.
SOL was not in the primary family. 15-minute bars were not measured in this run.

**Verdict (pending Overseer review): FAIL**  holdout_pass=False

Headline venue: kraken. Headline cost_model: `cex_max_measured_all_in_or_0.70pct_rt`.
cost_passfail: cex_max_measured_all_in_or_0.70pct_rt and 2x `cex_2x_passfail_rt`; floor=0.007.
n_trials=6. DSR=0.008940212057289879 (reason: None). DSR under Kraken T1 taker-taker=0.9391112170854967 (reason: None). PBO=0.014285714285714285 (reason: None).

## Power check

Planted-effect detected (primary holdout p<0.05 and positive diff): True

## Holm family (headline venue, holdout)

Raw p: {'H1_bounce_primary': 1.0, 'H2_bounce_coarse': 0.6981509245377311, 'H3_trade_passfail': 0.7981009495252374}
Holm-adjusted: {'H2_bounce_coarse': 1.0, 'H3_trade_passfail': 1.0, 'H1_bounce_primary': 1.0}
Edge bar both pass/fail cost rows: False; Holm same-sign: False

## Bounce rates

| venue | family | period | round touches | round bounce rate | placebo touches | placebo bounce rate | diff | permutation p | block-bootstrap 95% CI |
|---|---|---|---|---|---|---|---|---|---|
| kraken | primary | train | 17636 | 0.4628033567702427 | 36344 | 0.4857197886858904 | -0.022916431915647684 | 1.0 | None |
| kraken | primary | hold | 20149 | 0.44920343441361854 | 39776 | 0.4726216814159292 | -0.023418247002310655 | 1.0 | [-0.031144733112106287, -0.015517621947256106] |
| kraken | coarse | train | 3065 | 0.44404567699836867 | 10527 | 0.4760140590861594 | -0.03196838208779074 | 1.0 | None |
| kraken | coarse | hold | 3889 | 0.45152995628696324 | 12460 | 0.45569823434991974 | -0.004168278062956499 | 0.6981509245377311 | [-0.02217060278897104, 0.014163315871209389] |
| coinbase | primary | train | 21705 | 0.4710896106887814 | 43887 | 0.49718595483856265 | -0.026096344149781237 | 1.0 | None |
| coinbase | primary | hold | 16821 | 0.4668569050591522 | 33956 | 0.48827894922841325 | -0.021422044169261023 | 1.0 | [-0.030043435278919336, -0.012744447253805996] |
| coinbase | coarse | train | 3931 | 0.465784787585856 | 13049 | 0.48509464326768337 | -0.01930985568182736 | 0.9795102448775612 | None |
| coinbase | coarse | hold | 3350 | 0.4552238805970149 | 10260 | 0.4747563352826511 | -0.01953245468563619 | 0.9815092453773113 | [-0.04140734863015249, 0.0004620112794910632] |
| binance_us | primary | train | 16694 | 0.4746016532886067 | 33908 | 0.4961366049309897 | -0.021534951642383005 | 1.0 | None |
| binance_us | primary | hold | 9101 | 0.4681903087572794 | 18018 | 0.47263847263847264 | -0.0044481638811932345 | 0.7636181909045477 | [-0.01517136525744123, 0.00607190688600671] |
| binance_us | coarse | train | 2844 | 0.46272855133614627 | 10029 | 0.4869877355668561 | -0.02425918423070983 | 0.9890054972513743 | None |
| binance_us | coarse | hold | 1877 | 0.4485881726158764 | 5459 | 0.47426268547352995 | -0.025674512857653542 | 0.9795102448775612 | [-0.050505175052094696, -0.0031082140880501568] |

## Trade rule (long-only bounce at support)

| venue | family | period | cost_model | role | n | win rate | net mean | t-stat | p vs placebo | total return % | max DD % | Sharpe | B&H % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kraken | primary | train | cex_max_measured_all_in_or_0.70pct_rt | pass_fail | 928 | 0.16379310344827586 | -0.01703452527535145 | -27.694459494520274 | 0.8755622188905547 | -99.99988756851297 | 99.99988820530167 | -3.3312985610273254 | 25409.60089757233 |
| kraken | primary | hold | cex_max_measured_all_in_or_0.70pct_rt | pass_fail | 934 | 0.029978586723768737 | -0.016566039083057253 | -64.63535581876098 | 0.7981009495252374 | -100.0 | 100.0 | -0.44646638362469965 | 200.72640844700396 |
| kraken | primary | train | cex_2x_passfail_rt | pass_fail | 928 | 0.04633620689655173 | -0.033148871610840396 | -53.87391345326875 | 0.8740629685157422 | -99.99999999999999 | 99.99999999999999 | -3.416938103699157 | 25409.60089757233 |
| kraken | primary | hold | cex_2x_passfail_rt | pass_fail | 934 | 0.0 | -0.03266343094516036 | -127.37179508037828 | 0.8085957021489255 | -100.0 | 100.0 | 0.5630805607400029 | 200.72640844700396 |
| kraken | primary | train | binanceus_advanced_allin_interim_0.14pct_btc_eth_0.18pct_sol | sensitivity | 928 | 0.35021551724137934 | -0.0023194524244486672 | -3.7721163383869905 | 0.8620689655172413 | -80.8024353081636 | 81.50349913344785 | -2.2509489215881078 | 25409.60089757233 |
| kraken | primary | hold | binanceus_advanced_allin_interim_0.14pct_btc_eth_0.18pct_sol | sensitivity | 934 | 0.36616702355460384 | -0.0018677818598058463 | -7.290110695987031 | 0.8085957021489255 | -92.32614371212262 | 92.5078178342215 | -3.4299316860746045 | 200.72640844700396 |
| kraken | primary | train | kraken_pro_t1_mixed_maker_taker_1.20pct_plus_spread_slippage | sensitivity | 928 | 0.22413793103448276 | -0.013034771981753191 | -21.191746569909288 | 0.8835582208895553 | -99.99639972445253 | 99.9964217198949 | -3.318002056767239 | 25409.60089757233 |
| kraken | primary | hold | kraken_pro_t1_mixed_maker_taker_1.20pct_plus_spread_slippage | sensitivity | 934 | 0.06638115631691649 | -0.012566319138479463 | -49.02972532022807 | 0.7871064467766117 | -100.0 | 100.0 | -4.697403220273591 | 200.72640844700396 |
| kraken | primary | train | kraken_pro_t1_maker_maker_0.80pct_plus_spread_slippage | sensitivity | 928 | 0.2952586206896552 | -0.00903518762824477 | -14.68930501639479 | 0.8685657171414293 | -99.9021533554057 | 99.90279469735295 | -3.277143263276314 | 25409.60089757233 |
| kraken | primary | hold | kraken_pro_t1_maker_maker_0.80pct_plus_spread_slippage | sensitivity | 934 | 0.1766595289079229 | -0.00856678884711095 | -33.42485005952481 | 0.8085957021489255 | -100.0 | 100.0 | -4.19798742263088 | 200.72640844700396 |
| kraken | primary | train | coinbase_advanced_intro_taker_taker_1.80pct_plus_spread_slippage | sensitivity | 928 | 0.12931034482758622 | -0.01903443961718285 | -30.945877101166463 | 0.8730634682658671 | -99.99998174436186 | 99.99998184368809 | -3.334835373156369 | 25409.60089757233 |
| kraken | primary | hold | coinbase_advanced_intro_taker_taker_1.80pct_plus_spread_slippage | sensitivity | 934 | 0.017130620985010708 | -0.018565942660256428 | -72.43834818196888 | 0.8020989505247377 | -100.0 | 100.0 | -0.25922762428306784 | 200.72640844700396 |
| kraken | coarse | train | cex_max_measured_all_in_or_0.70pct_rt | pass_fail | 237 | 0.25316455696202533 | -0.01635151274318431 | -8.589374380132673 | 0.12493753123438281 | -81.7793996120143 | 81.87360125035575 | -2.328439646859331 | 25409.60089757233 |
| kraken | coarse | hold | cex_max_measured_all_in_or_0.70pct_rt | pass_fail | 362 | 0.08287292817679558 | -0.01646853913495139 | -25.650398691545384 | 0.847576211894053 | -99.66318460100106 | 99.66484174468569 | -5.370225294854631 | 200.72640844700396 |
| kraken | coarse | train | cex_2x_passfail_rt | pass_fail | 237 | 0.11814345991561181 | -0.032458508845815096 | -17.05052869718142 | 0.13493253373313344 | -96.91042962217153 | 96.91703996731407 | -2.5871944721125377 | 25409.60089757233 |
| kraken | coarse | hold | cex_2x_passfail_rt | pass_fail | 362 | 0.019337016574585635 | -0.03255379231819028 | -50.64559349416668 | 0.8500749625187406 | -99.99899336608648 | 99.99899576492655 | -5.470632383130736 | 200.72640844700396 |
| kraken | coarse | train | binanceus_advanced_allin_interim_0.14pct_btc_eth_0.18pct_sol | sensitivity | 237 | 0.4177215189873418 | -0.0016427250993205447 | -0.8628902652987891 | 0.1469265367316342 | -10.222814629003551 | 13.726916702830366 | -0.3470925881360384 | 25409.60089757233 |
| kraken | coarse | hold | binanceus_advanced_allin_interim_0.14pct_btc_eth_0.18pct_sol | sensitivity | 362 | 0.3674033149171271 | -0.0017815605500879567 | -2.777810671972599 | 0.8375812093953023 | -44.242886955619895 | 45.39887854020019 | -2.3457263409792977 | 200.72640844700396 |
| kraken | coarse | train | kraken_pro_t1_mixed_maker_taker_1.20pct_plus_spread_slippage | sensitivity | 237 | 0.3291139240506329 | -0.012351863342723802 | -6.488380242663525 | 0.1409295352323838 | -71.811901121335 | 72.07473769728732 | -2.151326997913736 | 25409.60089757233 |
| kraken | coarse | hold | kraken_pro_t1_mixed_maker_taker_1.20pct_plus_spread_slippage | sensitivity | 362 | 0.1270718232044199 | -0.012469075242047226 | -19.4211117195066 | 0.8360819590204898 | -98.6227146996165 | 98.63036150620655 | -5.282722002006539 | 200.72640844700396 |
| kraken | coarse | train | kraken_pro_t1_maker_maker_0.80pct_plus_spread_slippage | sensitivity | 237 | 0.37130801687763715 | -0.008352293533300872 | -4.387426179138584 | 0.14592703648175911 | -56.47000384506805 | 57.055659664401595 | -1.8201051973853963 | 25409.60089757233 |
| kraken | coarse | hold | kraken_pro_t1_maker_maker_0.80pct_plus_spread_slippage | sensitivity | 362 | 0.2265193370165746 | -0.008470031576053815 | -13.19246719321412 | 0.8580709645177411 | -94.44199040840074 | 94.48667640947495 | -5.06338683935544 | 200.72640844700396 |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0039.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: no per-trade export in `backtests/2026-12-03-round-number-levels/` (results.md and results.json are summaries).

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0039.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: `backtests/2026-12-03-round-number-levels/` kept price data, results.md and results.json only, with no per-trade export (Dec 5 regime REPORT, 'no trade exports').

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-round-number-levels/AMENDMENT-2026-12-03-v1-osler-clustering-and-binding-costs.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-round-number-levels/AMENDMENT-2026-12-03-v2-align-spec-A.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-round-number-levels/AMENDMENT-2026-12-03-v3-cost-rule-2220.md` |  |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-04-phi-golden-ratio.md` | mentions 1 line(s): L25; e.g. “/ `2026-12-03-phi-round-numbers-self-fulfilling.md` / The real effect behind "levels work": orders cluster at ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md` | listed in the catalog (prereg_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-04-phi-golden-ratio-review.md` | mentions 2 line(s): L7, L21; e.g. “- 2026-12-03-phi-d-winter-golden-ratio-markets.md, phi-fibonacci-retracements, phi-fibonacci-time-cycles, ph” |
| 2026-12-03 22:07 | PREREG-LOG row | `backtests/PREREG-LOG.md#L15` | Round-number and published-level bounce rates (original plan) (sha 33d057e552cb) |
| 2026-12-03 22:09 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L27` | Osler-style round-number clustering amendment v1 (binding costs, DSR/PBO) (sha 39d0ac3bcc1c) |
| 2026-12-03 22:13 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L38` | Osler Spec A alignment amendment v2 (Kraken TT 1.60pct pass/fail, labelled sensitivities) (sha ca0fb99a8a33) |
| 2026-12-03 22:21 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L42` | Osler Spec A amendment v3 (binding 22:20 cost rule) (sha a9bd86109c12) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L52` | paper-fleet round_number_osler/v1 (sha f5d1ded1156e) |
| 2026-12-04 | Study file | `backtests/COST-RULE-2026-12-04-0808-CEX-HASH-RESTORE-AND-LATE-EXITS.md` | mentions 2 line(s): L36, L50; e.g. “/ round_number_osler@v1 / f006b172b6b19f04b9b8a250c72d49b3e83b7b8bf75c88b65f2d2ac1ace62cf6 /” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-midday-window-review.md` | mentions 1 line(s): L53; e.g. “- SOL short (round_number_osler): first breach is the 10:00Z bar (open 66.47, high 68.39 >= stop 68.3246); clo” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-morning-window-review.md` | mentions 1 line(s): L65; e.g. “- Defect A (stops not enforced): the fleet runs that ended 09:56 UTC and 15:00 UTC log "BLOCKED: code rules ha” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 1 line(s): L156; e.g. “- SOL short: paper trades.csv shows round_number_osler SOL short, entry 67.185, exit **68.32460**, stop 68.324” |
| ~2026-12-04 23:14 | PREREG / plan | `backtests/2026-12-03-round-number-levels/test_plan.md` | mentions 1 line(s): L4; e.g. “On Kraken BTC, ETH, and SOL, do prices bounce more often at round numbers and at a small pre-registered set of” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-round-number-levels/test_rounds.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/round_number_osler.md` | listed in the catalog (prereg_path); mentions 4 line(s): L1, L20, L27, L35; e.g. “# Pre-registration: round_number_osler v1 (experimental, segment cex)” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-round-number-levels/fetch_data.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-round-number-levels/power_check.md` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-round-number-levels/results.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-round-number-levels/run.sh` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-round-number-levels/data/` | 24 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Results | `backtests/2026-12-03-round-number-levels/results.json` | listed in the catalog (results_path) |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | mentions 1 line(s): L16; e.g. “/ PHI-TIME / as above; also section 3 "Elliott Wave, Fibonacci time cycles, round-number levels" (Fibonacci ti” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 4 line(s): L71, L408, L410, L449; e.g. “Team files used for definitions (read only, not external sources): T1 `backtests/round2-2026-12/PREREG-round2-” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path); mentions 1 line(s): L77; e.g. “**Our catalog.** M-0039 (round-number levels) was tested and did not pass (934 trades, return −100% in that ho” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 2 line(s): L270, L272; e.g. “### M-0039 Round-number levels” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L5; e.g. “M-0011 (Trend-and-momentum, long and short), M-0012 (Cross-section momentum, weekly), M-0013 (S1 short-only), ” |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-FIB.md` | mentions 3 line(s): L32, L35, L36; e.g. “### M-0039 Round-number levels” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L21; e.g. “/ 11 / M-0039-T1 / M-0039 / Round-number levels / tested / T1 slot, single cell; T2: none / timing file / 1h b” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L17; e.g. “- M-0039 Round-number levels (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-FIB.md` | mentions 2 line(s): L18, L19; e.g. “### M-0039-T1 (parent M-0039 Round-number levels)” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 18 line(s): L305, L312, L469, L479, L486, L487 (+12 more); e.g. “### Round-number levels” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | mentions 1 line(s): L51; e.g. “/ round_number_osler / experimental / Osler round-number bounce vs break on BTC/ETH/SOL ($1,000 / $100 / $1 le” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (research_path); mentions 4 line(s): L132, L133, L136, L647; e.g. “### Elliott Wave, Fibonacci time cycles, round-number levels” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L23; e.g. “/ 11 / M-0039-T1 / M-0039 / Round-number levels / tested / T1 slot, single cell; T2: none / timing file / 1h b” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L19; e.g. “- M-0039 Round-number levels (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-FIB.md` | mentions 2 line(s): L20, L21; e.g. “### M-0039-T1 (parent M-0039 Round-number levels)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L408, L1240, L1304; e.g. “- **Synopsis:** A pre-registered batch of popular screens (Batch 07) all failed at the Kraken cost and at a 0.” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L82, L594; e.g. “/ M-0039 / Round-number levels / tested / The pre-registered holdout did not pass. 934 trades; win rate 3.0%; ” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L23; e.g. “/ 11 / M-0039-T1 / M-0039 / Round-number levels / tested / T1 slot, single cell; T2: none / timing file / 1h b” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L19; e.g. “- M-0039 Round-number levels (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-FIB.md` | mentions 2 line(s): L20, L21; e.g. “### M-0039-T1 (parent M-0039 Round-number levels)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L112; e.g. “/ M-0039 / Round-number levels / tested / tested, but its own harness reports per-trade returns / pooled stati” |

Trail size: 46 items. FINDINGS.md conclusion IDs mentioning this method: C-15.

By type: Amendment / addendum ×3; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×4; Overseer review / clearance ×4; PREREG / plan ×6; PREREG-LOG row ×2; PREREG-LOG: amendment ×3; README ×1; Research note ×2; Results ×3; SOURCES.md line ×1; Study file ×14; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
