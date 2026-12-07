"""Builds sa_lookback.py = lb/lookback.py (byte-identical copy of lookback-2026/lookback.py, sha 355ae3fb...1657) with ONLY the listed
replacements (each target must match exactly once). Adds: settable universe and data paths (as the four-mood copy did), a carry hook
(perp funding / margin rollover charged to cash while a position is open and booked in net_usd), a short-eligibility hook, Binance.US
sensitivity cost rows, and the S2 short mirror (bottom quintile). Entry/exit/sizing logic of S1, V1-V6 and S2 is otherwise unchanged.
Run once; the output is hashed in the CODE LOCK."""
import hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE / "lb" / "lookback.py"
src = SRC.read_text(); assert hashlib.sha256(src.encode()).hexdigest() == "355ae3fb7b4768316464be4804f3974a8d436e7ce3c7f728afbffa69d0661657"
REPL = [
 # 1 paths + hooks (no env-driven RUN_START use; the caller passes start/end)
 ('''from fetch_data import UNIVERSE''', '''UNIVERSE = list(__import__("sf_params").LB_UNIVERSE)   # SA copy: set by the caller (set_universe)
CARRY = None       # SA hook: CARRY(p, t) -> USD carry due for position p up to time t (perp funding or margin fees); None = no carry
SHORT_OK = None    # SA hook: SHORT_OK(sym, t) -> True if a short may open (carry data covers the coin at t); None = always
BUS_PCT = None     # SA: Binance.US base taker % per side, set by the caller from BINANCEUS-FEES.md (None -> BUS rows refuse)
def set_universe(u):
    global UNIVERSE; UNIVERSE = list(u)
def _carry_step(b, t, marks):
    for p in b.open:
        c = CARRY(p, t)
        if c: b.cash -= c; p["carry"] = p.get("carry", 0.0) + c'''),
 ('''DATA = Path(os.environ.get("LB_DATA", str(HERE / "data")))''', '''DATA = Path(os.environ.get("SA_DATA", str(HERE.parent.parent / "round2-2026-12" / "data-snapshot-10y")))'''),
 ('''    df = pd.read_csv(HERE.parent / "paper-fleet/data/kraken_touch_spread_2026-12-03.csv")''', '''    df = pd.read_csv(os.environ.get("SA_SPREAD", str(HERE.parent.parent / "round2-2026-12" / "data-snapshot-10y" / "aux" / "kraken_touch_spread_2026-12-03.csv")))'''),
 # 2 Binance.US sensitivity rows
 ('''    if row == "gross": return 0.0''', '''    if row == "gross": return 0.0
    if row in ("bus_tt", "bus_tt2x"):
        if BUS_PCT is None: raise RuntimeError("BUS rows need BUS_PCT from BINANCEUS-FEES.md")
        mm = COSTS.get(sym); v = 2 * BUS_PCT / 100 + (mm["meas_rt_bps"] / 1e4 if mm else 0.0)
        return v * (2 if row == "bus_tt2x" else 1)'''),
 # 3 carry booked at exit (cash already debited step by step; the remainder due up to the exit time is debited here)
 ('''        gross = (px - p["entry"]) * p["size"] * (1 if p["side"] == "long" else -1)
        total = (p["notional"] + p["size"] * px) / 2 * p["rt"]''', '''        if CARRY:
            _c = CARRY(p, t)
            if _c: s.cash -= _c; p["carry"] = p.get("carry", 0.0) + _c
        gross = (px - p["entry"]) * p["size"] * (1 if p["side"] == "long" else -1)
        total = (p["notional"] + p["size"] * px) / 2 * p["rt"]'''),
 ('''        r = dict(p, exit=px, exit_ts=t, reason=reason, gross_usd=gross, cost_usd=total, net_usd=gross - total,
                 ret_on_eq=(gross - total) / p["eq_entry"], gap_overlap=G.overlaps(p["entry_ts"], t, GAPS))''', '''        _cy = p.get("carry", 0.0)
        r = dict(p, exit=px, exit_ts=t, reason=reason, gross_usd=gross, cost_usd=total, carry_usd=_cy, net_usd=gross - total - _cy,
                 ret_on_eq=(gross - total - _cy) / p["eq_entry"], gap_overlap=G.overlaps(p["entry_ts"], t, GAPS))'''),
 # 4 S1: carry step each hour (before time stops), short eligibility
 ('''        for p in list(b.open):                    # time stop at the open''', '''        if CARRY: _carry_step(b, t, marks)
        for p in list(b.open):                    # time stop at the open'''),
 ('''            if not s or s[0] not in sides: continue''', '''            if not s or s[0] not in sides: continue
            if s[0] == "short" and SHORT_OK and not SHORT_OK(sym, t): b.skip("short_no_carry_data"); continue'''),
 # 5 S2: carry step each day, short mirror (bottom quintile), side-aware rank exit, mirrored 2xATR stop
 ('''        for p in list(b.open):                    # delisted / missing: exit at last close''', '''        if CARRY: _carry_step(b, t, marks)
        for p in list(b.open):                    # delisted / missing: exit at last close'''),
 ('''            picks, n = s2_picks(data, t)
            sel = {r[0]: r for r in (picks or [])}''', '''            picks, n = s2_picks(data, t)
            shorts = (s2_short_picks(data, t) or []) if (opt.get("s2_short") and picks) else []
            sel = {r[0]: r for r in (picks or [])}
            side_of = {r[0]: "long" for r in (picks or [])}; side_of.update({r[0]: "short" for r in shorts}); sel.update({r[0]: r for r in shorts})'''),
 ('''                if p["sym"] not in sel and bars.get(p["sym"]) is not None: b.exit(p, marks[p["sym"]], t, "rank_exit", marks)''', '''                if (p["sym"] not in sel or p["side"] != side_of.get(p["sym"])) and bars.get(p["sym"]) is not None: b.exit(p, marks[p["sym"]], t, "rank_exit", marks)'''),
 ('''                for sym, qv, ret, a in picks:
                    if sym in held or bars.get(sym) is None: continue''', '''                for sym, qv, ret, a, _sd in [tuple(r) + ("long",) for r in picks] + [tuple(r) + ("short",) for r in shorts]:
                    if sym in held or bars.get(sym) is None: continue
                    if _sd == "short" and SHORT_OK and not SHORT_OK(sym, t): b.skip("short_no_carry_data"); continue'''),
 ('''                        b.enter(sym, "long", px, t, px - 2.0 * a, None, marks, "xs_J1K1_stop2ATR")''', '''                        b.enter(sym, _sd, px, t, (px - 2.0 * a) if _sd == "long" else (px + 2.0 * a), None, marks, "xs_J1K1_stop2ATR")'''),
 ('''S2_ANCHOR = int(datetime(2025, 12, 7, tzinfo=timezone.utc).timestamp())''', '''S2_ANCHOR = int(datetime(2025, 12, 7, tzinfo=timezone.utc).timestamp())
def s2_short_picks(data, R):
    """SA MIRROR of s2_picks: the same eligibility and top-20 liquidity set, the BOTTOM quintile by 7-day return (k = ceil(n/5))."""
    elig = []
    for sym, x in data.items():
        i = x["idx"].get(R - D)
        if i is None or i < 365: continue
        j = x["idx"].get(R - 8 * D)
        if j is None: continue
        qv = float((x["v"][max(0, i - 29):i + 1] * x["c"][max(0, i - 29):i + 1]).sum())
        elig.append((sym, qv, x["c"][i] / x["c"][j] - 1, x["atr"][i]))
    elig = sorted(elig, key=lambda r: -r[1])[:20]
    if len(elig) < 10: return None
    k = math.ceil(len(elig) / 5)
    return sorted(elig, key=lambda r: r[2])[:k]'''),
]
out = src
for a, b in REPL:
    assert out.count(a) == 1, ("replacement target not unique/missing", a[:90]); out = out.replace(a, b)
out = '"""SHORT-ALLOWED COPY of lookback-2026/lookback.py (sha 355ae3fb...1657) built by build_lb_copy.py; logic unchanged except the listed hooks."""\n' + out
(HERE / "sa_lookback.py").write_text(out)
print("sa_lookback.py written,", len(REPL), "replacements, sha", hashlib.sha256(out.encode()).hexdigest())
