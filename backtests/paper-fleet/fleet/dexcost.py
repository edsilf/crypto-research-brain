# 2026-12-04 23:58 MST pointer, reworded 2026-12-05 00:16 MST: Jupiter Terms of Use (file dated 21 January 2025) state that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States." Quote-API use and costs are research measurements by a US-located reader, with that Terms fact attached. See references/2026-12-05-jupiter-wording-correction.md, references/2026-12-04-jupiter-research-only-flag.md and references/2026-12-04-jupiter-terms-check.md.
"""DEX cost components (amendment backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md).
Read-only public endpoints only: Solana public RPC getTransaction / getRecentPrioritizationFees (+ getAccountInfo elsewhere), Jito
public tip_floor GET, Kraken public Ticker (SOLUSD), Jupiter public quote (in costs.py). No wallet, no signing, no /swap, no /execute,
no submission of anything. Everything measured is timestamped into dex_cost_model.json and appended to data/dex_cost_measurements.csv."""
import os, csv, json, glob, time, math, statistics, datetime as dt
from . import config
from .http import DataError

JITO_TIP_FLOOR = "https://bundles.jito.wtf/api/v1/bundles/tip_floor"
# Jito tip accounts (public constants from Jito docs); a SystemProgram transfer to one of them inside a swap tx = a tip.
JITO_TIP_ACCOUNTS = {"96gYZGLnJYVFmbjzopPSU6QiEV5fGqZNyN9nmNhvrZU5", "HFqU5x63VTqvQss8hp11i4wVV8bD44PvwucfZ2bU7gRe",
                     "Cw8CFyM9FkoMi7K7Crf6HNQqf4uEMzpKw6QNghXLvLkY", "ADaUMid9yfUytqMBgopwjb2DTLSokTSzL1zt6iGPaS49",
                     "DfXygSm4jCyNCybVYYK6DwvWqjKee8pbDmJGcLWNDXjh", "ADuUkR4vqLUMWXxW9gh6D6L8pMSawimctcNZ5pGwDcEt",
                     "DttWaMuVvTiduZRnguLF7jNxTgiMBZ1hyAumKUiL2KRL", "3AVi9Tg9Uo68tJfuvoKvqKNWKkC5wPdSSdeBnizKZ6jT"}
BASE_FEE_PER_SIG = 5000
TX_SAMPLE_PER_RUN = 30
MIN_MEV_TRADES, MIN_MEV_POOLS = 1000, 3
MODEL_FILE = os.path.join(config.ROOT, "dex_cost_model.json")
TX_CSV = os.path.join(config.DATA_DIR, "dex_tx_costs.csv")
MEAS_CSV = os.path.join(config.DATA_DIR, "dex_cost_measurements.csv")

def _iso(ts): return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def pctl(vals, q):
    v = sorted(vals)
    if not v: return None
    k = (len(v) - 1) * q; f, c = math.floor(k), math.ceil(k)
    return v[f] if f == c else v[f] + (v[c] - v[f]) * (k - f)

def _archive_rows():
    rows = []
    for f in sorted(glob.glob(os.path.join(config.DATA_DIR, "dex_trades", "*.csv"))):
        with open(f, newline="") as fh: rows += list(csv.DictReader(fh))
    return rows

def jito_tip_floor(client):
    r = client.get(JITO_TIP_FLOOR)
    x = r[0] if isinstance(r, list) else r
    return dict(time=x["time"], p25_sol=x["landed_tips_25th_percentile"], p50_sol=x["landed_tips_50th_percentile"],
                p75_sol=x["landed_tips_75th_percentile"], p95_sol=x["landed_tips_95th_percentile"],
                p99_sol=x["landed_tips_99th_percentile"], ema_p50_sol=x.get("ema_landed_tips_50th_percentile"))

