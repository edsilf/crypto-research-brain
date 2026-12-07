#!/usr/bin/env python3
"""Score one pre-registered LIVE out-of-sample macro event (Amendment 1 protocol, Amendment 3 I/O rules).
Usage:
  python3 live_event_check.py NFP
  python3 live_event_check.py CPI
  python3 live_event_check.py FOMC --fed-url https://www.federalreserve.gov/... [--time-et 14:00]

Writes ONLY to live_log.md. Never reads or writes results.json.
Refuses to run before t+4h31m after the event (no early V score).
For FOMC, --fed-url is required (the Federal Reserve statement/release page that confirms the clock).
If the official time differs from 14:00 ET, pass --time-et HH:MM; the official time is used, the difference is footnoted, and the window length is unchanged. Also log a hashed amendment; do not edit the pre-registration files.

Frozen events (Amendment 1): NFP Fri 2026-12-04 08:30 ET (13:30 UTC); FOMC statement Wed 2026-12-09 14:00 ET (19:00 UTC, pending confirmation); CPI Thu 2026-12-10 08:30 ET (13:30 UTC).
Data: Coinbase Exchange 1-minute candles, BTC-USD and ETH-USD, t-60m .. t+270m, versus the same ET clock window on the same weekday in the four prior non-event weeks.
Metrics: signed and absolute returns over [t,t+5m], [t,t+30m], [t,t+60m] (open to open); volume sum [t,t+60m); half-spread proxy mean (high-low)/mid [t,t+60m) (last-resort proxy, labelled).
Predictions (hit/miss, n=3, no pass test): V = |ret(t,t+30m)| > mean of the 4 controls; R = sign(ret(t+5m,t+4h)) opposite to sign(ret(t,t+5m)).
No trade, no sizing, no directional rule.
"""
import argparse, sys, os, json, datetime as dt, csv
import numpy as np
import fetch_candles as FC

HERE = os.path.dirname(os.path.abspath(__file__))
UTC = dt.timezone.utc
ET = dt.timezone(dt.timedelta(hours=-5))  # used only as a label; event instants are stored in UTC
EV = {
    "NFP": dt.datetime(2026, 12, 4, 13, 30, tzinfo=UTC),
    "FOMC": dt.datetime(2026, 12, 9, 19, 0, tzinfo=UTC),
    "CPI": dt.datetime(2026, 12, 10, 13, 30, tzinfo=UTC),
}
DEFAULT_FOMC_ET = "14:00"
PROD = {"BTC": "BTC-USD", "ETH": "ETH-USD"}


def event_dates():
    return {dt.date.fromisoformat(r["date"]) for r in csv.DictReader(open(os.path.join(FC.D, "events.csv")))} | {t.date() for t in EV.values()}


def window(prod, t0):
    rows = FC.fetch_window(prod, t0 - dt.timedelta(minutes=60), t0 + dt.timedelta(minutes=271))
    ts = sorted(rows)
    return {k: rows[k] for k in ts}


def px(rows, t0, m):
    k = int(t0.timestamp()) + 60 * m
    if k in rows:
        return rows[k][1]
    prev = [x for x in rows if x < k]
    return rows[max(prev)][4] if prev else None


def metrics(rows, t0):
    r = lambda a, b: (px(rows, t0, b) / px(rows, t0, a) - 1) if px(rows, t0, a) and px(rows, t0, b) else None
    ks = [int(t0.timestamp()) + 60 * m for m in range(0, 60)]
    bars = [rows[k] for k in ks if k in rows]
    return dict(
        ret5=r(0, 5), ret30=r(0, 30), ret60=r(0, 60), ret_5_240=r(5, 240),
        vol60=sum(b[5] for b in bars) if bars else None,
        hl60=float(np.mean([(b[2] - b[3]) / ((b[2] + b[3]) / 2) for b in bars])) if bars else None,
        minutes_present=len(bars),
    )


