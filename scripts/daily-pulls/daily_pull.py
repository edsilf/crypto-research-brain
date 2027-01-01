#!/usr/bin/env python3
"""Daily free, keyless crypto data pull.

Public REST only (curl-equivalent urllib). No AI, no bot turn, no keys,
no sign-in, no trading, and no messages. Never Deribit, never global Binance.

Output: <brain-root>/raw/research/daily/YYYY-MM-DD/ (America/Denver date)
One JSON file per source, plus manifest.md. Appends a single backlog line.
If 3 or more sources fail, also writes FAILURES.md. Does not contact anyone.

Idempotent: if the day's .complete marker exists, exit 0 without refetching
unless --force is passed.
"""
from __future__ import annotations

import argparse
import hashlib
import html.parser
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

DENVER = ZoneInfo("America/Denver")
UTC = timezone.utc

ROOT = Path(__file__).resolve().parents[2]
OUT_ROOT = ROOT / "raw" / "research" / "daily"
BACKLOG = ROOT / "raw" / "research" / "researcher-backlog.md"
SCRIPT_DIR = Path(__file__).resolve().parent

UA = "crypto-research-daily-pull/1.0 (personal research; keyless public REST; no trading)"
TIMEOUT = 60
SLEEP_BETWEEN_SOURCES = 1.5
SLEEP_BETWEEN_CALLS = 0.8
MAX_RETRIES = 2

FNG_ATTR = (
    "Crypto Fear & Greed Index data from alternative.me "
    "(https://alternative.me/crypto/fear-and-greed-index/)"
)

# Hard bans: the script must never request these hosts.
BANNED_HOST_SUBSTR = (
    "api.binance.com",
    "data.binance.vision",
    "binance.com/api",
    "deribit.com",
    "www.deribit.com",
    "www.binance.com",
)

CHALLENGE_HINTS = (
    "just a moment",
    "cf-challenge",
    "cf-browser-verification",
    "/cdn-cgi/challenge",
    "checking your browser",
    "enable javascript and cookies",
    "attention required | cloudflare",
    "verify you are human",
    "access denied",
    "unfortunately, you have been blocked",
    "captcha-delivery",
    "why have i been blocked",
)


@dataclass
class Result:
    source: str
    url: str
    fetched_at_utc: str
    status: str  # OK | failed
    sha256: str = ""
    filename: str = ""
    error: str = ""
    http_status: int | None = None
    bytes: int = 0
    notes: str = ""


def now_utc() -> datetime:
    return datetime.now(UTC)


def now_denver() -> datetime:
    return datetime.now(DENVER)


def iso(dt: datetime) -> str:
    return dt.isoformat()


def denver_date() -> str:
    return now_denver().strftime("%Y-%m-%d")


def check_url_allowed(url: str) -> None:
    lowered = url.lower()
    # Binance.US is allowed; global Binance is not.
    if "binance.us" in lowered:
        return
    for banned in BANNED_HOST_SUBSTR:
        if banned in lowered:
            raise RuntimeError(f"refusing banned host in URL: {url}")


def http_get(url: str, timeout: int = TIMEOUT, accept: str | None = None) -> tuple[int, bytes, str, dict[str, str]]:
    """GET url. Returns (status, body, final_url, headers). Raises on network failure after retries.

    429/5xx are retried. 4xx (other than 429) are returned, not raised.
    """
    check_url_allowed(url)
    headers = {"User-Agent": UA, "Accept": accept or "*/*"}
    last_err: Exception | None = None
    for attempt in range(1, MAX_RETRIES + 2):
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read()
                hdrs = {k.lower(): v for k, v in resp.headers.items()}
                return int(resp.status), body, resp.geturl(), hdrs
        except urllib.error.HTTPError as e:
            body = e.read() if e.fp is not None else b""
            hdrs = {k.lower(): v for k, v in (e.headers.items() if e.headers else [])}
            if e.code in (429, 500, 502, 503, 504) and attempt <= MAX_RETRIES:
                time.sleep(min(30, 2 ** attempt * 2))
                last_err = e
                continue
            return int(e.code), body, url, hdrs
        except Exception as e:  # timeout, DNS, SSL
            last_err = e
            if attempt <= MAX_RETRIES:
                time.sleep(min(30, 2 ** attempt * 2))
                continue
            raise
    raise last_err or RuntimeError(f"GET failed: {url}")


