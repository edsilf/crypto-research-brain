"""CB-23 results.md writer. Pure formatting of the dicts from cb23_eval; never rounds a number up; missing values print 'not measured'."""
import sys, datetime
sys.dont_write_bytecode = True

def f(x, nd=6):
    if x is None: return "not measured"
    if isinstance(x, bool): return str(x)
    if isinstance(x, int): return str(x)
    try: return f"{x:.{nd}g}"
    except Exception: return str(x)

def pct(x, nd=4):
    return "not measured" if x is None else f"{100 * x:.{nd}f}%"

def mst(ts):
    import zoneinfo
    return datetime.datetime.fromtimestamp(int(ts), zoneinfo.ZoneInfo("America/Denver")).strftime("%Y-%m-%d %H:%M MST")

def block_table(books, bh, label):
    L = [f"**{label}**", "", "| coin | cost | trades (complete) | censored | win rate | mean net/trade | total return | max DD | Sharpe | trade t | cluster t |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for mname, nm_ in (("before_fees", "before fees"), ("after_fees", "after fees (Kraken-primary)"), ("after_fees_2x", "after fees 2x")):
        for c in ("BTC", "ETH", "POOLED"):
            x = books[mname][c]
            L.append(f"| {c} | {nm_} | {x['n']} | {x['censored']} | {f(x['win_rate'])} | {pct(x['mean_net'])} | {pct(x['total_return'], 2)} | {pct(x['max_dd'], 2)} | {f(x['sharpe'])} | {f(x['t_trade'])} | {f(x['t_cluster'])} |")
    L += ["", "Buy-and-hold, same coins and window, same cost (one entry, one exit):", "", "| coin | cost | total return | max DD | Sharpe |", "|---|---|---|---|---|"]
    for mname, nm_ in (("before_fees", "before fees"), ("after_fees", "after fees"), ("after_fees_2x", "after fees 2x")):
        for c in ("BTC", "ETH", "POOLED"):
            x = bh[mname][c]; L.append(f"| {c} | {nm_} | {pct(x['total_return'], 2)} | {pct(x['max_dd'], 2)} | {f(x['sharpe'])} |")
    return L

def controls_md(ctrls):
    L = ["| control | result |", "|---|---|"]
    for k, v in ctrls.items():
        if v.get("status") == "not measured": L.append(f"| {k} | not measured: {v.get('reason')} |"); continue
        items = {a: b for a, b in v.items() if a not in ("name", "table", "horizons")}
        s = "; ".join(f"{a} {f(b) if not isinstance(b, (dict, list)) else b}" for a, b in items.items())
        L.append(f"| {v.get('name', k)}{' (T7)' if k == 'T7' else ''} | {s} |")
        if "table" in v:
            for r in v["table"]: L.append(f"|   k = {r['k']} | n {r['n']}, mean net {pct(r['mean_net'])}, t {f(r['t_trade'])}, win rate {f(r['win_rate'])} |")
        if "horizons" in v:
            for h, r in v["horizons"].items(): L.append(f"|   {h}-day | {r} |")
    return L

def why_failed(p):
    order = ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "G"]; bad = [f"{k} ({p['gates'][k]['detail']})" for k in order if not p["gates"][k]["passed"]]
    return "Why it failed: " + ("; ".join(bad) if bad else "not failed (all gates met)")

