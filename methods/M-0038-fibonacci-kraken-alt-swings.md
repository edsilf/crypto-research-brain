# M-0038 Fibonacci Kraken alt swings

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Fibonacci levels** · Status: **tested**

## CFO's note

This is a Fibonacci swing-entry test on other coins listed on Kraken, rather than only Bitcoin or Ethereum. The idea is the same as other retracement rules: pullbacks to special ratios might be bounce points. A results file for this run lives in its study folder. This page does not reuse numbers from a nearby but different Fibonacci/phi test in the ledger. Related bounce tests on Bitcoin timeframes (M-0035 through M-0037) have not worked so far.

| Field | Detail |
|---|---|
| Also known as | fib-kraken-alt-swings |
| What it is | Dec 3 Fibonacci swing test on Kraken altcoins. |
| Where the idea came from | Fibonacci retracement / swing entries on alts. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | Dec 3, 2026 |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-fib-kraken-alt-swings/ (plan in folder if present) |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** see results.md
- **In plain words:** A results.md exists in the study folder. The 48-method ledger's nearby phi/fib holdout (143 trades, −5.74% vs buy-and-hold +239.58%) is the published ledger line; see the folder results for this alt-swing run's own tables rather than reused numbers.
- **On disk now (backtests/2026-12-03-fib-kraken-alt-swings):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-fib-kraken-alt-swings/results.md; results.json
- **Charts:** not in files
- **Related methods / re-tests:** [M-0035](M-0035-61-8-retracement-bounce-4-hour.md) 61.8% retracement bounce, 4-hour (tested); [M-0036](M-0036-61-8-retracement-bounce-daily.md) 61.8% retracement bounce, daily (tested)

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-fib-kraken-alt-swings/results.md</summary>

# Results: Fibonacci retracements on Kraken OHLC, with two alternative definitions

Test plan (pre-registered before these statistics were computed): `test_plan.md`.
Data: official Kraken OHLCVT (through 2026-09-30) plus public OHLC API for daily bars through 2026-12-02.
Hourly series are cut at 2026-09-30 23:00 UTC (pre-registered fallback; the Oct–Nov 2026 hourly gap was not backfilled from trades).
Costs: 10 bps fee + 10 bps slippage per fill (40 bps round trip). No wick clipping. Seed 20261203.
Sharpe is annualized as mean(daily simple equity returns) / sample SD × sqrt(365), risk-free rate 0.

**Headline holdout_pass: FAIL** (a pass requires at least one definition × timeframe to meet the edge bar).

## Chosen parameters (train only)

- 1d: def0=0.25, def1=2.0, def2=0.3
- 1h: def0=0.08, def1=4.0, def2=0.08

## Holdout verdicts

| key | pass | trades | t-stat | net mean / trade | Holm p T1 | Holm p T4 | reasons |
|---|---|---|---|---|---|---|---|
| 1d_def0 | FAIL | 15 | -1.4338300714524694 | -0.06056244414827891 | 0.9950024987506247 | 1.0 | trade_count=15 < 100; t_stat=-1.4338300714524694 not > 3; net_mean=-0.06056244414827891 not > 0; Holm p T1=0.9950024987506247 T4=1.0 not <0.05 with same sign as train |
| 1d_def1 | FAIL | 80 | 0.9542060973757462 | 0.010273129726526845 | 1.0 | 0.4917541229385307 | trade_count=80 < 100; t_stat=0.9542060973757462 not > 3; Holm p T1=1.0 T4=0.4917541229385307 not <0.05 with same sign as train |
| 1d_def2 | FAIL | 10 | 0.13812422887097506 | 0.004067102039835284 | 1.0 | 1.0 | trade_count=10 < 100; t_stat=0.13812422887097506 not > 3; Holm p T1=1.0 T4=1.0 not <0.05 with same sign as train |
| 1h_def0 | FAIL | 143 | -0.7209630088348344 | -0.0037786290537016117 | 1.0 | 1.0 | t_stat=-0.7209630088348344 not > 3; net_mean=-0.0037786290537016117 not > 0; Holm p T1=1.0 T4=1.0 not <0.05 with same sign as train |
| 1h_def1 | FAIL | 772 | -4.210008897428187 | -0.004009354152761917 | 1.0 | 1.0 | t_stat=-4.210008897428187 not > 3; net_mean=-0.004009354152761917 not > 0; Holm p T1=1.0 T4=1.0 not <0.05 with same sign as train |
| 1h_def2 | FAIL | 143 | -2.600372667509598 | -0.00464547277498787 | 1.0 | 1.0 | t_stat=-2.600372667509598 not > 3; net_mean=-0.00464547277498787 not > 0; Holm p T1=1.0 T4=1.0 not <0.05 with same sign as train |

