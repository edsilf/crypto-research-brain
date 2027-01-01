#!/usr/bin/env python3
"""Usage speed report for pacing a team of AI bots against a weekly usage limit.

Reads usage-log.csv from this script's own folder. The log has four required columns
and three optional ones (added Dec 2026):

    timestamp_iso,percent,reset_iso,plan[,round,event,tier]

    timestamp_iso  when the reading was taken, ISO 8601 with UTC offset,
                   e.g. 2026-01-07T08:00-07:00
    percent        percent of the weekly limit used at that time (0 to 100)
    reset_iso      when the current weekly window resets, same ISO format
    plan           the subscription tier in force, e.g. Premium, Super, Ultra
    round          optional: the work round this reading belongs to (e.g. 8am, noon)
    event          optional: a tag such as round-start, round-end, hold, chat
    tier           optional: tier, if recorded separately from plan

Usage:

    python3 usage_speeds.py
        Latest reading, then the burn speed over the last 3 hours, 12 hours,
        24 hours and the whole week (168 hours). Each window shows a robust
        slope (Theil-Sen: the median of all pairwise slopes), the endpoint
        slope for comparison, the hours and number of readings it really
        covers, a flag when it covers less than its label, and how long until
        the 99% hard stop and until 100% at that speed. Then any drops in the
        readings, and a cost-per-round table built from the readings just
        before and after each round (needs the round column).

    python3 usage_speeds.py add <percent> <reset_iso> [plan] [--round R] [--event E] [--tier T]
        Append one reading stamped with the current local time. The plain call
        `add <percent> <reset_iso> <plan>` is unchanged. The optional fields may
        also be given as positional values after plan, in the order round,
        event, tier.

Only readings from the same weekly window (same reset_iso) and the same plan are
compared, so a reset or a plan upgrade does not produce a fake negative burn.
Within that window every reading is used, including any drop.

Tip: to try it without touching a real log, copy this script and a log into a
temporary folder and rename the log to usage-log.csv there.
Run with PYTHONDONTWRITEBYTECODE=1 to avoid writing a __pycache__ folder.
"""
import csv, sys, os
from datetime import datetime, timedelta

D = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(D, "usage-log.csv")
BASE = ["timestamp_iso", "percent", "reset_iso", "plan"]
OPT = ["round", "event", "tier"]
CAP = 99.0
WINDOWS = [("last 3h", 3), ("last 12h", 12), ("last 24h", 24), ("this week", 168)]


def read_header(path):
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return []
    with open(path, newline="") as f:
        return [h.strip() for h in next(csv.reader(f), [])]


def file_newline(path):
    with open(path, "rb") as f:
        return "\r\n" if b"\r\n" in f.read(4096) else "\n"


def do_add(args):
    pos, opt = [], {}
    i = 0
    while i < len(args):
        a = args[i]
        if a.startswith("--") and a[2:] in OPT:
            if i + 1 >= len(args):
                print(f"{a} needs a value"); sys.exit(1)
            opt[a[2:]] = args[i + 1]; i += 2; continue
        if a.startswith("--") and "=" in a and a[2:].split("=", 1)[0] in OPT:
            k, v = a[2:].split("=", 1); opt[k] = v; i += 1; continue
        pos.append(a); i += 1
    if not pos:
        print("usage: usage_speeds.py add <percent> <reset_iso> [plan] [--round R] [--event E] [--tier T]")
        sys.exit(1)
    for k, v in zip(OPT, pos[3:]):
        opt.setdefault(k, v)
    vals = {"timestamp_iso": datetime.now().astimezone().isoformat(timespec="minutes"),
            "percent": pos[0],
            "reset_iso": pos[1] if len(pos) > 1 else "",
            "plan": pos[2] if len(pos) > 2 else ""}
    vals.update({k: opt.get(k, "") for k in OPT})
    header = read_header(LOG)
    nl = file_newline(LOG) if header else "\r\n"
    if not header:
        header = BASE + OPT
        with open(LOG, "w", newline="") as f:
            csv.writer(f, lineterminator=nl).writerow(header)
    row = [vals.get(h, "") for h in header]
    extra = [k for k in OPT if opt.get(k) and k not in header]
    if extra:
        row += [opt[k] for k in extra]
        print("note: the log header has no " + ", ".join(extra) + " column; value(s) appended "
              "after the last column and not read back until the header gets that column.", file=sys.stderr)
    # Keep the plain old call byte-identical: drop trailing empty optional fields.
    while len(row) > len(BASE) and row[-1] == "" and header[len(row) - 1] in OPT:
        row.pop()
    with open(LOG, "a", newline="") as f:
        csv.writer(f, lineterminator=nl).writerow(row)
    sys.exit(0)


