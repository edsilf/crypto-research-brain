"""GROSS-SIX final step (PREREG sections 5, 6, 8): controls, strategy-vs-control comparisons, edge bar (information only), DSR, market-conditions
split, charts and results.md. Reads only saved book outputs (results-train.json, results-holdout.json, results/<book>/*.csv) plus the controls it
simulates and the WEEKLY-DOW hand-off. Changes no verdict anywhere."""
import json, time
from pathlib import Path
import numpy as np, pandas as pd
import gs_common as GC, gs_stats as ST, gs_regime as RG
CMP_ASSETS = ("BTC", "basket"); BLKS = ("A", "B", "full")
REGIME_CHART = GC.BRAIN / "findings" / "market-regimes" / "charts" / "2026-12-05-gross-six-regimes.png"
ERA_CHART = GC.BRAIN / "findings" / "market-regimes" / "charts" / "2026-12-05-gross-six-eras.png"

def pct(x, d=2): return "not measured" if x is None or (isinstance(x, float) and x != x) else f"{x * 100:+.{d}f}%"
def num(x, d=2): return "not measured" if x is None or (isinstance(x, float) and x != x) else f"{x:.{d}f}"

def controls(base, ctx, handoff, B):
    import gs_controls as CT
    names = {"C3": None, "M1": ctx_buys("M1"), "M2": ctx_buys("M2")}
    for nm, spec in handoff.items(): names[nm] = CT.schedule_fn(spec)
    out = {}; daily = {}; buys = []
    for nm, fn in names.items():
        for asset in CT.ASSETS:
            for row in GC.ROWS:
                for bl in BLKS:
                    import run_gs as RGS; a, b = RGS.BLOCKS_OVERRIDE.get(bl, GC.BLOCKS[bl])
                    if row == "BUS_TT" and ctx.bus_taker is None: r = dict(status="not measured", why="BUS_TT not measured")
                    else: r = ctx.ctl.c3(asset, a, b, row, bl) if nm == "C3" else ctx.ctl.dca(nm, fn, asset, a, b, row, bl)
                    key = f"{nm}|{asset}|{row}|{bl}"
                    if r.get("status") != "measured": out[key] = r; continue
                    dl = GC.to_daily(r["points"], a, b); es = ST.equity_stats(dl)
                    od = base / "results" / "controls" / nm / asset; od.mkdir(parents=True, exist_ok=True)
                    pd.DataFrame(dl, columns=["t", "equity"]).to_csv(od / f"equity-{row}-{bl}.csv", index=False)
                    td = ST.trades_df(r["trades"]); td.to_csv(od / f"buys-{row}-{bl}.csv", index=False)
                    if row == "KRK_TAKER" and bl in ("A", "B") and asset in CMP_ASSETS: buys.append(td.assign(book=f"{nm} ({asset})"))
                    out[key] = dict(status="measured", net_usd=r["net_usd"], equity_end=r["equity_end"], total_return=es["total_return"], max_dd=es["max_dd"],
                                    sharpe=es["sharpe"], n_scheduled=r.get("n_scheduled"), n_filled=r.get("n_filled"), n_skipped=r.get("n_skipped"),
                                    start=r["start"], late_start=r["late_start"], cost_usd=r.get("cost_usd"))
                    daily[key] = dl
    return out, daily, buys

def ctx_buys(nm):
    import gs_lb as LB
    return LB.DE.buys_M1 if nm == "M1" else LB.DE.buys_M2

def load_books(base):
    tr = json.loads((base / "results-train.json").read_text()); ho = json.loads((base / "results-holdout.json").read_text())
    books = {(s["book"], s["row"], s["block"]): s for s in tr["books"] + ho["books"]}
    return tr, ho, books

def book_daily(base, book, row, bl):
    p = base / "results" / book / f"equity-{row}-{bl}.csv"
    if not p.exists(): return None
    d = pd.read_csv(p); return list(zip(d.t.astype(int), d.equity.astype(float)))

