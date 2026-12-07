"""PULSE SET synthetic self-test (PREREG section 10). NO real prices: random-walk markets on the real calendar with planted structure.
Usage: nice -n 19 python selftest.py [quick]   -> ../selftest-results.json (full run only)"""
import sys, os, json, time, tempfile, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import pulse_engine as P
import numpy as np, pandas as pd
import synthetic as SY            # round-2 (locked) helper: _frames only
import pulse_signals as PS
E, C, ST = P.E, P.C, P.ST
HR = 3600; S0 = 1483228800; S1 = S0 + 913 * 86400          # 2017-01-01 .. 2019-07-03 UTC (all Block A)
COINS = ("BTC", "ETH", "SOL", "XRP")
DRAWS = 200
RES = []; T_START = time.time()

def check(name, ok, detail=""):
    RES.append(dict(test=name, ok=bool(ok), detail=str(detail))); print(("PASS " if ok else "FAIL ") + name + (" | " + str(detail) if str(detail) else ""), flush=True)

def make_coin(seed, kind=None, drift=0.0, hours=16, tf="4h"):
    g = np.random.default_rng(seed); ts = np.arange(S0, S1, HR, dtype=np.int64); n = len(ts); sig = 0.004
    r = g.normal(0, sig, n); vol = np.exp(g.normal(0, 0.3, n)) * 1000.0; sc = np.ones(n)
    nb = n // 4; tks = g.normal(0, 0.1, nb); events = []
    if kind:
        if tf == "4h":
            b = 70
            while b < nb - 20: events.append(b); b += int(g.integers(70, 110))
        else:
            d = 40
            while d < n // 24 - 5: events.append(d); d += int(g.integers(35, 50))
    for e in events:
        if tf == "4h":
            i = e * 4
            if kind == "VS": r[i:i + 4] = g.normal(0, 1e-5, 4); vol[i:i + 4] *= 8.0
            elif kind == "QL": r[i - 24:i] *= 0.35; sc[i - 24:i] = 0.35; vol[i - 24:i] *= 0.4; r[i:i + 4] = 0.006; vol[i:i + 4] *= 4.0
            elif kind == "DV": r[i:i + 4] = -0.012; vol[i:i + 4] *= 0.3
            elif kind == "TK": tks[e] = 0.7
            if kind == "DV": r[i + 4:i + 4 + 24] += 1.5 * drift      # DV: the planted -4.8% bar widens ATR14, so the planted rebound is larger (harness choice, disclosed)
            else: r[i + 4:i + 4 + hours] += drift
        else:
            i = e * 24
            if kind == "VS": r[i:i + 24] = g.normal(0, 1e-5, 24); vol[i:i + 24] *= 8.0
            elif kind == "QL": r[i - 120:i] *= 0.35; sc[i - 120:i] = 0.35; vol[i - 120:i] *= 0.4; r[i:i + 24] = 0.003; vol[i:i + 24] *= 4.0
            elif kind == "DV": r[i:i + 24] = -0.004; vol[i:i + 24] *= 0.3
            elif kind == "TK": tks[e * 6:e * 6 + 6] = 0.7
            r[i + 24:i + 24 + 3 * hours] += drift
    lc = np.log(30000.0) + np.cumsum(r); c = np.exp(lc); o = np.r_[c[0], c[:-1]]
    wick = np.abs(g.normal(0, sig * 0.6, (2, n))) * sc
    h = np.maximum(o, c) * np.exp(wick[0]); l = np.minimum(o, c) * np.exp(-wick[1])
    h1, d1 = SY._frames(c, h, l, o, vol, ts)
    B = S0 + 14400 * (np.arange(nb) + 1)
    tk = pd.DataFrame(dict(B=B, taker_buy_base=(1 + tks) * 50.0, taker_sell_base=(1 - tks) * 50.0, tks=tks, valid=np.ones(nb, bool)))
    return h1, d1, tk

