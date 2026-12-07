"""Append-only equity snapshots and carry-over backfill of equity_after. Logging only; no trading rules."""
from __future__ import annotations

import csv
import os
from collections import defaultdict
from . import config, book as B

EQUITY_TRADE_COLS = ("equity_after", "equity_after_source")
SNAP_COLS = ["timestamp", "run_id", "book", "method", "version", "segment", "profile",
             "equity", "cash", "n_open", "day_start_equity", "source"]

ARCHIVE_COINS = [
    "AAVE", "ADA", "APT", "ATOM", "AVAX", "BCH", "BTC", "DOGE", "DOT", "ETC", "ETH",
    "FIL", "HBAR", "LINK", "LTC", "MATIC", "POL", "NEAR", "SHIB", "SOL", "SUI", "UNI", "XLM", "XRP",
]


def _num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def backfill_equity_on_rows(rows):
    """Fill empty equity_after from BANKROLL + cumulative realised primary pnl, per (method, book).
    Closed rows only. Open rows stay 'not measured' unless already set. Does not overwrite live values.
    """
    # event time: exit_time for closed, entry_time for open
    groups = defaultdict(list)
    for i, r in enumerate(rows):
        groups[(r.get("method") or "", r.get("book") or "")].append(i)
    for key, idxs in groups.items():
        running = config.BANKROLL
        # process in file order within the group (append-only chronology)
        for i in idxs:
            r = rows[i]
            if (r.get("equity_after") not in (None, "")) and (r.get("equity_after_source") not in (None, "", "not measured")):
                # already set (live or earlier backfill)
                if (r.get("status") or "") == "closed":
                    pnl = _num(r.get("pnl"))
                    if pnl is not None:
                        running = config.BANKROLL  # do not double-count; if live exists, reset running from this equity if closed
                        # keep running consistent: after this closed fill, equity should be equity_after if it excludes open marks...
                        # live equity includes open marks; backfill for closed is realised-only. Do not mix.
                continue
            if (r.get("status") or "") == "closed":
                pnl = _num(r.get("pnl"))
                if pnl is None:
                    r["equity_after"] = "not measured"
                    r["equity_after_source"] = "not measured"
                    continue
                running = running + pnl
                r["equity_after"] = f"{running:.6f}"
                r["equity_after_source"] = "backfilled"
            else:
                r["equity_after"] = "not measured"
                r["equity_after_source"] = "not measured"
    return rows


def ensure_equity_schema(path, cols):
    """If header lacks equity columns, archive and carry rows with backfilled equity_after. Returns n backfilled."""
    cols = list(cols)
    if not os.path.exists(path):
        return 0
    with open(path, newline="") as f:
        head = next(csv.reader(f), None)
        f.seek(0)
        rows = list(csv.DictReader(f)) if head else []
    if head is None:
        return 0
    missing = [c for c in EQUITY_TRADE_COLS if c not in head]
    need_fill = missing or any(
        (r.get("equity_after") in (None, "") and (r.get("status") == "closed")) for r in rows
    )
    if not need_fill and not missing:
        return 0
    import datetime as dt, time
    stamp = dt.datetime.fromtimestamp(time.time(), dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    archived = path[:-4] + f".pre-schema-{stamp}.csv"
    os.rename(path, archived)
    rows = backfill_equity_on_rows(rows)
    n = sum(1 for r in rows if r.get("equity_after_source") == "backfilled")
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if r.get(k) is None else r[k]) for k in cols})
    return n


