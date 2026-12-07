"""CB-23 evaluation orchestration: train (Block A) gates T1-T7 and G for the seven primaries, holdout (Block B, once), what-if table, venue table, regime split.
All functions take bars (cb23_data.load layout) and return plain dicts (JSON-serialisable via `clean`). No file or network access except where stated."""
import sys, os, json, math, time
sys.dont_write_bytecode = True
import numpy as np
from multiprocessing import Pool
import cb23_study as S, cb23_ctrl as C, cb23_chain as CH, cb23_holm as HM, cb23_sets as X, hx_event as E
import r2_stats_copy as R2

SEED = 20261206
B_T4 = 1000; B_CTRL = 1000
# controls per set: (key, function, needs_draws). T7 keys are marked.
CONTROL_PLAN = {
    "TL": [("T7", C.tl_random_line, True), ("parallel_offset", C.tl_parallel_offset, True), ("random_entry", C.tl_random_entry, True), ("tim_bh", C.tim_bh, True), ("swing_table", C.tl_swing_table, False)],
    "CH": [("T7", C.ch_block_shuffle, True), ("rotated_band", C.ch_rotated_band, True), ("donchian_matched", C.ch_donchian_matched, False)],
    "WT": [("T7", C.wt_run_shuffle, True), ("filter_only", C.wt_filter_only, False), ("base_without_filter", C.wt_base_without_filter, False), ("neutral_entry", C.wt_neutral_entry, True), ("collapse", C.wt_collapse, False)],
    "DOW": [("T7", C.dow_shifted_eth, True), ("single_coin", C.dow_single_coin, False), ("bh_ma200", C.dow_bh_ma200, False), ("signals_per_year", C.dow_signals_per_year, False)],
    "VR": [("T7", C.vr_shuffled_volume, True), ("volumeless", C.vr_volumeless, True), ("random_entry", C.vr_random_entry, True), ("forward_base_rates", C.vr_forward_base_rates, "rng"), ("alt_triggers", C.vr_alt_triggers, False), ("utc_vs_ny", C.vr_utc_vs_ny, False)],
    "FIB": [("T7", C.fib_random_within7, True), ("random_uptrend", C.fib_random_uptrend, True), ("rw_hit_rate", C.fib_rw_hit_rate, False), ("random_level", C.fib_random_level, True)],
}

def clean(o):
    if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items() if not str(k).startswith("_")}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    if isinstance(o, np.ndarray): return [clean(v) for v in o.tolist()]
    if isinstance(o, (np.floating,)): return None if not np.isfinite(o) else float(o)
    if isinstance(o, float): return None if not math.isfinite(o) else o
    if isinstance(o, (np.integer,)): return int(o)
    if isinstance(o, (np.bool_,)): return bool(o)
    return o

# ------------------------------------------------------------------ worker globals (fork-inherited)
_G = {}
def _init(g): _G.update(g)

def _task(spec):
    kind = spec[0]; g = _G; dd, d1h, cs = g["dd"], g["d1h"], g["cs"]
    if kind == "chain":
        _, set_, coin, seed = spec; grid = S.grids()[set_]
        t = time.time(); r = CH.run_chain(set_, grid, dd, coin, cs[coin], B2=g["B2"], B4=g["B4"], seed=seed); r["secs"] = round(time.time() - t, 1); return spec, r
    if kind == "primary":
        _, pname, set_, cfg, seed = spec; return spec, primary_block(pname, set_, cfg, dd, d1h, cs, g["t0"], g["t1"], seed, g["B_t4"], g["B_ctrl"], g.get("only_t7", False))

