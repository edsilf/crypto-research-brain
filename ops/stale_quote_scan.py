#!/usr/bin/env python3
"""R2 stale-quote scan (amendment 2026-12-04-1252-GAP-RULE.md).

A stale run, for one venue and one pair, is a consecutive run of quote rows that:
  1. begin immediately after a gap in that pair's ts_utc (recv) of more than 60 seconds, and
  2. have chg = 0, and
  3. have bid, ask, bid_sz and ask_sz identical to the last pre-gap quote for that pair.

Reads raw/quotes/<venue>/*.csv.gz for bitstamp, coinbase, gemini, kraken, okxus only.
Never opens a Binance or Binance.US path. Never edits or deletes quote rows.
New findings are appended to ALERTS.md (append-only). Windows already listed in
ops/INCIDENTS.csv (type=stale_quotes) or in a prior ALERTS.md stale-scan line
for the same venue/path/range are not re-appended.

Paper only. No trades. No cost or verdict is computed here; this only flags rows.
"""
from __future__ import annotations

import csv
import gzip
import io
import os
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

DENVER = ZoneInfo("America/Denver")
GAP_S = 60.0
QUOTES_ROOT = Path("<brain-root>/raw/quotes")
INCIDENTS = Path("<brain-root>/ops/INCIDENTS.csv")
ALERTS = Path("<brain-root>/ALERTS.md")
SCAN_LOG = Path("<brain-root>/ops/stale_quote_scan.log")
ALLOWED_VENUES = ("bitstamp", "coinbase", "gemini", "kraken", "okxus")
BLOCKED_NAME_PARTS = ("binance", "binanceus")


def now_mst() -> str:
    return datetime.now(DENVER).strftime("%Y-%m-%d %H:%M:%S %Z")


def parse_ts(s: str):
    s = (s or "").strip()
    if not s:
        return None
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(s)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=DENVER)
    return dt


def to_denver(dt: datetime) -> datetime:
    return dt.astimezone(DENVER)


def blocked_path(path: Path) -> bool:
    parts = [x.lower() for x in path.parts]
    text = str(path).lower()
    return any(b in parts or f"/{b}/" in text or text.endswith("/" + b) for b in BLOCKED_NAME_PARTS)


def quote_files() -> list[Path]:
    out = []
    for venue in ALLOWED_VENUES:
        d = QUOTES_ROOT / venue
        if not d.is_dir():
            continue
        for f in sorted(d.glob("*.csv.gz")):
            if f.is_file() and not blocked_path(f):
                out.append(f)
        for f in sorted(d.glob("*.csv")):
            if f.is_file() and not blocked_path(f):
                out.append(f)
    return out


