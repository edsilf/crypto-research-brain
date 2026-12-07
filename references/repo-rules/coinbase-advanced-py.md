# coinbase-advanced-py

Official Coinbase Advanced Trade Python SDK (`coinbase.rest.RESTClient`). The team has not imported it yet; current scripts call the public Exchange HTTP API via Requests. This rule is for when the team uses the SDK.

- **Version checked:** GitHub default branch is `v2.0.0rc1` (commit 338a4e3, 2026-10-19). PyPI stable is 1.8.4 (2026-12-06). Signatures below are from the 2.0.0rc1 source and README. Repo: https://github.com/coinbase/coinbase-advanced-py. Docs: https://coinbase.github.io/coinbase-advanced-py/. Date: 2026-12-06.
- **Install:** `pip3 install coinbase-advanced-py` (stable 1.8.4). Pre-release: `pip install --pre coinbase-advanced-py`. Python 3.10+ required for 2.x (README/changelog).

**Research calls** (2.0.0rc1 source / README):

- `RESTClient(api_key=None, api_secret=None, key_file=None, base_url="https://api.coinbase.com", timeout=None, verbose=False, rate_limit_headers=False)` — key/secret default from `COINBASE_API_KEY` / `COINBASE_API_SECRET`.
- `get_candles(product_id: str, start: str, end: str, granularity: str, limit: Optional[int]=None, **kwargs)` — GET product candles. `start`/`end`/`granularity` allowed values are not spelled out in the SDK docstring (it points to the [Get Product Candles](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/products/get-product-candles) API page).
- `get_product(product_id: str, get_tradability_status: Optional[bool]=False, **kwargs)`
- `get_product_book(product_id: str, limit: Optional[int]=None, aggregation_price_increment: Optional[str]=None, **kwargs)`
- `get_market_trades(product_id: str, limit: int, start: Optional[str]=None, end: Optional[str]=None, **kwargs)` — `limit` is required.

**Gotchas / off-limits:** CDP API keys (Ed25519 recommended). Do not put secrets in code (README). `create_order`, `market_order_buy` / `market_order_sell`, and other order methods are **off-limits without the Owner's approval**. `rate_limit_headers=True` exposes rate-limit headers; exact numeric limits are not in the README (see Coinbase API docs). Public Exchange candles the team already uses are a different host (`api.exchange.coinbase.com`), not this SDK.

**Don't guess** `granularity` strings or `start`/`end` units — read the Coinbase API page linked from the method docstring.
