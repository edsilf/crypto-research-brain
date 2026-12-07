"""Corrected pooled buy-and-hold for CB-5 (one entry and one exit cost).

Harness v2 `hx_pool.buy_and_hold_pooled` is not edited and stays byte-identical. Its docstring says
"one entry and one exit cost", but `bar_net` only charges a change of position, and the position never
returns to zero inside the block, so only the entry side is charged. This module charges the exit side
on each sleeve's last bar of the block (liquidation at that close), which is what the docstring
describes. Both figures are always shown; this one is the corrected baseline. Descriptive only: not a
gate, never used for selection.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "_harness"))
import hx_core as H, hx_pool as P

DAY = 86400
CORRECTION_NOTE = ("Correction note: hx_pool.buy_and_hold_pooled (harness v2, not edited) charges the entry cost only, "
                   "although its docstring says one entry and one exit. The corrected baseline (code/cb5_bh_fix.py) "
                   "charges both. Both figures are shown; the corrected figure is the one used as the buy-and-hold comparison.")

def daily_net(coins, which, cost_mult=1.0, with_exit=True):
    """equal-sleeve daily net-return series of a buy-and-hold over Block `which`. with_exit charges the exit side
    on each sleeve's last bar of the block. Returns dict(x, days, lo, last_effect) where last_effect[d] is the
    equal-sleeve mean of (-cs) on sleeves whose last bar falls on day d, else 0 (the exact exit-cost effect on that day)."""
    lo, nd = P._day_index(coins, which); acc = np.zeros(nd); cnt = np.zeros(nd); acc_ex = np.zeros(nd)
    for name, v in coins.items():
        a0, a1 = P._span(v, which)
        if a1 <= a0: continue
        hold = np.zeros(len(v["c"])); hold[a0:a1] = 1.0; R = H.bar_returns(v["o"], v["c"]); cs = cost_mult * v["cs"]
        net = H.bar_net(hold, R, cs)[a0:a1].copy()
        di = (np.asarray(v["ts"][a0:a1]) // DAY - lo).astype(int)
        if with_exit:
            net[-1] -= cs; acc_ex[di[-1]] -= cs
        acc[di] += net; cnt[di] += 1
    ok = cnt > 0; x = acc[ok] / cnt[ok]; effect = np.zeros_like(x); effect[:] = (acc_ex[ok] / cnt[ok])
    return dict(x=x, days=int(ok.sum()), lo=lo, last_effect=effect, with_exit=with_exit)

def stats_of(x, with_exit):
    return dict(sharpe=H.sharpe_ann(x), total_return=H.total_return(x), max_dd=H.max_drawdown(x), days=int(len(x)), with_exit=with_exit)

def buy_and_hold_pooled_corrected(coins, which, cost_mult=1.0):
    """corrected baseline: one entry and one exit cost, same cost rule as the study. Returns the same keys as
    hx_pool.buy_and_hold_pooled, plus with_exit=True and daily last_effect."""
    d = daily_net(coins, which, cost_mult, True); s = stats_of(d["x"], True); s["last_effect"] = d["last_effect"]; return s

def buy_and_hold_both(coins, which, cost_mult=1.0):
    """corrected (entry+exit), harness (entry only), and the exact exit-cost effect (corrected daily series minus harness daily series)."""
    c = daily_net(coins, which, cost_mult, True); h = daily_net(coins, which, cost_mult, False)
    return dict(corrected=stats_of(c["x"], True), harness=stats_of(h["x"], False),
                exit_effect_daily=c["x"] - h["x"], last_effect=c["last_effect"],
                totals=dict(corrected=float(np.prod(1.0 + c["x"]) - 1.0), harness=float(np.prod(1.0 + h["x"]) - 1.0)),
                note=CORRECTION_NOTE)

# alias used by the report and the what-if
def bh_pooled_block(coins, which, cost_mult=1.0, with_exit=True):
    d = daily_net(coins, which, cost_mult, with_exit); return stats_of(d["x"], with_exit)
