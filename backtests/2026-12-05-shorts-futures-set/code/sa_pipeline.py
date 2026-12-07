"""SHORT-ALLOWED runner (PREREG-SHORT-ALLOWED.md). Import only after sf_env.init(). Signal code: locked copies (lb/lookback.py via
sa_lookback, r2/*, fm/fm_regime) + the mirror rules of PREREG sec 4. No outcome statistic is computed at import."""
import math, os
import numpy as np, pandas as pd
import sf_params as P, sf_carry as CY
import common_v2 as C, signals as S, variants as V, engine as E0, round2_v4 as R4
import sa_engine_r2 as E
import sa_lookback as L
import fm_regime as RG, fm_params as FP
import sa_fm_engine as FE
H, D = P.H, P.D
FAMILY = (["SA-S1", "SA-V1", "SA-V2", "SA-V3", "SA-V4", "SA-V6", "SA-S2-LS", "SA-V5-LS"]
          + [f"SA-{k}-{tf}" for k, tfs in (("W", ("4h", "1d", "1w")), ("F", ("4h", "1d", "1w")), ("P", ("4h", "1d"))) for tf in tfs]
          + [f"SA-FM-FULL|{u}" for u in ("BTC", "ETH", "SOL", "BASKET")])
assert len(FAMILY) == P.M["SA"] == 20
LB_SPEC = {   # lookback-2026/fee-aware/run_fa.py VARIANTS (sha 253f6f84...e43f), shorts and carry added; S1 = lookback.py registered
    "SA-S1": ("s1", ("long", "short"), {}), "SA-V1": ("s1", ("short",), {}), "SA-V2": ("s1", ("long", "short"), dict(min_move_mult=3.0)),
    "SA-V3": ("s1", ("long", "short"), dict(target_atr=6.0, max_hold_h=96)), "SA-V4": ("s1", ("long", "short"), dict(fee_cap_eq=0.001)),
    "SA-V6": ("s1", ("short",), dict(min_move_mult=3.0)),
    "SA-S2-LS": ("s2", None, dict(s2_short=True)), "SA-V5-LS": ("s2", None, dict(biweekly=True, s2_short=True))}
LABEL = {v: ("INFORMATION-ONLY" if v in LB_SPEC else "SCREEN") for v in FAMILY}
# run matrix: name -> (cost row family, carry mode, funding source)
RUNS = {"PRIMARY": ("pf", "perp", "okx"), "PF_2X": ("pf2x", "perp", "okx"), "MARGIN": ("pf", "margin_gate", None),
        "MARGIN_LO": ("pf", "margin_lo", None), "HL": ("pf", "perp", "hl"), "BUS_TT": ("bus_tt", "perp", "okx"),
        "BUS_TT_2X": ("bus_tt2x", "perp", "okx"), "NOCARRY": ("pf", "none", None), "GROSS": ("gross", "none", None)}
GATING_RUNS = ("PRIMARY", "PF_2X", "MARGIN")
ROWMAP_FM = {"pf": "KRK_PF", "pf2x": "KRK_PF_2X", "bus_tt": "BUS_TT", "bus_tt2x": "BUS_TT_2X", "gross": "GROSS"}

class Ctx:
    """shared per-run data: funding sources, Coinbase 1h marks."""
    def __init__(s, coins=None):
        s.coins = coins or P.LB_UNIVERSE; s.F = {}
        s.marks = CY.Marks({c: _h1_open(c) for c in s.coins})
    def fund(s, src):
        if src is None: return None
        if src not in s.F: s.F[src] = CY.Funding(src, s.coins)
        return s.F[src]

def _h1_open(c):
    d = L.load("1h", c)
    return (d.ts.values.astype(np.int64), d.o.values.astype(float)) if d is not None else (np.array([], np.int64), np.array([], float))

