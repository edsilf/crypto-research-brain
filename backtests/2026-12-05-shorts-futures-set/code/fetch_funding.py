"""FUNDING-HISTORY FETCH (data step, allowed before lock). Downloads raw public funding history only; computes NO strategy statistic.
Sources: OKX public archive (static.okx.com monthly swap funding CSVs via /api/v5/public/market-data-history module 3),
Hyperliquid public info API (fundingHistory), Kraken Futures public v4 historicalfundingrates, dYdX v4 indexer (BTC/ETH/SOL coverage probe).
NEVER Binance / Binance.US. BitMEX, Bybit returned 403 geo-blocks from this box and are NOT used (no circumvention).
Usage: nice -n 19 python3 code/fetch_funding.py [okx|hl|kraken|dydx|all]"""
import json, sys, time, io, zipfile, urllib.request, urllib.parse
from pathlib import Path
from datetime import datetime, timezone
ROOT = Path(__file__).resolve().parent.parent; F = ROOT / "data" / "funding"; RAW = ROOT / "data" / "okx-raw"
COINS = ["BTC","ETH","SOL","XRP","DOGE","ADA","AVAX","LINK","DOT","LTC","BCH","POL","UNI","ATOM","XLM","AAVE","NEAR",
         "APT","ETC","FIL","HBAR","SHIB","PEPE","BONK","WIF","SUI","TRUMP"]
OKX_FAM = {c: [f"{c}-USDT"] for c in COINS}; OKX_FAM["POL"] = ["MATIC-USDT", "POL-USDT"]   # MATIC renamed POL (Sep 2024)
HL_NAME = {c: c for c in COINS}; HL_NAME.update({"PEPE": "kPEPE", "SHIB": "kSHIB", "BONK": "kBONK"}); HL_POL = ["MATIC", "POL"]
KR_SYM = {c: f"PF_{c}USD" for c in COINS}; KR_SYM["BTC"] = "PF_XBTUSD"
UA = {"User-Agent": "Mozilla/5.0 (research backtest; contact none)"}
def get(url, data=None, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers=dict(UA, **({"Content-Type": "application/json"} if data else {})))
            with urllib.request.urlopen(req, timeout=60) as r: return r.read()
        except Exception as e:
            err = e; time.sleep(2 + 3 * k)
    raise err
def log(*a): print(datetime.now().strftime("%H:%M:%S"), *a, flush=True)

def okx():
    months = []
    y, m = 2021, 12
    while (y, m) <= (2026, 12):
        months.append((y, m)); m += 1
        if m == 13: y, m = y + 1, 1
    for coin in COINS:
        out = F / "okx" / f"{coin}.csv"
        rows = {}
        for fam in OKX_FAM[coin]:
            for (y, m) in months:
                b = int(datetime(y, m, 1, tzinfo=timezone.utc).timestamp() * 1000)
                q = urllib.parse.urlencode(dict(module=3, instType="SWAP", instFamilyList=fam, dateAggrType="monthly", begin=b, end=b))
                try: d = json.loads(get("https://www.okx.com/api/v5/public/market-data-history?" + q))
                except Exception as e: log("okx meta fail", coin, fam, y, m, e); continue
                time.sleep(0.25)
                for x in d.get("data", []):
                    for dd in x.get("details", []):
                        for g in dd.get("groupDetails", []):
                            fn = RAW / g["filename"]
                            if not fn.exists():
                                try: fn.write_bytes(get(g["url"])); time.sleep(0.15)
                                except Exception as e: log("okx dl fail", g["filename"], e); continue
                            try:
                                z = zipfile.ZipFile(io.BytesIO(fn.read_bytes()))
                                for nm in z.namelist():
                                    for ln in z.read(nm).decode().splitlines()[1:]:
                                        p = ln.split(",")
                                        if len(p) >= 3: rows[int(p[2])] = (p[0], p[1])
                            except zipfile.BadZipFile: log("okx bad zip", g["filename"])
        with open(out, "w") as f:
            f.write("funding_time_ms,instrument,funding_rate\n")
            for t in sorted(rows): f.write(f"{t},{rows[t][0]},{rows[t][1]}\n")
        log("okx", coin, len(rows), (datetime.fromtimestamp(min(rows)/1000, timezone.utc).isoformat() if rows else "-"),
            (datetime.fromtimestamp(max(rows)/1000, timezone.utc).isoformat() if rows else "-"))

