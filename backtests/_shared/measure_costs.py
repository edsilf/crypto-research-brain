"""Measure spread and size-aware slippage from LIVE public order books (Kraken Depth, Coinbase Exchange L2 book). No auth, no orders.
Writes cost_model.json. Fee legs from references/fees.md section 7 (taker-taker): Binance.US 0.04% RT (non-BNB), Kraken Pro T1 1.60% RT. Coinbase Advanced: unknown (not assumed).
Rows: 'binance_us' = Binance.US taker fees + spread/slippage measured on the Kraken book (PROXY: Binance.US book itself not measured; Binance data not used);
      'kraken_t1' = Kraken T1 taker fees + spread/slippage measured on the Kraken book."""
import requests, time, json, numpy as np, datetime as dt, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); N_SAMPLES = int(sys.argv[1]) if len(sys.argv) > 1 else 24; GAP = 5
NOTIONALS = (1000, 10000)
def walk(levels, notional, side_mid):
    rem = notional; cost = 0.0; qty = 0.0
    for p, q in levels:
        v = p * q; take = min(rem, v); cost += take; qty += take / p; rem -= take
        if rem <= 1e-9: break
    if rem > 1e-6: return None
    return cost / qty
def kraken(pair):
    r = requests.get("https://api.kraken.com/0/public/Depth", params={"pair": pair, "count": 500}, timeout=20).json()["result"]; b = r[list(r)[0]]
    return [(float(p), float(q)) for p, q, _ in b["bids"]], [(float(p), float(q)) for p, q, _ in b["asks"]]
def coinbase(prod):
    b = requests.get(f"https://api.exchange.coinbase.com/products/{prod}/book", params={"level": 2}, timeout=20).json()
    return [(float(p), float(q)) for p, q, _ in b["bids"]], [(float(p), float(q)) for p, q, _ in b["asks"]]
out = {"measured_at": dt.datetime.now().astimezone().isoformat(), "method": f"{N_SAMPLES} snapshots {GAP}s apart of public L2 books (Kraken GET /0/public/Depth count=500; Coinbase Exchange GET /products/<p>/book?level=2 (top 50 levels/side)); spread = (best ask - best bid)/mid (full, bps); slippage per side = (VWAP of walking the book for the notional - best touch)/mid (bps); notional $1,000 and $10,000", "venues": {}}
for venue, fn, pairs in (("kraken", kraken, {"BTC": "XBTUSD", "ETH": "ETHUSD"}), ("coinbase", coinbase, {"BTC": "BTC-USD", "ETH": "ETH-USD"})):
    for asset_, pr in pairs.items():
        S = []; SL = {n: [] for n in NOTIONALS}
        for i in range(N_SAMPLES):
            try: bids, asks = fn(pr)
            except Exception as e: time.sleep(2); continue
            mid = (bids[0][0] + asks[0][0]) / 2; S.append((asks[0][0] - bids[0][0]) / mid * 1e4)
            for n in NOTIONALS:
                a = walk(asks, n, mid); b = walk(bids, n, mid)
                if a is None or b is None: SL[n].append(float("nan")); continue
                SL[n].append((((a - asks[0][0]) / mid) + ((bids[0][0] - b) / mid)) / 2 * 1e4)
            time.sleep(GAP)
        S = np.array(S)
        out["venues"][f"{venue}_{asset_}"] = dict(n=int(len(S)), spread_bps_median=float(np.median(S)), spread_bps_p90=float(np.percentile(S, 90)), spread_bps_max=float(S.max()),
              slip_side_bps={str(n): dict(median=float(np.nanmedian(SL[n])), p90=float(np.nanpercentile(SL[n], 90)), n_valid=int(np.sum(~np.isnan(SL[n])))) for n in NOTIONALS})
# cost rows (round trip, bps of notional): fee RT + full spread + 2 x per-side slippage; median and p90 conservative variant
FEE = {"binance_us": 4.0, "kraken_t1": 160.0}
rows = {}
for asset in ("BTC", "ETH"):
    k = out["venues"][f"kraken_{asset}"]
    for row, fee in FEE.items():
        for n in NOTIONALS:
            rows[f"{row}|{asset}|${n}"] = dict(fee_rt_bps=fee, spread_bps=k["spread_bps_p90"], slip_rt_bps=2 * k["slip_side_bps"][str(n)]["p90"],
                  total_rt_bps=fee + k["spread_bps_p90"] + 2 * k["slip_side_bps"][str(n)]["p90"], basis="fee table (taker-taker) + p90 full spread + 2 x p90 per-side slippage, measured on Kraken book" + (" (proxy for Binance.US)" if row == "binance_us" else ""))
out["cost_rows"] = rows; out["coinbase_advanced"] = "unknown (login-walled fee schedule; not assumed)"; out["excluded"] = "instant-buy/Kraken+/OCBS routes excluded; old 0.70% default and 10bps+5bps default not used"
json.dump(out, open(os.path.join(HERE, "cost_model.json"), "w"), indent=1); print(json.dumps(out["cost_rows"], indent=1)[:1800])
