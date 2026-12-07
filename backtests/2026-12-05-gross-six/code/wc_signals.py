"""WINTER-CYCLE + CX signal generation (PREREG secs 4-6). SIGNALS ONLY: nothing here reads or computes a return, P&L or outcome.
Every feature at native bar t uses bars <= t only (rolling windows ending at t). Exits are fixed AT ENTRY from the cycle measured at the signal bar."""
import wc_common as WCC
import numpy as np
import wc_spectral as WS
import phi_signals as X                       # byte-identical copy of the phi-designs signal code (entries of the CX variants)
C, E, PHI = WCC.C, WCC.E, WCC.PHI
STOP = 0.05; NO_TARGET = 1e6                  # Winter / FractalWave 5% stop; no profit target (exit by time only)
BAR = C.BAR
MULTI_W = (91, 183, 274, 365)                 # 3, 6, 9, 12 months = round(30.4375 x m) days
CX_W = 128                                    # cycle-measurement window for the CX exits (native bars)

WC = {   # name: (windows, phi mode, exit fraction of the dominant period, volume)
    "WC-1d-200-PHI-HALF":    ((200,), "freq", 0.5, False),
    "WC-1d-200-PHI-FULL":    ((200,), "freq", 1.0, False),
    "WC-1d-200-STRONG-HALF": ((200,), None,   0.5, False),
    "WC-1d-200-PV-HALF":     ((200,), "freq", 0.5, True),
    "WC-1d-200-AMP-HALF":    ((200,), "amp",  0.5, False),
    "WC-1d-MULTI-HALF":      (MULTI_W, "freq", 0.5, False),
}
CX = {f"CX-{n}": n for n in X.VARIANTS}       # CX-PHI-TIME-4h ... CX-PHI-NEST-4h (7)
VARIANTS = list(WC) + list(CX)                # m = 13 (PREREG sec 7)

def _cache(mkt): return mkt.__dict__.setdefault("_wccache", {})

def feats(mkt, coin, W, tf="1d", src="price"):
    key = ("F", coin, W, tf, src); cc = _cache(mkt)
    if key not in cc:
        df = mkt.native(coin, tf)
        y = np.log(df.c.values) if src == "price" else np.log1p(df.v.values)
        sp = WS.window_spectra(y, W)
        cc[key] = dict(df=df, sp=sp, ks=WS.peaks(sp, True), ka=WS.peaks(sp, False))
    return cc[key]

def _sig(coin, tf, df, p, hold, tag, cooldown_bars=1):
    return E.Sig(coin, 1, int(df.index[p] + BAR[tf]), "market", stop_frac=STOP, tgt_frac=NO_TARGET, hold_s=int(hold) * BAR[tf],
                 cooldown_s=int(cooldown_bars) * BAR[tf], tag=tag)

def elig_pos(df, W):
    return C.eligible_from(df, W, "1d")

# ---------------- WINTER-CYCLE ----------------
def wc_cond(mkt, coin, name, q=PHI, delta=None):
    """returns (df, pos array, hold array) of entry bars for one coin. delta: dict W -> per-bin phase offsets (random-phase surrogate) or None."""
    Ws, mode, frac, vol = WC[name]; W0 = Ws[0]
    f0 = feats(mkt, coin, W0); df = f0["df"]; T = len(df)
    dl = (lambda W: None) if delta is None else (lambda W: delta[W])
    if len(Ws) == 1:
        ks = f0["ks"]; sp = f0["sp"]; k0 = ks[:, 0]
        cond = sp["valid"] & (k0 > 0)
        if mode == "freq": cond &= WS.phi_pair(ks, q)
        if vol:
            fv = feats(mkt, coin, W0, src="volume"); kv = fv["ks"]; vm = np.zeros(T, bool)
            for i in range(WS.NKEEP):
                for j in range(WS.NKEEP):
                    vm |= (ks[:, i] > 0) & (kv[:, j] > 0) & (np.abs(ks[:, i] - kv[:, j]) <= 1)
            cond &= vm & fv["sp"]["valid"]
        if mode == "amp": cond &= (ks[:, 1] > 0)
        A, th = WS.amp_phase(sp, ks, dl(W0))
    else:
        fs = {W: feats(mkt, coin, W) for W in Ws}; anyphi = np.zeros(T, bool); cond = np.ones(T, bool)
        for W in Ws:
            f = fs[W]; kk = f["ks"]; Aw, tw = WS.amp_phase(f["sp"], kk, dl(W))
            cond &= f["sp"]["valid"] & (kk[:, 0] > 0) & (WS.edge_slope(Aw, tw, kk, W) > 0)
            anyphi |= WS.phi_pair(kk, q)
        cond &= anyphi; ks = fs[W0]["ks"]; sp = fs[W0]["sp"]; k0 = ks[:, 0]
        A, th = WS.amp_phase(sp, ks, dl(W0))
    hold = WS.hold_bars(k0, W0, frac)
    redge = WS.rebuilt(A, th, ks, W0, np.array([W0 - 1]))[:, 0]
    cond &= (WS.edge_slope(A, th, ks, W0) > 0) & (redge < 0)           # turning up: rebuilt wave rising and still below its midline
    cond[:elig_pos(df, max(Ws))] = False
    rows = np.flatnonzero(cond)
    if len(rows):
        rise = WS.proj_rise(A[rows], th[rows], ks[rows], W0, hold[rows]); keep = rise >= WS.MOVE_MIN
        if mode == "amp":
            sr = WS.swing_ratio(A[rows], th[rows], ks[rows], W0, np.arange(len(rows))); keep &= WS.ratio_match(sr, q)
        rows = rows[keep]
    return df, rows, hold[rows]

