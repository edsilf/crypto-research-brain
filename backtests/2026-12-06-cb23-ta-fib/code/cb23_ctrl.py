"""CB-23 rule-file controls (T7 placebo and the other controls of each rule file). A Ctx holds the primary, the bars, the window and the real pooled net mean per trade.
Every control returns a dict (name, value or p, draws, note); p = (1 + #{control pooled net mean >= real}) / (1 + draws); a control with zero trades enters with mean 0.
Controls that need data the run does not have return {'status': 'not measured', 'reason': ...}. No control changes a verdict except the one named T7 in its rule file."""
import sys, math
sys.dont_write_bytecode = True
import numpy as np
import cb23_ind as I, cb23_sets as X, cb23_study as S, cb23_tl as TLm, hx_event as E, hx_core as H

NAN = np.nan

class Ctx:
    def __init__(self, set_, cfg, dd, d1h, cs_map, t0, t1, rc=None):
        self.set_, self.cfg, self.dd, self.d1h, self.cs, self.t0, self.t1 = set_, cfg, dd, d1h, cs_map, t0, t1
        self.rc = rc if rc is not None else S.run_book(set_, cfg, dd, d1h, t0, t1)
        trs = [S.trades_in(rows, b, cs_map[c], t0, t1) for c, (rows, b) in self.rc.items()]
        self.real_n = int(sum(len(t["net"]) for t in trs)); x = np.concatenate([t["net"] for t in trs]) if trs else np.zeros(0)
        self.real_mean = float(x.mean()) if len(x) else 0.0
        self.coin_n = {c: len(t["net"]) for c, t in zip(self.rc, trs)}

def pmean(ctx, rowsets):
    """pooled mean net per trade of {coin: (rows, bars)}"""
    xs = [S.trades_in(r, b, ctx.cs[c], ctx.t0, ctx.t1)["net"] for c, (r, b) in rowsets.items()]
    x = np.concatenate(xs) if xs else np.zeros(0); return (float(x.mean()) if len(x) else 0.0), len(x)

def p_ge(real, ctrl): return float((1 + (np.asarray(ctrl) >= real).sum()) / (1 + len(ctrl)))

def result(name, ctx, ctrl, **kw):
    ctrl = np.asarray(ctrl, float)
    return dict(name=name, p=p_ge(ctx.real_mean, ctrl), real_mean=ctx.real_mean, ctrl_mean=float(ctrl.mean()), ctrl_sd=float(ctrl.std(ddof=1)) if len(ctrl) > 1 else None, draws=len(ctrl), **kw)

def nm(name, reason): return dict(name=name, status="not measured", reason=reason)

def rand_positions(rng, n, m, lo, hi, exclude=None, gap=0):
    """m random bars in [lo, hi) not in `exclude` (bool mask); spacing >= gap + 1 when gap > 0 is not enforced for entries (one position at a time anyway)"""
    pool = np.arange(lo, hi)
    if exclude is not None: pool = pool[~exclude[pool]]
    m = min(m, len(pool)); return np.sort(rng.choice(pool, size=m, replace=False))

def sig_mask(n, pos):
    s = np.zeros(n, bool); s[pos] = True; return s

# ================================================================== TL
def _fake_pivots(rng, real_fn):
    def f(x, k, high):
        real = real_fn(x, k, high); cnt = int(real.sum()); n = len(x); out = np.zeros(n, np.bool_)
        if cnt == 0: return out
        span = n - 2 * k - (cnt - 1) * k
        if span < cnt: return real
        pos = np.sort(rng.choice(span, size=cnt, replace=False)) + np.arange(cnt) * k + k      # spacing >= k + 1, inside [k, n - k)
        out[pos] = True; return out
    return f

def tl_random_line(ctx, rng, B):
    """T7: pivot times replaced by random bars per coin (same number of pivots, at least k + 1 apart; prices taken at those bars), same break, stop and exit rules"""
    orig = I.pivots; out = []
    try:
        for _ in range(B):
            I.pivots = _fake_pivots(rng, orig); S.clear_caches()
            rs = {c: (np.asarray(X.tl_trades(ctx.dd[c], ctx.cfg), float).reshape(-1, 7), ctx.dd[c]) for c in ctx.dd}
            out.append(pmean(ctx, rs)[0])
    finally: I.pivots = orig; S.clear_caches()
    return result("random-line placebo (T7)", ctx, out)

