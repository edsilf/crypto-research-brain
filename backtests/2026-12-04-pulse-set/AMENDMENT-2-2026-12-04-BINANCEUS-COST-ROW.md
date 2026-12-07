# AMENDMENT 2 to the pulse-set prereg: Binance.US cost row (sensitivity only)

Filed 2026-12-04 22:30 MST (America/Denver) by Crypto Backtester, BEFORE any real-data engine run or P&L outcome. Does not edit PREREG.md (sha 06e49df5ac8c306906ca465b03b25fe78e4b2f50943883f12a4883b799d7a3b0) or Amendment 1 (sha 12240907d88044c95493461e41d60f0c4a71c5a51fa21459b0bfc5a10d5e7c95). fetch_taker.py and the running taker fetches are not touched.

Authority: decisions.md, 2026-12-04 22:26 MST — the Owner approves Binance.US fees as a cost row (t278 widget). Fee source: backtests/_shared/fees/BINANCEUS-FEES.md (sha256 f996d59c7273dd153765ffc515ec2b25ebb93fd0c5b01838b6ca31008afee95e), from the official page https://www.binance.us/fees checked 2026-12-04 22:25:55 MST (HTML snapshot sha256 eec3c487173de43f18902517d25cde86b65bd491e0cba537edbe91ca5f42d01e). PREREG-LOG fee-source row 22:29 MST.

## A2.1 What is added

Two new cost rows, **sensitivity / descriptive only**, never a verdict or Holm row:

- bus_tt (BUS_TT) = 2 × Binance.US base-tier taker (0.02% per side on all pairs other than Tier 0 BNB/USD) + the same measured Kraken spread/slippage proxy already used for the PASS/FAIL row (kraken_touch_spread_2026-12-03.csv, sha fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581).
  - BTC 0.00096828, ETH 0.00065796, SOL 0.00069840.
  - Coins with no Kraken measurement: 0.0004, labelled lower bound.
- bus_tt_2x (BUS_TT_2X) = 2 × bus_tt (BTC 0.00193656, ETH 0.00131592, SOL 0.00139680; unmeasured 0.0008, lower bound).

Half at entry, half at exit, on notional, same as the existing rows. The 0.70% team floor is not applied to these rows. The BNB 5% fee discount and the $500 million VIP-9 taker cut are not assumed. There is no 0% taker pair on the official page. BNB/USD (Tier 0) is not in this family.

## A2.2 What is unchanged

- PASS/FAIL (Kraken taker + measured spread, floored at 0.70%) remains the only verdict / Holm / G3 / 2x-gate row. The 2x gate stays 2 × PASS/FAIL. Maker remains sensitivity only.
- Family (m = 8), signals, exits, controls, holdout bar (Amendment 1), DSR note, data, and window are unchanged.
- No Binance or Binance.US price data is used. Global Binance remains banned. Coinbase prices with a Binance.US fee + Kraken spread proxy: basis mismatch disclosed, not modelled.
- Sensitivity rows never rescue a failure. A G3 failure on the Kraken 2x row is still worded "not robust to cost doubling".

## A2.3 Code change and re-lock

The locked round-2 CostModel (read-only) does not know bus_tt, so a PulseCost wrapper is added in pulse-set code only (pulse_engine.py, run_pulse.py, selftest.py). The shared round-2 engine is not edited. After this amendment is hashed, the self-test will be re-run on synthetic data only, the pulse-set code re-locked at 444, and a new pulse-set CODE LOCK row filed. The guard already requires two DISTINCT CLEARED rows (Overseer 3 alone; Lead Brain alone), each containing "pulse-set clearance" and the PREREG sha prefix 06e49df5ac8c, AFTER the CODE LOCK row that carries the current CODE-HASHES sha. Any clearance for a real-data run must come after that new lock. This amendment itself is not a clearance.

BACKTEST ONLY: no paper, no live, no real money.
