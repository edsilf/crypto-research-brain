#!/usr/bin/env python3
"""PAPER-ONLY simulated trading fleet. One run = fetch public market data, mark/close open paper positions, take new
paper entries per pre-registered method, update baselines/random controls, append logs, rewrite results/*.json.
Never places orders, never calls an order/trade/account endpoint, never moves funds, never touches Binance.

Usage:  venv/bin/python run_fleet.py   (see README.md)"""
import os, sys, json, csv, time, fcntl, traceback, datetime as dt, math
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fleet import config, data, book as B, prereg
from fleet.http import Client, DataError
from fleet.methods import ALL as METHODS
from fleet.methods.base import H

from fleet import profiles as PF
PROFILE_COLS = sorted(set(PF.CEX) | set(PF.DEX))
TRADE_COLS = (["timestamp", "trade_id", "book", "method", "version", "category", "segment", "coin", "coin_key", "venue",
               "cost_model", "data_source", "side", "entry", "exit", "stop", "target", "size", "notional", "gross_pnl",
               "cost_rule", "pnl", "pnl_2x", "cost_passfail_rt_bps", "measured_rt_bps", "fee_leg_bps", "spread_bps", "half_spread_bps",
               "slippage_bps", "entry_spread_bps", "entry_slippage_bps", "book_source", "book_ts", "depth_exhausted",
               "dex_quote_cost_bps", "dex_quote_route", "price_impact_bps", "network_cost_bps", "mev_allowance_bps", "allin_leg_bps"] + [f"pnl_{p}" for p in PROFILE_COLS if p not in ("passfail", "passfail_2x")]
              + ["status", "exit_reason", "entry_time", "exit_time", "note", "equity_after", "equity_after_source"])
from fleet import costs as C, evaluate as EV, migrate as MG, dexcost, equity_log, memory_gate

def iso(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

class Logger:
    def __init__(self):
        os.makedirs(config.LOG_DIR, exist_ok=True)
        self.f = open(os.path.join(config.LOG_DIR, "fleet.log"), "a")
        self.err = open(os.path.join(config.LOG_DIR, "errors.jsonl"), "a")
        self.n_err = 0
    def __call__(self, level, msg, detail=None):
        line = f"{iso(time.time())} {level.upper():5s} {msg}" + (f" | {detail}" if detail else "")
        self.f.write(line + "\n"); self.f.flush(); print(line)
        if level in ("error", "warn"):
            self.err.write(json.dumps(dict(ts=iso(time.time()), level=level, msg=msg, detail=detail)) + "\n"); self.err.flush()
            if level == "error": self.n_err += 1

def append_csv(path, cols, rows, always_header=False):
    """Append rows. If the header has changed, archive the old file BUT copy every existing row into the new
    schema (blank for new columns) so still-open trades are not dropped. That drop happened on 2026-12-04T06:42:33Z
    (SOL short S-round_number_osler-v1-1796362028-2 was left only in the pre-schema file and in state)."""
    cols = list(cols)
    carried = []
    if os.path.exists(path):
        with open(path, newline="") as f0:
            head = next(csv.reader(f0), None)
        if head is not None and head != cols:
            stamp = iso(time.time()).replace("-", "").replace(":", "")
            archived = path[:-4] + f".pre-schema-{stamp}.csv"
            os.rename(path, archived)
            with open(archived, newline="") as f0:
                carried = list(csv.DictReader(f0))
    if not rows and not carried and not (always_header and not os.path.exists(path)):
        return
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        if new: w.writeheader()
        for r in list(carried) + list(rows or []):
            w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in cols})

def _csv_ids(path):
    if not os.path.exists(path): return set()
    with open(path, newline="") as f:
        return {r["trade_id"] for r in csv.DictReader(f) if r.get("trade_id")}

def backfill_open_row(path, pos, m, bookname, now, log):
    """Write a synthetic 'open' row for a position that is in state but missing from the CSV. Does not invent fills."""
    row = trade_row(pos, m, "open", None, pos.get("entry_ts") or now, bookname)
    note = (row.get("note") or "")
    row["note"] = (note + " | BACKFILL: open row restored from fleet state because it was missing from " + os.path.basename(path)).strip(" |")
    append_csv(path, TRADE_COLS, [row])
    log("error", f"backfilled missing open row {pos['trade_id']} ({pos.get('sym')}) into {os.path.basename(path)}")
    return row

def reconcile_open_csvs(state, methods, now, log):
    """Every still-open paper position must have a row in trades.csv (strategy book) or controls.csv (other books)."""
    t_ids, c_ids = _csv_ids(config.TRADES_CSV), _csv_ids(config.CONTROLS_CSV)
    missing = 0
    for m in methods:
        mst = state["methods"].get(f"{m.name}@{m.version}") or {}
        for bn in ["strategy", "control"] + list(getattr(m, "extra_books", []) or []):
            dest = config.TRADES_CSV if bn == "strategy" else config.CONTROLS_CSV
            have = t_ids if bn == "strategy" else c_ids
            for pos in (mst.get(bn) or {}).get("open") or []:
                if pos["trade_id"] in have: continue
                backfill_open_row(dest, pos, m, bn, now, log)
                have.add(pos["trade_id"]); missing += 1
    if missing:
        log("error", f"reconcile_open_csvs backfilled {missing} missing open row(s)")
    else:
        log("info", "reconcile_open_csvs: every open position has a CSV row")
    return missing

def atomic_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f: json.dump(obj, f, indent=1, default=str)
    os.replace(tmp, path)

