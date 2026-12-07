"""Deterministic entry-time market facts and a single pattern_tag. No lookahead, no guessing."""
from __future__ import annotations

import csv
import math
import hashlib
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
from functools import lru_cache

DENVER = ZoneInfo("America/Denver")
NY = ZoneInfo("America/New_York")
UTC = timezone.utc

ROOT = Path("<brain-root>")
HIST_CB = ROOT / "raw/history/coinbase"
HIST_KR = ROOT / "raw/history/kraken"
SPREAD_LOG = ROOT / "backtests/_shared/spread_log.csv"
EVENTS = ROOT / "backtests/2026-12-03-macro-fomc-cpi-nfp/data/events.csv"

COIN_TO_CB = {
    "BTC": "BTC-USD", "XBT": "BTC-USD", "ETH": "ETH-USD", "SOL": "SOL-USD",
    "XRP": "XRP-USD", "DOGE": "DOGE-USD", "XDG": "DOGE-USD", "ADA": "ADA-USD",
    "AVAX": "AVAX-USD", "LINK": "LINK-USD", "LTC": "LTC-USD", "DOT": "DOT-USD",
    "BCH": "BCH-USD", "UNI": "UNI-USD", "AAVE": "AAVE-USD", "SUI": "SUI-USD",
    "XLM": "XLM-USD", "APT": "APT-USD", "ATOM": "ATOM-USD", "ETC": "ETC-USD",
    "FIL": "FIL-USD", "HBAR": "HBAR-USD", "MATIC": "MATIC-USD", "POL": "POL-USD",
    "NEAR": "NEAR-USD", "SHIB": "SHIB-USD",
}
COIN_TO_KR = {
    "BTC": "XBTUSD", "XBT": "XBTUSD", "ETH": "ETHUSD", "SOL": "SOLUSD",
    "XRP": "XRPUSD", "DOGE": "XDGUSD", "XDG": "XDGUSD", "ADA": "ADAUSD",
    "AVAX": "AVAXUSD", "LINK": "LINKUSD", "LTC": "LTCUSD", "DOT": "DOTUSD",
    "BCH": "BCHUSD", "UNI": "UNIUSD", "AAVE": "AAVEUSD", "SUI": "SUIUSD",
    "XLM": "XLMUSD", "APT": "APTUSD", "ATOM": "ATOMUSD", "ETC": "ETCUSD",
    "FIL": "FILUSD", "HBAR": "HBARUSD", "MATIC": "MATICUSD", "POL": "POLUSD",
    "NEAR": "NEARUSD", "SHIB": "SHIBUSD",
}

LESSONS = {
    "event_day_entry": "Entry fell on a pre-registered FOMC/CPI/NFP calendar day in America/Denver.",
    "wide_spread": "Entry-time quoted spread was at least 20 bps.",
    "large_prior_move": "A move of at least 3% was already in place at entry (1h when hourly bars exist, else 1d).",
    "against_trend": "The side was opposite the pre-entry 24h (or 1d) trend bucket.",
    "high_vol": "Pre-entry realized volatility was high versus its recent baseline (1.5x).",
    "residual": "A loss with measured entry-time facts that did not match an earlier pattern rule.",
    "missing": "Required entry-time market facts were not measured; no pattern was assigned.",
}

TAG_ORDER = [
    "event_day_entry", "wide_spread", "large_prior_move",
    "against_trend", "high_vol", "residual", "missing",
]


def parse_ts(s):
    if s is None or str(s).strip() == "":
        return None
    t = str(s).strip()
    if t.endswith("Z"):
        t = t[:-1] + "+00:00"
    dt = datetime.fromisoformat(t)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)


def _std(xs):
    if len(xs) < 2:
        return None
    m = sum(xs) / len(xs)
    var = sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
    return math.sqrt(var)


