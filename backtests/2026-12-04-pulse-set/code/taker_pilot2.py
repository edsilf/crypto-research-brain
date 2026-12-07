"""Pilot 2: sequential locator, 12 consecutive 4h boundaries each for BTC (2021-05 and 2018-02) and ETH (2020-04). Data only."""
import sys, json, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import taker_data as T
OUT = Path(__file__).resolve().parent.parent / "taker-probe"
cov = {r["coin"]: r for r in json.load(open(OUT / "coverage.json"))["rows"]}
cl = T.Client(); rows = []
for coin, B0 in (("BTC", 1622390400), ("BTC", 1518019200), ("ETH", 1587600000)):
    r = cov[coin]; p = r["product"]; hi0 = (r["newest_id"], T._ts(r["newest_time"]))
    row, _, anc = T.sample(cl, p, B0, (1, T._ts(r["oldest_time"])), hi0); rate = None; prevB = B0; first = row
    rows.append(dict(row, coin=coin, mode="cold"))
    for j in range(1, 13):
        B = B0 + 14400 * j
        if rate is None:
            row1, _, anc1 = T.sample(cl, p, B, anc, hi0); rate = (row1["idB"] - anc[0]) / 14400; anc = anc1; rows.append(dict(row1, coin=coin, mode="cold2")); continue
        row, _, anc2 = T.sample(cl, p, B, anc, hi0, rate=rate); rate = max((row["idB"] - anc[0]) / 14400, 1e-6); anc = anc2
        rows.append(dict(row, coin=coin, mode="seq")); print(coin, B, row["requests"], row["n"], flush=True)
seq = [x["requests"] for x in rows if x["mode"] == "seq"]
json.dump(dict(rows=rows, total_requests=cl.n, errors=cl.err, seq_requests=seq, seq_mean=sum(seq) / len(seq)), open(OUT / "pilot2.json", "w"), indent=1)
print("seq mean", sum(seq) / len(seq), "n", len(seq), "errors", cl.err)