class CostR2(E0.CostModel):
    """round-2 CostModel plus BUS sensitivity rows (no floor), read from the BUS_PCT set by the driver."""
    BUS = None
    def rt(self, coin, row):
        if row in ("bus_tt", "bus_tt2x"):
            if CostR2.BUS is None: raise RuntimeError("BUS_PCT not set")
            v = 2 * CostR2.BUS / 100 + self.meas.get(coin, 0.0); return v * (2 if row == "bus_tt2x" else 1)
        return super().rt(coin, row)

# ---------------- round-2 mirror signals (PREREG sec 4.3) ----------------
def w_signals_ls(mkt, tf):
    out = list(V.w_signals(mkt, tf)); W_, Hh = S.WIN[tf]
    for coin, (df, elig, atr, ratio, up) in V.w_features(mkt, tf).items():
        with np.errstate(invalid="ignore"): f = np.flatnonzero(np.abs(ratio - V.PHI) / V.PHI <= 0.03)
        pos = S.decluster(f, Hh); pos = pos[~up[pos]]
        for p in pos:
            if p < elig or np.isnan(atr[p]): continue
            out.append(E0.Sig(coin, -1, int(df.index[p] + C.BAR[tf]), "market", atr=float(atr[p]), hold_s=C.MAXHOLD[tf] * C.BAR[tf],
                              cooldown_s=C.COOLDOWN[tf] * C.BAR[tf], tag=f"W-{tf}-S"))
    return out

def p_signals_ls(mkt, tf):
    out = list(V.p_signals(mkt, tf))
    for coin, (df, elig, atr, b, pos) in V.p_features(mkt, tf).items():
        with np.errstate(invalid="ignore"): sell = b & (df.c.values < df.o.values)
        for p in S.decluster(np.flatnonzero(sell), S.PULSE_GAP[tf]):
            if p < elig or np.isnan(atr[p]): continue
            out.append(E0.Sig(coin, -1, int(df.index[p] + C.BAR[tf]), "market", atr=float(atr[p]), hold_s=C.MAXHOLD[tf] * C.BAR[tf],
                              cooldown_s=C.COOLDOWN[tf] * C.BAR[tf], tag=f"P-{tf}-S"))
    return out

def f_short_setups(mkt, tf):
    """mirror of round2_v4.f_setups: the same zigzag state machine on (-low, -high) gives confirmed DOWN legs (swing high A -> swing low B)."""
    d = {}
    for coin in mkt.coins:
        df = mkt.native(coin, tf); h, l, c = df.h.values, df.l.values, df.c.values
        atr = C.atr_wilder(h, l, c, 14); elig = C.eligible_from(df, V.WARM["F"][tf], tf); legs = []
        for s0, s1 in R4.segments(~np.isnan(c)):
            if s1 - s0 < V.WARM["F"][tf]: continue
            seg_elig = max(elig, s0 + V.WARM["F"][tf] - 1)
            for conf, ia, A_, ib, B_ in S.zigzag_up_setups(-l[s0:s1], -h[s0:s1], atr[s0:s1]):
                conf += s0; ia += s0; ib += s0
                if ia < seg_elig or B_ <= A_: continue
                mh = h[ib + 1:conf + 1].max() if conf >= ib + 1 else -np.inf
                legs.append(dict(conf=conf, ia=ia, ib=ib, A=-A_, B=-B_, D=max(ib - ia, 1), maxhigh=mh))
        d[coin] = (df, elig, legs)
    return d

def f_signals_ls(mkt, tf):
    out = list(V.f_signals(mkt, tf)); r = S.FIB_R
    for coin, (df, elig, legs) in f_short_setups(mkt, tf).items():
        for i, g in enumerate(legs):
            leg = g["A"] - g["B"]; Lv = g["B"] + r * leg; Sx = g["B"] + (r + E0.LIMIT_STOP_EXTRA) * leg
            if g["maxhigh"] >= Lv: continue
            close_t = int(df.index[g["conf"]] + C.BAR[tf]); Dd = g["D"]
            out.append(E0.Sig(coin, -1, close_t, "limit", L=Lv, S=Sx, T=g["B"], exp_t=close_t + max(3, 3 * Dd) * C.BAR[tf],
                              hold_s=min(3 * Dd, C.MAXHOLD[tf]) * C.BAR[tf], cooldown_s=C.COOLDOWN[tf] * C.BAR[tf], tag=f"F-{tf}-S", order=(g["conf"], i)))
    return out

