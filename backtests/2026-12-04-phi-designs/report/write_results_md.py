"""Build results.md for phi-designs with Overseer 3 report-only fields (AMENDMENT-1).

Does not change locked code. Reads results-train.json, results-holdout.json,
results.json (from locked final_phi.py), saved trade and equity CSVs, and
report/dsr-at-nstar-*.json. Also calls locked stats.dsr at n=7 and n=314
from the same CSVs and set var_sr. Missing figures are written 'not measured'.
Numbers are never rounded up (same g-format as locked final_phi.py).
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
WINTER = Path("<brain-root>/backtests/2026-12-04-winter-cycle")
R2_STATS = Path("<brain-root>/backtests/round2-2026-12/code/stats.py")
STATS_SHA = "8b8c6efe1fa9a31b7a2c6d30df517733043e1eedbfe293e74af0aa0a1bb41031"
VARIANTS = (
    "PHI-TIME-4h",
    "PHI-TIME-1d",
    "PHI-SWING-4h-ST",
    "PHI-SWING-4h-S",
    "PHI-SWING-4h-T",
    "PHI-CONF-4h",
    "PHI-NEST-4h",
)
CX = {n: "CX-" + n for n in VARIANTS}
TWIN = "same entries as the other family, differs only in exit; not independent confirmation"
SET_N = 7
FLOOR_N = 209
PRIOR_N = 314
NSTAR = 330


def fmt(x, nd=6):
    if x is None:
        return "not measured"
    if isinstance(x, bool):
        return "yes" if x else "no"
    if isinstance(x, float):
        if not math.isfinite(x):
            return "not measured"
        return f"{x:.{nd}g}"
    return str(x)


def load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def load_locked_dsr():
    got = hashlib.sha256(R2_STATS.read_bytes()).hexdigest()
    if got != STATS_SHA:
        raise SystemExit(f"REFUSED: locked stats.py sha mismatch: {got}")
    sys.path.insert(0, str(R2_STATS.parent))
    import stats as ST
    return ST.dsr


def series_from_csv(path: Path) -> np.ndarray:
    df = pd.read_csv(path)
    if df.shape[1] == 1:
        return df.iloc[:, 0].to_numpy(dtype=float)
    return df.iloc[:, -1].to_numpy(dtype=float)


def extra_dsr(block: str, var_sr: float, dsr_fn) -> dict:
    out = {}
    for name in VARIANTS:
        csv = BASE / "results" / name / f"equity_daily_returns-{block}.csv"
        if not csv.exists():
            out[name] = {"dsr7": None, "dsr314": None}
            continue
        r = series_from_csv(csv)
        out[name] = {
            "dsr7": dsr_fn(r, SET_N, var_sr).get("dsr"),
            "dsr314": dsr_fn(r, PRIOR_N, var_sr).get("dsr"),
        }
    return out


def rr_stats(trades_csv: Path):
    if not trades_csv.exists():
        return dict(median_stop_pct=None, median_cost_R=None, mean_net_R=None, n_scored=0, note="not measured (trade file missing)")
    df = pd.read_csv(trades_csv)
    if len(df) == 0:
        return dict(median_stop_pct=None, median_cost_R=None, mean_net_R=None, n_scored=0, note="not measured (no scored trades)")
    side = df["side"] if "side" in df.columns else 1.0
    sd = (df["entry"] - df["stop"]) * side
    stop_pct = (sd / df["entry"]) * 100.0
    denom = (sd * df["qty"]).replace(0, np.nan)
    cost_R = df["cost"] / denom
    net_R = df["net"] / denom
    return dict(
        median_stop_pct=float(stop_pct.median()) if stop_pct.notna().any() else None,
        median_cost_R=float(cost_R.median()) if cost_R.notna().any() else None,
        mean_net_R=float(net_R.mean()) if net_R.notna().any() else None,
        n_scored=int(len(df)),
        note="-",
    )


def overlap(phi_csv: Path, cx_csv: Path):
    if not phi_csv.exists() or not cx_csv.exists():
        return dict(n_phi=None, n_cx=None, shared_entries=None, shared_roundtrips=None, measured=False)
    a = pd.read_csv(phi_csv)
    b = pd.read_csv(cx_csv)
    ka = set(zip(a["coin"], a["fill_t"], a["entry"]))
    kb = set(zip(b["coin"], b["fill_t"], b["entry"]))
    ta = set(zip(a["coin"], a["fill_t"], a["entry"], a["exit_t"], a["exit"]))
    tb = set(zip(b["coin"], b["fill_t"], b["entry"], b["exit_t"], b["exit"]))
    return dict(
        n_phi=int(len(a)),
        n_cx=int(len(b)),
        shared_entries=int(len(ka & kb)),
        shared_roundtrips=int(len(ta & tb)),
        measured=True,
    )


def insuff(nA, nB):
    return (nA or 0) < 100 or (nB or 0) < 100


def dsr_pair(dsr_json, name):
    if not dsr_json or name not in dsr_json.get("per", {}):
        return None, None
    rec = dsr_json["per"][name]
    return rec.get("dsr_floor"), rec.get("dsr_nstar")


def main():
    A = load(BASE / "results-train.json")
    B = load(BASE / "results-holdout.json")
    F = load(BASE / "results.json")
    dsrA = load(BASE / "report" / "dsr-at-nstar-train.json")
    dsrB = load(BASE / "report" / "dsr-at-nstar-holdout.json")
    if not A or not B:
        raise SystemExit("REFUSED: results-train.json and results-holdout.json are required")
    nstar = (dsrA or {}).get("n_trials_nstar") or NSTAR
    if nstar != NSTAR:
        # still report the value the official script used
        pass
    dsr_fn = load_locked_dsr()
    extraA = extra_dsr("train", A["set"]["var_sr"], dsr_fn)
    extraB = extra_dsr("holdout", B["set"]["var_sr"], dsr_fn)
    pboA = (A["set"].get("pbo") or {}).get("pbo")
    pboB = (B["set"].get("pbo") or {}).get("pbo")
    flagged = []
    for n in VARIANTS:
        nA = A["variants"][n]["rows"]["pf"]["n"]
        nB = B["variants"][n]["rows"]["pf"]["n"]
        if insuff(nA, nB):
            flagged.append(f"{n} (A n={nA}, B n={nB})")

    lines = []
    a = lines.append
    a("# PHI-DESIGNS results")
    a("")
    a("BACKTEST ONLY.")
    a("BLOCK B (holdout) was viewed by earlier work and is information-only; it can fail a variant or keep it at its label, never promote it.")
    a("BLOCK A is mixed (2022-01-01..2024-01-01 17:00 UTC viewed by earlier studies; 2017–2021 is not known to be viewed).")
    a("SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not.")
    a("The 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed; this set inherits it.")
    a("The four designs are the team's specs, not Winter's literal method.")
    a("Historical spreads are a 2026-12-03 proxy (Coinbase prices with Kraken costs; 8 coins use the fee-only 1.60% lower bound).")
    a(TWIN + ".")
    a("")
    a("PREREG sha 6ac2bd786b9905522b86499d9152dc0fd78e8e348bd177439142972590707c71; CODE-HASHES sha f770bc55bc37c5daaa3f3e62d8947c343b9d165e417aab74608cdc256c859e23.")
    a("Amendment 1 (O3 report-only) sha 838c309a467657ff94a35563c4b2b6568feea999deac86066628da2cd7094350.")
    a(f"Holm m = 7 (unchanged). DSR is reported at n=7 (set), n=209 (coded G6 floor), n=314 (prior high on the log), and N* = {nstar} (highest cumulative on the report date: four-mood RUN COMPLETE row 2026-12-05 11:51 MST, code raised itself to 330 via effective configs). Binding DSR gate for a CANDIDATE is DSR >= 0.95 at N* = {nstar}.")
    a(f"PBO (set, CSCV S=16): Block A {fmt(pboA)}, Block B {fmt(pboB)}. Near-empty series flagged in PBO and G7: {', '.join(flagged) if flagged else 'none'}. All 7 series remain in Holm, DSR and PBO; Holm m stays 7.")
    a(f"var_sr (set, from saved results): Block A {fmt(A['set'].get('var_sr'))}, Block B {fmt(B['set'].get('var_sr'))}.")
    a("Mtime-versus-log: PREREG.md and the code files carry mtime 23:16 MST, later than the 22:42 lock row; the sha equals the logged sha and is authoritative, not the mtime.")
    a("SOURCES.md sha at run start 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825, recorded next to the sha cited at lock, f70d2903.")
    a("Kraken spread CSV sha fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581.")
    a("Binance.US taker from parser rule 2 (0.0002 per side). BUS rows are sensitivity only and never rescue a failure.")
    a("Joint Holm over 20 variants (13 winter-cycle + 7 phi-designs): not measured (winter-cycle results JSON not present at report time). No de-duplication of trial counts. A pass in this set is never cited as confirming a CX-* result.")
    a("")
    a("## Per-variant results (pass/fail = Kraken-primary cost row)")
    a("")
    a("| variant | label | block | trades | win rate | total return pf | max DD pf | Sharpe (daily, ann. 365) | cluster t (clusters) | trade t | mean net/trade pf | mean 2x | Holm p | ctrl p (placebo / random / shuffle) | DSR n=7 | DSR floor (209) | DSR 314 | DSR N*=330 | gates passed (coded) | notes |")
    a("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")

    verdicts = {}
    for n in VARIANTS:
        label = A["variants"][n].get("label") or A["set"]["per"][n]["label"]
        nA = A["variants"][n]["rows"]["pf"]["n"]
        nB = B["variants"][n]["rows"]["pf"]["n"]
        dsrA_floor, dsrA_star = dsr_pair(dsrA, n)
        dsrB_floor, dsrB_star = dsr_pair(dsrB, n)
        v_locked = None
        if F and n in F.get("variants", {}):
            v_locked = F["variants"][n].get("verdict")
        if insuff(nA, nB):
            v = "INSUFFICIENT SAMPLE and FAIL"
        elif (dsrA_star is not None and dsrA_star < 0.95) or (dsrB_star is not None and dsrB_star < 0.95):
            if v_locked and (v_locked.startswith("CANDIDATE") or "information-only pass" in v_locked):
                v = "FAIL (DSR at N*)"
            else:
                v = v_locked if v_locked else "FAIL"
        else:
            v = v_locked if v_locked else "not measured"
        verdicts[n] = v
        for blk, R, extra, d_floor, d_star in (
            ("A", A, extraA, dsrA_floor, dsrA_star),
            ("B (info-only)", B, extraB, dsrB_floor, dsrB_star),
        ):
            r = R["variants"][n]
            pf = r["rows"]["pf"]
            cp = r.get("ctrl_ps") or {}
            SS = R["set"]["per"][n]
            notes = list(SS.get("notes") or [])
            if (pf["n"] or 0) < 100 and "INSUFFICIENT SAMPLE" not in " ".join(notes):
                notes.append("INSUFFICIENT SAMPLE")
            md_notes = "; ".join(notes) if notes else "-"
            holm = R["set"]["holm_adj"][n]
            a(
                f"| {n} | {label} | {blk} | {pf['n']} | {fmt(pf.get('win'))} | {fmt(r['book']['pf']['total_return'])} | {fmt(r['book']['pf']['max_dd'])} | "
                f"{fmt(r.get('sharpe_ann365_pf'))} | {fmt(pf['t'])} ({pf['n_clusters']}) | {fmt(pf.get('trade_t'))} | {fmt(pf['mean'])} | "
                f"{fmt(r['rows']['pf2x']['mean'])} | {fmt(holm)} | {fmt(cp.get('primary_placebo'))} / {fmt(cp.get('random_entry'))} / {fmt(cp.get('shuffle'))} | "
                f"{fmt(extra[n].get('dsr7'))} | {fmt(d_floor)} | {fmt(extra[n].get('dsr314'))} | {fmt(d_star)} | {SS['gates']['passed']} | {md_notes} |"
            )
        a(f"| {n} | verdict | - | {v} | | | | | | | | | | | | | | | {TWIN} |")

    a("")
    a("## Net R:R (counts and ratios only; not a gate)")
    a("Gross R:R is exactly 1.5 (2.0 ATR stop, 3.0 ATR target). Formulas as in Amendment 1 section 5.")
    a("")
    a("| variant | block | scored trades | median stop distance % | median pass/fail cost in R | mean R multiple net of cost |")
    a("|---|---|---|---|---|---|")
    for n in VARIANTS:
        for blk, fname in (("A", "train"), ("B (info-only)", "holdout")):
            st = rr_stats(BASE / "results" / n / f"trades-{fname}.csv")
            a(f"| {n} | {blk} | {st['n_scored']} | {fmt(st['median_stop_pct'])} | {fmt(st['median_cost_R'])} | {fmt(st['mean_net_R'])} |")

    a("")
    a("## CX / phi twin overlap (counts only, from saved trade files)")
    a("Entry key = (coin, fill_t, entry). Round-trip key adds (exit_t, exit). Exits differ by design, so round-trip overlap is not a confirmation test. Missing CX files: not measured.")
    a("")
    a("| variant | block | n PHI trades | n CX trades | shared entries | shared round trips |")
    a("|---|---|---|---|---|---|")
    for n in VARIANTS:
        for blk, fname in (("A", "train"), ("B (info-only)", "holdout")):
            ov = overlap(BASE / "results" / n / f"trades-{fname}.csv", WINTER / "results" / CX[n] / f"trades-{fname}.csv")
            if not ov["measured"]:
                a(f"| {n} | {blk} | not measured | not measured | not measured | not measured |")
            else:
                a(f"| {n} | {blk} | {ov['n_phi']} | {ov['n_cx']} | {ov['shared_entries']} | {ov['shared_roundtrips']} |")

    a("")
    a("## Cost rows (Kraken primary pf and 2x; BUS sensitivity only)")
    a("")
    a("| variant | block | row | trades | mean net/trade | total return | max DD |")
    a("|---|---|---|---|---|---|---|")
    row_order = ("pf", "pf2x", "maker", "gross", "bus", "bus2x", "ref070", "ref140")
    row_note = {
        "pf": "Kraken primary (pass/fail)",
        "pf2x": "Kraken 2x hurdle",
        "maker": "maker sensitivity",
        "gross": "gross (no fee) sensitivity",
        "bus": "Binance.US sensitivity only",
        "bus2x": "Binance.US 2x sensitivity only",
        "ref070": "ref 0.70% sensitivity",
        "ref140": "ref 1.40% sensitivity",
    }
    for n in VARIANTS:
        for blk, R in (("A", A), ("B (info-only)", B)):
            rows = R["variants"][n]["rows"]
            book = R["variants"][n]["book"]
            for row in row_order:
                if row not in rows:
                    a(f"| {n} | {blk} | {row_note.get(row, row)} | not measured | not measured | not measured | not measured |")
                    continue
                sc = rows[row]
                bk = book.get(row) or {}
                a(f"| {n} | {blk} | {row_note.get(row, row)} | {sc.get('n', 'not measured')} | {fmt(sc.get('mean'))} | {fmt(bk.get('total_return'))} | {fmt(bk.get('max_dd'))} |")

    a("")
    a("## Buy-and-hold baselines")
    if F and F.get("buy_hold"):
        a("```")
        a(json.dumps(F["buy_hold"], indent=1, default=str))
        a("```")
    else:
        a("not measured (results.json from locked final step not present)")

    a("")
    a("## Descriptive windows (from locked final_phi.py; fresh $1,000 book; no p-value, no gate)")
    if F:
        a("| variant | window | pf net $ (n) | 2x net $ | maker net $ | gross net $ | Binance.US net $ (sensitivity) | Binance.US 2x net $ | max DD pf |")
        a("|---|---|---|---|---|---|---|---|---|")
        for n in VARIANTS:
            windows = (F["variants"].get(n) or {}).get("windows") or {}
            if not windows:
                a(f"| {n} | not measured | not measured | not measured | not measured | not measured | not measured | not measured | not measured |")
                continue
            for w, o in windows.items():
                a(
                    f"| {n} | {w} | {fmt(o['pf']['net_usd'])} ({o['pf']['n']}) | {fmt(o['pf2x']['net_usd'])} | {fmt(o['maker']['net_usd'])} | {fmt(o['gross']['net_usd'])} | "
                    f"{fmt((o.get('bus') or {}).get('net_usd'))} | {fmt((o.get('bus2x') or {}).get('net_usd'))} | {fmt(o['pf']['max_dd'])} |"
                )
    else:
        a("not measured")

    a("")
    a("## Verdict summary")
    a("")
    a("| variant | label | verdict | twin note |")
    a("|---|---|---|---|")
    for n in VARIANTS:
        label = A["variants"][n].get("label") or A["set"]["per"][n]["label"]
        a(f"| {n} | {label} | {verdicts[n]} | {TWIN} |")

    a("")
    a("No variant in this set is independent confirmation of a winter-cycle CX result.")
    dest = BASE / "results.md"
    dest.write_text("\n".join(lines) + "\n")
    print(f"wrote {dest}")


if __name__ == "__main__":
    main()
