#!/usr/bin/env python3
"""B07 item 13: Solana DEX volume regime. Data: DefiLlama dexs overview (solana; ethereum as placebo) + Coinbase daily SOL-USD."""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07engine as E
HERE = os.path.dirname(os.path.abspath(__file__))
def vol(chain):
    d = json.load(open(os.path.join(L.DATA, f"llama_dex_{chain}.json")))["totalDataChart"]
    s = pd.Series({pd.Timestamp(int(t), unit="s", tz="UTC").floor("D"): float(v) for t, v in d}).sort_index(); return s[s.index < L.CUT].asfreq("D")
px = L.load_cb("SOL-USD"); T = px.index; n = len(T); Dd = T - pd.Timedelta(days=2)
def build(chain, name):
    v = vol(chain); V7 = v.rolling(7, min_periods=7).sum(); C = V7 / V7.shift(7) - 1; q = C.rolling(180, min_periods=180).quantile(2 / 3)
    c, qq = C.reindex(Dd).values, q.reindex(Dd).values; ok = ~np.isnan(c) & ~np.isnan(qq); e = ok & (c >= qq)
    return dict(name=name, asset="SOL", times=T, opn=px.open.values, trades=E.machine(e, np.zeros(n, bool), 7, n), elig=list(np.where(ok)[0]), cond=(e, np.zeros(n, bool)), max_hold=7)
prim = build("solana", "solana_dexvol_7d")
notes = "C_D = 7-day sum of Solana DEX volume vs prior 7 days; entry top tercile of trailing 180 C, used at open D+2; hold 7 days; re-entry after exit. SOL measured all-in not measured (70 floor). Pump.fun graduation: not measured (Dune key)."
r = E.evaluate(HERE, "B07 item 13: Solana DEX volume regime (long SOL, 7-day hold)", [prim], notes, placebo=E.shift_placebo())
if r:
    pl = build("ethereum", "PLACEBO_ethereum_dexvol_on_SOL"); a, s, b = prim["seg"]
    fs = E.segment(pl, a, s, "fit")[0]; hs = E.segment(pl, s, b + pd.Timedelta(seconds=1), "holdout")[0]
    j = json.load(open(os.path.join(HERE, "results.json"))); keep = ("n", "mean_gross_bps", "mean_net_bps", "t", "rand_p")
    j["placebo_ethereum_volume"] = dict(note="same rule driven by Ethereum DEX volume, traded on SOL, same split dates (reported, not a variant)", fit={k: fs[k] for k in keep}, holdout={k: hs[k] for k in keep})
    L.write_json(HERE, j); open(os.path.join(HERE, "results.md"), "a").write("\nEthereum-volume placebo on SOL: " + json.dumps(j["placebo_ethereum_volume"]) + "\n")
    print(r["trade_count"], r["mean_net_bps"], r["t_stat"], r["verdict"], j["placebo_ethereum_volume"])