R2_SIG = {"W": w_signals_ls, "F": f_signals_ls, "P": p_signals_ls}

# ---------------- four-mood data (Coinbase 1h, global grid) ----------------
def fm_coins(names, shorts=True):
    FE.SHORTS = shorts
    frames = {n: L.load("1h", n) for n in names}
    t0 = min(int(f.ts.min()) for f in frames.values()); t1 = max(int(f.ts.max()) for f in frames.values())
    G = np.arange(t0, t1 + H, H, dtype=np.int64); out = []
    for n in names:
        f = frames[n]; ph = f["placeholder"].values.astype(bool) if "placeholder" in f else np.zeros(len(f), bool)
        out.append(FE.Coin(n, G, f.ts.values.astype(np.int64), f.o.values, f.h.values, f.l.values, f.c.values, f.v.values, ph, dict(FP.BASE)))
    return out

def elig_ts(coin):
    """four-mood fm_pipeline.elig_ts (2026-12-04-four-mood/code/fm_pipeline.py), verbatim logic: first fill after all regime features exist"""
    F = coin.F; ok = ~(np.isnan(F["T"]) | np.isnan(F["P"]) | np.isnan(F["rho"]) | np.isnan(F["DD"]) | np.isnan(F["BW"]))
    idx = np.where(ok & coin.present)[0]
    return int(coin.G[idx[0]] + H) if len(idx) else 2**62