def sample_txs(client, rows, now, log):
    """Sample recent real swap transactions from the archived trade tape (distinct tx, spread across pools) and read their fee/CU/tip."""
    seen = set()
    if os.path.exists(TX_CSV):
        with open(TX_CSV, newline="") as fh: seen = {r["tx"] for r in csv.DictReader(fh)}
    by_pool = {}
    for r in reversed(rows):                       # newest first
        if r["tx"] in seen or not r.get("tx"): continue
        by_pool.setdefault(r["pool"], []).append(r)
    picks = []
    while len(picks) < TX_SAMPLE_PER_RUN and any(by_pool.values()):
        for pool in list(by_pool):
            if by_pool[pool] and len(picks) < TX_SAMPLE_PER_RUN: picks.append(by_pool[pool].pop(0))
    out = []
    for r in picks:
        try:
            res = client.solana_rpc("getTransaction", [r["tx"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 1}])
            if not res: continue
            meta = res["meta"]; msg = res["transaction"]["message"]
            sigs = len(res["transaction"]["signatures"])
            tip = 0
            for ins in msg["instructions"]:
                p = ins.get("parsed")
                if isinstance(p, dict) and p.get("type") == "transfer" and ins.get("program") == "system":
                    if p["info"].get("destination") in JITO_TIP_ACCOUNTS: tip += int(p["info"]["lamports"])
            out.append(dict(ts=_iso(now), tx=r["tx"], sym=r["sym"], pool=r["pool"], block=r.get("block"), err=bool(meta.get("err")),
                            signatures=sigs, fee_lamports=meta["fee"], cu_consumed=meta.get("computeUnitsConsumed"),
                            priority_lamports=meta["fee"] - BASE_FEE_PER_SIG * sigs, tip_lamports=tip,
                            trade_usd=r.get("usd"), block_time=res.get("blockTime")))
        except Exception as e:
            log("warn", f"getTransaction failed for a sampled swap tx ({r['sym']})", detail=str(e)[:200])
    if out:
        new = not os.path.exists(TX_CSV)
        with open(TX_CSV, "a", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(out[0].keys()))
            if new: w.writeheader()
            w.writerows(out)
    return len(out)

def tx_stats():
    if not os.path.exists(TX_CSV): return None
    with open(TX_CSV, newline="") as fh: rs = [r for r in csv.DictReader(fh) if r["err"] == "False"]
    if not rs: return None
    f = lambda k: [float(r[k]) for r in rs]
    tips = f("tip_lamports")
    return dict(n=len(rs), base_fee_lamports_min=min(f("fee_lamports")), signatures_median=statistics.median(f("signatures")),
                priority_lamports_p50=pctl(f("priority_lamports"), .5), priority_lamports_p75=pctl(f("priority_lamports"), .75),
                priority_lamports_p90=pctl(f("priority_lamports"), .9), priority_lamports_max=max(f("priority_lamports")),
                cu_consumed_p50=pctl([float(r["cu_consumed"]) for r in rs if r["cu_consumed"]], .5),
                cu_consumed_p90=pctl([float(r["cu_consumed"]) for r in rs if r["cu_consumed"]], .9),
                share_with_jito_tip=sum(1 for t in tips if t > 0) / len(tips), tip_lamports_p75_all=pctl(tips, .75),
                tip_lamports_p75_among_tippers=pctl([t for t in tips if t > 0], .75),
                first=min(r["ts"] for r in rs), last=max(r["ts"] for r in rs))

