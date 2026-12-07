"""CB-23 rule sets: config grids (frozen in the PREREG files) and trade generators. Every generator returns the rows of
cb23_ind.sim_market (or the same layout) for one coin. d = dict from cb23_data.load(). i0 = first bar with ts >= WIN0."""
import itertools, math
import numpy as np
from numba import njit
import cb23_ind as I
import cb23_tl as TLm
from cb23_data import WIN0

NAN = np.nan

def _i0(d): return int(np.searchsorted(d["ts"], WIN0))

def _y(x, scale): return np.log(x) if scale == "log" else x.copy()

def _sim(d, sig, S=None, T=None, rmult=0.0, tcap=0, xsig=None, rr=(0.0, 0.0), SD=None):
    n = len(d["c"])
    S = np.full(n, NAN) if S is None else S; T = np.full(n, NAN) if T is None else T
    xsig = np.zeros(n, np.bool_) if xsig is None else xsig; SD = np.zeros(n) if SD is None else SD
    return I.sim_market(d["o"], d["h"], d["l"], d["c"], sig.astype(np.bool_), S, T, float(rmult), int(tcap), xsig.astype(np.bool_),
                        _i0(d), float(rr[0]), float(rr[1]), SD)

# ============================================================== A1 TL
TL_DEFAULT = dict(arm="break", k=5, src="hl", touches=2, tol=None, m=0.0, confirm=1, exit="line", scale="log")
def tl_grid():
    g = []
    for k, src, touches in itertools.product((3, 5, 8), ("hl", "close"), (2, 3)):
        for tol in ((None,) if touches == 2 else (0.25, 0.5, 1.0)):
            for m, cf, ex, sc in itertools.product((0.0, 0.25, 0.5), (1, 2), ("line", "cap60", "2R", "3R", "anchor"), ("arith", "log")):
                g.append(dict(arm="break", k=k, src=src, touches=touches, tol=tol, m=m, confirm=cf, exit=ex, scale=sc))
    for k, src, tol, sc in itertools.product((3, 5, 8), ("hl", "close"), (0.25, 0.5, 1.0), ("arith", "log")):
        g.append(dict(arm="bounce", k=k, src=src, touches=3, tol=tol, m=None, confirm=None, exit="2R", scale=sc))
    for k in (4, 6, 7):
        g.append(dict(TL_DEFAULT, k=k))
    return g

_tl_cache = {}
def _tl_lines(d, k, src, touches, tol, scale, falling):
    key = (d["coin"], len(d["c"]), k, src, touches, tol, scale, falling)
    if key in _tl_cache: return _tl_cache[key]
    px = (d["h"] if falling else d["l"]) if src == "hl" else d["c"]
    y = _y(px, scale); yc = _y(d["c"], scale); piv = I.pivots(px, k, falling); atr = I.atr_wilder(d["h"], d["l"], d["c"], 14)
    if touches == 2:
        J1, J2 = TLm.lines_2pt(y, piv, k, falling); LT = np.full(len(y), -1)
    else:
        J1, J2, LT = TLm.lines_3t(y, piv, k, yc, atr, px, float(tol), scale == "log", falling)
    r = (y, yc, px, atr, J1, J2, LT); _tl_cache[key] = r; return r