def primary_block(pname, set_, cfg, dd, d1h, cs, t0, t1, seed, B_t4, B_ctrl, only_t7=False, do_t4=True):
    out = dict(name=pname, set=set_, cfg=cfg); t = time.time()
    rc = S.run_book(set_, cfg, dd, d1h, t0, t1)
    out["books"] = {m: S.book_metrics(rc, dd, cs, t0, t1, mult) for m, mult in (("before_fees", 0.0), ("after_fees", 1.0), ("after_fees_2x", 2.0))}
    out["buy_hold"] = {m: S.bh_metrics(dd, cs, t0, t1, mult) for m, mult in (("before_fees", 0.0), ("after_fees", 1.0), ("after_fees_2x", 2.0))}
    out["_trades"] = out["books"]["after_fees"]["_pooled_trades"]
    out["trade_log"] = trade_log(rc, dd, cs, t0, t1)
    if do_t4: out["T4"] = CH.primary_perm_p(set_, cfg, dd, d1h, cs, t0, t1, B=B_t4, seed=seed)
    rng = np.random.default_rng(seed + 1); ctx = C.Ctx(set_, cfg, dd, d1h, cs, t0, t1, rc); out["controls"] = {}
    for key, fn, kind in CONTROL_PLAN[set_]:
        if only_t7 and key != "T7": continue
        try:
            with S.start_at(t0):
                if kind is True: r = fn(ctx, rng, B_ctrl)
                elif kind == "rng": r = fn(ctx, rng, B_ctrl)
                elif "rng" in fn.__code__.co_varnames[:fn.__code__.co_argcount]: r = fn(ctx, rng)
                else: r = fn(ctx)
        except Exception as e: r = dict(name=key, status="not measured", reason=f"control raised {type(e).__name__}: {e}")
        out["controls"][key] = r
    out["regime"] = regime_split(rc, dd, cs, t0, t1)
    out["secs"] = round(time.time() - t, 1); return out

def trade_log(rc, dd, cs, t0, t1):
    rows = []
    for c, (r, b) in rc.items():
        tr = S.trades_in(r, b, cs[c], t0, t1); tr2 = S.trades_in(r, b, cs[c] * 2, t0, t1)
        for i in range(len(tr["net"])):
            rows.append(dict(coin=c, fill_ts=int(tr["ts"][i]), exit_ts=int(tr["xts"][i]), entry_px=float(tr["ep"][i]), exit_px=float(tr["xp"][i]), reason=int(tr["reason"][i]),
                             gross=float(tr["gross"][i]), net_1x=float(tr["net"][i]), net_2x=float(tr2["net"][i])))
    return rows

# ------------------------------------------------------------------ market-conditions split (REGIME-RULE View 1)
def regime_label(d, day_ts):
    i = int(np.searchsorted(d["ts"], day_ts, side="right") - 1)
    if i < 91: return "Unlabeled"
    R = d["c"][i - 1] / d["c"][i - 91] - 1.0
    return "Rising" if R > 0.15 else ("Falling" if R < -0.15 else "Sideways")

def regime_split(rc, dd, cs, t0, t1):
    out = {k: dict(n=0, gross=[], net=[]) for k in ("Rising", "Sideways", "Falling", "Unlabeled")}
    for c, (r, b) in rc.items():
        tr = S.trades_in(r, b, cs[c], t0, t1)
        for ts, g, nt in zip(tr["ts"], tr["gross"], tr["net"]):
            lab = regime_label(dd[c], int(ts)); out[lab]["n"] += 1; out[lab]["gross"].append(g); out[lab]["net"].append(nt)
    return {k: dict(n=v["n"], mean_before_fees=(float(np.mean(v["gross"])) if v["n"] else None), mean_after_fees=(float(np.mean(v["net"])) if v["n"] else None)) for k, v in out.items()}

# ------------------------------------------------------------------ DSR trial count
def parse_log_cum_n(text):
    """highest number written after the word 'cumulative' (within 80 chars) in the log; heuristic, printed; the raise-only floor N_FLOOR binds"""
    import re
    best = 0
    for m in re.finditer(r"cumulative[^|\n]{0,80}?(\d[\d,]{2,})", text, flags=re.I):
        try: best = max(best, int(m.group(1).replace(",", "")))
        except ValueError: pass
    return best

def n_trials_for_run(log_text):
    cum = parse_log_cum_n(log_text); return max(S.N_FLOOR, cum + 2903), cum

