#!/usr/bin/env python3
"""Sunday honesty check. Thresholds are fixed in the 2026-12-04-1109-MEMORY-GATE amendment.
Failures append to <brain-root>/ALERTS.md. Never invents numbers.
"""
from __future__ import annotations

import csv
import sys
import traceback
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from memory.pattern_rules import parse_ts, _closes_for, _last_closed_before, DENVER, UTC

ROOT = Path("<brain-root>")
SKIPS = ROOT / "memory/gate_skips.csv"
LOSSES = ROOT / "memory/losses.csv"
OUT_DIR = ROOT / "memory/sunday-check"
ALERTS = ROOT / "ALERTS.md"
ROSE = 0.005
DUMP = -0.005


def _label(ret):
    if ret is None:
        return "not measured", "not measured"
    if ret >= ROSE:
        return ret, "rose"
    if ret <= DUMP:
        return ret, "dumped"
    return ret, "flat"


def _price_at_or_after(coin, t, horizon):
    """Start price: last close with bar_end <= t. Later price: first close with bar_end >= t+horizon,
    preferring hourly then daily. If later bar is far beyond the horizon, still use the first closed
    bar at or after t+horizon (disclosed as the bar end). Missing if either close is absent.
    """
    target = t + horizon
    for tf in ("1h", "1d"):
        rows = _closes_for(coin, tf)
        if not rows:
            continue
        pre = _last_closed_before(rows, t, 1)
        if not pre:
            continue
        p0 = pre[-1][1]
        # first bar_end >= target
        later = None
        for end, px in rows:
            if end >= target:
                later = px
                break
        if later is None:
            return None
        return (later / p0) - 1.0
    return None


def _week_bounds(now=None):
    now = now or datetime.now(DENVER)
    # this run is intended for Sunday ~18:00 MST; if run another day, still use the most recent Sunday 18:00
    # find last Sunday 18:00 MST <= now (or today if Sunday and now>=18:00)
    d = now.astimezone(DENVER)
    # weekday: Mon=0 ... Sun=6
    days_since_sun = (d.weekday() + 1) % 7
    sunday = (d - timedelta(days=days_since_sun)).replace(hour=18, minute=0, second=0, microsecond=0)
    if sunday > d:
        sunday -= timedelta(days=7)
    start = sunday - timedelta(days=7)
    return start, sunday


def _alert(msg):
    ts = datetime.now(DENVER).strftime("%Y-%m-%d %H:%M:%S %Z")
    ALERTS.parent.mkdir(parents=True, exist_ok=True)
    with ALERTS.open("a") as f:
        f.write(f"\n## [{ts}] [Crypto Backtester] Sunday honesty check failure\n\n{msg}\n")


