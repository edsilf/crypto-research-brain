import json, os, csv, datetime as dt
from .base import Method, H
from ..indicators import atr
from .. import config

WALLETS_FILE = os.path.join(config.STATE_DIR, "smart_money_wallets.json")

class SmartMoneyShadow(Method):
    name = "smart_money_shadow"; version = "v1"; category = "experimental"
    segments = ("dex",)
    description = ("Paper-only shadow of 'smart' Solana wallets, ranked ONLY from wallet trades this fleet has itself observed "
                   "earlier (GeckoTerminal public pool trades, wallet = tx_from_address). No vendor labels, no live following.")
    SMART = {"min_realized_sells": 3, "min_win_share": 0.6, "min_realized_pnl_usd": 0.0}
    SIGNAL = {"window_s": 3600, "min_smart_wallets": 2, "min_net_buy_usd_each": 200.0}
    RULES = {"data": "each run: <=300 latest trades per tracked memecoin pool from GeckoTerminal; new trades (dedup by tx|wallet|side|usd) archived to data/dex_trades/YYYY-MM-DD.csv",
             "wallet_scoring": "average-cost realized PnL per wallet per token on OBSERVED trades only (sells beyond observed holdings ignored); smart = >=3 realized sells, >=60% profitable, total realized PnL > 0",
             "no_lookahead": "smart set is computed from wallet stats BEFORE this run's trades are ingested; the signal uses this run's new trades",
             "signal": "long when >= 2 distinct smart wallets each net-bought >= $200 of the token within the last 60 min",
             "fill": "market at the run price (DexScreener mid, gross; Jupiter quote cost logged); observed delay = run time - latest qualifying buy (logged)",
             "stop": "2 x ATR(14) on closed 1h bars", "target": "3 x ATR(14) (R:R 1.5)", "time_stop": "24 h",
             "params": {"smart": SMART, "signal": SIGNAL}, "universe": "rotating Solana memecoins", "sides": ["long"],
             "source_notes": "whale-backtest-specs Test D (paper-only research); vendor smart-money lists NOT used"}
    not_measured = ["vendor-labelled smart-money lists (not used)", "wallet history before the fleet started observing"]

    def _load(self):
        try: return json.load(open(WALLETS_FILE))
        except Exception: return {"wallets": {}, "seen": {}}

    def _save(self, w):
        tmp = WALLETS_FILE + ".tmp"; json.dump(w, open(tmp, "w")); os.replace(tmp, WALLETS_FILE)

    def _smart(self, W):
        out = set()
        for addr, s in W["wallets"].items():
            n = s.get("n_sells", 0)
            if n >= self.SMART["min_realized_sells"] and s.get("n_win", 0) / n >= self.SMART["min_win_share"] \
                    and s.get("pnl", 0) > self.SMART["min_realized_pnl_usd"]:
                out.add(addr)
        return out

    def entries(self, ctx, st, book):
        W = self._load(); smart = self._smart(W); out = []
        day = dt.datetime.fromtimestamp(ctx.now, dt.timezone.utc).strftime("%Y-%m-%d")
        arch_dir = os.path.join(config.DATA_DIR, "dex_trades"); os.makedirs(arch_dir, exist_ok=True)
        arch = os.path.join(arch_dir, f"{day}.csv")
        new_rows = []
        n_new_total = 0
        for coin in self.universe(ctx):
            trades, src = ctx.get_trades(coin)
            if trades is None: continue
            seen = W["seen"].setdefault(coin["mint"], [])
            sset = set(seen); new = []
            for t in trades:
                key = f"{t['tx']}|{t['wallet']}|{t['side']}|{t['usd']:.6f}"
                if key not in sset:
                    new.append(t); seen.append(key); sset.add(key)
            del seen[:-3000]
            n_new_total += len(new)
            # signal from this run's new trades, smart set from earlier data
            net = {}
            for t in new:
                if t["wallet"] in smart and t["ts"] >= ctx.now - self.SIGNAL["window_s"]:
                    net[t["wallet"]] = net.get(t["wallet"], 0) + (t["usd"] if t["side"] == "buy" else -t["usd"])
            q = [w for w, v in net.items() if v >= self.SIGNAL["min_net_buy_usd_each"]]
            if len(q) >= self.SIGNAL["min_smart_wallets"] and coin.get("price_now"):
                a = atr(coin.get("bars") or [], 14)
                if a:
                    last_buy = max(t["ts"] for t in new if t["wallet"] in q and t["side"] == "buy")
                    px = coin["price_now"]
                    out.append(dict(coin=coin, side="long", ref_price=px, ts=ctx.now, stop_frac=2 * a / px,
                                    target_frac=3 * a / px, max_hold_s=24 * H, checked_through=ctx.current_bar_ts,
                                    note=f"smart_wallets={len(q)} delay_s={int(ctx.now - last_buy)}"))
            # ingest (average cost)
            for t in new:
                w = W["wallets"].setdefault(t["wallet"], {"pos": {}, "n_sells": 0, "n_win": 0, "pnl": 0.0, "last": 0})
                p = w["pos"].setdefault(coin["mint"], [0.0, 0.0])  # qty, cost_usd
                if t["side"] == "buy":
                    p[0] += t["size"]; p[1] += t["usd"]
                elif p[0] > 0:
                    m = min(t["size"], p[0]); avg = p[1] / p[0]
                    realized = m * t["price"] - m * avg
                    p[0] -= m; p[1] -= m * avg
                    w["n_sells"] += 1; w["n_win"] += 1 if realized > 0 else 0; w["pnl"] += realized
                w["last"] = max(w["last"], t["ts"])
                new_rows.append([dt.datetime.fromtimestamp(t["ts"], dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                 coin["sym"], coin["mint"], coin["pool"], t["side"], f"{t['usd']:.4f}", t["size"],
                                 t["price"], t["wallet"], t["tx"], t.get("block")])
        # prune wallets idle > 30 days
        cutoff = ctx.now - 30 * 86400
        W["wallets"] = {a: s for a, s in W["wallets"].items() if s["last"] >= cutoff}
        if new_rows:
            hdr = not os.path.exists(arch)
            with open(arch, "a", newline="") as f:
                wr = csv.writer(f)
                if hdr: wr.writerow(["ts", "sym", "mint", "pool", "side", "usd", "token_amount", "price_usd", "wallet", "tx", "block"])
                wr.writerows(new_rows)
        self._save(W)
        ctx.note(f"{self.name}: ingested {n_new_total} new DEX trades; wallets tracked {len(W['wallets'])}; smart wallets {len(smart)}")
        st["last_stats"] = dict(new_trades=n_new_total, wallets=len(W["wallets"]), smart=len(smart))
        return out
