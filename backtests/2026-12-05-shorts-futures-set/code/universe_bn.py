"""Point-in-time TOP25 universe for FUNDING-CARRY amendment FC-2 (liquidity rule fixed in the amendment before any statistic).
Inputs: Binance Vision USDT-M perpetual 1d klines (quote volume) and the spot 1h key listings (data-binance/, own MANIFEST).
Rule at each monthly rebalance R (00:00 UTC on the 1st, from 2020-02-01 to 2026-11-01):
  eligible perp = USDT-margined perpetual (symbol ends USDT, no '_' delivery suffix), base not a stablecoin/fiat, all 30 daily klines with
  open time in [R - 30 d, R) present, and a Binance spot USDT pair (identical symbol, else prefix-stripped base x 1e3 / 1e6) whose 1h archive
  has files for the months containing R - 30 d and R - 1 d;
  rank by the sum of quote volume (USDT) over those 30 days; keep the top 25 (ties by symbol). Volume only (open interest not used:
  Binance's OI archive starts 2021-12). Membership changes only at R. Writes universe/TOP25-monthly.csv, universe/MEMBERS.txt,
  universe/UNIVERSE-SIZE.md. No funding, price return or strategy statistic is read or computed."""
import sys, json, re
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
import sf_env; sf_env.init()          # puts the round-2 module dirs on sys.path (fc_wide -> sf_stats imports round-2 `stats`); path wiring only, no logic change
import fc_wide as W
D = 86400

def months(t0, t1):
    out = []; d = pd.Timestamp(t0, unit="s", tz="UTC")
    while int(d.timestamp()) <= t1:
        out.append(int(d.timestamp())); d = d + pd.offsets.MonthBegin(1)
    return out

def ym(t): return pd.Timestamp(int(t), unit="s", tz="UTC").strftime("%Y-%m")

def build(root=None, first_R=1580515200, last_R=1793491200):
    root = Path(root or W.BN)
    um = json.loads((root / "listing" / "um-symbols.json").read_text())
    smap = json.loads((root / "listing" / "perp-spot-map.json").read_text())
    perps = [s for s in um if s.endswith("USDT") and "_" not in s]
    vol = {}
    for p in perps:
        df = W.load_klines(root / "um-1d" / p)
        if len(df): vol[p] = df
    rows = []; sizes = []
    for R in months(first_R, last_R):
        lo = R - W.LIQ_DAYS * D; need = set(range(lo, R, D)); cand = []
        for p, df in vol.items():
            sub = df[(df.ts >= lo) & (df.ts < R)]
            if set(sub.ts.astype(int)) != need: continue
            best = None
            for m in smap.get(p, []):
                ms = set(m["months"])
                if ym(lo) in ms and ym(R - 1) in ms: best = m; break
            if best is None: continue
            base = best["spot"][:-4]
            if base in W.STABLE: continue
            cand.append((-float(sub.qv.sum()), p, best["spot"], best["mult"]))
        cand.sort(); top = cand[:W.TOPN]
        for k, (nv, p, s, m) in enumerate(top): rows.append(dict(R=R, month=ym(R), rank=k + 1, perp=p, spot=s, mult=m, vol30=-nv))
        sizes.append((ym(R), len(cand), len(top)))
    U = pd.DataFrame(rows); (root / "universe").mkdir(parents=True, exist_ok=True)
    U.to_csv(root / "universe" / "TOP25-monthly.csv", index=False)
    mem = U[["perp", "spot"]].drop_duplicates("perp").sort_values("perp").values.tolist()
    for extra in (["BTCUSDT", "BTCUSDT"], ["ETHUSDT", "ETHUSDT"]):
        if extra[0] not in {m[0] for m in mem}: mem.append(extra)
    (root / "universe" / "MEMBERS.txt").write_text("# perp\tspot (every coin ever in TOP25, plus BTCUSDT and ETHUSDT)\n" + "\n".join(f"{a}\t{b}" for a, b in sorted(mem)) + "\n")
    lines = ["# TOP25 universe size over time (point-in-time; Binance USDT-M perps; liquidity = trailing 30-day perp quote volume)", "",
             "| rebalance month | eligible perps | members |", "|---|---:|---:|"] + [f"| {a} | {b} | {c} |" for a, b, c in sizes]
    lines += ["", f"Distinct members over all months: {U.perp.nunique()}. SURVIVORSHIP: membership point-in-time from the Binance Vision archive, which keeps delisted USDT-M symbols; venue survivorship (Binance listing decisions) remains."]
    (root / "universe" / "UNIVERSE-SIZE.md").write_text("\n".join(lines) + "\n")
    return U, sizes

if __name__ == "__main__":
    U, sizes = build(); print(len(U), "rows;", U.perp.nunique(), "distinct;", sizes[:3], "...", sizes[-3:])
