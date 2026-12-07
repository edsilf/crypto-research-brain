"""Builds fm_s1s2.py = lookback-2026/lookback.py (sha 355ae3fb7b4768316464be4804f3974a8d436e7ce3c7f728afbffa69d0661657) lines from the
cost loader through run_s2, copied verbatim, with ONLY the replacements listed below (each must match exactly once). Run once; the output is hashed."""
import hashlib
SRC = "<brain-root>/backtests/2026-12-04-four-mood/data-snapshot/aux/lookback.py"
src = open(SRC).read(); assert hashlib.sha256(src.encode()).hexdigest() == "355ae3fb7b4768316464be4804f3974a8d436e7ce3c7f728afbffa69d0661657"
REPL = [
 # 1 header/imports: snapshot paths, universe settable, no env-driven RUN_START
 ('''import json, math, csv, sys, hashlib, os''', '''import json, math, csv, sys, hashlib, os   # four-mood copy: see build_s1s2_copy.py for the full diff'''),
 ('''from fetch_data import UNIVERSE''', '''UNIVERSE = ["BTC", "ETH", "SOL"]   # four-mood: set by the caller (set_universe)
FILTER = None                      # four-mood: regime filter hook f(sym, signal_close_ts) -> (allowed, size_mult); None = unfiltered
DELAY = 0                          # four-mood: 1 = every signal delayed one bar (S1: 1 h; S2: 1 day)
def set_universe(u):
    global UNIVERSE; UNIVERSE = list(u)'''),
 ('''DATA = Path(os.environ.get("LB_DATA", str(HERE / "data")))''', '''DATA = HERE.parent / "data-snapshot"'''),
 ('''    df = pd.read_csv(HERE.parent / "paper-fleet/data/kraken_touch_spread_2026-12-03.csv")''', '''    df = pd.read_csv(HERE.parent / "data-snapshot/aux/kraken_touch_spread_2026-12-03.csv")'''),
 # 2 cost rows: Hyperliquid sensitivity rows added
 ('''    if row == "gross": return 0.0''', '''    if row == "gross": return 0.0
    if row == "hl_tt": return 0.0009
    if row == "hl_mm": return 0.0003'''),
 # 3 size multiplier (NERVOUS half size)
 ('''    def enter(s, sym, side, px, t, stop, target, marks, tag, fixed_notional=None, fee_cap_eq=None):''', '''    def enter(s, sym, side, px, t, stop, target, marks, tag, fixed_notional=None, fee_cap_eq=None, size_mult=1.0):'''),
 ('''            size = RISK * eq / dist''', '''            size = RISK * eq / dist * size_mult'''),
 ('''        else: size = fixed_notional / px''', '''        else: size = fixed_notional / px * size_mult'''),
 # 4 S1: delay + filter
 ('''            s = x["sig"].get(t)
            if not s or s[0] not in sides: continue
            if not b.can(sym, marks, t): continue''', '''            s = x["sig"].get(t - DELAY * H)
            if not s or s[0] not in sides: continue
            fx = FILTER(sym, t - DELAY * H) if FILTER else (True, 1.0)
            if not fx[0]: b.skip("regime_filter"); continue
            if not b.can(sym, marks, t): continue'''),
 ('''            b.enter(sym, s[0], px, t, stop, tgt, marks, "trend_momentum_v1", fee_cap_eq=opt.get("fee_cap_eq"))''', '''            b.enter(sym, s[0], px, t, stop, tgt, marks, "trend_momentum_v1", fee_cap_eq=opt.get("fee_cap_eq"), size_mult=fx[1])'''),
 # 5 S2: delay + filter
 ('''        if datetime.fromtimestamp(t, timezone.utc).weekday() == 6 and t >= start and (not opt.get("biweekly") or ((t - S2_ANCHOR) // D // 7) % 2 == 0):
            picks, n = s2_picks(data, t)''', '''        if datetime.fromtimestamp(t - DELAY * D, timezone.utc).weekday() == 6 and t >= start and (not opt.get("biweekly") or ((t - DELAY * D - S2_ANCHOR) // D // 7) % 2 == 0):
            picks, n = s2_picks(data, t - DELAY * D)'''),
 ('''                    if not b.can(sym, marks, t): continue
                    px = marks[sym]''', '''                    fx = FILTER(sym, t - DELAY * D) if FILTER else (True, 1.0)
                    if not fx[0]: b.skip("regime_filter"); continue
                    if not b.can(sym, marks, t): continue
                    px = marks[sym]'''),
 ('''                        b.enter(sym, "long", px, t, px - 2.0 * a, None, marks, "xs_J1K1_stop2ATR")''', '''                        b.enter(sym, "long", px, t, px - 2.0 * a, None, marks, "xs_J1K1_stop2ATR", size_mult=fx[1])'''),
 ('''                        b.enter(sym, "long", px, t, None, None, marks, "xs_J1K1_nostop_ew", fixed_notional=eq / len(picks))''', '''                        b.enter(sym, "long", px, t, None, None, marks, "xs_J1K1_nostop_ew", fixed_notional=eq / len(picks), size_mult=fx[1])'''),
]
out = src
for a, b in REPL:
    assert out.count(a) == 1, ("replacement target not unique/missing", a[:80]); out = out.replace(a, b)
out = '"""four-mood COPY of lookback-2026/lookback.py (sha 355ae3fb...1657) built by build_s1s2_copy.py; logic unchanged except the listed hooks."""\n' + out
open("<brain-root>/backtests/2026-12-04-four-mood/code/fm_s1s2.py", "w").write(out)
print("fm_s1s2.py written,", len(REPL), "replacements")
