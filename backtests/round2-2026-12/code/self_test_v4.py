"""Amendment 4 SYNTHETIC self-test addendum. Imports round2_v4 first, re-runs the locked self_test.py checks under the Amendment-4 configuration (except T7, whose split constant is Amendment 3's),
and adds V-tests for the Amendment-4 changes. SYNTHETIC DATA ONLY (the ten-year snapshot is never opened here).
Usage: python self_test_v4.py <part> [draws]   parts: v4 | engine | rest | Wp | Wn | Ws | Pp | Pn | Ps   -> ../selftest-v4-part-<part>.json"""
import sys, json, time, importlib.util
from pathlib import Path
import round2_v4 as R4
import numpy as np, pandas as pd
import common_v2 as C, engine as E, variants as V, controls as K, pipeline as PL, synthetic as SY, signals as S
import self_test as T
check = T.check
_sl = PL.slices
def _slices_alias(tr, end_excl=None):
    o = _sl(tr, end_excl); o["2022_onward"] = o["2022_2027"]; return o      # test-only alias: the locked T15 check uses the Amendment-3 key name
PL.slices = _slices_alias

def v_window():
    check("V1 window start 2017-01-01 00:00 MST = 07:00 UTC", C.WINDOW_START == 1483254000 and pd.Timestamp(C.WINDOW_START, unit="s", tz="America/Denver").strftime("%Y-%m-%d %H:%M") == "2017-01-01 00:00", pd.Timestamp(C.WINDOW_START, unit="s", tz="UTC").isoformat())
    x = C.WINDOW_START + 0.7 * (C.CAP_END - C.WINDOW_START)
    check("V1 70% of capped span = 2024-01-01 16:36 UTC; nearest hour = SPLIT 2024-01-01 17:00 UTC (10:00 MST)", x == 1704126960.0 and round(x / 3600) * 3600 == C.SPLIT == 1704128400 and pd.Timestamp(C.SPLIT, unit="s", tz="America/Denver").strftime("%H:%M") == "10:00", f"70%={pd.Timestamp(x, unit='s', tz='UTC')} split={pd.Timestamp(C.SPLIT, unit='s', tz='UTC')}")
    check("V1 END_EXCL 2026-12-04 07:00 UTC (end of Denver day 2026-12-03); block_bounds", C.END_EXCL == 1796367600 and E.block_bounds("holdout") == (1704128400, 1796367600), E.block_bounds("holdout"))
    for tf, bar in (("1h", 3600), ("4h", 14400), ("1d", 86400)):
        ts = np.arange((C.SPLIT // bar) * bar - 6 * bar, (C.SPLIT // bar) * bar + 6 * bar, bar); df = pd.DataFrame(dict(o=1.0, h=1.0, l=1.0, c=1.0, v=1.0), index=ts)
        a = C.block_slice(df, 0, "train"); b = C.block_slice(df, 0, "holdout"); cl = ts + bar
        ok = (cl[a] < C.SPLIT).all() and (cl[b] >= C.SPLIT).all() and len(a) + len(b) == len(ts) and len(np.intersect1d(a, b)) == 0
        check(f"V1 mask at 17:00 UTC split, {tf} bars: close<split -> A, close>=split -> B, none lost", ok, f"last A close={pd.Timestamp(cl[a].max(), unit='s', tz='UTC')} first B close={pd.Timestamp(cl[b].min(), unit='s', tz='UTC')}")
    ts = np.arange(C.WINDOW_START, C.END_EXCL, 3600); df = pd.DataFrame(dict(o=1.0, h=1.0, l=1.0, c=1.0, v=1.0), index=ts)
    a = C.block_slice(df, 0, "train"); b = C.block_slice(df, 0, "holdout")
    check("V1 full-range 1h mask disjoint and complete", len(a) + len(b) == len(ts) and len(np.intersect1d(a, b)) == 0, f"|A|={len(a)} h ({len(a)/24:.2f} d) |B|={len(b)} h ({len(b)/24:.2f} d)")

def v_placebo():
    g = np.random.default_rng(1); r = np.array([K.phi_placebo_rho(g) for _ in range(100000)])
    lo, hi = R4.EXCL; ins = ((r >= lo) & (r <= hi)).sum()
    check("V2 W placebo: 100,000 draws, none in [phi*0.97/1.03, phi*1.03/0.97]; none flags ratio 1.60", ins == 0 and not ((np.abs(1.6 - r) / r) <= 0.03).any() and r.min() >= 1.3 and r.max() <= 2.0, f"band=[{lo:.5f},{hi:.5f}] in band={ins} min={r.min():.4f} max={r.max():.4f}")

def v_fib_segments():
    spec = importlib.util.spec_from_file_location("variants_locked", str(Path(__file__).with_name("variants.py"))); VL = importlib.util.module_from_spec(spec); spec.loader.exec_module(VL)
    mk = SY.make_market(61, coins=("BTC", "ETH"))
    same = all(VL.f_setups(mk, tf)[c][2] == R4.f_setups(SY.make_market(61, coins=("BTC", "ETH")), tf)[c][2] for tf in ("4h", "1d") for c in ("BTC", "ETH"))
    check("V3 F per-segment zigzag == locked f_setups on gap-free data (4h, 1d, 2 coins)", same, "identical leg lists")
    mk = SY.make_market(62, coins=("BTC",)); h = mk.h1["BTC"]; cut = (h.ts >= 1577836800) & (h.ts < 1577836800 + 400 * 86400)
    d1 = mk.d1["BTC"]; mk2f = lambda: E.Market({"BTC": h[~cut].reset_index(drop=True)}, {"BTC": d1[~((d1.ts >= 1577836800) & (d1.ts < 1577836800 + 400 * 86400))].reset_index(drop=True)})   # fresh Market per call (cache)
    mk2 = mk2f()
    bad = 0; n = 0
    for tf in ("4h", "1d"):
        df = mk2.native("BTC", tf); nanpos = np.flatnonzero(np.isnan(df.c.values))
        for g in R4.f_setups(mk2f(), tf)["BTC"][2]:
            n += 1; bad += int(((nanpos > g["ia"]) & (nanpos < g["conf"])).any())
        old = VL.f_setups(mk2f(), tf)["BTC"][2]; span_old = sum(int(((nanpos > g["ia"]) & (nanpos < g["conf"])).any()) for g in old)
        check(f"V3 F legs never span a 400-day gap ({tf}); locked version spans it {span_old} time(s)", bad == 0, f"legs={n} spanning={bad}; locked spanning={span_old}")

def v_fib_gap_crafted():
    """deterministic: down-trend to 50, 100-day gap, then 80 -> 120 -> 90. The locked zigzag (state kept across the gap) joins the pre-gap low to the post-gap high; the per-segment version must not."""
    spec = importlib.util.spec_from_file_location("variants_locked2", str(Path(__file__).with_name("variants.py"))); VL = importlib.util.module_from_spec(spec); spec.loader.exec_module(VL)
    g = np.random.default_rng(5); t0 = 1514764800                     # 2018-01-01 UTC
    p1 = np.linspace(100, 50, 1200) * np.exp(g.normal(0, 0.002, 1200)); p2 = np.concatenate([np.linspace(80, 120, 600), np.linspace(120, 90, 400)]) * np.exp(g.normal(0, 0.002, 1000))
    def frame(p, ts0):
        ts = ts0 + 3600 * np.arange(len(p)); o = np.concatenate([[p[0]], p[:-1]])
        return pd.DataFrame(dict(ts=ts, o=o, h=np.maximum(o, p) * 1.001, l=np.minimum(o, p) * 0.999, c=p, v=1000.0))
    h1 = pd.concat([frame(p1, t0), frame(p2, t0 + 3600 * 1200 + 100 * 86400)], ignore_index=True)
    mkf = lambda: E.Market({"BTC": h1.copy()}, {"BTC": pd.DataFrame(dict(ts=[t0], o=[1.0], h=[1.0], l=[1.0], c=[1.0], v=[1.0]))})   # fresh Market per call: f_setups caches on the Market object
    mk = mkf(); df = mk.native("BTC", "4h"); nanpos = np.flatnonzero(np.isnan(df.c.values))
    span = lambda legs: sum(int(((nanpos > x["ia"]) & (nanpos < x["conf"])).any()) for x in legs)
    old = VL.f_setups(mkf(), "4h")["BTC"][2]; new = R4.f_setups(mkf(), "4h")["BTC"][2]
    check("V3b crafted gap: locked zigzag joins pre-gap low to post-gap high; Amendment-4 per-segment zigzag does not", span(old) >= 1 and span(new) == 0, f"locked legs={len(old)} spanning={span(old)} (A={[round(x['A'],2) for x in old]}); v4 legs={len(new)} spanning={span(new)}")

def v_slices():
    tr = pd.DataFrame(dict(fill_t=[1641020399, 1641020400, 1767250799, 1767250800, C.END_EXCL - 1], ret_on_eq=[0.1, 0.2, 0.3, 0.4, 0.5], scored=[True] * 5))
    s = R4.slices(tr); check("V4 slices: 2022-01-01 00:00 MST and 2026-01-01 00:00 MST boundaries (>=)", s["full"]["n"] == 5 and s["2022_2027"]["n"] == 4 and s["2026_only"]["n"] == 2, s)

if __name__ == "__main__":
    part = sys.argv[1]; draws = int(sys.argv[2]) if len(sys.argv) > 2 else 200; t = time.time()
    if part == "v4": v_window(); v_placebo(); v_fib_segments(); v_fib_gap_crafted(); v_slices()
    elif part == "engine": T.t1_costs(); T.t2_exits(); T.t3_cap(); T.t4_daily_stop(); T.t5_sizing(); T.t9_stats(); T.t12_fib(); T.tparity_phi(); T.t16_veto()
    else: getattr(T, "part_" + part)(draws)
    json.dump(T.OUT, open(Path(__file__).resolve().parent.parent / f"selftest-v4-part-{part}.json", "w"), indent=1, default=str)
    print(f"v4 part {part} done in {time.time()-t:.0f}s: {sum(o['ok'] for o in T.OUT)}/{len(T.OUT)} PASS", flush=True)
