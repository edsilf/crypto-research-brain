# Test plan: macro releases (FOMC / CPI / NFP) on BTC-USD and ETH-USD
Written 2026-12-03 (America/Denver) BEFORE results were computed. Source note: `raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md` (Tests 4A volatility calendar, 4B FOMC reversal, 4C pre-event drift, 4D live out-of-sample). Overseer 1 verdict on Batch 01 (item 4: SHRINK; volatility calendar only, directional trade rejected; needs 100+ independent events with t>3 after costs, pooled FOMC+CPI+NFP, NY-clock anchoring) read and applied. No Binance data.

## Events (official sources; `fetch_events.py`)
- FOMC statement dates: federalreserve.gov `fomccalendars.htm` (2021-2026) and `fomchistorical2020.htm` (2020); scheduled meetings only (unscheduled March-2020 actions and the cancelled March-17-18-2020 meeting excluded); statement time read from each press release ("For release at 2:00 p.m."), all 14:00 ET.
- CPI and NFP ("Employment Situation") release dates/times: bls.gov `schedule/<year>/home.htm`, 2020-2026 (08:30 ET all rows). Dates as listed on the cached BLS pages (including the revised late-2025 schedule after the appropriations lapse).
- Release instant = date + time in America/Denver-independent Eastern Time converted to UTC (handles DST).

## Prices (`fetch_candles.py`)
Coinbase Exchange 1-minute candles for each event window [t0-2h, t0+4h30m) and up to 4 control windows per event (same weekday, same Eastern clock time, nearest non-event weeks, +/-1..8 weeks); hourly candles 2020-2026 for the buy-and-hold baseline. Price at minute m = open of that minute's candle; a minute with no trades takes the prior close.

## Split
By time: first 70% of 2020-01-01..2026-12-03 = tuning/train, last 30% = holdout (one final run, parameters frozen in `frozen_rule.json` before the holdout is evaluated). An event belongs to the segment containing its release instant.

## 4A Volatility calendar (descriptive + hypothesis test, no trading)
Metrics: |ret| over [t,t+5m], [t,t+30m], [t,t+60m], [t-60m,t]. Ratio = mean event metric / mean of each event's own control-window metric (paired by event). Cluster bootstrap over events (5,000 draws) for 95% CI; two-sided bootstrap p; Bonferroni across 12 tests per asset (3 event types x 4 metrics). Reported All / Train / Holdout and by year. Hypothesis H-vol: ratio > 1 for [t,t+30m] in BOTH train and holdout after Bonferroni, for each event type.
## 4B FOMC reversal (pre-registered, not tuned)
OLS (HC1 t) of ret[t+5m, t+4h] on ret[t, t+5m], FOMC only, CPI only, NFP only and pooled; claim = negative slope with t < -3 after costs-free regression. Train / holdout / all.
## 4C Pre-event drift (descriptive)
Signed ret[t-2h, t] minus the mean of the event's controls, paired t-stat, per type.
## Trading rule family (pooled FOMC+CPI+NFP events, per asset)
Reaction x = ret[t, t+R]; decision at minute t+R, FILL at the open of minute t+R+1 (next bar); exit at the open of minute t+R+1+H. Side = -sign(x) (fade) or +sign(x) (follow); x = 0 skipped. Grid tuned on train only: R in {1,5,15} min, H in {30,60,240} min, mode in {fade, follow} = 18 combos; choice = max net t-stat with >= 30 train trades. Costs 10 bps fee + 5 bps slippage per fill (30 bps round trip); sensitivity with 20 bps slippage per fill (event-minute air pocket) is also shown. Long-short is the primary (shorting assumed available on a perp/margin venue); the long-only subset of the frozen rule is shown too (the Owner buys spot).
Baselines: (a) buy-and-hold of the asset over the holdout window, one round trip of costs; (b) placebo/random entry: the same frozen rule applied at one randomly drawn control window per event (same clock time, same weekday, same hold, same count), 5,000 draws, permutation p on mean net return. Walk-forward: from 2022 on, re-select the rule each January from all prior events (>= 30), apply to that year, chain.
Multiple testing: 18-combo grid (Bonferroni 0.05/18 on the train p of the chosen combo, reported); holdout runs: BTC and ETH.
## Pass bar (stated before running)
Trading rule PASS only if holdout trades >= 100 AND holdout net t-stat > 3 AND holdout net total return > 0 AND permutation p < 0.05 AND the chosen train combo clears Bonferroni 0.05/18. With about 218 events in the calendar through 2026-12-03, a 30% holdout holds about 65 events, so the 100-trade requirement cannot be met by this calendar; this is stated as a fail on count, not hidden. The volatility calendar (4A) is judged on H-vol only.
## 4D Live out-of-sample (pre-registered): see the section appended below after the rule is frozen.