from numba import njit
@njit
def break_signal_off(y, yc, atr, pa, J1, J2, LT, m, confirm, tolz, logs, offs):
    """copy of cb23_tl.break_signal with the line shifted by offs[j2] (y units) at every bar"""
    n = len(yc); sig = np.zeros(n, np.bool_); cj1 = -2; cj2 = -2; dead = True; cnt = 0
    for t in range(n):
        j1 = J1[t]; j2 = J2[t]
        if j1 < 0 or np.isnan(atr[t]):
            cj1 = j1; cj2 = j2; dead = True; cnt = 0; continue
        sl = (y[j2] - y[j1]) / (j2 - j1); ay = 1.0 / pa[j2] if logs else 1.0; sh = offs[j2]
        if j1 != cj1 or j2 != cj2:
            cj1 = j1; cj2 = j2; dead = False; cnt = 0
            lt = LT[t] if LT[t] >= 0 else j2
            for q in range(lt + 1, t):
                if np.isnan(atr[q]): continue
                if yc[q] > y[j1] + sh + sl * (q - j1) + tolz * atr[q] * ay: dead = True; break
        if dead: continue
        L = y[j1] + sh + sl * (t - j1); a = atr[t] * ay
        if yc[t] <= L + tolz * a:
            if cnt > 0: dead = True
            continue
        if yc[t] > L + max(m, tolz) * a:
            cnt += 1
            if cnt >= confirm: sig[t] = True; dead = True
        else: dead = True
    return sig

def tl_offset_trades(d, cfg, rng):
    """primary-type TL break (2-point line) with every line shifted by sign * U(0.5, 2) x ATR14 at its later anchor"""
    k, src, sc = cfg["k"], cfg["src"], cfg["scale"]; lowpx = d["l"] if src == "hl" else d["c"]; pivlo = I.pivots(lowpx, k, False)
    y, yc, px, atr, J1, J2, LT = X._tl_lines(d, k, src, cfg["touches"], cfg["tol"], sc, True); n = len(y)
    ay = (1.0 / px) if sc == "log" else np.ones(n); offs = rng.choice([-1.0, 1.0], n) * rng.uniform(0.5, 2.0, n) * np.nan_to_num(atr) * ay
    tolz = 0.0 if cfg["touches"] == 2 else float(cfg["tol"])
    sig = break_signal_off(y, yc, atr, px, J1, J2, LT, float(cfg["m"]), int(cfg["confirm"]), tolz, sc == "log", offs)
    Sp = TLm.last_pivot_price(lowpx, pivlo, k) - 0.25 * atr; xl = TLm.low_line_exit(X._y(lowpx, sc), X._y(d["c"], sc), pivlo, k)
    return X._sim(d, sig, S=Sp, tcap=60, xsig=xl)

def tl_parallel_offset(ctx, rng, B):
    out = []
    for _ in range(B):
        S.clear_caches(); rs = {c: (tl_offset_trades(ctx.dd[c], ctx.cfg, rng), ctx.dd[c]) for c in ctx.dd}; out.append(pmean(ctx, rs)[0])
    S.clear_caches(); return result("parallel-offset placebo", ctx, out)

def tim_bh(ctx, rng, B):
    """time-in-market-matched buy-and-hold: random stretches of the real holding lengths, one entry and one exit cost, open of the first bar to the close of the last"""
    out = []; lens = {}
    for c, (rows, b) in ctx.rc.items():
        r = np.asarray(rows, float).reshape(-1, 7); r = r[r[:, 2] >= 0]; lens[c] = (r[:, 2] - r[:, 1] + 1).astype(int)
    for _ in range(B):
        xs = []
        for c, L in lens.items():
            d = ctx.dd[c]; n = len(d["c"]); m = np.where(S.window_mask(d, ctx.t0, ctx.t1))[0]
            for l in L:
                if len(m) <= l + 1: continue
                a = int(rng.integers(m[0], m[-1] - l + 1)); xs.append((1 - ctx.cs[c]) ** 2 * d["c"][a + l - 1] / d["o"][a] - 1.0)
        out.append(float(np.mean(xs)) if xs else 0.0)
    return result("time-in-market-matched buy-and-hold", ctx, out)

def tl_random_entry(ctx, rng, B):
    out = []
    for _ in range(B):
        rs = {}
        for c, (rows, b) in ctx.rc.items():
            d = ctx.dd[c]; sig, Sp, T, xl, atr = X.tl_signals(d, ctx.cfg); n = len(d["c"]); i0 = int(np.searchsorted(d["ts"], ctx.t0)); i1 = int(np.searchsorted(d["ts"], ctx.t1))
            near = np.zeros(n, bool)
            for i in np.where(sig)[0]: near[max(0, i - 5):i + 6] = True
            pos = rand_positions(rng, n, int(sig[i0:i1].sum()), max(i0, 0), i1 - 1, near)
            with S.start_at(ctx.t0): r = X._sim(d, sig_mask(n, pos), S=Sp, tcap=60, xsig=xl)
            rs[c] = (r, d)
        out.append(pmean(ctx, rs)[0])
    return result("random entry (not within 5 bars of a real signal)", ctx, out)