## In-sample and holdout detail

| def | tf | period | param | T1 touches | T1 Fib rate | T1 null | T1 p | T4 n | T4 win rate | T4 net mean | T4 placebo net | T4 p vs placebo | T4 t-stat | total return % | max DD % | Sharpe | B&H % | random-entry p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| def0 | 1d | train | 0.25 | 280 | 0.48214285714285715 | 0.476321622100315 | 0.36681659170414793 | 79 | 0.26582278481012656 | -0.006237942764351244 | -0.007782886637628561 | 0.47476261869065467 | -0.2289836424873908 | -4.926297965518145 | 10.082480548580968 | -0.19958428147998583 | 12.81369416194671 | 0.7961019490254873 |
| def0 | 1d | hold | 0.25 | 46 | 0.5434782608695652 | 0.4263901954361501 | 0.09045477261369315 | 15 | 0.13333333333333333 | -0.06056244414827891 | -0.046550260469803005 | 0.5792103948025987 | -1.4338300714524694 | -2.9859668397645756 | 3.516413069960514 | -0.6497670207584942 | 259.19352938514123 | 0.9985007496251874 |
| def1 | 1d | train | 2.0 | 598 | 0.451505016722408 | 0.4338619148961295 | 0.23088455772113944 | 180 | 0.2833333333333333 | -0.0063969958569656616 | -0.006416985912270134 | 0.5012493753123438 | -0.6225324564370079 | -6.016073590796567 | 10.80468784408685 | -0.1609183831606754 | 12.81369416194671 | 0.84007996001999 |
| def1 | 1d | hold | 2.0 | 262 | 0.41603053435114506 | 0.4090566608358661 | 0.33233383308345826 | 80 | 0.3 | 0.010273129726526845 | -0.002035865361447163 | 0.04097951024487756 | 0.9542060973757462 | 3.0068185053466756 | 7.540686693929365 | 0.21328469949226983 | 259.19352938514123 | 0.03298350824587706 |
| def2 | 1d | train | 0.3 | 205 | 0.5365853658536586 | 0.5323666024275497 | 0.3893053473263368 | 68 | 0.22058823529411764 | 0.001764890195788268 | 0.0037034973702650235 | 0.544727636181909 | 0.09399023125861229 | -35.38732000329639 | 79.55245754918369 | 0.06772372463601634 | 12.81369416194671 | 0.1984007996001999 |
| def2 | 1d | hold | 0.3 | 33 | 0.45454545454545453 | 0.4443180145945123 | 0.4732633683158421 | 10 | 0.4 | 0.004067102039835284 | -0.01615868549289807 | 0.16441779110444776 | 0.13812422887097506 | 0.3455398742761462 | 19.22390032250405 | 0.08466742392456623 | 259.19352938514123 | 0.1409295352323838 |
| def0 | 1h | train | 0.08 | 2685 | 0.5229050279329609 | 0.5175535453984194 | 0.24987506246876562 | 773 | 0.2807244501940492 | -0.0029245974673041213 | -0.004612250449901689 | 0.19640179910044978 | -1.1407906907028464 | -23.829409239217103 | 41.0733293645612 | -0.2854753902055819 | 22.65724539242524 | 0.49375312343828087 |
| def0 | 1h | hold | 0.08 | 471 | 0.46496815286624205 | 0.4741109039789411 | 0.6121939030484758 | 143 | 0.27972027972027974 | -0.0037786290537016117 | -0.0051088490184131976 | 0.3708145927036482 | -0.7209630088348344 | -5.7379174770064045 | 9.593168863759438 | -0.28039445610902825 | 239.57610130202443 | 0.5162418790604698 |
| def1 | 1h | train | 4.0 | 5716 | 0.4924772568229531 | 0.4893177719141378 | 0.23488255872063968 | 1698 | 0.26089517078916374 | -0.0034807905092749643 | -0.004390638924608762 | 0.1469265367316342 | -2.940871253470494 | -95.57896478372255 | 95.73636316492507 | -1.0953637419702245 | 22.65724539242524 | 0.4917541229385307 |
| def1 | 1h | hold | 4.0 | 2642 | 0.46593489780469344 | 0.4772026614451763 | 0.7401299350324838 | 772 | 0.25777202072538863 | -0.004009354152761917 | -0.003908457066636266 | 0.5612193903048476 | -4.210008897428187 | -75.03449794472695 | 75.34986768688552 | -2.7120879551242587 | 239.57610130202443 | 0.6621689155422289 |
| def2 | 1h | train | 0.08 | 2687 | 0.5589877186453294 | 0.5515424958010696 | 0.22588705647176413 | 773 | 0.2884864165588616 | -0.004741550689964075 | -0.005239277999084704 | 0.3423288355822089 | -2.4795264295888226 | -99.48735174508056 | 99.58880551288131 | -0.6682916836838256 | 22.65724539242524 | 0.9675162418790605 |
| def2 | 1h | hold | 0.08 | 471 | 0.505307855626327 | 0.5238056569576882 | 0.7821089455272364 | 143 | 0.3356643356643357 | -0.00464547277498787 | -0.005606033940121677 | 0.24737631184407796 | -2.600372667509598 | -50.703842039425794 | 50.89161766476211 | -1.1156466078340797 | 239.57610130202443 | 0.8710644677661169 |

