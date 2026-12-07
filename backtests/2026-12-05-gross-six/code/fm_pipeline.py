"""four-mood: evaluate one family member on one block (PREREG sections 8-11). Shared by run_fourmood.py and selftest.py."""
import numpy as np
from fm_params import H, BANK, BASE, rt, delay_of, FM_VARIANTS, UNITS, plateau_configs, B_RAND, B_SHUF
import fm_engine as EN, fm_regime as RG, fm_stats as ST

def build_coins(native, names, P, G):
    """native: {name: (ts,o,h,l,c,v,placeholder)}"""
    return [EN.Coin(n, G, *native[n], P) for n in names]

def elig_ts(coin):
    F = coin.F; ok = ~(np.isnan(F["T"]) | np.isnan(F["P"]) | np.isnan(F["rho"]) | np.isnan(F["DD"]) | np.isnan(F["BW"]))
    idx = np.where(ok & coin.present)[0]
    return int(coin.G[idx[0]] + H) if len(idx) else 2**62

# ---------- wrappers returning a uniform record: trades(list), daily(list), extra ----------
def run_fm(coins, P, row, a, b, variant, unit, intent_override=None):
    frac = 1.0 / 3 if unit == "BASKET" else 1.0
    el = {c.name: elig_ts(c) for c in coins}
    r = EN.run_book(coins, P, row, a, b, subs=FM_VARIANTS[variant], unit_frac=frac, intent_override=intent_override, elig=el)
    r["daily"] = EN.daily_from_hourly(r["hourly"], max(a, min(el.values())), b); del r["hourly"]
    return r

def run_rf(coins, P, row, a, b, unit, conf_override=None):
    frac = 1.0 / 3 if unit == "BASKET" else 1.0
    el = {c.name: elig_ts(c) for c in coins}
    r = EN.run_rfhold(coins, P, row, a, b, unit_frac=frac, conf_override=conf_override, elig=el)
    r["daily"] = EN.daily_from_hourly(r["hourly"], max(a, min(el.values())), b); del r["hourly"]
    r["trades"] = [dict(entry_ts=s["start_ts"], ret=s["ret"], net=s["ret"], gross=s["ret"], cost=0.0, notional=1.0, hold_bars=s["bars"]) for s in r["segments"]]
    return r

def run_bh(coins, row, a, b):
    el = {c.name: elig_ts(c) for c in coins}
    r = EN.run_bh(coins, row, max(a, min(el.values())), b, elig=el)
    r["daily"] = EN.daily_from_hourly(r["hourly"], max(a, min(el.values())), b); del r["hourly"]; return r

