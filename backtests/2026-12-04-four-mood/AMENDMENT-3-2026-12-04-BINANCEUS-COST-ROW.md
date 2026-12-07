# AMENDMENT 3 to the four-mood prereg: Binance.US cost row (sensitivity only)

Written 2026-12-04 22:30 MST (America/Denver, box clock; the file mtime is authoritative) by the Crypto Backtester. Immutable once hashed: chmod 444 and a "four-mood AMENDMENT" row in backtests/PREREG-LOG.md. Does not edit PREREG.md (sha c1f7654e5961f29364febac0d1cd60ee77c052e3082c92aea8da52b906b0692a, locked 21:41 MST), Amendment 1 (sha f4d7fc48d97d9f4f7b5d0e7f3deb3cfed1eb4299d49d0256c90a4a1217559d38), or Amendment 2 (sha f2a1c9fe072322d625e8b8a9f5c9e1edfafe168f114b7e4c161fc5f507f3506a). No real-data run is launched by this amendment.

Authority: decisions.md, 2026-12-04 22:26 MST — the Owner approves Binance.US fees as a cost row (t278 widget). Fee source: backtests/_shared/fees/BINANCEUS-FEES.md (sha256 f996d59c7273dd153765ffc515ec2b25ebb93fd0c5b01838b6ca31008afee95e), from the official page https://www.binance.us/fees checked 2026-12-04 22:25:55 MST (HTML snapshot sha256 eec3c487173de43f18902517d25cde86b65bd491e0cba537edbe91ca5f42d01e). PREREG-LOG fee-source row 22:29 MST.

## 1. What is added

Two new cost rows, **sensitivity / descriptive only**, never a verdict or Holm row:

- BUS_TT = 2 × Binance.US base-tier taker (0.02% per side on all pairs other than Tier 0 BNB/USD) + the same measured Kraken spread/slippage proxy already used for KRK_PF (buy + sell mid-to-VWAP at 300 USD from kraken_touch_spread_2026-12-03.csv, sha fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581).
  - BTC 0.00096828, ETH 0.00065796, SOL 0.00069840.
  - Unmeasured coin: 0.0004, labelled lower bound.
- BUS_TT_2X = 2 × BUS_TT (BTC 0.00193656, ETH 0.00131592, SOL 0.00139680; unmeasured 0.0008, lower bound).

Per-side charge and fill arithmetic are unchanged: c = RT/2 on the fill notional. The 0.70% team floor is not applied to these rows. The BNB 5% fee discount and the $500 million VIP-9 taker cut are not assumed. There is no 0% taker pair on the official page; maker is 0% on every Advanced (Spot) pair. BNB/USD (Tier 0, 0.01% taker) is not in this family.

## 2. What is unchanged

- KRK_PF remains PRIMARY and is the only row that feeds G1–G10 / H1–H5 / Holm m = 25.
- KRK_PF_2X, KRK_PF_2X_D1, KRK_MAKER, HL_TT, HL_MM and GROSS are unchanged.
- Family, parameters, split, window, data, controls, gates, and source line (Amendment 2) are unchanged.
- No Binance or Binance.US price data is used. Global Binance remains banned. Coinbase prices with a Binance.US fee + Kraken spread proxy: basis mismatch disclosed, not modelled, same class of disclosure as the existing Kraken-cost proxy.
- Sensitivity rows never rescue a failure.

## 3. Code change and re-lock

The locked driver must emit the new rows, so code changes (fm_params.ROWS / rt, fm_s1s2.rt_frac, fm_pipeline.S1ROW, and the units self-test expected costs). After this amendment is hashed, the self-test will be re-run on synthetic data only, the code re-locked at 444, and a new four-mood CODE LOCK row filed. The guard already requires two DISTINCT CLEARED rows (Overseer 3 alone; Lead Brain alone) AFTER the last CODE LOCK row, plus a matching CODE-HASHES sha. Any clearance for a real-data run must come after that new lock. This amendment itself is not a clearance.

BACKTEST ONLY: no paper, no live, no real money.
