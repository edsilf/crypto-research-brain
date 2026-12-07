"""Report layer for SA and FC (O3 review eed0a9f8482a1d42 conditions S1-S10, F1-F12). Reads results/<S>/results-{train,holdout}.json and the FC-3 regime-split md.
Only formats numbers already written by the locked driver; computes nothing new except status labels. Writes results/<S>/results.md. Run: python3 -B report/make_report.py"""
import json, re, sys
from pathlib import Path
SET = Path(__file__).resolve().parent.parent
def f(x, p=4, pct=False):
    if x is None: return "not measured"
    return f"{x*100:.{max(p-2,1)}f}%" if pct else f"{x:.{p}g}" if abs(x) < 1e-3 and x != 0 else f"{x:.{p}f}"
def g2(x): return "not measured" if x is None else f"{x:.2f}"
def load(S, st):
    p = SET / "results" / S / f"results-{st}.json"; return json.loads(p.read_text()) if p.exists() else None
SA_LAB = {"SA-FM-FULL": "RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target); can never pass",
          "SA-S2-LS": "R:R-NON-COMPLIANT SCREEN (rank exit, no fixed target); can never pass", "SA-V5-LS": "R:R-NON-COMPLIANT SCREEN (rank exit, no fixed target); can never pass"}
def sa_flag(n):
    for k, v in SA_LAB.items():
        if n.startswith(k): return v
    return ""
def status(S, n, r, g):
    if S == "FC":
        ne = r.get("neff_cluster")
        base = f"INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = {ne} < 100" if (ne is None or ne < 100) else None
    else:
        base = f"INSUFFICIENT SAMPLE (no verdict): n = {r['n']} < 100" if r["n"] < 100 else None
    fl = sa_flag(n) if S == "SA" else ""
    if base is None:
        failed = [k for k, v in g.items() if v is False and k != "passed"]
        base = ("gates passed (SCREEN candidate at most; forward confirmation required)" if g["passed"] else "FAIL (gates failed: " + ", ".join(failed) + ")")
    return base + (" | " + fl if fl else "")
HEAD = {"SA": ["NOT EXECUTABLE BY the Owner (Binance.US spot only; shorts/margin/perps unavailable). Research only; no paper or live without a new venue decision by the Owner and a new PREREG.",
               "FUNDING PROXY: OKX USDT-perp funding, not a US venue's funding. Best possible status is SCREEN 'CANDIDATE (SCREEN), viewed window, forward confirmation required'.",
               "Labels: SURVIVORSHIP (universe = 2026 coin list, eligibility point-in-time, membership not); mixed Block A; the 14:16 split move; SOL history note where SOL is used; Block B information-only (can fail, never promote); Kraken margin rates of 2026-12-05 applied to 2022-2026 (assumption); margin liquidation NOT MODELLED.",
               "SA-FM-FULL |BTC/|ETH/|SOL/|BASKET: RISK-RULE-NON-COMPLIANT SCREEN. SA-S2-LS and SA-V5-LS: R:R-NON-COMPLIANT SCREEN. They stay in Holm m = 20 and the DSR count. A short-leg pass needs G2s (short-only cluster t > 3) on >= 100 short trades."],
        "FC": ["NOT EXECUTABLE BY the Owner (perp short + spot carry unavailable on Binance.US). Research only.",
               "FUNDING PROXY: OKX USDT-perp funding, not a US venue's funding (OKX units); HL row sensitivity; Kraken Futures row descriptive (2025-12-03 on). Nothing OKX-funded counts toward any tradable use.",
               "RISK-RULE-NON-COMPLIANT SCREEN (no per-trade stop or 0.5% risk sizing; no R:R target; TOP25 may hold more than 5 pairs). Exchange liquidation and margin funding NOT MODELLED; forced exit at 80% of perp collateral is a proxy (margin_exit counts in the JSON).",
               "Coverage: Binance funding before 2020-01 NOT MEASURED; BitMEX NOT MEASURED; 13 of 236 TOP25 member coins NOT MEASURED (XMR, XPL, XRP, XTZ, YFII, YFI, ZBT, ZEC, ZEN, ZIL, ZRO, ZRX, 币安人生), never filled. SURVIVORSHIP: membership point-in-time from Binance Vision; venue listing survivorship remains. Coins missing from the spread CSV: cost LOWER BOUND.",
               "Block A entry counts were seen before the lock (counts only; FC-1/FC-2 design frozen 01:27 MST before the 13:08 counts). Binance data is DATA ONLY under the Owner’s typed message of 00:58:22 MST; FC rows quote FC-1 dd402a97, FC-2 a0360da2, FC-3 cd9ed33a.",
               "Binance Vision Dataset Terms v1.0 s4.1 allow personal historical backtesting; s4.2 bars live proprietary trading, so any paper or live step using anything derived from this data needs a fresh terms check. Block B information-only."]}