def mev_scan(rows):
    """Heuristic same-block sandwich detector on the public trade tape (LOWER BOUND; recall unknown).
    Candidate: in one pool and block, wallet A buys and sells near-equal token amounts (min/max >= 0.9) in different txs, and a
    different wallet buys in that block at a price above A's buy price and not above A's sell price. Gain = sold tokens x (A sell price - A buy price)."""
    pools = {}
    total_usd = 0.0; n = 0
    for r in rows:
        try: usd = float(r["usd"]); tok = float(r["token_amount"]); px = float(r["price_usd"])
        except (ValueError, KeyError): continue
        if not r.get("block"): continue
        pools.setdefault(r["pool"], {}).setdefault(r["block"], []).append(dict(w=r["wallet"], side=r["side"], usd=usd, tok=tok, px=px, tx=r["tx"]))
        total_usd += usd; n += 1
    cands = []; victim_usd = 0.0
    for pool, blocks in pools.items():
        for blk, tr in blocks.items():
            if len(tr) < 3: continue
            for w in {t["w"] for t in tr}:
                buys = [t for t in tr if t["w"] == w and t["side"] == "buy"]; sells = [t for t in tr if t["w"] == w and t["side"] == "sell"]
                if not buys or not sells: continue
                b = min(buys, key=lambda t: t["px"]); s = max(sells, key=lambda t: t["px"])
                if b["tx"] == s["tx"] or min(b["tok"], s["tok"]) / max(b["tok"], s["tok"]) < 0.9: continue
                vics = [t for t in tr if t["w"] != w and t["side"] == "buy" and b["px"] < t["px"] <= s["px"] * 1.0000001]
                if not vics or s["px"] <= b["px"]: continue
                gain = min(b["tok"], s["tok"]) * (s["px"] - b["px"])
                cands.append(dict(pool=pool, block=blk, attacker=w, gain_usd=gain, victim_usd=sum(v["usd"] for v in vics), n_victims=len(vics)))
                victim_usd += sum(v["usd"] for v in vics)
    gain = sum(c["gain_usd"] for c in cands)
    return dict(trades_scanned=n, pools_scanned=len(pools), total_volume_usd=total_usd, candidates=len(cands), gain_usd=gain,
                victim_volume_usd=victim_usd,
                mev_allowance_bps_of_all_volume=(gain / total_usd * 1e4) if total_usd else None,
                loss_bps_given_victim=(gain / victim_usd * 1e4) if victim_usd else None,
                victim_volume_share=(victim_usd / total_usd) if total_usd else None, examples=cands[:5],
                measurable=(n >= MIN_MEV_TRADES and len(pools) >= MIN_MEV_POOLS))