# ------------------------------------------------------------------ train
def run_train(dd, d1h, cs, n_trials, workers=2, B2=2000, B4=2000, B_t4=B_T4, B_ctrl=B_CTRL, seed=SEED, progress=None, t0=None, t1=None):
    """dd: Block A bars (loader truncated). Returns the full train result dict."""
    t0 = S.WIN0 if t0 is None else t0; t1 = S.SPLIT if t1 is None else t1; G = S.grids(); res = dict(primaries={}, chains={}, grids={}); say = progress or (lambda s: None)
    g = dict(dd=dd, d1h=d1h, cs=cs, B2=B2, B4=B4, t0=t0, t1=t1, B_t4=B_t4, B_ctrl=B_ctrl)
    specs = []
    for i, (set_, coin) in enumerate([(s, c) for s in ("TL", "CH", "WT", "DOW", "VR", "FIB") for c in ("BTC", "ETH")]): specs.append(("chain", set_, coin, seed + 100 + i))
    for i, (pname, set_, cfg) in enumerate(S.PRIMARIES): specs.append(("primary", pname, set_, cfg, seed + 10 * i))
    specs.sort(key=lambda s: 0 if s[0] == "chain" and s[1] in ("DOW", "TL") else 1)       # longest first
    with Pool(workers, initializer=_init, initargs=(g,)) as pool:
        for spec, r in pool.imap_unordered(_task, specs, chunksize=1):
            if spec[0] == "chain": res["chains"][f"{spec[1]}|{spec[2]}"] = r; say(f"chain {spec[1]} {spec[2]} done: {r.get('stopped_at') or 'all four gates'} ({r.get('secs')} s)")
            else: res["primaries"][spec[1]] = r; say(f"primary {spec[1]} done ({r['secs']} s)")
    gbs = {}
    for set_ in ("TL", "CH", "WT", "DOW", "VR", "FIB"):
        gb = S.grid_block(set_, G[set_], dd, d1h, cs, t0, t1); gbs[set_] = gb; say(f"grid {set_} ({len(G[set_])} configs) done")
        res["grids"][set_] = dict(n_cfgs=len(G[set_]), sensitivity=[dict(cfg=nm_, n=n, mean_net=m, sharpe=sh) for nm_, n, m, sh in zip(gb["names"], gb["n"], gb["mean"], gb["sharpe"])])
    # gates
    p4 = []; order = [p[0] for p in S.PRIMARIES]
    for pname in order: p4.append(res["primaries"][pname]["T4"]["p"])
    adj = R2.holm(p4, S.M_PRIM)
    chain_in = {}; oos = {}
    for pname, set_, cfg in S.PRIMARIES:
        for coin in ("BTC", "ETH"):
            r = res["chains"][f"{set_}|{coin}"]; chain_in[f"{pname}|{coin}"] = r; oos[f"{pname}|{coin}"] = r["N"] - E.W_DEFAULT
    chain_eval = HM.evaluate_chains(chain_in, oos, HM.M_FIXED); res["chain_holm"] = chain_eval
    for (pname, set_, cfg), a in zip(S.PRIMARIES, adj):
        pr = res["primaries"][pname]; k = [json.dumps(sorted(c.items())) for c in G[set_]]
        kidx = next(i for i, c in enumerate(G[set_]) if c == cfg); fs = S.family_stats(gbs[set_], kidx, [n_trials, len(G[set_]), 1])
        dsr_pick = fs["dsr"][str(n_trials)]["dsr"]
        a1 = pr["books"]["after_fees"]["POOLED"]; a2 = pr["books"]["after_fees_2x"]["POOLED"]; t7 = pr["controls"]["T7"]
        gates = {}
        gates["T1"] = (a1["n"] >= 100, f"n = {a1['n']}")
        gates["T2"] = (a1["t_gate"] is not None and a1["t_gate"] > 3, f"min(trade t, cluster t) = {a1['t_gate']}")
        gates["T3"] = (a1["mean_net"] is not None and a1["mean_net"] > 0 and a2["mean_net"] is not None and a2["mean_net"] > 0, f"net mean 1x {a1['mean_net']}, 2x {a2['mean_net']}")
        gates["T4"] = (a < 0.05, f"raw p {pr['T4']['p']}, Holm m=7 adjusted {a}")
        gates["T5"] = (dsr_pick is not None and dsr_pick >= 0.95, f"DSR {dsr_pick} at N = {n_trials}")
        pbo = fs["pbo"].get("pbo"); gates["T6"] = (pbo is not None and pbo <= 0.5, f"PBO {pbo}")
        gates["T7"] = (t7.get("p") is not None and t7["p"] <= 0.05, f"p {t7.get('p')}")
        gc = {coin: chain_eval[f"{pname}|{coin}"] for coin in ("BTC", "ETH")}
        gates["G"] = (any(v["passed_all_adjusted"] for v in gc.values()), f"BTC {gc['BTC']['passed_all_adjusted']} (stopped at {gc['BTC']['stopped_at']}), ETH {gc['ETH']['passed_all_adjusted']} (stopped at {gc['ETH']['stopped_at']})")
        pr["T4_holm_adj"] = a; pr["family"] = fs; pr["gates"] = {k_: dict(passed=bool(v[0]), detail=v[1]) for k_, v in gates.items()}
        pr["train_passed"] = bool(all(v[0] for v in gates.values()))
    return res

