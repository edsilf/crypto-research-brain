#!/usr/bin/env python3
"""Build memory/losses.csv from dashboard/all_trades.csv plus current paper-fleet closed losses.
Never invents prices or facts; writes 'missing' when a field cannot be measured.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path
from collections import Counter, defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from memory.pattern_rules import tag_and_facts, record_id, parse_ts
from memory.append_loss import FIELDS, LOSS_PATH, _missing, row_from_paper

ROOT = Path("<brain-root>")
ALL = ROOT / "dashboard/all_trades.csv"
FLEET_TRADES = ROOT / "backtests/paper-fleet/trades.csv"
FLEET_CTRL = ROOT / "backtests/paper-fleet/controls.csv"
B07_REV = ROOT / "backtests/2026-12-03-b07-15m-reversal/exports/trades_all_variants.csv"


def _norm_ts(s):
    dt = parse_ts(s)
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ") if dt else (s or "")


def _price_lookups():
    """Map (asset, entry_iso, exit_iso, variant optional) -> (entry_px, exit_px)."""
    by_key = {}
    # fleet
    for p, src in ((FLEET_TRADES, "paper"), (FLEET_CTRL, "paper")):
        if not p.exists():
            continue
        with p.open() as f:
            for r in csv.DictReader(f):
                k = (_missing(r.get("coin")).upper(), _norm_ts(r.get("entry_time")), _norm_ts(r.get("exit_time")),
                     (r.get("side") or "").lower())
                by_key[k] = (r.get("entry") or "", r.get("exit") or "", r.get("note") or "", r.get("method") or "")
    # b07 15m reversal
    if B07_REV.exists():
        with B07_REV.open() as f:
            for r in csv.DictReader(f):
                k = (_missing(r.get("asset")).upper(), _norm_ts(r.get("entry_time")), _norm_ts(r.get("exit_time")), "")
                by_key[k] = (r.get("entry_open") or "", r.get("exit_open") or "", r.get("variant") or "", "reversal-15m")
    # other batch-07 exports: entry_open/exit_open
    for p in (ROOT / "backtests").glob("2026-12-03-b07-*/exports/trades_all_variants.csv"):
        if p == B07_REV:
            continue
        with p.open() as f:
            rdr = csv.DictReader(f)
            cols = rdr.fieldnames or []
            ecol = "entry_open" if "entry_open" in cols else ("entry" if "entry" in cols else None)
            xcol = "exit_open" if "exit_open" in cols else ("exit" if "exit" in cols else None)
            if not ecol:
                continue
            for r in rdr:
                asset = _missing(r.get("asset") or r.get("coin")).upper()
                k = (asset, _norm_ts(r.get("entry_time")), _norm_ts(r.get("exit_time")), "")
                if k not in by_key:
                    by_key[k] = (r.get(ecol) or "", r.get(xcol) or "", r.get("variant") or "", "")
    return by_key


def _lookup_px(lookup, asset, entry, exit_, side):
    a = (asset or "").upper()
    e, x = _norm_ts(entry), _norm_ts(exit_)
    for k in ((a, e, x, (side or "").lower()), (a, e, x, "")):
        if k in lookup:
            return lookup[k]
    return ("", "", "", "")


def main():
    if not ALL.exists():
        print("MISSING dashboard/all_trades.csv; falling back to fleet trades.csv only")
        sources = []
    else:
        sources = [("all_trades", ALL)]
    lookup = _price_lookups()
    out_rows = []
    seen = set()

    def add(trade, default_source):
        net_raw = trade.get("net_usd") or trade.get("net_usd_kraken") or trade.get("pnl")
        try:
            net = float(net_raw)
        except (TypeError, ValueError):
            return
        if net >= 0:
            return
        if not (trade.get("exit_time") or "").strip():
            return
        row = row_from_paper({**trade, "source": trade.get("source") or default_source, "net_usd": net})
        # fill prices from lookup if missing
        if row["entry_price"] == "missing" or row["exit_price"] == "missing":
            ep, xp, note, _ = _lookup_px(lookup, row["coin"], row["entry_time"], row["exit_time"], row["side"])
            if row["entry_price"] == "missing" and ep:
                row["entry_price"] = ep
            if row["exit_price"] == "missing" and xp:
                row["exit_price"] = xp
            if row["entry_reason"] == "missing" and note:
                row["entry_reason"] = note
        # recompute record_id after price? id does not include price
        if row["record_id"] in seen:
            return
        seen.add(row["record_id"])
        out_rows.append(row)

    if sources:
        with ALL.open() as f:
            for r in csv.DictReader(f):
                add(r, r.get("source") or "backtest")
    else:
        print("all_trades missing: using fleet files")

    # union current fleet closed losses (strategy + control) so post-dashboard fills are included
    for p, src in ((FLEET_TRADES, "paper"), (FLEET_CTRL, "paper")):
        if not p.exists():
            continue
        with p.open() as f:
            for r in csv.DictReader(f):
                add({**r, "source": "paper", "method": r.get("method"), "asset": r.get("coin"),
                     "net_usd": r.get("pnl")}, "paper")

    LOSS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOSS_PATH.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for row in out_rows:
            w.writerow(row)
    tags = Counter(r["pattern_tag"] for r in out_rows)
    costs = defaultdict(float)
    for r in out_rows:
        try:
            costs[r["pattern_tag"]] += float(r["net_usd"])
        except ValueError:
            pass
    print(f"wrote {LOSS_PATH} rows={len(out_rows)}")
    print("pattern_counts", dict(tags))
    print("pattern_usd", {k: round(v, 6) for k, v in costs.items()})
    print("sources", Counter(r["source"] for r in out_rows))


if __name__ == "__main__":
    main()
