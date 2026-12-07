#!/usr/bin/env python3
"""B07 item 4: Fear & Greed extreme-fear entries. Data: alternative.me (attribution: alternative.me Crypto Fear & Greed Index) + Coinbase daily."""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07engine as E
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(L.DATA, "fng.json")))["data"]
F = pd.Series({pd.Timestamp(int(x["timestamp"]), unit="s", tz="UTC").floor("D"): int(x["value"]) for x in d}).sort_index()
F = F[F.index < L.CUT].asfreq("D")
above = (F > 24).astype(float); prior7 = above.shift(1).rolling(7, min_periods=7).sum()
ev = (F <= 24) & (prior7 == 7); evdef = F.notna() & prior7.notna()
variants = []
for asset in ("BTC", "ETH", "SOL"):
    px = L.load_cb(f"{asset}-USD"); T = px.index; n = len(T); Dd = T - pd.Timedelta(days=1)
    e = ev.reindex(Dd).fillna(False).values.astype(bool); okk = evdef.reindex(Dd).fillna(False).values.astype(bool)
    for H in (7, 30, 90):
        tr = E.machine(e, np.zeros(n, bool), H, n)
        variants.append(dict(name=f"{asset}_H{H}", asset=asset, times=T, opn=px.open.values, trades=tr, elig=list(np.where(okk)[0]), cond=(e, np.zeros(n, bool)), max_hold=H))
notes = "Event = first day F<=24 after 7 consecutive days F>24; enter open D+1, hold H days, non-overlapping per variant. alternative.me value dated D used at D+1."
r = E.evaluate(HERE, "B07 item 4: Fear & Greed extreme-fear entries (long-only)", variants, notes, placebo=E.shift_placebo())
if r:
    # pooled BTC/ETH/SOL row for the primary horizon, SE clustered by event date
    H = r["primary"].split("_H")[1]; out = {}
    for seg in ("fit", "holdout"):
        rows = pd.read_csv(os.path.join(HERE, "exports", "trades_all_variants.csv")); rows = rows[(rows.variant.str.endswith("_H" + H)) & (rows.segment == seg)]
        if len(rows) < 3: out[seg] = dict(n=len(rows), note="too few"); continue
        x = rows.net_bps_PF.values; cl = rows.entry_time.str[:10].values; m = x.mean(); g = pd.Series(x - m).groupby(cl).sum().values
        G = len(g); se = np.sqrt(G / (G - 1) * (g ** 2).sum()) / len(x) if G > 1 else None
        out[seg] = dict(n=int(len(x)), clusters=int(G), net_bps=float(m), gross_bps=float(rows.gross_bps.mean()), t_clustered=float(m / se) if se else None)
    j = json.load(open(os.path.join(HERE, "results.json"))); j["pooled_primary_horizon"] = dict(horizon_days=int(H), note="BTC+ETH+SOL trades pooled, PF cost, SE clustered by entry date", **out)
    L.write_json(HERE, j); open(os.path.join(HERE, "results.md"), "a").write("\nPooled BTC/ETH/SOL (primary horizon, clustered by entry date): " + json.dumps(j["pooled_primary_horizon"]) + "\n")
    print(r["primary"], r["trade_count"], r["mean_net_bps"], r["t_stat"], r["verdict"], out)