def tl_swing_table(ctx, ks=(3, 4, 5, 6, 7)):
    rows = []
    for k in ks:
        rc = S.run_book("TL", dict(ctx.cfg, k=k), ctx.dd, ctx.d1h, ctx.t0, ctx.t1); bm = S.book_metrics(rc, ctx.dd, ctx.cs, ctx.t0, ctx.t1)
        rows.append(dict(k=k, n=bm["POOLED"]["n"], mean_net=bm["POOLED"]["mean_net"], t_trade=bm["POOLED"]["t_trade"], win_rate=bm["POOLED"]["win_rate"]))
    return dict(name="swing-window table k = 3..7", table=rows)

# ================================================================== CH
def ch_block_shuffle(ctx, rng, B):
    out = []
    for _ in range(B):
        rs = {c: (np.asarray(X.ch_trades(E.block_resample_ohlcv(ctx.dd[c], rng, 20), ctx.cfg), float).reshape(-1, 7), ctx.dd[c]) for c in ctx.dd}; out.append(pmean(ctx, rs)[0])
    return result("block-shuffled placebo, 20-day blocks (T7)", ctx, out)

def ch_rotated_band(ctx, rng, B):
    """real band exit; entries on random bars at the same fraction of bars as the real signals"""
    out = []
    for _ in range(B):
        rs = {}
        for c in ctx.dd:
            d = ctx.dd[c]; yc, mid, sd = X.ch_bands(d, ctx.cfg["N"], ctx.cfg["scale"]); n = len(yc); i0 = int(np.searchsorted(d["ts"], ctx.t0)); i1 = int(np.searchsorted(d["ts"], ctx.t1))
            upp = np.r_[NAN, (mid + ctx.cfg["k"] * sd)[:-1]]
            with np.errstate(invalid="ignore"): real_sig = np.nan_to_num(yc > upp, nan=0).astype(bool)
            frac = real_sig[i0:i1].mean(); sg = (rng.random(n) < frac)
            with np.errstate(invalid="ignore"): x = np.nan_to_num(yc < mid, nan=0).astype(bool)
            with S.start_at(ctx.t0): rs[c] = (X._sim(d, sg, xsig=x), d)
        out.append(pmean(ctx, rs)[0])
    return result("rotated-band placebo (random entries, real exit)", ctx, out)

def donchian_rows(d, n_, t0):
    c = d["c"]; nn = len(c); hi = np.full(nn, NAN); lo = np.full(nn, NAN)
    w = np.lib.stride_tricks.sliding_window_view(c, n_)
    hi[n_:] = w[:-1].max(axis=1)[: nn - n_]; lo[n_:] = w[:-1].min(axis=1)[: nn - n_]
    with np.errstate(invalid="ignore"): sig = np.nan_to_num(c > hi, nan=0).astype(bool); x = np.nan_to_num(c < lo, nan=0).astype(bool)
    with S.start_at(t0): return X._sim(d, sig, xsig=x)

def ch_donchian_matched(ctx):
    best = None
    for n_ in range(5, 201):
        rs = {c: (donchian_rows(ctx.dd[c], n_, ctx.t0), ctx.dd[c]) for c in ctx.dd}; m, k = pmean(ctx, rs)
        if best is None or abs(k - ctx.real_n) < abs(best[1] - ctx.real_n): best = (n_, k, m, rs)
    n_, k, m, rs = best; bm = S.book_metrics(rs, ctx.dd, ctx.cs, ctx.t0, ctx.t1)
    return dict(name="close-Donchian matched control", n_lookback=n_, n_trades=k, mean_net=m, t_trade=bm["POOLED"]["t_trade"], total_return=bm["POOLED"]["total_return"], sharpe=bm["POOLED"]["sharpe"], primary_n=ctx.real_n, primary_mean=ctx.real_mean)

# ================================================================== WT
def _runs(st):
    idx = np.r_[0, np.where(np.diff(st.astype(int)) != 0)[0] + 1]; ends = np.r_[idx[1:], len(st)]; return [(bool(st[a]), b - a) for a, b in zip(idx, ends)]

