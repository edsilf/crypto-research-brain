# Amendment 5: ten-year window for S1, S2, V1–V6 and buy-and-hold. Hindsight lookback, NOT a gate pass.
Written 2026-12-04 13:32 MST (America/Denver), BEFORE any ten-year strategy or B&H simulation (the dataset was still being fetched; no ten-year outcome had been computed). chmod 444; sha256 in backtests/PREREG-LOG.md.
Authority: The Owner, standing rule relayed by Lead Brain 2026-12-04 13:23 MST (agent-relayed); RULES.md (ten-year rule), parameters.md 13:22 (t240u), decisions.md 13:22 and 13:25 (t135u). Only the Owner changes the window.
Builds on, does not edit: PLAN-2026-12-04-1140-lookback.md (3022c7f2…4c9), AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md (4aecc922…173), fee-aware/PLAN-2026-12-04-1205-fee-aware.md (1ae3c6fc…bff7), five-year/AMENDMENT-2026-12-04-1200-FIVE-YEAR-WINDOW.md (7a811e33…4c30), benchmarks/PLAN-2026-12-04-1230-BH-FEE-V4.md (39696b4a…4d52). The earlier results are kept unchanged.
PAPER / BACKTEST ONLY. No Firecrawl, no Binance, no Deribit (options NOT MEASURED). Free public sources only.

## Contamination disclosure (read first)
S1, S2 and V1–V6 were chosen after seeing 2025-12 to 2026-12, and all eight were run and inspected on 2022-01-01 to 2026-12-04 (five-year results). The new block B (2024-01-01 onward) is entirely inside seen data, so it is CONTAMINATED. Block A (2017-01-01 to 2024-01-01) contains the seen 2022–2023 period. The only unseen span is 2017-01-01 to 2022-01-01, reported as a fresh $1,000 "pre2022_unseen" line, which is the least-contaminated evidence. It is still not clean: the universe is a 2026 snapshot, the rules came from earlier work, and few coins existed then. V1/V6 short-only choices are holdout-informed. Nothing is retuned: every setting is the frozen one.

## Window and split (fixed)
- Run window: 2017-01-01 00:00 MST to the latest complete America/Denver day; cap 2027-01-01 00:00 MST; INTERIM until the cap.
- Split: **2024-01-01 10:00 MST = 2024-01-01 17:00 UTC (unix 1704128400)**, i.e. 70% of the full ten-year span to the cap, rounded to the hour. Fixed; it does not move as data extends.
- Reported slices: ten-year continuous book ($1,000 at 2017-01-01); y2022_2027 as both a slice of the continuous book and a fresh $1,000 book (to compare with the five-year results); y2026 fresh $1,000; dec2025_onward fresh; calendar years 2017–2026 fresh $1,000; pre2022_unseen fresh; block_A and block_B fresh $1,000.

## Strategies (n_trials = 8) and tests
S1 combined, S2 J1K1 + 2×ATR14 stop, V1–V6 exactly as frozen (lookback.py code path; V5 anchor 2025-12-07 UTC, absolute, extended back in two-week steps).
Gate check per block (pf, fresh $1,000): n ≥ 100 AND t > 3 AND net > 0 AND Holm p < 0.05 AND pf2x net > 0. Holm families over the 8: block B (gate family, contaminated); block A; pre2022_unseen (least contaminated); full window (context). One-sided Student-t on per-trade net return on equity at entry.
Risk unchanged: $1,000; 0.5% risk from stop; 1× gross; max 5 open; 2% daily loss stop; $10 min notional; S1 min R:R 1.5.

## Buy-and-hold benchmarks (C3 in DCA reports)
Lump-sum $1,000, one Kraken taker buy at the OPEN of the first 1h bar at or after the effective start, one taker sell at the CLOSE of the last 1h bar closing at or before end. BTC and ETH from 2017-01-01. SOL from its first full America/Denver day after the first Coinbase SOL-USD hourly bar (2021-06-17 on Coinbase and Kraken; SOL's earlier trading around 2020 is only on venues we do not use, so it is not measured, and no history is made up). The basket BTC/ETH/SOL 1/3 each starts on the SOL start, labelled. The basket BTC/ETH-only 1/2 each starts 2017-01-01. Same windows as above. Net $, max DD, Sharpe (same daily method) are shown side by side with S1, S2, V5.

## Universe and data
- Frozen 27 coins (MATIC not added). Each coin enters when its Coinbase USD history starts (raw/history10y/coin-start-dates.csv), with no back-fill. S1 needs 300 contiguous 1h bars; S2 needs 365 daily bars and at least 10 eligible names in the top 20 by 30-day quote volume. In the early years few of the 27 coins exist (2017: BTC, ETH, LTC; BCH from 2017-12), so S2 will not rank until enough names qualify. Weeks without a ranking are reported, not filled. SURVIVORSHIP is much heavier than in the five-year run: the universe is a 2026 snapshot.
- Data: raw/history10y (Coinbase Exchange public candles; Kraken official OHLCVT files and the public OHLC only as a cross-check). Engine view = the same data with SUSPENSIONS removed: a run of ≥ 24 consecutive flat zero-volume placeholder hourly bars, or ≥ 2 consecutive placeholder daily bars, is treated as the coin not trading (for example XRP 2021-01-20 to 2023-07-12). Shorter placeholder bars are kept as served (they are no-trade hours) and counted. The earlier five-year run kept the XRP placeholders; that is disclosed and not edited.
- Costs: Kraken-primary taker MAIN (COST-RULE 2326; 2026-12-03 spread proxy applied to all ten years; fee-only lower bound where not measured; historical Kraken fees and spreads not modelled, including years before Kraken listed a coin). Maker 0.80% RT + spread is SENSITIVITY; pf2x hurdle; gross.
- R1 paused intervals: as before (none inside the window yet).

## Outputs (ten-year/)
results.json, results.md, charts/<strategy>.png and charts/overlay.png (with B&H lines), outputs/*_trades.csv and *_daily.csv, per-coin tables with start dates, bh_results.json; LEDGER row; DATA-INDEX entry. Wired into update.py, which the daily loop re-reads on every run.