def wc_signals(mkt, name, q=PHI, deltas=None, coins=None):
    out = []
    for coin in (coins or mkt.coins):
        df, pos, hold = wc_cond(mkt, coin, name, q, None if deltas is None else deltas[coin])
        out += [_sig(coin, "1d", df, int(p), int(h), name) for p, h in zip(pos, hold)]
    return out

def wc_eligible(mkt, coin, name, block):
    """bars where the variant could signal at all (all windows complete, a dominant peak exists without threshold), inside the block; with the
    no-threshold half/full-cycle hold used by the matched random-entry control."""
    Ws, mode, frac, vol = WC[name]; W0 = Ws[0]
    f0 = feats(mkt, coin, W0); df = f0["df"]; ok = f0["sp"]["valid"] & (f0["ka"][:, 0] > 0)
    for W in Ws[1:]: ok &= feats(mkt, coin, W)["sp"]["valid"]
    if vol: ok &= feats(mkt, coin, W0, src="volume")["sp"]["valid"]
    pos = C.block_slice(df, elig_pos(df, max(Ws)), block); pos = pos[ok[pos]]
    return df, pos, WS.hold_bars(f0["ka"][:, 0], W0, frac)

def random_deltas(mkt, rng, name):
    Ws = WC[name][0]
    return {coin: {W: rng.uniform(0, 2 * np.pi, (W - 1) // 2 + 2) for W in Ws} for coin in mkt.coins}

# ---------------- CX: phi-design entries, Winter cycle-length exit ----------------
def cx_hold(mkt, coin, tf, p):
    f = feats(mkt, coin, CX_W, tf); h = WS.hold_bars(f["ka"][:, 0], CX_W, 0.5)
    return int(h[p]) if f["sp"]["valid"][p] and h[p] > 0 else int(C.MAXHOLD[tf])     # fallback (no measurable cycle): the phi-designs max hold

def to_cx(mkt, sigs, tag, tf):
    out = []
    for s in sigs:
        df = mkt.native(s.coin, tf); p = int(np.searchsorted(df.index.values, s.t_sig - BAR[tf]))
        out.append(_sig(s.coin, tf, df, p, cx_hold(mkt, s.coin, tf, p), tag, C.COOLDOWN[tf]))
    return out

def cx_signals(mkt, name, q=PHI, r=0.618, coins=None):
    pn = CX[name]; return to_cx(mkt, X.signals_for(mkt, pn, q=q, r=r, coins=coins), name, X.parse(pn)[1])

def cx_eligible(mkt, coin, name, block):
    pn = CX[name]; d, tf, _ = X.parse(pn); df, atr, pos = X.eligible_positions(mkt, coin, pn, block)
    v = feats(mkt, coin, CX_W, tf)["sp"]["valid"]; return df, pos[v[pos]], tf

def signals_for(mkt, name, q=PHI, r=0.618, deltas=None, coins=None):
    if name in WC: return wc_signals(mkt, name, q, deltas, coins)
    return cx_signals(mkt, name, q, r, coins)
