# Data sources (item 9)
- SEC EDGAR submissions JSON for CIK 0001050446 (Strategy Inc) and every 8-K primary document filed 2020-08-01..2026-12-03 (241 8-Ks), fetched 2026-12-03 23:11-23:13 MST by ../2026-12-03-b07-_batch/fetch_edgar.py (User-Agent "the Owner Research [email redacted]"; the contact address in the UA is a placeholder label, not a verified mailbox). acceptanceDateTime treated as UTC (13:00Z = 08:00 ET matches Strategy's Monday pre-market timing).
- Coinbase Exchange public 1h candles BTC-USD 2018-01-01..2026-12-03 23:00 UTC (../2026-12-03-b07-_batch/fetch_prices.py).
- exports_event_list.csv lists every event Monday, acceptance time and entry bar. No Binance data.