def tl_signals(d, cfg):
    """-> sig, S (stop), T (anchor target), xsig_line, atr"""
    k, src, sc = cfg["k"], cfg["src"], cfg["scale"]
    lowpx = d["l"] if src == "hl" else d["c"]
    pivlo = I.pivots(lowpx, k, False)
    atr = I.atr_wilder(d["h"], d["l"], d["c"], 14)
    if cfg["arm"] == "break":
        y, yc, px, atr, J1, J2, LT = _tl_lines(d, k, src, cfg["touches"], cfg["tol"], sc, True)
        tolz = 0.0 if cfg["touches"] == 2 else float(cfg["tol"])
        sig, anc = TLm.break_signal(y, yc, atr, px, J1, J2, LT, float(cfg["m"]), int(cfg["confirm"]), tolz, sc == "log")
        S = TLm.last_pivot_price(lowpx, pivlo, k) - 0.25 * atr
        T = np.full(len(sig), NAN); ok = ~np.isnan(anc); T[ok] = px[anc[ok].astype(np.int64)]
        xl = TLm.low_line_exit(_y(lowpx, sc), _y(d["c"], sc), pivlo, k)
        return sig, S, T, xl, atr
    y, yc, px, atr, J1, J2, LT = _tl_lines(d, k, src, 3, cfg["tol"], sc, False)
    yl = _y(d["l"], sc)
    sig, Lv = TLm.bounce_signal(y, yl, yc, d["o"], d["c"], atr, px, J1, J2, float(cfg["tol"]), sc == "log")
    linep = np.exp(Lv) if sc == "log" else Lv
    S = linep - (float(cfg["tol"]) + 0.5) * atr
    return sig, S, np.full(len(sig), NAN), np.zeros(len(sig), np.bool_), atr

def tl_trades(d, cfg, gate=None, gate_exit=None):
    sig, S, T, xl, atr = tl_signals(d, cfg)
    if gate is not None: sig = sig & gate
    ex = cfg["exit"]; x = xl if ex == "line" else np.zeros(len(sig), np.bool_)
    if gate_exit is not None: x = x | gate_exit
    if ex in ("line", "cap60"): return _sim(d, sig, S=S, tcap=60, xsig=x)
    if ex in ("2R", "3R"): return _sim(d, sig, S=S, rmult=float(ex[0]), tcap=60, xsig=x)
    return _sim(d, sig, S=S, T=T, tcap=60, xsig=x, rr=(1.0, 5.0))

# ============================================================== A2 CH
CH_DEFAULT = dict(arm="break", N=20, k=2.0, m=0.0, exit="mid", stop="none", scale="log")
def ch_grid():
    g = []
    for N, k, m, (ex, st), sc in itertools.product((20, 50, 100), (1.5, 2.0, 2.3, 2.5), (0.0, 0.25),
                                                   (("mid", "none"), ("mid", "2atr"), ("endpt", "none"), ("endpt", "2atr"), ("R3", "2atr")), ("arith", "log")):
        g.append(dict(arm="break", N=N, k=k, m=m, exit=ex, stop=st, scale=sc))
    for N, ex, st, sc in itertools.product((50, 100), ("t5", "t10", "t20", "mid20"), ("none", "2atr"), ("arith", "log")):
        g.append(dict(arm="bounce", N=N, k=2.0, m=None, exit=ex, stop=st, scale=sc))
    return g

@njit
def _rolling_ols(y, N):
    n = len(y); mid = np.full(n, np.nan); sd = np.full(n, np.nan)
    xm = (N - 1) / 2.0; sxx = 0.0
    for i in range(N): sxx += (i - xm) ** 2
    for t in range(N - 1, n):
        ym = 0.0
        for i in range(N): ym += y[t - N + 1 + i]
        ym /= N; sxy = 0.0
        for i in range(N): sxy += (i - xm) * (y[t - N + 1 + i] - ym)
        b = sxy / sxx; a = ym - b * xm; ss = 0.0
        for i in range(N):
            r = y[t - N + 1 + i] - (a + b * i); ss += r * r
        mid[t] = a + b * (N - 1); sd[t] = math.sqrt(ss / N)
    return mid, sd

def ch_bands(d, N, scale):
    yc = _y(d["c"], scale); mid, sd = _rolling_ols(yc, int(N)); return yc, mid, sd