def append_snapshots(timestamp, run_id, state, methods, marks, source="live"):
    os.makedirs(config.EQUITY_DIR, exist_ok=True)
    rows = []
    for m in methods:
        key = f"{m.name}@{m.version}"
        mst = state.get("methods", {}).get(key) or {}
        books = [("strategy", mst.get("strategy")), ("random_control", mst.get("control"))]
        for xb in getattr(m, "extra_books", []) or []:
            books.append((xb, mst.get(xb)))
        for bn, sh in (("shadow_gated", mst.get("shadow_gated")), ("shadow_ungated", mst.get("shadow_ungated"))):
            books.append((bn, sh))
        for bookname, bk in books:
            if not bk:
                continue
            prim = None
            try:
                from . import profiles as PF
                prim = PF.primary(bk.get("segment") or m.segment)
            except Exception:
                prim = "passfail"
            eq = B.equity(bk, marks or {}, prim)
            cash = (bk.get("cash") or {}).get(prim)
            rows.append(dict(
                timestamp=timestamp, run_id=run_id, book=bookname, method=m.name, version=m.version,
                segment=m.segment, profile=prim,
                equity=("not measured" if eq is None else f"{eq:.6f}"),
                cash=("not measured" if cash is None else f"{cash:.6f}"),
                n_open=len(bk.get("open") or []),
                day_start_equity=("" if bk.get("day_start_equity") is None else f"{bk['day_start_equity']:.6f}"),
                source=source,
            ))
    if not rows:
        return 0
    new = not os.path.exists(config.EQUITY_SNAPSHOTS)
    with open(config.EQUITY_SNAPSHOTS, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=SNAP_COLS)
        if new:
            w.writeheader()
        for r in rows:
            w.writerow(r)
    return len(rows)


def per_coin_for_method(m, trades_rows, universe_coins):
    """Report per-coin closed/open stats for the strategy book. No invented numbers."""
    coins = []
    seen = set()
    for c in list(ARCHIVE_COINS) + list(universe_coins or []):
        c = (c or "").upper()
        if c in ("XBT",):
            c = "BTC"
        if c in ("XDG",):
            c = "DOGE"
        if c not in seen:
            seen.add(c)
            coins.append(c)
    # include coins that actually traded but aren't in the lists
    for r in trades_rows:
        c = (r.get("coin") or "").upper()
        if c and c not in seen:
            seen.add(c)
            coins.append(c)
    out = {}
    for c in coins:
        closed = [r for r in trades_rows
                  if (r.get("coin") or "").upper() == c
                  and (r.get("book") or "strategy") == "strategy"
                  and (r.get("status") or "") == "closed"]
        opened = [r for r in trades_rows
                  if (r.get("coin") or "").upper() == c
                  and (r.get("book") or "strategy") == "strategy"
                  and (r.get("status") or "") == "open"]
        if not closed and not opened:
            out[c] = dict(n_trades=0, n_open=0, n_wins="not measured", n_losses="not measured",
                          gross_usd="not measured", net_usd="not measured", win_rate="not measured",
                          note="no trades")
            continue
        nets = [_num(r.get("pnl")) for r in closed]
        grosss = [_num(r.get("gross_pnl")) for r in closed]
        have_net = [x for x in nets if x is not None]
        n_wins = sum(1 for x in have_net if x > 0)
        n_losses = sum(1 for x in have_net if x < 0)
        out[c] = dict(
            n_trades=len(closed),
            n_open=len(opened),
            n_wins=n_wins if have_net else "not measured",
            n_losses=n_losses if have_net else "not measured",
            gross_usd=round(sum(x for x in grosss if x is not None), 6) if any(x is not None for x in grosss) else "not measured",
            net_usd=round(sum(have_net), 6) if have_net else "not measured",
            win_rate=(round(n_wins / len(have_net), 6) if have_net else "not measured"),
            note="",
        )
    return out


def load_method_trades(path, method_name):
    if not os.path.exists(path):
        return []
    with open(path, newline="") as f:
        return [r for r in csv.DictReader(f) if r.get("method") == method_name]


def write_per_coin_summary(methods, universe_coins):
    path = os.path.join(config.RESULTS_DIR, "per_coin_summary.csv")
    cols = ["method", "version", "segment", "coin", "n_trades", "n_open", "n_wins", "n_losses",
            "gross_usd", "net_usd", "win_rate", "note"]
    rows = []
    for m in methods:
        trades = load_method_trades(config.TRADES_CSV, m.name)
        byc = per_coin_for_method(m, trades, universe_coins)
        for coin, st in byc.items():
            rows.append(dict(method=m.name, version=m.version, segment=m.segment, coin=coin, **st))
    os.makedirs(config.RESULTS_DIR, exist_ok=True)
    # rewrite summary (derived table, not raw fills). Raw trades.csv is not touched.
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    return path, len(rows)
