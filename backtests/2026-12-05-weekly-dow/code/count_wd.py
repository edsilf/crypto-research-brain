"""WEEKLY-DOW Appendix A counts (PREREG sec 11). COUNTS ONLY, Block A only: it reads the ts and placeholder columns of the 1h files and NEVER a price; no
return, P&L, g or statistic is computed. Block B counts come from the calendar and the SOL listing date only. Refuses unless PREREG.md is logged in
PREREG-LOG ('weekly-dow PREREG' row with its full sha). Synthetic use: count(mk) from the self-test.
Power flag per weekly variant: UNDERPOWERED-BY-COUNT if pooled Block A fillable buys < 100 or pooled Block B scheduled buys < 100 (the n >= 100 gate), else OK-BY-COUNT."""
import sys, json
sys.dont_write_bytecode = True
from pathlib import Path
CODE = Path(__file__).resolve().parent; sys.path.insert(0, str(CODE))
import numpy as np
import wd_common as W

def count(mk):
    out = {}; flag_n = 100
    for name in W.ALL_SCHEDULES:
        fn = W.schedule_fn(name); per = {}; A = B = 0; Asched = 0
        for coin in mk.coins:
            row = {}
            for blk in ("block_A", "block_B"):
                ab = mk.eff(coin, blk)
                if ab is None: row[blk] = dict(scheduled=0); continue
                bt = np.array(fn(*ab), np.int64); sched = len(bt)
                if blk == "block_A":
                    a = mk.a[coin]; ts, ph = a["ts"], a["ph"]; idx = np.searchsorted(ts, bt); ic = np.minimum(idx, len(ts) - 1)
                    ok = (idx < len(ts)) & (ts[ic] == bt) & (~ph[ic]); row[blk] = dict(scheduled=sched, fillable=int(ok.sum()), skipped=int(sched - ok.sum()), first_buy_utc=str(np.datetime64(int(bt[0]), "s")) if sched else None)
                    A += int(ok.sum()); Asched += sched
                else: row[blk] = dict(scheduled=sched, note="calendar only, no price or bar read"); B += sched
            per[coin] = row
        out[name] = dict(by_coin=per, pooled_blockA_fillable=A, pooled_blockA_scheduled=Asched, pooled_blockB_scheduled=B,
                         flag=("UNDERPOWERED-BY-COUNT" if (A < flag_n or B < flag_n) else "OK-BY-COUNT"))
    return out

if __name__ == "__main__":
    import hashlib
    log = (W.BT / "PREREG-LOG.md").read_text(); h = W.sha(W.BASE / "PREREG.md")
    if not any("weekly-dow PREREG" in r and h in r for r in log.splitlines()): sys.exit("REFUSED: PREREG.md not logged; counts on real data come only after the prereg row.")
    W.verify_data(W.DATA_MANIFEST_SHA)
    res = count(W.load_market_ts_only()); (W.BASE / "APPENDIX-A-counts.json").write_text(json.dumps(res, indent=1)); print(json.dumps({k: dict(A=v["pooled_blockA_fillable"], B=v["pooled_blockB_scheduled"], flag=v["flag"]) for k, v in res.items()}, indent=1))