## Definition 0 Tests 2 and 3 (descriptive, not in the Holm family)

- 1d train: T2 n=346 share=0.3728813559322034 p=0.20689413515280364; T3 n=244 hit=0.1598360655737705 null=0.11171106557377049 p=0.03648175912043978
- 1d hold: T2 n=46 share=0.2631578947368421 p=0.8120633831526651; T3 n=46 hit=0.08695652173913043 null=0.11083695652173912 p=0.7766116941529235
- 1h train: T2 n=3455 share=0.3456896551724138 p=0.19421108240828486; T3 n=2654 hit=0.13112283345892992 null=0.1196307460437076 p=0.2978510744627686
- 1h hold: T2 n=476 share=0.35714285714285715 p=0.29190233332425125; T3 n=454 hit=0.1343612334801762 null=0.13233810572687224 p=0.5337331334332833

## Walk-forward (inside train; not used for holdout parameters)

### def0 1d (mean T1 edge=-0.020378082799280772, mean T4 net=0.00134156486963102)
- fold 1 prefix<0.4 test to 0.55, param=0.2: T1 fib=0.4 null=0.41467091187481586 p=0.562874251497006; T4 n=18 net=-0.04858963406608223 placebo=-0.029280426376071703 p=0.7365269461077845 t=-1.1923979285276656
- fold 2 prefix<0.55 test to 0.7, param=0.25: T1 fib=0.4358974358974359 null=0.4619826896211816 p=0.7125748502994012; T4 n=9 net=0.05127276380534427 placebo=0.05175458251156671 p=0.49101796407185627 t=0.701336124862651

### def1 1d (mean T1 edge=-0.007337226066860658, mean T4 net=-0.007517756216540683)
- fold 1 prefix<0.4 test to 0.55, param=3.0: T1 fib=0.4264705882352941 null=0.4182175562646237 p=0.4431137724550898; T4 n=19 net=0.001443863106154964 placebo=-0.032895710436362136 p=0.13373253493013973 t=0.0274473838317513
- fold 2 prefix<0.55 test to 0.7, param=3.0: T1 fib=0.5205479452054794 null=0.5434754293098711 p=0.6586826347305389; T4 n=19 net=-0.01647937553923633 placebo=0.015852832523317015 p=0.8662674650698603 t=-0.6304028590914615

### def2 1d (mean T1 edge=-0.03500595480349561, mean T4 net=-0.0632690280842243)
- fold 1 prefix<0.4 test to 0.55, param=0.3: T1 fib=0.53125 null=0.540811989844253 p=0.5129740518962076; T4 n=10 net=-0.04549407911776108 placebo=-0.019380193498354615 p=0.780439121756487 t=-0.9141633945717776
- fold 2 prefix<0.55 test to 0.7, param=0.3: T1 fib=0.4090909090909091 null=0.4695408288536473 p=0.6906187624750499; T4 n=6 net=-0.08104397705068753 placebo=-0.01817480040092748 p=0.9780439121756487 t=-3.6133718837849984

