---
id: prediction-markets-crypto-forward
file: prediction-markets-crypto-forward-prereg-20261204.md
author: Crypto Researcher (executor), on the Owner's request via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u), item 4 PREDICTION-MARKETS
written: 2026-12-05 ~00:20 MST (box clock America/Denver). The PREREG-LOG.md row time is authoritative.
status: FROZEN at hash time. FORWARD-ONLY PAPER. No bets, no accounts, no orders, no funds. No historical calibration is credited: none was run (n = 0), because no free point-in-time source currently passes a terms check.
source_entry: references/SOURCES.md §9 "Crypto-price prediction markets (Polymarket, Kalshi crypto contracts)"
access_report: references/2026-12-04-us-derivatives-prediction-markets-access.md
terms: references/2026-12-04-polymarket-terms-check.md (Polymarket US gateway: proposed PASS WITH CONDITIONS, HELD); references/2026-12-04-kalshi-terms-check.md (FAIL); Kraken public OHLC/Ticker per references/2026-12-04-whale-kraken-coinbase-ticker-terms-check.md (PASS WITH CONDITIONS)
evidence_class: forward paper observation; nothing here is measured performance until section 7 is scored.
---

# 0. Gate (nothing is logged until all three are true)
1. Lead Brain rules on the Polymarket US public-gateway terms check (PASS or PASS WITH CONDITIONS), and Overseer 3's next review window passes with no objection.
2. A dated amendment to this prereg approves a logger, freezes its exact endpoint paths and the code sha256, and names who runs it. Per the task, no scheduler is built by this prereg.
3. A dry run of the logger is filed and labelled "dry run, not counted".

The paper clock (day 1) is the ET calendar day of the first valid counted snapshot after the gate.
Excluded sources:
- Kalshi: terms FAIL. It can be re-opened only by a dated amendment citing Kalshi's written permission.
- Polymarket international: FLAG, and US persons are barred from trading there.
- Global Binance and Deribit: banned.

# 1. Markets in scope (Polymarket US, BTC only; families per docs.polymarket.us/faqs/crypto-faqs, read 2026-12-04 23:59 MST)
- **UD60:** BTC Up/Down 60-minute windows. Every window whose settlement instant falls in the paper period is counted, except windows not listed by the venue.
- **ABD:** BTC Above/Below daily ladder (expiry 5:00 PM ET; there is no daily ladder on Fridays). Every listed strike is in scope at each snapshot, subject to the 0.05–0.95 mid filter in section 4.

If either family is not live in production at day 1, that family is "INSUFFICIENT (unproven)" for the period. It can be added later only by a dated amendment that restarts that family's clock.

# 2. Snapshots (times relative to the settlement instant T)
- UD60: T−55m, T−30m, T−10m (each ±60 s).
- ABD: T−6h, T−1h (each ±120 s).
- A snapshot outside its tolerance is MISSING. No substitution.

Fields recorded per market at each snapshot:
- snapshot UTC and MST;
- market slug;
- T;
- strike, or price-to-beat (`assetPriceTerms.priceToBeat`);
- best bid and size;
- best ask and size;
- mid = (bid + ask)/2;
- spread = ask − bid;
- market state;
- Kraken XBTUSD bid/ask/last (public Ticker) with its timestamp;
- the last 720 Kraken XBTUSD 1-minute OHLC closes (public OHLC, interval=1);
- the raw JSON sha256.

Outcome y in {0,1}: the venue's published settlement for the market, read at least 45 minutes after T. A market that is unresolved 7 days after T is VOID: it is excluded and counted.

