# Round 2 plan (DRAFT for Lead Brain review; NOT pre-registered, nothing run)
Drafted 2026-12-04 12:45 MST. Becomes binding only after Lead Brain review + Overseer 3 sanity check, then each variant file is chmod 444 and hashed into PREREG-LOG.md before code runs.

Common: 2022-01-01..latest, 27 coins (Coinbase USD candles in lookback-2026/five-year/data; 4h resampled from 1h, 1w from 1d; Kraken where needed). Train 2022-01-01..2025-06-30, holdout 2025-07-01..latest (run once). Kraken-primary pass/fail cost + 2x hurdle; maker-maker rows = sensitivity only. Slower trading built in: one position per coin, min hold and cooldown fixed per timeframe. Edge bar 100+ holdout trades, t>3, net>0. Holm over the whole round (12 primaries). Baselines: buy-and-hold, random entry (same count/hold), permutation >=1000. Walk-forward inside train. Per-coin reporting. Variants with <100 train trades flagged underpowered before holdout.

1 D. Winter phi coherence (FFT dominant-cycle ratios near 1.618): W-4h, W-1d, W-1w.
2 Fib 61.8% retrace bounce, long-only, swing def1 fixed: F-4h, F-1d, F-1w.
3 Pulse (volume/range burst from candles; trade-level Hawkes descriptive only on Kraken trades): P-4h entry, P-1d entry, P-veto on fleet S1 entries. Entry variants need confirmation vs earlier veto-only rule.
4 Who's buying: B1 Kraken taker buy/sell imbalance (public trades, majors, as far back as paced pulls reach); B2 CoinMetrics community on-chain activity/large-transfer growth if free tier has it, else not measured; B3 MELT Solana early-wallet/smart-money negative filter (DEX 2%/side floor).