# ------------------------------------------------------------------ holdout (Block B), once
def run_holdout(dd_full, d1h, cs, workers=1, B_ctrl=B_CTRL, seed=SEED + 7, progress=None):
    out = {}; t0 = S.SPLIT; t1 = max(int(d["ts"][-1]) for d in dd_full.values()) + S.DAY
    for i, (pname, set_, cfg) in enumerate(S.PRIMARIES):
        r = primary_block(pname, set_, cfg, dd_full, d1h, cs, t0, t1, seed + i, 0, B_ctrl, only_t7=True, do_t4=False)
        a1 = r["books"]["after_fees"]["POOLED"]; a2 = r["books"]["after_fees_2x"]["POOLED"]
        r["gates"] = dict(T1=dict(passed=bool(a1["n"] >= 100), detail=f"n = {a1['n']}"), T2=dict(passed=bool(a1["t_gate"] is not None and a1["t_gate"] > 3), detail=f"t = {a1['t_gate']}"),
                          T3=dict(passed=bool(a1["mean_net"] is not None and a1["mean_net"] > 0 and a2["mean_net"] is not None and a2["mean_net"] > 0), detail=f"1x {a1['mean_net']}, 2x {a2['mean_net']}"),
                          T7=dict(passed=bool(r["controls"]["T7"].get("p") is not None and r["controls"]["T7"]["p"] <= 0.05), detail=f"p {r['controls']['T7'].get('p')}"))
        out[pname] = r
        if progress: progress(f"holdout {pname} done")
    return out

def run_whatif(dd_full, d1h, cs, mults=(0.0, 1.0, 2.0)):
    out = {}
    for pname, set_, cfg in S.PRIMARIES:
        out[pname] = {}
        for label, date in S.WHATIF:
            out[pname][label] = {m: S.whatif_row(set_, cfg, dd_full, d1h, cs, label, date, mult=mm) for m, mm in zip(("before_fees", "after_fees", "after_fees_2x"), mults)}
    return out

# ------------------------------------------------------------------ venue table (NOTE 2, 4, 5): descriptive, never pass/fail
VENUES = [  # name, tier, maker, taker (fractions), page, filed (date/time MST), jurisdiction status per NOTE 2 / NOTE 4, group
    dict(name="Kraken Pro", tier="Tier 1 ($0-2.5K 30-day)", maker=0.0040, taker=0.0080, page="kraken.com/pro/fees", filed="2026-12-04 23:28 MST", status="OFFICIAL", group=1, expect="0.80"),
    dict(name="OKX US", tier="Regular", maker=0.0020, taker=0.0035, page="venue-alternatives file", filed="2026-12-03", status="official by exclusion", group=1, expect=None),
    dict(name="Gemini (ActiveTrader)", tier="entry", maker=0.0060, taker=0.0120, page="venue-alternatives file", filed="2026-12-03", status="OFFICIAL", group=1, expect=None),
    dict(name="Binance.US Advanced", tier="Advanced", maker=0.0, taker=0.0002, page="binance.us/fees", filed="2026-12-04 23:30 MST", status="OFFICIAL yes (team venue file); status per owner", group=1, expect="0.02"),
    dict(name="Coinbase Advanced", tier="Intro ($0-10K)", maker=0.0050, taker=0.0090, page="coinbase.com/advanced-vip", filed="2026-12-04 23:28 MST", status="not officially confirmed (venue status per owner)", group=2, expect="0.90"),
    dict(name="Bitstamp (by Robinhood)", tier="under $10K 30-day", maker=0.0030, taker=0.0040, page="venue-alternatives file", filed="2026-12-03 23:43 MST", status="UNVERIFIED", group=2, expect=None),
]
FEE_URLS = {"Kraken Pro": "https://www.kraken.com/features/fee-schedule", "Binance.US Advanced": "https://www.binance.us/fees", "Coinbase Advanced": "https://www.coinbase.com/advanced-fees"}

