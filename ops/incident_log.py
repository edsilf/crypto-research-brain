#!/usr/bin/env python3
"""Append-only box incident log.

Path: <brain-root>/ops/INCIDENTS.csv
(override with env INCIDENTS_CSV, for tests).

Header: start,end,duration_s,type,detected_by,affected,cause,fix,notes
Timestamps are America/Denver ISO with offset (e.g. 2026-12-04T00:16:15-07:00).

Writes are flock-guarded and append-only. Existing rows are never rewritten
or deleted. A write is skipped (deduped) when start, end, type and detected_by already exist — one row per episode per detector.

CLI: python3 incident_log.py --start-epoch S --end-epoch E --type T \
       --detected-by D --affected A --cause C [--fix F] [--notes N]
Returns 0 whether it appended or deduped; 1 only on a write error.
Never messages anyone. Does not trade.
"""
from __future__ import annotations

import argparse, csv, datetime as dt, fcntl, os, re, sys, time
from zoneinfo import ZoneInfo

TZ = ZoneInfo("America/Denver")
DEFAULT_PATH = "<brain-root>/ops/INCIDENTS.csv"
HEADER = ["start", "end", "duration_s", "type", "detected_by", "affected", "cause", "fix", "notes"]


def _path(path=None):
    return path or os.environ.get("INCIDENTS_CSV") or DEFAULT_PATH


def iso(ts) -> str:
    """Normalize a timestamp to America/Denver ISO with offset, no microseconds."""
    if ts is None or ts == "":
        return ""
    if isinstance(ts, (int, float)):
        d = dt.datetime.fromtimestamp(float(ts), TZ)
    elif isinstance(ts, dt.datetime):
        d = ts if ts.tzinfo else ts.replace(tzinfo=TZ)
        d = d.astimezone(TZ)
    else:
        s = str(ts).strip()
        s = re.sub(r"([+-]\d{2})(\d{2})$", r"\1:\2", s)  # -0700 -> -07:00
        s = s.replace("Z", "+00:00")
        d = None
        for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S.%f%z",
                    "%Y-%m-%d %H:%M:%S%z", "%Y-%m-%d %H:%M:%S %Z",
                    "%Y-%m-%d %H:%M:%S"):
            try:
                d = dt.datetime.strptime(s, fmt)
                break
            except ValueError:
                continue
        if d is None:
            try:
                d = dt.datetime.fromisoformat(s)
            except ValueError:
                raise ValueError(f"unrecognized timestamp: {ts!r}")
        if d.tzinfo is None:
            d = d.replace(tzinfo=TZ)
        d = d.astimezone(TZ)
    return d.replace(microsecond=0).isoformat()


def _epoch(iso_s: str) -> float | None:
    if not iso_s:
        return None
    return dt.datetime.fromisoformat(iso_s).timestamp()


def append_incident(start, end, typ, detected_by, affected, cause, fix="", notes="",
                    duration_s=None, path=None) -> bool:
    """Append one row. Returns True if written, False if deduped. Raises on I/O errors after retries."""
    path = _path(path)
    start_s, end_s = iso(start), iso(end)
    if duration_s is None:
        a, b = _epoch(start_s), _epoch(end_s)
        duration_s = int(round(b - a)) if a is not None and b is not None else ""
    else:
        duration_s = int(duration_s)
    row = [start_s, end_s, str(duration_s), str(typ), str(detected_by),
           str(affected), str(cause), str(fix), str(notes)]
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    lock_path = path + ".lock"
    fd = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        if not os.path.exists(path) or os.path.getsize(path) == 0:
            with open(path, "w", newline="") as f:
                csv.writer(f, lineterminator="\n").writerow(HEADER)
                f.flush(); os.fsync(f.fileno())
        with open(path, newline="") as f:
            for existing in csv.DictReader(f):
                # Episode key: start, end, type, detected_by (same window from the same writer).
                if (existing.get("start"), existing.get("end"), existing.get("type"), existing.get("detected_by")) == (start_s, end_s, str(typ), str(detected_by)):
                    return False
        with open(path, "a", newline="") as f:
            csv.writer(f, lineterminator="\n").writerow(row)
            f.flush(); os.fsync(f.fileno())
        return True
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN)
        os.close(fd)


def main(argv=None):
    p = argparse.ArgumentParser(description="Append one row to the append-only incident log.")
    p.add_argument("--start"); p.add_argument("--end")
    p.add_argument("--start-epoch", type=float); p.add_argument("--end-epoch", type=float)
    p.add_argument("--type", dest="typ", required=True)
    p.add_argument("--detected-by", required=True)
    p.add_argument("--affected", default="")
    p.add_argument("--cause", default="")
    p.add_argument("--fix", default="")
    p.add_argument("--notes", default="")
    p.add_argument("--duration-s", type=int, default=None)
    p.add_argument("--path", default=None)
    args = p.parse_args(argv)
    start = args.start_epoch if args.start_epoch is not None else args.start
    end = args.end_epoch if args.end_epoch is not None else args.end
    if start is None or end is None:
        p.error("need --start/--end or --start-epoch/--end-epoch")
    try:
        wrote = append_incident(start, end, args.typ, args.detected_by, args.affected,
                                args.cause, args.fix, args.notes, args.duration_s, args.path)
    except Exception as e:
        print(f"incident_log: failed: {e!r}", file=sys.stderr)
        return 1
    print("appended" if wrote else "deduped")
    return 0


if __name__ == "__main__":
    sys.exit(main())
