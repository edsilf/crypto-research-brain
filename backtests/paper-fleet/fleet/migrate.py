"""One-time state migration for the Kraken-primary cost amendment (backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md).
Nothing is rewritten: old-rule accounting is renamed 'legacy_2220' (cash, per-position entry costs and curve history are kept
as they were), new-rule accounting starts for open positions at the migration run, and a re-score of every open position
under BOTH rules is written to rescore/ (exclusive create, chmod 444)."""
import os, json, csv, copy, datetime as dt
from . import config, profiles as PF, costs as C, book as B

MIG_ID = "kraken_primary_2326"
NEW_PROFILES = ["passfail", "passfail_2x", "okx_us_ref", "bitstamp_ref"]

def _leg(side, opening):
    return ("buy" if side == "long" else "sell") if opening else ("sell" if side == "long" else "buy")

def _rename_old(book):
    c = book["cash"]
    c["legacy_2220"] = c.get("passfail", config.BANKROLL); c["legacy_2220_2x"] = c.get("passfail_2x", config.BANKROLL)
    c.pop("kraken_t1_taker", None)
    for pos in book["open"]:
        ec = pos["entry_cost"]
        ec["legacy_2220"] = ec.get("passfail"); ec["legacy_2220_2x"] = ec.get("passfail_2x")
        ec.pop("kraken_t1_taker", None)

def _new_entry_costs(pos, sym):
    m1 = pos.get("meas_entry")
    out = {}
    for p in NEW_PROFILES:
        rt = PF.rt_cost("cex", p, sym, None if m1 is None else 2 * m1)
        out[p] = None if rt is None else pos["notional"] * rt / 2
    return out

