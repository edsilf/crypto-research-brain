"""Data loaders shared by FUNDING-CARRY and HEDGE. OKX 1h spot/swap (monthly 1m archive aggregated to 1h, then the confirmed recent-API
bars after the archive end), Kraken measured spread, Binance.US base taker (fee file only)."""
import re
from pathlib import Path
import numpy as np, pandas as pd
import sf_params as P, sf_carry as CY
H = P.H
ROOT = P.SET_DIR
CDIR = ROOT / "data" / "okx-candles"
BUS_FILE = P.BT / "_shared" / "fees" / "BINANCEUS-FEES.md"
SPREAD = None      # self-test override of the Kraken spread csv (None = locked round-2 aux copy)

def okx_1h(coin, it, cdir=None):
    cdir = Path(cdir or CDIR)                                  # CDIR may be overridden by the self-test
    a = pd.read_parquet(cdir / f"{coin}-{it}-1h.parquet")[["ts", "o", "h", "l", "c"]]
    rp = cdir / f"{coin}-{it}-1h.recent.csv"
    if rp.exists():
        r = pd.read_csv(rp); r = r[(r.confirm == 1) & (r.ts > int(a.ts.max()))][["ts", "o", "h", "l", "c"]]
        a = pd.concat([a, r])
    return a.drop_duplicates("ts").sort_values("ts").reset_index(drop=True)

def on_grid(df, G):
    idx = ((df.ts.values.astype(np.int64) - G[0]) // H); ok = (idx >= 0) & (idx < len(G))
    out = {k: np.full(len(G), np.nan) for k in "ohlc"}
    for k in "ohlc": out[k][idx[ok]] = df[k].values[ok]
    return out

def meas_rt(coin, spread_csv=None):
    df = pd.read_csv(spread_csv or SPREAD or P.SPREAD_CSV); g = df[df.symbol == coin]
    if not len(g): return 0.0
    return float(g.buy_cost_bps_usd300.max() + g.sell_cost_bps_usd300.max()) / 1e4

def bus_pct(path=None):
    m = re.search(r"BUS_BASE_TAKER_PCT:\s*([0-9.]+)%", Path(path or BUS_FILE).read_text())
    if not m: raise RuntimeError("BUS_BASE_TAKER_PCT not found in BINANCEUS-FEES.md")
    return float(m.group(1))

def fc_pair(coin, t0, t1, fund_loader=None, cdir=None):
    import fc_engine as FC
    G = np.arange(t0, t1, H, dtype=np.int64)
    s = on_grid(okx_1h(coin, "SPOT", cdir), G); f = on_grid(okx_1h(coin, "SWAP", cdir), G)
    T, r = (fund_loader or CY.load_okx)(coin)
    return FC.Pair(coin, G, s["o"], s["h"], s["l"], s["c"], f["o"], f["h"], f["l"], f["c"], T, r)