def hl():
    for coin in COINS:
        names = HL_POL if coin == "POL" else [HL_NAME[coin]]
        rows = {}
        for nm in names:
            start = 1672531200000                                  # 2023-01-01 (Hyperliquid history begins ~2023-05)
            while True:
                body = json.dumps({"type": "fundingHistory", "coin": nm, "startTime": start}).encode()
                try: d = json.loads(get("https://api.hyperliquid.xyz/info", data=body))
                except Exception as e: log("hl fail", nm, e); break
                if not d: break
                for r in d: rows[int(r["time"])] = (nm, r["fundingRate"], r["premium"])
                last = int(d[-1]["time"])
                if len(d) < 500 or last <= start: break
                start = last + 1; time.sleep(0.6)
        with open(F / "hyperliquid" / f"{coin}.csv", "w") as f:
            f.write("time_ms,coin,funding_rate,premium\n")
            for t in sorted(rows): f.write(f"{t},{rows[t][0]},{rows[t][1]},{rows[t][2]}\n")
        log("hl", coin, len(rows), (datetime.fromtimestamp(min(rows)/1000, timezone.utc).isoformat() if rows else "-"))

def kraken():
    for coin in COINS:
        try: d = json.loads(get("https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=" + KR_SYM[coin]))
        except Exception as e: log("kraken fail", coin, e); d = {}
        r = d.get("rates", [])
        (F / "kraken" / f"{coin}.json").write_text(json.dumps(d))
        log("kraken", coin, KR_SYM[coin], len(r), r[0]["timestamp"] if r else "-", r[-1]["timestamp"] if r else "-")
        time.sleep(0.5)

def dydx():
    for coin in ["BTC", "ETH", "SOL"]:
        rows = []; before = "2026-12-05T00:00:00Z"
        while True:
            try: d = json.loads(get(f"https://indexer.dydx.trade/v4/historicalFunding/{coin}-USD?limit=1000&effectiveBeforeOrAt=" + before))
            except Exception as e: log("dydx fail", coin, e); break
            h = d.get("historicalFunding", [])
            if not h: break
            rows += h
            nb = h[-1]["effectiveAt"]
            if nb == before or len(h) < 1000: break
            before = nb; time.sleep(0.3)
        (F / "dydx" / f"{coin}.json").write_text(json.dumps(rows))
        log("dydx", coin, len(rows), rows[-1]["effectiveAt"] if rows else "-", rows[0]["effectiveAt"] if rows else "-")

if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in [("kraken", kraken), ("dydx", dydx), ("hl", hl), ("okx", okx)]:
        if w in (name, "all"): fn()

