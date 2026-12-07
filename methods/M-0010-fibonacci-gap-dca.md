# M-0010 Fibonacci-gap DCA

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This spends the same total dollars as monthly buys, but spaces the purchases by Fibonacci-style day gaps (13, 21, 34, or 55 days, or gaps that grow by 1.618) from a fixed start date. The idea is that those special spacings might catch better prices than a regular monthly calendar. All four spacings we tested failed to beat the plain monthly plan in either the earlier or the later stretch. This hasn't worked so far.

| Field | Detail |
|---|---|
| Also known as | WINTER-2 B; W2-B-FIBGAP-13; W2-B-FIBGAP-21; W2-B-FIBGAP-34; W2-B-FIBGAP-55; Fibonacci day gaps 13/21/34/55 |
| What it is | Same total dollars as monthly buys, but spaced by Fibonacci day gaps (13, 21, 34, 55) or gaps that grow by 1.618, starting from a fixed calendar date, compared with M1/M2/C3. |
| Where the idea came from | Team reading of Winter 'phi timing'; Winter's pages give no day counts. |
| Suggested by | the Owner, Dec 5, 2026, asking to try all five untested Winter readings |
| Pre-registered / locked | PREREG c854a44bad08 logged Dec 5, 2026 12:22 PM MST; CODE LOCK 67f5dcf0; guard passed (review 23af8ccf); backtest only |
| Run dates | Train 13:34-13:53 MST, holdout once 13:56-14:16 MST, final 14:20 MST; results.md written 2:22 PM MST Dec 5, 2026 (sha 3909ff208d1a...); WINTER-2 RUN COMPLETE logged 2:22 PM MST Dec 5, 2026 (PREREG c854a44bad08, CODE LOCK 67f5dcf0, DSR N = 371 on holdout) |
| PREREG file(s) | backtests/2026-12-05-winter-2/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** OK-BY-COUNT (every variant n >= 100 in both blocks)
- **In plain words:** This hasn't worked. All four variants FAIL. W2-B-FIBGAP-13: Block A 1,836 buys, mean +0.00202, t 0.12; Block B 2,038, mean +0.00011, t 0.00. FIBGAP-21: A 1,133, -0.00990, t -0.47; B 1,267, +0.00952, t 0.42. FIBGAP-34: A 710, +0.00349, t 0.15; B 771, -0.01680, t -0.60. FIBGAP-55: A 435, -0.01582, t -0.59; B 473, +0.02088, t 0.69. No variant reached t > 3 or DSR >= 0.95; Holm p 1.0000 on the holdout (m = 10). SCREEN / information-only (SURVIVORSHIP: 2026 coin list; Block A mixed); not eligible for paper. Source: backtests/2026-12-05-winter-2/results.md.
- **On disk now (backtests/2026-12-05-winter-2):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-05-winter-2/results.md; backtests/2026-12-05-winter-2/results-train.json; backtests/2026-12-05-winter-2/results-holdout.json; backtests/2026-12-05-winter-2/results.json; backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-05-winter-2/PREREG.md</summary>

**PREREG.md › 3. Variants (Holm family m = 10)**

| # | variant | idea | unit | rule (short) |
|---|---|---|---|---|
| 1 | W2-B-FIBGAP-13 | B | paired buy vs M1 of its month | buy every 13 days from 2017-01-01 00:00 UTC |
| 2 | W2-B-FIBGAP-21 | B | same | every 21 days |
| 3 | W2-B-FIBGAP-34 | B | same | every 34 days |
| 4 | W2-B-FIBGAP-55 | B | same | every 55 days |


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 5 methods, so its rows are keyed by strategy cell, not by method ID.

Venues ranked by fee (as written in that file):

