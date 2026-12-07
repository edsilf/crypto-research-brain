"""Builds sa_fm_engine.py = fm/fm_engine.py (byte-identical copy of 2026-12-04-four-mood/code/fm_engine.py, sha 8c0fe876...2620, four-mood
CODE LOCK v2) with ONLY the listed replacements: SHORTS switch adding the mirror entries of each mood's own rule (CALM downtrend breakdown,
RANGING top-of-band fade, NERVOUS downtrend breakdown; FREE FALL and UNKNOWN still open nothing), mirrored stops/targets/trailing, signed units,
a gross-exposure cap when shorts are on, a carry hook and a short-eligibility hook. With SHORTS = False and CARRY = None the long path is the
original. Run once; the output is hashed in the CODE LOCK."""
import hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE / "fm" / "fm_engine.py").read_text(); assert hashlib.sha256(src.encode()).hexdigest() == "8c0fe87667ff99015fbf2181ba09e8f5b0dc5f0ce3d89f86d3456eb9948c2620"
REPL = [
 ('''SUB_ID = {"CALM": 1, "RANGE": 2, "NERV": 3}; SUB_NAME = {1: "CALM", 2: "RANGE", 3: "NERV"}''', '''SUB_ID = {"CALM": 1, "RANGE": 2, "NERV": 3}; SUB_NAME = {1: "CALM", 2: "RANGE", 3: "NERV"}
SHORTS = False     # SA switch: add the mirror (short) entries; must be set before Coin objects are built
CARRY = None       # SA hook: CARRY(p, coin, t) -> USD carry due for open position p up to time t
SHORT_OK = None    # SA hook: SHORT_OK(coin, t)
def scan_short(st, tgt, o, h, l):
    """short: stop first; a bar opening beyond a level fills at its open"""
    if o >= st: return o, "stop_gap"
    if h >= st: return st, "stop"
    if tgt is not None:
        if o <= tgt: return o, "target_gap"
        if l <= tgt: return tgt, "target"
    return None, None'''),
 ('''        out[calm] = 1; out[rng] = 2; out[nerv] = 3''', '''        out[calm] = 1; out[rng] = 2; out[nerv] = 3
        if SHORTS:
            lo = s.l
            def prior_min(N):
                m = np.full(n, np.nan)
                if n > N:
                    w = np.lib.stride_tricks.sliding_window_view(lo, N)[:-1]
                    m[N:] = w.min(axis=1)
                return m
            with np.errstate(invalid="ignore"):
                calm_s = (conf == RG.CALM) & (T <= -P["T_TREND"]) & (c < prior_min(P["BO_C"]))
                rng_s = (conf == RG.RANGING) & (c >= s.F["HH"] - P["ZONE"] * (s.F["HH"] - s.F["LL"]))
                nerv_s = (conf == RG.NERVOUS) & (T <= -P["T_TREND"]) & (c < prior_min(P["BO_N"]))
            z = out == 0
            out[calm_s & z] = -1; out[rng_s & z] = -2; out[nerv_s & z] = -3'''),
 ('''        if sub == 2:
            HH, LL = s.F["HH"][i], s.F["LL"][i]
            return a, (HH + LL) / 2, LL - P["STOP_R"] * a''', '''        if sub == 2:
            HH, LL = s.F["HH"][i], s.F["LL"][i]
            return a, (HH + LL) / 2, LL - P["STOP_R"] * a
        if sub == -2:
            HH, LL = s.F["HH"][i], s.F["LL"][i]
            return a, (HH + LL) / 2, HH + P["STOP_R"] * a'''),
 ('''        p = open_.pop(n); c = rts[n] / 2
        exit_cost = c * p["units"] * X; cash += p["units"] * X - exit_cost
        gross = p["units"] * (X - p["E"]); cost = p["entry_cost"] + exit_cost; net = gross - cost''', '''        p = open_.pop(n); c = rts[n] / 2
        if CARRY:
            _c = CARRY(p, n, int(G[g])); cash -= _c; p["carry"] = p.get("carry", 0.0) + _c
        exit_cost = c * abs(p["units"]) * X; cash += p["units"] * X - exit_cost
        gross = p["units"] * (X - p["E"]); cost = p["entry_cost"] + exit_cost; net = gross - cost - p.get("carry", 0.0)'''),
 ('''        tr = dict(coin=n, sub=SUB_NAME[p["sub"]],''', '''        tr = dict(coin=n, sub=SUB_NAME[abs(p["sub"])],'''),
 ('''hold_bars=g - p["g"], side="long",''', '''hold_bars=g - p["g"], side=("long" if p["sub"] > 0 else "short"), carry=p.get("carry", 0.0),'''),
 ('''        # (1a) kill-switch flatten''', '''        if CARRY:
            for _n, _p in open_.items():
                _c = CARRY(_p, _n, t_open); cash -= _c; _p["carry"] = _p.get("carry", 0.0) + _c
        # (1a) kill-switch flatten'''),
 ('''                if sub == 0 or sub not in allowed: continue''', '''                if sub == 0 or abs(sub) not in allowed: continue'''),
 ('''                if n in open_: sk("already_open"); continue''', '''                if n in open_: sk("already_open"); continue
                if sub < 0 and SHORT_OK and not SHORT_OK(n, t_open): sk("short_no_carry_data"); continue'''),
 ('''                if sub == 3 and g < last_nerv[n] + P["NERV_SPACING"]: sk("nerv_spacing"); continue''', '''                if abs(sub) == 3 and g < last_nerv[n] + P["NERV_SPACING"]: sk("nerv_spacing"); continue'''),
 ('''                elif sub == 1: stop, trail, hold = E - P["STOP_C"] * atr, P["TRAIL_C"] * atr, P["HOLD_C"]
                else: stop, trail, hold = E - P["STOP_N"] * atr, P["TRAIL_N"] * atr, P["HOLD_N"]
                size = P["NERV_SIZE"] if sub == 3 else 1.0
                eq = eq_last_close; notional = min(unit_frac * size * eq, cash / (1 + rts[n] / 2))
                if notional <= 0: sk("no_cash"); continue
                units = notional / E; ec = rts[n] / 2 * notional; cash -= notional + ec''', '''                elif sub == 1: stop, trail, hold = E - P["STOP_C"] * atr, P["TRAIL_C"] * atr, P["HOLD_C"]
                elif sub == 3: stop, trail, hold = E - P["STOP_N"] * atr, P["TRAIL_N"] * atr, P["HOLD_N"]
                elif sub == -2:
                    if E <= tgt or E >= stop_r: sk("fill_outside_bracket"); continue
                    stop, trail, hold = stop_r, None, P["HOLD_R"]
                elif sub == -1: stop, trail, hold = E + P["STOP_C"] * atr, P["TRAIL_C"] * atr, P["HOLD_C"]
                else: stop, trail, hold = E + P["STOP_N"] * atr, P["TRAIL_N"] * atr, P["HOLD_N"]
                size = P["NERV_SIZE"] if abs(sub) == 3 else 1.0
                eq = eq_last_close
                if not SHORTS: notional = min(unit_frac * size * eq, cash / (1 + rts[n] / 2))
                else:
                    gross_open = sum(abs(q["units"]) * marks.get(m, q["E"]) for m, q in open_.items())
                    notional = min(unit_frac * size * eq, max(0.0, equity() - gross_open) / (1 + rts[n] / 2))
                if notional <= 0: sk("no_cash"); continue
                sgn = 1 if sub > 0 else -1
                units = sgn * notional / E; ec = rts[n] / 2 * notional; cash -= sgn * notional + ec'''),
 ('''                if sub == 3: last_nerv[n] = g''', '''                if abs(sub) == 3: last_nerv[n] = g'''),
 ('''            p = open_[n]; X, why = scan(p["stop"], p["tgt"], x.o[g], x.h[g], x.l[g])
            if X is not None: close_pos(n, X, g, why); continue
            if p["trail"] is not None:
                p["hh"] = max(p["hh"], x.h[g]); p["stop"] = max(p["stop"], p["hh"] - p["trail"])''', '''            p = open_[n]; X, why = (scan if p["sub"] > 0 else scan_short)(p["stop"], p["tgt"], x.o[g], x.h[g], x.l[g])
            if X is not None: close_pos(n, X, g, why); continue
            if p["trail"] is not None and p["sub"] > 0:
                p["hh"] = max(p["hh"], x.h[g]); p["stop"] = max(p["stop"], p["hh"] - p["trail"])
            elif p["trail"] is not None:
                p["hh"] = min(p["hh"], x.l[g]); p["stop"] = min(p["stop"], p["hh"] + p["trail"])'''),
]
out = src
for a, b in REPL:
    assert out.count(a) == 1, ("replacement target not unique/missing", a[:90]); out = out.replace(a, b)
out = '"""SHORT-ALLOWED COPY of 2026-12-04-four-mood/code/fm_engine.py (sha 8c0fe876...2620) built by build_fm_copy.py; long path unchanged; see the builder."""\n' + out
(HERE / "sa_fm_engine.py").write_text(out)
print("sa_fm_engine.py written,", len(REPL), "replacements, sha", hashlib.sha256(out.encode()).hexdigest())
