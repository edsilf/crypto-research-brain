"""PHI-DESIGNS APPENDIX A support: Block A signal counts and power flags (PREREG sec 13). SIGNALS ONLY.
Reads prices only to evaluate entry conditions. Computes NO return, P&L, stop/target outcome, t-stat or other outcome statistic. Block B is NOT counted.
Run only after PREREG.md is hashed and logged. Writes ../APPENDIX-A-counts.json and ../APPENDIX-A-counts.tsv."""
import sys, json
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import phi_common as P, phi_signals as X
C, E = P.C, P.E
BASE = Path(__file__).resolve().parent.parent; R = 0.41761; THR = 240

def upper(entries, tf):
    out = 0; last = {}
    for coin, t in sorted(entries, key=lambda x: (x[1], x[0])):
        if coin in last and t - last[coin] < (C.COOLDOWN[tf] + 1) * C.BAR[tf]: continue
        last[coin] = t; out += 1
    return out

def lower(entries, tf):
    open_ = {}; cool = {}; n = 0
    for coin, t in sorted(entries, key=lambda x: (x[1], x[0])):
        for k in [k for k, v in open_.items() if v <= t]: cool[k] = open_.pop(k) + C.COOLDOWN[tf] * C.BAR[tf]
        if coin in open_ or len(open_) >= 5 or t < cool.get(coin, 0): continue
        open_[coin] = t + C.MAXHOLD[tf] * C.BAR[tf]; n += 1
    return n

if __name__ == "__main__":
    mkt = E.Market.from_snapshot(); t0, t1 = E.block_bounds("train"); rows = []; out = {}
    for name in X.VARIANTS:
        tf = X.parse(name)[1]; sigs = [s for s in X.signals_for(mkt, name) if t0 <= s.t_sig < t1]; ent = [(s.coin, s.t_sig) for s in sigs]
        U, L = upper(ent, tf), lower(ent, tf); flag = "UNDERPOWERED-BY-COUNT" if U < THR else ("AT-RISK" if L < THR else "ok")
        per = {}
        for s in sigs: per[s.coin] = per.get(s.coin, 0) + 1
        out[name] = dict(raw=len(ent), upper=U, lower=L, exp_B_upper=round(R * U, 1), exp_B_lower=round(R * L, 1), flag=flag, per_coin=per)
        rows.append(f"{name}\t{len(ent)}\t{U}\t{L}\t{R * U:.1f}\t{R * L:.1f}\t{flag}"); print(rows[-1], flush=True)
    json.dump(dict(block="A", t0=t0, t1=t1, threshold=THR, R=R, variants=out, note="signals only; no outcome computed; Block B not counted"), open(BASE / "APPENDIX-A-counts.json", "w"), indent=1)
    (BASE / "APPENDIX-A-counts.tsv").write_text("variant\traw\tUPPER\tLOWER\texpB_upper\texpB_lower\tflag\n" + "\n".join(rows) + "\n")