def parse_time(s):
    return datetime.fromisoformat(s.strip().replace("Z", "+00:00"))


def load_rows():
    rows, bad = [], 0
    with open(LOG, newline="") as f:
        for r in csv.DictReader(f):
            r = {(k or "").strip(): (v if isinstance(v, str) else "") for k, v in r.items() if k is not None}
            try:
                t = parse_time(r.get("timestamp_iso", ""))
                p = float(r.get("percent", ""))
            except (ValueError, TypeError):
                bad += 1; continue
            rows.append({"t": t, "p": p, "reset": (r.get("reset_iso") or "").strip(),
                         "plan": (r.get("plan") or "").strip(),
                         "round": (r.get("round") or "").strip(),
                         "event": (r.get("event") or "").strip(),
                         "tier": (r.get("tier") or "").strip()})
    rows.sort(key=lambda r: r["t"])
    return rows, bad


def theil_sen(pts):
    """Median of all pairwise slopes (percent per hour). pts = [(hours, percent)]."""
    s = []
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            dt = pts[j][0] - pts[i][0]
            if dt > 0:
                s.append((pts[j][1] - pts[i][1]) / dt)
    if not s:
        return None
    s.sort(); m = len(s)
    return s[m // 2] if m % 2 else (s[m // 2 - 1] + s[m // 2]) / 2


def hours_to(target, current, rate):
    if current >= target:
        return "already reached"
    if rate is None or rate <= 0:
        return "not at this speed"
    h = (target - current) / rate
    return f"{h:.0f}h ({h / 24:.1f} days)"


def fmt_t(t):
    return f"{t:%a %b %d %I:%M %p}"


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip()); sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "add":
        do_add(sys.argv[2:])
    if not os.path.exists(LOG):
        print("No usage-log.csv next to this script. Copy usage-log.example.csv to usage-log.csv, "
              "or add a reading with: usage_speeds.py add <percent> <reset_iso> [plan]")
        sys.exit(0)
    rows, bad = load_rows()
    if len(rows) < 2:
        print("Need at least 2 readings."); sys.exit(0)
    last = rows[-1]
    now_t, now_p = last["t"], last["p"]
    same = [r for r in rows if r["reset"] == last["reset"] and r["plan"] == last["plan"]]
    skipped = len(rows) - len(same)
    print(f"Latest: {now_p:.1f}% at {fmt_t(now_t)} (plan {last['plan'] or '?'}, resets {last['reset'] or '?'})")
    span_all = (same[-1]["t"] - same[0]["t"]).total_seconds() / 3600
    print(f"Log: {len(same)} readings in this weekly window and plan, covering {span_all:.1f}h"
          + (f" ({skipped} reading(s) from another window or plan left out)" if skipped else "")
          + (f" ({bad} unreadable row(s) skipped)" if bad else ""))
    print("Speed = robust slope (Theil-Sen, median of all pairwise slopes); endpoint slope = first-to-last change / hours.")
    for label, hrs in WINDOWS:
        start = now_t - timedelta(hours=hrs)
        win = [r for r in same if r["t"] >= start]
        if len(win) < 2:
            print(f"{label}: fewer than 2 readings in this window"); continue
        t0 = win[0]["t"]
        covered = (now_t - t0).total_seconds() / 3600
        pts = [((r["t"] - t0).total_seconds() / 3600, r["p"]) for r in win]
        robust = theil_sen(pts)
        endp = (win[-1]["p"] - win[0]["p"]) / covered if covered > 0 else None
        cov = f"covers {covered:.1f}h of {hrs}h, {len(win)} readings"
        if covered < 0.9 * hrs:
            cov += " [SHORTER THAN LABEL]"
        if robust is None:
            print(f"{label}: no measurable burn | {cov}"); continue
        line = (f"{label}: {robust:.2f}%/h = {robust * 24:.1f}%/day"
                + (f" (endpoint {endp:.2f}%/h)" if endp is not None else "")
                + f" | {cov} | to {CAP:.0f}% cap: {hours_to(CAP, now_p, robust)}"
                + f" | to 100%: {hours_to(100.0, now_p, robust)}")
        print(line)

    # Drops: readings lower than the one before, inside this window and plan.
    drops = [(a, b) for a, b in zip(same, same[1:]) if b["p"] < a["p"]]
    if drops:
        print(f"Drops in readings (kept in the speeds, not filtered out): {len(drops)}")
        for a, b in drops:
            print(f"  {fmt_t(a['t'])} {a['p']:.1f}% -> {fmt_t(b['t'])} {b['p']:.1f}% ({b['p'] - a['p']:+.1f})")
    else:
        print("Drops in readings: none")

    # Cost per round, from the reading just before and just after each round.
    print("Cost per round (reading just before -> reading just after each round):")
    idx = [i for i, r in enumerate(same) if r["round"]]
    if not idx:
        print("  no round labels in the log yet. Add them with: usage_speeds.py add <percent> <reset_iso> <plan> --round <name>")
        return
    segments = []
    for i in idx:
        if segments and segments[-1][1] == i - 1 and same[i]["round"] == segments[-1][2]:
            segments[-1][1] = i
        else:
            segments.append([i, i, same[i]["round"]])
    print("  | round | before (time, %) | after (time, %) | cost (points) | hours | note |")
    print("  |---|---|---|---|---|---|")
    for a, b, name in segments:
        before = same[a - 1] if a > 0 else None
        after = same[b + 1] if b + 1 < len(same) else None
        note = ""
        if after is None:
            after = same[b]; note = "no reading after the round yet; uses the last reading inside it"
        if before is None:
            print(f"  | {name} | none | {fmt_t(after['t'])}, {after['p']:.1f}% | not measured | | no reading before the round |")
            continue
        cost = after["p"] - before["p"]
        h = (after["t"] - before["t"]).total_seconds() / 3600
        if cost < 0:
            note = (note + "; " if note else "") + "drop across the round"
        print(f"  | {name} | {fmt_t(before['t'])}, {before['p']:.1f}% | {fmt_t(after['t'])}, {after['p']:.1f}% "
              f"| {cost:+.1f} | {h:.1f} | {note} |")