def run_shuffle(st, rng):
    runs = _runs(st); on = [r for r in runs if r[0]]; off = [r for r in runs if not r[0]]
    order = rng.permutation(len(runs)); seq = []
    # keep the alternation: shuffle the lengths within the on-runs and within the off-runs, same first state
    on_l = [l for _, l in on]; off_l = [l for _, l in off]; rng.shuffle(on_l); rng.shuffle(off_l); cur = runs[0][0]; i = j = 0
    for _ in range(len(runs)):
        if cur: seq.append((True, on_l[i])); i += 1
        else: seq.append((False, off_l[j])); j += 1
        cur = not cur
    return np.concatenate([np.full(l, s) for s, l in seq]).astype(bool)

def wt_run_shuffle(ctx, rng, B):
    """T7: the weekly on/off sequence block-permuted by shuffling its runs (daily expansion of the weekly state; runs are whole weeks), same base rule and cost"""
    cfg = ctx.cfg; out = []; sts = {c: X.wt_state_daily(ctx.dd[c], cfg["state"], cfg["lag"], cfg["anchor"]) for c in ctx.dd}
    for _ in range(B):
        S.clear_caches(); rs = {}
        for c in ctx.dd:
            st = run_shuffle(sts[c], rng); gx = (~st) if cfg["exitb"] else None; d = ctx.dd[c]
            r = X.tl_trades(d, X.TL_DEFAULT, gate=st, gate_exit=gx) if cfg["base"] == "TL" else X.ch_trades(d, X.CH_DEFAULT, gate=st, gate_exit=gx); rs[c] = (r, d)
        out.append(pmean(ctx, rs)[0])
    return result("placebo filter, weekly runs shuffled (T7)", ctx, out)

def wt_filter_only(ctx):
    """hold while the weekly state is long (daily closes: state known at close t, position over bar t+1), cash otherwise; same cost"""
    series = []; ds = []
    for c in ctx.dd:
        d = ctx.dd[c]; st = X.wt_state_daily(d, ctx.cfg["state"], ctx.cfg["lag"], ctx.cfg["anchor"]); hold = np.r_[0.0, st[:-1].astype(float)]
        R = H.bar_returns(d["o"], d["c"]); series.append(H.bar_net(hold, R, ctx.cs[c])); ds.append(d)
    days, x = S.pool(series, ds, ctx.t0, ctx.t1); return dict(name="filter-only benchmark", **S.metrics_series(x))

def wt_base_without_filter(ctx):
    cfg = X.TL_DEFAULT if ctx.cfg["base"] == "TL" else X.CH_DEFAULT; sset = ctx.cfg["base"]
    rc = S.run_book(sset, cfg, ctx.dd, ctx.d1h, ctx.t0, ctx.t1); bm = S.book_metrics(rc, ctx.dd, ctx.cs, ctx.t0, ctx.t1)["POOLED"]
    return dict(name="base rule without the filter", n=bm["n"], mean_net=bm["mean_net"], t_trade=bm["t_trade"], total_return=bm["total_return"], sharpe=bm["sharpe"], filtered_n=ctx.real_n, filtered_mean=ctx.real_mean)

def wt_neutral_entry(ctx, rng, B):
    """random entries on filter-on days, the filtered rule's trade count per coin, the base rule's stop and exits"""
    out = []
    for _ in range(B):
        rs = {}
        for c, (rows, b) in ctx.rc.items():
            d = ctx.dd[c]; st = X.wt_state_daily(d, ctx.cfg["state"], ctx.cfg["lag"], ctx.cfg["anchor"]); n = len(d["c"]); i0 = int(np.searchsorted(d["ts"], ctx.t0)); i1 = int(np.searchsorted(d["ts"], ctx.t1))
            cnt = ctx.coin_n[c]; ex = ~st
            pos = rand_positions(rng, n, cnt, i0, i1 - 1, ex)
            if ctx.cfg["base"] == "TL":
                sig, Sp, T, xl, atr = X.tl_signals(d, X.TL_DEFAULT)
                with S.start_at(ctx.t0): r = X._sim(d, sig_mask(n, pos), S=Sp, tcap=60, xsig=xl | ((~st) if ctx.cfg["exitb"] else False))
            else:
                yc, mid, sd = X.ch_bands(d, 20, "log")
                with np.errstate(invalid="ignore"): x = np.nan_to_num(yc < mid, nan=0).astype(bool)
                with S.start_at(ctx.t0): r = X._sim(d, sig_mask(n, pos), xsig=x | ((~st) if ctx.cfg["exitb"] else False))
            rs[c] = (r, d)
        out.append(pmean(ctx, rs)[0])
    return result("neutral entry", ctx, out)

def wt_collapse(ctx): return dict(name="trade-collapse check", filtered_trades=ctx.real_n, t1_met=bool(ctx.real_n >= 100))

