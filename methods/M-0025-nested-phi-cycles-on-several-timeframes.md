# M-0025 Nested phi cycles on several timeframes

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This waits for 4-hour, daily, and weekly phi-style cycles to agree before taking a trade. The idea is that a move seen on several timeframes at once might be more reliable. In our test it lost money after fees (about −7% on 67 trades earlier and about −16% on 58 trades later), and the trade count is too small to judge either way. A review note said one related version was nearer break-even before costs. This hasn't worked so far once fees are counted, and the sample is small.

| Field | Detail |
|---|---|
| Also known as | PHI-NEST; PHI-NEST-4h |
| What it is | 4-hour, daily, and weekly cycles agreeing at once. |
| Where the idea came from | Team nested-cycle design. |
| Suggested by | the Owner approved the four phi designs, Dec 4, 2026 |
| Pre-registered / locked | Same phi-designs lock as M-0022 |
| Run dates | Dec 5, 2026 (same run as the phi-designs set) |
| PREREG file(s) | backtests/2026-12-04-phi-designs/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** underpowered (n=67/58)
- **In plain words:** This hasn't worked so far, and the trade count is too small to judge either way. INSUFFICIENT SAMPLE and FAIL. Train 67 trades, −7.37%; holdout 58 trades, −15.98%. The review notes some phi variants were nearer break-even before costs (for example PHI-NEST gross about +7% in train in the Winter comparison note).
- **On disk now (backtests/2026-12-04-phi-designs):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-phi-designs/results.md; backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested); [M-0019](M-0019-winter-phi-on-4-hour-bars.md) Winter phi on 4-hour bars (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0025-T1:** changes more than timing — not a pure timing variant: MACD(12,26,9) cross entry, no phi
- **M-0025-T2:** changes more than timing — not a pure timing variant: EMA/RSI/MACD/ADX score, no phi

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-04-phi-designs/results.md</summary>

**results.md › Per-variant results (pass/fail = Kraken-primary cost row)**

| variant | label | block | trades | win rate | total return pf | max DD pf | Sharpe (daily, ann. 365) | cluster t (clusters) | trade t | mean net/trade pf | mean 2x | Holm p | ctrl p (placebo / random / shuffle) | DSR n=7 | DSR floor (209) | DSR 314 | DSR N*=330 | gates passed (coded) | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PHI-NEST-4h | SCREEN | A | 67 | 0.447761 | -0.0736794 | -0.0982438 | -0.407 | -1.06178 (43) | -1.52692 | -0.00111278 | -0.00316778 | 0.839161 | 0.11988 / 0.103896 / 0.164835 | 7.6797e-05 | 3.82209e-11 | 6.83593e-12 | 5.54147e-12 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-NEST-4h | SCREEN | B (info-only) | 58 | 0.258621 | -0.159849 | -0.161148 | -1.74928 | -4.37567 (39) | -4.26428 | -0.00297712 | -0.00476439 | 1 | 0.848152 / 0.896104 / 0.849151 | 9.78423e-10 | 5.86805e-19 | 5.43734e-20 | 4.0732e-20 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-NEST-4h | verdict | - | INSUFFICIENT SAMPLE and FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |

**results.md › Net R:R (counts and ratios only; not a gate)**

| variant | block | scored trades | median stop distance % | median pass/fail cost in R | mean R multiple net of cost |
|---|---|---|---|---|---|
| PHI-NEST-4h | A | 67 | 4.40654 | 0.370969 | -0.222555 |
| PHI-NEST-4h | B (info-only) | 58 | 5.29577 | 0.314409 | -0.595424 |

**results.md › CX / phi twin overlap (counts only, from saved trade files)**

| variant | block | n PHI trades | n CX trades | shared entries | shared round trips |
|---|---|---|---|---|---|
| PHI-NEST-4h | A | not measured | not measured | not measured | not measured |
| PHI-NEST-4h | B (info-only) | not measured | not measured | not measured | not measured |

**results.md › Cost rows (Kraken primary pf and 2x; BUS sensitivity only)**

| variant | block | row | trades | mean net/trade | total return | max DD |
|---|---|---|---|---|---|---|
| PHI-NEST-4h | A | Kraken primary (pass/fail) | 67 | -0.00111278 | -0.0736794 | -0.0982438 |
| PHI-NEST-4h | A | Kraken 2x hurdle | 67 | -0.00316778 | -0.193377 | -0.196735 |
| PHI-NEST-4h | A | maker sensitivity | 67 | -0.000113159 | -0.00938514 | -0.0681474 |
| PHI-NEST-4h | A | gross (no fee) sensitivity | 67 | 0.00106401 | 0.0720064 | -0.0453304 |
| PHI-NEST-4h | A | Binance.US sensitivity only | 67 | 0.000958198 | 0.0644522 | -0.046815 |
| PHI-NEST-4h | A | Binance.US 2x sensitivity only | 67 | 0.000852385 | 0.0569495 | -0.0482977 |
| PHI-NEST-4h | A | ref 0.70% sensitivity | 67 | 6.75625e-05 | 0.00268506 | -0.0656321 |
| PHI-NEST-4h | A | ref 1.40% sensitivity | 67 | -0.000807104 | -0.0544677 | -0.0873913 |
| PHI-NEST-4h | B (info-only) | Kraken primary (pass/fail) | 58 | -0.00297712 | -0.159849 | -0.161148 |
| PHI-NEST-4h | B (info-only) | Kraken 2x hurdle | 58 | -0.00476439 | -0.243066 | -0.243066 |
| PHI-NEST-4h | B (info-only) | maker sensitivity | 58 | -0.00211287 | -0.116469 | -0.119177 |
| PHI-NEST-4h | B (info-only) | gross (no fee) sensitivity | 58 | -0.00118985 | -0.0677255 | -0.0755566 |
| PHI-NEST-4h | B (info-only) | Binance.US sensitivity only | 58 | -0.00129184 | -0.0732362 | -0.0793329 |
| PHI-NEST-4h | B (info-only) | Binance.US 2x sensitivity only | 58 | -0.00139383 | -0.0787152 | -0.0830944 |
| PHI-NEST-4h | B (info-only) | ref 0.70% sensitivity | 58 | -0.00194606 | -0.107849 | -0.110829 |
| PHI-NEST-4h | B (info-only) | ref 1.40% sensitivity | 58 | -0.00270228 | -0.146286 | -0.148003 |

**results.md › Descriptive windows (from locked final_phi.py; fresh $1,000 book; no p-value, no gate)**

| variant | window | pf net $ (n) | 2x net $ | maker net $ | gross net $ | Binance.US net $ (sensitivity) | Binance.US 2x net $ | max DD pf |
|---|---|---|---|---|---|---|---|---|
| PHI-NEST-4h | full_10y | -221.751 (125) | -389.44 | -124.761 | -0.595749 | -13.5042 | -26.2485 | -0.243132 |
| PHI-NEST-4h | 2022_2027 | -220.997 (92) | -351.637 | -148.689 | -56.8842 | -66.2371 | -75.4992 | -0.22965 |
| PHI-NEST-4h | 2026_only | -68.8809 (19) | -104.173 | -51.3333 | -32.3051 | -34.3799 | -36.4505 | -0.081136 |

**results.md › Verdict summary**

| variant | label | verdict | twin note |
|---|---|---|---|
| PHI-NEST-4h | SCREEN | INSUFFICIENT SAMPLE and FAIL | same entries as the other family, differs only in exit; not independent confirmation |


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 4 methods, so its rows are keyed by strategy cell, not by method ID.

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
| CX-PHI-NEST-4h, M-0025 | $973.64 / $934.41 / $924.63 / $992.65 | $942.99 / $863.98 / $788.85 / $797.20 | $972.90 / $932.71 / $921.35 / $987.92 | $944.14 / $866.54 / $793.25 / $803.17 | $940.45 / $858.06 / $776.82 / $779.48 | $936.76 / $849.57 / $760.40 / $755.79 | $929.39 / $832.61 / $727.55 / $708.42 | $960.73 / $904.72 / $867.15 / $909.75 | $958.89 / $900.48 / $858.94 / $897.91 | $955.20 / $891.99 / $842.52 / $874.22 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| CX-PHI-NEST-4h | rule | $942.99 | $863.98 | $788.85 | $797.20 |
| CX-PHI-NEST-4h | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| CX-PHI-NEST-4h | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-04-phi-designs/results-regimes.md`, section "Market conditions split, descriptive only, not gated; no verdict change" (descriptive only; quoted as written). Set-wide: this study folder serves several methods.


Set: `2026-12-04-phi-designs`. Written 2026-12-05 12:58 PM MST. Report-layer only: this file reads saved per-trade outputs. No strategy was re-run and the holdout was not re-run. Verdicts in `results.md` are unchanged.

Rule: `findings/market-regimes/REGIME-RULE.md` (View 1: trailing 90-day mood of the coin itself). Rule file sha256 `eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225`.

- Price source: `raw/history10y/1d/<COIN>.parquet` (Coinbase daily closes; placeholder bars dropped).
- For coin C on UTC day D: R = close(D-1) / close(D-91) - 1 (closes up to the day before D).
- Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%.
- A trade gets the label of its own coin on its entry day (UTC date of the entry timestamp).
- Gross = return on the trade's own position size, before costs. Net = after the Kraken primary cost the backtest itself charged.
- Per-trade mean = average of those position-size returns. Regime total = those trades compounded on account equity (trade P&L / equity at entry), as if only those trades happened. Overlaps are ignored, so totals are a rough guide; means are the cleaner comparison.
- Win rate gross = share of trades with gross return > 0. Win rate net = share with net return > 0 (after Kraken costs).
- Cells with fewer than 30 trades are marked "too few to judge". Numbers in those cells are still the measured values, not estimates.
- Percentages in the tables are shown to 4 decimal places; full-precision values are in the stats CSV. Counts are exact integers.

Measured trades in the per-trade CSV: 4659.

## Main table (top-line variants)

### Train (Block A)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| PHI-TIME-4h | Rising | 386 | 156/386 (0.404145) | 139/386 (0.360104) | -0.2518% | -1.8883% | -9.4204% | -46.7519% |  |
| PHI-TIME-4h | Sideways | 306 | 145/306 (0.473856) | 125/306 (0.408497) | 0.7475% | -0.9035% | 15.5791% | -37.8417% |  |
| PHI-TIME-4h | Falling | 479 | 193/479 (0.402923) | 165/479 (0.344468) | -0.0311% | -1.6751% | -9.3648% | -60.3028% |  |
| PHI-TIME-1d | Rising | 76 | 30/76 (0.394737) | 28/76 (0.368421) | -1.6852% | -3.3106% | -2.3630% | -5.6803% |  |
| PHI-TIME-1d | Sideways | 41 | 14/41 (0.341463) | 14/41 (0.341463) | -1.9377% | -3.5574% | -2.0720% | -4.7290% |  |
| PHI-TIME-1d | Falling | 90 | 31/90 (0.344444) | 29/90 (0.322222) | -2.4797% | -4.1068% | -6.3185% | -10.8125% |  |
| PHI-SWING-4h-ST | Rising | 14 | 5/14 (0.357143) | 4/14 (0.285714) | -1.4288% | -3.0594% | -1.3707% | -3.9186% | too few to judge |
| PHI-SWING-4h-ST | Sideways | 8 | 1/8 (0.125000) | 1/8 (0.125000) | -2.2210% | -3.8583% | -2.2515% | -4.6375% | too few to judge |
| PHI-SWING-4h-ST | Falling | 14 | 4/14 (0.285714) | 4/14 (0.285714) | -0.8487% | -2.4881% | -2.0034% | -4.6972% | too few to judge |
| PHI-SWING-4h-S | Rising | 92 | 40/92 (0.434783) | 36/92 (0.391304) | -0.7872% | -2.4231% | -0.8586% | -15.7261% |  |
| PHI-SWING-4h-S | Sideways | 72 | 24/72 (0.333333) | 20/72 (0.277778) | -1.0843% | -2.7169% | -7.9465% | -23.6219% |  |
| PHI-SWING-4h-S | Falling | 73 | 33/73 (0.452055) | 33/73 (0.452055) | 0.7879% | -0.8554% | 5.8276% | -8.2142% |  |
| PHI-SWING-4h-T | Rising | 158 | 59/158 (0.373418) | 55/158 (0.348101) | -1.1484% | -2.7758% | -8.0804% | -28.1643% |  |
| PHI-SWING-4h-T | Sideways | 131 | 49/131 (0.374046) | 46/131 (0.351145) | -0.4018% | -2.0419% | -3.3775% | -26.9203% |  |
| PHI-SWING-4h-T | Falling | 198 | 87/198 (0.439394) | 83/198 (0.419192) | 0.1362% | -1.5079% | 8.7768% | -23.9855% |  |
| PHI-CONF-4h | Rising | 30 | 13/30 (0.433333) | 12/30 (0.400000) | 0.3876% | -1.2684% | 1.2699% | -3.0807% |  |
| PHI-CONF-4h | Sideways | 15 | 4/15 (0.266667) | 4/15 (0.266667) | -1.3730% | -3.0108% | -1.7403% | -4.2844% | too few to judge |
| PHI-CONF-4h | Falling | 21 | 10/21 (0.476190) | 8/21 (0.380952) | 0.9337% | -0.7148% | 0.6128% | -3.2792% | too few to judge |
| PHI-NEST-4h | Rising | 27 | 17/27 (0.629630) | 16/27 (0.592593) | 4.2822% | 2.6054% | 6.0548% | 1.5928% | too few to judge |
| PHI-NEST-4h | Sideways | 20 | 9/20 (0.450000) | 9/20 (0.450000) | 1.2392% | -0.4134% | 1.5860% | -3.2071% | too few to judge |
| PHI-NEST-4h | Falling | 20 | 8/20 (0.400000) | 5/20 (0.250000) | -0.6676% | -2.3086% | -1.2412% | -5.7274% | too few to judge |


_(first 45 of 97 lines; the rest is in the source file.)_

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Study file | `backtests/2026-12-04-phi-designs/report/regime-stats-2026-12-04-phi-designs.csv` |  |
| 2026-12-04 | Study file | `backtests/2026-12-04-phi-designs/report/trades-2026-12-04-phi-designs.csv` |  |
| 2026-12-04 21:30 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L62` | 2026-12-04 21:30 MST — the Owner approves four extra D. Winter phi designs (backtest only) |
| 2026-12-04 22:24 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L81` | 2026-12-04 22:24 MST — D. Winter's own rules added as extra phi tests (relayed by Brain Architect, the Owner 22:20) |
| 2026-12-04 22:42 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L219` | phi-designs PREREG lock (PHI-TIME-4h, PHI-TIME-1d, PHI-SWING-4h-ST, PHI-SWING-4h-S, PHI-SWING-4h-T, PHI-CONF-4h, PHI-NEST-4h on 27 coins point-in-time, 10y Coinbase snaps (sha 6ac2bd786b99) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/data-snapshot/` | 66 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Chart | `findings/golden-ratio-phi/charts/` | 2 chart files in this folder; none is named for PHI-NEST (charts are per study) |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/phi-fractaleconomics.md` | mentions 2 line(s): L54, L59; e.g. “## What this means for PHI-TIME, PHI-SWING, PHI-CONFLUENCE and PHI-NEST” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | listed in the catalog (prereg_path); mentions 8 line(s): L1, L7, L19, L20, L30, L55 (+2 more); e.g. “# PREREG phi-designs: four D. Winter golden-ratio designs (PHI-TIME, PHI-SWING, PHI-CONF, PHI-NEST), ten-year” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-winter-cycle/PREREG.md` | mentions 4 line(s): L18, L23, L64, L103; e.g. “/ CX cycle-length-exit variants / same dated §3 update (line 218); "Cycle-exit (CX) twins of the phi designs" ” |
| ~2026-12-04 23:16 | Review packet for Overseer 3 | `backtests/2026-12-04-winter-cycle/REVIEW-PACKET-for-O3.md` | mentions 1 line(s): L49; e.g. “/ CX-PHI-NEST-4h / 92 / 92 / 64 / UNDERPOWERED-BY-COUNT / 38.4 /” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-04-phi-designs/AMENDMENT-1-2026-12-05-O3-REPORTING.md` | mentions 1 line(s): L34; e.g. “If Block A or Block B has under 100 scored trades, the variant is reported `INSUFFICIENT SAMPLE` and FAIL. Thi” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-04-winter-cycle/AMENDMENT-1-2026-12-05-O3-REPORTING.md` | mentions 2 line(s): L36, L58; e.g. “This applies mechanically to the nine Appendix A UNDERPOWERED-BY-COUNT variants (WC-1d-200-PHI-HALF, WC-1d-200” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-gross-six-review.md` | mentions 4 line(s): L48, L59, L71, L73; e.g. “- PHI-NEST: stop 2.0 ATR, target 3.0 ATR, gross R:R exactly 1.5 (phi-designs review). Net of 1.60% the real R:” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-phi-designs-review.md` | mentions 3 line(s): L36, L38, L65; e.g. “- PHI-NEST: for 1d and 1w the latest bar with close <= the 4h close (searchsorted side="right" minus 1); self-” |
| 2026-12-05 | Overseer review / clearance | `references/2026-12-05-d-winter-fractal-economics-review.md` | mentions 3 line(s): L31, L42, L50; e.g. “/ 3 / Golden ratio between harmonics: ratios "not powers of 2 … like golden mean ratio" / MOU 2c, ESSAY / **Te” |
| ~2026-12-05 00:05 | Code lock / hashes | `backtests/2026-12-04-phi-designs/CODE-HASHES.sha256` |  |
| ~2026-12-05 00:05 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/selftest/` | 11 files (code, logs, data, results csv, charts) |
| 2026-12-05 00:05 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L225` | phi-designs CODE LOCK (code/phi_common.py, phi_signals.py, phi_pipeline.py, final_phi.py, run_phi.py, count_phi.py, self_test_phi.py, make_snapshot_phi.py, and selftest/s (sha f770bc55bc37) |
| ~2026-12-05 00:06 | Appendix A (counts) | `backtests/2026-12-04-phi-designs/APPENDIX-A-counts.tsv` | mentions 1 line(s): L8; e.g. “PHI-NEST-4h 92 92 51 38.4 21.3 UNDERPOWERED-BY-COUNT” |
| ~2026-12-05 00:10 | Appendix A (counts) | `backtests/2026-12-04-phi-designs/APPENDIX-A-counts-script.json` |  |
| ~2026-12-05 00:10 | Appendix A (counts) | `backtests/2026-12-04-phi-designs/APPENDIX-A-counts.json` |  |
| ~2026-12-05 00:10 | Review packet for Overseer 3 | `backtests/2026-12-04-phi-designs/REVIEW-PACKET-for-O3.md` | mentions 2 line(s): L44, L46; e.g. “/ PHI-NEST-4h / SCREEN / 92 / 92 / 51 / UNDERPOWERED-BY-COUNT / 38.4 /” |
| 2026-12-05 00:10 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L228` | phi-designs APPENDIX A: Block A counts only (no return/P&L/stop outcome), power flags at 240; 4 UNDERPOWERED-BY-COUNT (PHI-TIME-1d, PHI-SWING-4h-ST, PHI-CONF-4h, PHI-NEST (sha acac984973f8) |
| 2026-12-05 11:06 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L240` | phi-designs clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, all label/report conditions of the review accepted as binding (DSR at cumulative 314, twin ru (sha 72b09940b69b) |
| ~2026-12-05 11:07 | Study file | `backtests/2026-12-04-phi-designs/report/dsr_at_nstar.py` |  |
| 2026-12-05 11:08 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L242` | phi-designs O3 REPORTING AMENDMENT (report-only; no change to signals, entries, exits, costs, or Holm m=7; no new CODE LOCK) (sha 838c309a4676) |
| 2026-12-05 11:08 | PREREG-LOG row | `backtests/PREREG-LOG.md#L243` | phi-designs report-only DSR-at-N* script (reads saved equity CSVs + set var_sr; calls locked stats.dsr) (sha 61c7106ef7fe) |
| 2026-12-05 11:08 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L244` | phi-designs APPENDIX A paperwork (condition 6a): lock APPENDIX-A-counts-script.json and APPENDIX-A-counts.tsv (sha d244e214f164) |
| ~2026-12-05 11:41 | Holdout lock | `backtests/2026-12-04-phi-designs/results-holdout.LOCK` |  |
| ~2026-12-05 11:41 | Results | `backtests/2026-12-04-phi-designs/results-train.json` |  |
| ~2026-12-05 11:41 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/results/` | 42 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:03 | Results | `backtests/2026-12-04-phi-designs/results-holdout.json` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/LEDGER-ROWS.md` | mentions 1 line(s): L7; e.g. “/ 2026-12-04 phi-designs / PHI-NEST-4h / SCREEN / A n=67 mean=-0.00111278 t=-1.06178 / B n=58 mean=-0.00297712” |
| ~2026-12-05 12:04 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/logs/` | 11 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/LEDGER-ROWS-from-locked-final.md` | mentions 1 line(s): L7; e.g. “/ 2026-12-04 phi-designs / PHI-NEST-4h / SCREEN / A n=67 mean=-0.00111278 t=-1.06178 / B n=58 mean=-0.00297712” |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-holdout.json` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-holdout.stderr` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-holdout.stdout` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-train.json` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-train.stderr` |  |
| ~2026-12-05 12:04 | Study file | `backtests/2026-12-04-phi-designs/report/dsr-at-nstar-train.stdout` |  |
| ~2026-12-05 12:04 | Results | `backtests/2026-12-04-phi-designs/report/results-from-locked-final.md` | mentions 6 line(s): L26, L27, L28, L51, L52, L53; e.g. “/ PHI-NEST-4h / SCREEN / A / 67 / 0.447761 / -0.0736794 / -0.0982438 / -0.407 / -0.00111278 / -1.06178 (43) / ” |
| ~2026-12-05 12:04 | Results | `backtests/2026-12-04-phi-designs/results.json` |  |
| ~2026-12-05 12:06 | Study file | `backtests/2026-12-04-phi-designs/report/write_results_md.py` |  |
| ~2026-12-05 12:06 | Results | `backtests/2026-12-04-phi-designs/results.md` | listed in the catalog (results_path); mentions 28 line(s): L15, L45, L46, L47, L66, L67 (+22 more); e.g. “PBO (set, CSCV S=16): Block A 0.105206, Block B 0.16589. Near-empty series flagged in PBO and G7: PHI-SWING-4h” |
| 2026-12-05 12:06 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L257` | phi-designs RUN COMPLETE (train 11:09-11:41 MST, holdout once 11:41-12:03 MST, final 12:04 MST; BACKTEST ONLY): 0 of 7 variants passed; 0 CANDIDATE; 3 INSUFFICIENT SAMPLE (sha 952de478b671) |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/era_table.md` | mentions 1 line(s): L13; e.g. “/ PHI-NEST-4h / — / — / — / — / — / +0.12 / -1.53 / -1.37 / -3.01 /” |
| ~2026-12-05 12:51 | Study file | `findings/market-regimes/tables/regime_tables.md` | mentions 3 line(s): L11, L57, L126; e.g. “/ PHI-NEST-4h / Golden-ratio (phi) designs / 56 / +1.34% / -0.32% / +1.24% / 41% / +2.1% → -6.5% / 412% / /” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | spec file; mentions 4 line(s): L118, L155, L201, L270; e.g. “/ PHI-NEST-4h / — / — / — / — / — / +0.12 / -1.53 / -1.37 / -3.01 /” |
| ~2026-12-05 12:58 | Results | `backtests/2026-12-04-phi-designs/results-regimes.md` | mentions 6 line(s): L43, L44, L45, L69, L70, L71; e.g. “/ PHI-NEST-4h / Rising / 27 / 17/27 (0.629630) / 16/27 (0.592593) / 4.2822% / 2.6054% / 6.0548% / 1.5928% / to” |
| 2026-12-05 12:59 | PREREG-LOG row | `backtests/PREREG-LOG.md#L262` | phi-designs REPORT-ONLY: market-conditions split (View 1 Rising/Sideways/Falling per REGIME-RULE.md; descriptive only, not gated; no verdict change). Reads saved trades o (sha 229e4980bf19) |
| ~2026-12-05 13:06 | Results | `backtests/2026-12-04-winter-cycle/report/results-final_wc-first.md` | mentions 1 line(s): L24; e.g. “/ CX-PHI-NEST-4h / SCREEN / 71 / -0.000646 / -0.726 / 1.0000 / 55 / -0.003226 / -4.786 / FAIL / insufficient s” |
| ~2026-12-05 13:07 | Results | `backtests/2026-12-04-winter-cycle/results.md` | mentions 17 line(s): L22, L67, L68, L69, L101, L102 (+11 more); e.g. “Nine Appendix A UNDERPOWERED-BY-COUNT series flagged next to PBO and G7: WC-1d-200-PHI-HALF, WC-1d-200-PHI-FUL” |
| ~2026-12-05 13:22 | PREREG / plan | `backtests/2026-12-05-gross-six/PREREG.md` | mentions 6 line(s): L30, L33, L62, L69, L119, L142; e.g. “lookback-2026/ten-year/data, e.g. BTC 1h source sha 02973b8b...). Used for S1, S2, V3, PHI-NEST, WC-PHI-FULL, ” |
| 2026-12-05 13:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L267` | gross-six PREREG (GROSS-SIX vs CONTROLS, descriptive comparison: S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM BASKET + six SP2 fewer-trade twins vs C3, M1, M2, be (sha 08e2ba0e8d80) |
| ~2026-12-05 13:37 | Review packet for Overseer 3 | `backtests/2026-12-05-gross-six/REVIEW-PACKET-for-O3.md` | mentions 3 line(s): L28, L34, L84; e.g. “/ PHI-NEST / 2026-12-04-phi-designs PHI-NEST-4h (PREREG 6ac2bd78...) / phi_signals copy + round-2 engine.run_b” |
| ~2026-12-05 13:54 | Results | `backtests/2026-12-05-gross-six/results.md` | mentions 100 line(s): L69, L70, L71, L72, L73, L74 (+94 more); e.g. “/ PHI-NEST / KRK_TAKER / 67 / +44.8% / -7.37% / -9.58% / -0.41 / -1.53 / +0.094% / -0.111% / 0.9341 / INSUFFIC” |
| ~2026-12-05 13:56 | Amendment / addendum | `backtests/2026-12-05-gross-six/report/ADDENDUM-C-LABELS.md` | mentions 42 line(s): L7, L21, L55, L56, L57, L58 (+36 more); e.g. “**C4 header:** S1, S2, V3: CONTAMINATED (picked after 2025-26 was seen). WC-PHI-FULL, PHI-NEST, FM-CALM: Block” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 2 line(s): L208, L210; e.g. “### M-0025 Nested phi cycles on several timeframes” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L212; e.g. “### M-0025 Nested phi cycles on several timeframes” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-WINTER.md` | mentions 1 line(s): L44; e.g. “### M-0025 Nested phi cycles on several timeframes” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 2 line(s): L44, L73; e.g. “/ PHI-NEST-4h (M-0025) / $942.99 / $501.81 / $863.98 / $634.90 / $788.85 / $933.32 / $797.20 / $59,554.13 / 19” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md` | mentions 2 line(s): L48, L52; e.g. “/ CX-PHI-NEST-4h (M-0025) / $942.99 / $501.81 / $863.98 / $634.90 / $788.85 / $933.32 / $797.20 / $59,554.13 /” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L18; e.g. “/ 8 / M-0025-T1 / M-0025 / Nested phi cycles on several timeframes / tested / T1 slot, single cell; T2: none /” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “- M-0025 Nested phi cycles on several timeframes (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-WINTER.md` | mentions 1 line(s): L18; e.g. “### M-0025-T1 (parent M-0025 Nested phi cycles on several timeframes)” |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/2026-12-04-phi-designs/code/` | 8 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 2 line(s): L122, L276; e.g. “- **How we test it:** Backtest on ten-year price data, with fake-ratio placebo runs. Round 2 tested one versio” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L20; e.g. “/ 8 / M-0025-T1 / M-0025 / Nested phi cycles on several timeframes / tested / T1 slot, single cell; T2: none /” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L16; e.g. “- M-0025 Nested phi cycles on several timeframes (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-WINTER.md` | mentions 1 line(s): L21; e.g. “### M-0025-T1 (parent M-0025 Nested phi cycles on several timeframes)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L352, L561, L691, L710, L1267; e.g. “- **Synopsis:** D. Winter's phi, or golden-ratio, idea can be tested in more than one way, so one failed setu” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 4 line(s): L65, L274, L503, L672; e.g. “/ M-0025 / Nested phi cycles on several timeframes / tested; underpowered (n=67/58) / This hasn't worked so fa” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L20; e.g. “/ 8 / M-0025-T1 / M-0025 / Nested phi cycles on several timeframes / tested / T1 slot, single cell; T2: none /” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L16; e.g. “- M-0025 Nested phi cycles on several timeframes (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-WINTER.md` | mentions 1 line(s): L21; e.g. “### M-0025-T1 (parent M-0025 Nested phi cycles on several timeframes)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 2 line(s): L96, L190; e.g. “- **M-0025 Nested phi cycles on several timeframes**: What-if $1,000 (CX-PHI-NEST-4h, 1y/2.5y/5y/10y): rule $9” |

Trail size: 79 items. FINDINGS.md conclusion IDs mentioning this method: C-08.

By type: Amendment / addendum ×3; Appendix A (counts) ×3; Chart ×1; Code lock / hashes ×1; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×4; Overseer review / clearance ×3; PREREG / plan ×7; PREREG-LOG row ×2; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×2; PREREG-LOG: amendment ×1; PREREG-LOG: clearance ×1; PREREG-LOG: run complete ×1; Results ×10; Review packet for Overseer 3 ×3; SOURCES.md line ×1; Study file ×24; Study folder (grouped) ×5.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