# ---------------- one book run ----------------
def run_variant(v, a_ts, b_ts, run, ctx, cache, long_only=False):
    """returns dict(trades=list of dict with keys coin, side(+1/-1), entry_ts, exit_ts, ret (net on equity at entry), carry, hold_h,
    stop_frac, tgt_frac, trail_frac), daily=[(ts, equity)], skips={})."""
    row, mode, src = RUNS[run]; F = ctx.fund(src)
    short_ok = CY.short_ok_from(ctx.fund("okx"))           # entries identical on every row: eligibility always from the PRIMARY funding source
    if v in LB_SPEC:
        kind, sides, opt = LB_SPEC[v]
        if long_only:
            sides = tuple(x for x in (sides or ()) if x == "long") if kind == "s1" else sides; opt = {k: x for k, x in opt.items() if k != "s2_short"}
            if kind == "s1" and not sides: return None
        L.CARRY = CY.carry_lb(mode, F, ctx.marks) if mode != "none" else None; L.SHORT_OK = short_ok
        if kind == "s1":
            if "s1" not in cache: cache["s1"] = L.s1_signals()
            bk, daily, _ = L.run_s1(cache["s1"], a_ts, b_ts, row, sides, opt)
        else:
            if "s2" not in cache: cache["s2"] = L.s2_data()
            bk, daily, _, _ = L.run_s2(cache["s2"], a_ts, b_ts, row, True, opt)
        L.CARRY = None
        tr = [dict(coin=r["sym"], side=1 if r["side"] == "long" else -1, entry_ts=r["entry_ts"], exit_ts=r["exit_ts"], ret=r["ret_on_eq"],
                   carry=r.get("carry_usd", 0.0), net=r["net_usd"], scored=not r["gap_overlap"], hold_h=(r["exit_ts"] - r["entry_ts"]) / H,
                   stop_frac=abs(r["stop"] - r["entry"]) / r["entry"] if r["stop"] is not None else None,
                   tgt_frac=abs(r["target"] - r["entry"]) / r["entry"] if r["target"] is not None else None, trail_frac=None) for r in bk.closed]
        return dict(trades=tr, daily=daily, skips=bk.skips, censored=len(bk.open))
    if v.startswith("SA-FM-FULL"):
        u = v.split("|")[1]; names = FP.UNITS[u]
        key = ("fm", u, long_only)
        if key not in cache: cache[key] = fm_coins(names, shorts=not long_only)
        coins = cache[key]; G = coins[0].G; FE.SHORTS = not long_only        # engine-time switch matches how the coins' intents were built
        FE.CARRY = CY.carry_fm(mode, G, F, ctx.marks) if mode != "none" else None; FE.SHORT_OK = short_ok
        el = {c.name: elig_ts(c) for c in coins}
        res = FE.run_book(coins, dict(FP.BASE), ROWMAP_FM[row], a_ts, b_ts, unit_frac=(1.0 / len(names)), elig=el)
        FE.CARRY = None
        tr = []
        for r in res["trades"]:
            tr.append(dict(coin=r["coin"], side=1 if r["side"] == "long" else -1, entry_ts=r["entry_ts"], exit_ts=r["exit_ts"],
                           ret=r["net"] / r["eq_entry"], carry=r.get("carry", 0.0), net=r["net"], scored=True, hold_h=r["hold_bars"],
                           stop_frac=abs(r["stop0"] - r["E"]) / r["E"], tgt_frac=(abs(r["target"] - r["E"]) / r["E"] if r["target"] is not None else None),
                           trail_frac=None, sub=r["sub"]))
        return dict(trades=tr, daily=FE.daily_from_hourly(res["hourly"], max(a_ts, min(el.values())), b_ts), skips=res["skips"], censored=len(res["censored"]))
    k, tf = v.split("-")[1], v.split("-")[2]
    if "mkt" not in cache: cache["mkt"] = E0.Market.from_snapshot()
    mkt = cache["mkt"]; key = ("sig", k, tf)
    if key not in cache: cache[key] = R2_SIG[k](mkt, tf)
    E.CARRY = CY.carry_r2(mode, F, ctx.marks) if mode != "none" else None; E.SHORT_OK = short_ok
    if "cost" not in cache: cache["cost"] = CostR2.from_csv(os.environ.get("SA_SPREAD") or str(P.SPREAD_CSV))
    R = E.run_book(mkt, [x for x in cache[key] if x.side > 0] if long_only else cache[key], a_ts, b_ts, row=row, cost=cache["cost"])
    E.CARRY = None
    tr = [dict(coin=r["coin"], side=int(r["side"]), entry_ts=int(r["fill_t"]), exit_ts=int(r["exit_t"]), ret=r["ret_on_eq"], carry=r.get("carry", 0.0),
               net=r["net"], scored=bool(r["scored"]), hold_h=(r["exit_t"] - r["fill_t"]) / H, stop_frac=abs(r["stop"] - r["entry"]) / r["entry"],
               tgt_frac=abs(r["target"] - r["entry"]) / r["entry"], trail_frac=None) for r in R.trades]
    daily = FE.daily_from_hourly(R.equity, a_ts, b_ts)
    return dict(trades=tr, daily=daily, skips=R.skips, censored=len(R.open_at_end))

