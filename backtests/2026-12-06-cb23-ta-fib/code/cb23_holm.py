"""CB-23 coin-level Holm for the four-gate chains (NOTE 3 C-o3): m = 14 (7 primaries x 2 coins) fixed. Pure functions; own copy of the CB-5 logic so CB-23 does not depend on another study's files."""
import math
M_FIXED = 14
P2_THR = 0.01; P4_LONG = 0.01; P4_SHORT = 0.05; OOS_LONG = 730

def holm_adjust(pvals, m=M_FIXED):
    p = [1.0 if (x is None or (isinstance(x, float) and math.isnan(x))) else float(x) for x in pvals]
    if len(p) > m: raise ValueError(f"{len(p)} tests exceed m = {m}: stop and report, never change m")
    pad = p + [1.0] * (m - len(p)); order = sorted(range(m), key=lambda i: pad[i]); adj = [0.0] * m; run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * pad[i])); adj[i] = run
    return adj[:len(p)]

def thr4(oos_bars): return P4_LONG if oos_bars >= OOS_LONG else P4_SHORT

def evaluate_chains(results, oos_bars, m=M_FIXED):
    """results {key: four_gates_event output or None}; oos_bars {key: bars - W}. Gate 2 Holm over the gate-2 raw p (no p -> 1); a chain failing gate 1 or the adjusted
    gate 2 enters gate 4 as p = 1. Pass = G1 and adjusted G2 < 0.01 and G3 passed and adjusted G4 < thr(oos)."""
    keys = list(results)
    if len(keys) > m: raise ValueError(f"{len(keys)} tests exceed m = {m}")
    r = {k: (results[k] or {}) for k in keys}
    p2 = [r[k].get("G2", {}).get("p") if r[k].get("G1", {}).get("passed") else None for k in keys]; a2 = holm_adjust(p2, m); reach4 = {}
    for k, a in zip(keys, a2): reach4[k] = bool(r[k].get("G1", {}).get("passed") and a < P2_THR and r[k].get("G3", {}).get("passed") is True)
    p4 = [r[k].get("G4", {}).get("p") if reach4[k] else None for k in keys]; a4 = holm_adjust(p4, m); out = {}
    for k, x2, y2, x4, y4 in zip(keys, p2, a2, p4, a4):
        thr = thr4(oos_bars[k]); g = r[k]
        out[k] = dict(g1=g.get("G1", {}).get("passed"), p2_raw=x2, p2_adj=y2, g2_adj_pass=bool(g.get("G1", {}).get("passed") and y2 < P2_THR), g3=g.get("G3", {}).get("passed"),
                      p4_raw=x4, p4_adj=y4, thr4=thr, g4_adj_pass=bool(reach4[k] and y4 < thr), raw_chain_pass=g.get("passed_all"),
                      passed_all_adjusted=bool(reach4[k] and y4 < thr), stopped_at=g.get("stopped_at"), m=m)
    return out
