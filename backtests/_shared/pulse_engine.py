"""Shared engine for the pulse tests: Kraken aggressor-order flow -> decision grid, features, forward outcomes.
Pre-registered definitions are in 2026-12-03-pulse-veto-baseline/test_plan.md and 2026-12-03-pulse-lengthening-gaps-fading/test_plan.md."""
import glob, os, numpy as np, pandas as pd
from scipy.ndimage import maximum_filter1d
from scipy.signal import lfilter

STEP = 10; LAT = 1; WARM = 86400; HORIZ = (300, 900, 3600)

def common_window(data_dir, pairs):
    """longest contiguous run of UTC days cached for ALL pairs (ties -> most recent)."""
    import datetime as _dt
    sets = [set(os.path.basename(f)[len(p) + 1:-7] for f in glob.glob(os.path.join(data_dir, f"{p}_*.csv.gz"))) for p in pairs]
    days = sorted(set.intersection(*sets)); best = []; cur = []
    for d in days:
        if cur and (_dt.date.fromisoformat(d) - _dt.date.fromisoformat(cur[-1])).days == 1: cur.append(d)
        else: cur = [d]
        if len(cur) >= len(best): best = list(cur)
    return best

def load_orders(data_dir, pair, days=None):
    files = sorted(glob.glob(os.path.join(data_dir, f"{pair}_*.csv.gz")))
    if days is not None: files = [f for f in files if os.path.basename(f)[len(pair) + 1:-7] in set(days)]
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True).sort_values(["t", "id"]).reset_index(drop=True)
    raw_n = len(df); zero_gap_raw = float((np.diff(df.t.values) == 0).mean())
    df["s"] = np.where(df.side == "b", 1, -1)
    df["pv"] = df.price * df.vol
    key = (df.t.round(6).astype(str) + "_" + df.s.astype(str))
    new = (key != key.shift()).cumsum()
    g = df.groupby(new, sort=False)
    o = pd.DataFrame({"t": g.t.first(), "s": g.s.first(), "vol": g.vol.sum(), "pv": g.pv.sum(), "n": g.size()})
    o["price"] = o.pv / o.vol
    zero_gap_merged = float((np.diff(o.t.values) == 0).mean())
    meta = dict(raw_trades=raw_n, orders=len(o), zero_gap_share_raw=zero_gap_raw, zero_gap_share_merged=zero_gap_merged, first_t=float(o.t.iloc[0]), last_t=float(o.t.iloc[-1]), days=len(files),
                min_gap_s=float(np.min(np.diff(df.t.values)[np.diff(df.t.values) > 0])) if (np.diff(df.t.values) > 0).any() else None)
    return o.reset_index(drop=True), meta

