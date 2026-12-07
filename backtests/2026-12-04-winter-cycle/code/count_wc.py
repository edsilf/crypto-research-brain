"""Power counts (PREREG sec 12), Block A ONLY, COUNTS ONLY: prices are read to evaluate entry conditions and the hold fixed at entry; no return,
P&L, stop/target outcome or statistic is computed. Real-data use only AFTER PREREG.md is hashed and logged (the guard is not needed for counts,
but count_wc.py refuses unless a 'winter-cycle PREREG' row with the PREREG sha exists). Synthetic use: count(mkt) from the self-test.
UPPER = per-coin entries spaced by >= cooldown + 1 native bar, no cap. LOWER = one position per coin held to its full hold, cooldown, global cap 5 (time order).
Flags: UNDERPOWERED-BY-COUNT if UPPER < 240; AT-RISK if LOWER < 240 <= UPPER; else OK-BY-COUNT (240 = ceil(100 / 0.41761), round-2 Amendment 4 sec 7)."""
import sys, json, hashlib
from pathlib import Path
sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent; sys.path.insert(0, str(CODE))
THR = 240
def count(mkt, names=None):
    import wc_common as W, wc_signals as G, wc_pipeline as PP
    t0, t1 = W.E.block_bounds("train"); out = {}
    for n in (names or G.VARIANTS):
        sig = sorted([s for s in G.signals_for(mkt, n) if t0 <= s.t_sig < t1], key=lambda s: (s.t_sig, s.coin))
        up = 0; last = {}; bar = W.C.BAR[PP.tf_of(n)]
        for s in sig:
            if s.t_sig >= last.get(s.coin, -1) : up += 1; last[s.coin] = s.t_sig + s.cooldown_s + bar
        lo = 0; busy = {}
        for s in sig:
            busy = {c: e for c, e in busy.items() if e > s.t_sig}
            if s.coin in busy or len(busy) >= 5: continue
            busy[s.coin] = s.t_sig + s.hold_s + s.cooldown_s; lo += 1
        flag = "UNDERPOWERED-BY-COUNT" if up < THR else ("AT-RISK" if lo < THR else "OK-BY-COUNT")
        out[n] = dict(raw_signals=len(sig), upper=up, lower=lo, flag=flag, expected_blockB_upper=round(0.41761 * up, 1))
    return out
if __name__ == "__main__":
    base = CODE.parent; log = (base.parent / "PREREG-LOG.md").read_text(); h = hashlib.sha256((base / "PREREG.md").read_bytes()).hexdigest()
    if not any("winter-cycle PREREG" in r and h in r for r in log.splitlines()): sys.exit("REFUSED: PREREG.md not logged; counts on real data come only after the prereg row.")
    import wc_common as W
    res = count(W.E.Market.from_snapshot()); (base / "APPENDIX-A-counts.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
