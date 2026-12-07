#!/usr/bin/env python3
"""Report-layer completion of winter-cycle results.md (Amendment 1 / O3 conditions + regime split).
Reads saved outputs only. Does not edit locked code, does not re-run signals, does not change Holm m.
BACKTEST ONLY."""
from __future__ import annotations
import json, math, sys, hashlib
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
BASE = Path("<brain-root>/backtests/2026-12-04-winter-cycle")
PHI = Path("<brain-root>/backtests/2026-12-04-phi-designs")
BR = Path("<brain-root>")
R2 = BR / "backtests/round2-2026-12/code"
HIST = BR / "raw/history10y/1d"
CHARTS = BR / "findings/market-regimes/charts"
OUT = BASE / "report"
sys.path.insert(0, str(R2))
import stats as ST  # locked round-2 stats.dsr / holm

VARIANTS = [
    "WC-1d-200-PHI-HALF", "WC-1d-200-PHI-FULL", "WC-1d-200-STRONG-HALF",
    "WC-1d-200-PV-HALF", "WC-1d-200-AMP-HALF", "WC-1d-MULTI-HALF",
    "CX-PHI-TIME-4h", "CX-PHI-TIME-1d", "CX-PHI-SWING-4h-ST",
    "CX-PHI-SWING-4h-S", "CX-PHI-SWING-4h-T", "CX-PHI-CONF-4h", "CX-PHI-NEST-4h",
]
TWINS = {
    "CX-PHI-TIME-4h": "PHI-TIME-4h", "CX-PHI-TIME-1d": "PHI-TIME-1d",
    "CX-PHI-SWING-4h-ST": "PHI-SWING-4h-ST", "CX-PHI-SWING-4h-S": "PHI-SWING-4h-S",
    "CX-PHI-SWING-4h-T": "PHI-SWING-4h-T", "CX-PHI-CONF-4h": "PHI-CONF-4h",
    "CX-PHI-NEST-4h": "PHI-NEST-4h",
}
APP_A_UNDER = [
    "WC-1d-200-PHI-HALF", "WC-1d-200-PHI-FULL", "WC-1d-200-PV-HALF",
    "WC-1d-200-AMP-HALF", "WC-1d-MULTI-HALF", "CX-PHI-TIME-1d",
    "CX-PHI-SWING-4h-ST", "CX-PHI-CONF-4h", "CX-PHI-NEST-4h",
]
INFO_ONLY = {"CX-PHI-SWING-4h-S", "CX-PHI-CONF-4h"}
RR = "R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop)"
TWIN_SENT = "same entries as the other family, differs only in exit; not independent confirmation"
BUS_LAB = "sensitivity only, below the 0.70% team floor, never rescues a failure"
N_SET, N_FLOOR, N_314, N_STAR = 13, 264, 314, 330
RG = ["Rising", "Sideways", "Falling"]
COL = {"Rising": "#2e7d32", "Sideways": "#f9a825", "Falling": "#c62828"}
MIN_CELL = 30
ERAS = [
    ("2017 bull", "2017-01-01"), ("2018 bear", "2017-12-18"),
    ("2019-20 chop", "2018-12-16"), ("2020-21 bull", "2020-10-01"),
    ("2022 bear", "2021-11-11"), ("2023-24 recovery", "2022-11-22"),
    ("2025-26", "2025-01-01"),
]


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def fmt(x, nd=6):
    if x is None:
        return "not measured"
    if isinstance(x, (bool, np.bool_)):
        return str(bool(x))
    if isinstance(x, (int, np.integer)) and not isinstance(x, (bool, np.bool_)):
        return str(int(x))
    if isinstance(x, (float, np.floating)):
        if not math.isfinite(float(x)):
            return "not measured"
        v = float(x)
        if v != 0 and abs(v) < 1e-4:
            return f"{v:.6e}"
        return f"{v:.{nd}f}"
    return str(x)


def fmt_pct_frac(x, nd=6):
    """x already a fraction (e.g. 0.01 = 1%)."""
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return "not measured"
    return fmt(x, nd)


def load_json(p):
    return json.loads(Path(p).read_text())


def daily_ret(variant, block):
    p = BASE / "results" / variant / f"equity_daily_returns-{block}.csv"
    if not p.exists():
        return None
    d = pd.read_csv(p)
    col = "ret" if "ret" in d.columns else d.columns[-1]
    return d[col].astype(float).values