class Flow:
    def __init__(self, o, cut_frac=0.7):
        self.o = o; self.t = o.t.values; self.s = o.s.values; self.vol = o.vol.values; self.price = o.price.values
        self.T0 = self.t[0]; self.T1 = self.t[-1]; span = self.T1 - self.T0
        self.cut = self.T0 + cut_frac * span; self.cut50 = self.T0 + 0.5 * span
        # decisions
        D = np.arange(self.T0 + WARM, self.T1 - (max(HORIZ) + 120), STEP)
        self.D = D; self.n = len(D)
        self.ix = np.searchsorted(self.t, D, side="right") - 1  # last order <= D
        # per-second grids
        ns = int(self.T1 - self.T0) + 2; self.ns = ns
        sec = ((self.t - self.T0)).astype(np.int64)
        self.sec = sec
        self.cnt_sec = np.bincount(sec, minlength=ns).astype(float)
        self.cntb_sec = np.bincount(sec[self.s > 0], minlength=ns).astype(float); self.cnts_sec = np.bincount(sec[self.s < 0], minlength=ns).astype(float)
        mx = np.zeros(ns); np.maximum.at(mx, sec, self.vol); self.maxvol_sec = mx
        self.vol_sec = np.bincount(sec, weights=self.vol, minlength=ns)
        d = pd.DataFrame({"sec": sec, "p": self.price}).groupby("sec").p.agg(["min", "max", "last"])
        full = d.reindex(np.arange(ns)); last = full["last"].ffill().bfill()
        self.pmin_sec = full["min"].fillna(last).values; self.pmax_sec = full["max"].fillna(last).values; self.plast_sec = last.values
        self.cum_all = np.concatenate([[0], np.cumsum(self.cnt_sec)]); self.cum_b = np.concatenate([[0], np.cumsum(self.cntb_sec)]); self.cum_s = np.concatenate([[0], np.cumsum(self.cnts_sec)])
        self.cum_vol = np.concatenate([[0], np.cumsum(self.vol_sec)])
        self.dsec = (D - self.T0).astype(np.int64)  # decision second index; orders in bins < dsec+1? use bins <= dsec (orders with t < T0+dsec+1); decision at exact second boundary -> bins <= dsec-1 are strictly past
        self.hour = ((D % 86400) // 3600).astype(int)
        self.seg = np.where(D <= self.cut - 3700 - 0, 0, np.where(D >= self.cut, 1, -1))  # 0 in-sample, 1 holdout, -1 purged
        self._outcomes()
    def win_count(self, cum, W):
        e = self.dsec; return cum[e] - cum[np.maximum(e - W, 0)]   # bins [e-W, e-1]
    def rate24(self, cum, W):
        e = self.dsec; return (cum[e] - cum[np.maximum(e - 86400, 0)]) / 86400.0 * W
    def _outcomes(self):
        D = self.D; fi = np.searchsorted(self.t, D + LAT, side="left")
        self.fi = np.minimum(fi, len(self.t) - 1); self.p0 = self.price[self.fi]; self.tf = self.t[self.fi]
        self.fill_delay = self.tf - D
        sf = (self.tf - self.T0).astype(np.int64)
        self.out = {}
        pmin = pd.Series(self.pmin_sec); pmax = pd.Series(self.pmax_sec)
        for H in HORIZ:
            # forward window = seconds sf+1 .. sf+H ; use reversed rolling
            fmin = pmin[::-1].rolling(H, min_periods=1).min()[::-1].shift(-1).values
            fmax = pmax[::-1].rolling(H, min_periods=1).max()[::-1].shift(-1).values
            mae = fmin[sf] / self.p0 - 1; rng = (fmax[sf] - fmin[sf]) / self.p0
            e = np.searchsorted(self.t, self.tf + H, side="right") - 1
            ret = self.price[e] / self.p0 - 1
            self.out[H] = dict(mae=mae, range=rng, ret=ret)
        # trailing 5-min range (decision-time)
        tmin = pmin.rolling(300, min_periods=1).min().values; tmax = pmax.rolling(300, min_periods=1).max().values
        e = np.maximum(self.dsec - 1, 0); self.trail_range5 = (tmax[e] - tmin[e]) / self.plast_sec[e]
        self.trail_cnt15 = self.win_count(self.cum_all, 900)
    # ---------- features (decision-time only)
    def feat_counts(self, W):
        allc = self.win_count(self.cum_all, W); b = self.win_count(self.cum_b, W); s = self.win_count(self.cum_s, W)
        r_all = self.rate24(self.cum_all, W); r_b = self.rate24(self.cum_b, W); r_s = self.rate24(self.cum_s, W)
        eps = 1e-9
        return dict(all=allc, buy=b, sell=s, ratio_all=allc / np.maximum(r_all, eps), ratio_buy=b / np.maximum(r_b, eps), ratio_sell=s / np.maximum(r_s, eps),
                    buy_share=np.where(allc > 0, b / np.maximum(allc, 1), 0.0))
    def feat_cv(self, N):
        i = self.ix; t = self.t; gaps = np.concatenate([[0.0], np.diff(t)])
        S1 = np.concatenate([[0], np.cumsum(gaps)]); S2 = np.concatenate([[0], np.cumsum(gaps ** 2)])
        a = np.maximum(i - N + 1, 1)  # gaps indices a..i (gap k = t[k]-t[k-1])
        m = (S1[i + 1] - S1[a]) / np.maximum(i - a + 1, 1); v = (S2[i + 1] - S2[a]) / np.maximum(i - a + 1, 1) - m ** 2
        cv = np.sqrt(np.maximum(v, 0)) / np.maximum(m, 1e-12)
        span = self.D - t[np.maximum(i - N, 0)]
        ok = (i >= N) & (span <= 600)
        return np.where(ok, cv, np.nan)
    def feat_hawkes(self, tau):
        a = np.exp(-1.0 / tau); y = lfilter([1.0], [1.0, -a], self.cnt_sec)   # y[b] = intensity at end of bin b (orders in bins <= b)
        e = np.maximum(self.dsec - 1, 0); lam = y[e]
        base = self.rate24(self.cum_all, 1) * tau
        return lam / np.maximum(base, 1e-9)
    def feat_conc(self, W):
        e = np.maximum(self.dsec - 1, 0)
        mxw = pd.Series(self.maxvol_sec).rolling(W, min_periods=1).max().values[e]
        vsum = (self.cum_vol[e + 1] - self.cum_vol[np.maximum(e + 1 - W, 0)])
        n = self.win_count(self.cum_all, W)
        return np.where(n >= 20, mxw / np.maximum(vsum, 1e-12), np.nan)
    # ---------- fading features
    def feat_ewma_fade(self, W, hl_bins=6, bin_s=10):
        nb = self.ns // bin_s + 1; c = np.bincount((self.sec // bin_s), minlength=nb).astype(float)
        a = 1 - 0.5 ** (1.0 / hl_bins); e = lfilter([a], [1.0, -(1 - a)], c)   # ewma at end of bin
        be = (np.maximum(self.dsec - 1, 0)) // bin_s  # last completed bin containing decision-1s
        # decisions are on bin boundaries (STEP == bin_s): last completed bin = be
        nbw = W // bin_s
        pk = pd.Series(e).rolling(nbw, min_periods=1).max().values
        mean10 = self.rate24(self.cum_all, 10)
        cur = e[be]; peak = pk[be]
        n_ok = self.win_count(self.cum_all, W) >= 50
        ratio = np.where((peak >= 2 * np.maximum(mean10, 1e-9)) & n_ok, cur / np.maximum(peak, 1e-12), np.nan)
        return ratio
    def feat_gap_slope(self, W):
        """OLS slope of ln(1+gap) vs minutes over orders in (D-W, D]; computed day by day with overlap to keep float precision."""
        t = self.t; gaps = np.concatenate([[0.0], np.diff(t)]); y = np.log1p(gaps)
        out = np.full(self.n, np.nan)
        day0 = np.floor((self.D - self.T0) / 86400).astype(int)
        for d in np.unique(day0):
            m = np.where(day0 == d)[0]
            lo_t = self.D[m[0]] - W - 5; hi_t = self.D[m[-1]]
            a = np.searchsorted(t, lo_t); b = np.searchsorted(t, hi_t, side="right")
            tt = (t[a:b] - self.D[m[0]]) / 60.0; yy = y[a:b]
            P = lambda z: np.concatenate([[0.0], np.cumsum(z)])
            Pt, Py, Pty, Ptt = P(tt), P(yy), P(tt * yy), P(tt * tt)
            hi = np.searchsorted(t[a:b], self.D[m], side="right"); lo = np.searchsorted(t[a:b], self.D[m] - W, side="right")
            lo = np.maximum(lo, 1)  # gap_k defined from k>=1 within the chunk (drop first element of chunk if needed)
            nn = hi - lo
            ok = nn >= 50
            nn_ = np.maximum(nn, 1)
            st = Pt[hi] - Pt[lo]; sy = Py[hi] - Py[lo]; sty = Pty[hi] - Pty[lo]; stt = Ptt[hi] - Ptt[lo]
            cov = sty - st * sy / nn_; var = stt - st * st / nn_
            sl = np.where(var > 1e-9, cov / np.maximum(var, 1e-9), np.nan)
            out[m] = np.where(ok, sl, np.nan)
        return out

def declust(idx, D, gap):
    """idx sorted indices of flagged decisions -> keep first, then next >= gap seconds later."""
    keep = []; last = -1e18
    for i in idx:
        if D[i] - last >= gap: keep.append(i); last = D[i]
    return np.array(keep, int)

def hawkes_branching(o, bin_s=60):
    """Descriptive count-statistics branching-ratio estimate per UTC day: n = 1 - 1/sqrt(Fano) of order counts in bin_s bins (Hardiman-Bouchaud)."""
    t = o.t.values; res = []
    days = np.floor((t - 0) / 86400).astype(int)
    for d in np.unique(days):
        m = days == d
        if m.sum() < 1000: continue
        for side, name in ((1, "buy"), (-1, "sell")):
            ts = t[m & (o.s.values == side)]
            b = np.floor((ts - d * 86400) / bin_s).astype(int); c = np.bincount(b, minlength=86400 // bin_s).astype(float)
            F = c.var(ddof=1) / max(c.mean(), 1e-12); res.append(dict(day=int(d), side=name, bin_s=bin_s, fano=float(F), n_hat=float(1 - 1 / np.sqrt(F)) if F > 1 else 0.0, mean_count=float(c.mean())))
    return res
