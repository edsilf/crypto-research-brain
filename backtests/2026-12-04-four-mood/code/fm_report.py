"""four-mood report helpers, Amendment 4 items 2, 4, 5, 6, 8, 9 (2026-12-05). Pure functions on trade lists / daily equity; no data access."""
import numpy as np
from fm_params import rt, NON_COMPLIANT_LABEL, RR_NOT_ENFORCED_LABEL

SCREEN_PASS = "SCREEN PASS (viewed window, Coinbase prices / Kraken-cost proxy)"

def risk_report(trades):
    """item 2: entry risk = notional x stop_fraction / equity at entry"""
    rf = [t["risk_frac"] for t in trades if t.get("risk_frac") is not None]
    if not rf: return dict(n=0, median_risk_pct=None, max_risk_pct=None, share_cut_by_risk_cap=None, share_below_1_unit=None)
    return dict(n=len(rf), median_risk_pct=float(np.median(rf) * 100), max_risk_pct=float(np.max(rf) * 100),
                share_cut_by_risk_cap=float(np.mean([bool(t.get("risk_cut")) for t in trades if t.get("risk_frac") is not None])),
                share_below_1_unit=float(np.mean([bool(t.get("below_unit")) for t in trades if t.get("risk_frac") is not None])))

def exit_class(t):
    r = t.get("reason", "")
    if r in ("stop", "stop_gap"):
        s0 = t.get("stop0"); X = t.get("X")
        if s0 is not None and X is not None and t.get("side", "long") == "long" and X > s0 * (1 + 1e-12): return "trail"
        return "stop"
    if r in ("target", "target_gap"): return "target"
    if r == "time": return "time"
    return r or "other"

def r_report(trades, row="KRK_PF"):
    """item 4: per sub-strategy gross R-multiples against the initial risk, exit shares, KRK_PF cost in R (RT / initial stop fraction, median)"""
    out = {}
    for sub in sorted({t.get("sub", "?") for t in trades}):
        tr = [t for t in trades if t.get("sub", "?") == sub and t.get("stop0") is not None]
        R = []; cR = []; ex = {}
        for t in tr:
            E, X, s0 = t["E"], t["X"], t["stop0"]; sg = 1.0 if t.get("side", "long") == "long" else -1.0; risk = abs(E - s0)
            if not (risk > 0): continue
            R.append(sg * (X - E) / risk); cR.append(rt(t["coin"], row) / (risk / E)); k = exit_class(t); ex[k] = ex.get(k, 0) + 1
        R = np.array(R); w = R[R > 0]; l = R[R <= 0]
        out[sub] = dict(n=int(len(R)), mean_win_R=(float(w.mean()) if len(w) else None), mean_loss_R=(float(l.mean()) if len(l) else None),
                        payoff_ratio=(float(w.mean() / abs(l.mean())) if len(w) and len(l) and l.mean() != 0 else None),
                        exit_share={k: v / len(R) for k, v in sorted(ex.items())} if len(R) else {}, median_cost_in_R=(float(np.median(cR)) if cR else None))
    return out

def side_split(trades):
    """item 6: S1+RF long-only and short-only n, mean net, total net"""
    o = {}
    for sd in ("long", "short"):
        tr = [t for t in trades if t.get("side") == sd]; r = [t["ret"] for t in tr]
        o[sd] = dict(n=len(tr), mean_net_ret=(float(np.mean(r)) if r else None), total_net_usd=float(sum(t["net"] for t in tr)))
    return o

def s1_label(split):
    """item 6: better than 'SCREEN (shorts unmeasured)' only if the long side alone has mean net > 0 and total net > 0 (KRK_PF, same block)"""
    L = split["long"]
    return None if (L["n"] and L["mean_net_ret"] is not None and L["mean_net_ret"] > 0 and L["total_net_usd"] > 0) else "SCREEN (shorts unmeasured)"

def rf_extremes(segments, daily):
    """item 5: RF-HOLD worst segment, 1st percentile segment, max drawdown"""
    r = np.array([s["ret"] for s in segments], float)
    a = np.array([e for _, e in daily], float); mdd = float(((a - np.maximum.accumulate(a)) / np.maximum.accumulate(a)).min() * 100) if len(a) else None
    return dict(n_segments=int(len(r)), worst_segment_ret=(float(r.min()) if len(r) else None), p01_segment_ret=(float(np.percentile(r, 1)) if len(r) else None), max_dd_pct=mdd)