@lru_cache(maxsize=64)
def _load_parquet_closes(path_str: str):
    """Return list of (bar_end_utc, close) sorted."""
    path = Path(path_str)
    if not path.exists():
        return tuple()
    import pyarrow.parquet as pq
    t = pq.read_table(path)
    names = {n.lower(): n for n in t.column_names}
    ts_col = None
    for k in ("timestamp", "time", "datetime", "date", "open_time", "ts"):
        if k in names:
            ts_col = names[k]
            break
    close_col = None
    for k in ("close", "c", "price"):
        if k in names:
            close_col = names[k]
            break
    if ts_col is None or close_col is None:
        return tuple()
    ts = t[ts_col].to_pylist()
    cl = t[close_col].to_pylist()
    # infer timeframe from path
    tf = "1d" if "/1d/" in path_str or path_str.endswith("1d") else "1h"
    if "/1h/" in path_str:
        tf = "1h"
    delta = timedelta(hours=1) if tf == "1h" else timedelta(days=1)
    rows = []
    for a, c in zip(ts, cl):
        if a is None or c is None:
            continue
        if isinstance(a, str):
            dt = parse_ts(a)
        elif isinstance(a, datetime):
            dt = a if a.tzinfo else a.replace(tzinfo=UTC)
            dt = dt.astimezone(UTC)
        else:
            # pandas/pyarrow timestamp
            try:
                dt = a.to_pydatetime() if hasattr(a, "to_pydatetime") else datetime.fromtimestamp(float(a), tz=UTC)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=UTC)
                dt = dt.astimezone(UTC)
            except Exception:
                continue
        try:
            cv = float(c)
        except (TypeError, ValueError):
            continue
        rows.append((dt + delta, cv))  # bar end
    rows.sort()
    return tuple(rows)


def _closes_for(coin: str, tf: str):
    coin = (coin or "").upper()
    if tf == "1h":
        cb = HIST_CB / "1h" / f"{COIN_TO_CB.get(coin, coin+'-USD')}.parquet"
        kr = HIST_KR / "1h" / f"{COIN_TO_KR.get(coin, coin+'USD')}.parquet"
    else:
        cb = HIST_CB / "1d" / f"{COIN_TO_CB.get(coin, coin+'-USD')}.parquet"
        # kraken daily may be under 1d or a different layout
        kr_cands = [
            HIST_KR / "1d" / f"{COIN_TO_KR.get(coin, coin+'USD')}.parquet",
            HIST_KR / f"{COIN_TO_KR.get(coin, coin+'USD')}.parquet",
        ]
        kr = next((p for p in kr_cands if p.exists()), kr_cands[0])
    rows = _load_parquet_closes(str(cb)) if cb.exists() else tuple()
    if rows:
        return rows
    if kr.exists():
        return _load_parquet_closes(str(kr))
    return tuple()


def _last_closed_before(rows, entry: datetime, n=1):
    """rows are (bar_end, close) ascending. Return last n closes with bar_end <= entry."""
    if not rows or entry is None:
        return []
    # binary search
    lo, hi = 0, len(rows)
    while lo < hi:
        mid = (lo + hi) // 2
        if rows[mid][0] <= entry:
            lo = mid + 1
        else:
            hi = mid
    end = lo
    start = max(0, end - n)
    return list(rows[start:end])


@lru_cache(maxsize=1)
def _event_denver_dates():
    p = EVENTS
    if not p.exists():
        return None
    dates = set()
    with p.open() as f:
        for row in csv.DictReader(f):
            d = (row.get("date") or "").strip()
            t = (row.get("time_et") or "00:00").strip()
            if not d:
                continue
            try:
                if len(t.split(":")) == 2:
                    t = t + ":00"
                dt = datetime.fromisoformat(f"{d}T{t}").replace(tzinfo=NY)
                dates.add(dt.astimezone(DENVER).date())
            except Exception:
                continue
    return frozenset(dates)


@lru_cache(maxsize=1)
def _spread_rows():
    p = SPREAD_LOG
    if not p.exists():
        return tuple()
    out = []
    with p.open() as f:
        for row in csv.DictReader(f):
            raw = (row.get("utc") or "").strip()
            if not raw or raw.startswith("#"):
                continue
            try:
                dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=UTC)
                dt = dt.astimezone(UTC)
                asset = (row.get("asset") or "").upper()
                bps = float(row["spread_bps"])
            except Exception:
                continue
            out.append((dt, asset, bps))
    out.sort()
    return tuple(out)


def _spread_at(coin: str, entry: datetime):
    rows = _spread_rows()
    if not rows or entry is None:
        return None
    aliases = {coin.upper(), COIN_TO_CB.get(coin.upper(), "").split("-")[0]}
    if coin.upper() in ("BTC", "XBT"):
        aliases |= {"BTC", "XBT"}
    if coin.upper() in ("DOGE", "XDG"):
        aliases |= {"DOGE", "XDG"}
    lo, hi = 0, len(rows)
    while lo < hi:
        mid = (lo + hi) // 2
        if rows[mid][0] < entry:
            lo = mid + 1
        else:
            hi = mid
    for i in range(lo - 1, -1, -1):
        if rows[i][1] in aliases:
            return rows[i][2]
        # don't walk the entire file; stop after 2000 rows without a match near this time
        if lo - i > 5000:
            break
    return None


