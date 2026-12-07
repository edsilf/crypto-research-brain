"""Spec 2: clockwork share + clock-aware exponential Hawkes n on Kraken BTC/ETH public trades. Implements test_plan.md. Rerun: bash run.sh"""
import sys, os, json, datetime as dt, numpy as np, pandas as pd
from numba import njit
from scipy.optimize import minimize
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, ".."); sys.path.insert(0, os.path.join(B, "_shared"))
from stats_utils import *; from results_base import make_base; from pulse_engine import load_orders
DATA = os.path.join(B, "2026-12-03-pulse-veto-baseline", "data")
START = os.environ.get("START", "2026-11-19"); END = os.environ.get("END", "2026-12-02")
days = [(dt.date.fromisoformat(START) + dt.timedelta(days=i)).isoformat() for i in range((dt.date.fromisoformat(END) - dt.date.fromisoformat(START)).days + 1)]
PAIRS = {"BTC": "XBTUSD", "ETH": "ETHUSD"}
def sess(t): return ((t % 86400) // 28800).astype(int)
def modal(g):
    g = g[g > 0]
    if len(g) == 0: return 0.0
    lg = np.log(g); e = np.arange(lg.min() - 1e-9, lg.max() + np.log(1.10), np.log(1.10)); h, ed = np.histogram(lg, bins=e); k = int(np.argmax(h)); return float(np.exp((ed[k] + ed[k + 1]) / 2))
def phase(t, M): r = t % M; return float(np.mean((r <= 2) | (r >= M - 2)))
def basic(t, bins_t=None):
    g = np.diff(t); m = modal(g); out = dict(n=len(t), cv=float(g.std(ddof=1) / g.mean()), metro50ms=float(np.mean(np.abs(g - m) <= 0.05)), metro5pct=float(np.mean(np.abs(g - m) <= 0.05 * m)) if m > 0 else float("nan"), modal_gap_s=m,
                                phase_min=phase(t, 60), phase_5min=phase(t, 300), phase_15min=phase(t, 900))
    return out
def fano(t, lo, hi, w=60):
    b = np.floor(t / w).astype(np.int64); u = np.arange(int(lo // w), int(hi // w)); c = np.bincount(b - u[0], minlength=len(u)).astype(float)
    return float(c.var(ddof=1) / c.mean()) if c.mean() > 0 else float("nan")
def clockwork(t):
    T0 = np.floor(t[0] / 300) * 300; starts = np.arange(T0, t[-1] - 900, 300); res = []
    lo = np.searchsorted(t, starts); hi = np.searchsorted(t, starts + 900)
    for s_, l, h in zip(starts, lo, hi):
        x = t[l:h]; 
        if len(x) < 2: continue
        g = np.diff(x); a = (len(x) >= 30) and (g.std(ddof=1) / g.mean() < 0.35 if g.mean() > 0 else False); r = x % 60; bb = np.mean((r <= 2) | (r >= 58)) >= 0.25
        res.append((int(((s_ % 86400) // 28800)), bool(a), bool(bb), len(x)))
    r = pd.DataFrame(res, columns=["sess", "a", "b", "n"]); r["ab"] = r.a | r.b; return r
# --- Hawkes
@njit(cache=True)
def nll(theta, ev, T, minslot_bin, minslot_sess, ev_min, with_hawkes):
    nb = 60; a = theta[:nb]; d1 = theta[nb]; d2 = theta[nb + 1]; dsess = np.array([0.0, d1, d2])
    alpha = np.exp(theta[nb + 2]) if with_hawkes else 0.0; beta = np.exp(theta[nb + 3]) if with_hawkes else 1.0
    comp = 0.0
    for m in range(len(minslot_bin)): comp += 60.0 * np.exp(a[minslot_bin[m]] + dsess[minslot_sess[m]])
    ll = 0.0; A = 0.0; prev = ev[0]; hawk_comp = 0.0
    for i in range(len(ev)):
        if i > 0:
            A = np.exp(-beta * (ev[i] - prev)) * (1.0 + A)
        mu = np.exp(a[minslot_bin[ev_min[i]]] + dsess[minslot_sess[ev_min[i]]])
        ll += np.log(mu + alpha * A + 1e-300); prev = ev[i]
        if with_hawkes: hawk_comp += (alpha / beta) * (1.0 - np.exp(-beta * (T - ev[i])))
    pen = 1e-3 * np.sum((a - a.mean()) ** 2)
    return -(ll - comp - hawk_comp) + pen
def fit(ev, T0, hours=4):
    T = hours * 3600.0; e = ev - T0; nmin = hours * 60
    mins = np.arange(nmin); gmin = (T0 / 60.0) + mins; mb = (gmin % 60).astype(np.int64); ms = (((T0 + mins * 60.0) % 86400) // 28800).astype(np.int64)
    # sessions relative: reference = session 0; map absolute session index {0,1,2} directly
    ev_min = np.minimum((e // 60).astype(np.int64), nmin - 1)
    cnt = np.bincount(mb[ev_min], minlength=60).astype(float); expo = np.bincount(mb, minlength=60) * 60.0
    a0 = np.log((cnt + 0.5) / np.maximum(expo, 1.0)); th0 = np.concatenate([a0, [0.0, 0.0], [np.log(0.3), 0.0]])
    out = {}
    for hk in (False, True):
        th = th0 if hk else th0[:62]
        full = lambda x: np.concatenate([x, [0.0, 0.0]]) if not hk else x
        f = lambda x: nll(full(x), e, T, mb, ms, ev_min, hk)
        r = minimize(f, th, method="L-BFGS-B", bounds=[(-12, 6)] * 60 + [(-3, 3)] * 2 + ([(np.log(1e-4), np.log(0.999 * 200.0)), (np.log(0.01), np.log(200.0))] if hk else []), options=dict(maxiter=300, maxfun=40000))
        out[hk] = (r.x, r.fun)
    return out, e, T, mb, ms, ev_min
def resid(x, e, T, mb, ms, ev_min, hk):
    a = x[:60]; dsess = np.array([0.0, x[60], x[61]]); r = np.exp(a[mb] + dsess[ms]); cum = np.concatenate([[0], np.cumsum(r * 60.0)])
    def M(t): m = np.minimum((t // 60).astype(np.int64), len(r) - 1); return cum[m] + r[m] * (t - 60.0 * m)
    Mi = M(e); dM = np.diff(np.concatenate([[0.0], Mi]))
    if hk:
        alpha = np.exp(x[62]); beta = np.exp(x[63]); A = np.zeros(len(e)); dH = np.zeros(len(e))
        for i in range(1, len(e)):
            A[i] = np.exp(-beta * (e[i] - e[i - 1])) * (1 + A[i - 1]); dH[i] = (alpha / beta) * (1 + A[i - 1]) * (1 - np.exp(-beta * (e[i] - e[i - 1])))
        dM = dM + dH
    return dM[1:]
def hardiman(e, w=10.0):
    c = np.bincount((e // w).astype(np.int64)).astype(float); F = c.var(ddof=1) / c.mean(); return float(min(max(1 - 1 / np.sqrt(F), 0.0), 0.999)) if F > 1 else 0.0, float(F)
def hawkes_windows(t, T_first):
    rows = []; s0 = np.ceil(t[0] / 3600) * 3600
    for ws in np.arange(s0, t[-1] - 4 * 3600, 3600):
        l = np.searchsorted(t, ws); h = np.searchsorted(t, ws + 4 * 3600)
        if h - l < 200: continue
        ev = t[l:h]; (fits, e, T, mb, ms, ev_min) = fit(ev, ws)
        xP, fP = fits[False]; xH, fH = fits[True]; xP_full = np.concatenate([xP, [0, 0]])
        rP = resid(xP, e, T, mb, ms, ev_min, False); rH = resid(xH, e, T, mb, ms, ev_min, True)
        ksP = stats.kstest(1 - np.exp(-rP), "uniform"); ksH = stats.kstest(1 - np.exp(-rH), "uniform")
        nh, F = hardiman(e)
        rows.append(dict(ws=ws, sess=int(((ws % 86400) // 28800)), n_events=len(ev), n_hawkes=float(np.exp(xH[62]) / np.exp(xH[63])), beta=float(np.exp(xH[63])), n_hardiman=nh, fano10=F, nllP=float(fP), nllH=float(fH),
                         daic=float(2 * (fP - fH) - 4), ksP=float(ksP.statistic), ksH=float(ksH.statistic), ksP_p=float(ksP.pvalue), ksH_p=float(ksH.pvalue), at_bound=bool(np.exp(xH[62]) / np.exp(xH[63]) > 0.99)))
    return pd.DataFrame(rows)
res = {}; md_sections = []; shortfalls = []
SN = ["00-08", "08-16", "16-24"]
for asset, pair in PAIRS.items():
    have = [d for d in days if os.path.exists(os.path.join(DATA, f"{pair}_{d}.csv.gz"))]
    if len(have) < len(days): shortfalls.append(f"{asset} ({pair}): {len(have)}/{len(days)} days present: missing {sorted(set(days) - set(have))}")
    if not have: continue
    o, meta = load_orders(DATA, pair, have); t = o.t.values; buys = o.t.values[o.s.values == 1]
    raw = pd.concat([pd.read_csv(os.path.join(DATA, f"{pair}_{d}.csv.gz"), usecols=["t"]) for d in have]).t.sort_values().values
    ss = sess(t); sb = sess(buys); sr = sess(raw); R = {}
    for name, mask in (("all day", None), *[(SN[k], k) for k in range(3)]):
        def sub(arr, sa): return arr if mask is None else arr[sa == mask]
        ta = sub(t, ss); tb = sub(buys, sb); tr_ = sub(raw, sr)
        if mask is None: lo, hi = t[0], t[-1]
        d_ = basic(ta); d_["fano60"] = fano(ta, ta[0], ta[-1]) if mask is None else float("nan")
        # session fano: use 60-s bins inside the session only
        if mask is not None:
            b = np.floor(ta / 60).astype(np.int64); u, c = np.unique(b, return_counts=True)
            allb = np.array([m for m in np.unique(np.floor(t / 60).astype(np.int64)) if ((m * 60) % 86400) // 28800 == mask]); cc = pd.Series(c, index=u).reindex(np.arange(allb.min(), allb.max() + 1)).fillna(0)
            cc = cc[[(((i * 60) % 86400) // 28800) == mask for i in cc.index]]; d_["fano60"] = float(cc.var(ddof=1) / cc.mean())
        d_["cv_buys"] = float(np.diff(tb).std(ddof=1) / np.diff(tb).mean()); d_["cv_raw_records"] = float(np.diff(tr_).std(ddof=1) / np.diff(tr_).mean()); d_["n_raw_records"] = int(len(tr_))
        R[name] = d_
    cw = clockwork(t); R["clockwork"] = {"all day": dict(windows=len(cw), a=float(cw.a.mean()), b=float(cw.b.mean()), a_or_b=float(cw.ab.mean()), **{}), **{SN[k]: dict(windows=int((cw.sess == k).sum()), a=float(cw[cw.sess == k].a.mean()), b=float(cw[cw.sess == k].b.mean()), a_or_b=float(cw[cw.sess == k].ab.mean())) for k in range(3)}}
    hw = hawkes_windows(t, t[0]); hw.to_csv(os.path.join(HERE, "data", f"hawkes_windows_{asset}.csv"), index=False)
    mid = t[0] + (t[-1] - t[0]) / 2; hw["half"] = np.where(hw.ws < mid, "first half", "second half")
    def hs(d): return dict(windows=len(d), n_hawkes_median=float(d.n_hawkes.median()), n_hawkes_iqr=[float(d.n_hawkes.quantile(.25)), float(d.n_hawkes.quantile(.75))], n_hardiman_median=float(d.n_hardiman.median()), share_n_hawkes_gt_0p5=float((d.n_hawkes > 0.5).mean()), share_at_bound=float(d.at_bound.mean()),
                           ks_poisson_median=float(d.ksP.median()), ks_hawkes_median=float(d.ksH.median()), share_ksP_reject5=float((d.ksP_p < 0.05).mean()), share_ksH_reject5=float((d.ksH_p < 0.05).mean()), share_hawkes_better_ks=float((d.ksH < d.ksP).mean()), median_daic=float(d.daic.median()), share_daic_gt0=float((d.daic > 0).mean()))
    R["hawkes"] = {"all": hs(hw), **{SN[k]: hs(hw[hw.sess == k]) for k in range(3) if (hw.sess == k).any()}, "first half": hs(hw[hw.half == "first half"]), "second half": hs(hw[hw.half == "second half"])}
    R["meta"] = dict(meta, days=have); res[asset] = R
now = dt.datetime.now().astimezone().isoformat()
def f3(x): return "not measured" if x is None or x != x else f"{x:.3f}"
md = ["# Results — BTC/ETH public-trade baseline: clockwork share + clock-aware Hawkes n (spec 2)", f"Run: {now}", "",
      "**Hypothesis (spec 2, diagnostic):** clockwork arrivals and a high Hawkes branching ratio n are common on liquid majors, so they are often benign and cannot by themselves flag manipulation.",
      "**Source:** `raw/research/2026-12-03-pulse-backtest-specs.md` spec 2; plan `test_plan.md` (sha256 in `../PREREG-LOG.md`).",
      f"**Data:** Kraken public trades `GET /0/public/Trades` XBTUSD and ETHUSD, window {START} to {END} UTC (locked). Shortfalls: {shortfalls or 'none'}. Trades sharing (timestamp, side) collapsed into one aggressor order before gap statistics (records→orders: " + "; ".join(f"{a} {r['meta']['raw_trades']}→{r['meta']['orders']}" for a, r in res.items()) + "). Coinbase and Binance.US feeds not pulled (volume/scope).",
      "**Venue:** Kraken spot public trades (flow data). **cost_model:** none (no returns scored). **Rerun:** `bash run.sh` (START/END env vars).", ""]
for asset, R in res.items():
    md += [f"## {asset}", "| session (UTC) | orders | CV (orders) | CV (buy orders) | CV (raw records) | Fano 60 s | metronome ±50 ms | metronome ±5% modal | modal gap s | phase ±2 s min / 5 min / 15 min (expected 6.7% / 1.3% / 0.4%) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k in ("all day", *SN):
        d = R[k]; md.append(f"| {k} | {d['n']} | {f3(d['cv'])} | {f3(d['cv_buys'])} | {f3(d['cv_raw_records'])} | {f3(d['fano60'])} | {f3(d['metro50ms'])} | {f3(d['metro5pct'])} | {f3(d['modal_gap_s'])} | {d['phase_min']:.3f} / {d['phase_5min']:.3f} / {d['phase_15min']:.3f} |")
    md += ["", "Clockwork share of rolling 15-min windows (advance 5 min): (a) CV<0.35 with >=30 orders, (b) >=25% of orders within ±2 s of a minute mark", "| session | windows | (a) | (b) | (a or b) |", "|---|---|---|---|---|"]
    for k in ("all day", *SN): c = R["clockwork"][k]; md.append(f"| {k} | {c['windows']} | {f3(c['a'])} | {f3(c['b'])} | {f3(c['a_or_b'])} |")
    md += ["", "Rolling 4-h clock-aware Hawkes (advance 1 h, >=200 events): n = alpha/beta; Hardiman n on the same windows; time-rescaling KS vs fitted Hawkes and vs clock-aware inhomogeneous Poisson", "| group | windows | n Hawkes median (IQR) | n Hardiman median | share n>0.5 | share at 0.99+ bound | KS stat Poisson / Hawkes (median) | KS reject@5% Poisson / Hawkes | Hawkes better KS | median ΔAIC (Poisson−Hawkes) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k, h in R["hawkes"].items(): md.append(f"| {k} | {h['windows']} | {h['n_hawkes_median']:.3f} ({h['n_hawkes_iqr'][0]:.3f}-{h['n_hawkes_iqr'][1]:.3f}) | {h['n_hardiman_median']:.3f} | {h['share_n_hawkes_gt_0p5']:.3f} | {h['share_at_bound']:.3f} | {h['ks_poisson_median']:.3f} / {h['ks_hawkes_median']:.3f} | {h['share_ksP_reject5']:.3f} / {h['share_ksH_reject5']:.3f} | {h['share_hawkes_better_ks']:.3f} | {h['median_daic']:.1f} |")
    md.append("")
md += ["## Reading", "Statistics only; no trading rule is scored and the spec has no pass/fail bar (descriptive). Spec failure conditions checked: every venue-asset row has CV, clock-phase, clockwork share and clock-aware n (see tables) unless a shortfall is listed above. The Hawkes baseline is clock-aware (60 minute-of-hour bins + session dummies); a weak ridge penalty (1e-3 × sum of squared deviations of the bin log-rates) is used for numerical stability (logged in deviations.md).", "", "**Verdict:** DESCRIPTIVE (no bar). Pending Overseer review."]
open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
A = res.get("ETH") or list(res.values())[0]
led = [dict(date=now[:16].replace("T", " "), test=f"Majors clockwork share + clock-aware Hawkes n (spec 2) {a}", folder="2026-12-03-pulse-majors-clockwork-hawkes", data_range=f"{START} to {END} Kraken", n=f"{r['meta']['orders']} orders; {r['hawkes']['all']['windows']} Hawkes windows",
            metrics=f"clockwork a|b {r['clockwork']['all day']['a_or_b']:.3f}; Hawkes n median {r['hawkes']['all']['n_hawkes_median']:.3f}; Hardiman {r['hawkes']['all']['n_hardiman_median']:.3f}", t_stat="n/a (descriptive)", verdict="DESCRIPTIVE (no bar) - pending Overseer") for a, r in res.items()]
run = dict(date=now, results=res, shortfalls=shortfalls, ledger=led, rerun="bash run.sh")
base = make_base("Descriptive: clockwork share and clock-aware exponential Hawkes branching ratio on Kraken BTC/ETH public trades", "experimental", "backtested", START, END, "Kraken spot public trades (flow data); no returns scored", "none (no returns scored)", 1, "DESCRIPTIVE", [], classification_verdict="descriptive (spec has no pass/fail bar)", dsr_pbo_reason="descriptive diagnostic; no strategy return series", shortfalls=shortfalls)
append_results_json(os.path.join(HERE, "results.json"), base, run); print("\n".join(md[:60]))
