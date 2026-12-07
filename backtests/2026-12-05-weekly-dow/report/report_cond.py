"""WEEKLY-DOW REPORT-ONLY layer (Overseer 3 review fe9b184f679de77e, conditions C1-C9). NOT part of the CODE LOCK; filed and hashed in PREREG-LOG before the train run.
Reads the locked outputs only (results/results.json, results-train.json, results-holdout.json, per-buy CSVs); changes no rule, gate, cost row or verdict.
Writes: results/results-core.md (copy of the locked final_wd.py output, chmod 444), results/results.md (conditions header + core + C2/C3/C6 blocks + C7 note),
and regenerates the regime chart with the C1 label in its title. Usage: python3 -B report/report_cond.py --review <hex> --cum N"""
import sys, json, shutil, argparse, os
sys.dont_write_bytecode = True
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(BASE / "code"))
import wd_common as W
import final_wd as FW
C1 = ("ACCUMULATION SCREEN (recurring-buy timing comparison). Not a stop-compliant trade signal: no stop, no 0.5% risk sizing, no R:R. It cannot become a trade signal, paper plan or live plan "
      "without a new prereg set, a written stop rule or the Owner’s own exemption, the 30-day paper step and the Owner’s approval.")
C5 = ["CONTAMINATED: M-0008 saw Block B and all weekday x hour cells; the author read M-0008's Block B numbers.", "INFO-ONLY HOLDOUT: Block B was already viewed.",
      "Block A is mixed: 2022-2023 viewed, 2017-2021 not known to be viewed.", "Split moved 2026-12-04 14:16 MST after outcomes existed (M-0008 Amendment 4, inherited).",
      "Survivorship: BTC, ETH, SOL are today's survivors.", "SOL not measured before 2021-06-17.", "Coinbase prices with Kraken costs (basis mismatch).",
      "Kraken spreads are one 2026-12-03 snapshot used for every year.", "BUS_TT and BUS_TT_2X rows: SENSITIVITY ONLY.", "Pooled max drawdown and Sharpe: not measured (per coin only)."]
C6LINE = "versus M1 includes a weekly-versus-monthly frequency effect; G5 and the same-day biweekly comparison are the weekday evidence"
LOWB = "{n} monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect."
def f(x, d=4):
    return "not measured" if x is None else f"{x:.{d}f}"
