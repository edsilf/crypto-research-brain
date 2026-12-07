"""Driver: python run.py  -> results.json, results.md, out/*.csv, charts/*.png (all rebuildable from data/)."""
import json, csv, math, time
from datetime import datetime
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import lookback as L
HERE = L.HERE; OUT = HERE / "outputs"; CH = HERE / "charts"; OUT.mkdir(exist_ok=True); CH.mkdir(exist_ok=True)
T0 = time.time()
END = L.latest_end(); RS, YS = L.RUN_START, L.YEAR_START
SPLIT = RS + int(round(0.7 * (END - RS) / L.H)) * L.H
HEAD = "FULL-YEAR LOOKBACK — in-sample hindsight, NOT a gate pass"
PER = {"dec2025": (RS, YS), "headline_2026_continuous": (YS, END), "full_run": (RS, END),
       "block_A_first70": (RS, SPLIT), "block_B_last30_holdout": (SPLIT, END)}
def period_rows(trades, daily):
    out = {}
    for k, (a, b) in PER.items():
        out[k] = L.stats(trades, daily, L.eq_at(daily, a) if a > RS else L.BANK, a, b)
    return out
def split_side(trades, side, a, b):
    s = L.stats([r for r in trades if r["side"] == side], [], None, a, b)
    for k in ("equity_start", "equity_end", "equity_change_pct", "max_dd_pct", "sharpe", "net_pct_of_start"): s[k] = "n/a (split of the combined book)"
    s["net_pct_of_start"] = round(s["net_usd"] / L.BANK * 100, 4) if a == RS else "n/a (split of the combined book)"
    return s
def fresh(runner, start, end, *a, **k):
    res = runner(start, end, *a, **k); b, daily = res[0], res[1]
    s = L.stats(b.closed, daily, L.BANK, start, end); s["open_at_end"] = len(b.open); return s, b, daily
def write_trades(path, trades):
    keys = ["sym","side","tag","entry_ts","entry_mst","entry","stop","target","size","notional","exit_ts","exit_mst","exit","reason",
            "gross_usd","cost_usd","net_usd","rt","eq_entry","ret_on_eq","equity_after","gap_overlap","period"]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, keys, extrasaction="ignore"); w.writeheader()
        for r in trades:
            r = dict(r, entry_mst=L.iso(r["entry_ts"]), exit_mst=L.iso(r["exit_ts"]),
                     period="dec2025" if r["entry_ts"] < YS else "2026"); w.writerow(r)
def write_daily(path, daily):
    with open(path, "w") as f:
        f.write("day_end_mst,equity_usd,period\n")
        for t, e in daily: f.write(f"{L.iso(t)},{e:.6f},{'dec2025' if t <= YS else '2026'}\n")
def per_coin(trades):
    rows = {}
    for r in trades:
        if r["gap_overlap"]: continue
        x = rows.setdefault(r["sym"], dict(coin=r["sym"], in_fleet19=r["sym"] in L.FLEET19, cost_basis=L.cost_basis(r["sym"]),
                                          trades=0, wins=0, gross_usd=0.0, net_usd=0.0, long_n=0, short_n=0,
                                          long_net=0.0, short_net=0.0, dec2025_n=0, dec2025_net=0.0, y2026_n=0, y2026_net=0.0))
        x["trades"] += 1; x["wins"] += r["net_usd"] > 0; x["gross_usd"] += r["gross_usd"]; x["net_usd"] += r["net_usd"]
        x[r["side"] + "_n"] += 1; x[r["side"] + "_net"] += r["net_usd"]
        k = "dec2025" if r["entry_ts"] < YS else "y2026"; x[k + "_n"] += 1; x[k + "_net"] += r["net_usd"]
    for x in rows.values():
        x["win_rate"] = x["wins"] / x["trades"] if x["trades"] else None
        for k in list(x):
            if isinstance(x[k], float): x[k] = round(x[k], 4)
    return sorted(rows.values(), key=lambda x: -x["net_usd"])