# ================================================================== DOW
def dow_shifted_eth(ctx, rng, B):
    """T7: ETH replaced by itself shifted by a random 100-300 days (days outside the overlap dropped); BTC sleeve traded; compared with the real BTC sleeve"""
    d = ctx.dd; al = X.align(d); b = al["BTC"]; e = al["ETH"]; n = len(b["c"]); keys = ("ts", "o", "h", "l", "c", "v", "ph")
    real_rows, real_b = ctx.rc["BTC"]; real_mean = float(np.mean(S.trades_in(real_rows, real_b, ctx.cs["BTC"], ctx.t0, ctx.t1)["net"])) if len(real_rows) else 0.0; out = []
    for _ in range(B):
        sh = int(rng.integers(100, 301)); S.clear_caches()
        bb = {k: (v[sh:] if isinstance(v, np.ndarray) and len(v) == n else v) for k, v in b.items()}
        ee = {k: (v[:n - sh] if isinstance(v, np.ndarray) and len(v) == n else v) for k, v in e.items()}; ee["ts"] = bb["ts"].copy()
        with S.start_at(ctx.t0): tr = X.dow_trades_both({"BTC": bb, "ETH": ee}, ctx.cfg)
        x = S.trades_in(tr["BTC"][0], bb, ctx.cs["BTC"], ctx.t0, ctx.t1)["net"]; out.append(float(x.mean()) if len(x) else 0.0)
    S.clear_caches(); out = np.array(out)
    return dict(name="shifted-ETH placebo (T7)", p=p_ge(real_mean, out), real_mean=real_mean, ctrl_mean=float(out.mean()), draws=B, note="p on the BTC sleeve net mean per trade vs the real BTC sleeve")

def dow_single_coin(ctx):
    res = {}; al = X.align(ctx.dd)
    for c in ("BTC", "ETH"):
        S.clear_caches()
        with S.start_at(ctx.t0): tr = X.dow_trades_both({"BTC": al[c], "ETH": al[c]}, ctx.cfg)
        t = S.trades_in(tr["BTC"][0], al[c], ctx.cs[c], ctx.t0, ctx.t1); res[c] = S.trade_metrics(t)
    S.clear_caches(); return dict(name="BTC-only and ETH-only versions (no confirmation)", **{c: dict(n=v["n"], mean_net=v["mean_net"], t_trade=v["t_trade"], win_rate=v["win_rate"]) for c, v in res.items()})

def dow_bh_ma200(ctx):
    out = {}
    for c, d in ctx.dd.items():
        bh = S.bh_daily(d, ctx.t0, ctx.t1, ctx.cs[c]); dd_, x = S.pool([bh], [d], ctx.t0, ctx.t1); sm = I.sma(d["c"], 200)
        with np.errstate(invalid="ignore"): sig = np.nan_to_num(d["c"] > sm, nan=0).astype(bool); xs = np.nan_to_num(d["c"] < sm, nan=0).astype(bool)
        with S.start_at(ctx.t0): r = X._sim(d, sig, xsig=xs)
        t = S.trades_in(r, d, ctx.cs[c], ctx.t0, ctx.t1); sr = E.rows_net(r, d["c"], ctx.cs[c]); d2, x2 = S.pool([sr], [d], ctx.t0, ctx.t1)
        out[c] = dict(buy_hold=S.metrics_series(x), ma200=dict(S.metrics_series(x2), n=len(t["net"]), mean_net=float(t["net"].mean()) if len(t["net"]) else None))
    return dict(name="buy-and-hold and 200-day MA rule", **out)

def dow_signals_per_year(ctx):
    yrs = (ctx.t1 - ctx.t0) / (365.25 * 86400); return dict(name="signals per year", complete_trades=ctx.real_n, years=yrs, per_year=ctx.real_n / yrs, insufficient_sample=bool(ctx.real_n < 100))

# ================================================================== VR
def vr_shuffled_volume(ctx, rng, B):
    """T7: volume permuted within consecutive non-overlapping 60-day blocks per coin, rule re-run"""
    out = []
    for _ in range(B):
        rs = {}
        for c in ctx.dd:
            d = dict(ctx.dd[c]); v = d["v"].copy(); n = len(v)
            for a in range(0, n, 60): v[a:a + 60] = rng.permutation(v[a:a + 60])
            d["v"] = v; rs[c] = (X.vr_trades(d, ctx.cfg), ctx.dd[c])
        out.append(pmean(ctx, rs)[0])
    return result("shuffled-volume placebo, 60-day blocks (T7)", ctx, out)

