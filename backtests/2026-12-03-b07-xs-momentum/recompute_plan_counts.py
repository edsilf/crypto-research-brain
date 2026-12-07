#!/usr/bin/env python3
"""Second computation only: item 3 random-quintile baseline at the plan's 10,000 draws,
and PBO CSCV at COMMON S=16, on the existing outputs. Does not re-select primaries or
re-score a new holdout path. Disclosed as a second computation (Overseer 1 fix)."""
import sys, os, glob, json, math, datetime as dt, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch"))
import b07lib as L
HERE = os.path.dirname(os.path.abspath(__file__))
STABLE = {"USDT", "USDC", "DAI", "PYUSD", "EURC", "GUSD", "PAX", "BUSD", "USDS"}; WRAP = {"WBTC", "CBETH", "CBBTC", "WETH", "STETH"}
N_DRAW = 10000; SEED = L.SEED; PBO_S = 16
O, C, Q = {}, {}, {}
for f in sorted(glob.glob(os.path.join(L.DATA, "xs", "cb_86400_*-USD.csv"))):
    base = os.path.basename(f)[9:-8]
    if base in STABLE or base in WRAP: continue
    df = L.load_cb(f"{base}-USD", 86400, sub="xs")
    if len(df) < 30: continue
    med = df.close.median(); cv = df.close.std() / df.close.mean()
    if 0.97 <= med <= 1.03 and cv < 0.02: continue
    O[base], C[base], Q[base] = df.open, df.close, df.close * df.volume
O = pd.DataFrame(O); C = pd.DataFrame(C); Q = pd.DataFrame(Q)
days = pd.date_range(O.index.min(), O.index.max(), freq="D", tz="UTC"); O, C, Q = O.reindex(days), C.reindex(days), Q.reindex(days)
nbars = C.notna().cumsum(); q30 = Q.rolling(30, min_periods=1).sum(); lastc = C.ffill()

def hold_ret(names, s, e):
    out = {}
    for n_ in names:
        o0 = O.at[s, n_]; o1 = O.at[e, n_] if e in O.index else np.nan
        if np.isnan(o1): o1 = lastc.at[e - pd.Timedelta(days=1), n_]
        out[n_] = o1 / o0 - 1
    return out
def universe(s):
    eve = s - pd.Timedelta(days=1)
    if eve not in C.index: return []
    ok = (nbars.loc[eve] >= 365) & C.loc[eve].notna() & O.loc[s].notna()
    cand = q30.loc[eve][ok].sort_values(ascending=False); return list(cand.index[:20])

# Precompute each Sunday week used by J1K1/J2K2 (phase=6)
weeks = []
rdays = [d for d in days if d.weekday() == 6 and d + pd.Timedelta(days=7) <= days[-1]]
for s in rdays:
    e = s + pd.Timedelta(days=7); U = universe(s)
    if len(U) < 10:
        weeks.append(dict(s=s, valid=False)); continue
    # hold returns for every name with an open at s (so a sleeve can persist off-universe)
    all_names = [n_ for n_ in O.columns if not pd.isna(O.at[s, n_])]
    r_all = hold_ret(all_names, s, e)
    rU = {n_: r_all[n_] for n_ in U}
    gU = np.array([rU[n_] for n_ in U], float)
    weeks.append(dict(s=s, valid=True, U=list(U), gU=gU, r_all=r_all, nq=math.ceil(len(U) / 5), bench=float(gU.mean())))

obs = {nm: pd.read_csv(os.path.join(HERE, "exports", f"weeks_{nm}.csv"), parse_dates=["week"]) for nm in ("J1K1", "J2K2")}
split = pd.Timestamp(json.load(open(os.path.join(HERE, "fit_selection.json")))["split"])
if split.tzinfo is None: split = split.tz_localize("UTC")

def seg_mask(valid_weeks, part):
    idx = np.array([w["s"] for w in valid_weeks])
    return (idx < split) if part == "fit" else (idx >= split)

valid = [w for w in weeks if w["valid"]]
print("precomputed valid weeks", len(valid), "first", valid[0]["s"], "last", valid[-1]["s"], "split", split, flush=True)