def table(S, d):
    r_, s_ = d["variants"], d["set"]; L = []
    cols = "| variant | n | win rate | total return | max DD | Sharpe (ann) | t (cluster) | t (trade) | Holm-adj p | DSR (n=%d) |" % d["meta"]["n_trials_cum"]
    sep = "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
    if S == "SA": cols += " n short | t short |"; sep += "---:|---:|"
    if S == "FC": cols += " N_eff cluster | N_eff weeks | entry weeks |"; sep += "---:|---:|---:|"
    L += [cols + " status |", sep + "---|"]
    for n, r in r_.items():
        g = s_["gates"][n]; row = f"| {n} | {r['n']} | {f(r['win_rate'],3,True)} | {f(r['total_return'],4,True)} | {f(r['max_dd'],4,True)} | {g2(r['sharpe_ann'])} | {g2(r['t_cluster'])} | {g2(r['t_trade'])} | {f(s_['holm_adj'].get(n),3)} | {f(s_['dsr'].get(n),3)} |"
        if S == "SA": row += f" {r.get('n_short','not measured')} | {g2(r.get('t_short'))} |"
        if S == "FC": row += f" {r.get('neff_cluster','not measured')} | {r.get('neff_weeks','not measured')} | {r.get('entry_weeks', r.get('neff_weeks','not measured'))} |"
        L.append(row + f" {status(S, n, r, g)} |")
    return L
def extras(S, d):
    L = ["", "Control p-values (random / shift / direction controls, from the locked code) and the equal-weight buy-and-hold baseline over the same block. A negative t means a negative mean trade return:", "", "| variant | ctrl random | ctrl shift | ctrl direction | buy-and-hold total return | B&H max DD | B&H Sharpe |", "|---|---:|---:|---:|---:|---:|---:|"]
    for n, r in d["variants"].items():
        c = r.get("ctrl_p") or {}; bh = (r.get("baselines") or {}).get("buy_hold") or {}
        L.append(f"| {n} | {f(c.get('random'),3)} | {f(c.get('shift'),3)} | {f(c.get('direction'),3)} | {f(bh.get('total_return'),4,True)} | {f(bh.get('max_dd'),4,True)} | {g2(bh.get('sharpe_ann'))} |")
    s = d["set"]; L += ["", f"Family: Holm m = {s['holm_m']}; DSR n_trials = {s['dsr_cum']} (log max at launch = 371); PBO = {json.dumps(s.get('pbo'))}."]
    return L
def build(S):
    tr, ho = load(S, "train"), load(S, "holdout"); out = [f"# {'SHORT-ALLOWED' if S=='SA' else 'FUNDING-CARRY'} results (shorts-futures set v2) BACKTEST ONLY", "",
        f"Review key: eed0a9f8482a1d42 (Overseer 3, CLEARED-WITH-CONDITIONS) + Lead Brain 14:03 MST row. CODE-HASHES d0a2d135, data manifest b6c3b733" + (", binance manifest fac89034" if S == "FC" else "") + ". Order: train (Block A, first 70%), then holdout once (Block B, last 30%, information-only). No parameter was tuned on either block; the designs were locked before the run.", ""]
    out += [f"- {h}" for h in HEAD[S]]
    out += ["- Costs as locked: " + ("spot leg >= 1.60% RT, perp leg >= 0.70% RT, PF_2X row must be > 0 for any pass; BUS / KRF / GROSS are sensitivity only." if S == "FC" else "Kraken PF fee row with the team floors; MARGIN and NOCARRY rows beside PRIMARY (see JSON mean_MARGIN / mean_NOCARRY).")]
    out += ["- Gate bar: >= 100 trades and t > 3 (cluster), Holm-adjusted p <= 0.05, controls, DSR >= 0.95, 2x-cost row > 0" + (", N_eff(cluster) >= 100 (O3 F3, enforced here in the report)" if S == "FC" else "") + ". FC-3 regime split and per-trade output are descriptive only and never touch a gate.", ""]
    for nm, d in (("Block A (train)", tr), ("Block B (holdout, information-only)", ho)):
        if not d: out += [f"## {nm}", "not measured (no result file)", ""]; continue
        m = d["meta"]; out += [f"## {nm}", f"Run finished {m['finished']}; block epoch {m['block']}; code-hashes {m['code_hashes_sha'][:8]}; data manifest {m['data_manifest_sha'][:8]}; prereg {m['prereg_sha'][:8]}; n_trials {m['n_trials_cum']}.", ""] + table(S, d) + extras(S, d) + [""]
    for st in ("train", "holdout"):
        p = SET / "results" / S / f"regime-split-{st}.md"
        out += [f"## Market conditions, Block {'A' if st=='train' else 'B'} ({st}): Rising / Sideways / Falling (FC-3, descriptive)", ""]
        out += [p.read_text(), f"Chart: findings/market-regimes/charts/shorts-futures-{S}_regime_split_{st}.png; per-trade files: results/{S}/per-trade-{st}-*.csv and trades-{st}-*.csv", ""] if p.exists() else ["not measured (regime split file missing; see regime-split-" + st + ".ERROR.txt if present)", ""]
    (SET / "results" / S / "results.md").write_text("\n".join(out) + "\n"); print("wrote", S)
if __name__ == "__main__":
    for S in (sys.argv[1:] or ["SA", "FC"]): build(S)