def vr_volumeless(ctx, rng, B):
    cfg = dict(ctx.cfg, m=0.0); rc = S.run_book("VR", cfg, ctx.dd, ctx.d1h, ctx.t0, ctx.t1); bm = S.book_metrics(rc, ctx.dd, ctx.cs, ctx.t0, ctx.t1)["POOLED"]
    pool_rows = {c: (np.asarray(r, float).reshape(-1, 7), b) for c, (r, b) in rc.items()}; out = []
    for _ in range(B):
        rs = {}
        for c, (r, b) in pool_rows.items():
            r2 = r[r[:, 2] >= 0]; keep = min(ctx.coin_n.get(c, 0), len(r2)); idx = np.sort(rng.choice(len(r2), size=keep, replace=False)) if keep else np.zeros(0, int); rs[c] = (r2[idx], b)
        out.append(pmean(ctx, rs)[0])
    mc = result("matched-count (volume-less trades thinned to the real count, at trade level)", ctx, out)
    return dict(name="volume-less version", n=bm["n"], mean_net=bm["mean_net"], t_trade=bm["t_trade"], matched_count=mc)

def vr_random_entry(ctx, rng, B):
    hold = int(ctx.cfg["exit"][1:]) if ctx.cfg["exit"] != "rsi" else 20; out = []
    for _ in range(B):
        rs = {}
        for c in ctx.dd:
            d = ctx.dd[c]; n = len(d["c"]); i0 = int(np.searchsorted(d["ts"], ctx.t0)); i1 = int(np.searchsorted(d["ts"], ctx.t1)); pos = rand_positions(rng, n, ctx.coin_n[c], i0, i1 - 1)
            with S.start_at(ctx.t0):
                r = X._sim(d, sig_mask(n, pos), S=d["l"].copy(), tcap=hold) if ctx.cfg["stop"] == "siglow" else X._sim(d, sig_mask(n, pos), tcap=hold, SD=2.0 * I.atr_wilder(d["h"], d["l"], d["c"], 14))
            rs[c] = (r, d)
        out.append(pmean(ctx, rs)[0])
    return result("random-entry baseline", ctx, out)

def vr_forward_base_rates(ctx, rng, B=1000, hs=(5, 10, 20)):
    res = {}
    for h in hs:
        sig_r = []; all_r = []
        for c, (rows, b) in ctx.rc.items():
            d = ctx.dd[c]; o = d["o"]; n = len(o); i0 = int(np.searchsorted(d["ts"], ctx.t0)); i1 = int(np.searchsorted(d["ts"], ctx.t1))
            fr = np.full(n, NAN); fr[:n - h - 1] = o[h + 1:] / o[1:n - h] - 1.0      # signal at close t: next open to open h bars later
            all_r.append(fr[i0:i1]); r = np.asarray(rows, float).reshape(-1, 7); s = r[:, 0].astype(int); s = s[(s >= i0) & (s < i1)]; sig_r.append(fr[s])
        a = np.concatenate(all_r); a = a[~np.isnan(a)]; s = np.concatenate(sig_r); s = s[~np.isnan(s)]
        if len(s) < 2: res[str(h)] = dict(n=len(s)); continue
        diff = float(s.mean() - a.mean()); bs = [rng.choice(s, len(s)).mean() - a.mean() for _ in range(B)]
        res[str(h)] = dict(n=len(s), signal_mean=float(s.mean()), all_days_mean=float(a.mean()), diff=diff, ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])
    return dict(name="unconditional forward-return base rates", horizons=res)

def vr_alt_triggers(ctx):
    out = {}; hold = int(ctx.cfg["exit"][1:]) if ctx.cfg["exit"] != "rsi" else 20
    for nm_ in ("RSI-30 placebo trigger", "VR-CONT"):
        rs = {}
        for c in ctx.dd:
            d = ctx.dd[c]; o, h, l, cc, v = d["o"], d["h"], d["l"], d["c"], d["v"]; atr = I.atr_wilder(h, l, cc, 14); vavg = np.r_[np.full(20, NAN), I.sma(v, 20)[19:-1]]
            with np.errstate(invalid="ignore"):
                if nm_.startswith("RSI"):
                    rsi = I.rsi_wilder(cc, 14); sig = np.r_[False, (rsi[1:] > 30) & (rsi[:-1] <= 30)]
                else: sig = (cc > o) & ((h - l) >= 1.5 * atr) & (v >= 2 * vavg)
            sig = np.nan_to_num(sig, nan=0).astype(bool)
            with S.start_at(ctx.t0):
                r = X._sim(d, sig, S=l.copy(), tcap=hold) if ctx.cfg["stop"] == "siglow" else X._sim(d, sig, tcap=hold, SD=2.0 * atr)
            rs[c] = (r, d)
        bm = S.book_metrics(rs, ctx.dd, ctx.cs, ctx.t0, ctx.t1)["POOLED"]; out[nm_] = dict(n=bm["n"], mean_net=bm["mean_net"], t_trade=bm["t_trade"], win_rate=bm["win_rate"])
    return dict(name="placebo trigger and VR-CONT", **out)