def looks_like_challenge(status: int, body: bytes, headers: dict[str, str] | None = None) -> str | None:
    if status in (401, 403, 429, 503) and status != 200:
        # 429/503 might be rate limit rather than a bot wall; still a failure for this source
        # but not necessarily a challenge. Caller decides. We only flag obvious challenge pages.
        pass
    text = body[:80000].decode("utf-8", errors="replace").lower()
    server = ((headers or {}).get("server") or "").lower()
    if status in (401, 403) and ("cloudflare" in server or "cf-ray" in (headers or {})):
        return f"HTTP {status} Cloudflare/challenge response"
    hits = [h for h in CHALLENGE_HINTS if h in text]
    # A real Farside page also might not contain these. Require a hit and
    # no obvious content markers, or a classic CF interstitial.
    if hits:
        content_markers = ("farside investors", "ibit", "fear & greed", "stablecoin")
        if not any(m in text for m in content_markers):
            return "challenge/block page: " + ", ".join(hits[:3])
        # If both challenge hints and content markers appear, still treat as
        # challenge when the classic CF interstitial phrases are present.
        hard = ("just a moment", "checking your browser", "cf-challenge", "verify you are human")
        if any(h in hits for h in hard):
            return "challenge/block page: " + ", ".join(hits[:3])
    return None


def write_json(path: Path, obj: Any) -> tuple[int, str]:
    raw = json.dumps(obj, ensure_ascii=False, indent=2, default=str)
    if not raw.endswith("\n"):
        raw += "\n"
    data = raw.encode("utf-8")
    path.write_bytes(data)
    return len(data), hashlib.sha256(data).hexdigest()


def wrap_ok(source: str, url: str, filename: str, out_dir: Path, payload: dict, notes: str = "") -> Result:
    fetched = iso(now_utc())
    path = out_dir / filename
    nbytes, digest = write_json(path, payload)
    return Result(
        source=source,
        url=url,
        fetched_at_utc=fetched,
        status="OK",
        sha256=digest,
        filename=filename,
        bytes=nbytes,
        notes=notes,
        http_status=200,
    )


def wrap_fail(source: str, url: str, error: str, http_status: int | None = None, fetched: str | None = None) -> Result:
    return Result(
        source=source,
        url=url,
        fetched_at_utc=fetched or iso(now_utc()),
        status="failed",
        error=error,
        http_status=http_status,
    )


def load_json(body: bytes) -> Any:
    return json.loads(body.decode("utf-8"))


# ---------------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------------

def fetch_fng(out_dir: Path) -> Result:
    source = "alternative.me Fear & Greed"
    url = "https://api.alternative.me/fng/?limit=2&format=json"
    status, body, final, hdrs = http_get(url, accept="application/json")
    if status != 200:
        return wrap_fail(source, url, f"HTTP {status}", status)
    challenge = looks_like_challenge(status, body, hdrs)
    if challenge:
        return wrap_fail(source, url, challenge, status)
    try:
        data = load_json(body)
    except Exception as e:
        return wrap_fail(source, url, f"invalid JSON: {e}", status)
    rows = data.get("data") if isinstance(data, dict) else None
    if not isinstance(rows, list) or not rows:
        return wrap_fail(source, url, "JSON missing data rows", status)
    payload = {
        "source": source,
        "url": final or url,
        "fetched_at_utc": iso(now_utc()),
        "attribution": FNG_ATTR,
        "response": data,
    }
    return wrap_ok(source, url, "alternative-me-fng.json", out_dir, payload, notes=f"{len(rows)} daily values")


