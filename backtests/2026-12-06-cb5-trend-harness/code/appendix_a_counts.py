"""Appendix A (counts only): Block A trade counts per config and per series for the 74 CB-5 configs. No return, P&L, win or statistic is computed or written.
Block B is not counted. usage: PYTHONDONTWRITEBYTECODE=1 python3 appendix_a_counts.py"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "<brain-root>/backtests/_harness")
import numpy as np, hx_core as H, hx_gates as G, cb5_data as D
coins = D.load_series(); out = dict(series={}, configs={}, four_gate_series=[], thresholds=dict(under=100, at_risk=240, note="Block A n < 100 UNDERPOWERED-BY-COUNT; 100 <= n < 240 AT-RISK (Block B expected < 100 at B/A = 0.4176); n >= 240 OK-BY-COUNT"))
for name, v in coins.items(): out["series"][name] = dict(block_a_bars=v["a_end"], block_b_bars=len(v["ts"]) - v["a_end"], measured_cost=v["measured"])
out["four_gate_series"] = [n for n, v in coins.items() if v["a_end"] >= G.W_DEFAULT + 365]
for fam in ("EMA", "DON", "TSMOM"):
    for cfg in G.make_grid(fam):
        per = {}; tot = 0
        for name, v in coins.items():
            if v["a_end"] < 3: continue
            hold = G.holds_for(cfg, v["c"]); R = H.bar_returns(v["o"], v["c"]); t = H.trades(hold, R, 0.0, 0, v["a_end"])   # cost 0: counts only
            n = int((t["open"] == 0).sum()); per[name] = n; tot += n
        flag = "UNDERPOWERED-BY-COUNT" if tot < 100 else ("AT-RISK" if tot < 240 else "OK-BY-COUNT")
        out["configs"][cfg["name"]] = dict(block_a_trades=tot, flag=flag, per_series=per)
# family totals of the hold-nothing-else summary
for fam in ("EMA", "DON", "TSMOM"):
    ns = [v["block_a_trades"] for k, v in out["configs"].items() if k.startswith(fam)]
    out.setdefault("family_summary", {})[fam] = dict(configs=len(ns), min=min(ns), median=float(np.median(ns)), max=max(ns), under_100=sum(x < 100 for x in ns), at_risk=sum(100 <= x < 240 for x in ns), ok=sum(x >= 240 for x in ns))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "APPENDIX-A-counts.json"), "w") as f: json.dump(out, f, indent=1)
print(json.dumps(out["family_summary"], indent=1)); print("four-gate series:", out["four_gate_series"])
