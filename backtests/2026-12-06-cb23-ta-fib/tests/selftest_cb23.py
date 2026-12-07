"""CB-23 synthetic self-test (no real price read): simulator mechanics and truncation invariance (no lookahead)."""
import sys, json, hashlib; sys.path.insert(0, "<brain-root>/backtests/2026-12-06-cb23-ta-fib/code")
import numpy as np, cb23_ind as I, cb23_sets as X
res = []
def ck(name, cond): res.append((name, bool(cond))); print(("PASS " if cond else "FAIL ") + name)
n = 10; o = np.full(n, 100.0); h = np.full(n, 101.0); l = np.full(n, 99.0); c = np.full(n, 100.0)
z = np.zeros(n, bool); nanv = np.full(n, np.nan); zero = np.zeros(n)
def run(sig, S=nanv, T=nanv, rm=0.0, tc=0, x=z, i0=0, rr=(0.0, 0.0), SD=zero, oo=o, hh=h, ll=l):
    return I.sim_market(oo, hh, ll, c, sig, S, T, rm, tc, x, i0, rr[0], rr[1], SD)
s = z.copy(); s[2] = True
r = run(s, tc=3); ck("S1 entry at next open, time exit at open after 3 bars", len(r) == 1 and r[0, 1] == 3 and r[0, 2] == 6 and r[0, 5] == 3)
S = nanv.copy(); S[2] = 99.5; r = run(s, S=S); ck("S2 intrabar stop at level", r[0, 2] == 3 and r[0, 4] == 99.5 and r[0, 5] == 1)
ll2 = l.copy(); ll2[5] = 90; oo2 = o.copy(); oo2[5] = 95; S[2] = 98.0; r = run(s, S=S, oo=oo2, ll=ll2); ck("S3 gap below stop exits at open", r[0, 2] == 5 and r[0, 4] == 95)
T = nanv.copy(); T[2] = 100.5; S[2] = 99.5; r = run(s, S=S, T=T); ck("S4 stop before target in the same bar", r[0, 5] == 1)
S[2] = 100.0; r = run(s, S=S); ck("S5 fill at or below the stop is skipped", len(r) == 0)
x = z.copy(); x[4] = True; r = run(s, x=x); ck("S6 signal exit at next open", r[0, 2] == 5 and r[0, 5] == 4)
r = run(s, i0=4); ck("S7 no entry before i0", len(r) == 0)
SD = zero.copy(); SD[2] = 0.5; r = run(s, SD=SD); ck("S8 stop distance from the fill", r[0, 4] == 99.5)
r = run(s); ck("S9 open trade at data end is censored", r[0, 2] == -1 and r[0, 5] == 9)
# truncation invariance on a synthetic series for every set default and Fibonacci
def synth(nn, coin, seed):
    rg = np.random.default_rng(seed); lc = np.cumsum(rg.normal(0, 0.035, nn)) + np.log(1000); cc = np.exp(lc)
    oo = np.r_[cc[0], cc[:-1]] * np.exp(rg.normal(0, 0.003, nn)); hh = np.maximum(oo, cc) * np.exp(np.abs(rg.normal(0, 0.02, nn)))
    lw = np.minimum(oo, cc) * np.exp(-np.abs(rg.normal(0, 0.02, nn)))
    return dict(ts=(1437350400 + 86400 * np.arange(nn)).astype(np.int64), o=oo, h=hh, l=lw, c=cc, v=np.exp(rg.normal(10, 0.5, nn)), ph=np.zeros(nn, bool), coin=coin, cs=0.008, rt=0.016)
for seed in (1, 2, 3):
    d = synth(3087, "BTC", seed)
    for nm, f in [("TL", lambda q: X.tl_trades(q, X.TL_DEFAULT)), ("TL3", lambda q: X.tl_trades(q, dict(X.TL_DEFAULT, touches=3, tol=0.5))),
                  ("TLb", lambda q: X.tl_trades(q, dict(arm="bounce", k=5, src="hl", touches=3, tol=0.5, m=None, confirm=None, exit="2R", scale="log"))),
                  ("CH", lambda q: X.ch_trades(q, X.CH_DEFAULT)), ("WT", lambda q: X.wt_trades(q, X.WT_DEFAULT)), ("VR", lambda q: X.vr_trades(q, X.VR_DEFAULT)),
                  ("FA", X.fib_a_trades), ("GP", X.fib_gp_trades)]:
        X._tl_cache.clear(); full = f(d)
        for cut in (2000, 2600):
            dt = {k: (v[:cut] if isinstance(v, np.ndarray) else v) for k, v in d.items()}; X._tl_cache.clear(); tr = f(dt)
            a = full[(full[:, 2] >= 0) & (full[:, 2] < cut - 1)]; b = tr[(tr[:, 2] >= 0) & (tr[:, 2] < cut - 1)]
            ck(f"L-{nm}-seed{seed}-cut{cut} truncation invariance", len(a) == len(b) and np.allclose(a, b))
    X._tl_cache.clear(); X._dow_cache.clear()
    dd = {"BTC": d, "ETH": synth(3087, "ETH", seed + 10)}
    full = X.dow_trades_both(dd, X.DOW_DEFAULT)
    dt = {cn: {k: (v[:2400] if isinstance(v, np.ndarray) else v) for k, v in q.items()} for cn, q in dd.items()}; X._dow_cache.clear()
    tr = X.dow_trades_both(dt, X.DOW_DEFAULT); X._dow_cache.clear()
    for cn in ("BTC", "ETH"):
        a = full[cn][0]; a = a[(a[:, 2] >= 0) & (a[:, 2] < 2399)]; b = tr[cn][0]; b = b[(b[:, 2] >= 0) & (b[:, 2] < 2399)]
        ck(f"L-DOW-{cn}-seed{seed} truncation invariance", len(a) == len(b) and np.allclose(a, b))
print(sum(p for _, p in res), "of", len(res), "PASS")
json.dump(dict(n=len(res), passed=sum(p for _, p in res), checks=res), open("<brain-root>/backtests/2026-12-06-cb23-ta-fib/tests/selftest-cb23-results.json", "w"), indent=1)