def loss_days(daily, thr=0.02):
    """item 9: number of Denver days with a daily equity loss of thr or more"""
    a = np.array([e for _, e in daily], float)
    if len(a) < 2: return 0
    return int(((a[1:] / a[:-1] - 1) <= -thr + 1e-15).sum())

def labels_line(labels):
    return " | ".join(f"{k}: {v}" for k, v in labels.items())

def member_labels(member):
    v = member.split("|")[0]; L = []
    if v == "RF-HOLD": L.append(NON_COMPLIANT_LABEL + "; info-only; Holm p = 1 forced; never a tradable or paper candidate on this prereg")
    if v in ("FM-CALM", "FM-NERV", "S2+RF"): L.append(RR_NOT_ENFORCED_LABEL)
    if v == "FM-FULL": L.append("CALM and NERVOUS legs: " + RR_NOT_ENFORCED_LABEL)
    return L

def write_md(path, mode, agg, res, labels, extra_head=""):
    lab = labels_line(labels); lines = [f"# four-mood results, {mode} (BACKTEST ONLY)", "", extra_head, "",
             f"Holm m = {agg['m']}; DSR n_trials = {agg.get('n_trials')} and cumulative {agg.get('n_trials_cum_gate')} (effective configs evaluated: {agg.get('effective_trials')}).", "",
             "| member | verdict | KRK_PF statistics | member labels | disclosures (every line) |", "|---|---|---|---|---|"]
    for m, x in agg["members"].items():
        r = res[m]; st = r["rows"]["KRK_PF"]; extra = "; ".join(member_labels(m) + ([x["s1_label"]] if x.get("s1_label") else []))
        lines.append(f"| {m} | {x['verdict']} | n={st['trades']} win={st.get('win_rate')} mean_net={st.get('primary_mean')} t_gate={st.get('primary_t')} total_net_usd={st.get('total_net_usd')} "
                     f"maxDD%={st.get('max_dd_pct')} Sharpe={st.get('sharpe')} B&H Sharpe={st['bh'].get('sharpe')} Holm p={x['holm_p']} DSR_m={x.get('dsr')} DSRcum={x.get('dsr_cum')} "
                     f"days_loss>=2%={r.get('report', {}).get('loss_days_2pct')} | {extra} | {lab} |")
    lines += ["", "## Team-limit book vs source as written (side by side, FM variants, row KRK_PF)", "",
              "The team-limit book is the scored one: 2% daily stop, 0.5% risk per trade sized from the stop distance, RANGING entries skipped when R:R at the fill is below 1.5. "
              "It carries the gates and Holm. The source-as-written book uses the prompt's own rules (3% daily kill, 1 unit = full equity, no R:R check). "
              "It is a descriptive comparison titled 'source as written, not team limits': no gate, no Holm slot, not counted in m.", "",
              "| member | team-limit: n / mean net / total net USD / max DD % / Sharpe / days loss>=2% | source as written, not team limits: n / mean net / total net USD / max DD % / Sharpe / days loss>=2% |",
              "|---|---|---|"]
    for m in agg["members"]:
        sw = res[m].get("report", {}).get("source_as_written")
        if not sw: continue
        st = res[m]["rows"]["KRK_PF"]; w = sw["rows"]["KRK_PF"]
        lines.append(f"| {m} | {st['trades']} / {st.get('primary_mean')} / {st.get('total_net_usd')} / {st.get('max_dd_pct')} / {st.get('sharpe')} / {res[m]['report'].get('loss_days_2pct')} | "
                     f"{w['trades']} / {w['mean_net_ret']} / {w['total_net_usd']} / {w['max_dd_pct']} / {w['sharpe']} / {w['loss_days_2pct']} |")
    lines += ["", "Never 'confirmed'. Sensitivity rows (KRK_MAKER, HL_*, BUS_TT*) and the source-as-written book never rescue a FAIL."]
    path.write_text("\n".join(lines) + "\n")
