#!/usr/bin/env python3
"""Brain-only pacing. Splits the measured burn speed into the research brain's share and everyone else's,
to estimate how long 0->100% of the weekly limit would take if ONLY the research brain ran.
Research brain = Lead Brain plus every brain seat. The CEO/Architect sits above the brain and is counted
separately (shown both ways).
  add:    brain_share.py add <brain_pct> <ceo_pct> <other_pct> [note]   (shares of the week's usage, from the usage report)
  daily:  brain_share.py daily <brain_pct> <ceo_pct> <other_pct> [note] (same, but at most one row per local calendar day;
          if a row for today already exists it prints it and adds nothing, unless --force is given)
  report: brain_share.py              (uses the latest share row + usage_speeds.py readings, and lists the dated share rows)
Costs no extra usage: shares are copied in only during round planning that is already happening."""
import csv, os, sys, subprocess
from datetime import datetime
D = os.path.dirname(os.path.abspath(__file__)); LOG = os.path.join(D, "usage-share-log.csv")
HEADER = ["timestamp_iso", "brain_pct", "ceo_pct", "other_pct", "note"]


def append_share(vals, note):
    new = not os.path.exists(LOG)
    nl = "\n"
    if not new:
        with open(LOG, "rb") as f:
            nl = "\r\n" if b"\r\n" in f.read(4096) else "\n"
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f, lineterminator=nl)
        if new: w.writerow(HEADER)
        w.writerow([datetime.now().astimezone().isoformat(timespec="minutes"), *vals, note])


def read_shares():
    if not os.path.exists(LOG):
        return []
    with open(LOG, newline="") as f:
        return [r for r in csv.DictReader(f) if (r.get("timestamp_iso") or "").strip()]


def row_date(r):
    try:
        return datetime.fromisoformat(r["timestamp_iso"].strip().replace("Z", "+00:00")).astimezone().date()
    except ValueError:
        return None


args = sys.argv[1:]
if args and args[0] in ("-h", "--help"):
    print(__doc__.strip()); sys.exit(0)
if args and args[0] == "add":
    append_share(args[1:4], " ".join(args[4:]))
    sys.exit(0)
if args and args[0] == "daily":
    force = "--force" in args
    rest = [a for a in args[1:] if a != "--force"]
    if len(rest) < 3:
        print("usage: brain_share.py daily <brain_pct> <ceo_pct> <other_pct> [note] [--force]"); sys.exit(1)
    today = datetime.now().astimezone().date()
    todays = [r for r in read_shares() if row_date(r) == today]
    if todays and not force:
        r = todays[-1]
        print(f"A share row for today ({today}) already exists: {r['timestamp_iso']} brain {r['brain_pct']}%, "
              f"CEO {r['ceo_pct']}%, other {r['other_pct']}%. Nothing added (use --force to add another).")
        sys.exit(0)
    append_share(rest[:3], " ".join(rest[3:]))
    print(f"Added daily share row for {today}.")
    sys.exit(0)

rows = read_shares()
if not rows:
    print("No usage-share-log.csv rows yet. Add one with: brain_share.py daily <brain_pct> <ceo_pct> <other_pct> [note]")
    sys.exit(0)
s = rows[-1]; b, c, o = float(s["brain_pct"]) / 100, float(s["ceo_pct"]) / 100, float(s["other_pct"]) / 100
print(f"Shares ({s['timestamp_iso']}): research brain {b:.0%}, CEO {c:.0%}, other bots {o:.0%}")
if len(rows) > 1:
    print("Dated share rows:")
    for r in rows:
        print(f"  {r['timestamp_iso']}: brain {r['brain_pct']}%, CEO {r['ceo_pct']}%, other {r['other_pct']}%"
              + (f" ({r['note']})" if (r.get('note') or '').strip() else ""))
out = subprocess.run([sys.executable, os.path.join(D, "usage_speeds.py")], capture_output=True, text=True).stdout
for line in out.splitlines():
    if "%/h" not in line or not line.startswith(("last ", "this week")):
        print(line); continue
    label = line.split(":")[0]
    rest = line.split(":", 1)[1]
    rate = float(rest.split("%/h")[0])
    tail = ""
    if "|" in rest:
        # keep the coverage part (hours and readings, shorter-than-label flag)
        parts = [p.strip() for p in rest.split("|")]
        cov = [p for p in parts if p.startswith("covers")]
        tail = (" | " + cov[0]) if cov else ""
    def fill(r, target=100.0): return f"{target / r:.0f}h ({target / r / 24:.1f} days)" if r > 0 else "n/a"
    print(f"{label}: all bots {rate:.2f}%/h -> 0-100% in {fill(rate)} | research brain only {rate * b:.2f}%/h -> {fill(rate * b)}"
          f" | brain + CEO {rate * (b + c):.2f}%/h -> {fill(rate * (b + c))} | other bots took {o + c:.0%} of the time{tail}")
