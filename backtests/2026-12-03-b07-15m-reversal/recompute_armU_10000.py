#!/usr/bin/env python3
"""Second computation: item 6 Arm U random-entry p at the plan's 10,000 draws (the run used 1,000 because n>5000).
Uses existing trades and price series. Does not re-select the primary or change holdout nets. Overseer 1 fix."""
import sys, os, json, datetime as dt, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch"))
import b07lib as L
HERE = os.path.dirname(os.path.abspath(__file__))
N_DRAW=10000; SEED=L.SEED
tr=pd.read_csv(os.path.join(HERE,"exports","trades_all_variants.csv"))
out=dict(kind="second_computation", computed_at=dt.datetime.now().astimezone().isoformat(),
         note="Arm U random-entry p recomputed at N=10,000 (plan / COMMON). The original run used 1,000 draws because n>5,000. Primaries not re-selected; trade lists and net statistics unchanged.",
         n_draw=N_DRAW, seed=SEED, previous_n_draw=1000, variants={})
prev=json.load(open(os.path.join(HERE,"results.json")))
for asset in ("BTC","ETH","SOL"):
    px=L.load_cb(f"{asset}-USD", 900, fill=True)
    times=px.index; opn=px.open.values; pos=pd.Series(np.arange(len(times)), index=times)
    name=f"U_{asset}"; vprev=prev["rows"][name]
    rec={}
    for seg, key in (("fit","fit"),("holdout","holdout")):
        sub=tr[(tr.variant==name)&(tr.segment==seg)]
        et=pd.to_datetime(sub.entry_time, utc=True); xt=pd.to_datetime(sub.exit_time, utc=True)
        ie=pos.reindex(et).values; ix=pos.reindex(xt).values
        ok=np.isfinite(ie)&np.isfinite(ix); ie=ie[ok].astype(int); ix=ix[ok].astype(int)
        holds=ix-ie; obs=float(np.mean(opn[ix]/opn[ie]-1)) if len(ie) else 0.0
        # eligible: same rule as engine (all bars except last, after first)
        a,s,b = None,None,None
        # reconstruct segment bounds from first/last entry window in results
        start=pd.Timestamp(vprev[key]["start"]); end=pd.Timestamp(vprev[key]["end"])
        elig=np.where((times>=start)&(times<end)&(np.arange(len(times))>=1)&(np.arange(len(times))<len(times)-1))[0]
        # cap holds so i+h stays in range
        p, mean_g = L.random_entry_p(opn, elig, holds, obs, n_draw=N_DRAW, seed=SEED)
        rec[key]=dict(n=int(len(ie)), obs_mean_gross_bps=obs*1e4, rand_p=p, rand_mean_gross_bps=mean_g, n_draw=N_DRAW,
                      previous_rand_p=vprev[key]["rand_p"], previous_draws=vprev[key].get("rand_draws"))
        print(name, key, "n", len(ie), "new_p", p, "old_p", vprev[key]["rand_p"], flush=True)
    out["variants"][name]=rec
json.dump(out, open(os.path.join(HERE,"recompute_armU_10000.json"),"w"), indent=1)
print("wrote recompute_armU_10000.json")