### def0 1h (mean T1 edge=0.007421833806833644, mean T4 net=-0.004450942106673274)
- fold 1 prefix<0.4 test to 0.55, param=0.03: T1 fib=0.44916739702015773 null=0.45427453650065275 p=0.6227544910179641; T4 n=666 net=-0.0035172527655299296 placebo=-0.003480729848861032 p=0.530938123752495 t=-2.9155502227963015
- fold 2 prefix<0.55 test to 0.7, param=0.08: T1 fib=0.5368663594470046 null=0.5169155523528423 p=0.14171656686626746; T4 n=134 net=-0.005384631447816619 placebo=-0.009925780758144669 p=0.1217564870259481 t=-0.9655919374080218

### def1 1h (mean T1 edge=-0.0027284260645537017, mean T4 net=-0.0025796073022868837)
- fold 1 prefix<0.4 test to 0.55, param=3.0: T1 fib=0.4905555555555556 null=0.4971454288432112 p=0.6906187624750499; T4 n=517 net=-0.0022436259354934643 placebo=-0.0023424389604053118 p=0.4590818363273453 t=-1.3684003307775086


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0038.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: no per-trade export in `backtests/2026-12-03-fib-kraken-alt-swings/` (results.md and results.json are summaries).

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (the Kraken alt-swing data ends 2026-09-30, daily to 2026-12-02, before the window end)

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0038.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: `backtests/2026-12-03-fib-kraken-alt-swings/` kept price data, results.md and results.json only, with no per-trade export (Dec 5 regime REPORT, 'no trade exports').

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 22:07 | PREREG-LOG row | `backtests/PREREG-LOG.md#L13` | Kraken Fib retracement + alt swing/bounce definitions (sha c4ef3d677364) |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | mentions 2 line(s): L11, L158; e.g. “- Round-1 designs reused or cited: 2026-12-03-phi-coherence-fft/test_plan.md (never run), 2026-12-03-fib-krake” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 1 line(s): L29; e.g. “/ **Fib round 1** (2026-12-03-fib-kraken-alt-swings, Kraken, BTC/ETH/SOL) / 1d: BTC 2022-12-22, ETH 2023-07-11” |
| ~2026-12-04 23:14 | Overseer review / clearance | `backtests/2026-12-03-fib-kraken-alt-swings/researcher_code_review.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-fib-kraken-alt-swings/test_fib.py` |  |
| ~2026-12-04 23:14 | PREREG / plan | `backtests/2026-12-03-round-number-levels/test_plan.md` | mentions 1 line(s): L7; e.g. “The same official Kraken XBTUSD, ETHUSD, and SOLUSD daily and hourly OHLC used in `../2026-12-03-fib-kraken-al” |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/variants/VARIANT-F-fib-618.md` | mentions 1 line(s): L5; e.g. “After a confirmed up-leg A (swing low) to B (swing high), price retraces to the 0.618 level of the leg and bou” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-fib-kraken-alt-swings/chosen_params.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-fib-kraken-alt-swings/fetch_data.py` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-fib-kraken-alt-swings/results.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-fib-kraken-alt-swings/run.sh` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-fib-kraken-alt-swings/test_plan.md` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-phi-coherence-fft/test_plan.md` | mentions 1 line(s): L7; e.g. “The same official Kraken XBTUSD, ETHUSD, and SOLUSD daily and hourly OHLC used in `../2026-12-03-fib-kraken-al” |
| ~2026-12-04 23:15 | Chart | `findings/fibonacci/charts/equity-holdout.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/fibonacci/charts/equity-train.png` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-fib-kraken-alt-swings/data/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Results | `backtests/2026-12-03-fib-kraken-alt-swings/results.json` | listed in the catalog (results_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 2 line(s): L71, L377; e.g. “Team files used for definitions (read only, not external sources): T1 `backtests/round2-2026-12/PREREG-round2-” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L264; e.g. “### M-0038 Fibonacci Kraken alt swings” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1304; e.g. “`2026-12-03-b07-15m-reversal`, `b07-_batch`, `b07-coinbase-premium`, `b07-ethbtc-rotation`, `b07-fear-greed`, ” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L81, L593; e.g. “/ M-0038 / Fibonacci Kraken alt swings / tested; see results.md / A results.md exists in the study folder. The” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L111; e.g. “/ M-0038 / Fibonacci Kraken alt swings / tested / tested, but its own harness reports per-trade returns / pool” |

Trail size: 23 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Chart ×2; FINDINGS.md section ×1; Idea / reference note ×2; Overseer review / clearance ×2; PREREG / plan ×4; PREREG-LOG row ×1; Results ×3; Study file ×7; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
