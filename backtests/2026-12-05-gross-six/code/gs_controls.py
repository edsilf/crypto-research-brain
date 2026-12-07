"""GROSS-SIX controls (PREREG section 5): C3 lump-sum buy-and-hold (lookback ten-year/bh10.book), M1 / M2 (lookback dca/engine buys_M1 / buys_M2
+ _simulate_with_marks) and the WEEKLY-DOW best weekly / best biweekly day read from a hand-off JSON at run time and simulated with the same DCA
engine. $1,000 per asset per window; assets BTC, ETH, SOL, basket (1/3 each from the SOL start), basket_btceth (1/2 each). Cost rows through the
(wrapped) lookback.rt_frac. Per-buy rows: entry = buy fill (open of the scheduled 1h bar), exit = the end sale (close of the last 1h bar closing <= end)."""
import json, math
from datetime import datetime, timedelta
from pathlib import Path
import numpy as np
import gs_common as GC, gs_lb as LB
ASSETS = ("BTC", "ETH", "SOL", "basket", "basket_btceth")
SYMS = {"basket": ("BTC", "ETH", "SOL"), "basket_btceth": ("BTC", "ETH")}
DOW = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
def syms(a): return SYMS.get(a, (a,))

class Ctl:
    def __init__(s):
        L = LB.L; s.PX = {}
        for sym in ("BTC", "ETH", "SOL"):
            d = L.load("1h", sym).reset_index(drop=True); ph = d.placeholder.astype(bool).values if "placeholder" in d else np.zeros(len(d), bool)
            ts = d.ts.values.astype(np.int64)
            s.PX[sym] = dict(ts=ts, o=d.o.values.astype(float), c=d.c.values.astype(float),
                             omap={int(t): float(o) for t, o, p in zip(ts, d.o, ph) if not p}, cmap={})
        d0 = datetime.fromtimestamp(int(s.PX["SOL"]["ts"][0]), L.DEN).date() + timedelta(days=1)
        s.SOL_START = int(datetime(d0.year, d0.month, d0.day, tzinfo=L.DEN).timestamp())
        s.ASTART = dict(BTC=GC.WIN0, ETH=GC.WIN0, SOL=s.SOL_START, basket=s.SOL_START, basket_btceth=GC.WIN0)
    def eff(s, asset, a, b):
        a2 = max(a, s.ASTART[asset]); return (a2, b) if a2 < b else None
    def per_buy(s, buys, asset, a, b, row, name, block):
        """per-buy rows, the same arithmetic as dca engine _simulate_with_marks (entry fee inside the slice, exit fee on the end value)."""
        L = LB.L; DE = LB.DE; bt = sorted(int(t) for t in buys if a <= int(t) < b)
        if not bt: return []
        per = GC.BANK / len(bt); sy = syms(asset); share = 1.0 / len(sy); out = []
        for sym in sy:
            t1, px1 = DE.last_close_px(s.PX, sym, b)
            for t in bt:
                o = s.PX[sym]["omap"].get(t)
                if o is None or t1 is None: continue
                r = L.rt_frac(sym, GC.ROW_LB[row]); notional = per * share / (1 + r / 2); units = notional / o
                ce = notional * r / 2; xn = units * px1; xc = xn * r / 2
                out.append(dict(book=name, row=row, block=block, asset=asset, coin=sym, side="long", entry_t=t, exit_t=int(t1), entry_px=o, exit_px=px1,
                                notional=notional, eq_entry=GC.BANK, gross_usd=xn - notional, cost_usd=ce + xc, net_usd=xn - notional - ce - xc,
                                reason="end_sale", scored=True))
        return out
    def dca(s, name, buys_fn, asset, a, b, row, block):
        ab = s.eff(asset, a, b)
        if ab is None: return dict(status="not measured", why="asset starts after the window end")
        buys = list(buys_fn(ab[0], ab[1])); LB.DE.ASSETS = syms(asset)
        r = LB.DE._simulate_with_marks(s.PX, buys, "basket", ab[0], ab[1], GC.ROW_LB[row])
        if r is None: return dict(status="not measured", why="no scheduled buy in window")
        r = dict(r); r["points"] = [(ab[0], GC.BANK)] + list(r.pop("daily")); r["start"] = ab[0]; r["late_start"] = ab[0] > a
        r["trades"] = s.per_buy(buys, asset, ab[0], ab[1], row, name, block); r["status"] = "measured"; return r
    def c3(s, asset, a, b, row, block):
        ab = s.eff(asset, a, b)
        if ab is None: return dict(status="not measured", why="asset starts after the window end")
        r = LB.BH.book(list(syms(asset)), ab[0], ab[1], row=GC.ROW_LB[row])
        if r is None: return dict(status="not measured", why="no bars")
        r = dict(r); r["points"] = [(ab[0], GC.BANK)] + list(r.pop("daily")); r["start"] = ab[0]; r["late_start"] = ab[0] > a
        tr = []
        for leg in r["legs"]:
            n = len(r["legs"]); rr = LB.L.rt_frac(leg["asset"], GC.ROW_LB[row]); notional = GC.BANK / n / (1 + rr / 2); units = notional / leg["start_px"]
            xn = units * leg["end_px"]
            px = s.PX[leg["asset"]]; k = int(np.searchsorted(px["ts"], ab[0]))
            while k < len(px["ts"]) and int(px["ts"][k]) not in px["omap"]: k += 1
            et = int(px["ts"][k]) if k < len(px["ts"]) else None; xt = LB.DE.last_close_px(s.PX, leg["asset"], ab[1])[0]
            tr.append(dict(book="C3", row=row, block=block, asset=asset, coin=leg["asset"], side="long", entry_t=et, exit_t=xt, entry_px=leg["start_px"],
                           exit_px=leg["end_px"], notional=notional, eq_entry=GC.BANK, gross_usd=xn - notional, cost_usd=(notional + xn) / 2 * rr,
                           net_usd=xn - notional - (notional + xn) / 2 * rr, reason="end_sale", scored=True, entry_mst=leg["start_bar_open_mst"]))
        r["trades"] = tr; r["status"] = "measured"; return r