| Rank among jurisdiction-usable venues | Venue | Taker fee used | Maker fee (not used) | Tier | Fee source and date | the Owner's jurisdiction |
|---|---|---:|---:|---|---|---|
| 1 | Binance.US Advanced (status per owner) | 0.020% | 0.000% | all VIP levels below $500M; other pairs | binance.us/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 2 | Kraken Pro (pass/fail venue) | 0.800% | 0.400% | Tier 1 ($0+ spot) | kraken.com/pro/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 3 | Coinbase Advanced | 0.900% | 0.500% | Intro ($0+) | coinbase.com/advanced-fees saved page of 2026-12-04 23:28 MST (not readable today) | yes (from the team fees study; no jurisdiction list found) |
| 4 | Fidelity Crypto | 1.000% | 1.000% | single rate, 1% buy and sell | team catalog entry 2026-12-04 (page returned HTTP 400 today) | yes (official list) |
| 5 | Gemini ActiveTrader | 1.200% | 0.600% | lowest tier (>= $0) | gemini.com ActiveTrader schedule, fetched 2026-12-06 16:27 MST | yes (official list) |
| not ranked: the Owner's jurisdiction not confirmed | OKX US | 0.350% | 0.200% | Regular tier | team catalog entry 2026-12-04 (page has no figures in HTML) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Bitstamp USA | 0.400% | 0.300% | base tier (schedule valid from 2026-12-01) | team catalog entry 2026-12-04 (browser check today) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Crypto.com Exchange | 0.500% | 0.250% | base tier | team ranking file 2026-12-05 (page has no figures in HTML) | app confirmed; Exchange product NOT CONFIRMED |

Values are what a starting $1,000 would be worth, 1 year / 2.5 years / 5 years / 10 years, before fees and after fees on each venue:

