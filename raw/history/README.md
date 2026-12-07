# Crypto historical market-data archive

Built 2026-12-04 00:05:40 MST. Path: `<brain-root>/raw/history`.

This folder holds daily (and, for BTC/ETH/SOL, hourly) OHLCV from public, keyless sources, plus the alternative.me Fear & Greed history. Coin Metrics reference prices/market caps that used to live in `coinmetrics/` were quarantined under Lead Brain ruling R3 on 2026-12-04 to `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/history/coinmetrics/` and are not to be used in any cost or verdict. It is a research archive only. **No backtests were run on it.**

Resume / top-up later:

```bash
<brain-root>/backtests/.venv/bin/python <brain-root>/raw/history/fetch_history.py
```

## Sources

- **Coinbase Exchange** public candles (`api.exchange.coinbase.com/products/<pair>/candles`), 300 candles per call, paginated. As far back as each USD book goes.
- **Kraken** official published OHLCVT historical CSVs (`assets.kraken.com/marketing/institutions/Kraken_OHLCVT_Full.zip.partXX`, range-extracted) plus the public OHLC API for the most recent ~720 candles. The public OHLC API alone cannot cover full multi-year history.
- **Coin Metrics community API** (`PriceUSD`, `CapMrktCurUSD`, daily) — QUARANTINED 2026-12-04 under Lead Brain ruling R3 (`decisions/2026-12-04-1110-lead-brain-rulings.md`). Files moved to `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/history/coinmetrics/`. Not fetched on a plain run of `fetch_history.py`. The vintage puller is stopped; its output is at `quarantine/2026-12-04-coinmetrics/raw/coinmetrics-vintages/`.
- **alternative.me** Fear & Greed Index API (`limit=0`). Crypto Fear & Greed Index data from alternative.me (https://alternative.me/crypto/fear-and-greed-index/).
- **Not used:** Binance.com, data.binance.vision, GeckoTerminal, or any site whose terms forbid automated collection.

## Coins

Primary: BTC, ETH, SOL. Other major USD markets: XRP, DOGE, ADA, AVAX, LINK, DOT, LTC, BCH, POL, UNI, ATOM, XLM, AAVE, NEAR, SHIB, APT, SUI, FIL, ETC, HBAR. MATIC is stored as historical context (Coinbase status: delisted; POL is the successor). DOGE is `XDGUSD` on Kraken.

## Coverage

### Coinbase daily

| Pair | Rows | First (UTC) | Last (UTC) | Gaps (missing bars) | Size |
|---|---:|---|---|---:|---:|
| AAVE-USD | 2,180 | 2020-12-15 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 113,494 |
| ADA-USD | 2,087 | 2021-03-18 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 113,672 |
| APT-USD | 1,507 | 2022-10-19 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 72,916 |
| ATOM-USD | 2,516 | 2020-01-14 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 127,113 |
| AVAX-USD | 1,891 | 2021-09-30 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 92,966 |
| BCH-USD | 3,271 | 2017-12-20 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 168,279 |
| BTC-USD | 4,155 | 2015-07-20 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 227,214 |
| DOGE-USD | 2,010 | 2021-06-03 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 119,088 |
| DOT-USD | 1,997 | 2021-06-16 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 104,135 |
| ETC-USD | 3,040 | 2018-08-08 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 145,489 |
| ETH-USD | 3,852 | 2016-05-18 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 199,983 |
| FIL-USD | 2,186 | 2020-12-09 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 115,126 |
| HBAR-USD | 1,513 | 2022-10-13 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 95,847 |
| LINK-USD | 2,717 | 2019-06-27 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 153,452 |
| LTC-USD | 3,761 | 2016-08-17 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 183,614 |
| MATIC-USD | 2,094 | 2021-03-11 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 99,074 |
| NEAR-USD | 1,555 | 2022-09-01 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 79,392 |
| POL-USD | 821 | 2024-09-04 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 49,773 |
| SHIB-USD | 1,912 | 2021-09-09 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 104,612 |
| SOL-USD | 1,996 | 2021-06-17 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 102,765 |
| SUI-USD | 1,296 | 2023-05-18 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 75,323 |
| UNI-USD | 2,269 | 2020-09-17 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 129,320 |
| XLM-USD | 2,822 | 2019-03-14 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 181,055 |
| XRP-USD | 2,838 | 2019-02-26 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 126,997 |

### Coinbase hourly (BTC, ETH, SOL)

| Pair | Rows | First (UTC) | Last (UTC) | Gaps (missing bars) | Size |
|---|---:|---|---|---:|---:|
| BTC-USD | 99,727 | 2015-07-20 00:00:00 | 2026-12-04 06:00:00 | 0 (0) | 5,229,133 |
| ETH-USD | 92,455 | 2016-05-18 00:00:00 | 2026-12-04 06:00:00 | 0 (0) | 4,372,541 |
| SOL-USD | 48,295 | 2021-06-01 00:00:00 | 2026-12-04 06:00:00 | 0 (0) | 1,927,101 |

### Kraken daily

| Pair | Rows | First (UTC) | Last (UTC) | Gaps (missing bars) | Size |
|---|---:|---|---|---:|---:|
| AAVEUSD | 2,180 | 2020-12-15 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 122,990 |
| ADAUSD | 2,989 | 2018-09-28 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 211,163 |
| APTUSD | 1,507 | 2022-10-19 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 99,615 |
| ATOMUSD | 2,783 | 2019-04-22 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 173,560 |
| AVAXUSD | 1,809 | 2021-12-21 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 98,587 |
| BCHUSD | 3,412 | 2017-08-01 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 187,783 |
| DOTUSD | 2,299 | 2020-08-18 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 147,233 |
| ETCUSD | 3,781 | 2016-07-27 00:00:00 | 2026-12-03 00:00:00 | 1 (1) | 212,766 |
| ETHUSD | 4,131 | 2015-08-07 00:00:00 | 2026-12-03 00:00:00 | 5 (6) | 243,900 |
| FILUSD | 2,241 | 2020-10-15 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 125,848 |
| HBARUSD | 512 | 2025-07-10 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 40,238 |
| LINKUSD | 2,627 | 2019-09-25 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 184,399 |
| LTCUSD | 4,602 | 2013-10-24 00:00:00 | 2026-12-03 00:00:00 | 88 (187) | 257,078 |
| MATICUSD | 1,415 | 2021-05-17 00:00:00 | 2025-03-31 00:00:00 | 0 (0) | 90,376 |
| NEARUSD | 1,632 | 2022-06-16 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 93,376 |
| POLUSD | 997 | 2023-12-21 00:00:00 | 2026-12-03 00:00:00 | 36 (82) | 70,660 |
| SHIBUSD | 1,830 | 2021-11-30 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 111,058 |
| SOLUSD | 1,996 | 2021-06-17 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 113,546 |
| SUIUSD | 1,311 | 2023-05-03 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 85,699 |
| UNIUSD | 2,241 | 2020-10-15 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 128,430 |
| XBTUSD | 4,795 | 2013-10-06 00:00:00 | 2026-12-03 00:00:00 | 11 (12) | 287,669 |
| XDGUSD | 2,542 | 2019-12-19 00:00:00 | 2026-12-03 00:00:00 | 0 (0) | 180,691 |
| XLMUSD | 3,427 | 2017-01-17 00:00:00 | 2026-12-03 00:00:00 | 4 (181) | 237,842 |
| XRPUSD | 3,486 | 2017-05-18 00:00:00 | 2026-12-03 00:00:00 | 1 (1) | 231,374 |

### Kraken hourly (BTC, ETH, SOL)

| Pair | Rows | First (UTC) | Last (UTC) | Gaps (missing bars) | Size |
|---|---:|---|---|---:|---:|
| ETHUSD | 94,964 | 2015-08-07 14:00:00 | 2026-12-04 06:00:00 | 849 (4,317) | 4,844,981 |
| SOLUSD | 47,041 | 2021-06-17 15:00:00 | 2026-12-04 06:00:00 | 14 (855) | 1,951,839 |
| XBTUSD | 103,656 | 2013-10-06 21:00:00 | 2026-12-04 06:00:00 | 3261 (11,698) | 5,477,299 |

Kraken hourly combines the official archive through 2026-09-30 23:00 UTC with the public OHLC API's most recent ~720 hours. The month-plus window between those two segments (roughly 2026-10-01 through early 2026-11) is a recorded gap and is not forward-filled. Additional hourly 'missing bars,' especially on BTC and ETH in the early years, are hours with no trades in the official archive. Daily series do not have the 2026 join hole, because 720 daily API candles comfortably cover the post-archive period. Kraken's MATICUSD book ends 2025-03-31 (pair retired; use POLUSD after that). Kraken HBARUSD only starts 2025-07-10; Coinbase HBAR-USD goes back to 2022-10-13.

### Coin Metrics daily (PriceUSD, CapMrktCurUSD)

**Quarantined 2026-12-04 under Lead Brain ruling R3.** These files are no longer in this folder. They live at `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/history/coinmetrics/`. The table below is the historical inventory from the 00:05 MST build and is not to be used in any cost or verdict.

| Pair | Rows | First (UTC) | Last (UTC) | Gaps (missing bars) | Size |
|---|---:|---|---|---:|---:|
| coverage_cap_daily | 5,983 | 2010-07-18 | 2026-12-03 | 0 (0) | 200,939 |
| aave | 2,246 | 2020-10-10 | 2026-12-03 | 0 (0) | 78,153 |
| ada | 3,290 | 2017-12-01 | 2026-12-03 | 0 (0) | 112,698 |
| apt | 1,513 | 2022-10-13 | 2026-12-03 | 0 (0) | 38,876 |
| atom | 2,782 | 2019-04-23 | 2026-12-03 | 0 (0) | 69,334 |
| avax | 2,263 | 2020-09-23 | 2026-12-03 | 0 (0) | 57,107 |
| bch | 3,412 | 2017-08-01 | 2026-12-03 | 0 (0) | 116,711 |
| btc | 5,983 | 2010-07-18 | 2026-12-03 | 0 (0) | 204,720 |
| dai | 2,571 | 2019-11-20 | 2026-12-03 | 0 (0) | 88,930 |
| doge | 4,698 | 2014-01-23 | 2026-12-03 | 0 (0) | 161,602 |
| dot | 2,297 | 2020-08-20 | 2026-12-03 | 0 (0) | 64,080 |
| etc | 3,784 | 2016-07-25 | 2026-12-03 | 0 (0) | 128,984 |
| eth | 4,136 | 2015-08-08 | 2026-12-03 | 0 (0) | 142,442 |
| fil | 2,240 | 2020-10-16 | 2026-12-03 | 0 (0) | 56,555 |
| hbar | 2,634 | 2019-09-18 | 2026-12-03 | 0 (0) | 65,855 |
| link | 3,353 | 2017-09-29 | 2026-12-03 | 0 (0) | 114,769 |
| ltc | 4,995 | 2013-04-01 | 2026-12-03 | 0 (0) | 171,702 |
| matic | 2,315 | 2019-06-22 | 2025-10-22 | 0 (0) | 58,287 |
| near | 2,241 | 2020-10-15 | 2026-12-03 | 0 (0) | 56,615 |
| pol | 1,136 | 2023-10-25 | 2026-12-03 | 0 (0) | 30,149 |
| shib | 2,033 | 2021-05-11 | 2026-12-03 | 0 (0) | 50,962 |
| sol | 2,429 | 2020-04-10 | 2026-12-03 | 0 (0) | 61,014 |
| sui | 1,205 | 2023-08-17 | 2026-12-03 | 0 (0) | 31,752 |
| uni | 2,268 | 2020-09-18 | 2026-12-03 | 0 (0) | 78,889 |
| usdc | 2,989 | 2018-09-28 | 2026-12-03 | 0 (0) | 102,705 |
| usdt | 4,442 | 2014-10-06 | 2026-12-03 | 0 (0) | 152,992 |
| xlm | 4,083 | 2015-09-30 | 2026-12-03 | 0 (0) | 138,886 |
| xrp | 4,494 | 2014-08-15 | 2026-12-03 | 0 (0) | 154,716 |

`coverage_cap_daily` sums `CapMrktCurUSD` across the selected coins plus USDT, USDC and DAI. It is a **coverage sum**, not official total crypto market cap, and `btc_share_of_coverage` is not official BTC dominance. Coin Metrics community does not serve `CapMrktCurUSD` for SOL; that file is `PriceUSD` only.

### Fear & Greed

| Pair | Rows | First (UTC) | Last (UTC) | Gaps (missing bars) | Size |
|---|---:|---|---|---:|---:|
| fear_greed_daily | 3,224 | 2018-02-01 00:00:00 | 2026-12-03 00:00:00 | 2 (4) | 77,713 |

Crypto Fear & Greed Index data from alternative.me (https://alternative.me/crypto/fear-and-greed-index/).

## BTC daily close cross-check (Coinbase vs Kraken)

- Overlap: 4,155 days, 2015-07-20 → 2026-12-03.
- Median absolute difference: **$5.04** (median 3.25 bps; p95 77.22 bps; max $4122.64).
- A non-zero difference is expected: these are two venues' official daily closes, not a single tape.
- Largest absolute differences: 2026-11-13 (Coinbase $64,113.26 vs Kraken $68,235.90, $4,122.64 / 623 bps); 2017-12-07 (Coinbase $17,390.01 vs Kraken $15,899.00, $1,491.01 / 896 bps); 2017-12-12 (Coinbase $17,730.12 vs Kraken $16,889.30, $840.82 / 486 bps).
- On 2026-11-13 Coinbase's daily close equals its session low ($64,113) while Kraken closed $68,236; Coinbase's next open ($68,236.54) matches the Kraken close. Dec 2017 differences are from the 2017 blow-off, when venue prints often diverged.

## Already on disk (not re-downloaded)

- Coinbase BTC/ETH/SOL daily and hourly already fetched for other research (`raw/research/batch-04-phi-test/data/`) were imported, then topped up to the last closed bar.
- Kraken official archive CSVs already extracted for XBTUSD, ETHUSD and SOLUSD (`backtests/_shared/kraken_ohlc/archive_*.csv`) were reused.
- Coin Metrics flow/supply vintages were quarantined 2026-12-04 under R3 to `quarantine/2026-12-04-coinmetrics/raw/coinmetrics-vintages/`.
- Workspace-root `crypto_5y_coinbase.json` only covers 2021-11-05 → 2026-11-06 for three coins and was not copied; the Coinbase series here go back to each book's listing date and through the last closed session.

## Files

- `coinbase/<1d|1h>/<PAIR>.parquet` — venue OHLCV, bar-open Unix timestamp (UTC), no gap fill.
- `kraken/<1d|1h>/<PAIR>.parquet` — same schema; Kraken pair names (`XBTUSD`, `XDGUSD`, …).
- Coin Metrics parquets (quarantined 2026-12-04, R3): `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/history/coinmetrics/daily/<asset>.parquet` and `.../coverage_cap_daily.parquet`.
- `alternative_me/fear_greed_daily.parquet` plus `ATTRIBUTION.txt`.
- `overview.png` — phone-friendly log-scale daily closes for BTC, ETH and SOL.
- `manifest.json` — per-file first/last timestamp, rows, gaps, sha256.
- `fetch_history.py` — this builder; safe to re-run.

Totals: 83 parquet files, 694,008 rows, 33,387,611 bytes of parquet.

