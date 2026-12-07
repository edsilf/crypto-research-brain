"""Builds sa_engine_r2.py = r2/engine.py (byte-identical copy of round2-2026-12/code/engine.py, sha e87ba33f...914e) with ONLY the listed
replacements: a carry hook (charged to cash every 1h step and at exit, booked in net), a short-eligibility hook, and the mirror fill rule for
SHORT limit orders (sell limit fills when the bar high reaches L; cancelled if the low passes the target first or the high reaches the stop).
Long-side logic is byte-for-byte the original path. Run once; the output is hashed in the CODE LOCK."""
import hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE / "r2" / "engine.py").read_text(); assert hashlib.sha256(src.encode()).hexdigest() == "e87ba33f27ba5962aefe21dfacda653c4e293cca27b06892aadb166e2f03914e"
REPL = [
 ('''LIMIT_STOP_EXTRA = 0.188''', '''LIMIT_STOP_EXTRA = 0.188
CARRY = None       # SA hook: CARRY(p, t) -> USD carry due for open position p up to time t
SHORT_OK = None    # SA hook: SHORT_OK(coin, t) -> may a short open at t'''),
 ('''        gross = (px - p["entry"]) * p["qty"] * p["side"]
        c = cost.rt(p["coin"], row); cost_exit = 0.5 * c * p["qty"] * px
        net = gross - p["cost_entry"] - cost_exit''', '''        if CARRY:
            _c = CARRY(p, min(t_exit, t)); cash -= _c; p["carry"] = p.get("carry", 0.0) + _c
        gross = (px - p["entry"]) * p["qty"] * p["side"]
        c = cost.rt(p["coin"], row); cost_exit = 0.5 * c * p["qty"] * px
        net = gross - p["cost_entry"] - cost_exit - p.get("carry", 0.0)'''),
 ('''gross=gross, cost=p["cost_entry"] + cost_exit, net=net,''', '''gross=gross, cost=p["cost_entry"] + cost_exit, carry=p.get("carry", 0.0), net=net,'''),
 ('''        if coin in opens: R.skip("coin_open"); return False''', '''        if coin in opens: R.skip("coin_open"); return False
        if s.side < 0 and SHORT_OK and not SHORT_OK(coin, t_bar): R.skip("short_no_carry_data"); return False'''),
 ('''        dday = day_of(t)''', '''        dday = day_of(t)
        if CARRY:
            for _p in opens.values():
                _c = CARRY(_p, t); cash -= _c; _p["carry"] = _p.get("carry", 0.0) + _c'''),
 ('''            if a["l"][r] <= s.L:
                px = a["o"][r] if a["o"][r] <= s.L else s.L
                cands.append(((s.t_sig, s.coin), "limit", s, px, r))
            elif a["h"][r] > s.T or a["l"][r] <= s.S: R.skip("limit_cancelled"); continue
            else: keepl.append(s)''', '''            if s.side > 0 and a["l"][r] <= s.L:
                px = a["o"][r] if a["o"][r] <= s.L else s.L
                cands.append(((s.t_sig, s.coin), "limit", s, px, r))
            elif s.side > 0 and (a["h"][r] > s.T or a["l"][r] <= s.S): R.skip("limit_cancelled"); continue
            elif s.side < 0 and a["h"][r] >= s.L:
                px = a["o"][r] if a["o"][r] >= s.L else s.L
                cands.append(((s.t_sig, s.coin), "limit", s, px, r))
            elif s.side < 0 and (a["l"][r] < s.T or a["h"][r] >= s.S): R.skip("limit_cancelled"); continue
            else: keepl.append(s)'''),
]
out = src
for a, b in REPL:
    assert out.count(a) == 1, ("replacement target not unique/missing", a[:90]); out = out.replace(a, b)
out = '"""SHORT-ALLOWED COPY of round2-2026-12/code/engine.py (sha e87ba33f...914e) built by build_r2_copy.py; long logic unchanged; see the builder for the diff."""\n' + out
(HERE / "sa_engine_r2.py").write_text(out)
print("sa_engine_r2.py written,", len(REPL), "replacements, sha", hashlib.sha256(out.encode()).hexdigest())
