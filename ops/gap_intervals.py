#!/usr/bin/env python3
"""Clean excluded-gap intervals from ops/INCIDENTS.csv, for ruling R1 (GAP-RULE).

Read-only helper. Never writes INCIDENTS.csv, never touches trades, entries, exits, costs or specs.
Written 2026-12-04 by the Lead Technician. Usage note: ops/GAP-INTERVALS.md

Semantics
  * Every window is HALF-OPEN [start, end): a timestamp t is "in a gap" when start <= t < end.
  * Times are exact to the second only (INCIDENTS.csv stores whole seconds). Use --pad-s 2 (or pad_s=2) to be safe.
  * Pause windows (apply to EVERY data source): rows of type vm_pause, watchdog_gap, event_loop_stall, box_reboot,
    data_gap. Overlapping/adjacent windows from different detectors are merged into one.
  * Venue windows (apply to ONE venue, in addition to the pause windows): rows of type venue_stale and stale_quotes that
    name that venue (stale_quotes = resume-time keepalive rows that repeat pre-pause quotes).
  * Ignored on purpose (not data holes): target_stale, target_down, slow_fleet_run, missed_daily_pull, schedule_drift,
    script_error, systemd_watchdog, reclassification_note.
  * Default is CONSERVATIVE: the union of all detectors. The watchdog detector only knows "last heartbeat to first
    heartbeat" (cron runs every 2 min), so its edges can be up to ~2 min wider than the true silence.
    --tight (tight=True) drops a watchdog window that overlaps a data-derived window (pulse-logger / backfill from data).
  * An episode still in progress is not in the file yet (rows are written on resume). Re-run before scoring.

CLI
  python3 gap_intervals.py                       # all-source pause windows, table
  python3 gap_intervals.py --venue binanceus     # pause windows + binanceus-only windows
  python3 gap_intervals.py --all-venues          # one block per venue
  python3 gap_intervals.py --since 2026-12-04T00:00:00-07:00 --until 2026-12-05T00:00:00-07:00 --pad-s 2 --format csv
  python3 gap_intervals.py --paused-between 2026-12-04T09:00:00-07:00 2026-12-04T12:00:00-07:00 --venue kraken
  python3 gap_intervals.py --extend-from 2026-12-05T00:00:00-07:00 --live-seconds 86400 --venue kraken
Python
  import sys; sys.path.insert(0, '<brain-root>/ops'); import gap_intervals as g
  W = g.get_windows(venue='kraken', pad_s=2)       # list of (start_epoch, end_epoch)
  g.in_gap(t, W); g.paused_seconds(a, b, W); g.extend_window(a, 86400, W); g.clip_trade(a, b, W)
"""
from __future__ import annotations
import argparse, csv, datetime as dt, json, os, re, sys
from zoneinfo import ZoneInfo

TZ = ZoneInfo("America/Denver")
UTC = dt.timezone.utc
DEFAULT_PATH = "<brain-root>/ops/INCIDENTS.csv"
PAUSE_TYPES = {"vm_pause", "watchdog_gap", "event_loop_stall", "box_reboot", "data_gap"}
VENUE_TYPES = {"venue_stale", "stale_quotes"}
VENUES = ["binanceus", "coinbase", "kraken", "gemini", "bitstamp", "okxus"]
PRECISE_DETECTORS = ("pulse-logger", "Technician backfill", "Technician data review")  # data-derived edges


def to_epoch(x) -> float:
    """Accept epoch seconds, datetime, or ISO string (naive strings are read as America/Denver)."""
    if isinstance(x, (int, float)): return float(x)
    if isinstance(x, dt.datetime):
        return (x if x.tzinfo else x.replace(tzinfo=TZ)).timestamp()
    d = dt.datetime.fromisoformat(str(x).strip().replace("Z", "+00:00"))
    return (d if d.tzinfo else d.replace(tzinfo=TZ)).timestamp()


def iso_mst(e: float) -> str: return dt.datetime.fromtimestamp(e, TZ).isoformat(timespec="seconds")
def iso_utc(e: float) -> str: return dt.datetime.fromtimestamp(e, UTC).isoformat(timespec="seconds").replace("+00:00", "Z")


def _rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def _venues_in(row):
    """{venue: until_epoch_or_None}; reads '<venue> (... until HH:MM:SS)' from the affected text of stale_quotes rows."""
    a = row.get("affected", "") or ""
    out = {}
    day = to_epoch(row["start"])
    for v in VENUES:
        m = re.search(rf"\b{v}\b(?:/[0-9-]+\.csv\.gz)?\s*(\(([^)]*)\))?", a)
        if not m and f"raw/quotes/{v}/" not in a: continue
        until = None
        if m and m.group(2):
            u = re.search(r"until (\d\d:\d\d:\d\d)", m.group(2))
            if u:
                d0 = dt.datetime.fromtimestamp(day, TZ).date()
                h, mi, s = map(int, u.group(1).split(":"))
                until = dt.datetime(d0.year, d0.month, d0.day, h, mi, s, tzinfo=TZ).timestamp()
        out[v] = until
    return out


def _merge(ws, pad_s=0.0, min_s=0.0):
    ws = sorted((a - pad_s, b + pad_s) for a, b in ws if b > a and (b - a) >= min_s)
    out = []
    for a, b in ws:
        if out and a <= out[-1][1]: out[-1] = (out[-1][0], max(out[-1][1], b))
        else: out.append((a, b))
    return out