def main():
    try:
        start, end = _week_bounds()
        out = OUT_DIR / f"{end.date().isoformat()}.md"
        OUT_DIR.mkdir(parents=True, exist_ok=True)

        skips = []
        if SKIPS.exists() and SKIPS.stat().st_size:
            with SKIPS.open() as f:
                for r in csv.DictReader(f):
                    if (r.get("action") or "") not in ("skip", "skip_after_recheck"):
                        continue
                    t = parse_ts(r.get("timestamp") or r.get("candidate_entry_time"))
                    if t is None:
                        continue
                    td = t.astimezone(DENVER)
                    if start < td <= end:
                        skips.append((r, t))
        else:
            # first weeks may have no skips file
            pass

        skip_rows = []
        n_meas = 0
        n_rose = 0
        for r, t in skips:
            r60 = _price_at_or_after(r.get("coin"), t, timedelta(minutes=60))
            r24 = _price_at_or_after(r.get("coin"), t, timedelta(hours=24))
            v60, l60 = _label(r60)
            v24, l24 = _label(r24)
            if l60 != "not measured":
                n_meas += 1
                if l60 == "rose":
                    n_rose += 1
            skip_rows.append({
                "coin": r.get("coin"), "method": r.get("method"),
                "score": r.get("score"), "matched_record_id": r.get("matched_record_id"),
                "skip_time": t.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "ret_60m": "not measured" if v60 == "not measured" else f"{v60:.6f}",
                "label_60m": l60,
                "ret_24h": "not measured" if v24 == "not measured" else f"{v24:.6f}",
                "label_24h": l24,
            })

        # cleared paper losses in the window
        cleared = []
        if LOSSES.exists() and LOSSES.stat().st_size:
            # memory of pattern tags with exit <= a given entry: build from all losses
            prior = []
            with LOSSES.open() as f:
                all_loss = list(csv.DictReader(f))
            for r in all_loss:
                xt = parse_ts(r.get("exit_time"))
                if xt is None:
                    continue
                xd = xt.astimezone(DENVER)
                if not (start < xd <= end):
                    continue
                if (r.get("source") or "") != "paper":
                    # honesty check of cleared trades that lost: paper live/ungated
                    continue
                tag = r.get("pattern_tag") or "missing"
                et = parse_ts(r.get("entry_time"))
                already = "not measured"
                if tag and tag != "missing" and et is not None:
                    already = "no"
                    for q in all_loss:
                        if q.get("record_id") == r.get("record_id"):
                            continue
                        if (q.get("pattern_tag") or "") != tag:
                            continue
                        qe = parse_ts(q.get("exit_time"))
                        if qe is not None and qe <= et:
                            already = "yes"
                            break
                cleared.append({
                    "record_id": r.get("record_id"),
                    "method": r.get("method"),
                    "coin": r.get("coin"),
                    "pattern_tag": tag,
                    "pattern_already_in_memory": already,
                    "net_usd": r.get("net_usd"),
                })

        if n_meas >= 1 and (n_rose / n_meas) > 0.20:
            line1 = f"MORE THAN 1 IN 5 SKIPS ROSE over the next 60 minutes ({n_rose} of {n_meas})."
        elif n_meas == 0:
            line1 = "not measured: no skips with a measured 60-minute outcome in this week."
        else:
            line1 = f"60-minute skip outcomes: {n_rose} of {n_meas} rose (fraction {n_rose/n_meas:.4f}, not more than 1 in 5)."

        lines = [
            line1,
            "",
            f"# Sunday honesty check — week ending {end.strftime('%Y-%m-%d %H:%M %Z')}",
            "",
            f"Window: {start.strftime('%Y-%m-%d %H:%M %Z')} exclusive to {end.strftime('%Y-%m-%d %H:%M %Z')} inclusive.",
            "Thresholds (amendment 2026-12-04-1109-MEMORY-GATE): rose >= +0.50%, dumped <= -0.50%, else flat.",
            "A skip counts in the line-1 ratio only when the 60-minute return is measured.",
            "Prices from local raw/history Coinbase (hourly BTC/ETH/SOL, else daily) last close <= skip time vs first close at or after t+horizon.",
            "",
            f"## Skips this week (n={len(skip_rows)})",
            "",
            "| coin | method | score | matched_record_id | skip_time | ret_60m | label_60m | ret_24h | label_24h |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        if not skip_rows:
            lines.append("| not measured | not measured | not measured | not measured | not measured | not measured | not measured | not measured | not measured |")
        else:
            for r in skip_rows:
                lines.append(
                    f"| {r['coin']} | {r['method']} | {r['score']} | {r['matched_record_id']} | {r['skip_time']} "
                    f"| {r['ret_60m']} | {r['label_60m']} | {r['ret_24h']} | {r['label_24h']} |"
                )
        lines += [
            "",
            f"## Cleared paper losses this week (n={len(cleared)})",
            "",
            "| record_id | method | coin | pattern_tag | pattern_already_in_memory | net_usd |",
            "|---|---|---|---|---|---|",
        ]
        if not cleared:
            lines.append("| not measured | not measured | not measured | not measured | not measured | not measured |")
        else:
            for r in cleared:
                lines.append(
                    f"| {r['record_id']} | {r['method']} | {r['coin']} | {r['pattern_tag']} | {r['pattern_already_in_memory']} | {r['net_usd']} |"
                )
        lines.append("")
        out.write_text("\n".join(lines))
        print(f"wrote {out}")
        print(line1)
        return 0
    except Exception:
        _alert("sunday_check.py failed:\n\n```\n" + traceback.format_exc() + "\n```")
        raise


if __name__ == "__main__":
    raise SystemExit(main())