def ch_trades(d, cfg, gate=None, gate_exit=None):
    yc, mid, sd = ch_bands(d, cfg["N"], cfg["scale"]); n = len(yc)
    atr = I.atr_wilder(d["h"], d["l"], d["c"], 14)
    ay = atr / d["c"] if cfg["scale"] == "log" else atr
    up = mid + cfg["k"] * sd; lo = mid - cfg["k"] * sd
    upp = np.r_[NAN, up[:-1]]; midp = np.r_[NAN, mid[:-1]]; lop = np.r_[NAN, lo[:-1]]; ycp = np.r_[NAN, yc[:-1]]
    SD = 2.0 * atr if cfg["stop"] == "2atr" else None
    with np.errstate(invalid="ignore"):
        if cfg["arm"] == "break":
            sig = yc > upp + cfg["m"] * ay
            if cfg["exit"] == "mid": x = yc < mid; rm = 0.0
            elif cfg["exit"] == "endpt": x = (yc < upp) & (yc < midp); rm = 0.0
            else: x = np.zeros(n, bool); rm = 3.0
            tc = 0
        else:
            sig = (yc <= lo) & (ycp > lop)
            if cfg["exit"] == "mid20": x = yc > mid; tc = 20
            else: x = np.zeros(n, bool); tc = int(cfg["exit"][1:])
            rm = 0.0
    sig = np.nan_to_num(sig, nan=0).astype(bool)
    if gate is not None: sig = sig & gate
    if gate_exit is not None: x = x | gate_exit
    return _sim(d, sig, rmult=rm, tcap=tc, xsig=x, SD=SD)

# ============================================================== A3 WT
WT_STATES = ["sma10", "sma20", "sma30", "sma50", "ema10", "ema20", "ema30", "ema50", "combo", "struct", "slope"]
WT_DEFAULT = dict(base="TL", state="sma20", exitb=False, lag=0, anchor="mon")
def wt_grid():
    g = [dict(base=b, state=s, exitb=e, lag=lg, anchor="mon") for b, s, e, lg in itertools.product(("TL", "CH"), WT_STATES, (False, True), (0, 1))]
    g += [dict(WT_DEFAULT, base=b, anchor="sun") for b in ("TL", "CH")]
    return g

def weekly(d, anchor="mon"):
    day = d["ts"] // 86400; off = 3 if anchor == "mon" else 4
    wid = (day + off) // 7; n = len(day)
    starts = np.r_[0, np.where(np.diff(wid) != 0)[0] + 1]; ends = np.r_[starts[1:] - 1, n - 1]
    full = (ends - starts + 1) == 7
    W = dict(s=starts[full], e=ends[full])
    W["o"] = d["o"][W["s"]]; W["c"] = d["c"][W["e"]]
    W["h"] = np.array([d["h"][a:b+1].max() for a, b in zip(W["s"], W["e"])]); W["l"] = np.array([d["l"][a:b+1].min() for a, b in zip(W["s"], W["e"])])
    W["ts"] = d["ts"][W["s"]]
    return W

def wt_state_daily(d, state, lag, anchor):
    W = weekly(d, anchor); wc = W["c"]; nw = len(wc)
    with np.errstate(invalid="ignore"):
        if state.startswith("sma"): st = wc > I.sma(wc, int(state[3:]))
        elif state.startswith("ema"): st = wc > I.ema(wc, int(state[3:]))
        elif state == "combo":
            s20 = I.sma(wc, 20); e21 = I.ema(wc, 21); st = np.zeros(nw, bool); cur = False
            for w in range(nw):
                if np.isnan(s20[w]) or np.isnan(e21[w]): st[w] = False; continue
                if wc[w] > s20[w] and wc[w] > e21[w]: cur = True
                elif wc[w] < s20[w] and wc[w] < e21[w]: cur = False
                st[w] = cur
        elif state == "struct":
            ph = I.pivots(W["h"], 2, True); pl = I.pivots(W["l"], 2, False); st = np.zeros(nw, bool); H = []; L = []
            for w in range(nw):
                p = w - 2
                if p >= 0 and ph[p]: H.append(W["h"][p])
                if p >= 0 and pl[p]: L.append(W["l"][p])
                st[w] = len(H) >= 2 and len(L) >= 2 and H[-1] > H[-2] and L[-1] > L[-2]
        elif state == "slope":
            e20 = I.ema(wc, 20); st = np.r_[False, e20[1:] > e20[:-1]]
    st = np.nan_to_num(st, nan=0).astype(bool)
    n = len(d["c"]); out = np.zeros(n, bool)
    # week w is usable from the close of its last day e[w]; with lag, use week w - lag
    for w in range(nw):
        a = W["e"][w]; b = W["e"][w + 1] if w + 1 < nw else n   # daily closes a .. b-1 see week w as the latest complete week
        src = w - lag
        out[a:b] = st[src] if src >= 0 else False
    return out