def market_facts(coin: str, entry_time) -> dict:
    entry = parse_ts(entry_time) if not isinstance(entry_time, datetime) else entry_time.astimezone(UTC)
    facts = {
        "trend": "missing",
        "volatility": "missing",
        "spread": "missing",
        "recent_move": "missing",
        "time_of_day": "missing",
        "event_day_flag": "missing",
    }
    if entry is None:
        return facts
    facts["time_of_day"] = f"{entry.astimezone(DENVER).hour:02d}"
    ev = _event_denver_dates()
    if ev is None:
        facts["event_day_flag"] = "missing"
    else:
        facts["event_day_flag"] = "yes" if entry.astimezone(DENVER).date() in ev else "no"

    hourly = _closes_for(coin, "1h")
    daily = _closes_for(coin, "1d")
    used = hourly if hourly else daily
    tf = "1h" if hourly else ("1d" if daily else None)

    if tf == "1h":
        # 25 closes to get 24 returns; need close now and close 24h earlier
        last25 = _last_closed_before(hourly, entry, 169)
        if len(last25) >= 25:
            r = last25[-1][1] / last25[-25][1] - 1.0
            if r >= 0.010:
                facts["trend"] = "up"
            elif r <= -0.010:
                facts["trend"] = "down"
            else:
                facts["trend"] = "flat"
        if len(last25) >= 2:
            facts["recent_move"] = f"{last25[-1][1] / last25[-2][1] - 1.0:.6f}"
        if len(last25) >= 169:
            rets24 = [last25[-24 + i][1] / last25[-25 + i][1] - 1.0 for i in range(24)]
            rets168 = [last25[-168 + i][1] / last25[-169 + i][1] - 1.0 for i in range(168)]
            s24, s168 = _std(rets24), _std(rets168)
            if s24 is not None and s168 is not None and s168 > 0:
                if s24 >= 1.5 * s168:
                    facts["volatility"] = "high"
                elif s24 <= 0.7 * s168:
                    facts["volatility"] = "low"
                else:
                    facts["volatility"] = "normal"
        elif len(last25) >= 25 and facts["volatility"] == "missing":
            # not enough for 7d baseline
            pass
    elif tf == "1d":
        last21 = _last_closed_before(daily, entry, 21)
        if len(last21) >= 2:
            r = last21[-1][1] / last21[-2][1] - 1.0
            facts["recent_move"] = f"{r:.6f}"
            if r >= 0.010:
                facts["trend"] = "up"
            elif r <= -0.010:
                facts["trend"] = "down"
            else:
                facts["trend"] = "flat"
        if len(last21) >= 21:
            rets5 = [last21[-5 + i][1] / last21[-6 + i][1] - 1.0 for i in range(5)]
            rets20 = [last21[-20 + i][1] / last21[-21 + i][1] - 1.0 for i in range(20)]
            s5, s20 = _std(rets5), _std(rets20)
            if s5 is not None and s20 is not None and s20 > 0:
                if s5 >= 1.5 * s20:
                    facts["volatility"] = "high"
                elif s5 <= 0.7 * s20:
                    facts["volatility"] = "low"
                else:
                    facts["volatility"] = "normal"

    sp = _spread_at(coin, entry)
    if sp is not None:
        facts["spread"] = f"{sp:.4f}"
    return facts


def pattern_tag(side: str, facts: dict) -> str:
    ev = facts.get("event_day_flag")
    if ev == "yes":
        return "event_day_entry"
    try:
        if facts.get("spread") not in (None, "", "missing") and float(facts["spread"]) >= 20.0:
            return "wide_spread"
    except ValueError:
        pass
    try:
        if facts.get("recent_move") not in (None, "", "missing") and abs(float(facts["recent_move"])) >= 0.030:
            return "large_prior_move"
    except ValueError:
        pass
    side_l = (side or "").strip().lower()
    tr = facts.get("trend")
    if tr == "down" and side_l == "long":
        return "against_trend"
    if tr == "up" and side_l == "short":
        return "against_trend"
    if facts.get("volatility") == "high":
        return "high_vol"
    measured = any(
        facts.get(k) not in (None, "", "missing")
        for k in ("trend", "recent_move", "spread", "event_day_flag", "volatility")
    )
    if measured:
        return "residual"
    return "missing"


def lesson_for(tag: str) -> str:
    return LESSONS.get(tag, LESSONS["missing"])


def record_id(method, coin, side, entry_time, exit_time, net_usd) -> str:
    raw = f"{method}|{coin}|{side}|{entry_time}|{exit_time}|{net_usd}"
    return "L-" + hashlib.sha256(raw.encode()).hexdigest()[:16]


def tag_and_facts(coin, side, entry_time) -> tuple[dict, str, str]:
    facts = market_facts(coin, entry_time)
    tag = pattern_tag(side, facts)
    return facts, tag, lesson_for(tag)