def fetch_defillama(out_dir: Path) -> Result:
    source = "DefiLlama total stablecoin supply"
    url = "https://stablecoins.llama.fi/stablecoincharts/all"
    status, body, final, hdrs = http_get(url, accept="application/json")
    if status != 200:
        return wrap_fail(source, url, f"HTTP {status}", status)
    challenge = looks_like_challenge(status, body, hdrs)
    if challenge:
        return wrap_fail(source, url, challenge, status)
    try:
        data = load_json(body)
    except Exception as e:
        return wrap_fail(source, url, f"invalid JSON: {e}", status)
    n = len(data) if isinstance(data, list) else (len(data.keys()) if isinstance(data, dict) else 0)
    if n == 0:
        return wrap_fail(source, url, "empty JSON body", status)
    payload = {
        "source": source,
        "url": final or url,
        "fetched_at_utc": iso(now_utc()),
        "description": "DefiLlama all-chains stablecoin supply chart (stablecoins.llama.fi)",
        "response": data,
    }
    return wrap_ok(source, url, "defillama-stablecoins.json", out_dir, payload, notes=f"{n} top-level items")


def _cm_community_1d_metrics(asset: str) -> list[str]:
    url = f"https://community-api.coinmetrics.io/v4/catalog-v2/asset-metrics?assets={urllib.parse.quote(asset)}"
    status, body, _, _ = http_get(url, accept="application/json")
    if status != 200:
        raise RuntimeError(f"catalog HTTP {status}")
    data = load_json(body)
    items = data.get("data") if isinstance(data, dict) else data
    metrics: list[str] = []
    for item in items or []:
        if str(item.get("asset", "")).lower() != asset.lower():
            continue
        for m in item.get("metrics") or []:
            name = m.get("metric")
            for freq in m.get("frequencies") or []:
                if freq.get("frequency") == "1d" and freq.get("community") is True:
                    if name:
                        metrics.append(name)
                    break
    # stable unique order
    seen = set()
    out = []
    for name in metrics:
        if name not in seen:
            seen.add(name)
            out.append(name)
    return out


def _cm_timeseries(asset: str, metrics: list[str], start: str) -> list[dict]:
    rows: list[dict] = []
    # Batch to keep URLs short and isolate a single bad metric.
    batch_size = 12
    failed_metrics: list[str] = []
    for i in range(0, len(metrics), batch_size):
        batch = metrics[i : i + batch_size]
        time.sleep(SLEEP_BETWEEN_CALLS)
        params = {
            "assets": asset,
            "metrics": ",".join(batch),
            "frequency": "1d",
            "start_time": start,
            "page_size": "10000",
            "pretty": "false",
        }
        url = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?" + urllib.parse.urlencode(params)
        try:
            status, body, _, _ = http_get(url, accept="application/json")
        except Exception as e:
            # try one at a time
            status, body = 0, b""
            for metric in batch:
                time.sleep(SLEEP_BETWEEN_CALLS)
                p = dict(params)
                p["metrics"] = metric
                u = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?" + urllib.parse.urlencode(p)
                try:
                    st, bd, _, _ = http_get(u, accept="application/json")
                    if st != 200:
                        failed_metrics.append(metric)
                        continue
                    payload = load_json(bd)
                    rows.extend(payload.get("data") or [])
                except Exception:
                    failed_metrics.append(metric)
            continue
        if status != 200:
            for metric in batch:
                time.sleep(SLEEP_BETWEEN_CALLS)
                p = dict(params)
                p["metrics"] = metric
                u = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?" + urllib.parse.urlencode(p)
                st, bd, _, _ = http_get(u, accept="application/json")
                if st != 200:
                    failed_metrics.append(metric)
                    continue
                payload = load_json(bd)
                rows.extend(payload.get("data") or [])
            continue
        payload = load_json(body)
        part = payload.get("data") or []
        rows.extend(part)
        next_url = payload.get("next_page_url")
        while next_url:
            time.sleep(SLEEP_BETWEEN_CALLS)
            check_url_allowed(next_url)
            st, bd, _, _ = http_get(next_url, accept="application/json")
            if st != 200:
                break
            nxt = load_json(bd)
            rows.extend(nxt.get("data") or [])
            next_url = nxt.get("next_page_url")
    return _merge_cm_rows(rows), failed_metrics



def _merge_cm_rows(rows: list[dict]) -> list[dict]:
    """Combine paged/batched timeseries rows that share (asset, time). Never invents values."""
    by_key: dict[tuple[str, str], dict] = {}
    order: list[tuple[str, str]] = []
    for r in rows:
        key = (str(r.get("asset") or ""), str(r.get("time") or ""))
        if key not in by_key:
            by_key[key] = dict(r)
            order.append(key)
            continue
        dest = by_key[key]
        for k, v in r.items():
            if k in ("asset", "time"):
                continue
            if k not in dest or dest[k] in (None, ""):
                dest[k] = v
    return [by_key[k] for k in order]