def load_events(path=None):
    """Raw parsed events: dicts(start, end, type, scope('all'|venue), precise(bool), src_row)."""
    ev = []
    for r in _rows(path or os.environ.get("INCIDENTS_CSV") or DEFAULT_PATH):
        typ = r["type"]; a, b = to_epoch(r["start"]), to_epoch(r["end"])
        precise = r["detected_by"].startswith(PRECISE_DETECTORS)
        if typ in PAUSE_TYPES:
            ev.append(dict(start=a, end=b, type=typ, scope="all", precise=precise, detected_by=r["detected_by"]))
        elif typ in VENUE_TYPES:
            for v, until in _venues_in(r).items():
                ev.append(dict(start=a, end=(min(b, until) if until and until > a else b), type=typ, scope=v,
                               precise=precise, detected_by=r["detected_by"]))
    return ev


def get_windows(venue=None, since=None, until=None, pad_s=0.0, min_s=0.0, tight=False, path=None, with_detail=False):
    """Merged half-open excluded windows [(start_epoch, end_epoch), ...] for a venue (None = all-source pauses only)."""
    ev = load_events(path)
    pause = [e for e in ev if e["scope"] == "all"]
    if tight:
        prec = [(e["start"], e["end"]) for e in pause if e["precise"]]
        pause = [e for e in pause if e["precise"] or not any(e["start"] < pb and pa < e["end"] for pa, pb in prec)]
    use = pause + ([e for e in ev if e["scope"] == venue] if venue else [])
    W = _merge([(e["start"], e["end"]) for e in use], pad_s, min_s)
    lo = to_epoch(since) if since is not None else None
    hi = to_epoch(until) if until is not None else None
    if lo is not None or hi is not None:
        W = [(max(a, lo) if lo is not None else a, min(b, hi) if hi is not None else b) for a, b in W
             if (hi is None or a < hi) and (lo is None or b > lo)]
    return (W, use) if with_detail else W


def in_gap(t, windows) -> bool:
    t = to_epoch(t)
    return any(a <= t < b for a, b in windows)


def paused_seconds(start, end, windows) -> float:
    """Total excluded seconds inside [start, end)."""
    s, e = to_epoch(start), to_epoch(end)
    return sum(max(0.0, min(b, e) - max(a, s)) for a, b in windows)


def overlaps(start, end, windows) -> bool:
    """True when [start, end) touches any gap (use for 'no trade opened/scored on data inside a gap')."""
    s, e = to_epoch(start), to_epoch(end)
    return any(a < e and s < b for a, b in windows)


clip_trade = overlaps  # alias: a trade whose [entry, exit) overlaps a gap is not scoreable under R1


def extend_window(start, live_seconds, windows) -> float:
    """End epoch such that [start, end) contains `live_seconds` of NON-gap time (R1: extend forward window by paused time).
    Gaps that fall in the extension are also skipped, so the result is exact, not a one-pass estimate."""
    t = to_epoch(start); need = float(live_seconds)
    for a, b in sorted(windows):
        if b <= t: continue
        if a > t:
            live = a - t
            if live >= need: return t + need
            need -= live; t = a
        t = max(t, b)
    return t + need


def _table(W, label):
    lines = [f"# scope={label}  windows={len(W)}  total_excluded_s={sum(b-a for a,b in W):.0f}  half-open [start,end)"]
    for a, b in W:
        lines.append(f"{iso_mst(a)}  ->  {iso_mst(b)}   {b-a:7.0f}s   (UTC {iso_utc(a)} -> {iso_utc(b)})")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--venue"); ap.add_argument("--all-venues", action="store_true")
    ap.add_argument("--since"); ap.add_argument("--until")
    ap.add_argument("--pad-s", type=float, default=0.0); ap.add_argument("--min-s", type=float, default=0.0)
    ap.add_argument("--tight", action="store_true"); ap.add_argument("--path")
    ap.add_argument("--format", choices=["table", "csv", "json"], default="table")
    ap.add_argument("--paused-between", nargs=2, metavar=("START", "END"))
    ap.add_argument("--extend-from"); ap.add_argument("--live-seconds", type=float)
    a = ap.parse_args(argv)
    scopes = VENUES if a.all_venues else [a.venue]
    out = {}
    for v in scopes:
        W = get_windows(v, a.since, a.until, a.pad_s, a.min_s, a.tight, a.path)
        out[v or "ALL-SOURCES"] = W
        if a.paused_between:
            print(f"{v or 'ALL-SOURCES'}: paused_seconds={paused_seconds(*a.paused_between, W):.0f} in [{a.paused_between[0]}, {a.paused_between[1]})"); continue
        if a.extend_from:
            if a.live_seconds is None: ap.error("--extend-from needs --live-seconds")
            e = extend_window(a.extend_from, a.live_seconds, W)
            print(f"{v or 'ALL-SOURCES'}: start={iso_mst(to_epoch(a.extend_from))} live_seconds={a.live_seconds:.0f} -> end={iso_mst(e)} (UTC {iso_utc(e)}); "
                  f"paused inside={paused_seconds(a.extend_from, e, W):.0f}s"); continue
        if a.format == "table": print(_table(W, v or "ALL-SOURCES"))
    if a.paused_between or a.extend_from: return 0
    if a.format == "csv":
        w = csv.writer(sys.stdout); w.writerow(["scope", "start_mst", "end_mst", "start_utc", "end_utc", "start_epoch", "end_epoch", "duration_s"])
        for k, W in out.items():
            for s, e in W: w.writerow([k, iso_mst(s), iso_mst(e), iso_utc(s), iso_utc(e), f"{s:.0f}", f"{e:.0f}", f"{e-s:.0f}"])
    elif a.format == "json":
        print(json.dumps({k: [{"start_mst": iso_mst(s), "end_mst": iso_mst(e), "start_utc": iso_utc(s), "end_utc": iso_utc(e),
                               "start_epoch": s, "end_epoch": e, "duration_s": e - s} for s, e in W] for k, W in out.items()}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