def render_train(tr, meta):
    L = [f"# CB-23 results, Block A (train): {meta['date']}", "",
         f"Status of the extension controls: **{meta['controls_status']}**. Venue and cost: pass/fail = Kraken-primary (BTC {meta['rt_btc']}, ETH {meta['rt_eth']} round trip). Every result is SCREEN; Block B was seen by earlier team work (information-only). Contamination labels: PUBLISHED-RESULT-INFORMED for TL, CH, WT, FIB.", "",
         f"Run: {meta['run_line']}", "", "Chain note: configs that need 1h bars (VR ny, FIB 1h-resolved) are not in the permuted-grid chain; they stay in counts, DSR and PBO.", "",
         "## Gate summary", "", "| primary | T1 | T2 | T3 | T4 | T5 | T6 | T7 | G | train |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k, p in tr["primaries"].items():
        L.append(f"| {k} | " + " | ".join("pass" if p["gates"][g]["passed"] else "fail" for g in ("T1", "T2", "T3", "T4", "T5", "T6", "T7", "G")) + f" | {'PASSED' if p['train_passed'] else 'not passed'} |")
    for k, p in tr["primaries"].items():
        L += ["", f"## {k}", "", f"Config: `{p['cfg']}`", ""]
        if p["books"]["after_fees"]["POOLED"]["n"] < 100: L += ["INSUFFICIENT SAMPLE (n < 100): no verdict on edge.", ""]
        L += block_table(p["books"], p["buy_hold"], "Block A")
        L += ["", "Gates:", "", "| gate | result | detail |", "|---|---|---|"] + [f"| {g} | {'pass' if v['passed'] else 'fail'} | {v['detail']} |" for g, v in p["gates"].items()]
        fs = p["family"]; L += ["", f"DSR at the three N: " + "; ".join(f"N={n}: {f(v.get('dsr'))}" for n, v in fs["dsr"].items()) + f"; var_sr {f(fs['var_sr'])}; PBO {f(fs['pbo'].get('pbo'))} (S=16).", ""]
        L += ["Four-gate chain per coin (Holm m = 14, B2 = B4 = 2,000):", "", "| coin | G1 | p2 raw / adj | G3 | p4 raw / adj | adjusted pass | stopped at |", "|---|---|---|---|---|---|---|"]
        for coin in ("BTC", "ETH"):
            e = tr["chain_holm"][f"{k}|{coin}"]; L.append(f"| {coin} | {e['g1']} | {f(e['p2_raw'])} / {f(e['p2_adj'])} | {e['g3']} | {f(e['p4_raw'])} / {f(e['p4_adj'])} | {e['passed_all_adjusted']} | {e['stopped_at']} |")
        L += ["", "Controls:", ""] + controls_md(p["controls"]) + ["", "Market-conditions split (REGIME-RULE View 1, descriptive):", "", "| regime | trades | mean before fees | mean after fees |", "|---|---|---|---|"]
        for r, v in p["regime"].items(): L.append(f"| {r} | {v['n']} | {pct(v['mean_before_fees'])} | {pct(v['mean_after_fees'])} |")
        L += ["", why_failed(p)]
    L += ["", "## Sensitivity maps (every grid config's Block A trade count, net mean per trade, pooled Sharpe; no pick): see results-train.json, key grids.", ""]
    return "\n".join(L)

def render_whatif(wi):
    L = ["## What if I had started (descriptive; never a gate)", "", "End = close of the last snapshot bar. $1,000 total ($500 per coin). Open trades valued at the last close less exit cost. 10-year strategy fills begin 2017-01-01 00:00 UTC (data window start); the buy-and-hold row starts at the first bar at or after Dec 6, 2016 00:00 MST.", ""]
    for pname, rows in wi.items():
        L += [f"### {pname}", "", "| window | start (MST) | cost | BTC strategy / B&H | ETH strategy / B&H | BTC+ETH strategy / B&H |", "|---|---|---|---|---|---|"]
        for label, by in rows.items():
            for m, nm_ in (("before_fees", "before fees"), ("after_fees", "after fees"), ("after_fees_2x", "after fees 2x")):
                x = by[m]; L.append(f"| {label} | {mst(x['_start_ts'])} | {nm_} | {x['BTC']['strategy_end']:.2f} / {x['BTC']['bh_end']:.2f} | {x['ETH']['strategy_end']:.2f} / {x['ETH']['bh_end']:.2f} | {x['POOLED']['strategy_end']:.2f} / {x['POOLED']['bh_end']:.2f} |")
        L.append("")
    return "\n".join(L)

def render_venues(vts):
    L = ["## Venue table (descriptive; Kraken-primary remains pass/fail)", "", "Same trade log at every venue. Per side = published taker fee (+ measured Kraken touch for Kraken Pro only); other venues are LOWER BOUND (touch not measured). Binance.US: status per owner; descriptive only, never used for selection or as a gate. jurisdiction group first (Kraken Pro, OKX US, Gemini, Binance.US), cheapest taker fee first; Coinbase Advanced and Bitstamp follow, not confirmed.", ""]
    for vt in vts:
        L += [f"### {vt['primary']}", "", "| venue | tier | maker / taker | filed | fee check | status | RT cost | before fee note | pooled net/trade | total return | $1,000 end (10-year what-if start) | gap vs Kraken-primary (net/trade) |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in vt["rows"]:
            L.append(f"| {r['venue']} | {r['tier']} | {pct(r['maker'], 2)} / {pct(r['taker'], 2)} | {r['filed']} | {r['fee_check']['label']} | {r['status']} | {r['rt_cost_pct']:.4f}% | {r['touch']} | {pct(r['mean_net'])} | {pct(r['total_return'], 2)} | {r['end_value_10y']:.2f} | {pct(r['gap_vs_kraken_primary_mean_net'])} |")
        k = vt["kraken_primary"]; L += [f"| {k['venue']} | | | | | | {k['rt_cost_pct']:.4f}% | | {pct(k['mean_net'])} | {pct(k['total_return'], 2)} | {k['end_value_10y']:.2f} | 0 |", ""]
    return "\n".join(L)

def render_holdout(ho):
    L = ["## Block B (holdout, once; information-only)", "", "| primary | n | mean net 1x | mean net 2x | t | T1 | T2 | T3 | T7 | label |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k, p in ho.items():
        a = p["books"]["after_fees"]["POOLED"]; b = p["books"]["after_fees_2x"]["POOLED"]; g = p["gates"]
        L.append(f"| {k} | {a['n']} | {pct(a['mean_net'])} | {pct(b['mean_net'])} | {f(a['t_gate'])} | " + " | ".join("pass" if g[x]["passed"] else "fail" for x in ("T1", "T2", "T3", "T7")) + " | train gates not passed or passed: see train table; holdout for the record |")
    return "\n".join(L)