def wt_trades(d, cfg):
    st = wt_state_daily(d, cfg["state"], cfg["lag"], cfg["anchor"])
    gx = (~st) if cfg["exitb"] else None
    if cfg["base"] == "TL": return tl_trades(d, TL_DEFAULT, gate=st, gate_exit=gx)
    return ch_trades(d, CH_DEFAULT, gate=st, gate_exit=gx)

# ============================================================== A4 DOW
DOW_DEFAULT = dict(swing="k5", d=2, s=0.0, W=None, stop="none", tf="1d")
def dow_grid():
    return [dict(swing=sw, d=dd, s=s, W=W, stop=st, tf=tf) for sw, dd, s, W, st, tf in
            itertools.product(("k3", "k5", "k8", "zz3"), (2, 3, 5), (0.0, 1.0, 2.0), (None, 10, 30, 60), ("none", "3atr"), ("1d", "1w"))]

def align(dd):
    a, b = dd["BTC"], dd["ETH"]; ts = np.intersect1d(a["ts"], b["ts"])
    out = {}
    for c, x in dd.items():
        ix = np.searchsorted(x["ts"], ts); y = {k: (v[ix] if isinstance(v, np.ndarray) and len(v) == len(x["ts"]) else v) for k, v in x.items()}
        out[c] = y
    return out

def to_weekly_series(d):
    W = weekly(d, "mon"); return dict(ts=W["ts"], o=W["o"], h=W["h"], l=W["l"], c=W["c"], coin=d["coin"], cs=d["cs"], rt=d["rt"])

_dow_cache = {}
def _dow_refs(d, swing, dmin, smin):
    """Bull reference at bar t: price of the latest pivot high p whose first later pivot low q satisfies q - p >= dmin bars and
    price(p) - price(q) >= smin x ATR14[q]; known from the confirmation of q. Bear reference mirrored (pivot low q, first later
    pivot high p, p - q >= dmin, size >= smin x ATR14[p]). Fractal swings use closes; zz3 is the VARIANT-F ATR zigzag (N = 3) on
    highs and lows. Returns close > bull ref, close < bear ref, ATR14."""
    key = (d["coin"], len(d["c"]), int(d["ts"][1] - d["ts"][0]), swing, dmin, smin)
    if key in _dow_cache: return _dow_cache[key]
    c = d["c"]; h = d["h"]; l = d["l"]; n = len(c); atr = I.atr_wilder(h, l, c, 14)
    if swing.startswith("k"):
        k = int(swing[1:]); hi = np.where(I.pivots(c, k, True))[0]; lo = np.where(I.pivots(c, k, False))[0]
        hc = hi + k; lc_ = lo + k; hp = c[hi]; lp = c[lo]
    else:
        ch, cl = I.zigzag_atr(h, l, atr, 3.0)
        hc = np.where(ch >= 0)[0]; hi = ch[hc]; lc_ = np.where(cl >= 0)[0]; lo = cl[lc_]; hp = h[hi]; lp = l[lo]
    def refs(A, Ac, Ap, B, Bc, Bp, bull):
        kn = np.full(n, NAN); best_t = []
        for i in range(len(A)):
            j = int(np.searchsorted(B, A[i], side="right"))
            if j >= len(B): continue
            q = B[j]; size = (Ap[i] - Bp[j]) if bull else (Bp[j] - Ap[i]); aq = atr[q]
            if q - A[i] >= dmin and not np.isnan(aq) and size >= smin * aq:
                best_t.append((max(int(Bc[j]), int(Ac[i])), Ap[i]))
        best_t.sort(key=lambda x: x[0])
        for tk, pr in best_t:
            if tk < n: kn[tk:] = pr
        return kn
    rh = refs(hi, hc, hp, lo, lc_, lp, True); rl = refs(lo, lc_, lp, hi, hc, hp, False)
    with np.errstate(invalid="ignore"):
        r = (c > rh, c < rl, atr)
    _dow_cache[key] = r; return r