def fetch_coinmetrics(out_dir: Path) -> Result:
    source = "Coin Metrics community API"
    catalog_url = "https://community-api.coinmetrics.io/v4/catalog-v2/asset-metrics?assets=btc,eth"
    series_url = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics"
    start = (now_utc() - timedelta(days=10)).strftime("%Y-%m-%d")
    per_asset: dict[str, Any] = {}
    catalog: dict[str, list[str]] = {}
    errors: list[str] = []
    for asset in ("btc", "eth"):
        time.sleep(SLEEP_BETWEEN_CALLS)
        try:
            mets = _cm_community_1d_metrics(asset)
        except Exception as e:
            errors.append(f"{asset} catalog: {e}")
            mets = []
        catalog[asset] = mets
        if not mets:
            errors.append(f"{asset}: no community 1d metrics listed")
            continue
        try:
            rows, failed = _cm_timeseries(asset, mets, start)
        except Exception as e:
            errors.append(f"{asset} timeseries: {e}")
            continue
        if failed:
            errors.append(f"{asset} metrics not returned: {', '.join(failed)}")
        if not rows:
            errors.append(f"{asset}: timeseries empty")
            continue
        per_asset[asset] = {
            "metrics_requested": mets,
            "metrics_missing": failed,
            "start_time": start,
            "frequency": "1d",
            "rows": rows,
        }
    if not per_asset:
        return wrap_fail(source, series_url, "; ".join(errors) or "no data")
    payload = {
        "source": source,
        "url": series_url,
        "catalog_url": catalog_url,
        "fetched_at_utc": iso(now_utc()),
        "tier": "community (keyless)",
        "description": "Latest daily BTC and ETH metrics served by the Coin Metrics community (free) tier.",
        "catalog_community_1d_metrics": catalog,
        "assets": per_asset,
        "notes": errors,
    }
    notes = ", ".join(f"{a}: {len(per_asset[a]['rows'])} daily rows, {len(per_asset[a]['metrics_requested'])} metrics" for a in per_asset)
    return wrap_ok(source, series_url, "coinmetrics-btc-eth.json", out_dir, payload, notes=notes)


def fetch_coinbase(out_dir: Path) -> Result:
    source = "Coinbase Exchange public candles"
    base = "https://api.exchange.coinbase.com"
    products = ("BTC-USD", "ETH-USD", "SOL-USD")
    # last 2 days: daily + hourly. Use a 2-day window, plus a little slack
    # so a just-opened bar the API chooses to return is kept (never invented).
    end = now_utc()
    start = end - timedelta(days=2)
    # Coinbase wants ISO 8601
    start_s = start.replace(microsecond=0).isoformat().replace("+00:00", "Z")
    end_s = end.replace(microsecond=0).isoformat().replace("+00:00", "Z")
    columns = ["time", "low", "high", "open", "close", "volume"]
    bundled: dict[str, Any] = {}
    urls: list[str] = []
    errors: list[str] = []
    ok_calls = 0
    for product in products:
        bundled[product] = {}
        for gran_name, gran in (("daily", 86400), ("hourly", 3600)):
            time.sleep(SLEEP_BETWEEN_CALLS)
            q = urllib.parse.urlencode(
                {"granularity": gran, "start": start_s, "end": end_s}
            )
            url = f"{base}/products/{product}/candles?{q}"
            urls.append(url)
            try:
                status, body, final, hdrs = http_get(url, accept="application/json")
            except Exception as e:
                errors.append(f"{product} {gran_name}: {e}")
                bundled[product][gran_name] = None
                continue
            if status != 200:
                errors.append(f"{product} {gran_name}: HTTP {status}")
                bundled[product][gran_name] = None
                continue
            try:
                candles = load_json(body)
            except Exception as e:
                errors.append(f"{product} {gran_name}: invalid JSON: {e}")
                bundled[product][gran_name] = None
                continue
            if not isinstance(candles, list):
                errors.append(f"{product} {gran_name}: unexpected body")
                bundled[product][gran_name] = None
                continue
            bundled[product][gran_name] = candles
            ok_calls += 1
    if ok_calls == 0:
        return wrap_fail(source, urls[0] if urls else base, "; ".join(errors) or "all candle calls failed")
    payload = {
        "source": source,
        "base_url": base,
        "urls": urls,
        "fetched_at_utc": iso(now_utc()),
        "window_start_utc": start_s,
        "window_end_utc": end_s,
        "columns": columns,
        "pairs": bundled,
        "errors": errors,
    }
    # Primary URL for the manifest: the first daily BTC request, plus note of all.
    primary = urls[0] if urls else base
    notes = f"{ok_calls}/6 pair-granularity calls OK"
    if errors:
        notes += "; " + "; ".join(errors)
    return wrap_ok(source, primary, "coinbase-candles.json", out_dir, payload, notes=notes)


