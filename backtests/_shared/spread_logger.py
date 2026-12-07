#!/usr/bin/env python3
"""Append a public-order-book spread/depth snapshot (Coinbase Exchange + Kraken; BTC and ETH) every 5 minutes -> _shared/spread_log.csv.
Read-only public REST; no auth, no orders. Purpose: accumulate the time-of-day spread profile that historical candles cannot give.
Runs until stopped (the 72-hour stop was removed by B07 Amendment 4, sha256 908a07b2…0678). A lock file prevents a second copy.
Start: after confirming no running copy, nohup python3 _shared/spread_logger.py >> _shared/spread_logger.out 2>&1 &
"""
import requests, time, os, sys, fcntl, datetime as dt
from zoneinfo import ZoneInfo
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "spread_log.csv")
LOCK = os.path.join(HERE, "spread_logger.lock")
PIDF = os.path.join(HERE, "spread_logger.pid")
RESTART_LOG = os.path.join(HERE, "spread_logger_restarts.log")

def kraken(pair):
    r = requests.get("https://api.kraken.com/0/public/Depth", params={"pair": pair, "count": 100}, timeout=20).json()["result"]; b = r[list(r)[0]]
    return [(float(p), float(q)) for p, q, _ in b["bids"]], [(float(p), float(q)) for p, q, _ in b["asks"]]
def coinbase(prod):
    b = requests.get(f"https://api.exchange.coinbase.com/products/{prod}/book", params={"level": 2}, timeout=20).json()
    return [(float(p), float(q)) for p, q, _ in b["bids"]], [(float(p), float(q)) for p, q, _ in b["asks"]]
def walk(levels, notional):
    rem = notional; cost = 0.0; qty = 0.0
    for p, q in levels:
        take = min(rem, p * q); cost += take; qty += take / p; rem -= take
        if rem <= 1e-9: break
    return None if rem > 1e-6 else cost / qty


ALERTS = "<brain-root>/ALERTS.md"
INTERVAL_S = 300
_alerted_for = None

def last_csv_utc(path):
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return None
    last = None
    with open(path) as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("utc"):
                continue
            last = line
    if not last:
        return None
    return last.split(",", 1)[0]

def check_in_loop_gap(path, name, restart_log):
    """On every iteration: if time since last data row exceeds 2x the interval, write ALERTS.md once per last-row."""
    global _alerted_for
    last = last_csv_utc(path)
    if not last:
        return
    try:
        prev = dt.datetime.strptime(last, "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc)
    except Exception:
        return
    gap = (dt.datetime.now(dt.timezone.utc) - prev).total_seconds()
    if gap > 2 * INTERVAL_S and last != _alerted_for:
        _alerted_for = last
        mst = dt.datetime.now(ZoneInfo("America/Denver")).strftime("%Y-%m-%d %H:%M:%S %Z")
        msg = f"- {mst} [Crypto Backtester] {name} gap {gap:.0f}s (>2x {INTERVAL_S}s interval) since {last} UTC"
        try:
            with open(ALERTS, "a") as f:
                f.write(msg + "\n")
        except Exception:
            pass
        with open(restart_log, "a") as f:
            f.write(f"{mst} pid={os.getpid()} event=in_loop_gap gap_seconds={gap:.0f} last_row_utc={last}\n")

def acquire():
    fd = os.open(LOCK, os.O_CREAT | os.O_RDWR, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.stderr.write(f"REFUSE: another spread_logger already holds {LOCK}; not starting a second copy.\n")
        sys.exit(3)
    os.ftruncate(fd, 0)
    os.write(fd, f"{os.getpid()}\n".encode())
    os.fsync(fd)
    with open(PIDF, "w") as f:
        f.write(str(os.getpid()) + "\n")
    return fd

def log_restart(last_utc):
    utc = dt.datetime.now(dt.timezone.utc)
    mst = utc.astimezone(ZoneInfo("America/Denver"))
    gap = ""
    if last_utc:
        try:
            prev = dt.datetime.strptime(last_utc, "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc)
            gap_s = (utc - prev).total_seconds()
            gap = f" gap_seconds={gap_s:.0f} last_row_utc={last_utc}"
        except Exception as e:
            gap = f" last_row_utc={last_utc} gap_parse_error={type(e).__name__}"
    else:
        gap = " first_start_or_empty_log"
    line = f"{mst.isoformat()} pid={os.getpid()} event=start{gap}\n"
    with open(RESTART_LOG, "a") as f:
        f.write(line)
    print(line.strip(), flush=True)

lockfd = acquire()
if not os.path.exists(P):
    open(P, "w").write("utc,venue,asset,spread_bps,slip_side_bps_10k\n")
log_restart(last_csv_utc(P))
while True:
    check_in_loop_gap(P, "spread_log", RESTART_LOG)
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    for venue, fn, pairs in (("kraken", kraken, {"BTC": "XBTUSD", "ETH": "ETHUSD"}), ("coinbase", coinbase, {"BTC": "BTC-USD", "ETH": "ETH-USD"})):
        for a, pr in pairs.items():
            try:
                bids, asks = fn(pr); mid = (bids[0][0] + asks[0][0]) / 2; sp = (asks[0][0] - bids[0][0]) / mid * 1e4
                ax, bx = walk(asks, 10000), walk(bids, 10000)
                sl = "" if ax is None or bx is None else (((ax - asks[0][0]) / mid) + ((bids[0][0] - bx) / mid)) / 2 * 1e4
                with open(P, "a") as f: f.write(f"{now},{venue},{a},{sp:.4f},{sl if sl == '' else round(sl,4)}\n")
            except Exception:
                pass
    time.sleep(300)
