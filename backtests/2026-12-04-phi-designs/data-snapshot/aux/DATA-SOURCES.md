# history10y — shared ten-year candle set (27 coins, 1h + 1d)

Written 2026-12-04 ~13:40 America/Denver (MST, UTC-7) by Crypto Backtester. Standing window (the Owner's rule, relayed by Lead Brain 2026-12-04 13:23 MST): 2017-01-01 00:00 MST .. 2027-01-01 00:00 MST, extended daily; only the Owner changes it.

## Source
- **Coinbase Exchange public candles** (`api.exchange.coinbase.com/products/<SYM>-USD/candles`, keyless GET, 300 bars per call, 0.2 s pause after each call, backoff on 429/5xx). Client: `backtests/lookback-2026/fetch_data.py`; driver: `fetch10.py` (asserts no binance/deribit URL). No Firecrawl, no Binance (global), no Deribit.
- Seeded first from already-fetched Coinbase candles (`raw/history/coinbase`, `backtests/lookback-2026/five-year/data`, `backtests/lookback-2026/data`); only the missing head (back to listing, or 2016-12-01 UTC as a warm-up for the 2017-01-01 start) and tail were fetched. Same source and endpoint throughout.
- Files: `1h/<SYM>.parquet`, `1d/<SYM>.parquet` with columns ts (UTC epoch, bar open), o, h, l, c, v, placeholder. Bars are UTC-aligned (1d = 00:00 UTC). Last hourly bar at fetch: 2026-12-04 19:00 UTC (12:00 MST).
- `MANIFEST.sha256` — sha256 of every parquet and of the csv/json/md files here (`sha256sum -c MANIFEST.sha256`).
- `fetch.log`, `fetch10.out`, `fetch_summary.json` — per-series rows/fetched/errors. **No fetch errors on any of the 54 series.** Nothing got stuck; no help from the Lead Technician needed.

## Start dates (no back-fill)
`coin-start-dates.csv`: each coin's first Coinbase daily and hourly bar and its window entry. BTC, ETH, LTC were listed before 2017 and enter at the window start (2017-01-01 00:00 MST = 07:00 UTC). Everyone else enters at its first real Coinbase bar: BCH 2017-12-20, ETC 2018-08-08, XRP 2019-02-26, XLM 2019-03-14, LINK 2019-06-27, ATOM 2020-01-14, UNI 2020-09-17, FIL 2020-12-09, AAVE 2020-12-15, ADA 2021-03-18, DOGE 2021-06-03, DOT 2021-06-16, SOL 2021-06-17, SHIB 2021-09-09, AVAX 2021-09-30, NEAR 2022-09-01, HBAR 2022-10-13, APT 2022-10-19, SUI 2023-05-18, BONK 2023-12-14, WIF 2024-11-13, PEPE 2024-11-13, POL 2024-09-04, TRUMP 2025-01-21 (all UTC dates).
- **SOL:** Coinbase SOL-USD and Kraken SOLUSD both start 2021-06-17. The Owner OK'd "SOL's real first trading data (~2020)"; that earlier history exists only on venues we are not using (e.g. Binance global), so **SOL before 2021-06-17 is NOT MEASURED**, not back-filled.
- **POL:** Coinbase POL-USD only (from 2024-09-04). MATIC history is NOT spliced in (different ticker/product; excluded as before).

## Gaps and placeholder bars (disclosed, never filled)
- Coinbase returns no missing hourly rows inside each coin's span (`hourly_missing_bars` = 0 for all 27), but it serves **synthetic placeholder bars** (o=h=l=c, v=0) when a market was halted or had no trades. They are flagged `placeholder=True`, listed in `gaps.csv` (488 hourly runs / 23,150 bars; 4 daily runs / 911 bars).
- **Suspensions** (Amendment 5 rule: ≥24 consecutive placeholder 1h bars or ≥2 consecutive 1d bars) are dropped in the engine view `backtests/lookback-2026/ten-year/data/` (`suspensions.csv`), not here:
  - XRP 2021-01-19 19:00 .. 2023-07-13 19:00 UTC (Coinbase XRP suspension; 21,413 + 215 + 91 hourly bars; 904 daily bars). Two isolated real hourly bars inside it (2023-07-01 00:00, 2023-07-10 00:00 UTC) stay, but cannot form a 300-bar S1 history.
  - BCH 2018-11-15 17:00 .. 2018-11-20 21:00 UTC (hash-war halt; 79 + 45 hourly bars; 4 daily bars).
  - ETH 1d 2016-05-21..22 (before the window).
- Shorter placeholder runs (brief exchange-wide outages, e.g. around 2023-03-04 and 2026-05-08, plus thin hours on smaller coins) stay in and are counted. DCA buys on a placeholder bar are skipped and the cash is left undeployed (Amendment 4).
- The earlier five-year run kept the XRP placeholders (0 S1 XRP trades there). Disclosed; that run is not edited.

## Cross-check vs Kraken (`crosscheck10.py` → `crosscheck.csv`, `crosscheck.json`)
Close vs close on identical UTC bar timestamps from 2017-01-01, placeholders excluded, Kraken's still-forming last candle dropped. Kraken sources: the official free OHLCVT archive (already in `raw/history/kraken`: 1d for 24 coins, 1h only for XBTUSD/ETHUSD/SOLUSD) and the Kraken public OHLC API (last ~720 candles). Pairs: BTC→XBTUSD, DOGE→XDGUSD, others <SYM>USD.
- Majors agree closely: median |Δ| BTC 2.7 bps (1d archive, n=3,624), ETH 3.3, SOL 3.0, XRP 2.6, LTC 5.5. Recent API windows: median 0.8–15 bps for all 27 coins.
- Biggest mismatches are early and on thin coins: share of days >100 bps is BTC 2.3%, ETH 2.9%, LTC 4.0%, ETC 8.7% (ETC 1d p99 956 bps, max 4,472 bps on 2021-01-11). Single bad hourly prints exist in 2017 (ETH 1h max 21,963 bps on 2017-03-01 00:00 UTC, BTC 1h max 1,065 bps 2017-05-07). These are venue differences, not corrected.
- Coverage gaps in the cross-check: Kraken hourly archive only for BTC/ETH/SOL, so hourly checks for the other 24 coins cover only the last ~720 hours (API). BONK, WIF, TRUMP, PEPE have no archive file, so they are checked only via the API (last ~720 days 1d / 720 h 1h). Kraken HBARUSD starts 2025-07-10 (n=512 days). Kraken starts later than Coinbase for LINK (2019-09-25), UNI (2020-10-15), AVAX (2021-12-21), SHIB (2021-11-30): earlier Coinbase bars are not cross-checked.
- Full table: `crosscheck.csv` (n, from/to, median/p95/p99/max bps, max_at, share >100 bps, share >500 bps).

## Universe / survivorship
The 27 coins are the 2026 snapshot universe. Coins that died or were delisted between 2017 and 2026 are absent, so early years are survivor-biased (and the S2 rank universe is thin before ~2021). This is disclosed, not corrected.