def okx_candles():
    """OKX 1m candle monthly archives (SWAP and SPOT, BTC/ETH/SOL only) -> 1h OHLC parquet per instrument. Basis/mark input for FUNDING-CARRY and HEDGE."""
    import pandas as pd
    C = ROOT / "data" / "okx-candles"; C.mkdir(exist_ok=True); RC = ROOT / "data" / "okx-candles-raw"; RC.mkdir(exist_ok=True)
    months = []; y, m = 2021, 12
    while (y, m) <= (2026, 12):
        months.append((y, m)); m += 1
        if m == 13: y, m = y + 1, 1
    for coin in ["BTC", "ETH", "SOL"]:
        for it in ["SWAP", "SPOT"]:
            frames = []
            for (y, m) in months:
                b = int(datetime(y, m, 1, tzinfo=timezone.utc).timestamp() * 1000)
                p = dict(module=2, instType=it, dateAggrType="monthly", begin=b, end=b)
                if it == "SWAP": p["instFamilyList"] = f"{coin}-USDT"
                else: p["instIdList"] = f"{coin}-USDT"
                try: d = json.loads(get("https://www.okx.com/api/v5/public/market-data-history?" + urllib.parse.urlencode(p)))
                except Exception as e: log("okxc meta fail", coin, it, y, m, e); continue
                time.sleep(0.25)
                for x in d.get("data", []):
                    for dd in x.get("details", []):
                        for g in dd.get("groupDetails", []):
                            fn = RC / g["filename"]
                            if not fn.exists():
                                try: fn.write_bytes(get(g["url"])); time.sleep(0.15)
                                except Exception as e: log("okxc dl fail", g["filename"], e); continue
                            try:
                                z = zipfile.ZipFile(fn)
                                for nm in z.namelist():
                                    df = pd.read_csv(z.open(nm), usecols=["open", "high", "low", "close", "vol", "open_time"])
                                    frames.append(df)
                            except Exception as e: log("okxc bad", g["filename"], e)
            if not frames: log("okxc none", coin, it); continue
            df = pd.concat(frames).drop_duplicates("open_time").sort_values("open_time")
            df["h1"] = (df.open_time // 3600000) * 3600
            g = df.groupby("h1").agg(o=("open", "first"), h=("high", "max"), l=("low", "min"), c=("close", "last"), v=("vol", "sum"), n1m=("open", "size"),
                                     first_min=("open_time", "min")).reset_index().rename(columns={"h1": "ts"})
            g["o_is_minute0"] = (g.first_min // 1000) == g.ts
            g.drop(columns=["first_min"]).to_parquet(C / f"{coin}-{it}-1h.parquet", index=False)
            log("okxc", coin, it, len(g), datetime.fromtimestamp(int(g.ts.min()), timezone.utc).isoformat(), datetime.fromtimestamp(int(g.ts.max()), timezone.utc).isoformat())

def okx_recent():
    """OKX public funding-rate-history API (last ~3 months) to cover days after the latest monthly archive (Dec 2026)."""
    for coin in COINS:
        rows = {}
        for fam in OKX_FAM[coin][-1:]:
            after = ""
            for _ in range(10):
                q = dict(instId=f"{fam}-SWAP", limit=100)
                if after: q["after"] = after
                try: d = json.loads(get("https://www.okx.com/api/v5/public/funding-rate-history?" + urllib.parse.urlencode(q)))
                except Exception as e: log("okxr fail", coin, e); break
                data = d.get("data", [])
                if not data: break
                for r in data: rows[int(r["fundingTime"])] = (r["instId"], r["realizedRate"] or r["fundingRate"], r["fundingRate"])
                after = data[-1]["fundingTime"]; time.sleep(0.3)
        with open(F / "okx" / f"{coin}.recent.csv", "w") as f:
            f.write("funding_time_ms,instrument,realized_rate,funding_rate\n")
            for t in sorted(rows): f.write(f"{t},{rows[t][0]},{rows[t][1]},{rows[t][2]}\n")
        log("okxr", coin, len(rows), (datetime.fromtimestamp(min(rows)/1000, timezone.utc).isoformat() if rows else "-"))

def okx_candles_recent():
    """OKX public history-candles API (1H bars) for the days after the last monthly candle archive (archive ends 2026-11-30 15:00 UTC).
    Writes data/okx-candles/<COIN>-<SWAP|SPOT>-1h.recent.csv (confirmed bars only). Raw JSON pages kept in data/okx-candles-raw/recent/."""
    RC = ROOT / "data" / "okx-candles-raw" / "recent"; RC.mkdir(parents=True, exist_ok=True)
    for coin in ["BTC", "ETH", "SOL"]:
        for it in ["SWAP", "SPOT"]:
            inst = f"{coin}-USDT-SWAP" if it == "SWAP" else f"{coin}-USDT"; rows = {}; after = ""
            for k in range(4):
                q = dict(instId=inst, bar="1H", limit=100)
                if after: q["after"] = after
                b = get("https://www.okx.com/api/v5/market/history-candles?" + urllib.parse.urlencode(q))
                (RC / f"{inst}-p{k}.json").write_bytes(b); d = json.loads(b).get("data", [])
                if not d: break
                for r in d: rows[int(r[0])] = r
                after = d[-1][0]; time.sleep(0.3)
                if int(after) < 1764460800000: break          # 2025-11-30: well before the archive end
            with open(ROOT / "data" / "okx-candles" / f"{coin}-{it}-1h.recent.csv", "w") as f:
                f.write("ts,o,h,l,c,v,confirm\n")
                for t in sorted(rows):
                    r = rows[t]; f.write(f"{t // 1000},{r[1]},{r[2]},{r[3]},{r[4]},{r[5]},{r[8]}\n")
            log("okxcr", coin, it, len(rows), datetime.fromtimestamp(min(rows) / 1000, timezone.utc).isoformat(), datetime.fromtimestamp(max(rows) / 1000, timezone.utc).isoformat())

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] in ("okxc", "okxr", "okxcr"):
    {"okxc": okx_candles, "okxr": okx_recent, "okxcr": okx_candles_recent}[sys.argv[1]]()
