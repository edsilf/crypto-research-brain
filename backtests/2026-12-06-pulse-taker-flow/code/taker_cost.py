"""Kraken-primary cost (PREREG section 5): pass/fail round trip = max(2 x 0.80% taker + measured touch spread/slippage (Kraken book walk at $300, max buy + max sell over the file rows), 0.70%); hurdle = 2x that.
Same arithmetic as the locked round-2 CostModel (round2-2026-12/code/engine.py). Sensitivity rows are report-only."""
import os, hashlib, pandas as pd
BT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CSV = os.path.join(BT, "round2-2026-12", "data-snapshot-10y", "aux", "kraken_touch_spread_2026-12-03.csv"); CSV_SHA = "fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581"
def measured(): 
    assert hashlib.sha256(open(CSV, "rb").read()).hexdigest() == CSV_SHA, "touch spread file changed"
    df = pd.read_csv(CSV); return {s: float(g.buy_cost_bps_usd300.max() + g.sell_cost_bps_usd300.max()) / 1e4 for s, g in df.groupby("symbol")}
def rows(asset):
    m = measured()[asset]; pf = max(0.016 + m, 0.007)
    return dict(venue="Kraken Pro T1 taker-taker 0.80%/side", measured_touch_walk_rt=m, passfail_rt=pf, hurdle_2x_rt=2 * pf, floor_rt=0.007)
def per_side(asset, mult=1): return mult * rows(asset)["passfail_rt"] / 2
def sensitivity():
    return {"binance_us_advanced_allin_rt": 0.0014, "binance_us_advanced_allin_2x_rt": 0.0028, "kraken_t1_mixed_rt": 0.0120, "kraken_t1_maker_maker_rt": 0.0080, "coinbase_adv_intro_maker_per_side": 0.0050, "coinbase_adv_intro_taker_per_side": 0.0090,
            "binance_us_buy_convert": None, "note": "sensitivity only, never pass/fail; no Binance price data used"}
