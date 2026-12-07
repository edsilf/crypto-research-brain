# M-0078 Shorts allowed (existing rules with shorts)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Shorting, futures and bets** · Status: **tested**

## CFO's note

This re-runs existing rules with permission to bet on prices falling, while paying real futures funding and borrowing-style costs. The idea is that being able to profit from declines might help in falling markets. None of the 20 versions passed in the earlier stretch or the later check period, and shorts lost hard after fees and funding in the busy versions (many around −80% to −99%). When results were split by rising, sideways, and falling stretches, costs — not the market mood — were what turned the trades negative: many cells were ahead before fees and behind after fees in all three moods. This hasn't worked so far after costs.

| Field | Detail |
|---|---|
| Also known as | SHORT-ALLOWED; SA-S1; SA-V1–V6; SA-W-*; SA-F-*; SA-P-*; SA-FM-FULL |
| What it is | Re-test existing strategies with the option to bet on prices falling, paying real futures funding and borrowing costs. Twenty variants (Holm m = 20). |
| Where the idea came from | the Owner approved a shorting / futures / bets track on Dec 4, 2026, 11:56 PM MST. |
| Suggested by | the Owner, Dec 4, 2026, 11:56 PM MST |
| Pre-registered / locked | PREREG-SHORT-ALLOWED 45fd6b1c (locked 00:49 MST Dec 5); CODE LOCK v2 d0a2d135 at 13:49 MST Dec 5; O3 CLEARED-WITH-CONDITIONS 14:00 (review eed0a9f8482a1d42, conditions S1-S10); Lead Brain key 14:03 MST |
| Run dates | Dec 5, 2026: train 14:22-14:25 MST, holdout once 14:25-14:28 MST; report 14:30 MST; O3 accepted the results Dec 6 (raw/reviews/overseer-3/2026-12-06-sa-results-review.md); SA RUN COMPLETE row on PREREG-LOG Dec 6 15:03 MST |
| PREREG file(s) | backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** 6 train / 2 holdout variants INSUFFICIENT SAMPLE (n < 100): SA-W-1d, SA-W-1w, SA-F-1w, SA-FM-FULL|BTC/ETH/SOL (train); SA-W-1w, SA-F-1w (holdout)
- **In plain words:** This hasn't worked. 0 of 20 variants passed in train or holdout (train 14 FAIL + 6 INSUFFICIENT SAMPLE; holdout 18 FAIL + 2 INSUFFICIENT SAMPLE). Shorts lost hard after Kraken costs and OKX funding: train SA-S1 1,269 trades, -98.87% (cluster t -10.71); SA-V1 -98.23%; SA-V3 -98.78%; SA-V4 -84.06%; SA-F-4h -87.03%; SA-P-4h -82.40%. Best train rows: SA-P-1d +3.51% (157 trades, t 0.57) and SA-V5-LS +0.91% (211 trades, t 0.14; R:R non-compliant). No short leg reached t > 3. Equal-weight buy-and-hold over the SA-S1 coins in train: -50.37%. Market-conditions split (REGIME-RULE View 1, coin's own 90-day mood; variant x mood cells with at least 30 trades): train, mean net after Kraken costs above zero in 1 of 13 Rising, 3 of 16 Sideways, 1 of 15 Falling cells; before fees (gross) 9 of 13, 12 of 16, 11 of 15; Binance.US-like 1, 3, 1. Holdout net 1 of 19, 2 of 18, 0 of 17; gross 10, 13, 8. So costs, not the market mood, are what turn these trades negative. Not executable by the Owner (Binance.US spot only); OKX funding is a proxy. results.md sha ea3e154b.
- **On disk now (backtests/2026-12-05-shorts-futures-set):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-05-shorts-futures-set/results/SA/results.md; results-train.json; results-holdout.json; regime-split-train.md; regime-split-holdout.md; per-trade-*.csv
- **Charts:** findings/market-regimes/charts/shorts-futures-SA_regime_split_train.png; findings/market-regimes/charts/shorts-futures-SA_regime_split_holdout.png
- **Related methods / re-tests:** [M-0079](M-0079-funding-carry.md) Funding carry (queued); [M-0080](M-0080-hedging-a-holding.md) Hedging a holding (queued); [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0078-T1:** changes more than timing — not a pure timing variant: Funding above 0.05% per 8 h as trigger
- **M-0078-T2:** changes more than timing — not a pure timing variant: Supertrend ATR 10 x 3
- **M-0078-T3:** changes more than timing — not a pure timing variant: Donchian short

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0078.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured in this pass: per-trade files exist (`backtests/2026-12-05-shorts-futures-set/results/SA/per-trade-*.csv`, columns gross_ret and net_ret), but the gap between them (for example SA-P-1d holdout long: gross +0.023%, net -0.043% per trade) is far below the 1.60% Kraken round trip the study says it charged, so whether the columns are per position or per account was not confirmed; a fee-only venue row could be wrong by the position size, so none is shown. Short trades are NOT EXECUTABLE BY the Owner on the five the Owner's jurisdiction spot venues.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested with its own harness that pays real futures funding (OKX) and borrowing costs; the spot Kraken-primary book function does not represent that, and no trailing-window book was built

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0078.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`). Quoted as written from the study's own files (not recomputed): `backtests/2026-12-05-shorts-futures-set/results/SA/regime-split-train.md` and `regime-split-holdout.md`. Short trades: NOT EXECUTABLE BY the Owner. Descriptive only, never a gate.

### Train

#### Market conditions (SA, train; descriptive only, never a gate)

Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means; 'n < 30' cells are marked too few to judge. Label price sources used: coinbase-snapshot 11117 trades.

| variant | regime | n | mean gross | mean net (Kraken) | mean Binance.US-like | win rate net | judge |
|---|---|---:|---:|---:|---:|---:|---|
| SA-S1 | Rising | 42 | -0.084% | -0.435% | -0.184% | 28.571% | ok |
| SA-S1 | Sideways | 305 | -0.017% | -0.553% | -0.117% | 28.852% | ok |
| SA-S1 | Falling | 919 | 0.037% | -0.272% | -0.063% | 41.458% | ok |
| SA-S1 | Unlabeled | 3 | -0.500% | -0.750% | -0.600% | 33.333% | too few to judge |
| SA-S1 | check | 1269 | buckets sum to total: True | | | | |
| SA-V1 | Rising | 174 | 0.025% | -0.398% | -0.075% | 37.356% | ok |
| SA-V1 | Sideways | 346 | 0.078% | -0.400% | -0.022% | 36.994% | ok |
| SA-V1 | Falling | 615 | 0.003% | -0.304% | -0.097% | 37.724% | ok |
| SA-V1 | Unlabeled | 9 | 0.129% | -0.157% | 0.029% | 44.444% | too few to judge |
| SA-V1 | check | 1144 | buckets sum to total: True | | | | |
| SA-V2 | Rising | 289 | 0.024% | -0.189% | -0.076% | 40.484% | ok |
| SA-V2 | Sideways | 309 | 0.004% | -0.217% | -0.096% | 38.188% | ok |
| SA-V2 | Falling | 763 | 0.033% | -0.170% | -0.067% | 41.284% | ok |
| SA-V2 | Unlabeled | 50 | -0.066% | -0.227% | -0.166% | 36.000% | ok |
| SA-V2 | check | 1411 | buckets sum to total: True | | | | |
| SA-V3 | Rising | 110 | 0.043% | -0.410% | -0.057% | 25.455% | ok |
| SA-V3 | Sideways | 337 | 0.046% | -0.427% | -0.054% | 29.080% | ok |
| SA-V3 | Falling | 702 | 0.012% | -0.325% | -0.088% | 25.356% | ok |
| SA-V3 | Unlabeled | 17 | -0.190% | -0.617% | -0.290% | 11.765% | too few to judge |
| SA-V3 | check | 1166 | buckets sum to total: True | | | | |
| SA-V4 | Rising | 120 | 0.001% | -0.100% | -0.099% | 36.667% | ok |
| SA-V4 | Sideways | 473 | -0.002% | -0.100% | -0.102% | 37.421% | ok |
| SA-V4 | Falling | 1214 | 0.004% | -0.096% | -0.096% | 40.445% | ok |
| SA-V4 | Unlabeled | 31 | -0.095% | -0.188% | -0.195% | 19.355% | ok |
| SA-V4 | check | 1838 | buckets sum to total: True | | | | |
| SA-V6 | Rising | 177 | -0.010% | -0.208% | -0.110% | 38.418% | ok |
| SA-V6 | Sideways | 143 | -0.037% | -0.237% | -0.137% | 36.364% | ok |
| SA-V6 | Falling | 421 | 0.025% | -0.173% | -0.075% | 40.380% | ok |
| SA-V6 | Unlabeled | 24 | 0.005% | -0.198% | -0.095% | 37.500% | too few to judge |
| SA-V6 | check | 765 | buckets sum to total: True | | | | |
| SA-S2-LS | Rising | 100 | 0.001% | -0.066% | -0.099% | 39.000% | ok |
| SA-S2-LS | Sideways | 122 | 0.082% | 0.000% | -0.018% | 35.246% | ok |
| SA-S2-LS | Falling | 160 | 0.023% | -0.035% | -0.077% | 40.000% | ok |
| SA-S2-LS | Unlabeled | 3 | 0.039% | -0.004% | -0.061% | 33.333% | too few to judge |
| SA-S2-LS | check | 385 | buckets sum to total: True | | | | |
| SA-V5-LS | Rising | 51 | 0.002% | -0.069% | -0.098% | 45.098% | ok |
| SA-V5-LS | Sideways | 69 | 0.173% | 0.090% | 0.073% | 37.681% | ok |
| SA-V5-LS | Falling | 90 | 0.059% | -0.001% | -0.041% | 33.333% | ok |
| SA-V5-LS | Unlabeled | 1 | -0.323% | -0.357% | -0.423% | 0.000% | too few to judge |
| SA-V5-LS | check | 211 | buckets sum to total: True | | | | |
| SA-W-4h | Rising | 80 | 0.125% | -0.050% | 0.025% | 48.750% | ok |
| SA-W-4h | Sideways | 56 | 0.048% | -0.180% | -0.052% | 39.286% | ok |
| SA-W-4h | Falling | 126 | -0.017% | -0.206% | -0.117% | 36.508% | ok |
| SA-W-4h | Unlabeled | 9 | -0.438% | -0.622% | -0.538% | 0.000% | too few to judge |
| SA-W-4h | check | 271 | buckets sum to total: True | | | | |
| SA-W-1d | Rising | 6 | -0.368% | -0.437% | -0.468% | 16.667% | too few to judge |
| SA-W-1d | Sideways | 13 | -0.105% | -0.206% | -0.205% | 30.769% | too few to judge |
| SA-W-1d | Falling | 16 | -0.101% | -0.175% | -0.201% | 31.250% | too few to judge |
| SA-W-1d | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-W-1d | check | 35 | buckets sum to total: True | | | | |
| SA-W-1w | Rising | 10 | -0.134% | -0.157% | -0.234% | 40.000% | too few to judge |
| SA-W-1w | Sideways | 6 | -0.138% | -0.165% | -0.238% | 16.667% | too few to judge |
| SA-W-1w | Falling | 3 | 0.377% | 0.353% | 0.277% | 66.667% | too few to judge |
| SA-W-1w | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-W-1w | check | 19 | buckets sum to total: True | | | | |
| SA-F-4h | Rising | 163 | 0.082% | -0.151% | -0.018% | 33.129% | ok |
| SA-F-4h | Sideways | 225 | 0.002% | -0.346% | -0.098% | 21.778% | ok |
| SA-F-4h | Falling | 322 | 0.006% | -0.270% | -0.094% | 26.398% | ok |
| SA-F-4h | Unlabeled | 17 | -0.356% | -0.672% | -0.456% | 5.882% | too few to judge |
| SA-F-4h | check | 727 | buckets sum to total: True | | | | |
| SA-F-1d | Rising | 26 | 0.243% | 0.146% | 0.143% | 53.846% | too few to judge |
| SA-F-1d | Sideways | 52 | -0.014% | -0.128% | -0.114% | 30.769% | ok |
| SA-F-1d | Falling | 57 | -0.155% | -0.257% | -0.255% | 22.807% | ok |
| SA-F-1d | Unlabeled | 1 | -0.500% | -0.586% | -0.600% | 0.000% | too few to judge |
| SA-F-1d | check | 136 | buckets sum to total: True | | | | |
| SA-F-1w | Rising | 3 | -0.199% | -0.247% | -0.299% | 33.333% | too few to judge |
| SA-F-1w | Sideways | 0 | - | - | - | - | too few to judge |
| SA-F-1w | Falling | 0 | - | - | - | - | too few to judge |
| SA-F-1w | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-F-1w | check | 3 | buckets sum to total: True | | | | |
| SA-P-4h | Rising | 242 | -0.035% | -0.194% | -0.135% | 34.711% | ok |
| SA-P-4h | Sideways | 362 | 0.079% | -0.168% | -0.021% | 38.398% | ok |
| SA-P-4h | Falling | 463 | 0.059% | -0.123% | -0.041% | 41.685% | ok |
| SA-P-4h | Unlabeled | 28 | -0.022% | -0.177% | -0.122% | 35.714% | too few to judge |
| SA-P-4h | check | 1095 | buckets sum to total: True | | | | |
| SA-P-1d | Rising | 35 | 0.100% | 0.039% | -0.000% | 48.571% | ok |
| SA-P-1d | Sideways | 53 | 0.083% | 0.001% | -0.017% | 49.057% | ok |
| SA-P-1d | Falling | 67 | 0.111% | 0.046% | 0.011% | 50.746% | ok |
| SA-P-1d | Unlabeled | 2 | 0.125% | 0.080% | 0.025% | 50.000% | too few to judge |
| SA-P-1d | check | 157 | buckets sum to total: True | | | | |
| SA-FM-FULL|BTC | Rising | 12 | -0.222% | -2.114% | -0.322% | 0.000% | too few to judge |
| SA-FM-FULL|BTC | Sideways | 38 | 0.318% | -1.387% | 0.218% | 15.789% | ok |
| SA-FM-FULL|BTC | Falling | 27 | -0.461% | -2.145% | -0.561% | 7.407% | too few to judge |
| SA-FM-FULL|BTC | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|BTC | check | 77 | buckets sum to total: True | | | | |
| SA-FM-FULL|ETH | Rising | 21 | -0.050% | -1.671% | -0.150% | 14.286% | too few to judge |
| SA-FM-FULL|ETH | Sideways | 36 | 0.639% | -1.077% | 0.539% | 25.000% | ok |
| SA-FM-FULL|ETH | Falling | 21 | -0.721% | -2.382% | -0.821% | 0.000% | too few to judge |
| SA-FM-FULL|ETH | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|ETH | check | 78 | buckets sum to total: True | | | | |
| SA-FM-FULL|SOL | Rising | 12 | -0.507% | -2.022% | -0.607% | 16.667% | too few to judge |
| SA-FM-FULL|SOL | Sideways | 26 | -0.639% | -2.278% | -0.739% | 7.692% | too few to judge |
| SA-FM-FULL|SOL | Falling | 42 | -1.059% | -2.662% | -1.159% | 11.905% | ok |
| SA-FM-FULL|SOL | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|SOL | check | 80 | buckets sum to total: True | | | | |
| SA-FM-FULL|BASKET | Rising | 47 | -0.198% | -0.724% | -0.298% | 6.383% | ok |
| SA-FM-FULL|BASKET | Sideways | 111 | 0.004% | -0.530% | -0.096% | 18.018% | ok |
| SA-FM-FULL|BASKET | Falling | 92 | -0.216% | -0.727% | -0.316% | 14.130% | ok |
| SA-FM-FULL|BASKET | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|BASKET | check | 250 | buckets sum to total: True | | | | |

### Holdout

#### Market conditions (SA, holdout; descriptive only, never a gate)

Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means; 'n < 30' cells are marked too few to judge. Label price sources used: coinbase-snapshot 13514 trades.

| variant | regime | n | mean gross | mean net (Kraken) | mean Binance.US-like | win rate net | judge |
|---|---|---:|---:|---:|---:|---:|---|
| SA-S1 | Rising | 599 | 0.005% | -0.327% | -0.095% | 35.392% | ok |
| SA-S1 | Sideways | 306 | -0.028% | -0.527% | -0.128% | 27.778% | ok |
| SA-S1 | Falling | 142 | -0.053% | -0.616% | -0.153% | 28.169% | ok |
| SA-S1 | Unlabeled | 5 | 0.745% | 0.242% | 0.645% | 60.000% | too few to judge |
| SA-S1 | check | 1052 | buckets sum to total: True | | | | |
| SA-V1 | Rising | 429 | 0.011% | -0.326% | -0.089% | 38.462% | ok |
| SA-V1 | Sideways | 345 | 0.028% | -0.436% | -0.072% | 34.493% | ok |
| SA-V1 | Falling | 353 | 0.081% | -0.349% | -0.019% | 42.493% | ok |
| SA-V1 | Unlabeled | 15 | 0.269% | -0.090% | 0.169% | 53.333% | too few to judge |
| SA-V1 | check | 1142 | buckets sum to total: True | | | | |
| SA-V2 | Rising | 886 | -0.011% | -0.200% | -0.111% | 39.616% | ok |
| SA-V2 | Sideways | 188 | 0.028% | -0.167% | -0.072% | 42.021% | ok |
| SA-V2 | Falling | 168 | -0.030% | -0.284% | -0.130% | 33.333% | ok |
| SA-V2 | Unlabeled | 58 | -0.029% | -0.223% | -0.129% | 36.207% | ok |
| SA-V2 | check | 1300 | buckets sum to total: True | | | | |
| SA-V3 | Rising | 515 | 0.014% | -0.379% | -0.086% | 25.049% | ok |
| SA-V3 | Sideways | 351 | 0.074% | -0.383% | -0.026% | 28.775% | ok |
| SA-V3 | Falling | 311 | 0.103% | -0.322% | 0.003% | 31.511% | ok |
| SA-V3 | Unlabeled | 11 | -0.167% | -0.113% | -0.267% | 36.364% | too few to judge |
| SA-V3 | check | 1188 | buckets sum to total: True | | | | |
| SA-V4 | Rising | 798 | -0.008% | -0.109% | -0.108% | 38.221% | ok |
| SA-V4 | Sideways | 538 | 0.003% | -0.096% | -0.097% | 35.688% | ok |
| SA-V4 | Falling | 532 | 0.014% | -0.087% | -0.086% | 41.541% | ok |
| SA-V4 | Unlabeled | 11 | 0.335% | 0.188% | 0.235% | 72.727% | too few to judge |
| SA-V4 | check | 1879 | buckets sum to total: True | | | | |
| SA-V6 | Rising | 611 | -0.009% | -0.217% | -0.109% | 37.971% | ok |
| SA-V6 | Sideways | 238 | 0.039% | -0.175% | -0.061% | 40.756% | ok |
| SA-V6 | Falling | 446 | 0.030% | -0.180% | -0.070% | 41.480% | ok |
| SA-V6 | Unlabeled | 36 | 0.058% | -0.116% | -0.042% | 44.444% | ok |
| SA-V6 | check | 1331 | buckets sum to total: True | | | | |
| SA-S2-LS | Rising | 229 | 0.032% | -0.029% | -0.068% | 39.301% | ok |
| SA-S2-LS | Sideways | 146 | 0.026% | -0.053% | -0.074% | 31.507% | ok |
| SA-S2-LS | Falling | 206 | 0.007% | -0.057% | -0.093% | 36.408% | ok |
| SA-S2-LS | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-S2-LS | check | 581 | buckets sum to total: True | | | | |
| SA-V5-LS | Rising | 126 | 0.064% | 0.003% | -0.036% | 35.714% | ok |
| SA-V5-LS | Sideways | 78 | 0.030% | -0.047% | -0.070% | 34.615% | ok |
| SA-V5-LS | Falling | 112 | -0.077% | -0.141% | -0.177% | 34.821% | ok |
| SA-V5-LS | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-V5-LS | check | 316 | buckets sum to total: True | | | | |
| SA-W-4h | Rising | 144 | 0.013% | -0.134% | -0.087% | 40.972% | ok |
| SA-W-4h | Sideways | 107 | 0.045% | -0.176% | -0.055% | 43.925% | ok |
| SA-W-4h | Falling | 229 | 0.064% | -0.132% | -0.036% | 43.231% | ok |
| SA-W-4h | Unlabeled | 8 | -0.346% | -0.426% | -0.446% | 12.500% | too few to judge |
| SA-W-4h | check | 488 | buckets sum to total: True | | | | |
| SA-W-1d | Rising | 41 | -0.013% | -0.075% | -0.113% | 39.024% | ok |
| SA-W-1d | Sideways | 37 | 0.034% | -0.043% | -0.066% | 43.243% | ok |
| SA-W-1d | Falling | 33 | -0.111% | -0.178% | -0.211% | 30.303% | ok |
| SA-W-1d | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-W-1d | check | 111 | buckets sum to total: True | | | | |
| SA-W-1w | Rising | 14 | 0.093% | 0.071% | -0.007% | 50.000% | too few to judge |
| SA-W-1w | Sideways | 5 | 0.396% | 0.368% | 0.296% | 80.000% | too few to judge |
| SA-W-1w | Falling | 5 | 0.228% | 0.208% | 0.128% | 60.000% | too few to judge |
| SA-W-1w | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-W-1w | check | 24 | buckets sum to total: True | | | | |
| SA-F-4h | Rising | 358 | 0.040% | -0.180% | -0.060% | 30.726% | ok |
| SA-F-4h | Sideways | 253 | -0.044% | -0.354% | -0.144% | 22.530% | ok |
| SA-F-4h | Falling | 492 | -0.065% | -0.380% | -0.165% | 20.122% | ok |
| SA-F-4h | Unlabeled | 17 | -0.127% | -0.261% | -0.227% | 17.647% | too few to judge |
| SA-F-4h | check | 1120 | buckets sum to total: True | | | | |
| SA-F-1d | Rising | 78 | -0.009% | -0.088% | -0.109% | 30.769% | ok |
| SA-F-1d | Sideways | 82 | 0.145% | 0.026% | 0.045% | 41.463% | ok |
| SA-F-1d | Falling | 90 | -0.004% | -0.092% | -0.104% | 32.222% | ok |
| SA-F-1d | Unlabeled | 1 | 1.644% | 1.539% | 1.544% | 100.000% | too few to judge |
| SA-F-1d | check | 251 | buckets sum to total: True | | | | |
| SA-F-1w | Rising | 30 | 0.004% | -0.028% | -0.096% | 36.667% | ok |
| SA-F-1w | Sideways | 4 | 0.562% | 0.534% | 0.462% | 75.000% | too few to judge |
| SA-F-1w | Falling | 5 | -0.088% | -0.128% | -0.188% | 40.000% | too few to judge |
| SA-F-1w | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-F-1w | check | 39 | buckets sum to total: True | | | | |
| SA-P-4h | Rising | 510 | 0.009% | -0.148% | -0.091% | 38.235% | ok |
| SA-P-4h | Sideways | 404 | 0.049% | -0.148% | -0.051% | 41.337% | ok |
| SA-P-4h | Falling | 691 | 0.015% | -0.189% | -0.085% | 36.469% | ok |
| SA-P-4h | Unlabeled | 28 | 0.261% | 0.157% | 0.161% | 64.286% | too few to judge |
| SA-P-4h | check | 1633 | buckets sum to total: True | | | | |
| SA-P-1d | Rising | 112 | -0.013% | -0.074% | -0.113% | 37.500% | ok |
| SA-P-1d | Sideways | 59 | 0.120% | 0.047% | 0.020% | 52.542% | ok |
| SA-P-1d | Falling | 102 | 0.052% | -0.011% | -0.048% | 42.157% | ok |
| SA-P-1d | Unlabeled | 7 | 0.036% | 0.002% | -0.064% | 42.857% | too few to judge |
| SA-P-1d | check | 280 | buckets sum to total: True | | | | |
| SA-FM-FULL|BTC | Rising | 56 | -0.272% | -1.845% | -0.372% | 3.571% | ok |
| SA-FM-FULL|BTC | Sideways | 35 | -0.458% | -1.930% | -0.558% | 2.857% | ok |
| SA-FM-FULL|BTC | Falling | 29 | -0.180% | -1.725% | -0.280% | 13.793% | too few to judge |
| SA-FM-FULL|BTC | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|BTC | check | 120 | buckets sum to total: True | | | | |
| SA-FM-FULL|ETH | Rising | 67 | 0.158% | -1.326% | 0.058% | 23.881% | ok |
| SA-FM-FULL|ETH | Sideways | 32 | 0.366% | -1.157% | 0.266% | 25.000% | ok |
| SA-FM-FULL|ETH | Falling | 50 | -0.138% | -1.711% | -0.238% | 20.000% | ok |
| SA-FM-FULL|ETH | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|ETH | check | 149 | buckets sum to total: True | | | | |
| SA-FM-FULL|SOL | Rising | 52 | -0.489% | -1.802% | -0.589% | 23.077% | ok |
| SA-FM-FULL|SOL | Sideways | 56 | -0.131% | -1.823% | -0.231% | 14.286% | ok |
| SA-FM-FULL|SOL | Falling | 36 | -0.582% | -2.045% | -0.682% | 8.333% | ok |
| SA-FM-FULL|SOL | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|SOL | check | 144 | buckets sum to total: True | | | | |
| SA-FM-FULL|BASKET | Rising | 173 | -0.038% | -0.538% | -0.138% | 19.653% | ok |
| SA-FM-FULL|BASKET | Sideways | 95 | -0.083% | -0.632% | -0.183% | 13.684% | ok |
| SA-FM-FULL|BASKET | Falling | 98 | -0.100% | -0.600% | -0.200% | 15.306% | ok |
| SA-FM-FULL|BASKET | Unlabeled | 0 | - | - | - | - | too few to judge |
| SA-FM-FULL|BASKET | check | 366 | buckets sum to total: True | | | | |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access.md` | mentions 2 line(s): L8, L145; e.g. “Authority: The Owner via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u): shorting, futures and bets track (SHORT-” |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/round_number_osler.md` | mentions 1 line(s): L27; e.g. “"difference_from_spec_A": "paper fleet extension: trades both bounce and break, paper shorts allowed, SOL incl” |
| 2026-12-04 23:56 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L97` | 2026-12-04 23:56 MST — the Owner approves a shorting, futures and betting research track (t293u) |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` | mentions 1 line(s): L18; e.g. “- Used by FUNDING-CARRY only (FC-2 units BTC-BN, ETH-BN, TOP25-BN). SHORT-ALLOWED and HEDGE do not read these ” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 3 line(s): L5, L56, L59; e.g. “- the Owner, Lead Brain's chat, 2026-12-05 00:57:37 MST (t310u): "More history and more coins it is, then." The request,” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 3 line(s): L2, L18, L35; e.g. “STATUS: DRAFT, NOT LOCKED, NOT RUN. Written 2026-12-05 13:41 MST (America/Denver) by the Crypto Backtester exe” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` | mentions 1 line(s): L18; e.g. “- Used by FUNDING-CARRY only (FC-2 units BTC-BN, ETH-BN, TOP25-BN). SHORT-ALLOWED and HEDGE do not read these ” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 3 line(s): L5, L56, L59; e.g. “- the Owner, Lead Brain's chat, 2026-12-05 00:57:37 MST (t310u): "More history and more coins it is, then." The request,” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 3 line(s): L2, L18, L35; e.g. “STATUS: DRAFT, NOT LOCKED, NOT RUN. Written 2026-12-05 13:41 MST (America/Denver) by the Crypto Backtester exe” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` | mentions 1 line(s): L18; e.g. “- Used by FUNDING-CARRY only (FC-2 units BTC-BN, ETH-BN, TOP25-BN). SHORT-ALLOWED and HEDGE do not read these ” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 3 line(s): L5, L56, L59; e.g. “- the Owner, Lead Brain's chat, 2026-12-05 00:57:37 MST (t310u): "More history and more coins it is, then." The request,” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 3 line(s): L2, L18, L35; e.g. “STATUS: DRAFT, NOT LOCKED, NOT RUN. Written 2026-12-05 13:41 MST (America/Denver) by the Crypto Backtester exe” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md` | mentions 11 line(s): L1, L8, L19, L51, L52, L66 (+5 more); e.g. “# Overseer 3: shorts-futures set v2 review (SHORT-ALLOWED, FUNDING-CARRY, HEDGE; CODE LOCK v2 d0a2d135)” |
| 2026-12-05 | Overseer review / clearance | `references/2026-12-05-d-winter-fractal-economics-review.md` | mentions 1 line(s): L38; e.g. “/ 10 / FractalWave signals: next-day entry, a target price, an expiry date, cycle lengths 9–19 trading days in” |
| ~2026-12-05 00:07 | Code lock / hashes | `backtests/2026-12-05-shorts-futures-set/prereg/COPY-SHAS.txt` |  |
| ~2026-12-05 00:29 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/data/` | 1957 files (code, logs, data, results csv, charts) |
| ~2026-12-05 00:30 | Study file | `backtests/2026-12-05-shorts-futures-set/terms/KRAKEN-MARGIN-FEES.md` | mentions 1 line(s): L9; e.g. “Rates are today's; historical margin rates were not published in a form that was read, so applying them to 202” |
| ~2026-12-05 00:36 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/_bodies.py` |  |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-FUNDING-CARRY.md` | mentions 3 line(s): L25, L55, L70; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-HEDGE.md` | mentions 3 line(s): L25, L53, L68; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md` | listed in the catalog (prereg_path); mentions 21 line(s): L1, L2, L15, L20, L21, L26 (+15 more); e.g. “# PREREG SHORT-ALLOWED: the existing strategies with their own short side, real perp funding or Kraken margin ” |
| ~2026-12-05 00:48 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/_compose.py` |  |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-06-fc-fastcheck/prereg/PREREG-FUNDING-CARRY.md` | mentions 3 line(s): L25, L55, L70; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 00:49 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/lock_sf.sh` |  |
| 2026-12-05 00:49 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L230` | shorts-futures PREREG SHORT-ALLOWED (20 variants, Holm m = 20, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) (sha 45fd6b1c928b) |
| 2026-12-05 00:49 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L231` | shorts-futures PREREG FUNDING-CARRY (12 variants, Holm m = 12, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) (sha fbc6676a33da) |
| 2026-12-05 00:49 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L232` | shorts-futures PREREG HEDGE (8 variants, Holm m = 8, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) (sha aea3a93cbea6) |
| 2026-12-05 00:50 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L233` | shorts-futures CODE LOCK (40 files chmod 444) after synthetic self-test 37 / 37 PASS (sha ec86e12f817c) |
| ~2026-12-05 00:51 | Appendix A (counts) | `backtests/2026-12-05-shorts-futures-set/APPENDIX-A-counts.json` |  |
| 2026-12-05 00:51 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L234` | shorts-futures APPENDIX A: Block A counts only (no return/P&L/stop outcome), power flags at POWER_N = 67 (sha f2d3309ae017) |
| ~2026-12-05 00:52 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/REVIEW-PACKET-for-O3.md` | mentions 23 line(s): L10, L21, L38, L47, L53, L60 (+17 more); e.g. “- prereg/PREREG-SHORT-ALLOWED.md, PREREG-FUNDING-CARRY.md, PREREG-HEDGE.md (chmod 444)” |
| ~2026-12-05 01:00 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/terms/` | 43 files (code, logs, data, results csv, charts) |
| ~2026-12-05 01:23 | README | `backtests/2026-12-05-shorts-futures-set/README.md` | mentions 3 line(s): L1, L10, L38; e.g. “# shorts-futures set — SHORT-ALLOWED, FUNDING-CARRY, HEDGE” |
| ~2026-12-05 01:23 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/SOURCES-WORDING-FC-AMENDMENTS.md` |  |
| ~2026-12-05 13:07 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/data-binance/` | 59949 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:08 | Appendix A (counts) | `backtests/2026-12-05-shorts-futures-set/APPENDIX-FC-W-counts-prelock.json` |  |
| ~2026-12-05 13:41 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-DRAFT-SHAS.txt` |  |
| ~2026-12-05 13:46 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/lock_fc_amend.sh` |  |
| ~2026-12-05 13:46 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/lock_fc_amend_chain.sh` |  |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L287` | shorts-futures FC AMENDMENT FC-1 (Binance funding/kline data admitted as DATA ONLY under the 00:58 MST rule change; separate data-binance/ MANIFEST; BACKTEST ONLY) (sha dd402a973db8) |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L288` | shorts-futures FC AMENDMENT FC-2 (FUNDING-CARRY widened: Binance Vision history from 2020-01, BitMEX not measured; point-in-time monthly top-25 USDT perps by 30-day quote (sha a0360da28df1) |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L289` | shorts-futures FC AMENDMENT FC-3 (set-wide DESCRIPTIVE per-trade output + Rising/Sideways/Falling market-conditions split per findings/market-regimes/REGIME-RULE.md, the Owner' (sha cd9ed33adb0c) |
| ~2026-12-05 13:49 | Code lock / hashes | `backtests/2026-12-05-shorts-futures-set/prereg/CODE-HASHES.sha256` |  |
| ~2026-12-05 13:49 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/selftest/` | 2379 files (code, logs, data, results csv, charts) |
| 2026-12-05 13:49 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L291` | shorts-futures CODE LOCK v2 (49 files chmod 444) after synthetic self-test 52 / 52 PASS (FC amendments FC-1, FC-2) (sha d0a2d13530a3) |
| ~2026-12-05 13:50 | Appendix A (counts) | `backtests/2026-12-05-shorts-futures-set/APPENDIX-FC-W-counts.json` |  |
| ~2026-12-05 13:50 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/REVIEW-PACKET-for-O3-v2.md` | mentions 4 line(s): L29, L56, L66, L115; e.g. “/ prereg/PREREG-SHORT-ALLOWED.md / 45fd6b1c928bc4fc8bd6e351bdb31a930b65e38855b5ecadab39a5ac6ab9fed6 /” |
| 2026-12-05 13:50 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L293` | shorts-futures APPENDIX FC-W: Block A counts only for 21 FC variants (n, N_eff cluster/weeks, power flags at POWER_N 67 OKX / 138 BN; no return/P&L/funding-level statisti (sha 64111adfac31) |
| 2026-12-05 14:03 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L297` | short-allowed clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, NOT EXECUTABLE BY the Owner, research only; all review conditions accepted as binding (OKX proxy  (sha eed0a9f8482a) |
| 2026-12-05 14:03 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L298` | funding-carry clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, effectively descriptive, NOT EXECUTABLE BY the Owner; all review conditions accepted as binding ( (sha eed0a9f8482a) |
| 2026-12-05 14:06 | PREREG-LOG row | `backtests/PREREG-LOG.md#L299` | shorts-futures log correction, report only: the notes field of the 13:49 MST shorts-futures lock row holds pasted text from another set's row, which adds extra pipe chara (sha 88bea476b407) |
| ~2026-12-05 14:25 | Study file | `backtests/2026-12-05-shorts-futures-set/results/SA/regime-split-train.md` | listed in the catalog (results_path); mentions 100 line(s): L7, L8, L9, L10, L11, L12 (+94 more); e.g. “/ SA-S1 / Rising / 42 / -0.084% / -0.435% / -0.184% / 28.571% / ok /” |
| ~2026-12-05 14:25 | Results | `backtests/2026-12-05-shorts-futures-set/results/SA/results-train.json` | listed in the catalog (results_path) |
| ~2026-12-05 14:25 | Chart | `findings/market-regimes/charts/shorts-futures-SA_regime_split_train.png` | listed in the catalog (charts_path) |
| ~2026-12-05 14:28 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/results/` | 88 files (code, logs, data, results csv, charts) |
| ~2026-12-05 14:28 | Study file | `backtests/2026-12-05-shorts-futures-set/results/SA/regime-split-holdout.md` | listed in the catalog (results_path); mentions 100 line(s): L7, L8, L9, L10, L11, L12 (+94 more); e.g. “/ SA-S1 / Rising / 599 / 0.005% / -0.327% / -0.095% / 35.392% / ok /” |
| ~2026-12-05 14:28 | Results | `backtests/2026-12-05-shorts-futures-set/results/SA/results-holdout.json` | listed in the catalog (results_path) |
| ~2026-12-05 14:28 | Chart | `findings/market-regimes/charts/shorts-futures-SA_regime_split_holdout.png` | listed in the catalog (charts_path) |
| ~2026-12-05 14:30 | Study file | `backtests/2026-12-05-shorts-futures-set/report/make_report.py` |  |
| ~2026-12-05 14:30 | Results | `backtests/2026-12-05-shorts-futures-set/results/SA/results.md` | listed in the catalog (results_path); mentions 282 line(s): L1, L8, L17, L18, L19, L20 (+276 more); e.g. “# SHORT-ALLOWED results (shorts-futures set v2) BACKTEST ONLY” |
| 2026-12-06 | Study file | `ALERTS-archive-2026-12-06.md` | mentions 1 line(s): L2; e.g. “Moved from ALERTS.md on 2026-12-06 18:32 MST by the Lead Technician (audit SA-18). Line order is unchanged. Li” |
| 2026-12-06 | Study file | `backtests/2026-12-05-shorts-futures-set/raw/sources/NOTES-2026-12-06.md` | mentions 1 line(s): L49; e.g. “3. Opening/rollover: the scored row uses the top of the Dec 5 Pro range (BTC 0.02%, ETH/SOL 0.04% per open and” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-sa-results-review.md` | mentions 1 line(s): L1; e.g. “# Overseer 3 — SHORT-ALLOWED (SA) results review (8 AM window, 2026-12-06)” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | mentions 1 line(s): L111; e.g. “/ SP-SIDE-SHORT / Shorts allowed (FractalWave signals include shorts; its 2019 results include longs and short” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 5 line(s): L16, L94, L370, L383, L389; e.g. “Scope of this block: the 15 catalog methods with status "tested" from M-0040 to M-0082 in catalog order: M-004” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 2 line(s): L384, L386; e.g. “### M-0078 Shorts allowed (existing rules with shorts)” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/fees-md-rehash-note-2026-12-06.md` | mentions 1 line(s): L1; e.g. “# Note on references/fees.md re-hash (2026-12-06, Crypto Backtester, audit SA-11)” |
| 2026-12-06 15:03 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L302` | shorts-futures SA RUN COMPLETE (short-allowed; train 14:22:30-14:25:02 MST, holdout once 14:25:03-14:28:40 MST on 2026-12-05, after the 14:03 MST second key; driver run_s (sha ea3e154b9867) |
| ~2026-12-06 15:09 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/code/` | 50 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:12 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/raw/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:15 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/logs/` | 57 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:15 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/hedge-v2/PREREG-HEDGE-V2.md` | mentions 3 line(s): L9, L41, L71; e.g. “/ H2 stop / hedge closed only on regime exit, no stop / Hard stop on every short segment at F0 x (1 + 2 x ATR1” |
| ~2026-12-06 15:15 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/prereg/hedge-v2/REVIEW-PACKET-HEDGE-V2-for-O3.md` | mentions 1 line(s): L18; e.g. “2. H2: stop at 2 x ATR14d (same as locked SA-S2), 0.5% risk sizing, target at 1.5 x stop distance, 24 h + regi” |
| 2026-12-06 15:15 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L316` | shorts-futures HEDGE-V2 prereg draft filed (not locked, not run; answers Overseer 3 H1-H5; liquidation at 40% margin level with a 2% fee, conversion fees if a deficiency  (sha 95379f7bbae1) |
| 2026-12-06 16:38 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L175` | 2026-12-06 16:38 MST: Second Backtester (open decision) |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-OTHER.md` | mentions 2 line(s): L21, L25; e.g. “### M-0078 Shorts allowed (existing rules with shorts)” |
| ~2026-12-06 17:27 | PREREG / plan | `backtests/2026-12-06-hedge-v2/PREREG-HEDGE-V2-R1.md` | mentions 1 line(s): L79; e.g. “It does not run anything, does not add a CODE LOCK, does not touch the FC run or the shorts-futures folder, do” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L26; e.g. “/ 16 / M-0078-T3 / M-0078 / Shorts allowed (existing rules with shorts) / tested / single cell (Researcher lab” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L22; e.g. “- M-0078 Shorts allowed (existing rules with shorts) (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-OTHER.md` | mentions 1 line(s): L6; e.g. “### M-0078-T3 (parent M-0078 Shorts allowed (existing rules with shorts))” |
| 2026-12-06 18:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L394` | RE-HASH, REPORT ONLY, NOT a key (Lead Technician, audit SA-11): references/fees.md changed after the hash first logged in row 22 (sha 611f980a7d76) |
| 2026-12-06 18:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L395` | RE-HASH, REPORT ONLY, NOT a key (Lead Technician, audit SA-11): weekly-dow report_cond.py changed after row 280 (sha 4a2bceadc84f) |
| ~2026-12-06 18:23 | Overseer review / clearance | `reviews/OVERSEER3-QUEUE.md` | mentions 3 line(s): L27, L28, L29; e.g. “- 2026-12-06 18:30 MST, Lead Technician (SA-12 status lines; the rows above are unchanged): row 2026-12-04 08:” |
| ~2026-12-06 18:24 | PREREG / plan | `backtests/PREREG-HASH-STATUS.md` | mentions 5 line(s): L3, L35, L39, L42, L46; e.g. “Written 2026-12-06 18:24 MST by the Lead Technician (audit SA-13, SA-16, SA-20). Add-only: this file lists row” |
| 2026-12-06 18:24 | PREREG-LOG row | `backtests/PREREG-LOG.md#L396` | COLUMN GUIDE, REPORT ONLY, NOT a key (Lead Technician, audit SA-13): meaning of the five columns and which rows look odd to a checker (sha -) |
| ~2026-12-06 18:24 | Study file | `safety/rug-checks.md` | mentions 1 line(s): L15; e.g. “## Dated wording note, 2026-12-06 18:24 MST (Lead Technician, audit SA-14; the lines above are unchanged)” |
| ~2026-12-06 18:24 | Study file | `safety/rug-dev-graveyard.md` | mentions 1 line(s): L18; e.g. “## Dated wording note, 2026-12-06 18:24 MST (Lead Technician, audit SA-14; the lines above are unchanged)” |
| ~2026-12-06 18:24 | Strategy note | `strategies/recurring-buys-dca.md` | mentions 1 line(s): L41; e.g. “## Dated wording note, 2026-12-06 18:24 MST (Lead Technician, audit SA-14; the lines above are unchanged)” |
| ~2026-12-06 18:31 | Study file | `DATA-INDEX.md` | mentions 1 line(s): L90; e.g. “## Data gap note, 2026-12-06 18:31 MST (Lead Technician, audit SA-02(b); the lines above are unchanged)” |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` | mentions 1 line(s): L17; e.g. “## Data gap note, 2026-12-06 18:31 MST (Lead Technician, audit SA-02(b); the lines above are unchanged)” |
| ~2026-12-06 18:31 | README | `backtests/2026-12-03-time-of-day/README.md` | mentions 1 line(s): L8; e.g. “## Data gap note, 2026-12-06 18:31 MST (Lead Technician, audit SA-02(b); the lines above are unchanged)” |
| 2026-12-06 18:32 | PREREG-LOG row | `backtests/PREREG-LOG.md#L397` | RE-HASH, REPORT ONLY, NOT a key (Lead Technician, audit SA-14): dashboard/build_data.py wording for the pump-group list (sha 225ff3aa3396) |
| 2026-12-06 18:32 | PREREG-LOG row | `backtests/PREREG-LOG.md#L398` | RE-HASH, REPORT ONLY, NOT a key (Lead Technician, audit SA-02(b)): dashboard/money_data.py adds a dated data-gap bullet to the generated dashboard DATA-INDEX.md (sha 54dcf8ef152e) |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/DATA-INDEX.md` | mentions 1 line(s): L47; e.g. “- **Data gap (2026-12-06 18:31 MST, Lead Technician, SA-02(b)):** Dec 5 box-replacement outage: L1 longest gap” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 2 line(s): L281, L313; e.g. “1. **SHORT-ALLOWED.** Gist: re-run the existing strategies (S1/S2/V-series, round-2 W/F/P, four-mood) with sho” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L28; e.g. “/ 16 / M-0078-T3 / M-0078 / Shorts allowed (existing rules with shorts) / tested / single cell (Researcher lab” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L24; e.g. “- M-0078 Shorts allowed (existing rules with shorts) (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-OTHER.md` | mentions 1 line(s): L8; e.g. “### M-0078-T3 (parent M-0078 Shorts allowed (existing rules with shorts))” |
| ~2026-12-06 18:42 | Study file | `AUDIT.md` | mentions 3 line(s): L87, L93, L95; e.g. “## Correction 2026-12-06 18:42 MST (SA-08) — current counts” |
| ~2026-12-06 18:42 | Study file | `EXPORT-README.md` | mentions 3 line(s): L196, L202, L204; e.g. “## Correction 2026-12-06 18:42 MST (SA-08) — current counts” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 9 line(s): L147, L149, L583, L977, L1000, L1314 (+3 more); e.g. “#### Shorts allowed (SA)” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 7 line(s): L12, L118, L282, L286, L290, L301 (+1 more); e.g. “- `FINDINGS.md` does not yet include some results written after 1:05 PM MST on Dec 5, 2026 (weekly-dow, gross-” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L28; e.g. “/ 16 / M-0078-T3 / M-0078 / Shorts allowed (existing rules with shorts) / tested / single cell (Researcher lab” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L24; e.g. “- M-0078 Shorts allowed (existing rules with shorts) (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-OTHER.md` | mentions 1 line(s): L8; e.g. “### M-0078-T3 (parent M-0078 Shorts allowed (existing rules with shorts))” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L146; e.g. “/ M-0078 / Shorts allowed (existing rules with shorts) / tested / tested with its own harness that pays real f” |
| 2026-12-06 18:45 | PREREG-LOG row | `backtests/PREREG-LOG.md#L411` | RE-HASH CONFIRMATION, REPORT ONLY, NOT a key (Crypto Backtester, audit SA-11): references/fees.md edit of 2026-12-06 17:31 MST is wording-only (sha 611f980a7d76) |
| 2026-12-06 18:45 | PREREG-LOG row | `backtests/PREREG-LOG.md#L412` | what-if 1-2.5-5-10 HASH LIST re-hash, REPORT ONLY, NOT a key (Crypto Backtester, audit SA-04): text fix for M-0146 and M-0147 in the not-measured table (stale queued repl (sha ff329a887159) |
| 2026-12-06 18:45 | PREREG-LOG row | `backtests/PREREG-LOG.md#L413` | SA-03 / SA-05 block backfill HASH LIST, REPORT ONLY, DESCRIPTIVE POST-HOC, NOT a key (Crypto Backtester): five-venue fee rows and Rising / Sideways / Falling splits from  (sha 28943fc0ac66) |
| 2026-12-06 18:47 | PREREG-LOG row | `backtests/PREREG-LOG.md#L414` | SA-03 / SA-05 block backfill HASH LIST re-hash, REPORT ONLY, DESCRIPTIVE POST-HOC, NOT a key (Crypto Backtester): per-trade output file added for the per-trade rule (R-TR (sha 5c66f3484c8d) |
| ~2026-12-06 18:48 | Results | `backtests/2026-12-06-sa-blocks-backfill/results.md` | mentions 2 line(s): L1, L3; e.g. “# SA-03 / SA-05 block backfill: five-venue fee rows and Rising / Sideways / Falling splits (2026-12-06)” |

Trail size: 112 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×11; Appendix A (counts) ×3; Chart ×2; Code lock / hashes ×2; Dashboard row ×1; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Idea / reference note ×6; Overseer review / clearance ×4; PREREG / plan ×11; PREREG-LOG row ×10; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×2; PREREG-LOG: PREREG ×4; PREREG-LOG: amendment ×3; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×1; README ×2; Results ×5; Review packet for Overseer 3 ×3; SOURCES.md line ×1; Strategy note ×1; Study file ×25; Study folder (grouped) ×8.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
