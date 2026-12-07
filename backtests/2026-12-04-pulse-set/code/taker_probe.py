"""Measure how far back the free Coinbase Exchange public trades endpoint reaches (taker side field), per product, and request throughput.
Read-only public GETs. No strategy, no outcome. Output: taker-probe/coverage.json, coverage.tsv."""
import json, time, sys, urllib.request
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "taker-probe"
COINS = "AAVE ADA APT ATOM AVAX BCH BONK BTC DOGE DOT ETC ETH FIL HBAR LINK LTC NEAR PEPE POL SHIB SOL SUI TRUMP UNI WIF XLM XRP".split()
URL = "https://api.exchange.coinbase.com/products/{p}/trades?limit={n}{q}"
NREQ = 0
def get(p, q="", n=1000):
    global NREQ
    for k in range(6):
        try:
            req = urllib.request.Request(URL.format(p=p, n=n, q=q), headers={"User-Agent": "pulse-set-probe"})
            with urllib.request.urlopen(req, timeout=30) as r:
                NREQ += 1; return json.loads(r.read())
        except Exception as e:
            time.sleep(1.0 + k)
    return None
def main():
    rows = []
    for c in COINS:
        p = f"{c}-USD"; new = get(p, n=1); time.sleep(0.15)
        old = get(p, "&after=2", n=1); time.sleep(0.15)
        # the earliest id actually served: walk up from 1 if after=2 gives nothing
        first = old[0] if old else None
        if not first:
            o2 = get(p, "&after=1001", n=1000); time.sleep(0.15)
            first = o2[-1] if o2 else None
        rows.append(dict(coin=c, product=p, newest_id=new[0]["trade_id"] if new else None, newest_time=new[0]["time"] if new else None,
                         oldest_id=first["trade_id"] if first else None, oldest_time=first["time"] if first else None,
                         side_field=bool(new and "side" in new[0])))
        print(rows[-1], flush=True)
    # throughput: 40 sequential 1000-trade pages walking back from the newest BTC-USD id, with 0.11 s spacing (public limit ~10 req/s)
    t = time.time(); cur = rows[COINS.index("BTC")]["newest_id"]; n_ok = 0
    for i in range(40):
        r = get("BTC-USD", f"&after={cur}"); time.sleep(0.11)
        if r: n_ok += 1; cur = r[-1]["trade_id"]
    el = time.time() - t
    thr = dict(pages=40, ok=n_ok, seconds=el, req_per_s=n_ok / el)
    json.dump(dict(measured_at=time.strftime("%Y-%m-%d %H:%M:%S %Z"), rows=rows, throughput=thr, requests=NREQ), open(OUT / "coverage.json", "w"), indent=1)
    with open(OUT / "coverage.tsv", "w") as f:
        f.write("coin\tproduct\toldest_id\toldest_time_utc\tnewest_id\tnewest_time_utc\tside_field\tpages_1000_for_full_tape\n")
        for r in rows:
            pg = None if r["newest_id"] is None or r["oldest_id"] is None else -(-(r["newest_id"] - r["oldest_id"] + 1) // 1000)
            f.write(f"{r['coin']}\t{r['product']}\t{r['oldest_id']}\t{r['oldest_time']}\t{r['newest_id']}\t{r['newest_time']}\t{r['side_field']}\t{pg}\n")
    print(thr)
main()