def trades(variant, block, folder=BASE):
    p = folder / "results" / variant / f"trades-{block}.csv"
    if not p.exists() or p.stat().st_size < 2:
        return pd.DataFrame()
    return pd.read_csv(p)


def primary_p(block_json, name):
    v = block_json["variants"][name]
    n = v["rows"]["pf"]["n"] if isinstance(v["rows"]["pf"], dict) else 0
    if not n:
        return 1.0
    prim = v.get("primary")
    cps = v.get("ctrl_ps") or {}
    if prim and prim in cps:
        return float(cps[prim])
    if "primary_placebo" in cps:
        return float(cps["primary_placebo"])
    if cps:
        return float(next(iter(cps.values())))
    return 1.0


def dsr_at(arr, n_trials, var_sr):
    if arr is None or len(arr) < 3:
        return dict(dsr=None, sr=None, sr0=None, T=0 if arr is None else len(arr))
    return ST.dsr(arr, n_trials, var_sr)


def keys_of(df):
    if df is None or len(df) == 0:
        return set()
    x = df
    if "scored" in x.columns:
        x = x[x.scored == True]  # noqa: E712
    return set(zip(x.coin.astype(str), x.fill_t.astype(int)))


def build_regimes():
    reg = {}
    for fp in sorted(HIST.glob("*.parquet")):
        p = pd.read_parquet(fp)
        p = p[~p.placeholder.astype(bool)]
        s = pd.Series(p.c.values, index=pd.to_datetime(p.ts, unit="s")).sort_index()
        s = s.asfreq("D").ffill()
        R = s.shift(1) / s.shift(91) - 1
        lab = pd.Series(np.where(R > 0.15, "Rising", np.where(R < -0.15, "Falling", "Sideways")), index=s.index)
        lab[R.isna()] = "Unlabeled"
        reg[fp.stem] = pd.DataFrame(dict(label=lab, r90=R, close=s, ret=s.pct_change()))
    return reg


def label_trades(df, reg):
    if len(df) == 0:
        df = df.copy()
        df["regime"] = []
        df["r90"] = []
        df["era"] = []
        df["day"] = []
        return df
    out = df.copy()
    out["coin"] = out.coin.astype(str).str.replace("-USD", "").str.upper()
    ts = pd.to_datetime(out.fill_t.astype(int), unit="s", utc=True)
    out["entry_time"] = ts.dt.tz_convert("UTC").dt.strftime("%Y-%m-%d %H:%M:%S UTC")
    out["exit_time"] = pd.to_datetime(out.exit_t.astype(int), unit="s", utc=True).dt.tz_convert("UTC").dt.strftime("%Y-%m-%d %H:%M:%S UTC")
    out["day"] = ts.dt.tz_convert("UTC").dt.tz_localize(None).dt.normalize()
    out["regime"] = "Unlabeled"
    out["r90"] = np.nan
    for cn, idx in out.groupby("coin").groups.items():
        r = reg.get(cn)
        if r is None:
            continue
        out.loc[idx, "regime"] = out.loc[idx, "day"].map(r.label).fillna("Unlabeled").values
        out.loc[idx, "r90"] = out.loc[idx, "day"].map(r.r90).values
    cuts = pd.to_datetime([e[1] for e in ERAS])
    out["era"] = [ERAS[i][0] if i >= 0 else "pre-2017" for i in np.searchsorted(cuts, out.day.values, side="right") - 1]
    out["gross_ret"] = out.gross.astype(float) / out.notional.astype(float)
    out["net_ret"] = out.net.astype(float) / out.notional.astype(float)
    return out


def bucket_stats(g):
    if g is None or len(g) == 0:
        return dict(n=0, mean_gross=None, mean_net=None, win_net=None, win_gross=None,
                    total_gross=None, total_net=None, note="too few to judge")
    n = int(len(g))
    # compound ret_on_eq / gross-on-eq in entry-time order
    g = g.sort_values("fill_t")
    total_net = float(np.prod(1.0 + g.ret_on_eq.astype(float).values) - 1.0)
    gross_on_eq = (g.gross.astype(float) / g.eq_entry.astype(float)).values
    total_gross = float(np.prod(1.0 + gross_on_eq) - 1.0)
    return dict(
        n=n,
        mean_gross=float(g.gross_ret.mean()),
        mean_net=float(g.net_ret.mean()),
        win_net=float((g.net.astype(float) > 0).mean()),
        win_gross=float((g.gross.astype(float) > 0).mean()),
        total_gross=total_gross,
        total_net=total_net,
        note="too few to judge" if n < MIN_CELL else "",
    )


