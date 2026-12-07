"""Build the what-if data overlay: copy the locked ten-year Coinbase parquet files (read-only source; all 27 coins, 1h and 1d) and append
CLOSED bars after each file's last bar from Coinbase Exchange public candles (keyless GET). Source files are never modified.
Frozen cut-off (so reruns reproduce): last 1h bar opens 2026-12-06 22:00 UTC (closes 23:00 UTC = 16:00 MST); last 1d bar opens 2026-12-05 00:00 UTC.
Output: ../data/{1h,1d}/<SYM>.parquet + ../data/fetch_info.json. PAPER/BACKTEST ONLY, no trading calls."""
import json, time, requests, pandas as pd, glob, os
from pathlib import Path
from datetime import datetime, timezone
HERE = Path(__file__).resolve().parent.parent
SRC = Path("<brain-root>/backtests/lookback-2026/ten-year/data")
S = requests.Session(); S.headers["User-Agent"] = "owner-personal-research-whatif/1.0 (public candles, read-only)"
CUT = {"1h": int(datetime(2026, 12, 6, 22, tzinfo=timezone.utc).timestamp()), "1d": int(datetime(2026, 12, 5, tzinfo=timezone.utc).timestamp())}
GR = {"1h": 3600, "1d": 86400}
info = {"fetched_at": datetime.now().astimezone().isoformat(timespec="seconds"), "cutoff_bar_open_utc": {k: datetime.fromtimestamp(v, timezone.utc).isoformat() for k, v in CUT.items()}, "series": {}}
def iso(t): return datetime.fromtimestamp(t, timezone.utc).isoformat().replace("+00:00", "Z")
for tf in ("1h", "1d"):
    (HERE / "data" / tf).mkdir(parents=True, exist_ok=True)
    for p in sorted(glob.glob(str(SRC / tf / "*.parquet"))):
        sym = os.path.basename(p)[:-8]; g = GR[tf]
        d = pd.read_parquet(p).sort_values("ts").drop_duplicates("ts")
        if "placeholder" not in d: d["placeholder"] = False
        d["placeholder"] = d.placeholder.astype(bool)
        n0 = len(d); t = int(d.ts.max()) + g; rows = []
        while t <= CUT[tf]:
            e = min(t + 300 * g - g, CUT[tf])
            for attempt in range(6):
                r = S.get(f"https://api.exchange.coinbase.com/products/{sym}-USD/candles", params=dict(granularity=g, start=iso(t), end=iso(e)), timeout=30)
                if r.status_code == 200: break
                time.sleep(1.5 * (attempt + 1))
            assert r.status_code == 200, (sym, tf, r.status_code, r.text[:200])
            rows += [(int(x[0]), float(x[3]), float(x[2]), float(x[1]), float(x[4]), float(x[5]), False) for x in r.json()]
            t = e + g; time.sleep(0.25)
        new = pd.DataFrame(rows, columns=["ts", "o", "h", "l", "c", "v", "placeholder"]).drop_duplicates("ts").sort_values("ts")
        new = new[(new.ts > int(d.ts.max())) & (new.ts <= CUT[tf])]
        out = pd.concat([d, new]).sort_values("ts").drop_duplicates("ts").reset_index(drop=True)
        out["ts"] = out.ts.astype("int64"); out.to_parquet(HERE / "data" / tf / f"{sym}.parquet", index=False)
        info["series"][f"{sym}/{tf}"] = dict(src_rows=n0, appended=len(new), total=len(out), last_bar_open_utc=iso(int(out.ts.iloc[-1])))
(HERE / "data" / "fetch_info.json").write_text(json.dumps(info, indent=1)); print(len(info["series"]), "series; appended range:", sorted({v["appended"] for v in info["series"].values()}))