def dow_signals(da, cfg):
    """da: aligned dict BTC/ETH (daily or weekly). -> bull, bear (joint, same for both coins), per-coin atr"""
    W = cfg["W"]
    if W is not None and cfg["tf"] == "1w": W = int(math.ceil(W / 7))
    cb = {}; cr = {}; at = {}
    for c in ("BTC", "ETH"):
        cb[c], cr[c], at[c] = _dow_refs(da[c], cfg["swing"], cfg["d"], cfg["s"])
    n = len(cb["BTC"]); bull = np.zeros(n, bool); bear = np.zeros(n, bool); state = 0; lc = -1
    lastb = {"BTC": -10**9, "ETH": -10**9}; lastr = {"BTC": -10**9, "ETH": -10**9}
    for t in range(n):
        for c in ("BTC", "ETH"):
            if cb[c][t]: lastb[c] = t
            if cr[c][t]: lastr[c] = t
        ws = lc + 1 if W is None else max(lc + 1, t - W)
        if state != 1 and min(lastb.values()) >= ws and (cb["BTC"][t] or cb["ETH"][t]):
            bull[t] = True; state = 1; lc = t; continue
        if state != -1 and min(lastr.values()) >= ws and (cr["BTC"][t] or cr["ETH"][t]):
            bear[t] = True; state = -1; lc = t
    return bull, bear, at

def dow_trades_both(dd_daily, cfg):
    da = align(dd_daily)
    if cfg["tf"] == "1w": da = {c: to_weekly_series(x) for c, x in da.items()}
    bull, bear, at = dow_signals(da, cfg); out = {}
    for c in ("BTC", "ETH"):
        SD = 3.0 * at[c] if cfg["stop"] == "3atr" else None
        out[c] = (_sim(da[c], bull, xsig=bear, SD=SD), da[c]["ts"])
    return out

# ============================================================== A5 VR
VR_DEFAULT = dict(arm="SC", N=20, cp="third", m=2.0, rsi="off", exit="h5", stop="siglow", day="utc")
def vr_grid():
    g = [dict(arm="SC", N=N, cp=cp, m=m, rsi=r, exit=e, stop=s, day="utc") for N, cp, m, r, e, s in
         itertools.product((10, 20, 60), ("half", "third"), (1.5, 2.0, 3.0), ("off", "32", "35"), ("h5", "h10", "h20", "rsi"), ("siglow", "2atr"))]
    g += [dict(arm=a, N=None, cp=None, m=m, rsi="off", exit=e, stop=s, day="utc") for a, m, e, s in
          itertools.product(("key", "outside"), (1.5, 2.0, 3.0), ("h5", "h10", "h20", "rsi"), ("siglow", "2atr"))]
    g += [dict(VR_DEFAULT, day="ny")]
    return g

def ny_days(d1h):
    """Daily bars closing at 17:00 America/New_York, built from Coinbase 1h bars; flag = any placeholder hour or < 23 hours."""
    import pandas as pd
    t = pd.to_datetime(d1h["ts"], unit="s", utc=True).tz_convert("America/New_York")
    key = (t - pd.Timedelta(hours=17)).normalize().tz_localize(None)
    df = pd.DataFrame(dict(k=key.values, ts=d1h["ts"], o=d1h["o"], h=d1h["h"], l=d1h["l"], c=d1h["c"], v=d1h["v"], ph=d1h["ph"]))
    g = df.groupby("k", sort=True)
    a = g.agg(ts=("ts", "first"), o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), v=("v", "sum"), ph=("ph", "max"), nh=("ts", "size"))
    return dict(ts=a.ts.values.astype(np.int64), o=a.o.values, h=a.h.values, l=a.l.values, c=a.c.values, v=a.v.values,
                flag=(a.ph.values.astype(bool) | (a.nh.values < 23)), coin=d1h["coin"], cs=d1h["cs"], rt=d1h["rt"])