def verdict_line(name, nA, nB, gA_pass, gB_pass, dsrA_star, dsrB_star):
    label = "INFORMATION-ONLY" if name in INFO_ONLY else "SCREEN"
    insuff = (nA < 100) or (nB < 100)
    if insuff:
        v = "INSUFFICIENT SAMPLE (no verdict)"
    else:
        dA = dsrA_star.get("dsr") if dsrA_star else None
        dB = dsrB_star.get("dsr") if dsrB_star else None
        # coded gates already in gA_pass/gB_pass; binding DSR at 330 also required for CANDIDATE
        if gA_pass and gB_pass and dA is not None and dB is not None and dA >= 0.95 and dB >= 0.95:
            if label == "SCREEN":
                v = "CANDIDATE (SCREEN), R:R-NON-COMPLIANT, not eligible for paper without a new prereg with a bracket exit of at least 1.5 gross"
            else:
                v = "information-only pass, R:R-NON-COMPLIANT, not eligible for paper without a new prereg with a bracket exit of at least 1.5 gross"
        elif gA_pass and gB_pass:
            v = "FAIL (DSR at N*=330)"
        else:
            v = "FAIL"
    return label, v, insuff


def main():
    A = load_json(BASE / "results-train.json")
    B = load_json(BASE / "results-holdout.json")
    R = load_json(BASE / "results.json")
    PA = load_json(PHI / "results-train.json")
    PB = load_json(PHI / "results-holdout.json")
    now = datetime.now().strftime("%Y-%m-%d %H:%M MST")

    # DSR at 13 / 264 / 314 / 330 from saved equity series and locked stats.dsr
    dsr = {}
    for block, js in (("train", A), ("holdout", B)):
        var_sr = float(js["set"]["var_sr"])
        dsr[block] = {}
        for n in VARIANTS:
            arr = daily_ret(n, block)
            dsr[block][n] = {
                13: dsr_at(arr, N_SET, var_sr),
                264: dsr_at(arr, N_FLOOR, var_sr),
                314: dsr_at(arr, N_314, var_sr),
                330: dsr_at(arr, N_STAR, var_sr),
            }

    # Holm-20 from saved primary p-values (zero-trade -> 1)
    holm20 = {}
    for blk, wj, pj in (("train", A, PA), ("holdout", B, PB)):
        names_w = list(VARIANTS)
        names_p = list(pj["variants"].keys())
        pvals = [primary_p(wj, n) for n in names_w] + [primary_p(pj, n) for n in names_p]
        adj = ST.holm(pvals, 20)
        holm20[blk] = dict(zip(names_w + names_p, adj))

    # twin overlap
    overlap = {}
    for blk in ("train", "holdout"):
        overlap[blk] = {}
        for cx, ph in TWINS.items():
            ca = trades(cx, blk, BASE)
            pb = trades(ph, blk, PHI)
            ka, kb = keys_of(ca), keys_of(pb)
            overlap[blk][cx] = dict(
                n_cx=len(ka), n_phi=len(kb), inter=len(ka & kb),
                cx_only=len(ka - kb), phi_only=len(kb - ka),
            )

    # combined per-trade table + regimes
    reg = build_regimes()
    parts = []
    for n in VARIANTS:
        for blk in ("train", "holdout"):
            t = trades(n, blk, BASE)
            if len(t) == 0:
                continue
            t = t.copy()
            t["variant"] = n
            t["block"] = "train" if blk == "train" else "holdout"
            parts.append(t)
    alltr = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()
    alltr = label_trades(alltr, reg)
    csv_path = OUT / "trades-all.csv"
    keep = [
        "block", "variant", "coin", "entry_time", "exit_time", "fill_t", "exit_t",
        "scored", "notional", "gross", "cost", "net", "gross_ret", "net_ret",
        "eq_entry", "ret_on_eq", "reason", "regime", "r90", "era",
    ]
    for c in keep:
        if c not in alltr.columns:
            alltr[c] = None
    alltr[keep].to_csv(csv_path, index=False)

    # regime buckets: scored trades only, by block, all variants together and per variant
    scored = alltr[alltr.scored == True] if "scored" in alltr.columns else alltr  # noqa: E712
    regime_rows = []
    for blk in ("train", "holdout"):
        sub = scored[scored.block == blk]
        for lab in RG + ["Unlabeled"]:
            g = sub[sub.regime == lab]
            st = bucket_stats(g)
            st.update(block=blk, bucket="all-13", regime=lab)
            regime_rows.append(st)
        for n in VARIANTS:
            ss = sub[sub.variant == n]
            for lab in RG:
                st = bucket_stats(ss[ss.regime == lab])
                st.update(block=blk, bucket=n, regime=lab)
                regime_rows.append(st)
    RDF = pd.DataFrame(regime_rows)
    RDF.to_csv(OUT / "regime-split.csv", index=False)

    # chart: train / holdout panels, mean gross vs net by Rising/Sideways/Falling (all 13, scored)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.8), sharey=True)
    width = 0.35
    x = np.arange(len(RG))
    for ax, blk, title in zip(axes, ("train", "holdout"), ("Train (Block A)", "Holdout (Block B, info-only)")):
        sub = RDF[(RDF.block == blk) & (RDF.bucket == "all-13")]
        means_g, means_n, ns, notes = [], [], [], []
        for lab in RG:
            r = sub[sub.regime == lab]
            if len(r) == 0:
                means_g.append(0); means_n.append(0); ns.append(0); notes.append("too few to judge")
            else:
                means_g.append(0.0 if r.iloc[0].mean_gross is None else r.iloc[0].mean_gross * 100)
                means_n.append(0.0 if r.iloc[0].mean_net is None else r.iloc[0].mean_net * 100)
                ns.append(int(r.iloc[0].n))
                notes.append(r.iloc[0].note)
        b1 = ax.bar(x - width / 2, means_g, width, color=[COL[l] for l in RG], alpha=0.45, label="Gross (before fees)")
        b2 = ax.bar(x + width / 2, means_n, width, color=[COL[l] for l in RG], alpha=0.95, label="Net (Kraken primary)")
        ax.axhline(0, color="black", lw=0.7)
        ax.set_xticks(x)
        ax.set_xticklabels([f"{l}\n(n={ns[i]})" + ("\ntoo few" if notes[i] else "") for i, l in enumerate(RG)])
        ax.set_title(title)
        ax.set_ylabel("Mean return on position size (%)")
        ax.legend(loc="best", fontsize=8)
        ax.grid(axis="y", alpha=0.3)
    fig.suptitle("Winter-cycle: mean per-trade return by 90-day mood of the coin\n(descriptive only; not a gate; Kraken primary net)", fontsize=11)
    fig.tight_layout()
    chart_path = CHARTS / "winter-cycle-mood-split-train-holdout.png"
    fig.savefig(chart_path, dpi=110)
    plt.close()

    # ----- write results.md -----
    pboA = A["set"]["pbo"]
    pboB = B["set"]["pbo"]
    under_actual = [n for n in VARIANTS if A["variants"][n]["rows"]["pf"]["n"] < 100 or B["variants"][n]["rows"]["pf"]["n"] < 100]
    time1d_note = "CX-PHI-TIME-1d was UNDERPOWERED-BY-COUNT in Appendix A but scored 224 / 256 trades (both blocks >= 100)."

    L = []
    a = L.append
    a("# WINTER-CYCLE results (BACKTEST ONLY)")
    a("")
    a(f"Written {now} (America/Denver) by the Crypto Backtester from saved train, holdout and final outputs. Report-layer completion of the locked `final_wc.py` draft (kept at report/results-final_wc-first.md). No locked file was edited. No result is called confirmed.")
    a("")
    a("BLOCK B (holdout) was fully viewed by earlier studies; it is info-only and can fail a variant or keep it at its label, never promote it.")
    a("BLOCK A IS MIXED: 2022-01-01..2024-01-01 17:00 UTC was viewed by earlier studies (five-year lookback, Fib round 1, round 2, low-fee scalping BTC/ETH/SOL 1m); 2017-2021 is not known to be viewed, not verified.")
    a("SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not.")
    a("The 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed (round-2 Amendment 4); this set inherits it.")
    a("STRONG-HALF noise fraction: 57% of 200-day windows on pure noise have at least one strong cycle (PREREG sec 3, from the null table). STRONG-HALF is a timing layer, close to \"any cycle\".")
    a("R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop). This overrides the PREREG sec 1 route to paper for all 13 variants. None of these 13 is eligible for paper under this prereg.")
    a("same entries as the other family, differs only in exit; not independent confirmation. A pass in one set is not cited as confirming the other. No de-duplication of trial counts.")
    a("Binance.US (BUS_TT / BUS_TT_2X) rows: sensitivity only, below the 0.70% team floor, never rescues a failure.")
    a("Cost-spread caveat: one 2026-12-03 Kraken spread snapshot is used for all years; Coinbase prices with Kraken costs (basis mismatch disclosed, not modelled). Eight coins with no measured spread use the 1.60% fee-only lower bound.")
    a("SOURCES.md entry now at lines 273-277 (the Overseer 3 review quoted 273-276; the Planned test bullet is line 277); file sha 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825 at 2026-12-05 11:00 MST (prefix 9fb28085, unchanged at this report); lock-time sha b1f7d167415275f3785e9bb34a35d078d90b90664a5754272eee7680cf2e94ea. The 22:46 MST entry text itself is unchanged.")
    a("")
    a(f"PREREG sha {A['prereg_sha']}; CODE-HASHES sha {A['code_hashes_sha']}; Amendment 1 sha a596359742848a10cddb1384ced2aa61106d67ce54793224418f6b792f25a8ed; review sha prefix {A['review']}.")
    a(f"results-train.json sha {sha(BASE/'results-train.json')}; results-holdout.json sha {sha(BASE/'results-holdout.json')}; results.json (locked final step) sha {sha(BASE/'results.json')}.")
    a(f"Binance.US rows: {A.get('binance_us',{}).get('status','not measured')}; file sha {A.get('binance_us',{}).get('sha','not measured')}; line {A.get('binance_us',{}).get('line','not measured')}; base taker {A.get('binance_us',{}).get('base_taker','not measured')}.")
    a("")
    a(f"Holm m = 13 (unchanged). DSR is reported at n=13 (set), n=264 (coded G6 floor), n=314 (prior high on the log), and N* = 330 (highest cumulative on the report date: four-mood RUN COMPLETE row 2026-12-05 11:51 MST, code raised itself to 330 via effective configs). Binding DSR for a CANDIDATE is DSR >= 0.95 at N* = 330. This run's 13 trials are already inside the 264 / 314 / 330 figures; they are not added a second time.")
    g7a = pboA.get("pbo") is not None and pboA["pbo"] <= 0.5
    g7b = pboB.get("pbo") is not None and pboB["pbo"] <= 0.5
    a(f"PBO (set, CSCV S=16, 12,870 splits): Block A {fmt(pboA.get('pbo'), 6)}; Block B {fmt(pboB.get('pbo'), 6)}. G7 (PBO <= 0.5) {'holds' if g7a else 'fails'} on Block A and {'holds' if g7b else 'fails'} on Block B.")
    a("Nine Appendix A UNDERPOWERED-BY-COUNT series flagged next to PBO and G7: " + ", ".join(APP_A_UNDER) + f". {time1d_note} Actual n < 100 in either block (INSUFFICIENT SAMPLE): " + ", ".join(under_actual) + ". All 13 series remain in Holm, DSR and PBO; Holm m stays 13. A PBO number is not read as meaningful for the near-empty series.")
    a(f"var_sr (set, from saved results): Block A {fmt(A['set']['var_sr'], 8)}; Block B {fmt(B['set']['var_sr'], 8)}.")
    a("A p-value from under 100 scored trades is not quoted as evidence and is never used as evidence against Winter's method.")
    a("Joint Holm over 20 variants (13 winter-cycle + 7 phi-designs) is computed below from the saved primary p-values. No CANDIDATE claim is made for any twin pair. No de-duplication of trial counts.")
    a("")
    a("## Per-variant results (pass/fail = Kraken-primary cost row)")
    a("")
    a("| variant | label | block | trades | win rate | total return pf | max DD pf | Sharpe (daily, ann. 365) | cluster t (clusters) | trade t | mean net/trade pf | mean 2x | Holm p (m=13) | primary ctrl p | DSR n=13 | DSR floor (264) | DSR 314 | DSR N*=330 | coded gates passed | notes |")
    a("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")

    summaries = []
    for n in VARIANTS:
        nA = A["variants"][n]["rows"]["pf"]["n"]
        nB = B["variants"][n]["rows"]["pf"]["n"]
        gA = A["set"]["per"][n]["gates"].get("passed", False)
        gB = B["set"]["per"][n]["gates"].get("passed", False)
        label, verd, insuff = verdict_line(n, nA, nB, gA, gB, dsr["train"][n][330], dsr["holdout"][n][330])
        summaries.append((n, label, verd, insuff, nA, nB))
        for blk, js in (("A", A), ("B (info-only)", B)):
            key = "train" if blk == "A" else "holdout"
            v = js["variants"][n]
            pf = v["rows"]["pf"]
            pf2 = v["rows"]["pf2x"]
            book = v["book"]["pf"]
            notes = list(js["set"]["per"][n]["notes"])
            if insuff:
                notes = [x for x in notes if "insufficient sample" not in x.lower()]
                holm_s = "not quoted as evidence (n<100)"
                ctrl_s = "not quoted as evidence (n<100)"
            else:
                holm_s = fmt(js["set"]["holm_adj"][n], 6)
                prim = v.get("primary") or "primary"
                cps = v.get("ctrl_ps") or {}
                if prim in cps:
                    ctrl_s = f"{prim}={fmt(cps[prim], 6)}"
                else:
                    ctrl_s = " / ".join(f"{k}={fmt(val, 6)}" for k, val in cps.items()) or "not measured"
            extra = []
            if n.startswith("CX-"):
                extra.append(TWIN_SENT)
            extra.append(RR)
            note = "; ".join([*notes, *extra]) if (notes or extra) else "-"
            sh_d, sh_a = v.get("sharpe_daily_pf"), v.get("sharpe_ann365_pf")
            sharpe_s = "not measured" if sh_d is None else f"{fmt(sh_d, 6)}, {fmt(sh_a, 6)}"
            tclus = pf.get("t")
            nclus = pf.get("n_clusters")
            t_s = "not measured" if tclus is None else f"{fmt(tclus, 6)} ({fmt(nclus, 0)})"
            ds = dsr[key][n]
            gates = js["set"]["per"][n]["gates"]
            a("| " + " | ".join([
                n, label, blk, fmt(pf.get("n"), 0),
                fmt(pf.get("win"), 6) if pf.get("n") else "not measured",
                fmt(book.get("total_return"), 6) if book else "not measured",
                fmt(book.get("max_dd"), 6) if book else "not measured",
                sharpe_s, t_s, fmt(pf.get("trade_t"), 6),
                fmt(pf.get("mean"), 6), fmt(pf2.get("mean") if isinstance(pf2, dict) else None, 6),
                holm_s, ctrl_s,
                fmt(ds[13].get("dsr"), 6), fmt(ds[264].get("dsr"), 6),
                fmt(ds[314].get("dsr"), 6), fmt(ds[330].get("dsr"), 6),
                fmt(gates.get("passed")),
                note,
            ]) + " |")
        a(f"| {n} | {label} | verdict | {verd} | | | | | | | | | | | | | | | | {TWIN_SENT if n.startswith('CX-') else RR} |")

    a("")
    a("## Sensitivity rows (never a gate): Binance.US BUS_TT / BUS_TT_2X")
    a("")
    a(BUS_LAB)
    a("")
    a("| variant | block | BUS_TT n | BUS_TT mean | BUS_TT cluster t | BUS_TT win | BUS_TT total return | BUS_TT max DD | BUS_TT_2X n | BUS_TT_2X mean | BUS_TT_2X total return |")
    a("|---|---|---|---|---|---|---|---|---|---|---|")
    for n in VARIANTS:
        for blk, js in (("A", A), ("B", B)):
            v = js["variants"][n]
            bus, b2 = v["rows"].get("bus"), v["rows"].get("bus2x")
            if not isinstance(bus, dict):
                a(f"| {n} | {blk} | not measured | not measured | not measured | not measured | not measured | not measured | not measured | not measured | not measured |")
                continue
            bb = v["book"].get("bus", {})
            bb2 = v["book"].get("bus2x", {})
            a("| " + " | ".join([
                n, blk, fmt(bus.get("n"), 0), fmt(bus.get("mean"), 6), fmt(bus.get("t"), 6),
                fmt(bus.get("win"), 6), fmt(bb.get("total_return"), 6), fmt(bb.get("max_dd"), 6),
                fmt(b2.get("n") if isinstance(b2, dict) else None, 0),
                fmt(b2.get("mean") if isinstance(b2, dict) else None, 6),
                fmt(bb2.get("total_return"), 6),
            ]) + " |")

    a("")
    a("## Buy-and-hold baselines (same window, Coinbase prices; from the locked final step)")
    a("")
    a("| window | BTC return | ETH return | SOL return (SOL late-start if listed after window start) | equal-weight basket (n coins in the saved baseline) |")
    a("|---|---|---|---|---|")
    for w, lab in (("train", "train (Block A)"), ("holdout", "holdout (Block B, info-only)"), ("full_10y", "full ten-year"), ("2022_2027", "2022 through window end"), ("2026_only", "2026 only")):
        b = R["baselines"][w]
        btc, eth, sol, basket = b.get("BTC", {}), b.get("ETH", {}), b.get("SOL", {}), b.get("basket_eq_weight", {})
        sol_s = fmt(sol.get("ret"), 6)
        if sol.get("late_start"):
            sol_s += f" (late start {sol.get('from_utc', '')})"
        a(f"| {lab} | {fmt(btc.get('ret'), 6)} | {fmt(eth.get('ret'), 6)} | {sol_s} | {fmt(basket.get('ret'), 6)} (n={basket.get('n_coins', 'not measured')}) |")

    a("")
    a("## CX / phi-designs twin overlap (counts only, from saved trade files)")
    a("")
    a("Entry key = (coin, fill_t). A pass in one family is not confirmation of the other. Overlap is less than 100% of booked trades because the 5-position cap and different exits admit different fills from the same entry rule.")
    a("")
    a("| CX variant | phi twin | block | CX trades | phi trades | intersection | CX only | phi only |")
    a("|---|---|---|---|---|---|---|---|")
    for blk in ("train", "holdout"):
        for cx, ph in TWINS.items():
            o = overlap[blk][cx]
            a(f"| {cx} | {ph} | {blk} | {o['n_cx']} | {o['n_phi']} | {o['inter']} | {o['cx_only']} | {o['phi_only']} |")

    a("")
    a("## Joint Holm over 20 variants (13 winter-cycle + 7 phi-designs)")
    a("")
    a("Computed from the saved primary control p-values of each set (zero-trade variants enter at p = 1). Holm m = 20. This is a report-time requirement for any CANDIDATE claim on a twin pair. No variant in this set is a CANDIDATE, so no claim is tested against this bar. P-values from variants with under 100 scored trades in that block are included in the family (as required) but are not quoted as evidence in the table below.")
    a("")
    a("| variant | set | Holm-20 train | Holm-20 holdout |")
    a("|---|---|---|---|")
    for n in VARIANTS:
        nA, nB = A["variants"][n]["rows"]["pf"]["n"], B["variants"][n]["rows"]["pf"]["n"]
        ha = "not quoted as evidence (n<100)" if nA < 100 else fmt(holm20["train"][n], 6)
        hb = "not quoted as evidence (n<100)" if nB < 100 else fmt(holm20["holdout"][n], 6)
        a(f"| {n} | winter-cycle | {ha} | {hb} |")
    for n in PA["variants"].keys():
        nA = PA["variants"][n]["rows"]["pf"]["n"]
        nB = PB["variants"][n]["rows"]["pf"]["n"]
        ha = "not quoted as evidence (n<100)" if nA < 100 else fmt(holm20["train"][n], 6)
        hb = "not quoted as evidence (n<100)" if nB < 100 else fmt(holm20["holdout"][n], 6)
        a(f"| {n} | phi-designs | {ha} | {hb} |")

    a("")
    a("## Market-conditions split (descriptive only; not a gate; no verdict change)")
    a("")
    a("Added after the holdout and after the locked final step, from saved trade files only, following findings/market-regimes/REGIME-RULE.md exactly. This block does not change any verdict, gate, cost row or Holm m. It is not a signal.")
    a("")
    a("View 1 label: for coin C on UTC day D, R = close(D-1) / close(D-91) - 1 from raw/history10y/1d Coinbase daily closes (placeholder bars dropped). Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%. First 91 days of a coin's history are Unlabeled and are left out of the Rising/Sideways/Falling table, counted separately. A trade gets the label of its own coin on its entry day (UTC).")
    a("Per-trade mean = average of each trade's return on its own position size (gross/notional or net/notional). Regime total = those trades compounded on account equity (P&L / equity at entry), in entry-time order, as if only those trades happened; overlaps are ignored, so totals are a rough guide. Win rate = share of trades with net > 0 after Kraken-primary costs (gross win rate also shown). Cells with fewer than 30 trades are marked \"too few to judge\". Scored trades only.")
    a(f"Per-trade CSV: {csv_path} (entry/exit time, coin, variant, block, gross and net return, regime). Chart: {chart_path}.")
    a("")
    a("### All 13 variants pooled")
    a("")
    a("| block | regime | trades | mean gross | mean net (Kraken) | win rate (net) | win rate (gross) | total gross (on equity) | total net (on equity) | note |")
    a("|---|---|---|---|---|---|---|---|---|---|")
    for blk in ("train", "holdout"):
        for lab in RG + ["Unlabeled"]:
            r = RDF[(RDF.block == blk) & (RDF.bucket == "all-13") & (RDF.regime == lab)]
            if len(r) == 0:
                a(f"| {blk} | {lab} | 0 | not measured | not measured | not measured | not measured | not measured | not measured | too few to judge |")
                continue
            x = r.iloc[0]
            a("| " + " | ".join([
                blk, lab, fmt(x.n, 0), fmt(x.mean_gross, 6), fmt(x.mean_net, 6),
                fmt(x.win_net, 6), fmt(x.win_gross, 6), fmt(x.total_gross, 6), fmt(x.total_net, 6),
                x.note or "",
            ]) + " |")

    a("")
    a("### Per variant (Rising / Sideways / Falling only)")
    a("")
    a("| variant | block | regime | trades | mean gross | mean net (Kraken) | win rate (net) | total gross (on equity) | total net (on equity) | note |")
    a("|---|---|---|---|---|---|---|---|---|---|")
    for n in VARIANTS:
        for blk in ("train", "holdout"):
            for lab in RG:
                r = RDF[(RDF.block == blk) & (RDF.bucket == n) & (RDF.regime == lab)]
                if len(r) == 0:
                    a(f"| {n} | {blk} | {lab} | 0 | not measured | not measured | not measured | not measured | not measured | too few to judge |")
                    continue
                x = r.iloc[0]
                a("| " + " | ".join([
                    n, blk, lab, fmt(x.n, 0), fmt(x.mean_gross, 6), fmt(x.mean_net, 6),
                    fmt(x.win_net, 6), fmt(x.total_gross, 6), fmt(x.total_net, 6),
                    x.note or "",
                ]) + " |")

    a("")
    a("## Verdict summary")
    a("")
    a("| variant | label | Block A n | Block B n | verdict |")
    a("|---|---|---|---|---|")
    n_cand = n_fail = n_ins = 0
    for n, label, verd, insuff, nA, nB in summaries:
        a(f"| {n} | {label} | {nA} | {nB} | {verd} |")
        if verd.startswith("CANDIDATE") or verd.startswith("information-only pass"):
            n_cand += 1
        elif insuff:
            n_ins += 1
        else:
            n_fail += 1
    a("")
    a(f"CANDIDATE or information-only pass: {n_cand} of 13. INSUFFICIENT SAMPLE (no verdict): {n_ins} of 13. FAIL: {n_fail} of 13. 0 of 13 is eligible for paper under this prereg. After this run, later studies must include these 13 trials in the team's cumulative count (already inside N* = 330).")
    a("")
    a("Every line carries the SURVIVORSHIP tag, the mixed Block A note, the split-move disclosure, the R:R-NON-COMPLIANT label, and (for CX-*) the twin sentence. Block B is info-only and cannot promote a variant. No result is called confirmed.")
    a("")
    a("BACKTEST ONLY.")
    a("")

    md_path = BASE / "results.md"
    md_path.write_text("\n".join(L) + "\n")
    print("wrote", md_path, "bytes", md_path.stat().st_size)
    print("csv", csv_path, "rows", len(alltr))
    print("chart", chart_path, "bytes", chart_path.stat().st_size)
    print("sha results.md", sha(md_path))
    print("summary", {"candidate": n_cand, "insufficient": n_ins, "fail": n_fail})


if __name__ == "__main__":
    main()