R = dict(headline=HEAD, status="INTERIM (the lookback is final only after data covers Jan 1, 2026 to Jan 1, 2027; the Owner t205u)",
         plan=dict(file="PLAN-2026-12-04-1140-lookback.md", sha256="3022c7f2b916beb08b49696ed91f0a4229a1d5459277b235b4b3a73a347de4c9",
                   amendment_1="AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md", amendment_1_sha256="4aecc922171dd5bd6413448167fb5991128f89ef1178d056b264c7f2ce282173"),
         run_at=datetime.now().astimezone().isoformat(timespec="seconds"),
         window=dict(run_start=L.iso(RS), headline_year_start=L.iso(YS), end_exclusive=L.iso(END), cap=L.iso(L.CAP),
                     split_70_30=L.iso(SPLIT), block_A=f"{L.iso(RS)} to {L.iso(SPLIT)} (entries before the split)",
                     block_B_holdout=f"{L.iso(SPLIT)} to {L.iso(END)}"),
         start_equity_usd=L.BANK, costs=dict(rule="COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md", sha256="1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c",
              formula="RT = max(1.60% Kraken taker x2 + measured Kraken RT (2026-12-03 snapshot proxy, $300 walk, max per coin), 0.70%); 2x row = hurdle",
              per_coin={s: L.cost_basis(s) for s in L.UNIVERSE}),
         risk=dict(risk_per_trade=L.RISK, max_gross_exposure_x=L.MAX_EXP, max_open=L.MAX_OPEN, daily_loss_stop=L.DLS, min_notional=L.MIN_NOT),
         r1_gaps=dict(windows_loaded=len(L.GAPS), first=(L.iso(L.GAPS[0][0]) if L.GAPS else None),
                      note="R1 applied as written (no GAP-RULE amendment on file at plan time). All paused intervals are on/after 2026-12-04 00:10:42 MST, so none falls inside this run window yet."),
         gate_status="None of these strategies has passed the 100-trade, t>3 gate. This is not a gate test.",
         options=dict(status="NOT MEASURED", reason="Deribit terms restrictive for US persons (ToS 2.4); no Deribit data pulled. See terms/DERIBIT-TERMS-CHECK-2026-12-04.md"),
         strategies={})

# ---------- S1 ----------
d1 = L.s1_signals()
S1 = dict(name="trend_momentum v1 (paper-fleet CEX, rules sha 00454176…3749)", coins_with_data=sorted(d1), books={})
curves = {}
for side_name, sides in (("combined", ("long", "short")), ("long_only", ("long",)), ("short_only", ("short",))):
    bk = {}
    for row in ("gross", "pf", "pf2x"):
        b, daily, marks = L.run_s1(d1, RS, END, row, sides)
        e = dict(continuous_from_dec1=period_rows(b.closed, daily), open_at_end=len(b.open),
                 open_unrealized_usd=round(b.eq(marks) - b.cash, 4), skips=b.skips)
        if row == "pf":
            write_trades(OUT / f"s1_{side_name}_pf_trades.csv", b.closed); write_daily(OUT / f"s1_{side_name}_pf_daily.csv", daily)
            curves[("s1", side_name)] = daily
            if side_name == "combined":
                e["long_trades_of_combined"] = {k: split_side(b.closed, "long", *v) for k, v in PER.items()}
                e["short_trades_of_combined"] = {k: split_side(b.closed, "short", *v) for k, v in PER.items()}
                S1["per_coin_pf_combined"] = per_coin(b.closed)
        if row in ("pf", "gross"):
            s, fb, fd = fresh(lambda a_, b_, r_, sd_: L.run_s1(d1, a_, b_, r_, sd_), YS, END, row, sides)
            e["headline_2026_rebased_1000"] = s
            if row == "pf": curves[("s1r", side_name)] = fd; write_daily(OUT / f"s1_{side_name}_pf_rebased2026_daily.csv", fd)
            if row == "pf":
                e["block_A_fresh_1000"] = fresh(lambda a_, b_, r_, sd_: L.run_s1(d1, a_, b_, r_, sd_), RS, SPLIT, row, sides)[0]
                e["block_B_fresh_1000"] = fresh(lambda a_, b_, r_, sd_: L.run_s1(d1, a_, b_, r_, sd_), SPLIT, END, row, sides)[0]
        bk[row] = e
    S1["books"][side_name] = bk