def market(kind=None, drift=0.0, seed=1, tf="4h", perturb_after=None):
    h1, d1, tk = {}, {}, {}
    for k, c in enumerate(COINS):
        a, b, t = make_coin(seed * 100 + k, kind, drift, tf=tf)
        if perturb_after is not None:
            g = np.random.default_rng(999 + k); m = (a.ts >= perturb_after).values
            f = np.exp(np.cumsum(g.normal(0, 0.02, m.sum())))
            for col in "ohlc": a.loc[m, col] = a.loc[m, col].values * f
            a.loc[m, "v"] = a.loc[m, "v"].values * np.exp(g.normal(0, 1, m.sum()))
            day = (a.ts // 86400) * 86400; gg = a.groupby(day)
            b = pd.DataFrame(dict(ts=gg.ts.first().index.values, o=gg.o.first().values, h=gg.h.max().values, l=gg.l.min().values, c=gg.c.last().values, v=gg.v.sum().values))
            mt = (t.B > perturb_after).values; t.loc[mt, "tks"] = g.normal(0, 0.5, mt.sum()); t.loc[mt, "valid"] = g.random(mt.sum()) > 0.3
        h1[c], d1[c], tk[c] = a, b, t
    m = E.Market(h1, d1); m.taker = tk; return m

COST = P.PulseCost({"BTC": 0.0004, "ETH": 0.0003, "SOL": 0.0005, "XRP": 0.0006})

def t_sig_set(m, name, upto=None):
    return sorted((s.coin, s.t_sig) for s in P.signals(m, name) if upto is None or s.t_sig <= upto)

def brute(m, name, coin, t):
    kind, tf = name.split("-"); df = m.native(coin, tf); o, h, l, c, v = (df[k].values for k in "ohlcv"); L = PS.L[tf]
    rng = h - l; atr = C.atr_wilder(h, l, c, 14)
    def medw(x, a, b):
        if a < 0: return None
        w = [x[j] for j in range(a, b + 1)]
        return None if any(np.isnan(w)) else float(np.median(w))
    if kind == "VS":
        bv = medw(v, t - L, t - 1)
        if bv is None or bv <= 0 or t < 1 or np.isnan(atr[t - 1]): return None
        return bool(v[t] >= 5.0 * bv and abs(c[t] - c[t - 1]) <= 0.5 * atr[t - 1])
    if kind == "QL":
        q = PS.Q[tf]; bv = medw(v, t - q - L, t - q - 1); br = medw(rng, t - q - L, t - q - 1); qv = medw(v, t - q, t - 1); qr = medw(rng, t - q, t - 1)
        if None in (bv, br, qv, qr) or bv <= 0 or br <= 0: return None
        qh = max(h[t - q:t]); return bool(qv <= 0.6 * bv and qr <= 0.75 * br and v[t] >= 2.5 * bv and rng[t] >= 1.5 * br and c[t] > o[t] and c[t] > qh)
    if kind == "DV":
        bv = medw(v, t - L, t - 1)
        if bv is None or bv <= 0: return None
        w = list(l[t - L:t]); mnv = min(w); j = [j for j in range(t - L, t) if l[j] == mnv][-1]
        return bool(l[t] < mnv and v[t] <= 1.0 * bv and v[t] < v[j])
    if kind == "TK":
        x = P.tks_aligned(m, coin, tf, df)
        if t - L < 0: return None
        w = x[t - L:t]
        if np.isnan(w).any() or np.isnan(x[t]): return None
        sd = np.std(w, ddof=1)
        if sd <= 0: return None
        return bool((x[t] - np.mean(w)) / sd >= 2.0 and x[t] > 0)

def vec_flag(m, name, coin, t):
    kind, tf = name.split("-"); df = m.native(coin, tf); o, h, l, c, v = (df[k].values.astype(float) for k in "ohlcv")
    atr = C.atr_wilder(h, l, c, 14)
    if kind == "VS": f, comp = PS.volspike(o, h, l, c, v, atr, tf)
    elif kind == "QL": f, comp = PS.quietloud(o, h, l, c, v, tf)
    elif kind == "DV": f, comp = PS.diverge(o, h, l, c, v, tf)
    else: f, comp, _ = PS.taker(P.tks_aligned(m, coin, tf, df), c, tf)
    return bool(f[t]) if comp[t] else None

def t_brute():
    for kind in ("VS", "QL", "DV", "TK"):
        for tf in ("4h", "1d"):
            name = f"{kind}-{tf}"; m = market(kind, 0.0, seed=7, tf=tf); g = np.random.default_rng(5); bad = 0; tot = 0; pos = 0
            for coin in COINS[:2]:
                n = len(m.native(coin, tf)); ev = list(P.features(m, name)[coin][3])
                for t in list(g.integers(0, n, 150)) + ev[:30]:
                    a, b = brute(m, name, coin, int(t)), vec_flag(m, name, coin, int(t)); tot += 1; pos += bool(b)
                    bad += (a != b)
            check(f"brute-force flag == vectorised flag [{name}]", bad == 0 and pos > 0, f"{tot} bars, {pos} flagged, mismatches {bad}")

def t_lookahead():
    T = S0 + 500 * 86400
    for kind in ("VS", "QL", "DV", "TK"):
        for tf in ("4h", "1d"):
            name = f"{kind}-{tf}"; m0 = market(kind, 0.003, seed=3, tf=tf); m1 = market(kind, 0.003, seed=3, tf=tf, perturb_after=T)
            a, b = t_sig_set(m0, name, T), t_sig_set(m1, name, T)
            changed = t_sig_set(m0, name) != t_sig_set(m1, name)
            check(f"no lookahead: perturbing every bar/sample after T leaves signals due <= T unchanged [{name}]", a == b and len(a) > 0 and changed, f"{len(a)} signals <= T; later signals changed={changed}")
    m = market("VS", 0.003, seed=3); s = P.signals(m, "VS-4h"); R = E.run_book(m, s, C.TRAIN_START, S1, "pf", COST)
    d = R.trades_df(); due = {}
    for x in s: due.setdefault(x.coin, []).append(x.t_sig)
    ok = len(d) > 0 and all(any(0 <= r.fill_t - ts < 6 * HR for ts in due[r.coin]) for r in d.itertuples())
    check("fills happen at or after the signal bar close (next 1h open)", ok, f"{len(d)} trades")

def t_planted():
    timing = []
    for name, kind, tf in (("VS-4h", "VS", "4h"), ("QL-4h", "QL", "4h"), ("DV-4h", "DV", "4h"), ("TK-4h", "TK", "4h"), ("VS-1d", "VS", "1d"), ("QL-1d", "QL", "1d"), ("DV-1d", "DV", "1d"), ("TK-1d", "TK", "1d")):
        for drift, lab in ((0.003, "PLANTED"), (0.0, "NULL")):
            m = market(kind, drift, seed=11, tf=tf); t0 = time.time()
            r = P.run_variant(m, name, "train", COST, draws=DRAWS); el = time.time() - t0
            pf = r["rows"]["pf"]; cp = r["ctrl_ps"]; timing.append(dict(variant=name, kind=lab, seconds=el, books=3 * DRAWS + 8, n=pf["n"]))
            det = f"n {pf['n']}, mean pf {pf['mean']}, cluster t {pf['t']}, C1 {cp['C1']:.4f} C2 {cp['C2']:.4f} C3 {cp['C3']:.4f}, {el:.1f}s"
            if lab == "PLANTED": check(f"planted effect detected [{name}]: all controls p<=0.05 and mean>0", pf["n"] > 0 and (pf["mean"] or 0) > 0 and all(v <= 0.05 for v in cp.values()), det)
            else: check(f"null (same patterns, no drift) does NOT pass G5 [{name}]", not all(v <= 0.05 for v in cp.values()), det)
    return timing

def t_taker():
    import taker_data as T
    import urllib.request
    class F:
        def __init__(s, b): s.b = b
        def read(s): return s.b
        def __enter__(s): return s
        def __exit__(s, *a): return False
    payload = json.dumps([{"trade_id": 5, "side": "sell", "size": "2.0", "price": "1", "time": "2020-01-01T00:00:01Z"},
                          {"trade_id": 4, "side": "buy", "size": "1.0", "price": "1", "time": "2020-01-01T00:00:00Z"}]).encode()
    orig = urllib.request.urlopen; sp = T.SPACING; urllib.request.urlopen = lambda *a, **k: F(payload); T.SPACING = 0
    try: pg = T.Client().page("BTC-USD")
    finally: urllib.request.urlopen = orig; T.SPACING = sp
    check("Coinbase side mapping: side 'sell' (maker sell) -> taker BUY (+1); 'buy' -> taker SELL (-1)", pg[0][3] == 1 and pg[1][3] == -1, pg)
    B = np.array([86400 + 14400 * j for j in range(1, 13)]); buy = np.ones(12) * 3; sell = np.ones(12); valid = np.ones(12, bool); valid[8] = False
    out = PS.tks_1d_from_samples(B, buy, sell, valid, np.array([86400, 2 * 86400]))
    check("1d TKS = volume-weighted aggregate of the day's 6 samples; any invalid sample -> NaN", abs(out[0] - 0.5) < 1e-12 and np.isnan(out[1]), out)
    m = market("TK", 0.0, seed=2); m.taker["BTC"].loc[100, "valid"] = False
    x = P.tks_aligned(m, "BTC", "4h", m.native("BTC", "4h")); check("invalid TKS1000 sample -> NaN bar (breaks the z window)", np.isnan(x[100]) and not np.isnan(x[101]))
    m2 = market("TK", 0.0, seed=2); m2.taker = {}
    r = P.run_variant(m2, "TK-4h", "train", COST, draws=5); check("taker data absent -> TK NOT MEASURED with p = 1", r.get("status", "").startswith("NOT MEASURED") and r["p_primary"] == 1.0)
    # validity rule used by fetch_taker.finalize: n == 1000 and newest trade inside the closing 4h bar
    d = pd.DataFrame(dict(B=[14400 * 10] * 3, n=[1000, 999, 1000], t_last=[14400 * 10 - 5, 14400 * 10 - 5, 14400 * 9 - 1]))
    v = ((d.n == 1000) & (d.t_last >= d.B - 14400)).tolist(); check("TKS1000 validity: 1,000 trades and newest trade inside the closing bar", v == [True, False, False], v)

def t_family():
    adj = ST.holm([0.001, 0.02, 0.04, 1, 1, 1, 1, 1], 8)
    check("Holm m=8: [0.001,0.02,0.04,...] -> [0.008,0.14,0.24,...]", np.allclose(adj[:3], [0.008, 0.14, 0.24]), adj[:3])
    m = market("VS", 0.0, seed=4)
    for c in COINS: m.taker[c]["tks"] = 0.0
    r = P.run_variant(m, "TK-4h", "train", COST, draws=5)
    check("zero-trade variant -> primary p = 1", r["rows"]["pf"]["n"] == 0 and r["p_primary"] == 1.0, f"n {r['rows']['pf']['n']}")
    m = market("VS", 0.003, seed=4); res = {n: P.run_variant(m, n, "train", COST, draws=20) for n in ("VS-4h", "DV-4h")}
    fam = P.family(res, "train")
    check("family: m stays 8 with missing variants (reserved p = 1); gates G1-G7 and verdict lines carry label, survivorship tag, Block A note",
          fam["holm_m"] == 8 and len(fam["not_measured_series"]) == 6 and all("gates" in res[n] and P.SURV in res[n]["verdict_line"] and "SCREEN" in res[n]["verdict_line"] and P.BLOCKA_NOTE in res[n]["verdict_line"] for n in res),
          res["VS-4h"]["verdict_line"][:200])
    check("verdict text never says 'confirmed'", all("confirmed" not in res[n]["verdict_line"].lower() for n in res))
    check("holdout uses the same gates incl. G2 cluster t>3, labelled INFORMATION-ONLY", "G2_cluster_t>3" in res["VS-4h"]["gates"] and "INFORMATION-ONLY" in P.LABEL["holdout"])
    ok = all(COST.rt(c, "pf") >= 0.016 and abs(COST.rt(c, "pf2x") - 2 * COST.rt(c, "pf")) < 1e-15 for c in COINS + ("APT",))
    check("team cost floor: PASS/FAIL >= max(0.70% RT, 2 x 0.80% Kraken taker + spread); 2x row = 2 x PASS/FAIL; lower-bound coin flagged", ok and COST.lower_bound("APT"), {c: COST.rt(c, 'pf') for c in COINS})
    ok_bus = all(abs(COST.rt(c, "bus_tt") - (0.0004 + COST.meas.get(c, 0.0))) < 1e-15 and abs(COST.rt(c, "bus_tt_2x") - 2 * COST.rt(c, "bus_tt")) < 1e-15 for c in COINS + ("APT",))
    check("BUS_TT = 2 x 0.02% + measured Kraken RT; BUS_TT_2X = 2 x BUS_TT; unmeasured coin is 0.0004 lower bound; pf unchanged",
          ok_bus and abs(COST.rt("APT", "bus_tt") - 0.0004) < 1e-15 and abs(COST.rt("BTC", "pf") - max(0.016 + 0.0004, 0.007)) < 1e-15,
          {c: COST.rt(c, "bus_tt") for c in list(COINS) + ["APT"]})

def t_guard():
    import run_pulse as RP
    ps, hs = "a" * 12 + "b" * 52, "c" * 64
    lock = f"| 2026-12-05 00:00 MST | pulse-set CODE LOCK | x | {hs} | y |"
    o3 = f"| t | pulse-set clearance: CLEARED by Overseer 3 | r | {ps} | |"
    sa = f"| t | pulse-set clearance: CLEARED by Lead Brain | r | {ps} | |"
    both = f"| t | pulse-set clearance: CLEARED by Overseer 3 and Lead Brain | r | {ps} | |"
    cases = {"zero rows": ("", False), "lock row only": (lock, False), "one combined row": (lock + "\n" + both, False), "Overseer 3 only": (lock + "\n" + o3, False),
             "Lead Brain only": (lock + "\n" + sa, False), "both rows BEFORE lock": (o3 + "\n" + sa + "\n" + lock, False),
             "NOT CLEARED row": (lock + "\n" + o3.replace("CLEARED", "NOT CLEARED") + "\n" + sa, False),
             "wrong prereg sha": (lock + "\n" + o3.replace(ps, "d" * 64) + "\n" + sa, False), "two distinct rows after lock": (lock + "\n" + o3 + "\n" + sa, True)}
    for k, (txt, want) in cases.items():
        ok, why = RP.two_keys(txt, ps, hs); check(f"guard two_keys [{k}] -> {'ACCEPT' if want else 'REFUSE'}", ok == want, why)
    p = subprocess.run([sys.executable, str(HERE / "run_pulse.py"), "train"], capture_output=True, text=True)
    check("real driver refuses now (no CODE LOCK / CLEARED rows) and writes nothing", p.returncode != 0 and "REFUSED" in (p.stderr + p.stdout) and not (HERE.parent / "results-train.json").exists(), (p.stderr + p.stdout).strip()[:200])
    tmp = Path(tempfile.mkdtemp()); RP0 = RP.BASE; g0 = RP.guard
    try:
        RP.BASE = tmp; RP.guard = lambda: False
        try: RP.main("holdout"); r1 = False
        except SystemExit as e: r1 = "train run must be saved" in str(e)
        (tmp / "results-train.json").write_text("{}"); (tmp / "results-holdout.LOCK").write_text("started")
        try: RP.main("holdout"); r2 = False
        except SystemExit as e: r2 = "single-run" in str(e)
        check("holdout refuses before a saved train run, and refuses a second run (LOCK)", r1 and r2)
    finally: RP.BASE = RP0; RP.guard = g0

if __name__ == "__main__":
    quick = len(sys.argv) > 1 and sys.argv[1] == "quick"
    if quick: DRAWS = 40
    t_guard(); t_family(); t_taker(); t_brute(); t_lookahead(); timing = t_planted()
    out = dict(n=len(RES), passed=sum(r["ok"] for r in RES), failed=[r["test"] for r in RES if not r["ok"]], draws=DRAWS, seconds=time.time() - T_START, timing=timing, results=RES)
    if not quick: json.dump(out, open(HERE.parent / "selftest-results.json", "w"), indent=1)
    print(f"SELFTEST {out['passed']}/{out['n']} PASS; failed: {out['failed']}; {out['seconds']:.0f}s")
