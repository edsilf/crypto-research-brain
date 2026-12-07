#!/usr/bin/env python3
"""F1 (test_plan-FORWARD-WINDOWS.md + Amendment 4): every 5 min, public L2 depth within 10 bps of mid (USD, bid/ask) + touch spread for BTC/ETH/SOL on Kraken (Depth count=500) and Coinbase Exchange (level=2).
Read-only public REST, no auth, no orders. No Binance data (Binance.US depth is not written here; if later logged it is descriptive context only and never a veto input under Amendment 4).
A lock file prevents a second copy. Restarts append a gap line to depth_logger_restarts.log.
Fixed end: 2027-02-12 06:24:58 UTC = first snapshot (2026-12-04 06:24:58 UTC) + 70 days, so a restart does not extend the window.
Start: after confirming no running copy, nohup python3 depth_logger.py >> depth_logger.out 2>&1 &
"""
import requests, time, os, sys, fcntl, datetime as dt
from zoneinfo import ZoneInfo
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "depth10_log.csv")
LOCK = os.path.join(HERE, "depth_logger.lock")
PIDF = os.path.join(HERE, "depth_logger.pid")
RESTART_LOG = os.path.join(HERE, "depth_logger_restarts.log")
END = dt.datetime(2027, 2, 12, 6, 24, 58, tzinfo=dt.timezone.utc)

def kraken(pair):
    r = requests.get("https://api.kraken.com/0/public/Depth", params={"pair": pair, "count": 500}, timeout=20).json()["result"]; b = r[list(r)[0]]
    return [(float(p), float(q)) for p, q, _ in b["bids"]], [(float(p), float(q)) for p, q, _ in b["asks"]]
def coinbase(prod):
    b = requests.get(f"https://api.exchange.coinbase.com/products/{prod}/book", params={"level": 2}, timeout=20).json()
    return [(float(p), float(q)) for p, q, _ in b["bids"]], [(float(p), float(q)) for p, q, _ in b["asks"]]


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
        sys.stderr.write(f"REFUSE: another depth_logger already holds {LOCK}; not starting a second copy.\n")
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
    if last_utc:
        try:
            prev = dt.datetime.strptime(last_utc, "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc)
            gap = f" gap_seconds={(utc-prev).total_seconds():.0f} last_row_utc={last_utc}"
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
    open(P, "w").write("utc,venue,asset,mid,spread_bps,bid_depth10_usd,ask_depth10_usd,levels_bid,levels_ask\n")
log_restart(last_csv_utc(P))
V = (("kraken", kraken, {"BTC": "XBTUSD", "ETH": "ETHUSD", "SOL": "SOLUSD"}), ("coinbase", coinbase, {"BTC": "BTC-USD", "ETH": "ETH-USD", "SOL": "SOL-USD"}))
while dt.datetime.now(dt.timezone.utc) < END:
    check_in_loop_gap(P, "depth10_log", RESTART_LOG)
    t0 = time.time(); now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    for venue, fn, pairs in V:
        for a, pr in pairs.items():
            try:
                bids, asks = fn(pr); mid = (bids[0][0] + asks[0][0]) / 2; sp = (asks[0][0] - bids[0][0]) / mid * 1e4
                bd = sum(p * q for p, q in bids if p >= mid * (1 - 0.001)); ad = sum(p * q for p, q in asks if p <= mid * (1 + 0.001))
                with open(P, "a") as f: f.write(f"{now},{venue},{a},{mid},{sp:.4f},{bd:.2f},{ad:.2f},{len(bids)},{len(asks)}\n")
            except Exception as e:
                with open(P, "a") as f: f.write(f"{now},{venue},{a},,,,,error,{type(e).__name__}\n")
    time.sleep(max(1, 300 - (time.time() - t0)))