def schedule_fn(spec):
    """weekly / biweekly schedule from a WEEKLY-DOW hand-off entry -> fn(start, end) -> buy instants."""
    DE = LB.DE; wd = DOW.index(spec["weekday"]); hr = int(spec["hour"]); n = int(spec["period_days"]); tz = spec["tz"]; anchor = spec.get("anchor")
    def fn(a, b):
        if tz == "America/Denver":
            t0 = DE.first_denver(a, wd, hr)
            if anchor is not None and n == 14:
                da = datetime.fromtimestamp(int(anchor), DE.DEN).date(); d0 = datetime.fromtimestamp(t0, DE.DEN).date()
                if (d0 - da).days % 14: t0 = int(datetime.combine(d0 + timedelta(days=7), datetime.min.time(), DE.DEN).replace(hour=hr).timestamp())
            return list(DE.every_n_days_denver(t0, b, n, hr))
        t0 = DE.first_utc(a, wd, hr)
        if anchor is not None and n == 14 and ((t0 - int(anchor)) // 86400) % 14: t0 += 7 * 86400
        return list(DE.every_n_days_utc(t0, b, n))
    return fn

def read_handoff(path):
    """returns (dict name -> spec, info). Invalid / absent -> ({}, info with status 'not measured'). Never guesses a day."""
    if not path: return {}, dict(status="not measured", why="no --weekly-dow-best file given (WEEKLY-DOW not finished or not handed off)")
    p = Path(path)
    if not p.exists(): return {}, dict(status="not measured", why=f"{p} missing")
    try: j = json.loads(p.read_text())
    except Exception as e: return {}, dict(status="not measured", why=f"unreadable JSON: {e}")
    why = []
    src = j.get("source_results"); ssha = j.get("source_results_sha256")
    if not src or not ssha: why.append("source_results / source_results_sha256 missing")
    else:
        sp = (GC.BRAIN / src) if not Path(src).is_absolute() else Path(src)
        if not sp.exists() or GC.sha(sp) != ssha: why.append("source_results file missing or sha mismatch")
    out = {}
    for k, nm, per in (("best_weekly", "BEST-WEEKLY", 7), ("best_biweekly", "BEST-BIWEEKLY", 14)):
        e = j.get(k)
        ok = (isinstance(e, dict) and e.get("weekday") in DOW and isinstance(e.get("hour"), int) and 0 <= e["hour"] <= 23
              and e.get("tz") in ("America/Denver", "UTC") and int(e.get("period_days", -1)) == per and e.get("selected_on") in ("block_A", "full"))
        if ok and e.get("anchor") is not None:
            t = int(e["anchor"]); tzinfo = LB.DE.DEN if e["tz"] == "America/Denver" else LB.DE.UTC; dt = datetime.fromtimestamp(t, tzinfo)
            ok = dt.weekday() == DOW.index(e["weekday"]) and dt.hour == e["hour"]
        if not ok: why.append(f"{k} invalid"); continue
        out[nm] = dict(e)
    if why: return {}, dict(status="not measured", why="; ".join(why), file=str(p))
    return out, dict(status="measured", file=str(p), sha256=GC.sha(p), source_results=src, source_results_sha256=ssha)