def parse_args():
    ap = argparse.ArgumentParser(description="Score one frozen live macro event after t+4h31m. Writes only live_log.md.")
    ap.add_argument("event", choices=["NFP", "CPI", "FOMC"])
    ap.add_argument("--fed-url", default=None, help="Required for FOMC: URL of the Fed statement/release page that confirms the clock.")
    ap.add_argument("--time-et", default=None, help="Official FOMC statement clock as HH:MM Eastern, if it differs from 14:00. Window length unchanged.")
    return ap.parse_args()


def fomc_t0(time_et):
    h, m = map(int, time_et.split(":"))
    # 2026-12-09 is standard time (EST, UTC-5)
    return dt.datetime(2026, 12, 9, h, m, tzinfo=dt.timezone(dt.timedelta(hours=-5))).astimezone(UTC)


def main():
    args = parse_args()
    key = args.event
    t0 = EV[key]
    footnote = None
    fed_url = None
    if key == "FOMC":
        if not args.fed_url:
            sys.exit("FOMC requires --fed-url pointing at the Federal Reserve statement/release page that confirms the clock. Refusing to run.")
        fed_url = args.fed_url
        official_et = args.time_et or DEFAULT_FOMC_ET
        t0 = fomc_t0(official_et)
        if official_et != DEFAULT_FOMC_ET:
            footnote = (
                f"Official FOMC statement time {official_et} ET differs from the pre-registered 14:00 ET. "
                f"The official time is used; window length is unchanged. Source: {fed_url}. "
                "Log a hashed amendment; do not edit the pre-registration files."
            )
    now = dt.datetime.now(UTC)
    ready = t0 + dt.timedelta(hours=4, minutes=31)
    if now < ready:
        sys.exit(
            f"Refusing to run {key}: it is {now.isoformat()} UTC, which is before t+4h31m "
            f"({ready.isoformat()} UTC; event t0 {t0.isoformat()} UTC). No file written."
        )
    evd = event_dates()
    ctrl, k = [], 1
    while len(ctrl) < 4 and k < 12:
        d = t0 - dt.timedelta(days=7 * k)
        k += 1
        if d.date() in evd:
            continue
        ctrl.append(d)
    rec = dict(
        event=key, t_utc=t0.isoformat(), scored_at=now.isoformat(),
        fed_url=fed_url, time_et_used=(args.time_et or (DEFAULT_FOMC_ET if key == "FOMC" else None)),
        footnote=footnote, assets={},
    )
    for a, prod in PROD.items():
        ev = metrics(window(prod, t0), t0)
        cs = [metrics(window(prod, c), c) for c in ctrl]
        mean = lambda f: float(np.mean([c[f] for c in cs if c[f] is not None])) if cs else None
        V = None if ev["ret30"] is None else bool(abs(ev["ret30"]) > np.mean([abs(c["ret30"]) for c in cs if c["ret30"] is not None]))
        R = None
        if ev["ret5"] and ev["ret_5_240"]:
            R = bool(np.sign(ev["ret_5_240"]) != np.sign(ev["ret5"]))
        rec["assets"][a] = dict(
            event=ev,
            control_means=dict(
                abs5=float(np.mean([abs(c["ret5"]) for c in cs if c["ret5"] is not None])) if cs else None,
                abs30=float(np.mean([abs(c["ret30"]) for c in cs if c["ret30"] is not None])) if cs else None,
                abs60=float(np.mean([abs(c["ret60"]) for c in cs if c["ret60"] is not None])) if cs else None,
                vol60=mean("vol60"), hl60=mean("hl60"),
            ),
            control_windows=[c_.isoformat() for c_ in ctrl],
            V_hit=V, R_hit=R,
        )
    log_path = os.path.join(HERE, "live_log.md")
    with open(log_path, "a") as f:
        f.write(f"\n## {key} {t0.isoformat()} (scored {rec['scored_at']})\n")
        if fed_url:
            f.write(f"Fed source URL: {fed_url}\n")
        if footnote:
            f.write(f"Footnote: {footnote}\n")
        f.write(f"```json\n{json.dumps(rec, indent=1)}\n```\n")
    print(json.dumps({a: dict(V=v["V_hit"], R=v["R_hit"], ret30=v["event"]["ret30"]) for a, v in rec["assets"].items()}))


if __name__ == "__main__":
    main()