| Strategy / asset | Before fees | After fees (Kraken-primary: 0.80% + measured spread) | Binance.US Advanced (0.020%) (status per owner) | Kraken Pro (0.800%) | Coinbase Advanced (0.900%) | Fidelity Crypto (1.000%) | Gemini ActiveTrader (1.200%) | OKX US (0.350%) [jurisdiction not confirmed] | Bitstamp USA (0.400%) [jurisdiction not confirmed] | Crypto.com Exchange (0.500%) [jurisdiction not confirmed] |
|---|---|---|---|---|---|---|---|---|---|---|
| W2-B-FIBGAP-13, BTC | $623.86 / $571.37 / $1,062.00 / $4,862.42 | $610.54 / $558.49 / $1,045.05 / $4,813.99 | $623.54 / $571.06 / $1,061.59 / $4,861.25 | $611.00 / $558.93 / $1,045.63 / $4,815.66 | $609.39 / $557.38 / $1,043.59 / $4,809.81 | $607.79 / $555.83 / $1,041.54 / $4,803.96 | $604.57 / $552.72 / $1,037.45 / $4,792.27 | $618.23 / $565.93 / $1,054.84 / $4,841.96 | $617.43 / $565.15 / $1,053.81 / $4,839.04 | $615.82 / $563.60 / $1,051.77 / $4,833.19 |
| W2-B-FIBGAP-13, ETH | $649.62 / $559.77 / $651.32 / $5,766.15 | $636.34 / $547.22 / $638.02 / $5,711.28 | $649.29 / $559.46 / $650.99 / $5,764.80 | $636.55 / $547.42 / $638.23 / $5,712.15 | $634.92 / $545.87 / $636.60 / $5,705.40 | $633.28 / $544.33 / $634.96 / $5,698.65 | $630.02 / $541.24 / $631.69 / $5,685.15 | $643.90 / $554.36 / $645.59 / $5,742.53 | $643.09 / $553.59 / $644.77 / $5,739.15 | $641.45 / $552.05 / $643.14 / $5,732.40 |
| W2-B-FIBGAP-13, SOL | $668.26 / $490.11 / $1,168.34 / $1,168.34 | $654.79 / $478.09 / $1,150.80 / $1,150.80 | $667.92 / $489.81 / $1,167.91 / $1,167.91 | $655.04 / $478.31 / $1,151.12 / $1,151.12 | $653.39 / $476.84 / $1,148.97 / $1,148.97 | $651.73 / $475.37 / $1,146.82 / $1,146.82 | $648.43 / $472.42 / $1,142.51 / $1,142.51 | $662.47 / $484.95 / $1,160.81 / $1,160.81 | $661.65 / $484.21 / $1,159.73 / $1,159.73 | $659.99 / $482.74 / $1,157.58 / $1,157.58 |
| W2-B-FIBGAP-21, BTC | $635.89 / $575.93 / $1,069.20 / $4,912.68 | $622.48 / $563.01 / $1,052.19 / $4,863.83 | $635.57 / $575.62 / $1,068.79 / $4,911.50 | $622.94 / $563.45 / $1,052.78 / $4,865.51 | $621.32 / $561.90 / $1,050.72 / $4,859.61 | $619.70 / $560.34 / $1,048.67 / $4,853.71 | $616.46 / $557.22 / $1,044.56 / $4,841.92 | $630.23 / $570.47 / $1,062.01 / $4,892.04 | $629.42 / $569.69 / $1,060.99 / $4,889.09 | $627.80 / $568.13 / $1,058.93 / $4,883.20 |
| W2-B-FIBGAP-21, ETH | $671.94 / $574.33 / $662.67 / $5,897.27 | $658.48 / $561.67 / $649.29 / $5,841.33 | $671.61 / $574.02 / $662.34 / $5,895.89 | $658.69 / $561.87 / $649.50 / $5,842.22 | $657.04 / $560.31 / $647.85 / $5,835.34 | $655.38 / $558.75 / $646.21 / $5,828.45 | $652.07 / $555.63 / $642.91 / $5,814.69 | $666.14 / $568.88 / $656.91 / $5,873.18 | $665.32 / $568.10 / $656.08 / $5,869.74 | $663.66 / $566.54 / $654.44 / $5,862.86 |
| W2-B-FIBGAP-21, SOL | $688.14 / $498.81 / $1,182.07 / $1,182.07 | $674.52 / $486.73 / $1,164.42 / $1,164.42 | $687.81 / $498.51 / $1,181.64 / $1,181.64 | $674.77 / $486.95 / $1,164.74 / $1,164.74 | $673.10 / $485.46 / $1,162.58 / $1,162.58 | $671.42 / $483.98 / $1,160.41 / $1,160.41 | $668.08 / $481.02 / $1,156.08 / $1,156.08 | $682.29 / $493.62 / $1,174.49 / $1,174.49 | $681.46 / $492.88 / $1,173.41 / $1,173.41 | $679.78 / $491.39 / $1,171.24 / $1,171.24 |
| W2-B-FIBGAP-34, BTC | $622.17 / $572.98 / $1,068.03 / $4,898.55 | $608.87 / $560.08 / $1,051.03 / $4,849.82 | $621.85 / $572.67 / $1,067.62 / $4,897.37 | $609.33 / $560.52 / $1,051.61 / $4,851.49 | $607.72 / $558.97 / $1,049.56 / $4,845.61 | $606.12 / $557.41 / $1,047.51 / $4,839.73 | $602.90 / $554.30 / $1,043.41 / $4,827.96 | $616.55 / $567.53 / $1,060.85 / $4,877.96 | $615.75 / $566.75 / $1,059.82 / $4,875.02 | $614.15 / $565.19 / $1,057.77 / $4,869.14 |
| W2-B-FIBGAP-34, ETH | $650.64 / $566.35 / $659.88 / $6,540.10 | $637.35 / $553.74 / $646.52 / $6,478.94 | $650.31 / $566.04 / $659.56 / $6,538.60 | $637.57 / $553.94 / $646.73 / $6,479.91 | $635.93 / $552.39 / $645.09 / $6,472.38 | $634.30 / $550.84 / $643.45 / $6,464.86 | $631.03 / $547.74 / $640.16 / $6,449.81 | $644.92 / $560.92 / $654.13 / $6,513.77 | $644.10 / $560.14 / $653.31 / $6,510.00 | $642.47 / $558.59 / $651.67 / $6,502.48 |
| W2-B-FIBGAP-34, SOL | $660.11 / $487.77 / $1,168.97 / $1,168.97 | $646.72 / $475.78 / $1,151.43 / $1,151.43 | $659.78 / $487.48 / $1,168.54 / $1,168.54 | $646.96 / $476.00 / $1,151.75 / $1,151.75 | $645.32 / $474.53 / $1,149.60 / $1,149.60 | $643.67 / $473.06 / $1,147.44 / $1,147.44 | $640.39 / $470.11 / $1,143.14 / $1,143.14 | $654.36 / $482.62 / $1,161.44 / $1,161.44 | $653.54 / $481.89 / $1,160.36 / $1,160.36 | $651.89 / $480.41 / $1,158.21 / $1,158.21 |
| W2-B-FIBGAP-55, BTC | $609.33 / $573.61 / $1,076.61 / $5,053.63 | $596.14 / $560.71 / $1,059.54 / $5,003.62 | $609.01 / $573.30 / $1,076.20 / $5,052.42 | $596.59 / $561.15 / $1,060.13 / $5,005.33 | $595.00 / $559.59 / $1,058.07 / $4,999.29 | $593.40 / $558.03 / $1,056.01 / $4,993.26 | $590.22 / $554.92 / $1,051.89 / $4,981.18 | $603.76 / $568.16 / $1,069.40 / $5,032.50 | $602.96 / $567.38 / $1,068.37 / $5,029.48 | $601.37 / $565.82 / $1,066.31 / $5,023.44 |
| W2-B-FIBGAP-55, ETH | $638.75 / $568.46 / $657.25 / $7,214.93 | $625.56 / $555.84 / $643.91 / $7,148.28 | $638.42 / $568.15 / $656.92 / $7,213.29 | $625.77 / $556.04 / $644.12 / $7,149.34 | $624.14 / $554.49 / $642.48 / $7,141.14 | $622.52 / $552.94 / $640.84 / $7,132.94 | $619.28 / $549.83 / $637.55 / $7,116.54 | $633.07 / $563.03 / $651.50 / $7,186.23 | $632.26 / $562.25 / $650.68 / $7,182.13 | $630.63 / $560.70 / $649.04 / $7,173.94 |
| W2-B-FIBGAP-55, SOL | $658.27 / $493.76 / $1,210.92 / $1,210.92 | $644.89 / $481.72 / $1,193.04 / $1,193.04 | $657.95 / $493.46 / $1,210.48 / $1,210.48 | $645.14 / $481.94 / $1,193.36 / $1,193.36 | $643.49 / $480.46 / $1,191.17 / $1,191.17 | $641.85 / $478.98 / $1,188.97 / $1,188.97 | $638.57 / $476.03 / $1,184.58 / $1,184.58 | $652.53 / $488.59 / $1,203.24 / $1,203.24 | $651.71 / $487.85 / $1,202.14 / $1,202.14 | $650.06 / $486.37 / $1,199.95 / $1,199.95 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md`.

- What-if $1,000 (BTC, gap 13 days, 1y/2.5y/5y/10y): rule $610.54/$558.49/$1,045.05/$4,813.99; B&H BTC: $501.81/$634.90/$933.32/$59,554.13
- What-if $1,000 (BTC, gap 21 days, 1y/2.5y/5y/10y): rule $622.48/$563.01/$1,052.19/$4,863.83; B&H BTC: $501.81/$634.90/$933.32/$59,554.13
- What-if $1,000 (BTC, gap 34 days, 1y/2.5y/5y/10y): rule $608.87/$560.08/$1,051.03/$4,849.82; B&H BTC: $501.81/$634.90/$933.32/$59,554.13
- What-if $1,000 (BTC, gap 55 days, 1y/2.5y/5y/10y): rule $596.14/$560.71/$1,059.54/$5,003.62; B&H BTC: $501.81/$634.90/$933.32/$59,554.13
- What-if $1,000 (ETH, gap 13 days, 1y/2.5y/5y/10y): rule $636.34/$547.22/$638.02/$5,711.28; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- What-if $1,000 (ETH, gap 21 days, 1y/2.5y/5y/10y): rule $658.48/$561.67/$649.29/$5,841.33; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- What-if $1,000 (ETH, gap 34 days, 1y/2.5y/5y/10y): rule $637.35/$553.74/$646.52/$6,478.94; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- What-if $1,000 (ETH, gap 55 days, 1y/2.5y/5y/10y): rule $625.56/$555.84/$643.91/$7,148.28; B&H ETH: $461.18/$364.38/$343.72/$210,205.16

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-05-winter-2/results.md`, section "Market conditions (Rising / Sideways / Falling), DESCRIPTIVE ONLY" (descriptive only; quoted as written). Set-wide: this study folder serves several methods.