def vr_utc_vs_ny(ctx):
    if ctx.d1h is None: return nm("UTC versus NY close", "1h bars not supplied")
    rc = S.run_book("VR", dict(ctx.cfg, day="ny"), ctx.dd, ctx.d1h, ctx.t0, ctx.t1); bm = S.book_metrics(rc, ctx.dd, ctx.cs, ctx.t0, ctx.t1)["POOLED"]
    return dict(name="UTC close versus New York close", utc=dict(n=ctx.real_n, mean_net=ctx.real_mean), ny=dict(n=bm["n"], mean_net=bm["mean_net"], t_trade=bm["t_trade"]))

# ================================================================== FIB (walkers with geometry; equal to cb23_sets at the default fraction)
def fib_a_walk(d, f=0.382, t0=None):
    """copy of cb23_sets.fib_a_trades (daily branch) with the entry level fraction f; returns rows and per-trade (stop fraction, target fraction) relative to the fill price"""
    o, h, l, c = d["o"], d["h"], d["l"], d["c"]; n = len(c); i0 = X._i0(d); atr = I.atr_wilder(h, l, c, 14); s50 = I.sma(c, 50); used = set(); rows = []; geo = []; t = max(i0 - 1, 109)
    while t < n - 1:
        a = t - 109; iL = a + int(np.argmin(l[a:t + 1])); iH = a + int(np.argmax(h[a:t + 1])); L = l[iL]; Hh = h[iH]; leg = Hh - L
        ok = iL < iH and not np.isnan(s50[t]) and c[t] > s50[t] and not np.isnan(atr[t]) and leg >= 6 * atr[t] and (iL, iH) not in used
        Ep = Hh - f * leg; Sp = Ep - (0.618 - 0.382) * leg - 0.3 * atr[t]
        if not ok or not (c[t] > Ep): t += 1; continue
        j = t + 1
        if o[j] <= Sp or l[j] > Ep: t += 1; continue
        ep = min(o[j], Ep); used.add((iL, iH)); xb, xp, rs, ib = X._exit_walk(o, h, l, j, Sp, Hh, j + 15)
        rows.append((t, j, xb, ep, xp, rs, ib)); geo.append(((ep - Sp) / ep, (Hh - ep) / ep))
        if xb < 0: break
        t = xb
    return np.array(rows, float).reshape(-1, 7), np.array(geo, float).reshape(-1, 2)

def fib_gp_walk(d, k=5, f=0.618):
    """copy of cb23_sets.fib_gp_trades with the zone-top fraction f (void level f + 0.168); returns rows and (stop fraction, target fraction) vs the fill price"""
    o, h, l, c = d["o"], d["h"], d["l"], d["c"]; n = len(c); i0 = X._i0(d)
    ph = I.pivots(h, k, True); pl = I.pivots(l, k, False); rows = []; geo = []; lastL = -1; setup = None; t = 0
    while t < n - 1:
        p = t - k
        if p >= 0 and pl[p]: lastL = p
        if p >= 0 and ph[p]:
            setup = None
            if lastL >= 0 and lastL < p:
                L = l[lastL]; Hh = h[p]; leg = Hh - L
                if L > 0 and leg / L >= 0.06:
                    Z1 = Hh - f * leg; V = Hh - (f + 0.168) * leg
                    if not (l[p + 1:t + 1].min() <= Z1 if t > p else False): setup = (Hh, Z1, V)
        if setup is not None:
            Hh, Z1, V = setup; j = t + 1
            if j >= i0:
                if o[j] <= V: setup = None
                elif l[j] <= Z1:
                    ep = min(o[j], Z1); setup = None; xb, xp, rs, ib = X._exit_walk(o, h, l, j, V, Hh, None)
                    rows.append((t, j, xb, ep, xp, rs, ib)); geo.append(((ep - V) / ep, (Hh - ep) / ep))
                    if xb < 0: break
                    for tt in range(t + 1, xb + 1):
                        pp = tt - k
                        if pp >= 0 and pl[pp]: lastL = pp
                    t = xb + 1; continue
                elif h[j] > Hh: setup = None
        t += 1
    return np.array(rows, float).reshape(-1, 7), np.array(geo, float).reshape(-1, 2)