def migrate_method(ctx, m, mst, now_iso, books, rescore_rows):
    """Returns True if migrated. CEX methods only."""
    if m.segment != "cex" or mst.get("migrations", {}).get(MIG_ID): return False
    mig = mst.setdefault("migrations", {})
    cb_cache = {}
    # ---- books ----
    for bn in books:
        bk = mst[bn]
        if bk["closed"] > 0:
            ctx.log("error", f"{m.name}: book {bn} already has closed trades; migration cannot recompute new-rule cash (skipped)"); continue
        eq_old = B.equity(bk, ctx.marks, "passfail")
        eq2_old = B.equity(bk, ctx.marks, "passfail_2x")
        _rename_old(bk)
        for pos in bk["open"]:
            pos["entry_cost"].update(_new_entry_costs(pos, pos["sym"]))
        spent = {p: sum((pos["entry_cost"].get(p) or 0.0) for pos in bk["open"]) for p in NEW_PROFILES}
        for p in NEW_PROFILES: bk["cash"][p] = config.BANKROLL - spent[p]
        bk["null_profiles"] = PF.static_null("cex")
        # ---- re-score of the open positions under both rules ----
        for pos in bk["open"]:
            sym = pos["sym"]; coin = ctx.coins.get(pos["coin_key"])
            try:
                if sym not in ctx.books: ctx.books[sym] = C.cex_book(ctx.client, sym)
                kb = ctx.books[sym]
                if sym not in cb_cache: cb_cache[sym] = C.cex_book_coinbase(ctx.client, sym)
                cbk = cb_cache[sym]
                mid_k = (kb["bids"][0][0] + kb["asks"][0][0]) / 2
                exit_leg, entry_leg = _leg(pos["side"], False), _leg(pos["side"], True)
                exit_notional = pos["size"] * mid_k
                wk_exit = C.walk(kb, exit_leg, exit_notional); wk_entry = C.walk(kb, entry_leg, pos["notional"])
                wc_exit = C.walk(cbk, exit_leg, exit_notional)
                gross = B.unreal(pos, mid_k)
                avg_n = (pos["notional"] + exit_notional) / 2
                m_entry_cb = pos.get("meas_entry")
                # OLD rule (COST-RULE-2220): Binance.US 0.04% RT + measured (entry leg measured at entry on Coinbase, exit leg Coinbase now), floor 0.70%
                rt_old = None if m_entry_cb is None else max(2 * PF.BUS_TAKER + m_entry_cb + wc_exit["cost_frac"], PF.FLOOR_RT)
                # NEW rule: 2 x 0.80% + measured Kraken (entry leg = Kraken book now at the entry size, as the Kraken entry book was not captured at entry; exit leg Kraken now), floor 0.70%
                rt_new = max(2 * PF.KRAKEN_TAKER + wk_entry["cost_frac"] + wk_exit["cost_frac"], PF.FLOOR_RT)
                rescore_rows.append(dict(
                    method=f"{m.name}/{m.version}", book=bn, trade_id=pos["trade_id"], coin=sym, side=pos["side"],
                    entry_price=pos["entry"], entry_time=dt.datetime.fromtimestamp(pos["entry_ts"], dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                    stop=pos["stop"], target=pos["target"], size=pos["size"], entry_notional=round(pos["notional"], 4),
                    mark_kraken_mid=mid_k, mark_time=now_iso, gross_unrealized_pnl=round(gross, 6),
                    entry_leg_measured_bps_coinbase_at_entry=None if m_entry_cb is None else round(m_entry_cb * 1e4, 4),
                    exit_leg_measured_bps_coinbase_now=round(wc_exit["cost_frac"] * 1e4, 4),
                    kraken_touch_spread_bps_now=round(wk_exit["spread_bps"], 4),
                    entry_leg_measured_bps_kraken_now_proxy=round(wk_entry["cost_frac"] * 1e4, 4),
                    exit_leg_measured_bps_kraken_now=round(wk_exit["cost_frac"] * 1e4, 4),
                    old_rule_rt_cost_bps=None if rt_old is None else round(rt_old * 1e4, 3),
                    old_rule_pnl_if_closed_now=None if rt_old is None else round(gross - avg_n * rt_old, 6),
                    old_rule_2x_pnl_if_closed_now=None if rt_old is None else round(gross - avg_n * 2 * rt_old, 6),
                    new_rule_rt_cost_bps=round(rt_new * 1e4, 3),
                    new_rule_pnl_if_closed_now=round(gross - avg_n * rt_new, 6),
                    new_rule_2x_pnl_if_closed_now=round(gross - avg_n * 2 * rt_new, 6),
                    entry_cost_booked_old_rule_usd=None if pos["entry_cost"].get("legacy_2220") is None else round(pos["entry_cost"]["legacy_2220"], 6),
                    entry_cost_booked_new_rule_usd=None if pos["entry_cost"].get("passfail") is None else round(pos["entry_cost"]["passfail"], 6),
                    book_equity_old_rule_usd=None if eq_old is None else round(eq_old, 4),
                    book_equity_new_rule_usd=round(B.equity(bk, ctx.marks, "passfail"), 4),
                    book_equity_old_rule_2x_usd=None if eq2_old is None else round(eq2_old, 4),
                    book_equity_new_rule_2x_usd=round(B.equity(bk, ctx.marks, "passfail_2x"), 4)))
            except Exception as e:
                ctx.log("error", f"{m.name}: re-score of {pos['trade_id']} failed", detail=str(e))
    # ---- baseline (equal-weight buy-and-hold): old accounting renamed; new-rule entry cost from a Kraken measurement at migration ----
    bl = mst.get("baseline")
    if bl and bl.get("cash"):
        c = bl["cash"]
        c["legacy_2220"] = c.get("passfail"); c["legacy_2220_2x"] = c.get("passfail_2x"); c.pop("kraken_t1_taker", None)
        keys = list(bl["holdings"].keys()); n = max(1, len(keys)); alloc = config.BANKROLL / n
        costs = {p: 0.0 for p in NEW_PROFILES}
        for k in keys:
            coin = ctx.coins.get(k)
            if not coin: continue
            mm = C.measure_cex(ctx.client, coin["sym"], "buy", alloc, ctx.books)["cost_frac"]
            for p in NEW_PROFILES:
                rt = PF.rt_cost("cex", p, coin["sym"], 2 * mm)
                costs[p] += alloc * rt / 2
        for p in NEW_PROFILES: c[p] = -costs[p]
        bl["migration_note"] = "new-rule entry cost measured on the Kraken book at the migration run (formation books were not stored)"
    # ---- curves: keep history; old-rule history copied to legacy curves ----
    cur = mst.get("curves", {})
    for src, dst in (("strategy", "sens_legacy_2220"), ("baseline", "sens_legacy_2220_baseline"), ("random", "sens_legacy_2220_random"),
                     ("passfail_2x", "sens_legacy_2220_2x"), ("passfail_2x_baseline", "sens_legacy_2220_2x_baseline"),
                     ("passfail_2x_random", "sens_legacy_2220_2x_random")):
        if src in cur and dst not in cur: cur[dst] = copy.deepcopy(cur[src])
    for k in ("passfail_2x", "passfail_2x_baseline", "passfail_2x_random"): cur.pop(k, None)
    mst.setdefault("curve_rule_changes", []).append(dict(ts=now_iso, amendment=MIG_ID,
        note="from this point 'strategy'/'baseline'/'random' (and *_2x) use the Kraken-primary pass/fail cost; the previous history of those curves was accounted under COST-RULE-2220 and is kept unchanged (copied to sens_legacy_2220*)"))
    mig[MIG_ID] = now_iso
    return True

def write_rescore(rows, now_iso):
    if not rows: return None
    os.makedirs(os.path.join(config.ROOT, "rescore"), exist_ok=True)
    stamp = now_iso.replace("-", "").replace(":", "")[:13]
    base = os.path.join(config.ROOT, "rescore", f"{stamp}-kraken-primary-open-trades-old-vs-new-rule")
    for ext in ("csv", "json"):
        assert not os.path.exists(f"{base}.{ext}")
    with open(base + ".csv", "x", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    with open(base + ".json", "x") as f:
        json.dump(dict(generated=now_iso, amendment=MIG_ID, amendment_file=PF.KRAKEN_AMEND_FILE, amendment_sha256=PF.KRAKEN_AMEND_SHA,
                       note=("Open paper trades re-scored under the OLD rule (COST-RULE-2220: Binance.US 0.04% RT + measured, floor 0.70% RT) and the NEW rule (Kraken-primary: 2 x 0.80% + measured Kraken spread/slippage, floor 0.70%), "
                             "each also at 2x. P&L is hypothetical 'if closed now' at the Kraken mid. Past rows/results are not rewritten."), rows=rows), f, indent=1)
    for ext in ("csv", "json"): os.chmod(f"{base}.{ext}", 0o444)
    return base


DEX_MIG_ID = "dex_measured_components_2340"

def migrate_dex_method(ctx, m, mst, now_iso, books):
    """DEX books had no opened/closed trades when the amendment landed (asserted); profiles are reset to the per-leg set, the baseline's
    new-profile entry cost is measured at the migration run, old curve history is kept (gross history copied to sens_gross*)."""
    if m.segment != "dex" or mst.get("migrations", {}).get(DEX_MIG_ID): return False
    for bn in books:
        bk = mst[bn]
        if bk["closed"] > 0 or bk["open"]:
            ctx.log("error", f"{m.name}: DEX book {bn} has trades; migration skipped (needs manual review)"); return False
    mig = mst.setdefault("migrations", {})
    for bn in books:
        bk = mst[bn]; bk["cash"] = {p: config.BANKROLL for p in PF.DEX}; bk["null_profiles"] = []
        bk["day_start_equity"] = config.BANKROLL
    bl = mst.get("baseline")
    if bl and bl.get("holdings"):
        keys = list(bl["holdings"].keys()); alloc = config.BANKROLL / max(1, len(keys)); costs = {p: 0.0 for p in PF.DEX}; ok = {p: True for p in PF.DEX}
        for k in keys:
            coin = ctx.coins.get(k)
            if not coin or not coin.get("price_now"): continue
            from . import costs as C
            cost = C.measure_dex(ctx.client, coin, "buy", alloc, coin["price_now"], ctx.state)
            mm = B.leg_meas("dex", cost)
            for p in PF.DEX:
                lc = PF.DEX[p][1](coin["sym"], mm)
                if lc is None: ok[p] = False
                else: costs[p] += alloc * lc
        bl["cash"] = {p: (-costs[p] if ok[p] else None) for p in PF.DEX}
        bl["migration_note"] = "per-leg DEX entry cost measured on the Jupiter quote + network + MEV at the migration run (formation costs were not stored; no trades existed)"
    cur = mst.get("curves", {})
    for src, dst in (("strategy", "sens_gross"), ("baseline", "sens_gross_baseline"), ("random", "sens_gross_random")):
        if src in cur and dst not in cur: cur[dst] = copy.deepcopy(cur[src])
    mst.setdefault("curve_rule_changes", []).append(dict(ts=now_iso, amendment=DEX_MIG_ID,
        note="from this point 'strategy'/'baseline'/'random' use the DEX pass/fail cost (per leg max(measured all-in, 2%)); earlier history of those curves was GROSS (net was null) and is kept unchanged (copied to sens_gross*)"))
    mig[DEX_MIG_ID] = now_iso
    return True
