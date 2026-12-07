"""Amendment 4 sec 7: Block A (ten-year) signal counts and the power flag (threshold ceil(100/R) = 240). SIGNALS ONLY: entry conditions, swings, bursts, limit-order touches.
No return, P&L, stop/target outcome or test statistic. Block B is NOT counted. Same UPPER/LOWER definitions as Appendix A (count_signals.py). Writes ../COUNTS-blockA-10y.tsv and .json."""
import json, math, time
import round2_v4  # noqa: F401
import numpy as np, pandas as pd
import common_v2 as C, engine as E, variants as V, signals as S
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent; A0, A1 = C.WINDOW_START, C.SPLIT
R = (C.END_EXCL - C.SPLIT) / (C.SPLIT - C.WINDOW_START); THR = math.ceil(100 / R)
mk = E.Market.from_snapshot()

def spaced(ent, tf):
    out = []; last = {}
    for e in sorted(ent, key=lambda x: (x["t"], x["coin"])):
        if e["coin"] in last and e["t"] - last[e["coin"]] < (C.COOLDOWN[tf] + 1) * C.BAR[tf]: continue
        last[e["coin"]] = e["t"]; out.append(e)
    return out
def capped(ent, tf):
    open_ = {}; cool = {}; n = 0
    for e in sorted(ent, key=lambda x: (x["t"], x.get("t0", x["t"]), x["coin"])):
        for k in [k for k, v in open_.items() if v <= e["t"]]: cool[k] = open_.pop(k) + C.COOLDOWN[tf] * C.BAR[tf]
        if e["coin"] in open_ or len(open_) >= 5 or e["t"] < cool.get(e["coin"], 0): continue
        open_[e["coin"]] = e["t"] + e["hold"] * C.BAR[tf]; n += 1
    return n
inA = lambda t: A0 <= t < A1
rows = []; extra = {}
for tf in ("4h", "1d", "1w"):
    t = time.time(); sg = [s for s in V.w_signals(mk, tf) if inA(s.t_sig)]
    ent = [dict(coin=s.coin, t=s.t_sig, hold=C.MAXHOLD[tf]) for s in sg]
    rows.append(dict(variant=f"W-{tf}", raw_entries=len(ent), UPPER=len(spaced(ent, tf)), LOWER_approx=capped(ent, tf), secs=round(time.time() - t, 1)))
for tf in ("4h", "1d"):
    t = time.time(); sg = [s for s in V.p_signals(mk, tf) if inA(s.t_sig)]
    ent = [dict(coin=s.coin, t=s.t_sig, hold=C.MAXHOLD[tf]) for s in sg]
    rows.append(dict(variant=f"P-{tf}", raw_entries=len(ent), UPPER=len(spaced(ent, tf)), LOWER_approx=capped(ent, tf), secs=round(time.time() - t, 1)))
for tf in ("4h", "1d", "1w"):
    t = time.time(); orders = [s for s in V.f_signals(mk, tf) if inA(s.t_sig)]; ent = []; filled = 0
    for s in orders:
        a = mk.a[s.coin]; i0 = int(np.searchsorted(a["ts"], s.t_sig)); i1 = int(np.searchsorted(a["ts"], s.exp_t))
        if i1 <= i0: continue
        lo = a["l"][i0:i1]; hi = a["h"][i0:i1]; f = np.flatnonzero(lo <= s.L)
        if not len(f): continue
        cx = np.flatnonzero((hi > s.T) | (lo <= s.S))
        if len(cx) and cx[0] < f[0]: continue
        filled += 1; ft = int(a["ts"][i0 + f[0]])
        if ft >= A1: continue
        ent.append(dict(coin=s.coin, t=ft, t0=s.t_sig, hold=s.hold_s // C.BAR[tf]))
    rows.append(dict(variant=f"F-{tf}", raw_entries=len(ent), UPPER=len(spaced(ent, tf)), LOWER_approx=capped(ent, tf), secs=round(time.time() - t, 1), uncrossed_setups=len(orders), filled_before_cancel=filled))
for r in rows:
    r["flag"] = "UNDERPOWERED-BY-COUNT" if r["UPPER"] < THR else ("AT-RISK" if r["LOWER_approx"] < THR else "ok")
    r["expected_blockB_upper"] = round(R * r["UPPER"], 1); r["expected_blockB_lower"] = round(R * r["LOWER_approx"], 1)
# P-veto (Amendment 1): S1 entry signals in Block A and how many the veto would remove
s1 = [s for s in V.s1_signals(mk, elig_from=C.TRAIN_START) if inA(s.t_sig)]
up = len(s1); vu = sum(V.vetoed(mk, s.coin, s.t_sig) for s in s1)
last = {}; lo_list = []
for s in sorted(s1, key=lambda s: (s.t_sig, s.coin)):
    if s.coin in last and s.t_sig - last[s.coin] < 48 * 3600: continue
    last[s.coin] = s.t_sig; lo_list.append(s)
vl = sum(V.vetoed(mk, s.coin, s.t_sig) for s in lo_list)
extra = dict(R=R, threshold=THR, blockA=(A0, A1), END_EXCL=C.END_EXCL, pveto=dict(s1_upper=up, s1_lower_48h=len(lo_list), vetoed_upper=int(vu), vetoed_lower=int(vl), flag=("UNDERPOWERED-BY-COUNT (vetoed < 100)" if vu < 100 else ("AT-RISK" if vl < 100 else "ok"))),
             eligible_coins_by_year={y: sum(1 for c in mk.coins if mk.a[c]["ts"][0] < int(pd.Timestamp(f"{y}-12-31", tz="UTC").timestamp())) for y in range(2017, 2027)})
df = pd.DataFrame(rows); df.to_csv(OUT / "COUNTS-blockA-10y.tsv", sep="\t", index=False); json.dump(extra, open(OUT / "COUNTS-blockA-10y.json", "w"), indent=1)
print(df.to_string(index=False)); print(json.dumps(extra, indent=1))