R["strategies"]["S1_trend_momentum"] = S1
print("S1 done", round(time.time() - T0, 1), "s", flush=True)

# ---------- S2 ----------
d2 = L.s2_data()
S2 = dict(name="B07 item 3 xs-momentum J1K1 (long only) + lookback-only 2xATR14 stop overlay", coins_with_data=sorted(d2), books={})
for name, ov in (("long_stop2atr", True), ("long_nostop_equalweight_SENSITIVITY", False)):
    bk = {}
    for row in (("gross", "pf", "pf2x") if ov else ("pf",)):
        b, daily, marks, weeks = L.run_s2(d2, RS, END, row, ov)
        e = dict(continuous_from_dec1=period_rows(b.closed, daily), open_at_end=len(b.open),
                 open_unrealized_usd=round(b.eq(marks) - b.cash, 4), skips=b.skips, weeks_ranked=len(weeks),
                 weeks_traded=sum(1 for w in weeks if w["picks"]))
        if row == "pf":
            write_trades(OUT / f"s2_{name}_pf_trades.csv", b.closed); write_daily(OUT / f"s2_{name}_pf_daily.csv", daily)
            curves[("s2", name)] = daily
            if ov:
                S2["per_coin_pf"] = per_coin(b.closed)
                with open(OUT / "s2_weekly_picks.csv", "w") as f:
                    f.write("rank_utc,n_eligible,picks\n"); [f.write(f"{w['rank_utc']},{w['n_eligible']},{w['picks']}\n") for w in weeks]
        if row in ("pf", "gross"):
            s, fb, fd = fresh(lambda a_, b_, r_, o_: L.run_s2(d2, a_, b_, r_, o_), YS, END, row, ov)
            e["headline_2026_rebased_1000"] = s
            if row == "pf": curves[("s2r", name)] = fd
            if row == "pf":
                e["block_A_fresh_1000"] = fresh(lambda a_, b_, r_, o_: L.run_s2(d2, a_, b_, r_, o_), RS, SPLIT, row, ov)[0]
                e["block_B_fresh_1000"] = fresh(lambda a_, b_, r_, o_: L.run_s2(d2, a_, b_, r_, o_), SPLIT, END, row, ov)[0]
        bk[row] = e
    S2["books"][name] = bk
R["strategies"]["S2_xs_momentum_J1K1"] = S2
print("S2 done", round(time.time() - T0, 1), "s", flush=True)

# ---------- charts ----------
def ts2d(daily): return [datetime.fromtimestamp(t, L.DEN) for t, _ in daily], [e for _, e in daily]
for key, title, lines in (("s1", "S1 trend_momentum v1", ["combined", "long_only", "short_only"]),
                          ("s2", "S2 xs-momentum J1K1 (long)", ["long_stop2atr", "long_nostop_equalweight_SENSITIVITY"])):
    fig, ax = plt.subplots(figsize=(12, 6))
    for nm in lines:
        x, y = ts2d(curves[(key, nm)]); ax.plot(x, y, label=f"{nm} — continuous from $1,000 on 2025-12-01")
        if (key + "r", nm) in curves:
            x, y = ts2d(curves[(key + "r", nm)]); ax.plot(x, y, "--", label=f"{nm} — headline 2026 rebased to $1,000 on 2026-01-01")
    ax.axvspan(datetime.fromtimestamp(RS, L.DEN), datetime.fromtimestamp(YS, L.DEN), color="grey", alpha=0.2, label="Dec 2025 (pre-headline)")
    ax.axvline(datetime.fromtimestamp(SPLIT, L.DEN), color="k", ls=":", label=f"70/30 split {L.iso(SPLIT)}")
    ax.axhline(1000, color="grey", lw=0.5)
    ax.set_title(f"{title}: account $ (Kraken pass/fail costs)\n{HEAD} — INTERIM through {L.iso(END)}")
    ax.set_ylabel("USD"); ax.legend(fontsize=7); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / f"{key}_equity.png", dpi=110); plt.close(fig)
R["runtime_s"] = round(time.time() - T0, 1)
(HERE / "results.json").write_text(json.dumps(R, indent=1, default=str))
print("done", R["runtime_s"])
