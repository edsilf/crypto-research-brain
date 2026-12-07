# winter-2 AMENDMENT 1 (2026-12-05, written 12:57 MST America/Denver, BEFORE the CODE LOCK): per-trade output and market-conditions split

PREREG.md (sha c854a44bad08f0111050b6b3269c823d80ab7458d2df3d57ad1335be70384471, locked 12:22 MST) is unchanged. This amendment ADDS descriptive, non-gated outputs only. No variant, rule, parameter, cost row, control, gate, Holm m (10), DSR N (340, raise-only) or verdict rule changes. Nothing has run on real prices for outcomes.

## Authority
The Owner's standing rule, Dec 5 2026 12:54 MST, in RULES.md ("## Market-conditions split on every finished test", RULES.md sha 0cc0d778098957e69bb53261ccfc6033cc84295e34e2a91cf14f0b1da358322f at 13:00 MST), relayed by Lead Brain through the parent agent. Rule file: findings/market-regimes/REGIME-RULE.md (sha eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225), written 12:47 MST before any results were looked at.

## A1.1 Per-trade output (every run)
- Trading variants (W2-C, W2-D, W2-E): results/<variant>/per-trade-<block>.csv with variant, block, coin, entry/exit time (UTC epoch and ISO), gross return and net return (Kraken pass/fail row, as charged) on the trade's own size, "Binance.US-like" return (gross - 0.10% RT, REGIME-RULE cost view), net and gross return on equity at entry, scored flag, regime label. The engine trades-<block>.csv stays as before.
- DCA variants (W2-A, W2-B): the same file per X buy: entry = the buy fill, exit = the block-end sale (close of the last 1h bar closing at or before the block end: 2024-01-01 00:00 UTC for Block A, 2026-12-01 00:00 UTC for Block B); gross = P_end / P_X - 1; net = after half the pass/fail RT on each side; the paired g vs M1 is kept beside it. pairs-<block>.csv stays as before.

## A1.2 Market-conditions split (final step; descriptive only)
- REGIME-RULE.md View 1: for coin C on UTC day D, R = close(D-1) / close(D-91) - 1 from Coinbase daily closes with placeholder (zero-volume) bars dropped. Source used here: the locked round-2 snapshot (data-snapshot-10y), which is the hashed copy of raw/history10y named in the rule file. Rising R > +15%, Sideways -15%..+15%, Falling R < -15%, otherwise Unlabeled (counted separately). Each trade or buy takes its own coin's label on its entry day.
- Per variant (train + holdout together, and per block in results.json): n, per-trade mean gross, net (Kraken) and Binance.US-like, win rate after Kraken costs, and for trading variants the regime total (that regime's trades compounded on equity at entry, overlaps ignored, a rough guide). Cells with fewer than 30 trades: "too few to judge". Buckets must sum to the total (checked and printed).
- Output: one chart findings/market-regimes/charts/winter-2_regime_split.png (rows: DCA buys, trading variants; columns Rising / Sideways / Falling; bars before and after fees), and a "Market conditions" block in results.md. View 2 (calendar eras) is not added (the standing rule names the Rising / Sideways / Falling split).
- It NEVER changes a verdict, gate, label or power flag; it is not a p-value and is not used for any choice.

## A1.3 Code and self-test
- New file code/w2_regime.py; run_w2.py writes the per-trade files; final_w2.py writes the split, chart and results.md block; selftest_w2.py adds: regime label rule on a crafted series (first 91 days Unlabeled, +20% Rising, 0% Sideways, -16.7% Falling, placeholder day Unlabeled), split arithmetic (buckets sum to total, n < 30 marked), and end-to-end on a synthetic market (per-trade file present with the required columns for all 10 variants x 2 blocks; buckets sum to the total overall and per block; chart and results.md block written; verdicts identical with and without the split). These files are included in the CODE LOCK (18 files).