# ---------------- signal-level short-leg simulator (controls, PREREG-SHORT-ALLOWED sec 9) ----------------
class ShortSim:
    """per coin: Coinbase 1h bars (ts, o, h, l) and cumulative perp funding per unit qty on the same bars (settlement T counted at the
    bar whose open <= T, mark = that bar's open, as in sf_carry.due). One short = 1 unit notional at the open of bar i0."""
    def __init__(s, coin, ts, o, h, l, F):
        s.coin = coin; s.ts = np.asarray(ts, np.int64); s.o, s.h, s.l = (np.asarray(x, float) for x in (o, h, l))
        per = np.zeros(len(s.ts))
        if F is not None and F.T.get(coin) is not None and len(F.T[coin]):
            T, r = F.T[coin], F.r[coin]; k = np.searchsorted(s.ts, T, side="right") - 1; ok = k >= 0
            np.add.at(per, k[ok], r[ok] * s.o[k[ok]])
        s.cumF = np.concatenate([[0.0], np.cumsum(per)])               # cumF[i] = funding of bars < i
    def idx(s, t): return int(np.searchsorted(s.ts, t, side="left"))
    def run(s, i0, hold_h, stop_frac, tgt_frac, rt):
        n = len(s.ts)
        if i0 >= n - 1: return None
        E_ = s.o[i0]; k_end = min(n - 1, i0 + max(1, int(round(hold_h))))
        st = E_ * (1 + stop_frac) if stop_frac else np.inf; tg = E_ * (1 - tgt_frac) if tgt_frac else -np.inf
        o, h, l = s.o[i0:k_end], s.h[i0:k_end], s.l[i0:k_end]
        gap_s = np.flatnonzero((o >= st) & (np.arange(len(o)) > 0)); hit_s = np.flatnonzero(h >= st)
        gap_t = np.flatnonzero((o <= tg) & (np.arange(len(o)) > 0)); hit_t = np.flatnonzero(l <= tg)
        ks = min(gap_s[0] if len(gap_s) else 10**9, hit_s[0] if len(hit_s) else 10**9)
        kt = min(gap_t[0] if len(gap_t) else 10**9, hit_t[0] if len(hit_t) else 10**9)
        if ks <= kt and ks < 10**9: k = ks; X = o[k] if (len(gap_s) and gap_s[0] == k) else st      # stop first on a shared bar
        elif kt < 10**9: k = kt; X = o[k] if (len(gap_t) and gap_t[0] == k) else tg
        else: k = k_end - i0; X = s.o[k_end]
        ke = i0 + k
        fund = (s.cumF[ke + 1] - s.cumF[i0 + 1]) / E_ if ke > i0 else 0.0      # settlements in bars after the entry bar through the exit bar
        return (E_ - X) / E_ - rt / 2 * (1 + X / E_) + fund

def short_ctrl(trades, sims, a, b, rt, short_ok, B, seed):
    """signal-level short-leg controls. trades: PRIMARY-run trades of the variant (both sides). Statistic = mean simulated net return of a
    unit short. Observed: at the actual short entries. random: each short re-drawn at a uniform eligible hour of its coin in [a, b);
    shift: every coin's short entry times moved by one uniform circular offset within the block (offsets within 30 days of zero excluded); direction: the variant's own entries
    (long and short) randomly relabelled with the same number of shorts. -> dict(obs, ctrl{kind: array}, n_short)."""
    sh = [t for t in trades if t["side"] < 0 and t["coin"] in sims]; allx = [t for t in trades if t["coin"] in sims]
    def one(c, t, tr):
        S_ = sims[c]; i = S_.idx(t); return S_.run(i, tr["hold_h"], tr["stop_frac"], tr["tgt_frac"], rt[c])
    obs_v = [one(t["coin"], t["entry_ts"], t) for t in sh]; obs_v = [x for x in obs_v if x is not None]
    obs = float(np.mean(obs_v)) if obs_v else None; out = {}
    rng = np.random.default_rng(seed)
    elig = {}
    for c in {t["coin"] for t in sh}:
        S_ = sims[c]; tt = S_.ts[(S_.ts >= a) & (S_.ts < b)]
        elig[c] = tt[[bool(short_ok(c, int(x))) for x in tt]] if short_ok else tt
    v = np.zeros(B)
    for k in range(B):
        xs = [one(t["coin"], int(rng.choice(elig[t["coin"]])), t) for t in sh if len(elig[t["coin"]])]
        xs = [x for x in xs if x is not None]; v[k] = float(np.mean(xs)) if xs else 0.0
    out["random"] = v
    rng = np.random.default_rng(seed + 1); v = np.zeros(B); Lb = b - a
    for k in range(B):
        nh = Lb // H; ms = 30 * 24 if nh > 2 * 30 * 24 + 1 else 0                 # offsets within +-30 days of zero are excluded
        off = {c: int(rng.integers(ms, nh - ms)) * H for c in elig}
        xs = [one(t["coin"], a + (t["entry_ts"] - a + off[t["coin"]]) % Lb, t) for t in sh]
        xs = [x for x in xs if x is not None]; v[k] = float(np.mean(xs)) if xs else 0.0
    out["shift"] = v
    rng = np.random.default_rng(seed + 2); allv = np.array([np.nan if (x := one(t["coin"], t["entry_ts"], t)) is None else x for t in allx]); v = np.zeros(B)
    for k in range(B):
        pick = rng.choice(len(allx), size=len(sh), replace=False) if len(allx) >= len(sh) and len(sh) else []
        xs = allv[pick] if len(pick) else np.array([]); xs = xs[~np.isnan(xs)]; v[k] = float(xs.mean()) if len(xs) else 0.0
    out["direction"] = v
    return dict(obs=obs, ctrl=out, n_short=len(sh))

