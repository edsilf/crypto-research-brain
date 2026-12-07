# ccxt

Unified crypto-exchange library (spot and more). Not imported in team scripts yet; included as a core tool for research market data across venues.

- **Version checked:** 4.5.96 (PyPI and README CDN pin, 2026-12-06). Repo: https://github.com/ccxt/ccxt. Manual: https://github.com/ccxt/ccxt/wiki/Manual (fetched 2026-12-06). Date: 2026-12-06.
- **Install:** `pip install ccxt` then `import ccxt`. Async: `import ccxt.async_support as ccxt` (README; Python 3.7.0+ stated there; PyPI metadata also said `>=3.10` on 2026-12-06).

**Research calls** (Manual; Python names are snake_case):

- `exchange.fetch_ticker(symbol, params={})` — e.g. `'BTC/USDT'`. Ticker `timestamp` is milliseconds.
- `exchange.fetch_ohlcv(symbol, timeframe='1m', since=None, limit=None, params={})` — candles are `[ms_timestamp, open, high, low, close, volume]`, oldest first. `since` is milliseconds. Check `exchange.has['fetchOHLCV']` and `exchange.timeframes`.
- `exchange.fetch_trades(symbol, since=None, limit=None, params={})` — trade `timestamp` is milliseconds; list is chronological.
- `exchange.fetch_order_book(symbol, limit=None, params={})`
- `exchange.load_markets()` before iterating `exchange.markets`. Unified timestamps are integers in **milliseconds** unless a page says otherwise.

**Gotchas / off-limits:** `enableRateLimit` is true by default; leaving it on is required unless you implement your own limiter (Manual). `rateLimit` is milliseconds between requests (a safe default, often conservative). `fetchTickers()` with no symbols is usually strictly rate-limited. `create_order(symbol, type, side, amount, price, params)`, `create_limit_buy_order`, `withdraw`, `fetch_balance` and other private methods are **off-limits without the Owner's approval**. Pagination: pass `since` in milliseconds and walk the last timestamp + 1.

**Don't guess** timestamp units (not seconds) or symbol format — use unified `'BTC/USDT'` style and the Manual.