def vr_trades(d, cfg):
    o, h, l, c, v = d["o"], d["h"], d["l"], d["c"], d["v"]; n = len(c)
    atr = I.atr_wilder(h, l, c, 14); rsi = I.rsi_wilder(c, 14)
    vavg = np.r_[np.full(20, NAN), I.sma(v, 20)[19:-1]]
    rng = h - l
    with np.errstate(invalid="ignore", divide="ignore"):
        volok = v >= cfg["m"] * vavg
        if cfg["arm"] == "SC":
            N = cfg["N"]; ll = np.full(n, NAN)
            ll[N-1:] = np.lib.stride_tricks.sliding_window_view(l, N).min(axis=1)
            cp = (c - l) / rng; thr = 0.5 if cfg["cp"] == "half" else 2.0 / 3.0
            sig = (l <= ll) & (rng > 0) & (cp >= thr) & volok
            if cfg["rsi"] == "32": sig &= rsi < 32
            elif cfg["rsi"] == "35": sig &= (rsi < 35) & (c < o)
        else:
            lp = np.r_[NAN, l[:-1]]; hp = np.r_[NAN, h[:-1]]; cpv = np.r_[NAN, c[:-1]]
            sig = (l < lp) & (c > cpv) & (c > o) if cfg["arm"] == "key" else (l < lp) & (h > hp) & (c > hp)
            sig &= volok
    sig = np.nan_to_num(sig, nan=0).astype(bool)
    if "flag" in d: sig &= ~d["flag"]
    if cfg["exit"] == "rsi":
        with np.errstate(invalid="ignore"): x = rsi > 50
        tc = 20
    else: x = None; tc = int(cfg["exit"][1:])
    if cfg["stop"] == "siglow": return _sim(d, sig, S=l.copy(), tcap=tc, xsig=x)
    return _sim(d, sig, tcap=tc, xsig=x, SD=2.0 * atr)

# ============================================================== Fibonacci variants
FIB_GRID = [dict(var="L0382", res="1d"), dict(var="L0382", res="1h"), dict(var="GP", k=5), dict(var="GP", k=3), dict(var="GP", k=8)]

def _exit_walk(o, h, l, j0, S, T, tcap_bar):
    """After a fill on bar j0 (stop checked on j0, target from j0+1): returns (exit_bar, exit_px, reason, intrabar)."""
    n = len(o)
    if l[j0] <= S: return j0, S, 1, 1
    j = j0 + 1
    while j < n:
        if tcap_bar is not None and j >= tcap_bar: return j, o[j], 3, 0
        if o[j] <= S: return j, o[j], 1, 0
        if l[j] <= S: return j, S, 1, 1
        if o[j] >= T: return j, o[j], 2, 0
        if h[j] >= T: return j, T, 2, 1
        j += 1
    return -1, NAN, 9, 0