def s1_filter_from(coins_by_name, conf_override=None):
    def f(sym, t_sig_close):
        c = coins_by_name.get(sym)
        if c is None: return (False, 1.0)
        g = int((t_sig_close - H - c.G[0]) // H)
        if g < 0 or g >= len(c.G): return (False, 1.0)
        cf = int((conf_override[sym] if conf_override else c.conf)[g])
        if cf in (RG.CALM, RG.RANGING): return (True, 1.0)
        if cf == RG.NERVOUS: return (True, 0.5)
        return (False, 1.0)
    return f

S1ROW = {"KRK_PF": "pf", "KRK_PF_2X": "pf2x", "KRK_PF_2X_D1": "pf2x", "KRK_MAKER": "maker", "HL_TT": "hl_tt", "HL_MM": "hl_mm", "BUS_TT": "bus_tt", "BUS_TT_2X": "bus_tt_2x", "GROSS": "gross"}
def _s1s2_trades(closed):
    return [dict(coin=t["sym"], side=t["side"], entry_ts=int(t["entry_ts"]), exit_ts=int(t["exit_ts"]), E=t["entry"], X=t["exit"], notional=t["notional"],
                 gross=t["gross_usd"], cost=t["cost_usd"], net=t["net_usd"], ret=t["net_usd"] / t["notional"], hold_bars=int((t["exit_ts"] - t["entry_ts"]) // H),
                 reason=t["reason"], equity_after=t["equity_after"], gap_overlap=t["gap_overlap"], stop0=t.get("stop"), target=t.get("target"),
                 sub=("S1" if t.get("tag") == "trend_momentum_v1" else "S2")) for t in closed]

def run_s1(S, s1data, coins_by_name, row, a, b, filtered=True, conf_override=None):
    S.FILTER = s1_filter_from(coins_by_name, conf_override) if filtered else None; S.DELAY = delay_of(row)
    try:
        bk, daily, marks = S.run_s1(s1data, a, b, S1ROW[row])
    finally: S.FILTER = None; S.DELAY = 0
    tr = [t for t in _s1s2_trades(bk.closed) if not t["gap_overlap"]]
    return dict(trades=tr, daily=[(a, BANK)] + list(daily), skips=bk.skips, censored=len(bk.open))

def run_s2(S, s2data, coins_by_name, row, a, b, filtered=True, conf_override=None):
    S.FILTER = s1_filter_from(coins_by_name, conf_override) if filtered else None; S.DELAY = delay_of(row)
    try:
        bk, daily, marks, weeks = S.run_s2(s2data, a, b, S1ROW[row], True)
    finally: S.FILTER = None; S.DELAY = 0
    tr = [t for t in _s1s2_trades(bk.closed) if not t["gap_overlap"]]
    return dict(trades=tr, daily=[(a, BANK)] + [x for x in daily if x[0] > a], skips=bk.skips, censored=len(bk.open), weeks=len(weeks))

class Ctx:
    """everything needed to run any family member: native arrays, grid, S1/S2 module and data"""
    def __init__(s, native, G, S=None, s1data=None, s2data=None, s2_names=None):
        s.native = native; s.G = G; s.S = S; s.s1data = s1data; s.s2data = s2data; s.s2_names = s2_names or []; s.cache = {}
    def coins(s, names, P):
        key = (tuple(names), tuple(sorted(P.items())))
        if key not in s.cache:
            if len(s.cache) > 40: s.cache.clear()
            s.cache[key] = build_coins(s.native, names, P, s.G)
        return s.cache[key]

def run_member(ctx, member, P, row, a, b, shuffle_lag=None):
    """one run of family member 'VARIANT|UNIT' -> dict(trades, daily, ...). shuffle_lag: C2 circular shift inside [a, b)."""
    v, u = member.split("|"); names = UNITS.get(u, ctx.s2_names)
    if v == "S2+RF": names = ctx.s2_names
    coins = ctx.coins(names, P); G = ctx.G
    ga = int(max(0, (a - G[0]) // H)); gb = int(min(len(G), (b - G[0]) // H))
    def shifted(attr):
        return {c.name: ST.circ_shift_block(getattr(c, attr), ga, gb, shuffle_lag) for c in coins} if shuffle_lag is not None else None
    if v in FM_VARIANTS: return run_fm(coins, P, row, a, b, v, u, intent_override=shifted("intent_base"))
    if v == "RF-HOLD": return run_rf(coins, P, row, a, b, u, conf_override=shifted("conf"))
    cb = {c.name: c for c in coins}
    if v == "S1+RF":
        ctx.S.set_universe(names); return run_s1(ctx.S, {k: ctx.s1data[k] for k in names if k in ctx.s1data}, cb, row, a, b, True, shifted("conf"))
    if v == "S2+RF": return run_s2(ctx.S, ctx.s2data, cb, row, a, b, True, shifted("conf"))
    raise ValueError(member)

def reference(ctx, member, row, a, b):
    """unfiltered S1 / S2 reference and B&H for the unit (outside m)"""
    v, u = member.split("|"); out = {}
    if v == "S1+RF":
        names = UNITS[u]; ctx.S.set_universe(names); cb = {c.name: c for c in ctx.coins(names, BASE)}
        out["unfiltered"] = run_s1(ctx.S, {k: ctx.s1data[k] for k in names if k in ctx.s1data}, cb, row, a, b, False)
    if v == "S2+RF":
        cb = {c.name: c for c in ctx.coins(ctx.s2_names, BASE)}; out["unfiltered"] = run_s2(ctx.S, ctx.s2data, cb, row, a, b, False)
    return out

def summarize(member, run, bh_daily):
    v = member.split("|")[0]
    st, dr = ST.trade_stats(run["trades"], run["daily"])
    bh = ST.equity_stats(bh_daily); st["bh"] = {k: bh[k] for k in ("total_return_pct", "max_dd_pct", "sharpe", "equity_end")}
    if v == "RF-HOLD":
        dd = ST.daily_diff_stats(run["daily"], bh_daily); st["rf_diff"] = {k: dd[k] for k in ("n_days", "mean_diff", "t", "t_cl", "t_gate")}
        st["primary_t"] = dd["t_gate"]; st["primary_mean"] = dd["mean_diff"]
        st["total_net_usd"] = (st["equity_end"] - BANK) if st.get("equity_end") is not None else None
    else:
        st["primary_t"] = st["t_gate"]; st["primary_mean"] = st["mean_net_ret"]
    st["daily_rets"] = dr
    return st

def screen(st):
    return bool(st["trades"] >= 100 and st["primary_mean"] is not None and st["primary_mean"] > 0 and (st.get("total_net_usd") or 0) > 0
                and st["primary_t"] is not None and st["primary_t"] > 3)

def controls(ctx, member, P, a, b, base_run, base_st, bh_daily, seed_idx, B1=B_RAND, B2=B_SHUF, seed=20261204, row="KRK_PF"):
    """C1 matched random and C2 shuffled timing on row KRK_PF (row argument exists only for the synthetic self-test). Returns dict(p_rand, p_shuf, p, ...)."""
    v, u = member.split("|"); names = (ctx.s2_names if v == "S2+RF" else UNITS[u]); coins = ctx.coins(names, P)
    rts = {c.name: rt(c.name, row) for c in coins}; obs = base_st["primary_mean"]
    if v == "RF-HOLD":
        rng = np.random.default_rng(seed + seed_idx); G = ctx.G
        ga = int(max(0, (a - G[0]) // H)); gb = int(min(len(G), (b - G[0]) // H)); rand = []
        for _ in range(B1):
            ov = {}
            for c in coins:
                x = c.conf[ga:gb]; on = np.isin(x, (RG.CALM, RG.RANGING, RG.NERVOUS))
                cuts = np.r_[0, np.where(np.diff(on.astype(int)) != 0)[0] + 1, len(x)]
                segs = [x[i:j] for i, j in zip(cuts[:-1], cuts[1:])]
                ons = [s_ for s_ in segs if np.isin(s_[0], (RG.CALM, RG.RANGING, RG.NERVOUS))]; offs = [s_ for s_ in segs if not np.isin(s_[0], (RG.CALM, RG.RANGING, RG.NERVOUS))]
                rng.shuffle(ons); rng.shuffle(offs); seq = []
                first_on = rng.random() < 0.5
                while ons or offs:
                    if (first_on and ons) or not offs: seq.append(ons.pop())
                    else: seq.append(offs.pop())
                    first_on = not first_on
                y = c.conf.copy(); y[ga:gb] = np.concatenate(seq) if seq else x; ov[c.name] = y
            r = run_rf(coins, P, row, a, b, u, conf_override=ov); d = ST.daily_diff_stats(r["daily"], bh_daily)
            rand.append(d["mean_diff"] if d["mean_diff"] is not None else 0.0)
        rand = np.array(rand)
    else:
        rand = ST.matched_random(coins, base_run["trades"], rts, a, b, B1, seed + seed_idx)
    p_rand = ST.perm_p(obs, rand)
    span = int((b - max(a, ctx.G[0])) // H); lags = ST.shuffle_lags(span, B2, seed + 1000 + seed_idx); sh = []
    for L in lags:
        r = run_member(ctx, member, P, row, a, b, shuffle_lag=int(L))
        if v == "RF-HOLD":
            d = ST.daily_diff_stats(r["daily"], bh_daily); sh.append(d["mean_diff"] if d["mean_diff"] is not None else 0.0)
        else:
            rr = [t["ret"] for t in r["trades"]]; sh.append(float(np.mean(rr)) if rr else 0.0)
    p_shuf = ST.perm_p(obs, sh) if len(sh) else 1.0
    out = dict(p_rand=p_rand, p_shuf=p_shuf, p=max(p_rand, p_shuf), B_rand=len(rand), B_shuf=len(sh),
               rand_p95=(float(np.percentile(rand, 95)) if len(rand) else None))
    if v in FM_VARIANTS:
        rs = ST.matched_random(coins, base_run["trades"], rts, a, b, B1, seed + 2000 + seed_idx, regime_strat=True)
        out["p_rand_regime_stratified_info"] = ST.perm_p(obs, rs)
    return out

def plateau_wf_pbo(ctx, member, a, b, base_st, bh_daily, row="KRK_PF"):
    """G7/G8/G10 on row KRK_PF (row argument exists only for the synthetic self-test)."""
    v = member.split("|")[0]; runs = {}; res = []
    for name, P in plateau_configs(v):
        r = run_member(ctx, member, P, row, a, b); s = summarize(member, r, bh_daily)
        runs[name] = dict(trades=r["trades"], daily=r["daily"], st=s)
        if name != "base": res.append((name, s["primary_mean"], s["primary_t"]))
    pl = ST.plateau_verdict(base_st["primary_t"], res)
    wf = ST.walk_forward({k: dict(trades=x["trades"], daily=x["daily"]) for k, x in runs.items()}, a, b)
    L = min(len(x["st"]["daily_rets"]) for x in runs.values())
    M = np.column_stack([x["st"]["daily_rets"][-L:] for x in runs.values()]) if L >= 32 else None
    pbo = ST.pbo_cscv(M, 16) if M is not None else dict(pbo=None)
    return dict(plateau=pl, plateau_configs=[dict(name=n, mean=m, t=t) for n, m, t in res], walk_forward=wf, pbo=pbo)