def fetch_kraken(out_dir: Path) -> Result:
    source = "Kraken public OHLC daily"
    base = "https://api.kraken.com/0/public/OHLC"
    pairs = ("XBTUSD", "ETHUSD", "SOLUSD")
    since = int((now_utc() - timedelta(days=3)).timestamp())
    bundled: dict[str, Any] = {}
    urls: list[str] = []
    errors: list[str] = []
    ok = 0
    for pair in pairs:
        time.sleep(SLEEP_BETWEEN_CALLS)
        q = urllib.parse.urlencode({"pair": pair, "interval": 1440, "since": since})
        url = f"{base}?{q}"
        urls.append(url)
        try:
            status, body, _, _ = http_get(url, accept="application/json")
        except Exception as e:
            errors.append(f"{pair}: {e}")
            bundled[pair] = None
            continue
        if status != 200:
            errors.append(f"{pair}: HTTP {status}")
            bundled[pair] = None
            continue
        try:
            data = load_json(body)
        except Exception as e:
            errors.append(f"{pair}: invalid JSON: {e}")
            bundled[pair] = None
            continue
        err = data.get("error") if isinstance(data, dict) else None
        if err:
            errors.append(f"{pair}: {err}")
            bundled[pair] = None
            continue
        result = data.get("result") if isinstance(data, dict) else None
        if not result:
            errors.append(f"{pair}: empty result")
            bundled[pair] = None
            continue
        # Keep last ~3 daily bars only by slicing what the API returned (no invention).
        # Kraken may return a long history if `since` is ignored; trim to bars
        # with timestamp >= since, which is still the API's own data.
        trimmed: dict[str, Any] = {}
        for k, v in result.items():
            if k == "last":
                trimmed[k] = v
                continue
            if isinstance(v, list):
                trimmed[k] = [row for row in v if isinstance(row, list) and row and int(row[0]) >= since]
            else:
                trimmed[k] = v
        bundled[pair] = {"response": {"error": data.get("error"), "result": trimmed}}
        ok += 1
    if ok == 0:
        return wrap_fail(source, urls[0] if urls else base, "; ".join(errors) or "all pairs failed")
    payload = {
        "source": source,
        "base_url": base,
        "urls": urls,
        "fetched_at_utc": iso(now_utc()),
        "interval_minutes": 1440,
        "since_unix": since,
        "pairs": bundled,
        "errors": errors,
        "columns": ["time", "open", "high", "low", "close", "vwap", "volume", "count"],
    }
    notes = f"{ok}/3 pairs OK"
    if errors:
        notes += "; " + "; ".join(errors)
    return wrap_ok(source, urls[0], "kraken-ohlc.json", out_dir, payload, notes=notes)