def book_trades(base, book, row, bl):
    p = base / "results" / book / f"trades-{row}-{bl}.csv"
    if not p.exists() or p.stat().st_size < 5: return pd.DataFrame(columns=ST.COLS)
    return pd.read_csv(p)

def charts(base, books, cdaily, out):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    ch = base / "report" / "charts"; ch.mkdir(parents=True, exist_ok=True); files = []
    for bl in BLKS:
        fig, ax = plt.subplots(figsize=(15, 8))
        for bk in GC.BOOKS:
            d = book_daily(base, bk, "KRK_TAKER", bl)
            if d: ax.plot(pd.to_datetime([t for t, _ in d], unit="s"), [e for _, e in d], lw=1.0, ls=("--" if bk.endswith("-SP") else "-"), label=bk)
        for key, sty in (("C3|BTC", ":"), ("M1|BTC", ":"), ("M2|BTC", ":"), ("C3|basket", "-."), ("BEST-WEEKLY|BTC", ":"), ("BEST-BIWEEKLY|BTC", ":")):
            d = cdaily.get(f"{key}|KRK_TAKER|{bl}")
            if d: ax.plot(pd.to_datetime([t for t, _ in d], unit="s"), [e for _, e in d], lw=1.6, ls=sty, label=f"control {key.replace('|', ' ')}")
        ax.set_yscale("log"); ax.axhline(1000, color="k", lw=0.5); ax.legend(fontsize=7, ncol=3)
        ax.set_title(f"GROSS-SIX: $1,000 books, Kraken taker costs, block {bl} (log scale). Descriptive only; S1/S2/V3 CONTAMINATED; Block B viewed for all six", fontsize=9)
        f = ch / f"equity_{bl}_KRK_TAKER.png"; fig.tight_layout(); fig.savefig(f, dpi=110); plt.close(fig); files.append(str(f))
    fig, axes = plt.subplots(1, 2, figsize=(18, 7), sharey=False)
    for ax, bl in zip(axes, ("A", "B")):
        x = np.arange(len(GC.BOOKS)); w = 0.2
        for i, row in enumerate(("GROSS", "BUS_TT", "KRK_MAKER", "KRK_TAKER")):
            v = [books.get((bk, row, bl), {}).get("total_return") for bk in GC.BOOKS]
            ax.bar(x + (i - 1.5) * w, [np.nan if y is None else y * 100 for y in v], w, label=row)
        ax.set_xticks(x); ax.set_xticklabels(GC.BOOKS, rotation=60, fontsize=7); ax.axhline(0, color="k", lw=0.6)
        ax.set_ylabel("total return of the $1,000 book (%)"); ax.set_title(f"block {bl}: cost rows", fontsize=9); ax.legend(fontsize=7)
    fig.suptitle("GROSS-SIX cost-row comparison (same trades rules, four cost rows; descriptive)", fontsize=10); fig.tight_layout()
    f = ch / "cost_rows.png"; fig.savefig(f, dpi=110); plt.close(fig); files.append(str(f))
    return files