if __name__ == "__main__":
    main()


# v1.1 Five calibrated speeds (approximate, all under 99% hard stop; 2x holiday boost counts at ~half)
FIVE_SPEEDS = {
    1: {"name": "Slow", "id": "slow",  "weekly_aim": "25-40%", "daily_burn": "3.5-6%/day",   "rounds_per_day": "1",     "batch_size": "10-25",   "overnight": "off"},
    2: {"name": "Medium Slow", "id": "medium_slow", "weekly_aim": "65-80%", "daily_burn": "9-11.5%/day",  "rounds_per_day": "2",     "batch_size": "25-60",   "overnight": "if >10 pts behind"},
    3: {"name": "Medium", "id": "medium", "weekly_aim": "95-99%", "daily_burn": "13.5-14.1%/day","rounds_per_day": "4",    "batch_size": "60-100",  "overnight": "if >3 pts behind (default)"},
    4: {"name": "Medium Fast", "id": "medium_fast",  "weekly_aim": "96-99%", "daily_burn": "16-20%/day",   "rounds_per_day": "4-6",   "batch_size": "100-200", "overnight": "if >1 pt behind"},
    5: {"name": "Fast", "id": "fast", "weekly_aim": "97-99%", "daily_burn": "25-35%/day",   "rounds_per_day": "hourly","batch_size": "200-500", "overnight": "always on until caught up"},
}