def _fib_walk(ctx, d, f=None):
    cfg = ctx.cfg
    if cfg["var"] == "L0382": return fib_a_walk(d, 0.382 if f is None else f)
    return fib_gp_walk(d, cfg["k"], 0.618 if f is None else f)

def _fib_tc(ctx): return 15 if ctx.cfg["var"] == "L0382" else 0

def _geo_sim(d, entry_bars, geo, tc, t0):
    """market entry at the open of entry bar e = s + 1 (signal s = e - 1): stop = fill x (1 - sfrac), target = fill x (1 + tfrac), time cap tc (0 none)"""
    n = len(d["c"]); sig = np.zeros(n, bool); SDv = np.zeros(n); T = np.full(n, NAN)
    for e, (sf, tf) in zip(entry_bars, geo):
        s = int(e) - 1
        if s < 0 or s >= n - 1: continue
        sig[s] = True; SDv[s] = sf * d["o"][s + 1]; T[s] = d["o"][s + 1] * (1 + tf)
    with S.start_at(t0): return X._sim(d, sig, T=T, tcap=tc, SD=SDv)

def fib_random_within7(ctx, rng, B):
    """T7: for each real trade a random entry bar 1..7 days after its fill bar, same stop and target distances (fractions of the entry), same time exit"""
    geos = {}
    for c in ctx.dd: r, g = _fib_walk(ctx, ctx.dd[c]); geos[c] = (r, g)
    out = []
    for _ in range(B):
        rs = {}
        for c, (r, g) in geos.items():
            d = ctx.dd[c]; ok = r[:, 2] >= 0 if len(r) else np.zeros(0, bool); r2 = r[ok] if len(r) else r; g2 = g[ok] if len(r) else g
            eb = r2[:, 1].astype(int) + rng.integers(1, 8, len(r2)) if len(r2) else np.zeros(0, int)
            rs[c] = (_geo_sim(d, eb, g2, _fib_tc(ctx), ctx.t0), d)
        out.append(pmean(ctx, rs)[0])
    return result("random entry within 7 days (T7)", ctx, out)

def fib_random_uptrend(ctx, rng, B):
    geos = {c: _fib_walk(ctx, ctx.dd[c]) for c in ctx.dd}; out = []
    for _ in range(B):
        rs = {}
        for c, (r, g) in geos.items():
            d = ctx.dd[c]; n = len(d["c"]); s50 = I.sma(d["c"], 50); i0 = int(np.searchsorted(d["ts"], ctx.t0)); i1 = int(np.searchsorted(d["ts"], ctx.t1))
            with np.errstate(invalid="ignore"): up = np.nan_to_num(d["c"] > s50, nan=0).astype(bool)
            pos = rand_positions(rng, n, ctx.coin_n[c], max(i0, 1), i1 - 1, ~up); gg = g[rng.integers(0, len(g), len(pos))] if len(g) else np.zeros((len(pos), 2))
            rs[c] = (_geo_sim(d, pos + 1, gg, _fib_tc(ctx), ctx.t0), d)
        out.append(pmean(ctx, rs)[0])
    return result("random in uptrend (close > 50-day SMA)", ctx, out)

def fib_rw_hit_rate(ctx):
    sf = []; wins = []
    for c in ctx.dd:
        d = ctx.dd[c]; r, g = _fib_walk(ctx, d)
        if len(r) == 0: continue
        ok = r[:, 2] >= 0; ts = d["ts"][r[:, 1].astype(int)]; ok &= (ts >= ctx.t0) & (ts < ctx.t1)
        net = (1 - ctx.cs[c]) ** 2 * r[ok, 4] / r[ok, 3] - 1; wins += list(net > 0); sf += list(g[ok, 0] / (g[ok, 0] + g[ok, 1]))
    if not sf: return dict(name="random-walk hit-rate benchmark", n=0)
    return dict(name="random-walk hit-rate benchmark", n=len(sf), observed_win_rate=float(np.mean(wins)), mean_rw_hit_probability=float(np.mean(sf)))

def fib_random_level(ctx, rng, B):
    out = []
    for _ in range(B):
        f = float(rng.uniform(0.30, 0.70)); rs = {}
        for c in ctx.dd:
            S.clear_caches(); r, g = _fib_walk(ctx, ctx.dd[c], f); rs[c] = (r, ctx.dd[c])
        out.append(pmean(ctx, rs)[0])
    return result("random-level placebo U(0.30, 0.70)", ctx, out)