def main(base, ctx, handoff_path, nc, code_hashes, review, B=10000, regime_chart=None, era_chart=None):
    import gs_controls as CT
    t0 = time.time(); tr, ho, books = load_books(base)
    handoff, hinfo = CT.read_handoff(handoff_path)
    ctl, cdaily, cbuys = controls(base, ctx, handoff, B)
    ctl_names = ["C3", "M1", "M2"] + list(handoff)
    # strategy vs control
    cmp = {}
    for bk in GC.BOOKS:
        for row in GC.ROWS:
            for bl in BLKS:
                xd = book_daily(base, bk, row, bl)
                for nm in ctl_names + [n for n in ("BEST-WEEKLY", "BEST-BIWEEKLY") if n not in handoff]:
                    for asset in CMP_ASSETS:
                        key = f"{bk}|{nm}|{asset}|{row}|{bl}"
                        cd = cdaily.get(f"{nm}|{asset}|{row}|{bl}")
                        if nm in ("BEST-WEEKLY", "BEST-BIWEEKLY") and nm not in handoff: cmp[key] = dict(status="not measured", why=hinfo.get("why")); continue
                        cmp[key] = ST.paired_vs(xd, cd, key, B) if xd is not None and cd is not None else dict(status="not measured")
                        if cmp[key].get("status") == "measured" and nm in handoff and handoff[nm].get("selected_on") == "full" and bl in ("B", "full"):
                            cmp[key]["label"] = "control selected in-sample"
    edge = {bk: ST.edge_bar(books.get((bk, "KRK_TAKER", "A")) if books.get((bk, "KRK_TAKER", "A"), {}).get("status") == "measured" else None,
                            books.get((bk, "KRK_TAKER", "B")) if books.get((bk, "KRK_TAKER", "B"), {}).get("status") == "measured" else None) for bk in GC.BOOKS}
    # DSR at the final N (raise-only relative to the step values)
    import run_gs as RGS
    dsr = RGS.add_dsr(list(books.values()), base / "results", ["A", "B", "full"], nc["n_cum"])
    # market-conditions split
    tabs = {}; per_block = {}; eras = {}; ann_all = []
    for bk in GC.BOOKS:
        parts = []
        for bl in ("A", "B"):
            d = book_trades(base, bk, "KRK_TAKER", bl)
            if len(d): parts.append(RG.annotate(d, ctx.bus_taker, ctx.meas))
        d = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=ST.COLS)
        if not len(d): d = RG.annotate(d, ctx.bus_taker, ctx.meas)
        ann_all.append(d); tabs[bk] = RG.split(d); eras[bk] = RG.split(d, "era", [e[0] for e in RG.ERAS] + ["pre-2017", "unknown"])
        per_block[bk] = {bl: RG.split(d[d.block == bl]) if len(d) else RG.split(d) for bl in ("A", "B")}
    byname = {}
    for td in cbuys:
        if len(td): byname.setdefault(td.book.iloc[0], []).append(td)
    for nm, parts in byname.items():
        d = pd.concat(parts, ignore_index=True)
        d = RG.annotate(d.assign(net_ret_on_eq=np.nan, gross_ret_on_eq=np.nan, eq_entry=np.nan), ctx.bus_taker, ctx.meas)
        tabs[nm + " buys"] = RG.split(d, compound=False)
    allann = pd.concat([x for x in ann_all if len(x)], ignore_index=True) if any(len(x) for x in ann_all) else pd.DataFrame()
    if len(allann): allann.to_csv(base / "results" / "per-trade-KRK_TAKER-labeled.csv", index=False)
    rchart = RG.chart(tabs, regime_chart or REGIME_CHART, "GROSS-SIX market conditions (REGIME-RULE View 1, trades of blocks A+B pooled, Kraken-taker books; controls = buys held to block end). Descriptive only")
    echart = RG.era_chart(eras, era_chart or ERA_CHART, "GROSS-SIX calendar eras (REGIME-RULE View 2), Kraken-taker books, blocks A+B pooled. Descriptive only")
    files = charts(base, books, cdaily, base / "report" / "charts")
    rt_table = {c: dict(KRK_TAKER=max(0.016 + m, 0.007), BUS_TT=(GC.bus_rt(c, ctx.bus_taker, ctx.meas) if ctx.bus_taker is not None else None), KRK_MAKER=0.008 + m)
                for c, m in sorted(ctx.meas.items())}
    R = dict(prereg=RGS.PREREG_SHA, code_hashes=code_hashes, review=review, n_cum=nc, bus=ctx.bus_info, weekly_dow=hinfo, rt_table=rt_table,
             books={f"{k[0]}|{k[1]}|{k[2]}": v for k, v in books.items()}, controls=ctl, comparisons=cmp, edge_bar=edge, dsr=dsr,
             regimes=dict(view1_pooled=tabs, view1_per_block=per_block, view2_eras=eras, chart=rchart, era_chart=echart), charts=files,
             labels={bk: GC.label(bk) for bk in GC.BOOKS}, common_tags=GC.COMMON_TAGS, ref_shas=GC.REF_SHAS, wall_s=round(time.time() - t0, 1))
    (base / "results.json").write_text(json.dumps(R, indent=1, default=str))
    (base / "results.md").write_text(report_md(R, books, ctl, ctl_names))
    return R

