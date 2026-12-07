"""WINTER-2 power counts (PREREG sec 11), Block A ONLY, COUNTS ONLY: prices are read to evaluate entry conditions, the hold fixed at entry and whether
a DCA fill bar exists; no return, P&L, stop/target outcome, g or statistic is computed. Real data only AFTER PREREG.md is hashed and logged (refuses
otherwise). Block B DCA pair counts come from the calendar and listing dates only (no price). Synthetic use: count(mkt) from the self-test.
Trading: UPPER = per-coin entries spaced by >= cooldown + 1 native bar, no cap; LOWER = one position per coin held its full hold + cooldown, cap 5.
UNDERPOWERED-BY-COUNT if UPPER < 240; AT-RISK if LOWER < 240 <= UPPER; else OK-BY-COUNT. DCA: UNDERPOWERED-BY-COUNT if Block A pairs < 100 or Block B
calendar pairs < 100; else OK-BY-COUNT."""
import sys, json, hashlib
from pathlib import Path
sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent; sys.path.insert(0, str(CODE))
THR = 240; DCA_THR = 100

def dca_calendar_count(mkt, name, block):
    import w2_dca as D, w2_signals as G
    n = 0
    for coin in mkt.coins:
        for (y, m, mt) in D.months(block):
            if not D.eligible_cm(mkt, coin, mt): continue
            if name == "W2-A-DCA-PHASE": n += 1
            else:
                lo, hi = mt, mt + D.month_len(y, m) * 86400; inst = D.fib_instants(G.FIB_GAPS[name]); n += int(((inst >= lo) & (inst < hi)).sum())
    return n

def dca_train_count(mkt, name):
    """Block A schedule with fill existence (pairs that would be scored); DCA-PHASE also the number of months whose rule qualified (signal count)."""
    import w2_dca as D
    s, tbl = D.schedule(mkt, name, "train"); keyed = {(r["coin"], r["mt"]): r for r in tbl}
    ok = [x for x in s if keyed[(x["coin"], x["mt"])]["fills"][0] is not None and keyed[(x["coin"], x["mt"])]["fills"][x["day"]] is not None]
    out = dict(scheduled=len(s), pairs=len(ok), pairs_on_day1=int(sum(1 for x in ok if x["day"] == 0)),
               BTC_ETH_SOL_pairs=int(sum(1 for x in ok if x["coin"] in ("BTC", "ETH", "SOL"))))
    if name == "W2-A-DCA-PHASE": out["months_rule_qualified"] = int(sum(1 for x in s if x["qualified"])); out["months_fallback_day7"] = int(sum(1 for x in s if not x["qualified"]))
    return out

def count(mkt, names=None):
    import wc_common as W, w2_signals as G
    t0, t1 = W.E.block_bounds("train"); out = {}
    for n in (names or G.VARIANTS):
        if n in G.DCA_VARIANTS:
            a = dca_train_count(mkt, n); b = dca_calendar_count(mkt, n, "holdout")
            flag = "UNDERPOWERED-BY-COUNT" if a["pairs"] < DCA_THR or b < DCA_THR else "OK-BY-COUNT"
            out[n] = dict(**a, blockB_calendar_pairs=b, flag=flag); continue
        sig = sorted([s for s in G.signals_for(mkt, n) if t0 <= s.t_sig < t1], key=lambda s: (s.t_sig, s.coin))
        up = 0; last = {}; bar = W.C.BAR[G.tf_of(n)]
        for s in sig:
            if s.t_sig >= last.get(s.coin, -1): up += 1; last[s.coin] = s.t_sig + s.cooldown_s + bar
        lo = 0; busy = {}
        for s in sig:
            busy = {c: e for c, e in busy.items() if e > s.t_sig}
            if s.coin in busy or len(busy) >= 5: continue
            busy[s.coin] = s.t_sig + s.hold_s + s.cooldown_s; lo += 1
        flag = "UNDERPOWERED-BY-COUNT" if up < THR else ("AT-RISK" if lo < THR else "OK-BY-COUNT")
        out[n] = dict(raw_signals=len(sig), upper=up, lower=lo, flag=flag, expected_blockB_upper=round(0.41761 * up, 1),
                      BTC_ETH_SOL_raw=int(sum(1 for s in sig if s.coin in ("BTC", "ETH", "SOL"))))
    return out

if __name__ == "__main__":
    base = CODE.parent; log = (base.parent / "PREREG-LOG.md").read_text(); h = hashlib.sha256((base / "PREREG.md").read_bytes()).hexdigest()
    if not any("winter-2 PREREG" in r and h in r for r in log.splitlines()): sys.exit("REFUSED: PREREG.md not logged; counts on real data come only after the prereg row.")
    import wc_common as W
    res = count(W.E.Market.from_snapshot()); (base / "APPENDIX-A-counts.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