# 3. Snapshot command (described, not built)
`python3 scripts/predmarkets/pm_us_snapshot.py --family {UD60|ABD} --horizon {55m|30m|10m|6h|1h}` will:
1. GET the Polymarket US public gateway (https://gateway.polymarket.us; keyless; docs.polymarket.us/api-reference/introduction) for the in-scope markets and their BBO / order book. The exact paths are frozen in the gate amendment.
2. GET `https://api.kraken.com/0/public/Ticker?pair=XBTUSD` and `https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1`.
3. Write one JSON line per market to `forward/predmarkets/YYYY-MM-DD.jsonl` with the fields in section 2.

A separate `--settle` pass reads the venue settlement for markets with T at least 45 minutes ago.

Limits: at most 2 requests a second to the gateway; cache identical responses for 30 s or more; on HTTP 429, back off exponentially and do not retry more than 3 times. No account, no key, no sign-in.

# 4. Model (frozen)
- S = Kraken XBTUSD mid at the snapshot. If the Kraken timestamp is more than 60 s from the snapshot, there is NO MODEL VALUE and the snapshot is excluded from model tests (it is counted).
- σ_m = sample standard deviation of the 1-minute log returns of the last 720 Kraken 1-minute closes. If fewer than 600 closes are present, there is NO MODEL VALUE.
- τ = minutes from the snapshot to T.
- K = price-to-beat (UD60) or strike (ABD).
- P_model = Φ( (ln(S/K) − 0.5·σ_m²·τ) / (σ_m·√τ) ). This is zero drift. The Kraken-vs-BRTI basis is ignored and disclosed. The tie rule (tie = Up/Yes) is ignored.
- ABD filter: only strikes with mid between 0.05 and 0.95 inclusive at the snapshot.

# 5. Paper rule (frozen; costs inside)
Definitions:
- Yes ask aY = best ask.
- No ask aN = 1 − best bid.
- Paper lot L = 100 contracts.
- fee(p) = round_half_up(Θ·L·p·(1−p), 2 dp) / L per contract (Polymarket US fee schedule, effective 2026-11-25; rounded to the nearest cent per fill).
- Primary Θ = 0.11 (app Tier 1, the realistic tier for a new retail account after day 7). Sensitivity Θ = 0.0695 (Tier 4 / API, no rebate). The time-limited 70% API rebate and the maker rebates are excluded.

Entry:
- Enter **Yes** if P_model − aY − fee(aY) ≥ 0.02 and best-ask size ≥ 100.
- Else enter **No** if (1 − P_model) − aN − fee(aN) ≥ 0.02 and best-bid size ≥ 100.
- Else no entry. Missing or unknown data means no entry.
- Each (market, horizon) is evaluated on its own. Hold to settlement.

Net P&L per contract = y_side − price − fee(price), where y_side is 1 if the chosen side settles in the money.

# 6. Metrics
**Descriptive, not tested:**
- n of markets, snapshots, MISSING, VOID and NO MODEL VALUE;
- spread distribution;
- reliability table of the mid in 10 equal bins (0–0.1 … 0.9–1.0) with n per bin;
- Brier and log loss of the mid (probabilities clipped to [0.01, 0.99]) and of P_model;
- paper entries count;
- P&L at Θ = 0.0695.

**Tested:** 5 cells (UD60 at 55m, 30m and 10m; ABD at 6h and 1h) × 2 tests = **m = 10**, Holm at α = 0.05.
- **T1 (model vs market):** per unit, d = (mid − y)² − (P_model − y)². Two-sided one-sample t-test of mean d against 0. A positive mean means the simple model beat the market price.
- **T2 (paper edge):** one-sided t-test of mean net P&L per contract (Θ = 0.11) against 0, with the alternative > 0.

Units:
- UD60: one unit per window.
- ABD: one unit per ladder event. d, and P&L over entered strikes, are averaged within the event first (this is the clustering control).

# 7. Paper period, minimum n, labels
- **Paper period:** 90 calendar days from day 1. No early stop. No peeking at T1/T2 p-values before the end (descriptive counts may be reported).
- **Min n per cell:** UD60: 300 windows for T1; 100 entered windows for T2. ABD: 60 events for T1; 30 events with at least 1 entry for T2.
  - Disclosed: ABD lists no Friday daily ladder, so 90 days gives at most about 77 events. ABD T2 may well be INSUFFICIENT.
- **Labels per test:**
  - Below min n: **"INSUFFICIENT (unproven)"**.
  - **PASS** (descriptive edge, not cleared for money) needs all of: n at or above the minimum; Holm-adjusted p < 0.05; and the mean of the right sign (d > 0 for T1, P&L > 0 for T2) in both the chronological first 70% and the last 30% of units.
  - Otherwise **FAIL**.
- A PASS clears nothing for trading. Any money use needs a new prereg, the Owner's approval, legal review for the Owner's jurisdiction (see the access report's risks) and an account decision. All of those are out of scope.
- Scoring date: the day after the paper period ends. Scored by the Backtester or the Researcher. Reviewed by Overseer 3 and Lead Brain (two keys).

# 8. What would change this prereg
Only dated amendments, filed as separate files and logged in PREREG-LOG.md. This file is never edited. Allowed amendment topics:
- the gate (section 0);
- logger paths and code hash;
- adding a family (which restarts that family's clock);
- dropping a family that is not live.

No amendment may change sections 4–7 after day 1.
