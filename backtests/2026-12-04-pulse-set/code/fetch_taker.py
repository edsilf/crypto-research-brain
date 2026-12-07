"""Fetch SAMPLED Coinbase taker data (TKS1000) at every 4h UTC close for BTC, ETH, SOL (PREREG section 3.4). Data only: no signal, no return.
Resumable: parts are append-only (data/taker/<COIN>/part-<firstB>.parquet = sample rows; raw-<firstB>.parquet = the raw sample trades).
Usage: python fetch_taker.py COIN [COIN ...]   |   python fetch_taker.py --finalize"""
import sys, json, time, hashlib
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent)); import taker_data as T
BASE = Path(__file__).resolve().parent.parent; OUT = BASE / "data" / "taker"
END_EXCL = 1796367600                                  # 2026-12-04 07:00 UTC (round-2 snapshot end); last B used = last 4h close <= END_EXCL
START = {"BTC": 1482537600, "ETH": 1482537600}         # 2016-12-24 00:00 UTC (z warm-up before the 2017-01-01 07:00 UTC window start)
PART = 500

def first_B(coin, cov):
    if coin in START: return START[coin]
    t = T._ts(cov[coin]["oldest_time"]); return int((t // 14400 + 1) * 14400)

def existing(coin):
    d = OUT / coin; d.mkdir(parents=True, exist_ok=True)
    parts = sorted(d.glob("part-*.parquet"))
    return pd.concat([pd.read_parquet(p) for p in parts], ignore_index=True).sort_values("B") if parts else pd.DataFrame()

def run(coin):
    cov = {r["coin"]: r for r in json.load(open(BASE / "taker-probe" / "coverage.json"))["rows"]}
    p = cov[coin]["product"]; hi0 = (cov[coin]["newest_id"] + 10**7, 4e9)   # generous upper anchor (ids grow; never fetched beyond the newest id that exists)
    have = existing(coin); B_last = int((END_EXCL // 14400) * 14400)
    cl = T.Client()
    if len(have):
        anc = (int(have.idB.iloc[-1]), int(have.B.iloc[-1])); B = int(have.B.iloc[-1]) + 14400
        rate = max((have.idB.iloc[-1] - have.idB.iloc[-2]) / 14400, 1e-6) if len(have) > 1 else None
    else:
        B = first_B(coin, cov); anc = (1, T._ts(cov[coin]["oldest_time"]) - 1); rate = None
        hi0 = (cov[coin]["newest_id"], T._ts(cov[coin]["newest_time"]))
    hi0 = (cov[coin]["newest_id"], T._ts(cov[coin]["newest_time"]))
    rows, raws, t0 = [], [], time.time()
    while B <= B_last:
        row, raw, anc2 = T.sample(cl, p, B, anc, hi0, rate=rate)
        rate = max((row["idB"] - anc[0]) / max(B - anc[1], 1), 1e-6) if anc[0] > 1 else None
        anc = anc2; row["coin"] = coin; rows.append(row)
        raws.extend((B, *t) for t in raw)
        if len(rows) >= PART or B + 14400 > B_last:
            f = int(rows[0]["B"])
            pd.DataFrame(rows).to_parquet(OUT / coin / f"part-{f}.parquet", index=False)
            pd.DataFrame(raws, columns=["B", "trade_id", "time", "size", "taker_side"]).to_parquet(OUT / coin / f"raw-{f}.parquet", index=False, compression="zstd")
            el = time.time() - t0
            print(f"{time.strftime('%F %T %Z')} {coin} saved part {f} n={len(rows)} last_B={B} requests={cl.n} errors={cl.err} req/s={cl.n / max(el, 1e-9):.3f}", flush=True)
            rows, raws = [], []
        B += 14400
    print(f"{coin} DONE requests={cl.n} errors={cl.err}", flush=True)

def finalize():
    lines = ["coin\tfile\tsha256\trows\tfirst_B_utc\tlast_B_utc\tvalid_rows\tinvalid_rows\tmissing_B_in_grid"]
    for coin in ("BTC", "ETH", "SOL"):
        d = existing(coin)
        if not len(d): lines.append(f"{coin}\t-\t-\t0\t-\t-\t0\t0\tNOT FETCHED"); continue
        d = d.drop_duplicates("B").sort_values("B")
        valid = (d.n == 1000) & (d.t_last >= d.B - 14400)
        grid = np.arange(d.B.min(), d.B.max() + 1, 14400); miss = len(set(grid) - set(d.B))
        f = OUT / f"{coin}-TKS1000.parquet"; d.assign(valid=valid).to_parquet(f, index=False)
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        fmt = lambda x: pd.Timestamp(int(x), unit="s", tz="UTC").strftime("%Y-%m-%d %H:%M")
        lines.append(f"{coin}\t{f.relative_to(BASE)}\t{h}\t{len(d)}\t{fmt(d.B.min())}\t{fmt(d.B.max())}\t{int(valid.sum())}\t{int((~valid).sum())}\t{miss}")
    (OUT / "MANIFEST.tsv").write_text("\n".join(lines) + "\n"); print("\n".join(lines))

if __name__ == "__main__":
    if sys.argv[1] == "--finalize": finalize()
    else:
        for c in sys.argv[1:]: run(c)