def fib_a_trades(d, d1h=None, res="1d"):
    """FR-L0382 (ByStock). Daily decision at close t: leg = lowest low and highest high of the last 110 daily bars (wicks),
    low first; close > SMA50; leg >= 6 x ATR14; leg not traded before; close above the entry level. Limit buy E = H - 0.382 leg
    for the next day only; stop S = (H - 0.618 leg) - 0.3 ATR14; target H; time exit 15 days after the fill."""
    o, h, l, c = d["o"], d["h"], d["l"], d["c"]; n = len(c); i0 = _i0(d)
    atr = I.atr_wilder(h, l, c, 14); s50 = I.sma(c, 50); used = set(); rows = []; t = max(i0 - 1, 109)
    if res == "1h":
        ho, hh, hl_, hts = d1h["o"], d1h["h"], d1h["l"], d1h["ts"]
    while t < n - 1:
        a = t - 109; iL = a + int(np.argmin(l[a:t+1])); iH = a + int(np.argmax(h[a:t+1])); L = l[iL]; H = h[iH]; leg = H - L
        ok = iL < iH and not np.isnan(s50[t]) and c[t] > s50[t] and not np.isnan(atr[t]) and leg >= 6 * atr[t] and (iL, iH) not in used
        E = H - 0.382 * leg; S = H - 0.618 * leg - 0.3 * atr[t]
        if not ok or not (c[t] > E): t += 1; continue
        j = t + 1
        if res == "1d":
            if o[j] <= S or l[j] > E: t += 1; continue
            ep = min(o[j], E); used.add((iL, iH))
            xb, xp, rs, ib = _exit_walk(o, h, l, j, S, H, j + 15)
            rows.append((t, j, xb, ep, xp, rs, ib))
            if xb < 0: break
            t = xb; continue
        # 1h resolution: the 1h bars of daily bar j
        a1 = int(np.searchsorted(hts, d["ts"][j])); b1 = int(np.searchsorted(hts, d["ts"][j] + 86400))
        fill = None
        for q in range(a1, b1):
            if ho[q] <= S: break
            if hl_[q] <= E: fill = q; break
        if fill is None: t += 1; continue
        ep = min(ho[fill], E); used.add((iL, iH))
        tc = int(np.searchsorted(hts, hts[fill] + 15 * 86400))
        xb, xp, rs, ib = _exit_walk(ho, hh, hl_, fill, S, H, tc)
        if xb < 0:
            rows.append((t, j, -1, ep, xp, rs, ib)); break
        xday = int(np.searchsorted(d["ts"], hts[xb], side="right") - 1)
        rows.append((t, j, xday, ep, xp, rs, ib)); t = xday; continue
    return np.array(rows, float).reshape(-1, 7)

def fib_gp_trades(d, k=5):
    """FR-GP (Hedonist golden pocket). Impulse = latest confirmed fractal swing low (wick, k) to the latest confirmed swing high
    after it; (H - L)/L >= 6%. Armed at the close of the swing-high confirmation bar; ineligible if the zone was touched between
    the swing high and its confirmation. Zone top Z1 = H - 0.618 leg, bottom H - 0.65 leg, void level V = H - 0.786 leg.
    Each later bar until filled: open <= V -> void; low <= Z1 -> fill at min(open, Z1) (first touch); else high > H -> void.
    A newer confirmed swing high replaces the setup. Stop V (checked on the fill bar first), target H, no time exit."""
    o, h, l, c = d["o"], d["h"], d["l"], d["c"]; n = len(c); i0 = _i0(d)
    ph = I.pivots(h, k, True); pl = I.pivots(l, k, False); rows = []; lastL = -1; setup = None; t = 0
    while t < n - 1:
        p = t - k
        if p >= 0 and pl[p]: lastL = p
        if p >= 0 and ph[p]:
            setup = None
            if lastL >= 0 and lastL < p:
                L = l[lastL]; H = h[p]; leg = H - L
                if L > 0 and leg / L >= 0.06:
                    Z1 = H - 0.618 * leg; V = H - 0.786 * leg
                    if not (l[p+1:t+1].min() <= Z1 if t > p else False): setup = (H, Z1, V)
        if setup is not None:
            H, Z1, V = setup; j = t + 1
            if j >= i0:
                if o[j] <= V: setup = None
                elif l[j] <= Z1:
                    ep = min(o[j], Z1); setup = None
                    xb, xp, rs, ib = _exit_walk(o, h, l, j, V, H, None)
                    rows.append((t, j, xb, ep, xp, rs, ib))
                    if xb < 0: break
                    # advance pivot bookkeeping through the trade (setups found while in a trade are not taken)
                    for tt in range(t + 1, xb + 1):
                        pp = tt - k
                        if pp >= 0 and pl[pp]: lastL = pp
                    t = xb + 1; continue
                elif h[j] > H: setup = None
        t += 1
    return np.array(rows, float).reshape(-1, 7)