def usd(x): return "not measured" if x is None else (f"-${-x:,.2f}" if x < 0 else f"${x:,.2f}")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--review", required=True); ap.add_argument("--cum", type=int, required=True); a = ap.parse_args()
    R = Path(os.environ.get("WD_RESULTS_DIR", str(BASE / "results"))); res = json.loads((R / "results.json").read_text()); tr = json.loads((R / "results-train.json").read_text()); ho = json.loads((R / "results-holdout.json").read_text())
    A, B = tr["block_A"], ho["block_B"]; sA, sB = A["set"], B["set"]
    core = R / "results-core.md"
    if not core.exists(): shutil.copy(R / "results.md", core); os.chmod(core, 0o444)
    L = ["# WEEKLY-DOW results (BACKTEST ONLY)", "", f"**{C1}**", "", f"Overseer 3 review {a.review} (CLEARED-WITH-CONDITIONS, backtest only) and Lead Brain's key; conditions C1-C9 applied in this report layer (report/report_cond.py, filed before the run; no re-lock).", "",
         "## Labels (C5)", ""] + [f"- {x}" for x in C5] + ["", f"DSR was computed at N = {a.cum} (--cum-trials = max(359, highest cumulative count on PREREG-LOG at run time)); DSR at 359, 352 and 340 is in the tables and results.json (dsr_cum is at {a.cum}; dsr_352 and dsr_340 are stored; the 359 value is recomputed here from the saved series and saved var_sr). "
         "The DSR leave-one-out column is **descriptive only, no path into any verdict**.", ""]
    # C2
    L += ["## C2. Sample: buys and monthly clusters (the test unit is the Denver month)", "",
          "| variant | block | filled buys | monthly clusters | per-coin filled (BTC/ETH/SOL) | note |", "|---|---|---:|---:|---|---|"]
    for n in W.WEEKLY + W.BIWEEKLY:
        for blk, res_ in (("A", A), ("B", B)):
            v = res_["variants"][n]; nm = v["vs"]["M1"]["pf"]["n_months"]; pc = "/".join(str(v["coins"][c].get("n_filled", 0)) for c in ("BTC", "ETH", "SOL"))
            note = []
            if blk == "B": note.append(LOWB.format(n=nm))
            low = [c for c in ("BTC", "ETH", "SOL") if v["coins"][c].get("n_filled", 0) < 100]
            if low: note.append("per-coin rows " + ",".join(low) + ": INSUFFICIENT SAMPLE (no verdict)")
            if v["pooled"]["n_filled"] < 100: note.append(FW.PP.INSUFF)
            L.append(f"| {n} | {blk} | {v['pooled']['n_filled']} | {nm} | {pc} | {' ; '.join(note)} |")
    L += ["", "Per-coin rows with n under 100 buys carry INSUFFICIENT SAMPLE (no verdict), never FAIL. Block B has about 36 monthly clusters in every row.", ""]
    # C3
    L += ["## C3. DSR (gate on the as-registered variance over the 7 weekdays) and gate misses", "", f"| variant | DSR A at {a.cum} / 359 / 352 / 340 | DSR B at {a.cum} / 359 / 352 / 340 | leave-one-out A / B (descriptive only, no path into any verdict) | statement |", "|---|---|---|---|---|"]
    import wd_pipeline as PP
    ST = PP.ST; D359 = {}
    for blk, res_, st_ in (("A", A, sA), ("B", B, sB)):
        keys, M = PP._align(res_["series"], list(W.WEEKLY))
        for i, n in enumerate(W.WEEKLY): D359[(blk, n)] = ST.dsr(M[:, i], 359, st_["var_sr"]).get("dsr")
    for n in W.WEEKLY:
        pa, pb = sA["per"][n], sB["per"][n]; cells = []
        for blk, p in (("A", pa), ("B", pb)): cells.append(" / ".join(f(x, 4) for x in (p["dsr_cum"].get("dsr"), D359[(blk, n)], p["dsr_352"].get("dsr"), p["dsr_340"].get("dsr"))))
        st = []
        for blk, p in (("A", pa), ("B", pb)):
            g = {k: v for k, v in p["gates"].items() if k != "passed"}; miss = [k for k, v in g.items() if not v]
            if miss == [k for k in g if k.startswith("G6")]: st.append(f"Block {blk}: failed G6 on the as-registered var_sr over 7 days (all other gates passed)")
        L.append(f"| {n} | {cells[0]} | {cells[1]} | {f(pa['dsr_loo_descriptive'].get('dsr'), 4)} / {f(pb['dsr_loo_descriptive'].get('dsr'), 4)} | {'; '.join(st) or ''} |")
    L += ["", "A G6 miss is reported as 'failed G6 on the as-registered var_sr over 7 days'; no verdict is re-judged on leave-one-out.", ""]
    # C6
    L += ["## C6. Weekday versus frequency: any variant that beats M1", "", f"{C6LINE}.", "",
          "| block | variant | delta vs M1 (pooled net $) | G5 random-weekday p | G5 p x 7 (descriptive, not in a gate) | same-day biweekly: delta $ / t / sign-flip p | note |", "|---|---|---:|---:|---:|---|---|"]
    any_ = False
    for blk, res_ in (("A", A), ("B", B)):
        for n in W.WEEKLY:
            v = res_["variants"][n]; d = v["vs"]["M1"]["pf"].get("total")
            if d is None or d <= 0: continue
            any_ = True; p5 = v.get("p_random_weekday"); sm = v["vs"]["SAME"]["pf"]
            note = [C6LINE]
            if p5 is not None and p5 * 7 > 0.05: note.append("weekday-specificity not Holm-adjusted")
            L.append(f"| {blk} | {n} | {usd(d)} | {f(p5, 4)} | {f(min(1.0, p5 * 7) if p5 is not None else None, 4)} | {usd(sm.get('total'))} / {f(sm.get('t'), 2)} / {f(sm.get('p_sign'), 4)} | {'; '.join(note)} |")
    if not any_: L.append("| - | none | no weekly variant beat M1 on the pooled Kraken pf row in either block | | | | |")
    L += ["", "## C7. Paperwork (report-only; the PREREG-LOG row of 2026-12-05 ~13:4x MST governs)", "",
          "- The PREREG header says 'Written 13:30-13:55' but the file was hashed and logged at 13:27 MST; the log time governs.", "- The CODE LOCK row says 15 files but prereg/CODE-HASHES.sha256 has 16 lines (7 code, selftest-results, MANIFEST, 7 data files); the hashes file governs and 16/16 verify.",
          "- decisions.md now has a dated row (2026-12-05 13:12 MST, logged 13:37) for the Owner’s 1:12 PM request.", "", "---", "", "# Core report (locked final_wd.py output; also saved as results-core.md)", ""]
    L.append(core.read_text().replace("a pass is never 'confirmed'", "a pass is a SCREEN candidate only, never a finding")); (R / "results.md").write_text("\n".join(L))
    # chart with the C1 caption (same data and function as the locked report; title only)
    tabs = res["regime_split"]; t2 = {f"{b}:{n}": tabs[b][n] for b in tabs for n in tabs[b]}; groups = {}
    for b in ("block_A", "block_B"):
        if b in tabs:
            groups[f"{b} weekly (+M1, M2)"] = [f"{b}:{n}" for n in W.WEEKLY + ("M1", "M2") if n in tabs[b]]; groups[f"{b} biweekly (+B1)"] = [f"{b}:{n}" for n in W.BIWEEKLY + ("B1",) if n in tabs[b]]
    FW.chart(t2, groups, res["chart"], "WEEKLY-DOW regime split (Rising / Sideways / Falling), before and after Kraken fees. DESCRIPTIVE ONLY.\n" + __import__("textwrap").fill(C1, 150))
    print("wrote results.md, results-core.md, chart", res["chart"])
if __name__ == "__main__": main()
