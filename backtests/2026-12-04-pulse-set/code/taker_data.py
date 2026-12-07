"""PULSE-TAKER data: SAMPLED Coinbase Exchange taker-side imbalance (free public trades endpoint, no key).
Coinbase 'side' = MAKER order side (docs: docs.cdp.coinbase.com .../get-product-trades: "The side of a trade indicates the maker order side").
So TAKER BUY = side 'sell', TAKER SELL = side 'buy'.
Sample at boundary B (epoch s, a 4h bar close): the K=1000 trades with the highest trade_ids whose time < B (i.e. ids idB-1000 .. idB-1, idB = first id with time >= B).
This is NOT the full bar's taker flow: the full tape is ~4.36e9 trades for 27 coins (taker-probe/coverage.tsv), not feasible at the measured ~4.7 req/s.
Label everywhere: "TKS1000 = sampled taker imbalance of the last 1000 trades before the bar close (real taker side, sampled, not full-bar)".
Data only: no signal, no return, no outcome is computed here."""
import json, time, urllib.request, urllib.error
import numpy as np, pandas as pd
from datetime import datetime
K = 1000
URL = "https://api.exchange.coinbase.com/products/{p}/trades?limit={n}{q}"
SPACING = 0.11

def _ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()

class Client:
    def __init__(self): self.n = 0; self.err = 0
    def page(self, product, after=None, n=K):
        q = "" if after is None else f"&after={int(after)}"
        for k in range(8):
            try:
                time.sleep(SPACING)
                req = urllib.request.Request(URL.format(p=product, n=n, q=q), headers={"User-Agent": "pulse-set-taker"})
                with urllib.request.urlopen(req, timeout=30) as r:
                    self.n += 1; d = json.loads(r.read())
                return [(int(x["trade_id"]), _ts(x["time"]), float(x["size"]), 1 if x["side"] == "sell" else -1) for x in d]   # +1 taker buy, -1 taker sell
            except urllib.error.HTTPError as e:
                self.err += 1; time.sleep(min(2 ** k, 30))
            except Exception:
                self.err += 1; time.sleep(min(2 ** k, 30))
        raise RuntimeError(f"fetch failed {product} after={after}")

def locate(cl, product, B, lo, hi):
    """first trade id with time >= B. lo=(id,time) with time<B, hi=(id,time) with time>=B (anchors). Secant/bisection on ids; each probe fetches one 1000-trade page ending at a guess."""
    while hi[0] - lo[0] > 1:
        span = hi[0] - lo[0]
        if span <= K:
            pg = cl.page(product, after=hi[0])                    # ids < hi
            pg = sorted(t for t in pg if t[0] > lo[0])
            for tid, tt, _, _ in pg:
                if tt >= B: return tid
            return hi[0]
        frac = (B - lo[1]) / max(hi[1] - lo[1], 1e-9); frac = min(max(frac, 0.02), 0.98)
        g = int(lo[0] + frac * span) + K // 2                     # page covers ids g-1000 .. g-1
        g = min(max(g, lo[0] + 2), hi[0])
        pg = sorted(cl.page(product, after=g))
        if not pg: lo = (g - 1, lo[1]); continue
        first_ge = next((t for t in pg if t[1] >= B), None)
        if first_ge is None: lo = (pg[-1][0], pg[-1][1])
        else:
            prev = [t for t in pg if t[0] < first_ge[0]]
            if prev: return first_ge[0]                           # boundary inside this page
            hi = (first_ge[0], first_ge[1])
    return hi[0]

def locate_seq(cl, product, B, prev, rate, hi):
    """sequential locator: prev=(idB_prev, B_prev) anchor (time < B), rate = ids per second over the previous interval.
    Probe at the predicted id; bracket by doubling the step; then fall back to locate() inside the bracket."""
    g = int(prev[0] + max(rate, 1e-6) * (B - prev[1])); lo = (prev[0], prev[1] - 1e-6); step = max(int(0.25 * (g - prev[0])), K)
    for _ in range(40):
        g = min(max(g, lo[0] + 2), hi[0])
        pg = sorted(cl.page(product, after=g))
        if not pg: lo = (g - 1, lo[1]); g += step; step *= 2; continue
        first_ge = next((t for t in pg if t[1] >= B), None)
        if first_ge is None:
            lo = (pg[-1][0], pg[-1][1])
            if g >= hi[0]: return hi[0]
            g = g + step; step *= 2
        else:
            if any(t[0] < first_ge[0] for t in pg): return first_ge[0]
            hi = (first_ge[0], first_ge[1]); break
    return locate(cl, product, B, lo, hi)

def sample(cl, product, B, lo, hi, rate=None):
    """returns (row dict, raw trades list, new anchor). raw = the K trades of the sample. rate given -> sequential locator from anchor lo."""
    n0 = cl.n; idB = locate_seq(cl, product, B, lo, rate, hi) if rate else locate(cl, product, B, lo, hi)
    raw = sorted(t for t in cl.page(product, after=idB) if t[1] < B) if idB > 1 else []
    a = np.array(raw, float) if raw else np.zeros((0, 4))
    buy = float(a[a[:, 3] > 0, 2].sum()) if len(a) else 0.0; sell = float(a[a[:, 3] < 0, 2].sum()) if len(a) else 0.0
    row = dict(B=int(B), idB=int(idB), n=int(len(a)), taker_buy_base=buy, taker_sell_base=sell,
               tks=(buy - sell) / (buy + sell) if buy + sell > 0 else np.nan,
               t_first=float(a[0, 1]) if len(a) else np.nan, t_last=float(a[-1, 1]) if len(a) else np.nan, requests=cl.n - n0)
    return row, raw, (idB, B)