def random_excess_means(K, n_draw, seed):
    """Return arrays of mean gross excess (strat_g - bench_g) for fit and holdout, n_draw long.
    K=1: each week an independent random quintile, equal-weight, fully invested.
    K=2: two half-capital sleeves, sleeve k rebalanced on weeks with wi % 2 == k; weekly
    strat_g is the equal average of live sleeves' hold returns (matches run.py simulate)."""
    rng = np.random.default_rng(seed)
    nW = len(valid)
    fit_m = np.empty(n_draw); hol_m = np.empty(n_draw)
    fit_ix = np.array([i for i, w in enumerate(valid) if w["s"] < split])
    hol_ix = np.array([i for i, w in enumerate(valid) if w["s"] >= split])
    benches = np.array([w["bench"] for w in valid])
    for b in range(n_draw):
        if K == 1:
            sg = np.empty(nW)
            for i, w in enumerate(valid):
                pick = rng.choice(len(w["gU"]), w["nq"], replace=False); sg[i] = w["gU"][pick].mean()
        else:
            # two sleeves; sleeve k's names chosen on weeks i%2==k, then that sleeve's return
            # each subsequent week until next rebalance is the hold-return of its current names
            # In run.py, each week BOTH sleeves earn that week's hold return of their current books,
            # and sleeve k is rebalanced at the open of weeks where wi%K==k.
            # For random picks, a sleeve keeps the same names (equal weight, no drift needed for GROSS
            # week return if we use equal-weight each week on the frozen name set... wait:
            # run.py drifts weights by (1+r) within the week, but weekly sleeve return is just
            # equal-weight (at last rebalance, then drifted) hold return of those names.
            # First week after rebalance: equal weight, return = mean(g_picked).
            # Next week before rebalance: weights have drifted, return = sum(w_i * r_i).
            # To stay faithful I must carry drifted weights. But hold returns are week-specific
            # and names may drop out of next week's price. run.py uses hold_ret of the sleeve's
            # current names on the new week's open-to-open.
            sleeve_w = [None, None]
            sg = np.empty(nW)
            for i, w in enumerate(valid):
                k = i % 2
                pick = rng.choice(len(w["U"]), w["nq"], replace=False)
                sleeve_w[k] = {w["U"][j]: 1.0 / w["nq"] for j in pick}
                parts, newsl = [], []
                for sl in sleeve_w:
                    if sl is None:
                        newsl.append(None); continue
                    rs = []
                    for n_, wt in sl.items():
                        r = w["r_all"].get(n_)
                        if r is None or (isinstance(r, float) and (r != r)):
                            raise RuntimeError(f"missing hold return for {n_} at {w['s']}")
                        rs.append((n_, wt, r))
                    tot = sum(wt * (1 + r) for _, wt, r in rs)
                    parts.append(tot - 1)
                    newsl.append({n_: wt * (1 + r) / tot for n_, wt, r in rs})
                sleeve_w = newsl
                sg[i] = float(np.mean(parts)) if parts else 0.0
        ex = sg - benches
        fit_m[b] = ex[fit_ix].mean(); hol_m[b] = ex[hol_ix].mean()
        if (b + 1) % 500 == 0: print(f"  K={K} draw {b+1}/{n_draw}", flush=True)
    return fit_m, hol_m

# Observed gross excess from existing CSVs (not recomputed)
out = dict(kind="second_computation", computed_at=dt.datetime.now().astimezone().isoformat(),
           note="Random-quintile p-values and PBO recomputed at the plan counts (N=10,000, CSCV S=16) on the existing item-3 outputs. Primaries were not re-selected. Holdout trades and net statistics are unchanged. This is a second look at significance only (Overseer 1).",
           n_draw=N_DRAW, seed=SEED, pbo_S=PBO_S, previous=dict(n_draw=200, pbo_S=8))
for nm, K in (("J1K1", 1), ("J2K2", 2)):
    d = obs[nm]; d["week"] = pd.to_datetime(d["week"], utc=True)
    v = d[d.valid]
    obs_fit = (v[v.segment == "fit"].strat_g - v[v.segment == "fit"].bench_g).mean()
    obs_hol = (v[v.segment == "holdout"].strat_g - v[v.segment == "holdout"].bench_g).mean()
    print(nm, "obs gross excess fit", obs_fit, "holdout", obs_hol, flush=True)
    fit_m, hol_m = random_excess_means(K, N_DRAW, SEED)
    pf = float((1 + (fit_m >= obs_fit).sum()) / (N_DRAW + 1))
    ph = float((1 + (hol_m >= obs_hol).sum()) / (N_DRAW + 1))
    out[nm] = dict(obs_gross_excess_fit=float(obs_fit), obs_gross_excess_holdout=float(obs_hol),
                   rand_p_fit=pf, rand_p_holdout=ph, n_draw=N_DRAW,
                   sim_fit_mean=float(fit_m.mean()), sim_holdout_mean=float(hol_m.mean()),
                   previous_rand_p_fit=json.load(open(os.path.join(HERE, "results.json")))["rows"][nm]["fit"]["rand_p"],
                   previous_rand_p_holdout=json.load(open(os.path.join(HERE, "results.json")))["rows"][nm]["holdout"]["rand_p"])
    print(nm, "new rand_p fit", pf, "holdout", ph, flush=True)

# PBO S=16 on existing weekly net-excess series of the 16 variants (2 co-primaries + 14 secondary)
fam = {}
for nm in ("J1K1", "J2K2"):
    d = obs[nm].copy(); d["week"] = pd.to_datetime(d["week"], utc=True)
    fam[nm] = d[(d.valid) & (d.segment == "fit")].set_index("week")
for fn in sorted(glob.glob(os.path.join(HERE, "exports", "weeks_secondary_*.csv"))):
    k = os.path.basename(fn)[len("weeks_secondary_"):-4]
    d = pd.read_csv(fn, parse_dates=["week"]); d["week"] = pd.to_datetime(d["week"], utc=True)
    fam[k] = d[(d.valid) & (d.week < split)].set_index("week")
idx = sorted(set().union(*[set(x.index) for x in fam.values()]))
M = np.column_stack([(x.strat_n - x.bench_n).reindex(idx, fill_value=0).values for x in fam.values()])
pbo16, reason16 = L.pbo_cscv(M, S=16)
pbo8, reason8 = L.pbo_cscv(M, S=8)
out["pbo"] = dict(S16=pbo16, S16_reason=reason16, S8_recomputed_check=pbo8, S8_reason=reason8,
                  previous_reported_S8=json.load(open(os.path.join(HERE, "results.json")))["pbo"],
                  variants=list(fam), n_variants=len(fam), fit_rows=len(idx))
print("PBO S=16", pbo16, reason16, "S=8 check", pbo8, flush=True)
json.dump(out, open(os.path.join(HERE, "recompute_plan_counts.json"), "w"), indent=1)
print("wrote recompute_plan_counts.json", flush=True)