class Ctx:
    def __init__(self, now, client, log, state):
        self.now = now; self.now_iso = iso(now); self.current_bar_ts = int(now // H * H)
        self.client = client; self.log = log; self.state = state
        self.coins = {}; self._trades = {}; self.notes = []
        self.graveyard = {}; self.macro_events = []
        self.cur_method = None
    def note(self, msg):
        self.notes.append(msg); self.log("info", msg)
    def method_start(self, m):
        return self.state["methods"][f"{m.name}@{m.version}"]["registered_ts"]
    def get_trades(self, coin):
        k = coin["key"]
        if k not in self._trades:
            try:
                if coin["tier"] == "meme":
                    return None, "blocked: no allowed DEX trade source (GeckoTerminal dropped 2026-12-03 23:50 MST)"
                else: tr, src = data.cex_trades(self.client, coin["sym"], self.now)
                self._trades[k] = (tr, src)
            except Exception as e:
                self.log("error", f"trades fetch failed {coin['sym']}", detail=str(e)); self._trades[k] = (None, f"error: {e}")
        return self._trades[k]
    def creator_of(self, coin):
        cache = self.state.setdefault("creators", {})
        m = coin["mint"]
        if m in cache and cache[m].get("note") != "rpc_error": return cache[m]
        if not m.endswith("pump"):
            cache[m] = dict(creator=None, note="not a pump.fun mint (no 'pump' suffix); creator not measured"); return cache[m]
        try:
            from fleet.solana import pump_creator
            cr, note = pump_creator(self.client, m)
            cache[m] = dict(creator=cr, note=note, checked=self.now_iso)
        except Exception as e:
            self.log("error", f"creator lookup failed {coin['sym']}", detail=str(e))
            return dict(creator=None, note="rpc_error")
        return cache[m]
    def log_row(self, fname, row):
        p = os.path.join(config.DATA_DIR, fname)
        append_csv(p, list(row.keys()), [row])

def load_state():
    if os.path.exists(config.STATE_FILE):
        return json.load(open(config.STATE_FILE))
    return {"methods": {}, "creators": {}, "meme_registry": {}, "last_marks": {}, "created": iso(time.time())}

def venue_of(m):
    return ("Kraken Pro (primary venue, amendment 2026-12-03 23:26): fills/marks/costs from Kraken public Depth+Ticker (Coinbase book only as logged fallback); candles for signals and stop scans from Coinbase Exchange (Kraken fallback); pass/fail fee = Kraken Pro T1 taker 0.80%/side; sensitivity rows Kraken maker, Binance.US Advanced, OKX/Bitstamp references"
            if m.segment == "cex" else "solana-dex: marks and fills from Jupiter executable quote (api.jup.ag/swap/v1/quote, Metis); no GeckoTerminal, no DexScreener; new entries blocked (no allowed OHLC/trade source)")

def cost_cols(m, cost):
    if not cost: return {}
    if m.segment == "cex":
        if cost.get("error"): return dict(note_cost=cost["error"])
        return dict(spread_bps=round(cost["spread_bps"], 4), half_spread_bps=round(cost["half_spread_bps"], 4),
                    slippage_bps=round(cost["slippage_bps"], 4), book_source=cost["book_source"], book_ts=iso(cost["book_ts"]),
                    depth_exhausted=cost["depth_exhausted"])
    rd = lambda v: None if v is None else round(v, 4)
    return dict(dex_quote_cost_bps=None if cost.get("dex_quote_cost_bps") is None else round(cost["dex_quote_cost_bps"], 2),
                dex_quote_route=cost.get("route") or cost.get("error"), price_impact_bps=rd(cost.get("price_impact_bps")),
                network_cost_bps=rd(cost.get("network_cost_bps")), mev_allowance_bps=rd(cost.get("mev_allowance_bps")),
                allin_leg_bps=rd(cost.get("allin_leg_bps")))

def hook_paper_losses(rows, log):
    """Append closed paper losses to memory/losses.csv. Never deletes rows."""
    import sys as _sys
    _sys.path.insert(0, config.BRAIN_ROOT)
    from memory.append_loss import append_loss
    n = 0
    for r in rows or []:
        if (r.get("status") or "") != "closed":
            continue
        try:
            if append_loss({**r, "source": "paper"}):
                n += 1
        except Exception:
            log("error", f"append_loss failed for {r.get('trade_id')}", detail=traceback.format_exc()[-800:])
    if n:
        log("info", f"loss-memory hook appended {n} new closed paper loss(es)")

def trade_row(pos, m, status, close=None, now=None, bookname="strategy", book=None, marks=None, equity_source="live"):
    cex = m.segment == "cex"
    r = dict(timestamp=iso(now), trade_id=pos["trade_id"], book=bookname, method=m.name, version=m.version,
             category=m.category, segment=m.segment, coin=pos["sym"], coin_key=pos["coin_key"], venue=venue_of(m),
             cost_model=config.COST_MODEL_CEX if cex else config.COST_MODEL_DEX, data_source=pos["source"],
             side=pos["side"], entry=pos["entry"], stop=pos["stop"], target=pos["target"], size=pos["size"],
             notional=pos["notional"], status=status, entry_time=iso(pos["entry_ts"]), note=pos.get("note", ""),
             fee_leg_bps=PF.KRAKEN_TAKER * 1e4 if cex else None,
             cost_rule=("KRAKEN-PRIMARY-2326 (amends COST-RULE-2220 CEX line)" if cex else "COST-RULE-2220 DEX line"))
    if close:
        r.update(cost_cols(m, close["cost"]))
        ce = pos.get("cost_entry") or {}
        if cex and not ce.get("error"):
            r.update(entry_spread_bps=round(ce.get("spread_bps", 0), 4), entry_slippage_bps=round(ce.get("slippage_bps", 0), 4))
        r.update(exit=close["exit"], gross_pnl=round(close["gross_pnl"], 6), exit_reason=close["reason"], exit_time=iso(close["exit_ts"]),
                 measured_rt_bps=None if close["meas_rt"] is None else round(close["meas_rt"] * 1e4, 3))
        pb = close["pnl_by"]; rt = close["rt_cost_by"]
        rd = lambda v: None if v is None else round(v, 6)
        r.update(pnl=rd(pb.get("passfail")), pnl_2x=rd(pb.get("passfail_2x")),
                 cost_passfail_rt_bps=None if rt.get("passfail") is None else round(rt["passfail"] * 1e4, 3))
        for p_, v in pb.items():
            if p_ not in ("passfail", "passfail_2x"): r[f"pnl_{p_}"] = rd(v)
        if not cex:
            r["note"] = (r["note"] + " | DEX pass/fail = per leg max(measured all-in, 2%); MEV allowance is a heuristic lower bound; gross_pnl is mid-to-mid").strip(" |")
    else:
        r.update(cost_cols(m, pos.get("cost_entry")))
    if book is not None:
        eq = B.equity(book, marks or {}, None)
        if eq is None:
            r["equity_after"] = "not measured"
            r["equity_after_source"] = "not measured"
        else:
            r["equity_after"] = round(eq, 6)
            r["equity_after_source"] = equity_source
    else:
        r["equity_after"] = "not measured"
        r["equity_after_source"] = "not measured"
    return r

def measure(ctx, m, coin, side_trade, notional, mid):
    """side_trade: 'buy' or 'sell' (the actual leg). CEX: walk the live book; DEX: Jupiter quote (gross fill)."""
    try:
        if m.segment == "cex":
            c = C.measure_cex(ctx.client, coin["sym"], side_trade, notional, ctx.books)
            # the live book mid is the freshest observation: use it for marks of this coin from here on
            coin["price_now"] = c["mid"]; ctx.marks[coin["key"]] = c["mid"]
            if coin["key"] in ctx.coins: ctx.coins[coin["key"]]["price_now"] = c["mid"]
            return c
        return C.measure_dex(ctx.client, coin, side_trade, notional, mid, ctx.state)
    except Exception as e:
        ctx.log("warn", f"cost measurement failed {coin['sym']} {side_trade}", detail=str(e))
        return {"error": f"cost not measured: {e}"}

def leg(side, opening):
    return ("buy" if side == "long" else "sell") if opening else ("sell" if side == "long" else "buy")

def process_exits(ctx, m, mst, bk, marks, rows, bookname):
    for pos in list(bk["open"]):
        coin = ctx.coins.get(pos["coin_key"])
        if not coin or not coin.get("price_now"):
            ctx.log("warn", f"{m.name} {bookname}: no data for open {pos['sym']} this run; left open"); continue
        prev_checked = pos["checked_through"]
        res = B.scan_bars_for_exit(pos, coin.get("bars") or [])
        mid_now = None
        if res:
            ref, ts, reason = res
        else:
            reason = B.now_check(pos, coin["price_now"], ctx.now)
            if not reason and bookname == "strategy":
                try: reason = m.extra_exit(ctx, mst["st"], pos)
                except Exception as e: ctx.log("error", f"{m.name} extra_exit failed", detail=str(e))
            ref, ts = coin["price_now"], ctx.now
            mid_now = True
        if reason:
            cost = measure(ctx, m, coin, leg(pos["side"], False), pos["size"] * ref, ref)
            if m.segment == "cex":
                if cost.get("error"):
                    pos["checked_through"] = prev_checked      # re-scan the same bars next run so a stop/target hit is not lost
                    ctx.log("warn", f"{m.name}: exit of {pos['sym']} deferred, book not measurable"); continue
                if mid_now: ref = cost["mid"]
            elif m.segment == "dex":
                if B.leg_meas("dex", cost) is None:
                    pos["checked_through"] = prev_checked
                    ctx.log("warn", f"{m.name}: exit of {pos['sym']} deferred, DEX all-in cost not measurable this run ({cost.get('error') or 'component missing'})"); continue
                if mid_now and cost.get("mid"):
                    ref = cost["mid"]
            # Label exits taken from bars that should have been scanned during the 00:16–07:48 MST management outage.
            outage_end = dt.datetime(2026, 12, 4, 14, 48, 0, tzinfo=dt.timezone.utc).timestamp()  # 07:48 MST
            if (not mid_now) and prev_checked < outage_end:
                tag = "late-processed exit, management outage 00:16–07:48"
                pos["note"] = (str(pos.get("note") or "").rstrip() + (" | " if pos.get("note") else "") + tag)
            cl = B.close_position(bk, pos, ref, ts, reason, cost)
            rows.append(trade_row(pos, m, "closed", cl, ctx.now, bookname, book=bk, marks=marks))
        else:
            pos["last_mark"] = coin["price_now"]

def baseline_update(ctx, m, mst, marks, rotation_id):
    """Equal-weight buy-and-hold; holdings bought at the reference mid; each profile pays half its round-trip cost
    (entry leg, measured on the live book for CEX) at formation. Returns {profile: value or None}."""
    bl = mst.setdefault("baseline", {"holdings": {}, "cash": None, "rotation_id": None, "formed": None})
    uni = [c for c in m.universe(ctx) if c.get("price_now")]
    profs = list(PF.table(m.segment))
    reform = bl["formed"] is None or (m.segment == "dex" and bl["rotation_id"] != rotation_id)
    if reform and uni:
        if bl["cash"] is None: bl["cash"] = {p: config.BANKROLL for p in profs}
        hv_old = sum(u * marks.get(k, 0) for k, (u, t) in bl["holdings"].items())
        val = {p: (None if bl["cash"][p] is None else bl["cash"][p] + hv_old) for p in profs}
        if m.segment == "dex" and bl["holdings"]:      # rotation: old holdings are sold; exit leg charged at the 2%/side floor (4% at 2x), 0 for the no-floor/gross rows
            xl = {"gross": 0.0, "passfail": 0.02, "passfail_2x": 0.04, "measured_allin_no_floor": 0.0}
            for p in profs:
                if val[p] is not None: val[p] -= hv_old * xl.get(p, 0.0)
        n = len(uni); hold = {}; spent = {p: 0.0 for p in profs}
        meas = {}
        for c in uni:
            if m.segment == "cex":
                cost = measure(ctx, m, c, "buy", (config.BANKROLL / n), c["price_now"])
                if cost.get("error"): continue
                meas[c["key"]] = cost["cost_frac"]
            else:
                cost = measure(ctx, m, c, "buy", (config.BANKROLL / n), c["price_now"])
                meas[c["key"]] = B.leg_meas("dex", cost)
            hold[c["key"]] = c
        units = {}
        new_cash = {}
        for p in profs:
            if val[p] is None: new_cash[p] = None; continue
            alloc = val[p] / max(1, len(hold)); cash = val[p]
            for k, c in hold.items():
                mm = meas.get(k)
                if m.segment == "dex":
                    lc = PF.table("dex")[p][1](c["sym"], mm)
                    if lc is None: cash = None; break
                    cash -= alloc * lc
                else:
                    rt = PF.rt_cost(m.segment, p, c["sym"], None if mm is None else 2 * mm)
                    if rt is None: cash = None; break
                    cash -= alloc * rt / 2
            new_cash[p] = cash
        # common units at the reference mid; each profile's cash carries its own entry cost
        alloc0 = config.BANKROLL / max(1, len(hold)) if bl["formed"] is None else (
            val[PF.primary(m.segment)] / max(1, len(hold)))
        bl["holdings"] = {k: [alloc0 / c["price_now"], c["tier"]] for k, c in hold.items()}
        base = alloc0 * len(hold)
        bl["cash"] = {p: (None if new_cash[p] is None else new_cash[p] - base) for p in profs}
        bl["formed"] = ctx.now_iso; bl["rotation_id"] = rotation_id; bl["n_coins"] = len(hold)
    if bl["cash"] is None: return {p: None for p in profs}
    hv = sum(u * marks.get(k, 0) for k, (u, t) in bl["holdings"].items())
    return {p: (None if bl["cash"][p] is None else bl["cash"][p] + hv) for p in profs}

def do_open(ctx, m, bk, it, marks, rows, bookname, prefix):
    coin = it["coin"]
    ok, why = B.can_enter(bk, coin["key"], marks)
    if not ok: return None, why
    ref = it["ref_price"]
    size, stop, target, eq, why = B.plan_size(bk, ref, it["side"], it.get("stop"), it.get("target"),
                                              it.get("stop_frac"), it.get("target_frac"), marks)
    if size is None: return None, why
    cost = measure(ctx, m, coin, leg(it["side"], True), size * ref, ref)
    if m.segment == "cex":
        if cost.get("error"): return None, "book not measurable"
        # market entry: the reference is the live book mid; costs (spread + walk) are charged per profile
        ref = cost["mid"]
        size, stop, target, eq, why = B.plan_size(bk, ref, it["side"], it.get("stop"), it.get("target"),
                                                  it.get("stop_frac"), it.get("target_frac"), marks)
        if size is None: return None, why
    elif m.segment == "dex" and cost.get("mid"):
        ref = cost["mid"]
        coin["price_now"] = ref; marks[coin["key"]] = ref
    if m.segment == "dex" and B.leg_meas("dex", cost) is None:
        return None, "DEX all-in cost not measurable (" + str(cost.get("error") or "network/MEV component missing") + ")"
    pos, why = B.open_position(bk, method=m, coin=coin, side=it["side"], ref_price=ref, ts=it["ts"], size=size, stop=stop,
                               target=target, eq=eq, cost=cost, max_hold_s=it["max_hold_s"],
                               checked_through=it["checked_through"], note=it.get("note", ""), prefix=prefix)
    if pos: rows.append(trade_row(pos, m, "open", None, ctx.now, bookname, book=bk, marks=marks))
    return pos, why

def control_entry(ctx, m, mst, spos, marks, rows):
    uni = [c for c in m.universe(ctx) if c.get("price_now")]
    if not uni: return
    rng = B.det_rng(spos["trade_id"])
    coin = rng.choice(sorted(uni, key=lambda c: c["key"]))
    sf = abs(spos["entry"] - spos["stop"]) / spos["entry"]; tf = abs(spos["target"] - spos["entry"]) / spos["entry"]
    it = dict(coin=coin, side=spos["side"], ref_price=coin["price_now"], ts=ctx.now, stop_frac=sf, target_frac=tf,
              max_hold_s=spos["max_hold_until"] - spos["entry_ts"], checked_through=ctx.current_bar_ts,
              note=f"control_for={spos['trade_id']}")
    cpos, why = do_open(ctx, m, mst["control"], it, marks, rows, "random_control", "R")
    if not cpos:
        mst["control"]["skipped"].append([ctx.now_iso, spos["trade_id"], why]); del mst["control"]["skipped"][:-200]

def _ret(v):
    return None if v is None else (v / config.BANKROLL - 1) * 100

def results_json(m, mst, ctx, marks, bl_value, data_notes, n_trials, trial_srs, pbo_val):
    s, c = mst["strategy"], mst["control"]
    cex = m.segment == "cex"
    st = B.stats(s)
    curve = mst["curves"]
    fn = f"{m.name}.json" if m.version == "v1" else f"{m.name}.{m.version}.json"
    d, dsr_note = EV.dsr(s["trade_rets"], n_trials, trial_srs)
    profs = list(PF.table(m.segment))
    eq = {p: B.equity(s, marks, p) for p in profs}; ceq = {p: B.equity(c, marks, p) for p in profs}
    bl = bl_value or {p: None for p in profs}
    def block(p):
        o = dict(label=PF.labels(m.segment)[p], total_return_pct=_ret(eq[p]), baseline_return_pct=_ret(bl.get(p)),
                 random_control_return_pct=_ret(ceq[p]),
                 closed_trade_pnl_usd=None)
        for xb in m.extra_books: o[f"{xb}_control_return_pct"] = _ret(B.equity(mst[xb], marks, p))
        return o
    pf = block("passfail"); pf2 = block("passfail_2x")
    sens = {p: block(p) for p in profs if p not in ("passfail", "passfail_2x")}
    out = dict(method=m.name, version=m.version, category=m.category, status="paper", segment=m.segment, stub=m.stub,
               description=m.description, venue=venue_of(m), cost_model=config.COST_MODEL_CEX if cex else config.COST_MODEL_DEX,
               cost_rule=dict(file=PF.COST_RULE_FILE, sha256=PF.COST_RULE_SHA,
                              **({"cex_line_amended_by": dict(file=PF.KRAKEN_AMEND_FILE, sha256=PF.KRAKEN_AMEND_SHA, effective=mst.get("migrations", {}).get("kraken_primary_2326"))} if cex else
                                 {"dex_line_amended_by": dict(file=PF.DEX_AMEND_FILE, sha256=PF.DEX_AMEND_SHA,
                                   sources_amendment=dict(file=PF.DEX_SOURCES_AMEND_FILE, sha256=PF.DEX_SOURCES_AMEND_SHA))})),
               curve_rule_changes=mst.get("curve_rule_changes", []),
               test_window=dict(start=curve["strategy"][0][0] if curve["strategy"] else None, end=ctx.now_iso),
               trade_count=st["trade_count"], open_trades=len(s["open"]),
               win_rate=st["win_rate"],
               total_return_pct=pf["total_return_pct"], total_return_pct_2x=pf2["total_return_pct"],
               gross_return_pct=_ret(eq["gross"]) if not cex else None,
               max_drawdown_pct=B.max_dd(curve["strategy"]),
               sharpe=st["sharpe"], t_stat=st["t_stat"],
               baseline_return_pct=pf["baseline_return_pct"], random_control_return_pct=pf["random_control_return_pct"],
               random_control_trade_count=c["closed"], random_control_open=len(c["open"]),
               holdout_pass=None, dsr=d, dsr_note=dsr_note, pbo=pbo_val if cex else None,
               pbo_note="fleet-level CSCV (S=8) across CEX methods' per-run pass/fail returns; null until >=2 methods have 30+ closed trades and >=64 aligned runs",
               n_trials=n_trials,
               cost_passfail=dict(rule=PF.labels(m.segment)["passfail"], **{k: v for k, v in pf.items() if k != "label"},
                                  at_2x=dict(rule=PF.labels(m.segment)["passfail_2x"], **{k: v for k, v in pf2.items() if k != "label"})),
               cost_sensitivity=sens,
               equity_curve=curve,
               equity_curve_label=("strategy/baseline/random = PASS/FAIL cost; *_2x = 2x pass/fail; sens_<profile> = sensitivity rows" if cex
                                   else "strategy/baseline/random = PASS/FAIL cost (per leg max(measured all-in, 2%)); *_2x = 2x; sens_gross = mid to mid; sens_measured_allin_no_floor"),
               definitions=dict(total_return_pct="marked equity under the PASS/FAIL cost vs $1,000 (null when not measurable, e.g. DEX)",
                                max_drawdown_pct="largest peak-to-trough fall of the strategy curve, negative %, null until 2 points",
                                sharpe="per-trade Sharpe (mean/stdev of closed-trade pass/fail P&L / equity at entry), NOT annualized; null until 10 closed trades",
                                t_stat="mean/(stdev/sqrt(n)) of the same per-trade returns; null until 10 closed trades",
                                dsr="Deflated Sharpe Ratio on per-trade pass/fail returns, null until 30 closed trades; n_trials = registered non-stub method versions in the fleet"),
               not_measured=m.not_measured + ([] if cex else list((ctx.dex_model or {}).get("unmeasured", ["DEX cost components (model not produced this run)"]))),
               cost_caveats=([] if cex else ["MEV/sandwich allowance is a heuristic lower bound from same-block patterns on the public trade tape (recall unknown)",
                                             "swap/LP fee is inside the Jupiter quote cost (no per-hop feeAmount in this API version)",
                                             "priority fee / base fee come from sampled real swaps; Jito tip from the public tip_floor p75, not from a landed bundle of ours"]),
               dex_cost_model=(None if cex else dict(file="dex_cost_model.json", amendment=PF.DEX_AMEND_FILE, amendment_sha256=PF.DEX_AMEND_SHA,
                               measured_at=(ctx.dex_model or {}).get("measured_at"), components=(ctx.dex_model or {}).get("components"),
                               usable=(ctx.dex_model or {}).get("usable"))),
               preregistration=os.path.relpath(prereg.path_of(m), HERE), rules_sha256=mst.get("rules_sha256"),
               prereg_file_sha256=mst.get("prereg_file_sha256"), amendments=mst.get("amendments", []),
               last_run=ctx.now_iso, data_notes=data_notes,
               approval="none - paper results are never self-approved; Overseers and the Owner decide", paper_only=True)
    if m.name == "round_number_osler":
        out["by_signal_kind"] = mst["st"].get("kind_stats", {})
    reasons = []
    if m.stub: reasons.append("stub: method not implementable with current public data (see not_measured)")
    if not cex:
        reasons.append("no allowed DEX OHLC/trade source (GeckoTerminal dropped because robots.txt is binding; DexScreener is not allowlisted): new entries blocked")
        reasons += [f"DEX cost component unmeasured: {u}" for u in (ctx.dex_model or {}).get("unmeasured", [])] or []
        if "MEV/sandwich (GeckoTerminal dropped; archived-tape scan not used; component BLOCKED)" not in " ".join(reasons):
            reasons.append("MEV/sandwich unmeasured (GeckoTerminal dropped; component BLOCKED); 2% per-side floor binds")
        if m.stub: pass
    if pf["total_return_pct"] is None: reasons.append("pass/fail net return is null (cost not measurable for every fill)")
    days = (ctx.now - B._t(curve["strategy"][0][0])) / 86400 if curve["strategy"] else 0.0
    out["verdict"], out["blocked_reasons"] = EV.verdict(out, days, reasons)
    out["days_of_paper"] = round(days, 3)
    try:
        uni_coins = list(config.MAJORS) + list(config.ALTS)
        if os.path.exists(config.UNIVERSE_FILE):
            _u = json.load(open(config.UNIVERSE_FILE))
            uni_coins += [c.get("sym") for c in (_u.get("coins") or []) if c.get("sym")]
        out["by_coin"] = equity_log.per_coin_for_method(m, equity_log.load_method_trades(config.TRADES_CSV, m.name), uni_coins)
    except Exception:
        out["by_coin"] = {"error": "not measured"}
    atomic_json(os.path.join(config.RESULTS_DIR, fn), out)

def _phase(log, t0, name, timed_out):
    elapsed = time.time() - t0
    cap = getattr(config, "RUN_DEADLINE_S", 900)
    if timed_out or elapsed >= cap:
        if not timed_out:
            log("error", f"run deadline {cap}s reached at phase '{name}' (elapsed {elapsed:.1f}s); skipping remaining work")
        return True
    log("info", f"phase {name} (elapsed {elapsed:.1f}s)")
    return False

def _alert_deadline(t0):
    cap = getattr(config, "RUN_DEADLINE_S", 900)
    line = (f"- {time.strftime('%Y-%m-%d %H:%M:%S %Z')} [Crypto Backtester] paper fleet hit {cap}s run cap "
            f"after {time.time()-t0:.1f}s; remaining work skipped, see backtests/paper-fleet/logs/fleet.log\n")
    try:
        with open("<brain-root>/ALERTS.md", "a") as f:
            f.write(line)
    except Exception:
        pass

def main():
    for d in (config.STATE_DIR, config.RESULTS_DIR, config.PREREG_DIR, config.LOG_DIR, config.DATA_DIR, config.EQUITY_DIR, config.SHADOW_DIR):
        os.makedirs(d, exist_ok=True)
    lockf = open(config.LOCK_FILE, "w")
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("another paper-fleet run holds the lock; exiting without doing anything"); return 0
    log = Logger(); t0 = time.time(); now = t0
    try:
        n1 = equity_log.ensure_equity_schema(config.TRADES_CSV, TRADE_COLS)
        n2 = equity_log.ensure_equity_schema(config.CONTROLS_CSV, TRADE_COLS)
        if n1 or n2:
            log("info", f"equity_after backfilled: trades={n1} closed rows, controls={n2} closed rows (source=backfilled)")
    except Exception:
        log("error", "equity schema/backfill failed", detail=traceback.format_exc()[-1500:])
    client = Client(log)
    client.deadline = t0 + getattr(config, "RUN_DEADLINE_S", 900)
    state = load_state()
    ctx = Ctx(now, client, log, state)
    timed_out = False
    log("info", f"=== paper-fleet run start {ctx.now_iso} (PAPER ONLY, deadline {getattr(config, 'RUN_DEADLINE_S', 900)}s) ===")
    data_notes = []
    # ---- memecoin rotation ----
    today = dt.datetime.fromtimestamp(now, dt.timezone.utc).strftime("%Y-%m-%d")
    uni = json.load(open(config.UNIVERSE_FILE)) if os.path.exists(config.UNIVERSE_FILE) else None
    if not uni:
        uni = {"rotation_id": None, "coins": []}
        data_notes.append("no memecoin universe on disk")
    else:
        data_notes.append("memecoin rotation FROZEN (GeckoTerminal dropped, DexScreener not allowlisted); kept universe " + str(uni.get("rotation_id")))
        log("info", f"memecoin rotation frozen; keeping {uni.get('rotation_id')}: " + ", ".join(c['sym'] for c in uni.get("coins") or []))
    for c in uni["coins"]: state["meme_registry"][c["key"]] = c
    # ---- coin set ----
    open_keys = set()
    for mst in state["methods"].values():
        for bn in ("strategy", "control"):
            for p in mst.get(bn, {}).get("open", []): open_keys.add(p["coin_key"])
    cur_meme = {c["key"] for c in uni["coins"]}
    ok_n, fail = 0, []
    timed_out = _phase(log, t0, "cex_bars_start", timed_out)
    for sym in config.MAJORS + config.ALTS:
        if timed_out:
            break
        if _phase(log, t0, f"cex_bars {sym}", timed_out):
            timed_out = True; break
        try:
            ctx.coins[data.coin_key_cex(sym)] = data.cex_bars(client, sym, now, log); ok_n += 1
        except Exception as e:
            fail.append(sym); log("error", f"CEX data failed {sym}", detail=str(e))
    timed_out = _phase(log, t0, "cex_bars_done", timed_out)
    if not timed_out:
        try:      # Kraken public Ticker mid = the CEX price reference (Kraken Pro primary); Coinbase last price stays on the coin as price_now_coinbase
            kmid = data.kraken_mids(client, [c["sym"] for c in ctx.coins.values() if c["tier"] != "meme"])
            for c in ctx.coins.values():
                if c["tier"] != "meme" and c["sym"] in kmid:
                    c["price_now_coinbase"] = c.get("price_now"); c["price_now"] = kmid[c["sym"]]
        except Exception as e:
            log("warn", "Kraken ticker mids failed; CEX price_now stays on Coinbase last price this run", detail=str(e))
    timed_out = _phase(log, t0, "kraken_mids_done", timed_out)
    memes = [c for c in uni["coins"]] + [state["meme_registry"][k] for k in open_keys if k.startswith("DEX:") and k not in cur_meme and k in state["meme_registry"]]
    # Only coins needed for open positions or baseline marks; no GeckoTerminal bars, no DexScreener.
    need = set(open_keys)
    for mst in state["methods"].values():
        for k in (mst.get("baseline") or {}).get("holdings") or {}:
            need.add(k)
    for c in memes:
        c = dict(c)
        c["carry_only"] = c["key"] not in cur_meme
        c["bars"] = []      # no allowed DEX OHLC source
        c["venue"] = "solana-dex:jupiter-exec"
        if c["key"] not in need and not any(k.startswith("DEX:") and k in need for k in [c["key"]]):
            # still mark frozen-universe coins used by baselines
            pass
        if timed_out or _phase(log, t0, f"jupiter_mark {c['sym']}", timed_out):
            timed_out = True
            break
        try:
            # keep the previous mark (often a DexScreener mid) as a labelled historical hint only
            prev = state.get("last_marks", {}).get(c["key"])
            if prev: c["price_prev_labelled"] = prev
            px, src = data.jupiter_mark(client, c, state, notional_usd=25.0)
            c["price_now"] = px
            c["source"] = src + (f" | previous_mark_labelled={prev}" if prev else "")
            ctx.coins[c["key"]] = c; ok_n += 1
        except Exception as e:
            fail.append(c["sym"]); log("error", f"DEX Jupiter mark failed {c['sym']}", detail=str(e))
            if prev:
                # do not silently reuse a DexScreener mid as the live mark
                log("warn", f"{c['sym']}: no Jupiter mark this run; last labelled mark kept in state but not used for fills")
    if fail: data_notes.append("data failures this run: " + ", ".join(fail))
    marks = dict(state.get("last_marks", {}))
    for k, c in ctx.coins.items():
        if c.get("price_now"): marks[k] = c["price_now"]
    state["last_marks"] = marks
    ctx.marks = marks
    # ---- static inputs ----
    try:
        with open(config.MACRO_CALENDAR) as f:
            for r in csv.DictReader(f):
                ctx.macro_events.append(dict(event=r["event"], ts=dt.datetime.fromisoformat(r["utc_time"].replace("Z", "+00:00")).timestamp()))
    except Exception as e:
        log("error", "macro calendar load failed", detail=str(e))
    try:
        with open(config.GRAVEYARD_FILE) as f:
            for r in csv.DictReader(f): ctx.graveyard[r["dev"]] = int(r["n_high"])
    except Exception as e:
        log("error", "graveyard load failed", detail=str(e))
    # ---- methods ----
    n_open, n_close = 0, 0
    ctx.books = {}
    ctx.dex_model = None
    timed_out = _phase(log, t0, "marks_done", timed_out)
    if (not timed_out) and any(m.segment == "dex" and not m.stub for m in METHODS):
        try:
            sol = (ctx.coins.get("CEX:SOL") or {}).get("price_now")
            pools = [c["pool"] for c in ctx.coins.values() if c["tier"] == "meme" and c.get("pool")]
            ctx.dex_model = dexcost.measure_components(client, pools, sol, now, log)
            C.DEX_COMPONENTS = ctx.dex_model["components"] if ctx.dex_model.get("usable") else None
            cc = ctx.dex_model["components"]
            log("info", "DEX cost model: network " + ("ok" if ctx.dex_model.get("usable") else "NOT usable") +
                f"; MEV BLOCKED; 2% floor binds | network ${cc.get('network_usd_per_tx')} per tx; unmeasured: " + "; ".join(ctx.dex_model.get("unmeasured") or []))
        except Exception:
            log("error", "DEX cost model failed", detail=traceback.format_exc()[-1500:]); C.DEX_COMPONENTS = None
    n_trials = sum(1 for m in METHODS if not m.stub)
    rescore_rows = []
    methods_started = False
    for m in METHODS:
        if timed_out or _phase(log, t0, f"method {m.name}", timed_out):
            timed_out = True
            break
        methods_started = True
        key = f"{m.name}@{m.version}"
        try:
            mst = state["methods"].setdefault(key, {"st": {}})
            ok, msg = prereg.ensure(m, mst, now)          # prereg written + hashed + logged BEFORE any method code runs
            if msg != "registered": log("info" if ok else "error", f"{key}: {msg}")
            if not ok:
                data_notes.append(msg); continue
            for bn in ["strategy", "control"] + m.extra_books:
                mst.setdefault(bn, B.new_book(m.segment))
            mst.setdefault("curves", {"strategy": [], "baseline": [], "random": []})
            rows, crow = [], []
            try:
                if m.segment == "dex" and MG.migrate_dex_method(ctx, m, mst, ctx.now_iso, ["strategy", "control"] + m.extra_books):
                    log("info", f"{key}: DEX cost amendment dex_measured_components_2340 applied to books/baseline/curves")
                if MG.migrate_method(ctx, m, mst, ctx.now_iso, ["strategy", "control"] + m.extra_books, rescore_rows):
                    log("info", f"{key}: cost amendment kraken_primary_2326 applied to books/baseline/curves (old-rule accounting kept as legacy_2220)")
            except Exception:
                log("error", f"{key}: kraken migration failed", detail=traceback.format_exc()[-1500:])
            for bn in ["strategy", "control"] + m.extra_books: B.roll_day(mst[bn], today, marks)
            process_exits(ctx, m, mst, mst["strategy"], marks, rows, "strategy")
            process_exits(ctx, m, mst, mst["control"], marks, crow, "random_control")
            for xb in m.extra_books: process_exits(ctx, m, mst, mst[xb], marks, crow, xb)
            denver_day = dt.datetime.fromtimestamp(ctx.now, ZoneInfo("America/Denver")).strftime("%Y-%m-%d")
            no_entry = denver_day in getattr(config, "NO_ENTRY_DATES_AMERICA_DENVER", ("2026-12-09",))
            items = []
            if not m.stub and m.segment == "dex":
                log("info", f"{key}: new entries skipped (BLOCKED: no allowed DEX OHLC/trade source after GeckoTerminal drop / DexScreener not allowlisted); open positions still marked/exited via Jupiter")
            elif not m.stub and no_entry:
                log("info", f"{key}: new entries skipped (no-entry day {denver_day} America/Denver until FOMC time is verified; exits still managed)")
            elif not m.stub:
                items = list(m.entries(ctx, mst["st"], mst["strategy"]))
                for it in items:
                    bn = it.get("book", "strategy")
                    if bn != "strategy":
                        p2, why = do_open(ctx, m, mst[bn], it, marks, crow, bn, "L")
                        if not p2: log("info", f"{key}: {bn} skipped {it['side']} {it['coin']['sym']} ({why})")
                        continue
                    pos, why = do_open(ctx, m, mst["strategy"], it, marks, rows, "strategy", "S")
                    if not pos:
                        log("info", f"{key}: skipped {it['side']} {it['coin']['sym']} ({why})"); continue
                    mst["ever_traded"] = True
                    if m.name == "round_number_osler":
                        kind = it["note"].split()[0]; ks = mst["st"].setdefault("kind_stats", {}); ks[kind] = ks.get(kind, 0) + 1
                    control_entry(ctx, m, mst, pos, marks, crow)
            try:
                memory_gate.run_shadow(ctx, m, mst, items, marks, trade_row, append_csv, TRADE_COLS)
            except Exception:
                log("error", f"{key}: shadow memory gate failed (live books unchanged)", detail=traceback.format_exc()[-1500:])
            blv = baseline_update(ctx, m, mst, marks, uni.get("rotation_id"))
            mst["baseline_values"] = blv
            prim = PF.primary(m.segment)
            pts = [("strategy", B.equity(mst["strategy"], marks)), ("baseline", blv.get(prim)), ("random", B.equity(mst["control"], marks))]
            pts += [(xb, B.equity(mst[xb], marks)) for xb in m.extra_books]
            for p_ in PF.table(m.segment):
                if p_ == prim: continue
                tag = "" if p_.startswith("passfail") else "sens_"
                pts += [(f"{tag}{p_}", B.equity(mst["strategy"], marks, p_)), (f"{tag}{p_}_baseline", blv.get(p_)),
                        (f"{tag}{p_}_random", B.equity(mst["control"], marks, p_))]
            for name, val in pts:
                B.append_point(mst["curves"].setdefault(name, []), ctx.now_iso, val, now)
            append_csv(config.TRADES_CSV, TRADE_COLS, rows, always_header=True)
            append_csv(config.CONTROLS_CSV, TRADE_COLS, crow, always_header=True)
            try:
                hook_paper_losses(list(rows) + list(crow), log)
            except Exception:
                log("error", f"{key}: loss-memory hook failed", detail=traceback.format_exc()[-800:])
            n_open += sum(1 for r in rows if r["status"] == "open"); n_close += sum(1 for r in rows if r["status"] == "closed")
            atomic_json(config.STATE_FILE, state)
        except Exception as e:
            log("error", f"method {key} failed this run (others continue)", detail=traceback.format_exc()[-1500:])
    if rescore_rows:
        try: log("info", f"re-score of {len(rescore_rows)} open positions (old vs new cost rule) written: {MG.write_rescore(rescore_rows, ctx.now_iso)}.[csv|json]")
        except Exception: log("error", "rescore write failed", detail=traceback.format_exc()[-800:])
    # ---- results (after all methods, so DSR/PBO can see every trial) ----
    trial_srs, series = [], {}
    for m in METHODS:
        mst = state["methods"].get(f"{m.name}@{m.version}")
        if not mst or "strategy" not in mst or m.segment != "cex" or m.stub: continue
        r = mst["strategy"]["trade_rets"]
        if len(r) >= 30:
            mu = sum(r) / len(r); sd = math.sqrt(sum((x - mu) ** 2 for x in r) / (len(r) - 1)); trial_srs.append(mu / sd if sd else None)
            cv = [v for _, v in mst["curves"]["strategy"]]
            series[m.name] = [b / a - 1 for a, b in zip(cv[:-1], cv[1:])]
    try: pbo_val = EV.pbo(series)
    except Exception as e: pbo_val = None; log("error", "pbo failed", detail=str(e))
    for m in METHODS:
        mst = state["methods"].get(f"{m.name}@{m.version}")
        if not mst or "strategy" not in mst: continue
        try:
            results_json(m, mst, ctx, marks, mst.get("baseline_values"), data_notes, n_trials, trial_srs, pbo_val)
        except Exception:
            log("error", f"results for {m.name} failed", detail=traceback.format_exc()[-1500:])
    try:
        uni_coins = list(config.MAJORS) + list(config.ALTS)
        if os.path.exists(config.UNIVERSE_FILE):
            _u = json.load(open(config.UNIVERSE_FILE))
            uni_coins += [c.get("sym") for c in (_u.get("coins") or []) if c.get("sym")]
        path, n = equity_log.write_per_coin_summary(METHODS, uni_coins)
        n_snap = equity_log.append_snapshots(ctx.now_iso, ctx.now_iso, state, METHODS, marks, "live")
        log("info", f"per-coin summary {path} ({n} rows); equity snapshots {n_snap}")
    except Exception:
        log("error", "equity snapshot or per-coin summary failed", detail=traceback.format_exc()[-1500:])
    if timed_out:
        _alert_deadline(t0)
        data_notes.append(f"run hit {config.RUN_DEADLINE_S}s deadline; remaining work skipped")
    atomic_json(config.STATE_FILE, state)
    try:
        reconcile_open_csvs(state, METHODS, now, log)
    except Exception:
        log("error", "reconcile_open_csvs failed", detail=traceback.format_exc()[-800:])
    t1 = time.time()
    append_csv(config.RUNS_CSV, ["run_start", "run_end", "duration_s", "coins_ok", "coins_failed", "strategy_rows_open",
                                  "strategy_rows_closed", "errors", "calls", "http_failures", "rotation_id"],
               [dict(run_start=ctx.now_iso, run_end=iso(t1), duration_s=round(t1 - t0, 1), coins_ok=ok_n,
                     coins_failed="|".join(fail), strategy_rows_open=n_open, strategy_rows_closed=n_close,
                     errors=log.n_err, calls=json.dumps(client.calls), http_failures=json.dumps(client.fails),
                     rotation_id=uni.get("rotation_id"))])
    log("info", f"=== run end: {round(t1 - t0, 1)} s, coins ok {ok_n}, failed {len(fail)}, opened {n_open}, closed {n_close}, errors {log.n_err} ===")
    return 0

if __name__ == "__main__":
    sys.exit(main())