def fetch_binanceus(out_dir: Path) -> Result:
    source = "Binance.US public klines daily"
    base = "https://api.binance.us/api/v3/klines"
    symbols = ("BTCUSDT", "ETHUSDT", "SOLUSDT")
    start_ms = int((now_utc() - timedelta(days=2)).timestamp() * 1000)
    bundled: dict[str, Any] = {}
    urls: list[str] = []
    errors: list[str] = []
    ok = 0
    columns = [
        "open_time",
        "open",
        "high",
        "low",
        "close",
        "volume",
        "close_time",
        "quote_asset_volume",
        "number_of_trades",
        "taker_buy_base",
        "taker_buy_quote",
        "ignore",
    ]
    for symbol in symbols:
        time.sleep(SLEEP_BETWEEN_CALLS)
        q = urllib.parse.urlencode(
            {"symbol": symbol, "interval": "1d", "startTime": start_ms, "limit": 3}
        )
        url = f"{base}?{q}"
        # Safety: only binance.us
        if "binance.us" not in url.lower() or "api.binance.com" in url.lower():
            raise RuntimeError(f"refusing non-Binance.US URL: {url}")
        urls.append(url)
        try:
            status, body, _, _ = http_get(url, accept="application/json")
        except Exception as e:
            errors.append(f"{symbol}: {e}")
            bundled[symbol] = None
            continue
        if status != 200:
            errors.append(f"{symbol}: HTTP {status} {body[:200]!r}")
            bundled[symbol] = None
            continue
        try:
            data = load_json(body)
        except Exception as e:
            errors.append(f"{symbol}: invalid JSON: {e}")
            bundled[symbol] = None
            continue
        if isinstance(data, dict) and (data.get("code") or data.get("msg")):
            errors.append(f"{symbol}: {data}")
            bundled[symbol] = None
            continue
        if not isinstance(data, list):
            errors.append(f"{symbol}: unexpected body")
            bundled[symbol] = None
            continue
        bundled[symbol] = data
        ok += 1
    if ok == 0:
        return wrap_fail(source, urls[0] if urls else base, "; ".join(errors) or "all symbols failed")
    payload = {
        "source": source,
        "base_url": base,
        "urls": urls,
        "fetched_at_utc": iso(now_utc()),
        "interval": "1d",
        "startTime_ms": start_ms,
        "columns": columns,
        "symbols": bundled,
        "errors": errors,
        "note": "Binance.US only. Global Binance is banned.",
    }
    notes = f"{ok}/3 symbols OK"
    if errors:
        notes += "; " + "; ".join(errors)
    return wrap_ok(source, urls[0], "binanceus-klines.json", out_dir, payload, notes=notes)


def fetch_mempool(out_dir: Path) -> Result:
    source = "mempool.space hashrate and difficulty"
    url_hash = "https://mempool.space/api/v1/mining/hashrate/3d"
    url_diff = "https://mempool.space/api/v1/difficulty-adjustment"
    errors: list[str] = []
    hashrate = None
    difficulty = None
    try:
        status, body, _, _ = http_get(url_hash, accept="application/json")
        if status != 200:
            errors.append(f"hashrate 3d: HTTP {status}")
        else:
            hashrate = load_json(body)
    except Exception as e:
        errors.append(f"hashrate 3d: {e}")
    time.sleep(SLEEP_BETWEEN_CALLS)
    try:
        status, body, _, _ = http_get(url_diff, accept="application/json")
        if status != 200:
            errors.append(f"difficulty-adjustment: HTTP {status}")
        else:
            difficulty = load_json(body)
    except Exception as e:
        errors.append(f"difficulty-adjustment: {e}")
    if hashrate is None and difficulty is None:
        return wrap_fail(source, url_hash, "; ".join(errors) or "both endpoints failed")
    # If only one of the two required pieces arrived, the source is incomplete.
    if hashrate is None or difficulty is None:
        return wrap_fail(source, url_hash, "; ".join(errors) or "incomplete mempool payload")
    payload = {
        "source": source,
        "urls": {"hashrate_3d": url_hash, "difficulty_adjustment": url_diff},
        "fetched_at_utc": iso(now_utc()),
        "hashrate_3d": hashrate,
        "difficulty_adjustment": difficulty,
    }
    return wrap_ok(source, url_hash, "mempool-hashrate-difficulty.json", out_dir, payload)


