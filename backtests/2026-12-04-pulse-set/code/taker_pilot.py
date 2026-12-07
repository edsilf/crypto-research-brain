"""Pilot: measure requests per sample for locating 4h-close boundaries (BTC, SOL, ATOM; 10 boundaries each spread over the coin's history). Data only, no signal or return."""
import sys, json, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import taker_data as T
OUT = Path(__file__).resolve().parent.parent / "taker-probe"
cov = {r["coin"]: r for r in json.load(open(OUT / "coverage.json"))["rows"]}
cl = T.Client(); rows = []
for coin in ("BTC", "SOL", "ATOM"):
    r = cov[coin]; t_old = T._ts(r["oldest_time"]); t_new = T._ts(r["newest_time"]); p = r["product"]
    lo0 = (1, t_old); hi0 = (r["newest_id"], t_new)
    start = max(t_old + 86400, 1483228800)
    Bs = [int((start + k * (t_new - 86400 - start) / 9) // 14400 * 14400) for k in range(10)]
    for B in Bs:
        t = time.time(); row, raw, _ = T.sample(cl, p, B, lo0, hi0); row.update(coin=coin, sec=time.time() - t); rows.append(row); print(row, flush=True)
    # sequential case: next 5 consecutive 4h boundaries using the previous boundary as anchor (the production pattern)
    anc = (row["idB"], row["B"])
    for j in range(1, 6):
        B = Bs[-1] + 14400 * j; t = time.time(); row, raw, anc2 = T.sample(cl, p, B, anc, hi0); row.update(coin=coin, sec=time.time() - t, sequential=True); rows.append(row); anc = anc2; print(row, flush=True)
json.dump(dict(rows=rows, total_requests=cl.n, errors=cl.err), open(OUT / "pilot.json", "w"), indent=1)