def load_incident_windows() -> list[tuple[str, datetime, datetime]]:
    """(venue, start, end) for stale_quotes rows. binanceus rows are recorded but unused."""
    windows = []
    if not INCIDENTS.exists():
        return windows
    with INCIDENTS.open(newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if (row.get("type") or "").strip() != "stale_quotes":
                continue
            start = parse_ts(row.get("start") or "")
            end = parse_ts(row.get("end") or "")
            if start is None or end is None:
                continue
            affected = (row.get("affected") or "") + " " + (row.get("notes") or "")
            for venue in ALLOWED_VENUES:
                if venue in affected.lower() or f"raw/quotes/{venue}" in affected:
                    windows.append((venue, start, end))
    return windows


def overlaps(a0, a1, b0, b1) -> bool:
    return a0 < b1 and b0 < a1


def load_prior_alert_keys() -> set[str]:
    keys = set()
    files = [ALERTS]
    if ALERTS.parent.is_dir():
        files.extend(sorted(ALERTS.parent.glob("ALERTS-archive-*.md")))
    for path in files:
        if not path.exists():
            continue
        for line in path.read_text(errors="replace").splitlines():
            if "stale-quote scan" not in line.lower():
                continue
            keys.add(line.strip())
            # body after the tag, so a re-run with a new timestamp still matches a moved line
            if "] " in line:
                keys.add(line.split("] ", 1)[1].strip())
    return keys


def scan_file(path: Path) -> list[dict]:
    findings = []
    opener = gzip.open if path.suffix == ".gz" or path.name.endswith(".csv.gz") else open
    with opener(path, "rt", newline="", errors="replace") as raw:
        # skip comment lines if any
        buf = io.StringIO()
        for line in raw:
            if line.lstrip().startswith("#"):
                continue
            buf.write(line)
        buf.seek(0)
        reader = csv.DictReader(buf)
        if not reader.fieldnames:
            return findings
        fields = {name.strip(): name for name in reader.fieldnames}
        needed = ("ts_utc", "venue", "pair", "bid", "ask", "bid_sz", "ask_sz", "chg")
        if any(n not in fields for n in needed):
            return findings
        state = {}
        for row in reader:
            venue = (row.get(fields["venue"]) or "").strip()
            if venue.lower() in BLOCKED_NAME_PARTS or "binance" in venue.lower():
                continue
            pair = (row.get(fields["pair"]) or "").strip()
            ts = parse_ts(row.get(fields["ts_utc"]) or "")
            if not pair or ts is None:
                continue
            try:
                vals = (
                    (row.get(fields["bid"]) or "").strip(),
                    (row.get(fields["ask"]) or "").strip(),
                    (row.get(fields["bid_sz"]) or "").strip(),
                    (row.get(fields["ask_sz"]) or "").strip(),
                )
            except Exception:
                continue
            chg = (row.get(fields["chg"]) or "").strip()
            st = state.setdefault(
                (venue, pair),
                {
                    "last_ts": None,
                    "last_vals": None,
                    "stale_start": None,
                    "stale_end": None,
                    "stale_count": 0,
                    "pre_gap_vals": None,
                    "gap_s": None,
                },
            )

            def close_run():
                if st["stale_start"] is None:
                    return
                findings.append(
                    {
                        "path": str(path),
                        "venue": venue,
                        "pair": pair,
                        "start": st["stale_start"],
                        "end": st["stale_end"],
                        "n": st["stale_count"],
                        "gap_s": st["gap_s"],
                    }
                )
                st["stale_start"] = None
                st["stale_end"] = None
                st["stale_count"] = 0
                st["pre_gap_vals"] = None
                st["gap_s"] = None

            if st["last_ts"] is not None:
                gap = (ts - st["last_ts"]).total_seconds()
                if st["stale_start"] is None:
                    if gap > GAP_S and chg == "0" and vals == st["last_vals"]:
                        st["stale_start"] = ts
                        st["stale_end"] = ts
                        st["stale_count"] = 1
                        st["pre_gap_vals"] = st["last_vals"]
                        st["gap_s"] = gap
                else:
                    if chg == "0" and vals == st["pre_gap_vals"]:
                        st["stale_end"] = ts
                        st["stale_count"] += 1
                    else:
                        close_run()
            st["last_ts"] = ts
            st["last_vals"] = vals
        for (venue, pair), st in state.items():
            if st["stale_start"] is not None:
                findings.append(
                    {
                        "path": str(path),
                        "venue": venue,
                        "pair": pair,
                        "start": st["stale_start"],
                        "end": st["stale_end"],
                        "n": st["stale_count"],
                        "gap_s": st["gap_s"],
                    }
                )
    return findings


def already_known(finding, incident_windows) -> bool:
    venue = finding["venue"]
    for v, a, b in incident_windows:
        if v == venue and overlaps(finding["start"], finding["end"], a, b):
            return True
    return False


def alert_line(groups: list[dict]) -> str:
    # one ALERTS line per path + merged time range, like the Technician format
    path = groups[0]["path"]
    pairs = sorted({g["pair"] for g in groups})
    n = sum(g["n"] for g in groups)
    start = min(g["start"] for g in groups)
    end = max(g["end"] for g in groups)
    gap_s = max((g["gap_s"] or 0) for g in groups)
    s_m = to_denver(start).strftime("%H:%M:%S")
    e_m = to_denver(end).strftime("%H:%M:%S")
    s_iso = start.astimezone(DENVER).isoformat()
    e_iso = end.astimezone(DENVER).isoformat()
    return (
        f"- {now_mst()} [Crypto Backtester stale-quote scan] {path} "
        f"{n} rows across {len(pairs)} pair(s), MST {s_m}..{e_m} "
        f"({s_iso}..{e_iso}): identical-value chg=0 run after a gap of "
        f"{gap_s:.3f} s (>60 s). Rows NOT edited or deleted; excluded from "
        f"costs and verdicts under R2."
    )


def main() -> int:
    if any(blocked_path(Path(a)) for a in sys.argv[1:]):
        print("refusing: Binance paths are not scanned", file=sys.stderr)
        return 2
    incident_windows = load_incident_windows()
    prior = load_prior_alert_keys()
    files = quote_files()
    all_findings = []
    new_findings = []
    for path in files:
        found = scan_file(path)
        all_findings.extend(found)
        for fnd in found:
            if not already_known(fnd, incident_windows):
                new_findings.append(fnd)

    # group new findings by path for ALERTS lines
    by_path = {}
    for fnd in new_findings:
        by_path.setdefault(fnd["path"], []).append(fnd)

    appended = 0
    lines_out = []
    for path, group in sorted(by_path.items()):
        line = alert_line(group)
        body = line.split("] ", 1)[1].strip() if "] " in line else line.strip()
        if line.strip() in prior or body in prior:
            continue
        lines_out.append(line)

    if lines_out:
        with ALERTS.open("a") as f:
            for line in lines_out:
                f.write(line + "\n")
                appended += 1

    n_all = len(all_findings)
    n_new = len(new_findings)
    n_known = n_all - n_new
    summary = (
        f"{now_mst()} files={len(files)} stale_runs={n_all} "
        f"already_in_INCIDENTS={n_known} new_runs={n_new} "
        f"ALERTS_appended={appended}"
    )
    with SCAN_LOG.open("a") as f:
        f.write(summary + "\n")
        for fnd in all_findings:
            flag = "NEW" if fnd in new_findings else "KNOWN"
            f.write(
                f"  {flag} {fnd['venue']} {fnd['pair']} n={fnd['n']} "
                f"gap_s={fnd['gap_s']:.3f} "
                f"{to_denver(fnd['start']).isoformat()}.."
                f"{to_denver(fnd['end']).isoformat()} {fnd['path']}\n"
            )
    print(summary)
    for fnd in all_findings:
        flag = "NEW" if fnd in new_findings else "KNOWN"
        print(
            f"  {flag} {fnd['venue']} {fnd['pair']} n={fnd['n']} "
            f"gap_s={fnd['gap_s']:.3f} "
            f"{to_denver(fnd['start']).strftime('%H:%M:%S')}.."
            f"{to_denver(fnd['end']).strftime('%H:%M:%S')} MST"
        )
    if not all_findings:
        print("  none found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