def report_md(R, books, ctl, ctl_names):
    L = []; w = L.append
    w("# GROSS-SIX vs CONTROLS: results (BACKTEST ONLY, DESCRIPTIVE COMPARISON)\n")
    w(f"PREREG sha {R['prereg']} | CODE-HASHES {R['code_hashes']} | review prefix {R['review']} | DSR N = {R['n_cum']['n_cum']} (floor {R['n_cum']['floor']}, "
      f"largest N_CUM on PREREG-LOG {R['n_cum']['max_on_log']}, CLI {R['n_cum']['cli']})\n")
    w("Read first: " + "; ".join(R["common_tags"]) + ". No verdict of any finished test changes. The edge bar is printed as information only. "
      "S1, V3 and S2 are CONTAMINATED (picked after 2025-26 was seen); Block B was already viewed by the finished studies of the other three.\n")
    b = R["bus"]; w(f"Binance.US base taker per side read from the fee file: {b.get('per_side')} ({b.get('status')}; line: {b.get('matched')}).\n")
    w("## Cost rows (round trip, exact)\n| coin | KRK_TAKER | BUS_TT | KRK_MAKER |\n|---|---:|---:|---:|")
    for c, v in R["rt_table"].items():
        bt = "not measured" if v["BUS_TT"] is None else f"{v['BUS_TT'] * 100:.6f}%"
        w(f"| {c} | {v['KRK_TAKER'] * 100:.6f}% | {bt} | {v['KRK_MAKER'] * 100:.6f}% |")
    w("Coins absent from the spread file: KRK_TAKER 1.60%, BUS_TT 0.04% (fee only, LOWER BOUND), KRK_MAKER 0.80% (fee only, lower bound).\n")
    for bl in BLKS:
        w(f"## Block {bl} ({'train' if bl == 'A' else ('holdout' if bl == 'B' else 'full window, continuous')}): $1,000 books\n")
        w("| book | row | trades | win rate | total return | max DD | Sharpe | t (net/eq) | mean gross/trade (eq) | mean net/trade (eq) | sign-flip p | note |")
        w("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
        for bk in GC.BOOKS:
            for row in GC.ROWS:
                s = books.get((bk, row, bl))
                if not s or s.get("status") != "measured": w(f"| {bk} | {row} | not measured | | | | | | | | | {(s or {}).get('why', '')} |"); continue
                note = ("INSUFFICIENT SAMPLE (n < 100)" if s["trades"] < 100 else "")
                w(f"| {bk} | {row} | {s['trades']} | {pct(s['win_rate'], 1)} | {pct(s['total_return'])} | {pct(s['max_dd'])} | {num(s['sharpe'])} | {num(s['t'])} | "
                  f"{pct(s['mean_gross_ret_on_eq'], 3)} | {pct(s['mean_net_ret_on_eq'], 3)} | {num(s['signflip_p'], 4)} | {note} |")
        w("")
    w("## Controls ($1,000 per asset per window)\n| control | asset | row | block | net USD | total return | max DD | Sharpe | buys filled / scheduled | note |\n|---|---|---|---|---:|---:|---:|---:|---:|---|")
    for k, v in ctl.items():
        nm, asset, row, bl = k.split("|")
        if v.get("status") != "measured": w(f"| {nm} | {asset} | {row} | {bl} | not measured | | | | | {v.get('why', '')} |"); continue
        w(f"| {nm} | {asset} | {row} | {bl} | {v['net_usd']:.2f} | {pct(v['total_return'])} | {pct(v['max_dd'])} | {num(v['sharpe'])} | {v.get('n_filled')} / {v.get('n_scheduled')} | {'late start (asset start)' if v['late_start'] else ''} |")
    wd = R["weekly_dow"]; w(f"\nWEEKLY-DOW best days: {wd.get('status')}" + (f" ({wd.get('why')})" if wd.get("why") else f" (file {wd.get('file')}, sha {wd.get('sha256')})") + "\n")
    w("## Strategy minus control (Kraken taker row, same row for both; paired monthly sign-flip p two-sided; bootstrap 95% CI of the summed monthly difference)\n")
    w("| book | control | asset | block | end-equity difference USD | months | p | 95% CI USD | note |\n|---|---|---|---|---:|---:|---:|---|---|")
    for k, v in R["comparisons"].items():
        bk, nm, asset, row, bl = k.split("|")
        if row != "KRK_TAKER": continue
        if v.get("status") != "measured": w(f"| {bk} | {nm} | {asset} | {bl} | not measured | | | | {v.get('why') or ''} |"); continue
        w(f"| {bk} | {nm} | {asset} | {bl} | {v['delta_end_equity_usd']:.2f} | {v['n_months']} | {num(v['paired_sign_p_two_sided'], 4)} | [{v['boot_ci95_sum_usd'][0]:.2f}, {v['boot_ci95_sum_usd'][1]:.2f}] | {v.get('label', '')} |")
    w("\nAll cost rows of every comparison are in results.json (comparisons).\n")
    w("## Edge bar (information only: n >= 100 and t > 3 on Block A, t > 3 on Block B, Kraken taker)\n| book | met | A n | A t | B n | B t |\n|---|---|---:|---:|---:|---:|")
    for bk, e in R["edge_bar"].items(): w(f"| {bk} | {e['met'] if e['met'] is not None else 'not measured'} | {e.get('blockA_n', '')} | {num(e.get('blockA_t'))} | {e.get('blockB_n', '')} | {num(e.get('blockB_t'))} |")
    w(f"\n## DSR (Kraken taker daily returns, N = {R['n_cum']['n_cum']}, var_sr across the books of the block)\n| book | A | B | full |\n|---|---:|---:|---:|")
    for bk in GC.BOOKS:
        cells = []
        for bl in BLKS:
            d = R["dsr"].get(bl, {}); x = d.get("per", {}).get(bk) if isinstance(d, dict) else None
            cells.append(num(x.get("dsr"), 4) if x and x.get("dsr") is not None else "not measured")
        w(f"| {bk} | " + " | ".join(cells) + " |")
    w("\n## Market conditions (REGIME-RULE View 1; descriptive only; trades of Blocks A and B pooled; Kraken-taker books; BUS_TT / maker / Binance.US-like = gross minus that round trip on the same trades)\n")
    w("| book | mood | n | before fees | after Kraken taker | after BUS_TT | after Kraken maker | after 0.10% (REGIME-RULE) | win rate (Kraken) | note |\n|---|---|---:|---:|---:|---:|---:|---:|---:|---|")
    for bk, t in R["regimes"]["view1_pooled"].items():
        for r in RG.REGIMES:
            c = t["cells"][r]
            if not c["n"]: w(f"| {bk} | {r} | 0 | | | | | | | |"); continue
            w(f"| {bk} | {r} | {c['n']} | {pct(c['mean_gross'], 3)} | {pct(c['mean_net_krk'], 3)} | {pct(c.get('mean_bus_tt'), 3)} | {pct(c['mean_maker'], 3)} | {pct(c['mean_bus_like'], 3)} | {pct(c['win_rate_net'], 1)} | {c['judge'] if c['judge'] != 'ok' else ''} |")
        w(f"| {bk} | buckets sum to total | {t['total_n']} | | | | | | | {t['buckets_sum_to_total']} |")
    w(f"\nCharts: {R['regimes']['chart']}, {R['regimes']['era_chart']}; " + ", ".join(R["charts"]) + "\n")
    w("## Labels\n" + "\n".join(f"- {bk}: {lab}" for bk, lab in R["labels"].items()))
    w("\n## Sources\n" + "\n".join(f"- {k}: {v}" for k, v in R["ref_shas"].items()))
    return "\n".join(L) + "\n"