Rule: findings/market-regimes/REGIME-RULE.md View 1 (own coin, close(D-1)/close(D-91) - 1, +-15%). Train + holdout together; per-block tables are in results.json. Never changes a verdict. Trading: mean return per trade on its own size. DCA: each buy held to the block-end sale (gross / after Kraken fees). Cells under 30 trades: too few to judge. Chart: <brain-root>/findings/market-regimes/charts/winter-2_regime_split.png

| variant | Rising n | Rising gross | Rising net | Sideways n | Sideways gross | Sideways net | Falling n | Falling gross | Falling net | Unlabeled n | sums to total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W2-A-DCA-PHASE | 530 | 1.0012 | 0.9685 | 458 | 0.7895 | 0.7603 | 663 | 0.6238 | 0.5973 | 3 | True |
| W2-B-FIBGAP-13 | 1260 | 0.9886 | 0.9561 | 1047 | 0.7980 | 0.7686 | 1560 | 0.6650 | 0.6379 | 7 | True |
| W2-B-FIBGAP-21 | 759 | 0.9225 | 0.8911 | 622 | 1.0619 | 1.0283 | 1014 | 0.6129 | 0.5865 | 5 | True |
| W2-B-FIBGAP-34 | 490 | 1.0777 | 1.0438 | 396 | 0.9271 | 0.8957 | 593 | 0.7454 | 0.7169 | 2 | True |
| W2-B-FIBGAP-55 | 286 | 1.4776 | 1.4372 | 262 | 0.2441 | 0.2238 | 359 | 1.1700 | 1.1346 | 1 | True |
| W2-C-FW-STRONG | 134 | 0.0051 | -0.0116 | 81 | 0.0111 | -0.0055 | 127 | -0.0049 | -0.0214 | 0 | True |
| W2-C-FW-PHI | 0 | - | - | 0 | - | - | 1 | too few to judge | too few to judge | 0 | True |
| W2-D-RANK-TOP3 | 213 | 0.0157 | -0.0009 | 133 | 0.0164 | -0.0002 | 247 | -0.0076 | -0.0240 | 0 | True |
| W2-D-RANK-TOP5 | 244 | -0.0072 | -0.0236 | 168 | 0.0083 | -0.0083 | 321 | -0.0091 | -0.0255 | 0 | True |
| W2-E-COMP-4h | 16 | too few to judge | too few to judge | 6 | too few to judge | too few to judge | 11 | too few to judge | too few to judge | 1 | True |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-winter-2/prereg/AMENDMENT-1-2026-12-05-REGIME-SPLIT.md` |  |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-winter-2-review.md` | mentions 1 line(s): L58; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md, sha e85ea799...359d3, unchanged f” |
| 2026-12-05 | Overseer review / clearance | `references/2026-12-05-d-winter-fractal-economics-review.md` | mentions 1 line(s): L90; e.g. “2. B (Fibonacci-gap DCA vs M1): fits DCA, about 175 buys at a 21-day gap, simplest to run.” |
| 2026-12-05 10:58 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L117` | 2026-12-05 10:58 MST — Pacing hold removed (the Owner) |
| 2026-12-05 12:14 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L122` | 2026-12-05 12:14 MST — WINTER-2 approved (the Owner) [logged 13:14] |
| ~2026-12-05 12:19 | Code lock / hashes | `backtests/2026-12-05-winter-2/prereg/WINTER-CYCLE-COPY-SHAS.txt` |  |
| ~2026-12-05 12:22 | PREREG / plan | `backtests/2026-12-05-winter-2/PREREG.md` | listed in the catalog (prereg_path); mentions 6 line(s): L7, L39, L40, L41, L42, L56; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (sha256 e85ea79990313fedf7bb26e298” |
| 2026-12-05 12:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L258` | winter-2 PREREG (WINTER-2: 10 variants from the Owner's five Winter ideas A-E, Holm m = 10, DSR N_CUM 340 raise-only, power threshold 240 trading / 100+100 DCA pairs, SPLIT 202 (sha c854a44bad08) |
| ~2026-12-05 12:55 | Study folder (grouped) | `backtests/2026-12-05-winter-2/code/` | 17 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:57 | Study file | `backtests/2026-12-05-winter-2/prereg/lock_w2.sh` |  |
| 2026-12-05 12:57 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L260` | winter-2 AMENDMENT 1 (descriptive only: per-trade output file every run + market-conditions split Rising / Sideways / Falling per findings/market-regimes/REGIME-RULE.md,  (sha 1bfccdebf069) |
| ~2026-12-05 13:09 | Study folder (grouped) | `backtests/2026-12-05-winter-2/selftest/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:11 | Appendix A (counts) | `backtests/2026-12-05-winter-2/APPENDIX-A-counts.json` |  |
| ~2026-12-05 13:11 | Code lock / hashes | `backtests/2026-12-05-winter-2/prereg/CODE-HASHES.sha256` |  |
| 2026-12-05 13:11 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L265` | winter-2 CODE LOCK (18 files chmod 444: 6 byte-identical winter-cycle copies + 11 new code files incl. w2_regime.py (Amendment 1) + selftest-results.json) after synthetic (sha 67f5dcf0185d) |
| 2026-12-05 13:11 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L266` | winter-2 APPENDIX A: Block A counts only (no return, P&L, stop outcome or g), power flags (trading 240; DCA 100 Block A pairs + 100 Block B calendar pairs) (sha 393d9f13146a) |
| ~2026-12-05 13:12 | README | `backtests/2026-12-05-winter-2/README.md` | mentions 1 line(s): L2; e.g. “the Owner's five Winter follow-up ideas (A cycle-phase DCA, B Fibonacci-gap DCA, C FractalWave-length windows, D cro” |
| ~2026-12-05 13:12 | Review packet for Overseer 3 | `backtests/2026-12-05-winter-2/REVIEW-PACKET-for-O3.md` | mentions 5 line(s): L20, L27, L28, L29, L30; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (e85ea799...), sec 4 short list A-” |
| 2026-12-05 13:32 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L272` | winter-2 clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY; PREREG prefix c854a44bad08; review sha prefix 23af8ccfdb220ec1; CODE LOCK 67f5dc (sha 23af8ccfdb22) |
| 2026-12-05 13:33 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L273` | winter-2 clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, conditions C1–C7 of the review accepted as binding (R:R-NON-COMPLIANT SCREEN labels; DCA-PHASE/F (sha 23af8ccfdb22) |
| ~2026-12-05 13:53 | Results | `backtests/2026-12-05-winter-2/results-train.json` | listed in the catalog (results_path) |
| ~2026-12-05 13:53 | Study folder (grouped) | `backtests/2026-12-05-winter-2/results/` | 60 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:56 | Holdout lock | `backtests/2026-12-05-winter-2/results-holdout.LOCK` |  |
| ~2026-12-05 14:16 | Results | `backtests/2026-12-05-winter-2/results-holdout.json` | listed in the catalog (results_path) |
| ~2026-12-05 14:20 | Study folder (grouped) | `backtests/2026-12-05-winter-2/logs/` | 16 files (code, logs, data, results csv, charts) |
| ~2026-12-05 14:20 | Results | `backtests/2026-12-05-winter-2/results.json` | listed in the catalog (results_path) |
| ~2026-12-05 14:22 | Amendment / addendum | `backtests/2026-12-05-winter-2/report/addendum.md` | mentions 33 line(s): L13, L14, L15, L16, L23, L24 (+27 more); e.g. “/ train / W2-B-FIBGAP-13 / 1836 / 0.5180 / 2.1355 / -0.9108 / 0.300 (monthly) / 0.12 (84) / DCA TIMING STUDY /” |
| ~2026-12-05 14:22 | Amendment / addendum | `backtests/2026-12-05-winter-2/report/build_addendum.py` |  |
| ~2026-12-05 14:22 | Results | `backtests/2026-12-05-winter-2/results.md` | listed in the catalog (results_path); mentions 57 line(s): L8, L9, L10, L11, L24, L25 (+51 more); e.g. “/ W2-B-FIBGAP-13 / OK-BY-COUNT / 1836 / 0.00202 / 0.12 / 2038 / 0.00011 / 0.00 / FAIL /” |
| 2026-12-05 14:22 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L300` | winter-2 RUN COMPLETE (train 13:34-13:53 MST, holdout once 13:56-14:16 MST, final 14:20 MST; guard passed with --review 23af8ccf; DSR N = 359 train, 371 holdout and final (sha 3909ff208d1a) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 25 line(s): L22, L39, L40, L41, L42, L50 (+19 more); e.g. “**DCA variants (M-0009 cycle-phase DCA, M-0010 Fibonacci-gap DCA):** $1,000 per coin split evenly over the var” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L332; e.g. “- **WINTER-2 set (Dec 5, 2026)** — D. Winter ideas via the Dec 5 review (references/2026-12-05-d-winter-fra” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 14 line(s): L39, L258, L465, L466, L467, L468 (+8 more); e.g. “/ M-0010 / Fibonacci-gap DCA / tested; OK-BY-COUNT (every variant n >= 100 in both blocks) / This hasn't worke” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L80; e.g. “- **M-0010 Fibonacci-gap DCA**: What-if $1,000 (BTC, gap 13 days, 1y/2.5y/5y/10y): rule $610.54/$558.49/$1,045” |

Trail size: 35 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Appendix A (counts) ×1; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×2; Holdout lock ×1; Idea / reference note ×1; Overseer review / clearance ×2; PREREG / plan ×1; PREREG-LOG: Appendix A ×1; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×1; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×1; README ×1; Results ×5; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Study file ×3; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
