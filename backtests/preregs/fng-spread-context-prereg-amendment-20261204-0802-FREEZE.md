---
id: fng-spread-context-amendment-20261204-0802-FREEZE
file: fng-spread-context-prereg-amendment-20261204-0802-FREEZE.md
amends: backtests/preregs/2026-12-04-fng-spread-context-prereg.md (sha256 c67527f2c9f26f1077fc615249d411640234d65614f6144bf70a287174151eee) and the 2348 amendment fng-spread-context-prereg-amendment-20261203-2348-ALTERNATIVE-ME-DESCRIPTIVE.md (sha256 b1a04dce03ec42a54db3e5465a9313dadb9ed888ca34f90ca5705d85b1d505f5) - those frozen files are NOT edited; this dated amendment adds to them and, where it conflicts, the stricter reading governs
written: 2026-12-04 08:02 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (Lead Brain 8 AM MST check-in, 2026-12-04), for the Backtester
no code run and no day-1–30 data exist for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments. Values of the cut points are not set here.
---
# FREEZE amendment for (h): volatility-quintile cut method fixed; values pending

This is the dated FREEZE note required by the frozen (h) text (section 3 / section 5) and by the 2348 amendment section 5. It freezes the **method**. It does **not** set the cut-point values.

## 1. Why values are not set
Days 1–30 of the forward window are 2026-12-05 through 2027-01-03 (UTC). The frozen text says days before day 1 are not used. This file is written on 2026-12-04, before day 1 starts (2026-12-05 00:00 UTC). Qualifying-day realized-volatility observations for days 1–30 do not exist. The four cut-point values are **not measured** and are **not set**. Status of the values: PENDING.

## 2. Method frozen here (no outcome was inspected)
Applies separately to each of the six venue-pairs already registered (Binance.US BTCUSD, ETHUSD, SOLUSD; Kraken BTC/USD, ETH/USD, SOL/USD). Cuts are not pooled across pairs or venues.

- **Qualifying day.** A UTC day in 2026-12-05 through 2027-01-03 qualifies for pair p if it meets the frozen section-3 rule already stated for s_D: at least 95% of its 1,440 minutes contain at least one L1 row (bid < ask), from the same L1 log used for that pair's s_D. Only qualifying days in that 1–30 window enter the cut-point sample. Days before 2026-12-05 00:00 UTC are not used.
- **Realized volatility input.** For each qualifying day D in that sample, the input is prior-day realized volatility as already defined in the frozen text: the standard deviation of 1-minute L1 mid log returns over UTC day D-1. Mid and the 1-minute series are taken from the same L1 log, rows with bid < ask only. This amendment does not add a new return-construction rule. Any implementation detail that the frozen text leaves open (including how a missing or non-qualifying D-1 is handled, and the exact quantile estimator that produces the four cut points) is **not invented here**. It must be written in the values amendment of section 3, after the days-1–30 sample exists and **before those cut points are computed** and before any later day is evaluated.
- **What is frozen as the cut-point object.** Four cut points that partition the days-1–30 qualifying-day realized-vol sample for pair p into five quintile bins. The OLS already specified uses four dummies for that quintile (one baseline bin). The same frozen cuts are used for every later day of the 100-day window, including calibration days 31–70 (reported only) and the holdout (days 71–100). They cannot be recomputed from later days.
- **Pairs with too few qualifying days in 1–30.** If a venue-pair has no usable cut-point sample, the cut values stay "not measured" for that pair and the vol-controlled model for that pair is not run. That is recorded in the values amendment. It does not loosen any cost or change (h)'s "descriptive, not credited" label.

## 3. When the values may be written
The four cut points per venue-pair, and any still-open implementation detail named in section 2, go in a later dated FREEZE **values** amendment (new file, chmod 444, sha256 logged in `backtests/PREREG-LOG.md`) **before any day after day 30 is evaluated**, and in any case before 2027-01-04 00:00 UTC (day 31). That values amendment is written from the days-1–30 qualifying sample only. It is not written after looking at day-31 or later outcomes, at s_D, at X_D effects, or at any multiplier.

## 4. Labels and costs (unchanged)
(h) stays "descriptive, not credited" and INSUFFICIENT (unproven) with respect to G1. Context only; never a gate PASS; no trading meaning. A multiplier can only tighten the measured spread or slippage component via max(1, estimate) and cannot change a pass/fail verdict or loosen any cost. CEX pass/fail remains the Kraken-primary rule (about 1.60% RT or more; 2x hurdle at least 3.20% RT). "1.40%" is the legacy basis and is not used here.

## Standing rules restated
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit.
- Unknown on a safety check is a veto in any operative use.
- No result can retire, shrink or release an active veto.
- Nothing is self-approved; the Overseers decide.