def sims_for(coins, F):
    out = {}
    for c in coins:
        d = L.load("1h", c)
        if d is not None: out[c] = ShortSim(c, d.ts.values, d.o.values, d.h.values, d.l.values, F)
    return out

def evaluate(v, runs, sc):
    """runs: {run name: run_variant output}; sc: short_ctrl output (PRIMARY). House metrics on PRIMARY, short leg separately, row means."""
    import sf_stats as SS, stats as ST
    pr = runs["PRIMARY"]; tr = [t for t in pr["trades"] if t["scored"]]
    eq = np.array([e for _, e in pr["daily"]]) if pr["daily"] else np.array([])
    s = SS.summary([t["ret"] for t in tr], [t["entry_ts"] for t in tr], eq)
    shs = [t for t in tr if t["side"] < 0]; xs = np.array([t["ret"] for t in shs])
    ct = ST.cluster_t(xs, np.array([t["entry_ts"] for t in shs]), SS.L_DAYS) if len(xs) else dict(t=None)
    s.update(n_short=len(xs), mean_short=(float(xs.mean()) if len(xs) else None), t_short=ct["t"],
             win_short=(float((xs > 0).mean()) if len(xs) else None), carry_short_sum=float(sum(t["carry"] for t in shs)),
             censored=pr["censored"], skips=pr["skips"])
    for rn, r in runs.items():
        if rn == "PRIMARY" or r is None: continue
        x = [t["ret"] for t in r["trades"] if t["scored"]]; s[f"mean_{rn}"] = float(np.mean(x)) if x else None
        x = [t["ret"] for t in r["trades"] if t["scored"] and t["side"] < 0]; s[f"mean_short_{rn}"] = float(np.mean(x)) if x else None
    s["ctrl_obs_short"] = sc["obs"] if sc else None
    s["ctrl_p"] = {k: ST.perm_p(sc["obs"], c) for k, c in sc["ctrl"].items()} if sc else {}
    return s

def unit_coins(v):
    return FP.UNITS[v.split("|")[1]] if v.startswith("SA-FM-FULL") else list(P.LB_UNIVERSE)

def baselines(v, a, b, ctx, cache):
    """buy-and-hold (equal weight, Kraken PF RT) of the variant's universe, and the same variant long-only (PRIMARY row, identical engine)."""
    import sf_stats as SS
    ser = {c: _h1_open(c) for c in unit_coins(v)}; ser = {c: x for c, x in ser.items() if len(x[0])}
    bh = SS.buy_hold(ser, a, b, {c: L.rt_frac(c, "pf") for c in ser})
    lo = run_variant(v, a, b, "PRIMARY", ctx, cache, long_only=True)
    if lo is None: lon = dict(n=0, note="short-only variant: no long side")
    else:
        tr = [t for t in lo["trades"] if t["scored"]]; e = np.array([x for _, x in lo["daily"]])
        sm = SS.summary([t["ret"] for t in tr], [t["entry_ts"] for t in tr], e); sm.pop("daily", None); lon = sm
    return dict(buy_hold=bh, long_only=lon)
