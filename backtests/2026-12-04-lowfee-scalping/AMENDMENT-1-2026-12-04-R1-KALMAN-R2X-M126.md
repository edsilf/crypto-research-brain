# AMENDMENT 1 to PREREG.md (sha ef2d7ec8…5d43) — reserved slots R1 (Kalman z-score reversal) and R2-X (bracket shape); m 90 -> 126

Written 2026-12-04 16:41 MST, BEFORE any strategy outcome on real data exists. No strategy code has touched real data; engine runs so far are synthetic only. PREREG.md itself is unchanged (chmod 444); this file supersedes only PREREG sections 5, 6 and 11 as stated here.
Source of the candidates: references/2026-12-04-linked-articles-audit.md (sha256 a283d57300e968531ef7fb1b4a810766c1391a8aadbabde9e6d09d8f990838e9), section 5, relayed by the Researcher via the parent agent at 4:39 PM MST. The Researcher marked missing parameters NOT SPECIFIED; the values below are fixed by the Backtester now, once, with no data-driven tuning. Source evidence class: R1 real account, rule attribution unverified, headline gross of fees; R2-X one on-screen example, rated hype, used as a shape only.

## R1 — Kalman z-score reversal (signal "r1"), long and short
Source rule (quoted in the audit): Estimate_t = Estimate_{t-1} + K x (price_t - Estimate_{t-1}); Z = (price - Estimate)/sigma; Z above +2 and turning lower -> down setup; Z below -2 and turning higher -> up setup. Source venue is a Polymarket 5-minute BTC binary; here it is mapped onto Coinbase 1m closes with a perp-style long/short payoff, which is a different payoff (stated, not adjusted).
Fixed values:
- Filter: fixed-gain scalar (steady-state) Kalman estimate on the CLOSE: K = 0.10 (constant, not tuned). Est initialised to the first close, and re-initialised at the first close after any missing bar.
- Est_t includes the bar-t close (literal source order). Residual e_t = C_t - Est_t.
- sigma_t = population std (ddof 0) of e over the last 60 bars (bars i-59..i, all present; otherwise NaN, no signal). Z_t = e_t / sigma_t; sigma = 0 -> none.
- "Turning": SHORT if Z_t > +2.0 and Z_t < Z_{t-1}; LONG if Z_t < -2.0 and Z_t > Z_{t-1} (Z_{t-1} must exist). Signal on bar-i close, fill at open of bar i+1, flat signal bars suppressed (PREREG section 4).
- Hold cap: the source resolves at 5 minutes, so x5 is the natural exit; r1 is crossed with all exits below so the family stays a full grid.
- Sizing: unit notional, as every variant. Odds/price-paid fields of the source have no analogue here: not applicable.
- Closest existing family member: b1 MR-20 (rolling-mean z); overlap with b1/b2 is expected and noted.

## R2-X — bracket-exit shape "xR" (exit)
One on-screen HYPE-PERP example (entry 62.42, TP 62.89 = +0.75%, SL 62.17 = -0.40%). Fixed values: stop 0.40% and target 0.75% of the entry fill price, constant for every trade (R = 0.004; stop 1.0R, target 1.875R); max hold 15 minutes (time exit at open of bar i+16, same as xB); same stop-first-if-both, gap-through-stop-fills-at-open, target-fills-at-target and taker-cost rules as xB. Hold cap chosen now, before outcomes, for comparability with xB; note that at 1m scale a 0.75% move in 15 minutes is rare, so xR will often behave like a 15-minute time exit. Recorded as "one on-screen example", not a stated rule of the source.

## Not admitted (reasons)
R2 Hawkes order-flow imbalance (needs tick/order-flow data, not 1m candles); R3 pulse states ALIVE/MACHINE/FLATLINE (no thresholds, needs wallet data, already covered by existing pulse preregs); R4 microprice (needs order-book data); R5 IPO accumulation and R6 pump.fun (DEX/launch data, not Coinbase 1m, blocked/other design). Researcher's own audit note: on-screen 51 + 6 = 57 trades are not 174/hour (audit arithmetic, not measured here).

## Family and multiplicity after this amendment
- Signals: a1, a2, b1, b2, c1, c2, r1 (7). Exits: x1, x3, x5, x15, xB, xR (6). Full grid: 42 variants per coin, 126 coin-variants. Added variant-exits per coin K = 12 (r1 x {x1,x3,x5,x15,xB} = 5, {a1,a2,b1,b2,c1,c2} x xR = 6, r1 x xR = 1).
- NEW m = 90 + 3 x 12 = 126 (per-coin sensitivity Holm m = 42). All gates, controls (B = 4,999 random-entry, 1,999 shuffled-timing), cost rows, split, edge bar and verdict labels are unchanged from PREREG.md.
- Slots used: R1, R2-X (of R1..R10). Remaining slots may still be added only by a further dated amendment before the first real-data outcome; none are pending.
- Engine changes for these additions: engine.py adds the r1 signal, kalman_z kernel, exit xR and bracket multipliers; selftest.py adds a Kalman reference check, xR checks and a planted Kalman-reversion arm. All remain synthetic-only until clearance.
