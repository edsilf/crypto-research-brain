COMMON_COST = """- Kraken primary (gating): every spot fill max(2 x 0.80% + measured Kraken RT, 0.70%) per round trip (COST-RULE 2326), measured RT = max buy + max sell cost at $300 from the locked spread csv (coins absent from it: fee only, flagged lower bound); the 2x row doubles it and must also have mean net > 0 (G3). Perp legs (FUNDING-CARRY, HEDGE): max(2 x 0.05% + measured RT, 0.70%) per round trip, i.e. the team 0.70% floor binds; 2x doubles.
- Sensitivity only (never gating): BUS_TT / BUS_TT_2X = 2 x Binance.US base taker 0.02% (parsed from backtests/_shared/fees/BINANCEUS-FEES.md machine line "BUS_BASE_TAKER_PCT: 0.02%", file sha f4f003b198eb0ccf..., logged 22:48 MST) + the same measured RT, no floor; KRF (perp leg 2 x 0.05% + measured RT, no floor; the 0.05% is Kraken's non-US Futures Tier-1 taker, terms/ snapshot); GROSS (zero cost) for reference.
- Funding: the REAL realized OKX rate of every settlement T with entry < T <= exit, charged to cash when due (book engines: at each hourly/daily step and at exit), amount = rate x quantity x mark, mark = the 1h open at or before T (Coinbase 1h open for SHORT-ALLOWED; OKX swap open for FUNDING-CARRY and HEDGE). Positive rate: longs pay shorts.
"""
SA = dict(fn="PREREG-SHORT-ALLOWED.md", title="SHORT-ALLOWED: the existing strategies with their own short side, real perp funding or Kraken margin carry (20 variants)",
 name="SHORT-ALLOWED", ev="short-allowed", S="SA", m=20,
 study_lines='item 1 at line 281: "**SHORT-ALLOWED.** Gist: re-run the existing strategies (S1/S2/V-series, round-2 W/F/P, four-mood) with shorts allowed, charging real perp funding plus borrow costs. Planned test: backtest."',
 lab="""- INFORMATION-ONLY: SA-S1, SA-V1, SA-V2, SA-V3, SA-V4, SA-V6, SA-S2-LS, SA-V5-LS (the lookback and fee-aware results of these strategies were viewed by the team, and S1 already contained its short side; their holdout period was viewed too).
- SCREEN: SA-W-4h, SA-W-1d, SA-W-1w, SA-F-4h, SA-F-1d, SA-F-1w, SA-P-4h, SA-P-1d, SA-FM-FULL|BTC, |ETH, |SOL, |BASKET (short mirrors never run before; the long legs' round-2 / four-mood status is unchanged by this set).""",
 base="buy-and-hold of the unit's coins (equal weight, Kraken PF cost on entry and exit) over the block; the same variant LONG-ONLY with the identical engine and costs (the original strategy, for the short leg's marginal effect); matched random short entry, shuffled timing and direction permutation (sec 9).",
 body="""## 3. Family (m = 20) and locked signal code (copied byte for byte; shas in prereg/COPY-SHAS.txt)
| variant | source (copy in code/) | short leg |
|---|---|---|
| SA-S1 | lookback-2026/lookback.py (sha 355ae3fb...1657) S1 trend_momentum v1, sides long+short (registered) | S1's own short signal: close < prior 48-bar Donchian low and < EMA100 (lookback.py line 150), 2 ATR stop / 3 ATR target mirrored, 48 h hold |
| SA-V1 | lookback-2026/fee-aware/run_fa.py V1 (sha 253f6f84...e43f): S1 short only | as S1 |
| SA-V2 | run_fa.py V2: S1 long+short, min_move_mult 3.0 | as S1 |
| SA-V3 | run_fa.py V3: S1 long+short, target 6 ATR, hold 96 h | as S1 |
| SA-V4 | run_fa.py V4: S1 long+short, fee_cap_eq 0.001 | as S1 |
| SA-V6 | run_fa.py V6: S1 short only, min_move_mult 3.0 | as S1 |
| SA-S2-LS | lookback.py S2 xs-momentum J1K1 (weekly) + mirror | bottom quintile (k = ceil(n/5)) of the same top-20-liquidity eligible set by 7-day return, same weight as the longs, rank exit when it leaves the bottom quintile, 2 x ATR stop above entry (mirror of the long stop overlay) |
| SA-V5-LS | run_fa.py V5 (biweekly S2) + mirror | as SA-S2-LS on the biweekly dates |
| SA-W-4h / 1d / 1w | round2-2026-12 W (phi flags, variants.py w_signals; copies of round2_v4, common_v2, signals, engine, variants) | declustered phi flags whose sine forecast is DOWN (the long rule's up=False complement), short market order next bar, stop 2 ATR above / target 3 ATR below, same hold and cooldown |
| SA-F-4h / 1d / 1w | round-2 F (Fib 0.618 limit) | the same ATR zigzag run on (-low, -high): confirmed DOWN leg A (swing high) -> B (swing low); short limit at B + 0.618 x leg, stop B + 0.806 x leg, target B, order expiry max(3, 3D) bars, hold min(3D, MAXHOLD), skipped if the high since B already reached the limit before confirmation |
| SA-P-4h / 1d | round-2 P (pulse) | the pulse burst bars with close < open (the long rule takes close > open), same declustering gap, short market next bar |
| SA-FM-FULL\\|BTC, \\|ETH, \\|SOL, \\|BASKET | 2026-12-04-four-mood fm_engine.py (CODE LOCK v2, sha 8c0fe876...2620), fm_regime.py, fm_params BASE | mirror of each mood's own long rule: CALM T <= -1.0 and close < prior 24-bar low (stop +2 ATR, trail 3 ATR, hold 168); RANGING close >= HH - 0.15 x (HH - LL) (target mid-band, stop HH + 0.5 ATR, hold 48); NERVOUS T <= -1.0 and close < prior 48-bar low (stop +3 ATR, trail 4.5 ATR, hold 168, half size). FREE FALL and UNKNOWN open nothing (unchanged). Gross exposure (sum of |units| x mark) capped at equity. BASKET = 1/3 per coin. |
- Built copies (only the listed replacements; each target must match once; builders kept): code/sa_lookback.py from build_lb_copy.py (14 replacements), code/sa_engine_r2.py from build_r2_copy.py (6), code/sa_fm_engine.py from build_fm_copy.py (13). Self-test B: with the hooks off they reproduce the locked originals' trades exactly on synthetic data.
- No new tuning knob: every short rule is the strategy's own sell/short condition or the exact mirror of its long rule with the same parameters. No parameter is chosen on any data.

## 4. Short eligibility (point-in-time, FIXED HERE)
- A short may open on coin c at time t only if OKX funding covers c at t: first OKX record <= t - 1 day, a record within the last 24 h, and no gap > 24 h in the last day (code/sf_carry.py Funding.covered). Otherwise the entry is skipped ("short_no_carry_data", counted). The same OKX rule decides eligibility on every cost/carry row, so all rows see identical entries.
- Consequence (data/COVERAGE.md): BONK, WIF and TRUMP have no OKX record in Block A (no shorts there); APT from 2022-10-20, SUI from 2023-05-06, HBAR from 2023-08-17, PEPE from 2023-05-04; short gaps (40-88 h) in SOL, DOGE, DOT, SHIB, LINK, UNI, NEAR, and a 496 h gap at POL's MATIC->POL switch (Sep 2024) block shorts inside those gaps. Long legs are unaffected.

## 5. Engines and risk (unchanged from each source)
- S1/V/S2: lookback.py Book ($1,000, 0.5% risk, max exposure 1.0 x equity, 5 open, 2% daily loss stop, R1 pause windows). Round-2: engine.py run_book (cap, cooldown, gaps). Four-mood: fm_engine run_book with its kill switch. Shorts use the same sizing as longs with the stop on the other side.

## 6. Carry on the short leg (rows, FIXED HERE)
| run | cost row | short carry | role |
|---|---|---|---|
| PRIMARY | PF (sec 7) | OKX perp funding (real, per settlement) | gating |
| PF_2X | PF x 2 | OKX perp funding | gating (mean net > 0) |
| MARGIN | PF | Kraken spot margin: opening fee + rollover every 4 h after open at the GATE rate (BTC 0.02%, others 0.04% of notional; terms/KRAKEN-MARGIN-FEES.md) | gating (mean net > 0, G3m) |
| MARGIN_LO | PF | Kraken margin at the support-article rate (BTC 0.01%, others 0.02%) | sensitivity |
| HL | PF | Hyperliquid funding (where its series covers; trades before 2023-05-12 skip carry: reported as a lower bound) | sensitivity |
| BUS_TT / BUS_TT_2X | Binance.US fee rows | OKX perp funding | sensitivity |
| NOCARRY | PF | none (the cost treatment the source studies used) | reference |
| GROSS | 0 | none | reference |
- Today's Kraken margin rates are applied to 2022-2026 (historical rates not read): an assumption, disclosed. Longs pay no carry in this study (spot longs).

## 7. Costs
""" + COMMON_COST + """
## 8. Gates (per variant, per block; a variant passes only if Block A AND Block B pass)
G1 >= 100 scored trades; G2 cluster t > 3 (all scored trades, PRIMARY); G2s short-leg cluster t > 3 (short trades alone, PRIMARY) so a pass is attributable to the short side; G3 mean net > 0 on PF_2X; G3m mean net > 0 on MARGIN; G4 Holm(m = 20) adjusted primary-control p <= 0.05 (primary control = matched random short entry); G5 EVERY gating control p <= 0.05 (random, shift, direction); G6 DSR(314) >= 0.95; G7 set PBO <= 0.5. Overall: both blocks pass -> the sec-1 best status for its label; otherwise FAIL; a pass only on a sensitivity row is one line and stays FAIL.

## 9. Controls (short leg, signal level, 1,000 draws each, seeds SEED0 = 26261205 + 101 x family index)
- Statistic: mean net return of a unit short (Coinbase 1h bars, the trade's own stop and target fractions and hold length, PF cost, OKX funding) at the variant's PRIMARY-run short entries.
- random (primary): each short re-drawn at a uniform eligible hour (OKX coverage rule) of its coin in the block. shift: every coin's short entry times moved by one uniform circular offset inside the block, offsets within 30 days of zero excluded. direction: the variant's own entries (long and short) relabelled at random with the same number of shorts. p = (1 + #{control >= observed}) / (1 + draws), one-sided.

## 10. Synthetic self-test (code/selftest_sf.py; must pass before the CODE LOCK; results selftest/selftest-results.json)
Copies byte-identical; builders reproduce the built copies; parity with hooks off for lookback, round-2 engine and four-mood engine; carry sign/boundary, margin roll counts, incremental carry; coverage rule; mirror signals truncation-invariant (W, F, inverted-P, four-mood intents) and FREE FALL opens nothing; S2 short mirror picks the bottom quintile; planted short edge found by all three controls and random entries not; driver smoke on synthetic data; guard refusals.
"""
)
FC = dict(fn="PREREG-FUNDING-CARRY.md", title="FUNDING-CARRY: spot long + short perpetual, entered and exited on realized funding (12 variants)",
 name="FUNDING-CARRY", ev="funding-carry", S="FC", m=12,
 study_lines='item 2 at line 282: "**FUNDING-CARRY.** Gist: hold spot long and short a perpetual future to collect funding payments while staying market-neutral (or basis). Uses free funding history (Hyperliquid, Kraken Futures, Coinbase). Planned test: backtest."',
 lab="- SCREEN: all 12 (no earlier carry test reached a measurable sample; the 2026-12-03 funding-rate-windows test had Kraken fit n = 0).",
 base="buy-and-hold of the unit's coins (spot, Kraken PF cost) and always-in carry (pair held over every eligible day, same costs) over the block; matched random entry, shuffled timing, 7-day block permutation (sec 9).",
 body="""## 3. Family (m = 12) and the rule (FIXED HERE, chosen before any funding level was computed)
- Units: BTC, ETH, SOL, MAJORS3 (equal-weight, daily-rebalanced combination of the three coin books; trades pooled). Other coins are scoped out: basis and the perp leg need OKX 1h spot and swap candles, which were fetched for BTC, ETH and SOL only (1m archive, 2021-11-30 onward); funding alone cannot measure a delta-neutral pair's basis P&L.
- APR7(d) = (sum of OKX realized funding rates with T in (d - 7 days, d]) x 365 / 7, computed at each UTC midnight d from settlements T <= d only; None (ineligible day) if the first record in the window is later than d - 7 days + 24 h, the last earlier than d - 24 h, or any gap > 24 h.
- Rules: FC-SIGN enter when APR7 > 0; FC-BE30 enter when APR7 >= RT_total x 365 / 30; FC-BE15 enter when APR7 >= RT_total x 365 / 15, where RT_total = PF spot RT + PF perp RT of the coin (sec 7), i.e. the funding rate that repays the round-trip cost in 30 or 15 days at the trailing rate. Exit for all three: APR7 <= 0, or the day becomes ineligible.
- How chosen: the sign rule is the plain carry rule; the two break-even rules are its cost-aware versions with holding horizons of a month and half a month, picked from the cost arithmetic alone. Nothing was fitted; no funding statistic was looked at (sec 0).
- Execution: both legs fill at the open of the 1h bar starting d + 1 h (next bar) on OKX spot and OKX USDT swap; if either open is missing, the first hour within 6 h with both. Equal notional N per leg (q = N / F0 swap units), 1x collateral on the perp leg; return = net / (2N).
- Forced margin exit: if the perp leg's loss at any 1h swap high reaches 80% of its collateral plus funding received, both legs exit at the next 1h open ("margin_exit"); re-entry needs the rule to be on at a later decision day.
- A pair still open at the block end is right-censored (reported, not scored).

## 4. P&L components (every trade reports each)
spot = S1/S0 - 1; perp = q x (F0 - F1); funding = sum of rate x q x swap mark at each settlement in (entry, exit]; basis at entry and exit (F/S - 1), so basis and mark slippage enter through the actual OKX fills; costs per sec 7.

## 5. Funding rows
PRIMARY OKX realized funding. Sensitivity: Hyperliquid funding on the same entries (trades whose 7-day HL window is not covered are "not measured"; HL starts 2023-05-12). Descriptive: Kraken Futures funding (2025-12-03 onward) shown as a side table, not used in any statistic.

## 6. Engine
code/fc_engine.py (Pair, rt_legs, rule_mask, simulate) and code/fc_pipeline.py (run_variant, daily mark-to-market book, controls, evaluate). Pure functions of the arrays passed in.

## 7. Costs
""" + COMMON_COST + """- Rows here: PF (spot max(1.6% + meas, 0.70%) + perp max(0.10% + meas, 0.70%)), PF_2X (both doubled), KRF (spot PF + perp 0.10% + meas, no floor), BUS (spot 2 x 0.02% + meas + perp KRF), GROSS. Leg costs charged half at entry, half at exit on each leg's notional.

## 8. Gates (per variant, per block; pass needs Block A AND Block B)
G1 >= 100 scored trades; G2 cluster t > 3 on PF net per trade; G3 mean net > 0 on PF_2X; G4 Holm(m = 12) adjusted p of the primary control (matched random entry) <= 0.05; G5 EVERY control p <= 0.05; G6 DSR(314) >= 0.95; G7 set PBO <= 0.5. POWER: at the Block A/B day ratio 1.494, 67 Block A trades predict 100 in Block B (Appendix A counts entries only). A carry rule that holds for weeks may well have fewer than 100 trades: then "insufficient sample", reported, never a pass.

## 9. Controls (1,000 draws each; rule mask per coin per decision day; ineligible days stay ineligible)
random (primary): same number and lengths of holding runs placed at random non-overlapping eligible days; shift: circular shift of the eligible-day mask, offsets within 30 days of zero excluded; block7: the eligible-day mask cut into 7-day blocks and shuffled. Statistic: pooled mean PF net per trade; p = (1 + #{control >= observed}) / (1 + draws).

## 10. Synthetic self-test
Constant-price pair: gross = sum of funding, net_GROSS = gross / 2, censoring at block end; cost legs; APR7 coverage; break-even threshold; forced margin exit; rule masks truncation-invariant; null iid funding not passing; planted aperiodic funding regimes detected by all three controls; driver smoke; guard.
""")
HGd = dict(fn="PREREG-HEDGE.md", title="HEDGE: short perp against a BTC/ETH/SOL holding only in four-mood NERVOUS / FREE FALL (8 variants)",
 name="HEDGE", ev="hedge", S="HG", m=8,
 study_lines='item 3 at line 283: "**HEDGE.** Gist: short a perp or future against a BTC/ETH/SOL holding only during bad four-mood regimes (NERVOUS / FREE FALL), and measure the drawdown cut against the cost. Planned test: backtest."',
 lab="- SCREEN: all 8 (four-mood regime labels are locked but its strategies are unrun at writing; the hedge use is new).",
 base="the UNHEDGED buy-and-hold of the same unit (same spot costs) in every report (max drawdown, total return, Sharpe); random-timed hedge of equal total hedged time and the circular-shift hedge (sec 9).",
 body="""## 3. Family (m = 8)
- Units: BTC, ETH, SOL, BASKET (1/3 each) x hedge sets NF = {NERVOUS, FREE FALL} and FF = {FREE FALL}. Hedge ratio 1.0 (perp notional = the coin's spot value at the hedge open), fixed.
- Regime: the locked four-mood fm_regime.py (copy code/fm/fm_regime.py, sha 35363e0e...) with fm_params BASE, on Coinbase 1h bars from the locked snapshot; the CONFIRMED label (3-bar hysteresis) at the close of hour g-1 decides the hedge state for hour g (fill at the open of g). No regime parameter is changed.

## 4. Rules (FIXED HERE)
- Spot: buy the unit at the first Coinbase 1h open of the block (PF spot cost on entry), hold to the block end (PF spot cost on exit). Unhedged book = this alone.
- Hedge: while the confirmed regime of the coin is in the set, hold a short OKX USDT perp of notional = units x spot open at the hedge entry (q = notional / F0). Open at the next 1h open when the regime enters the set; close at the next 1h open after it leaves (if that open is missing, the next present one; at the block end, the last bar). Each hedge segment is one "trade": its net = q x (F0 - F1) + funding received - perp costs; return = net / notional.
- Funding: OKX realized rate x q x swap mark at each settlement in (entry, exit] (PRIMARY); Hyperliquid (sensitivity; segments before 2023-05-12 carry no HL funding and are flagged); no funding (descriptive).
- Overlay accounting: the perp margin is not taken from the spot capital; margin funding cost and liquidation are NOT MODELLED. The maximum adverse excursion of each segment (worst 1h swap high vs entry, as a fraction of notional) is reported so the collateral need is visible.

## 5. Headline measures (per variant per block)
- d_MDD = max drawdown (hedged) - max drawdown (unhedged), daily marks (positive = drawdown cut); return cost = total return (hedged) - total return (unhedged); hedged hours; segment count, win rate, mean, cluster t; Sharpe hedged vs unhedged.

## 6. Engine
code/hg_engine.py (hedge_mask, run_unit, random_masks, mdd) and code/hg_pipeline.py. Pure functions of the arrays passed in.

## 7. Costs
""" + COMMON_COST + """- Rows here: PF (spot PF + perp max(0.10% + meas, 0.70%)), PF_2X, KRF, BUS (spot BUS + perp KRF), GROSS. A hedge segment pays the perp RT once (half at open, half at close).

## 8. Gates (per variant, per block; pass needs Block A AND Block B)
G1 >= 100 hedge segments; G2 cluster t > 3 of segment net (PF); G3 mean segment net > 0 on PF_2X; G4 Holm(m = 8) adjusted p of the primary control (random-timed hedge, mean segment net) <= 0.05; G5 every control p <= 0.05 (random and shift, on the mean AND on d_MDD); G6 DSR(314) >= 0.95 on the hedged book's daily returns; G7 set PBO <= 0.5; G8 d_MDD > 0. The drawdown cut and the return cost are reported for every variant whatever the gates say; a large d_MDD with failed gates is reported as a descriptive fact, not a pass.

## 9. Controls (1,000 draws each)
random (primary): per coin, the same number and durations of hedge segments placed at random non-overlapping hours of the block (equal total hedged time); shift: the coin's hedge mask circularly shifted by a uniform offset, offsets within 30 days of zero excluded. Statistics: mean segment net and d_MDD; p = (1 + #{control >= observed}) / (1 + draws).

## 10. Synthetic self-test
Hedge mask lag; planted crash during NERVOUS -> drawdown cut; funding boundary and sign; random hedge keeps total hedged time; driver smoke; guard.
""")
for d, ng in ((SA, 11), (FC, 11), (HGd, 11)):
    write(d["fn"], d["title"], d["name"], d["ev"], d["S"], d["m"], d["study_lines"], d["lab"], d["body"], d["base"], ng)
print("written")
