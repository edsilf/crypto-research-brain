"""Append one paper loss to memory/losses.csv. Never deletes rows. Never guesses."""
from __future__ import annotations

import csv
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # brains/crypto
from memory.pattern_rules import tag_and_facts, record_id  # noqa: E402

LOSS_PATH = Path("<brain-root>/memory/losses.csv")
FIELDS = [
    "record_id", "method", "coin", "side", "entry_time", "entry_price",
    "exit_time", "exit_price", "net_usd",
    "trend", "volatility", "spread", "recent_move", "time_of_day", "event_day_flag",
    "entry_reason", "pattern_tag", "lesson", "source",
]


def _missing(v):
    if v is None:
        return "missing"
    s = str(v).strip()
    return "missing" if s == "" else s


def row_from_paper(trade: dict) -> dict:
    method = _missing(trade.get("method") or trade.get("method_id"))
    coin = _missing(trade.get("coin") or trade.get("asset"))
    side = _missing(trade.get("side"))
    entry_time = _missing(trade.get("entry_time"))
    exit_time = _missing(trade.get("exit_time"))
    net = trade.get("pnl") if trade.get("pnl") not in (None, "") else trade.get("net_usd_kraken", trade.get("net_usd"))
    net_s = _missing(net)
    facts, tag, lesson = tag_and_facts(coin, side, entry_time if entry_time != "missing" else None)
    rid = record_id(method, coin, side, entry_time, exit_time, net_s)
    return {
        "record_id": rid,
        "method": method,
        "coin": coin,
        "side": side,
        "entry_time": entry_time,
        "entry_price": _missing(trade.get("entry") or trade.get("entry_price") or trade.get("entry_open")),
        "exit_time": exit_time,
        "exit_price": _missing(trade.get("exit") or trade.get("exit_price") or trade.get("exit_open")),
        "net_usd": net_s,
        **facts,
        "entry_reason": _missing(trade.get("note") or trade.get("entry_reason") or trade.get("exit_reason")),
        "pattern_tag": tag,
        "lesson": lesson,
        "source": _missing(trade.get("source") or "paper"),
    }


def append_loss(trade: dict, path: Path = LOSS_PATH) -> dict | None:
    """Append if this record_id is not already present. Returns the row or None if skipped (not a loss / no exit)."""
    net_raw = trade.get("pnl") if trade.get("pnl") not in (None, "") else trade.get("net_usd_kraken", trade.get("net_usd"))
    try:
        net = float(net_raw)
    except (TypeError, ValueError):
        return None
    if net >= 0:
        return None
    if not (trade.get("exit_time") or "").strip():
        return None
    row = row_from_paper(trade)
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = set()
    write_header = not path.exists() or path.stat().st_size == 0
    if path.exists() and path.stat().st_size:
        with path.open() as f:
            for r in csv.DictReader(f):
                existing.add(r.get("record_id"))
    if row["record_id"] in existing:
        return row
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if write_header:
            w.writeheader()
        w.writerow(row)
        f.flush()
        os.fsync(f.fileno())
    return row


if __name__ == "__main__":
    # manual: pass a trades.csv path
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("<brain-root>/backtests/paper-fleet/trades.csv")
    n = 0
    with src.open() as f:
        for r in csv.DictReader(f):
            if append_loss({**r, "source": "paper"}):
                n += 1
    print("appended_or_present", n)