def reread_fees(timeout=15):
    """free fetch of the public schedule pages; 're-read: filed figure present' only when the page text contains the filed taker figure; otherwise the filed figure is kept and labelled. Network errors are labels, not failures."""
    import urllib.request, datetime
    out = {}
    for v in VENUES:
        url = FEE_URLS.get(v["name"]); stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M MST")
        if not url or not v["expect"]: out[v["name"]] = dict(label="filed figure, not re-read", fetched=None); continue
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}); txt = urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "ignore")
            out[v["name"]] = dict(label=("re-read: filed taker figure found on the page" if v["expect"] in txt else "page read, filed figure not found in static text: filed figure kept, not re-read"), fetched=stamp)
        except Exception as e: out[v["name"]] = dict(label=f"filed figure, not re-read ({type(e).__name__})", fetched=stamp)
    return out

def venue_table(set_, cfg, dd_full, d1h, cs_kraken, touch_side, fee_status=None, pname=""):
    """same trade log (same fills and exits) re-costed per venue: per side = taker fee (+ the measured Kraken touch for Kraken Pro only; other venues LOWER BOUND, touch not measured).
    Kraken-primary row = the pass/fail cost. 10-year start end value from the what-if window."""
    rows = []
    for v in VENUES:
        per_side = {c: v["taker"] + (touch_side.get(c, 0.0) if v["name"] == "Kraken Pro" else 0.0) for c in dd_full}
        t0 = S.WIN0; t1 = max(int(d["ts"][-1]) for d in dd_full.values()) + S.DAY
        rc = S.run_book(set_, cfg, dd_full, d1h, t0, t1); bm = S.book_metrics(rc, dd_full, per_side, t0, t1, 1.0)["POOLED"]
        w = S.whatif_row(set_, cfg, dd_full, d1h, per_side, "10 years", "2016-12-06")["POOLED"]["strategy_end"]
        rows.append(dict(venue=v["name"], tier=v["tier"], maker=v["maker"], taker=v["taker"], page=v["page"], filed=v["filed"], status=v["status"], group=v["group"],
                         fee_check=(fee_status or {}).get(v["name"], dict(label="filed figure, not re-read")), rt_cost_pct=100 * 2 * per_side["BTC"],
                         touch=("measured Kraken touch included" if v["name"] == "Kraken Pro" else "not measured: fee only, LOWER BOUND"),
                         n=bm["n"], mean_net=bm["mean_net"], total_return=bm["total_return"], end_value_10y=w))
    kr = {c: cs_kraken[c] for c in dd_full}; t0 = S.WIN0; t1 = max(int(d["ts"][-1]) for d in dd_full.values()) + S.DAY
    rc = S.run_book(set_, cfg, dd_full, d1h, t0, t1); kb = S.book_metrics(rc, dd_full, kr, t0, t1, 1.0)["POOLED"]
    base = dict(venue="Kraken-primary (pass/fail row)", rt_cost_pct=100 * 2 * kr["BTC"], n=kb["n"], mean_net=kb["mean_net"], total_return=kb["total_return"],
                end_value_10y=S.whatif_row(set_, cfg, dd_full, d1h, kr, "10 years", "2016-12-06")["POOLED"]["strategy_end"])
    for r in rows: r["gap_vs_kraken_primary_mean_net"] = (r["mean_net"] - base["mean_net"]) if (r["mean_net"] is not None and base["mean_net"] is not None) else None
    rows.sort(key=lambda r: (r["group"], r["taker"])); return dict(primary=pname, rows=rows, kraken_primary=base, label="venue table, descriptive; Kraken-primary remains pass/fail")