class _HTMLTables(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tables: list[list[list[str]]] = []
        self._table: list[list[str]] | None = None
        self._row: list[str] | None = None
        self._cell: list[str] | None = None
        self._ignore_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in {"script", "style"}:
            self._ignore_depth += 1
            return
        if self._ignore_depth:
            return
        if tag == "table":
            self._table = []
        elif tag == "tr" and self._table is not None:
            self._row = []
        elif tag in {"td", "th"} and self._row is not None:
            self._cell = []
        elif tag == "br" and self._cell is not None:
            self._cell.append(" ")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in {"script", "style"} and self._ignore_depth:
            self._ignore_depth -= 1
            return
        if self._ignore_depth:
            return
        if tag in {"td", "th"} and self._cell is not None and self._row is not None:
            text = re.sub(r"\s+", " ", "".join(self._cell)).strip()
            self._row.append(text)
            self._cell = None
        elif tag == "tr" and self._row is not None and self._table is not None:
            if any(c for c in self._row):
                self._table.append(self._row)
            self._row = None
        elif tag == "table" and self._table is not None:
            if self._table:
                self.tables.append(self._table)
            self._table = None

    def handle_data(self, data: str) -> None:
        if self._ignore_depth:
            return
        if self._cell is not None:
            self._cell.append(data)


def fetch_farside(out_dir: Path) -> Result:
    source = "Farside BTC ETF flow table"
    url = "https://farside.co.uk/btc/"
    try:
        status, body, final, hdrs = http_get(url, timeout=60, accept="text/html,application/xhtml+xml")
    except Exception as e:
        return wrap_fail(source, url, f"request failed: {e}")
    if status != 200:
        return wrap_fail(source, url, f"HTTP {status}", status)
    challenge = looks_like_challenge(status, body, hdrs)
    if challenge:
        return wrap_fail(source, url, challenge, status)
    # Extra guard: a nearly-empty or interstitial page is a failure, not a table.
    text_head = body[:4000].decode("utf-8", errors="replace")
    lowered = body.decode("utf-8", errors="replace",).lower() if len(body) < 2_000_000 else body[:200000].decode("utf-8", errors="replace").lower()
    if "farside" not in lowered and "ibit" not in lowered:
        # No content markers — treat as failed rather than saving a mystery page
        # as if it were the flow table.
        return wrap_fail(
            source,
            url,
            f"response did not look like the Farside BTC ETF table (HTTP {status}, {len(body)} bytes)",
            status,
        )
    html_text = body.decode("utf-8", errors="replace")
    parser = _HTMLTables()
    try:
        parser.feed(html_text)
        parser.close()
    except Exception:
        parser.tables = []
    payload = {
        "source": source,
        "url": final or url,
        "fetched_at_utc": iso(now_utc()),
        "content_type": hdrs.get("content-type", ""),
        "http_status": status,
        "parsed_tables": parser.tables,
        "html": html_text,
        "note": "Plain HTTP GET only. No challenge bypass was attempted.",
    }
    notes = f"{len(body)} bytes HTML, {len(parser.tables)} table(s) parsed"
    return wrap_ok(source, url, "farside-btc-etf.json", out_dir, payload, notes=notes)


FETCHERS = [
    fetch_fng,
    fetch_defillama,
    # fetch_coinmetrics,  # DISABLED 2026-12-04 08:15 MST: terms FLAG (CC BY-NC, ToS unreadable) refs/2026-12-04-coinmetrics-community-api-terms-check.md
    fetch_coinbase,
    fetch_kraken,
    fetch_binanceus,
    fetch_mempool,
    # fetch_farside,  # DISABLED 2026-12-04 08:15 MST: terms FLAG (no ToS, all rights reserved) refs/2026-12-04-farside-terms-check.md
]


def write_manifest(out_dir: Path, day: str, results: list[Result]) -> Path:
    ok = sum(1 for r in results if r.status == "OK")
    total = len(results)
    lines = [
        f"# Daily pull manifest — {day} (America/Denver)",
        "",
        f"Fetched by `<brain-root>/scripts/daily-pulls/daily_pull.py` (plain script, no bot turn).",
        f"Run started (UTC): recorded per source below.",
        f"Result: **{ok}/{total} sources OK**.",
        "",
        "| Source | URL | Fetched at (UTC) | Status | SHA256 | File | Notes |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in results:
        url = r.url.replace("|", "\\|")
        notes = (r.notes or r.error or "").replace("|", "\\|").replace("\n", " ")
        sha = r.sha256 or ""
        fn = r.filename or ""
        lines.append(
            f"| {r.source} | {url} | {r.fetched_at_utc} | {r.status} | `{sha}` | {fn} | {notes} |"
        )
    lines.append("")
    lines.append(f"Attribution for Fear & Greed (if present): {FNG_ATTR}")
    lines.append("")
    path = out_dir / "manifest.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def write_failures(out_dir: Path, day: str, results: list[Result]) -> Path | None:
    failed = [r for r in results if r.status != "OK"]
    if len(failed) < 3:
        # Remove a stale FAILURES.md from an incomplete earlier attempt if this
        # run no longer meets the threshold.
        stale = out_dir / "FAILURES.md"
        if stale.exists():
            stale.unlink()
        return None
    lines = [
        f"# Daily pull FAILURES — {day} (America/Denver)",
        "",
        f"{len(failed)} of {len(results)} sources failed. No numbers were invented or backfilled.",
        "The script did not message anyone; this file is for the next check-in.",
        "",
    ]
    for r in failed:
        lines.append(f"## {r.source}")
        lines.append("")
        lines.append(f"- URL: {r.url}")
        lines.append(f"- Fetched at (UTC): {r.fetched_at_utc}")
        if r.http_status is not None:
            lines.append(f"- HTTP status: {r.http_status}")
        lines.append(f"- Error: {r.error or 'unknown'}")
        lines.append("")
    path = out_dir / "FAILURES.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def append_backlog(day: str, ok: int, total: int) -> None:
    BACKLOG.parent.mkdir(parents=True, exist_ok=True)
    line = f"{day} daily pull (script) ran: {ok}/{total} sources OK\n"
    if BACKLOG.exists():
        existing = BACKLOG.read_text(encoding="utf-8")
        # Do not duplicate the exact same daily summary line.
        if line.strip() in {ln.strip() for ln in existing.splitlines()}:
            return
        with BACKLOG.open("a", encoding="utf-8") as f:
            if existing and not existing.endswith("\n"):
                f.write("\n")
            f.write(line)
    else:
        BACKLOG.write_text(line, encoding="utf-8")


def already_complete(out_dir: Path) -> bool:
    return (out_dir / ".complete").is_file()


def mark_complete(out_dir: Path, day: str, ok: int, total: int, results: list[Result]) -> None:
    payload = {
        "day_america_denver": day,
        "completed_at_utc": iso(now_utc()),
        "completed_at_america_denver": iso(now_denver()),
        "ok": ok,
        "total": total,
        "sources": [
            {"source": r.source, "status": r.status, "sha256": r.sha256, "file": r.filename, "error": r.error}
            for r in results
        ],
    }
    (out_dir / ".complete").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Daily free crypto data pulls (no bot turn).")
    ap.add_argument("--force", action="store_true", help="re-run even if today's .complete marker exists")
    ap.add_argument("--out-root", type=Path, default=OUT_ROOT)
    args = ap.parse_args(argv)

    day = denver_date()
    out_dir = args.out_root / day
    print(f"daily_pull: America/Denver date {day}  now {iso(now_denver())}", flush=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    if already_complete(out_dir) and not args.force:
        print(f"daily_pull: already complete for {day} ({out_dir / '.complete'}); skipping.", flush=True)
        return 0

    results: list[Result] = []
    for i, fn in enumerate(FETCHERS):
        if i:
            time.sleep(SLEEP_BETWEEN_SOURCES)
        name = fn.__name__
        print(f"daily_pull: starting {name} ...", flush=True)
        try:
            result = fn(out_dir)
        except Exception as e:
            result = wrap_fail(name, "", f"unhandled error: {type(e).__name__}: {e}")
        results.append(result)
        extra = result.notes or result.error
        print(f"daily_pull: {result.source}: {result.status}" + (f"  ({extra})" if extra else ""), flush=True)

    write_manifest(out_dir, day, results)
    failures = write_failures(out_dir, day, results)
    ok = sum(1 for r in results if r.status == "OK")
    total = len(results)
    append_backlog(day, ok, total)
    mark_complete(out_dir, day, ok, total, results)
    print(f"daily_pull: finished {ok}/{total} sources OK  dir={out_dir}", flush=True)
    if failures:
        print(f"daily_pull: wrote {failures} ({total - ok} failures)", flush=True)
    return 0 if ok == total else 1


if __name__ == "__main__":
    sys.exit(main())