def measure_components(client, pools, sol_usd, now, log):
    """Returns the model dict (also written to dex_cost_model.json); network_usd_per_tx / mev_allowance_frac are None when not measurable."""
    m = dict(measured_at=_iso(now), measured_at_denver=dt.datetime.fromtimestamp(now, dt.timezone.utc).astimezone(__import__("zoneinfo").ZoneInfo("America/Denver")).strftime("%Y-%m-%d %H:%M %Z"),
             rule="DEX pass/fail = max(all_in_leg, 2% per side) per leg; all_in_leg = quote_cost + network_cost_usd/notional + mev_allowance; 2x hurdle on top",
             amendment="backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md", sol_usd=sol_usd, sol_usd_source="Kraken public Ticker SOLUSD mid",
             components={}, unmeasured=[], notes=[])
    # 1) real swap transactions: base fee, priority fee, CU, tips
    # Do not pick new transactions from the GeckoTerminal archive (GeckoTerminal dropped; the archive is labelled history).
    # The unused full-archive read was removed so a stalled disk/parse cannot hang the hourly run.
    log("info", "DEX measure_components start (historical tx sample + RPC prio fees + Jito tip floor; no tape sampling)")
    m["tx_sampled_this_run"] = 0
    m["tx_sample_note"] = "using previously sampled dex_tx_costs.csv only (selection was GeckoTerminal-derived; fee figures are public RPC); no new tape sampling"
    st = tx_stats(); m["tx_sample"] = st
    # 2) public prioritisation-fee feed for the tracked pool accounts
    try:
        res = client.solana_rpc("getRecentPrioritizationFees", [pools[:100]]) if pools else []
        vals = [x["prioritizationFee"] for x in res]
        m["rpc_recent_prioritization_fees_micro_lamports_per_cu"] = dict(n_slots=len(vals), p50=pctl(vals, .5), p75=pctl(vals, .75), p90=pctl(vals, .9), max=max(vals) if vals else None, accounts=len(pools[:100]))
    except Exception as e:
        m["rpc_recent_prioritization_fees_micro_lamports_per_cu"] = None; log("warn", "getRecentPrioritizationFees failed", detail=str(e)[:200])
    # 3) Jito tip floor
    try:
        m["jito_tip_floor"] = jito_tip_floor(client)
    except Exception as e:
        m["jito_tip_floor"] = None; log("warn", "Jito tip_floor failed", detail=str(e)[:200])
    # 4) MEV heuristic
    # MEV scan of the archived GeckoTerminal tape is not used going forward (component BLOCKED).
    m["mev_scan"] = dict(used=False, reason="GeckoTerminal dropped; archived-tape heuristic not applied; MEV unmeasured / BLOCKED")
    # ---- assemble ----
    net_usd = None
    if st and sol_usd and m["jito_tip_floor"]:
        base = st["base_fee_lamports_min"] / 1e9 * sol_usd if st["signatures_median"] <= 1 else BASE_FEE_PER_SIG * st["signatures_median"] / 1e9 * sol_usd
        prio = st["priority_lamports_p75"] / 1e9 * sol_usd
        tip = m["jito_tip_floor"]["p75_sol"] * sol_usd
        net_usd = base + prio + tip
        m["components"].update(base_fee_usd=base, priority_fee_usd_p75=prio, jito_tip_usd_p75=tip, network_usd_per_tx=net_usd)
        m["components"]["note"] = "per transaction; each paper leg is one transaction"
    else:
        for k, ok in (("tx sample (base/priority fee, CU, tips)", st), ("SOL/USD", sol_usd), ("Jito tip floor", m["jito_tip_floor"])):
            if not ok: m["unmeasured"].append(k)
    m["unmeasured"].append("MEV/sandwich (GeckoTerminal dropped; archived-tape scan not used; component BLOCKED)")
    m["components"]["mev_allowance_frac"] = None
    m["components"]["swap_lp_fee_and_price_impact"] = "fills are at the Jupiter executable quote (api.jup.ag/swap/v1/quote, Metis); swap/LP fee and impact are in the fill; quote_cost vs fill is 0"
    m["components"]["not_included"] = ["ATA/token-account rent (refundable)", "failed-tx fees", "wallet funding/withdrawal"]
    # Network cost is usable without MEV. Complete all-in is not (MEV BLOCKED). The 2% floor binds.
    m["usable"] = net_usd is not None
    m["usable_complete_allin"] = False
    with open(MODEL_FILE + ".tmp", "w") as f: json.dump(m, f, indent=1, default=str)
    os.replace(MODEL_FILE + ".tmp", MODEL_FILE)
    c = m["components"]; ts_ = m["tx_sample"] or {}
    row = dict(ts=m["measured_at"], sol_usd=sol_usd, tx_n=ts_.get("n"), base_fee_usd=c.get("base_fee_usd"), priority_fee_usd_p75=c.get("priority_fee_usd_p75"),
               jito_tip_usd_p75=c.get("jito_tip_usd_p75"), network_usd_per_tx=net_usd, share_with_jito_tip=ts_.get("share_with_jito_tip"),
               cu_p50=ts_.get("cu_consumed_p50"), mev_trades="", mev_candidates="",
               mev_bps_all_volume="", jito_p75_sol=(m["jito_tip_floor"] or {}).get("p75_sol"),
               rpc_prio_p75=(m["rpc_recent_prioritization_fees_micro_lamports_per_cu"] or {}).get("p75"), usable=m["usable"])
    new = not os.path.exists(MEAS_CSV)
    with open(MEAS_CSV, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(row.keys()))
        if new: w.writeheader()
        w.writerow(row)
    return m
