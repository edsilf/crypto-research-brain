# Requests

HTTP library. The team uses it to pull public market and research pages (Kraken, Coinbase Exchange public endpoints, EDGAR, and similar).

- **Version checked:** 2.34.2 (installed on the box). Docs: [Requests](https://requests.readthedocs.io/). Repo: https://github.com/psf/requests. Date: 2026-12-06.
- **Install:** `python -m pip install requests` (README). Officially supports Python 3.10+.

**Calls the team actually uses** (docs / 2.34.2 docstrings):

- `requests.get(url, params=None, **kwargs) -> Response`
- `requests.post(url, data=None, json=None, **kwargs) -> Response` (documented on the Main Interface page; used rarely in team code)
- `requests.Session()` then `session.get(url, params=None, **kwargs)` / `session.post(...)` — reuse one session for many calls
- `requests.RequestException` — base for the library's exceptions (`ConnectionError`, `HTTPError`, `Timeout`, `TooManyRedirects`, …)

Keyword arguments accepted by `request()` (and therefore get/post) include `headers`, `cookies`, `auth`, `timeout`, `allow_redirects`, `proxies`, `verify`, `stream`, `cert`. See the [quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) rather than inventing others.

**Gotchas:** If you omit `timeout`, "requests do not time out" and can hang forever (quickstart). `timeout` is idle-socket time, not a total-download cap. Always pass `timeout=`. Call `Response.raise_for_status()` if you need HTTP errors raised. This is not a trading SDK; do not send exchange orders with it unless the Owner has approved that exact live call.

**Don't guess** timeouts, auth, or pagination — set `timeout`, and read the remote API's own docs for query params and rate limits.
