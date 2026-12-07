#!/usr/bin/env python3
"""Polymarket US forward-paper snapshot logger.

Parent prereg: backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md
(sha256 d07be7c0e5e5e0fd2ac64a7cc116114a7474a373522f682e8a8848950394b24d).

Personal, non-commercial research only. Keyless GETs to the frozen public
gateway paths in pm_us_endpoints_frozen.json. No account, no app, no sign-in,
no orders, no Firecrawl, no Kalshi, no Polymarket international, no price-history
backfill, no WebSocket.

The paper clock does not start in this file. --counted is refused unless a
separate CLOCK-STARTED file exists (that file is not created by this script).

Usage:
  python3 pm_us_snapshot.py --dry-run
      One poll, written under forward/predmarkets/dry-run-not-counted/.
      Excluded from scoring.
  python3 pm_us_snapshot.py --poll
      Check-in poll, written under forward/predmarkets/pre-clock-not-counted/
      until the clock is started by a later amendment.
  python3 pm_us_snapshot.py --settle
      Settlement pass for previously logged markets whose T is at least
      45 minutes in the past. Same folder rules as --poll / --dry-run.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
BRAIN = Path("<brain-root>")
ENDPOINTS_PATH = HERE / "pm_us_endpoints_frozen.json"
FILTER_PATH = HERE / "pm_us_log_filter_frozen.json"
CLOCK_PATH = HERE / "CLOCK-STARTED"
COUNTED_DIR = BRAIN / "forward" / "predmarkets"
DRY_DIR = COUNTED_DIR / "dry-run-not-counted"
PRECLOCK_DIR = COUNTED_DIR / "pre-clock-not-counted"

GATEWAY = "https://gateway.polymarket.us"
KRAKEN_TICKER = "https://api.kraken.com/0/public/Ticker?pair=XBTUSD"
KRAKEN_OHLC = "https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1"
UA = "crypto-researcher-forward-paper/1.0 (personal non-commercial research; keyless GET)"
TZ = ZoneInfo("America/Denver")
MAX_RPS = 2.0
MIN_INTERVAL = 1.0 / MAX_RPS
CACHE_SECONDS = 30.0
MAX_RETRIES_429 = 3
PAGE_LIMIT = 100
TIMEOUT = 30

# Prereg snapshot tolerances (used only to label whether a poll falls in a window).
UD60_HORIZONS = {
    "55m": (timedelta(minutes=55), 60),
    "30m": (timedelta(minutes=30), 60),
    "10m": (timedelta(minutes=10), 60),
}
ABD_HORIZONS = {
    "6h": (timedelta(hours=6), 120),
    "1h": (timedelta(hours=1), 120),
}
# Documented 60-minute Up/Down horizon enum (crypto schema: 1h). Also accept
# spellings that may appear on the Retail field; they are compared as lowercase.
UD60_HORIZON_VALUES = frozenset({"1h", "60m", "60-minute", "60min", "1-hour", "hourly"})
ABD_HORIZON_VALUES = frozenset({"daily"})


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def now_mst() -> datetime:
    return now_utc().astimezone(TZ)


def iso(dt: datetime) -> str:
    return dt.isoformat(timespec="seconds")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(p.read_bytes())


def dec(obj):
    """Extract a decimal string or None from an Amount object or a raw value."""
    if obj is None:
        return None
    if isinstance(obj, dict):
        v = obj.get("value")
        return None if v is None or v == "" else str(v)
    if isinstance(obj, (int, float)):
        return format(obj, "f")
    s = str(obj).strip()
    return s if s else None


def fdec(obj):
    s = dec(obj)
    if s is None:
        return None
    try:
        return float(s)
    except ValueError:
        return None


class Gateway:
    """Keyless GET client: 2 req/s, 30s identical-URL cache, 429 backoff."""

    def __init__(self):
        self._last = 0.0
        self._cache = {}  # url -> (monotonic_expire, status, body)
        self._calls = []

    def get(self, url: str, tag: str) -> tuple[int, bytes, dict]:
        meta = {
            "url": url,
            "tag": tag,
            "poll_utc": iso(now_utc()),
            "poll_mst": iso(now_mst()),
            "cached": False,
            "retries_429": 0,
            "error": None,
        }
        nowm = time.monotonic()
        hit = self._cache.get(url)
        if hit and hit[0] > nowm:
            status, body = hit[1], hit[2]
            meta["cached"] = True
            meta["http_status"] = status
            meta["sha256"] = sha256_bytes(body)
            meta["bytes"] = len(body)
            self._calls.append(meta)
            return status, body, meta

        attempt = 0
        body = b""
        status = 0
        while True:
            wait = MIN_INTERVAL - (time.monotonic() - self._last)
            if wait > 0:
                time.sleep(wait)
            req = urllib.request.Request(
                url,
                headers={"User-Agent": UA, "Accept": "application/json"},
                method="GET",
            )
            self._last = time.monotonic()
            try:
                with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                    status = resp.status
                    body = resp.read()
                break
            except urllib.error.HTTPError as e:
                status = e.code
                body = e.read() if e.fp else b""
                if status == 429 and attempt < MAX_RETRIES_429:
                    attempt += 1
                    time.sleep(max(1.0, 2 ** (attempt - 1)))
                    continue
                meta["error"] = f"HTTP {status}"
                break
            except Exception as e:
                status = 0
                body = b""
                meta["error"] = f"{type(e).__name__}: {e}"
                break

        meta["http_status"] = status
        meta["retries_429"] = attempt
        meta["sha256"] = sha256_bytes(body) if body else None
        meta["bytes"] = len(body)
        if status == 200 and body:
            self._cache[url] = (time.monotonic() + CACHE_SECONDS, status, body)
        self._calls.append(meta)
        return status, body, meta


def load_endpoints() -> dict:
    if not ENDPOINTS_PATH.is_file():
        raise SystemExit(f"missing frozen endpoints file: {ENDPOINTS_PATH}")
    return json.loads(ENDPOINTS_PATH.read_text())


def load_filter() -> dict | None:
    if not FILTER_PATH.is_file():
        return None
    return json.loads(FILTER_PATH.read_text())


def is_btc_crypto(apt: dict) -> bool:
    asset = apt.get("asset") or {}
    return (
        str(asset.get("symbol") or "").lower() == "btc"
        and str(asset.get("assetClass") or "") == "ASSET_CLASS_CRYPTO"
    )


def classify(market: dict) -> str | None:
    """Return 'UD60' or 'ABD' or None. Uses typed assetPriceTerms only."""
    apt = market.get("assetPriceTerms") or {}
    if not isinstance(apt, dict) or not apt:
        return None
    if not is_btc_crypto(apt):
        return None
    mtype = apt.get("marketType")
    horizon = str(apt.get("horizon") or "").lower()
    if mtype == "ASSET_PRICE_MARKET_TYPE_UP_DOWN" and horizon in UD60_HORIZON_VALUES:
        return "UD60"
    if mtype == "ASSET_PRICE_MARKET_TYPE_ABOVE_BELOW" and horizon in ABD_HORIZON_VALUES:
        return "ABD"
    return None


def parse_T(market: dict):
    apt = market.get("assetPriceTerms") or {}
    raw = apt.get("windowEnd")
    if not raw:
        return None
    try:
        dt = datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except ValueError:
        return None


def label_horizon(family: str, T: datetime | None, poll: datetime) -> dict:
    out = {"in_prereg_window": False, "prereg_horizon": None, "seconds_from_target": None}
    if T is None:
        return out
    table = UD60_HORIZONS if family == "UD60" else ABD_HORIZONS if family == "ABD" else {}
    best = None
    for name, (offset, tol_s) in table.items():
        target = T - offset
        delta = abs((poll - target).total_seconds())
        if best is None or delta < best[0]:
            best = (delta, name, tol_s)
    if best is None:
        return out
    delta, name, tol_s = best
    out["prereg_horizon"] = name
    out["seconds_from_target"] = delta
    out["in_prereg_window"] = delta <= tol_s
    return out


def best_of_book(book_data: dict) -> dict:
    bids = book_data.get("bids") or []
    offers = book_data.get("offers") or book_data.get("asks") or []
    best_bid = best_bid_sz = best_ask = best_ask_sz = None
    bid_levels = []
    for e in bids:
        px = fdec(e.get("px") if isinstance(e, dict) else None)
        qty = fdec(e.get("qty") if isinstance(e, dict) else None)
        if px is not None:
            bid_levels.append((px, qty))
    ask_levels = []
    for e in offers:
        px = fdec(e.get("px") if isinstance(e, dict) else None)
        qty = fdec(e.get("qty") if isinstance(e, dict) else None)
        if px is not None:
            ask_levels.append((px, qty))
    if bid_levels:
        px, qty = max(bid_levels, key=lambda t: t[0])
        best_bid, best_bid_sz = px, qty
    if ask_levels:
        px, qty = min(ask_levels, key=lambda t: t[0])
        best_ask, best_ask_sz = px, qty
    mid = spread = None
    if best_bid is not None and best_ask is not None:
        mid = (best_bid + best_ask) / 2.0
        spread = best_ask - best_bid
    return {
        "best_bid": best_bid,
        "best_bid_size": best_bid_sz,
        "best_ask": best_ask,
        "best_ask_size": best_ask_sz,
        "mid": mid,
        "spread": spread,
        "n_bid_levels": len(bid_levels),
        "n_ask_levels": len(ask_levels),
        "book_state": book_data.get("state"),
    }


def apply_filter(row: dict, rule: dict | None) -> dict:
    result = {"meets_log_filter": None, "filter_reasons": []}
    if not rule:
        result["filter_reasons"] = ["no frozen log-filter file yet"]
        return result
    reasons = []
    ok = True
    floor = rule.get("volume_floor_best_size")
    cap = rule.get("spread_cap")
    if floor is not None:
        bid_sz = row.get("best_bid_size")
        ask_sz = row.get("best_ask_size")
        if bid_sz is None or bid_sz < floor:
            ok = False
            reasons.append(f"best_bid_size {bid_sz} below volume floor {floor}")
        if ask_sz is None or ask_sz < floor:
            ok = False
            reasons.append(f"best_ask_size {ask_sz} below volume floor {floor}")
    if cap is not None:
        sp = row.get("spread")
        if sp is None:
            ok = False
            reasons.append("spread missing; cannot clear spread cap")
        elif sp > cap:
            ok = False
            reasons.append(f"spread {sp} above cap {cap}")
    if ok and not reasons:
        reasons.append("meets locked rule")
    result["meets_log_filter"] = ok
    result["filter_reasons"] = reasons
    return result


def list_crypto_markets(gw: Gateway, closed: bool) -> list[dict]:
    markets = []
    offset = 0
    while True:
        q = urllib.parse.urlencode(
            {
                "categories": "crypto",
                "closed": "true" if closed else "false",
                "limit": str(PAGE_LIMIT),
                "offset": str(offset),
            }
        )
        url = f"{GATEWAY}/v1/markets?{q}"
        status, body, meta = gw.get(url, "list_markets")
        if status != 200:
            break
        try:
            payload = json.loads(body)
        except json.JSONDecodeError:
            break
        page = payload.get("markets") or []
        markets.extend(page)
        if len(page) < PAGE_LIMIT:
            break
        offset += PAGE_LIMIT
        if offset > 20000:
            break
    return markets


def fetch_book(gw: Gateway, slug: str) -> tuple[dict, dict]:
    url = f"{GATEWAY}/v1/markets/{urllib.parse.quote(slug, safe='')}/book"
    status, body, meta = gw.get(url, "get_market_book")
    if status != 200:
        return {}, meta
    try:
        payload = json.loads(body)
    except json.JSONDecodeError:
        return {}, meta
    data = payload.get("marketData") or payload
    return data if isinstance(data, dict) else {}, meta


def fetch_settlement(gw: Gateway, slug: str) -> tuple[dict, dict]:
    url = f"{GATEWAY}/v1/markets/{urllib.parse.quote(slug, safe='')}/settlement"
    status, body, meta = gw.get(url, "get_market_settlement")
    if status != 200:
        return {"http_status": status, "body_sha256": meta.get("sha256")}, meta
    try:
        payload = json.loads(body)
    except json.JSONDecodeError:
        return {"http_status": status, "parse_error": True}, meta
    return payload, meta


def fetch_kraken(gw: Gateway) -> dict:
    out = {"ticker": None, "ohlc_closes": None, "ohlc_n": 0, "errors": []}
    st, body, meta = gw.get(KRAKEN_TICKER, "kraken_ticker")
    if st == 200:
        try:
            j = json.loads(body)
            if j.get("error"):
                out["errors"].append({"ticker": j["error"]})
            else:
                res = j.get("result") or {}
                key = "XXBTZUSD" if "XXBTZUSD" in res else (next(iter(res), None))
                row = res.get(key) or {}
                # Kraken ticker: a=ask, b=bid, c=last
                out["ticker"] = {
                    "pair_key": key,
                    "ask": fdec((row.get("a") or [None])[0]),
                    "bid": fdec((row.get("b") or [None])[0]),
                    "last": fdec((row.get("c") or [None])[0]),
                    "response_sha256": meta.get("sha256"),
                    "poll_utc": meta.get("poll_utc"),
                    "poll_mst": meta.get("poll_mst"),
                }
                if out["ticker"]["bid"] is not None and out["ticker"]["ask"] is not None:
                    out["ticker"]["mid"] = (out["ticker"]["bid"] + out["ticker"]["ask"]) / 2.0
        except Exception as e:
            out["errors"].append({"ticker": str(e)})
    else:
        out["errors"].append({"ticker": f"HTTP {st} {meta.get('error')}"})

    st, body, meta = gw.get(KRAKEN_OHLC, "kraken_ohlc")
    if st == 200:
        try:
            j = json.loads(body)
            if j.get("error"):
                out["errors"].append({"ohlc": j["error"]})
            else:
                res = j.get("result") or {}
                key = next((k for k in res if k != "last"), None)
                rows = res.get(key) or []
                # OHLC row: time, open, high, low, close, vwap, volume, count
                closes = []
                for r in rows:
                    if len(r) >= 5:
                        try:
                            closes.append(float(r[4]))
                        except (TypeError, ValueError):
                            pass
                out["ohlc_closes"] = closes[-720:]
                out["ohlc_n"] = len(out["ohlc_closes"])
                out["ohlc_pair_key"] = key
                out["ohlc_response_sha256"] = meta.get("sha256")
                out["ohlc_poll_utc"] = meta.get("poll_utc")
                out["ohlc_poll_mst"] = meta.get("poll_mst")
        except Exception as e:
            out["errors"].append({"ohlc": str(e)})
    else:
        out["errors"].append({"ohlc": f"HTTP {st} {meta.get('error')}"})
    return out


def seen_family_counts(markets: list[dict]) -> dict:
    counts = {}
    for m in markets:
        apt = m.get("assetPriceTerms") or {}
        asset = apt.get("asset") or {}
        key = (
            f"{apt.get('marketType') or 'NO_APT'}|"
            f"{apt.get('horizon') or 'NO_HORIZON'}|"
            f"{asset.get('symbol') or 'NO_SYM'}"
        )
        counts[key] = counts.get(key, 0) + 1
    return counts


def out_dir_for(args, poll: datetime) -> Path:
    stamp = poll.astimezone(TZ).strftime("%Y-%m-%dT%H%MMST")
    if args.dry_run:
        return DRY_DIR / stamp
    if args.counted:
        if not CLOCK_PATH.is_file():
            raise SystemExit(
                "refusing --counted: paper clock is not started "
                f"(missing {CLOCK_PATH}). Use --dry-run or --poll."
            )
        day = poll.astimezone(TZ).strftime("%Y-%m-%d")
        return COUNTED_DIR / day
    return PRECLOCK_DIR / stamp


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False, default=str) + "\n")


def snapshot_pass(gw: Gateway, args, poll: datetime, rule: dict | None) -> dict:
    markets = list_crypto_markets(gw, closed=False)
    in_scope = []
    for m in markets:
        fam = classify(m)
        if fam:
            in_scope.append((fam, m))

    kraken = fetch_kraken(gw)
    rows = []
    for fam, m in in_scope:
        slug = m.get("slug")
        T = parse_T(m)
        book, book_meta = fetch_book(gw, slug)
        bbo = best_of_book(book)
        apt = m.get("assetPriceTerms") or {}
        win = label_horizon(fam, T, poll)
        row = {
            "counted": False if (args.dry_run or not CLOCK_PATH.is_file()) else True,
            "dry_run_not_counted": bool(args.dry_run),
            "pre_clock_not_counted": (not args.dry_run) and (not CLOCK_PATH.is_file()),
            "snapshot_utc": iso(poll.astimezone(timezone.utc)),
            "snapshot_mst": iso(poll.astimezone(TZ)),
            "family": fam,
            "market_slug": slug,
            "market_id": m.get("id"),
            "question": m.get("question"),
            "T_utc": iso(T) if T else None,
            "T_mst": iso(T.astimezone(TZ)) if T else None,
            "window_start": apt.get("windowStart"),
            "window_end": apt.get("windowEnd"),
            "horizon_field": apt.get("horizon"),
            "market_type_field": apt.get("marketType"),
            "strike": apt.get("strike"),
            "price_to_beat": apt.get("priceToBeat"),
            "market_state": m.get("status") or m.get("ep3Status"),
            "book_state": bbo.get("book_state"),
            **{k: bbo[k] for k in (
                "best_bid", "best_bid_size", "best_ask", "best_ask_size",
                "mid", "spread", "n_bid_levels", "n_ask_levels",
            )},
            "book_response_sha256": book_meta.get("sha256"),
            "book_http_status": book_meta.get("http_status"),
            "book_error": book_meta.get("error"),
            "kraken_xbtusd": kraken.get("ticker"),
            "kraken_ohlc_n": kraken.get("ohlc_n"),
            "kraken_ohlc_sha256": kraken.get("ohlc_response_sha256"),
            "kraken_errors": kraken.get("errors") or [],
            "list_market_sha256_note": "raw list pages are hashed in run_meta.gateway_calls",
            **win,
        }
        row.update(apply_filter(row, rule))
        rows.append(row)
    return {
        "markets_listed_open_crypto": len(markets),
        "family_counts_open_crypto": seen_family_counts(markets),
        "in_scope_n": len(in_scope),
        "rows": rows,
        "kraken": kraken,
    }


def prior_logged_markets(search_roots: list[Path]) -> list[dict]:
    """Read previously written jsonl rows to know which slugs have a T."""
    found = []
    seen = set()
    for root in search_roots:
        if not root.exists():
            continue
        for p in sorted(root.rglob("*.jsonl")):
            if "dry-run-not-counted" in p.parts and root != DRY_DIR:
                # settle of counted/pre-clock should not need this skip when
                # the caller passes the intended roots explicitly.
                pass
            try:
                for line in p.read_text(encoding="utf-8").splitlines():
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    slug = row.get("market_slug")
                    if not slug or slug in seen:
                        continue
                    seen.add(slug)
                    found.append(row)
            except Exception:
                continue
    return found


def settle_pass(gw: Gateway, args, poll: datetime, search_roots: list[Path]) -> dict:
    prior = prior_logged_markets(search_roots)
    rows = []
    skipped = []
    for src in prior:
        slug = src.get("market_slug")
        T_raw = src.get("T_utc")
        T = None
        if T_raw:
            try:
                T = datetime.fromisoformat(T_raw.replace("Z", "+00:00"))
                if T.tzinfo is None:
                    T = T.replace(tzinfo=timezone.utc)
            except ValueError:
                T = None
        if T is None:
            skipped.append({"slug": slug, "reason": "no T on prior log row"})
            continue
        age_s = (poll - T.astimezone(timezone.utc)).total_seconds()
        if age_s < 45 * 60:
            skipped.append({
                "slug": slug,
                "reason": "T is not yet 45 minutes in the past",
                "age_seconds": age_s,
            })
            continue
        payload, meta = fetch_settlement(gw, slug)
        rows.append({
            "counted": False if (args.dry_run or not CLOCK_PATH.is_file()) else True,
            "dry_run_not_counted": bool(args.dry_run),
            "pass": "settle",
            "snapshot_utc": iso(poll.astimezone(timezone.utc)),
            "snapshot_mst": iso(poll.astimezone(TZ)),
            "market_slug": slug,
            "family": src.get("family"),
            "T_utc": src.get("T_utc"),
            "age_seconds_after_T": age_s,
            "settlement": payload,
            "settlement_http_status": meta.get("http_status"),
            "settlement_response_sha256": meta.get("sha256"),
            "settlement_error": meta.get("error"),
        })
    return {"prior_logged_n": len(prior), "settled_n": len(rows), "skipped": skipped, "rows": rows}


def summarize(rows: list[dict], listed_n: int, counts: dict, rule: dict | None) -> dict:
    by_fam = {}
    for r in rows:
        by_fam[r["family"]] = by_fam.get(r["family"], 0) + 1
    two_sided = [r for r in rows if r.get("spread") is not None]
    spreads = sorted(r["spread"] for r in two_sided)
    meets = [r for r in rows if r.get("meets_log_filter") is True]
    errors = [r for r in rows if r.get("book_error") or (r.get("book_http_status") not in (200, None))]
    def pct(xs, p):
        if not xs:
            return None
        i = min(len(xs) - 1, max(0, int(round((p / 100.0) * (len(xs) - 1)))))
        return xs[i]
    return {
        "open_crypto_markets_listed": listed_n,
        "in_scope_logged": len(rows),
        "in_scope_by_family": by_fam,
        "two_sided_books": len(two_sided),
        "one_sided_or_empty_books": len(rows) - len(two_sided),
        "meets_log_filter": len(meets) if rule else None,
        "book_errors": len(errors),
        "spread_n": len(spreads),
        "spread_min": spreads[0] if spreads else None,
        "spread_median": pct(spreads, 50),
        "spread_p75": pct(spreads, 75),
        "spread_p90": pct(spreads, 90),
        "spread_max": spreads[-1] if spreads else None,
        "filter_rule_loaded": bool(rule),
        "family_counts_open_crypto": counts,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry-run", action="store_true", help="write under dry-run-not-counted/; excluded from scoring")
    ap.add_argument("--poll", action="store_true", help="check-in poll of currently listed in-scope markets")
    ap.add_argument("--settle", action="store_true", help="settlement pass, T at least 45 minutes ago")
    ap.add_argument("--counted", action="store_true", help="write counted logs (refused until CLOCK-STARTED exists)")
    args = ap.parse_args(argv)

    if not (args.dry_run or args.poll or args.settle):
        print("say --dry-run, --poll, and/or --settle", file=sys.stderr)
        return 2
    if args.counted and not CLOCK_PATH.is_file():
        print("refusing --counted: paper clock is not started.", file=sys.stderr)
        return 2

    endpoints = load_endpoints()
    rule = load_filter()
    poll = now_utc()
    gw = Gateway()
    dest = out_dir_for(args, poll)
    dest.mkdir(parents=True, exist_ok=True)

    bundle = {"snapshot": None, "settle": None}
    if args.dry_run or args.poll:
        bundle["snapshot"] = snapshot_pass(gw, args, poll, rule)
    if args.settle:
        roots = [dest.parent]
        if args.dry_run:
            roots = [DRY_DIR, dest]
        # Also look in this run's snapshot if combined.
        bundle["settle"] = settle_pass(gw, args, poll, roots)

    snap = bundle["snapshot"] or {"rows": [], "markets_listed_open_crypto": 0, "family_counts_open_crypto": {}}
    if snap.get("rows") is not None and (args.dry_run or args.poll):
        write_jsonl(dest / "snapshot.jsonl", snap["rows"])
    if bundle["settle"] and bundle["settle"].get("rows"):
        write_jsonl(dest / "settlement.jsonl", bundle["settle"]["rows"])

    summary = summarize(
        snap.get("rows") or [],
        snap.get("markets_listed_open_crypto") or 0,
        snap.get("family_counts_open_crypto") or {},
        rule,
    )
    meta = {
        "label": "dry run, not counted" if args.dry_run else (
            "pre-clock poll, not counted" if not CLOCK_PATH.is_file() else "counted snapshot"
        ),
        "excluded_from_scoring": bool(args.dry_run) or (not CLOCK_PATH.is_file()),
        "paper_clock_started": CLOCK_PATH.is_file(),
        "run_utc": iso(poll.astimezone(timezone.utc)),
        "run_mst": iso(poll.astimezone(TZ)),
        "script": str(Path(__file__).resolve()),
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "endpoints_file": str(ENDPOINTS_PATH),
        "endpoints_sha256": sha256_file(ENDPOINTS_PATH),
        "filter_file": str(FILTER_PATH) if FILTER_PATH.is_file() else None,
        "filter_sha256": sha256_file(FILTER_PATH) if FILTER_PATH.is_file() else None,
        "filter_rule": rule,
        "gateway_base": GATEWAY,
        "lead_brain_conditions": [
            "Personal, non-commercial research only.",
            "Keyless GETs to documented public endpoints only (markets, events, BBO/order book, price-history, settlement).",
            "At most 2 requests a second, with each identical response cached for 30 seconds or more.",
            "Back off on 429.",
            "Private brain storage only, with no redistribution, no published index and no settlement use.",
            "No account, no app, no sign-in and no orders.",
        ],
        "price_history_called": any(c.get("tag") == "get_price_history" for c in gw._calls),
        "kalshi_called": False,
        "polymarket_international_called": False,
        "summary": summary,
        "settle_summary": None if not bundle["settle"] else {
            "prior_logged_n": bundle["settle"]["prior_logged_n"],
            "settled_n": bundle["settle"]["settled_n"],
            "skipped_n": len(bundle["settle"]["skipped"]),
            "skipped": bundle["settle"]["skipped"],
        },
        "gateway_calls": [
            {k: v for k, v in c.items() if k != "body"} for c in gw._calls
        ],
        "errors": [c for c in gw._calls if c.get("error") or c.get("http_status") not in (200,)],
        "endpoints_frozen_note": endpoints.get("title"),
    }
    (dest / "run_meta.json").write_text(json.dumps(meta, indent=2, default=str) + "\n")

    # short human summary
    lines = [
        f"# {'Dry run, not counted' if args.dry_run else 'Logger run'}",
        "",
        f"Run: {meta['run_mst']} (America/Denver).",
        f"Output: `{dest}`",
        f"Excluded from scoring: {meta['excluded_from_scoring']}.",
        f"Open crypto markets listed: {summary['open_crypto_markets_listed']}.",
        f"In-scope markets logged: {summary['in_scope_logged']} ({summary['in_scope_by_family']}).",
        f"Two-sided books: {summary['two_sided_books']}; one-sided or empty: {summary['one_sided_or_empty_books']}.",
        f"Book HTTP errors: {summary['book_errors']}.",
        f"Gateway call errors (non-200): {len(meta['errors'])}.",
    ]
    if summary["spread_n"]:
        lines.append(
            "Spreads (ask − bid) on two-sided books: "
            f"min={summary['spread_min']}, median={summary['spread_median']}, "
            f"p75={summary['spread_p75']}, p90={summary['spread_p90']}, max={summary['spread_max']} "
            f"(n={summary['spread_n']})."
        )
    else:
        lines.append("Spreads: no two-sided in-scope book in this run.")
    if rule:
        lines.append(f"Locked filter: {rule}. Markets that meet it: {summary['meets_log_filter']}.")
    else:
        lines.append("No locked filter file was present; meets_log_filter is unset.")
    if bundle["settle"]:
        lines.append(
            f"Settle pass: settled={bundle['settle']['settled_n']} "
            f"skipped={len(bundle['settle']['skipped'])} "
            f"prior_logged={bundle['settle']['prior_logged_n']}."
        )
    (dest / "SUMMARY.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if not any(c.get("http_status") == 0 for c in gw._calls) else 1


if __name__ == "__main__":
    sys.exit(main())
