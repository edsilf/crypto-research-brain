#!/usr/bin/env python3
"""PREREG section 7: compute per-coin cost proxies (Corwin-Schultz half-spread = s_cs, half median range = s_rng, Roll cross-check) on the TRAIN slice only.
Descriptive cost constants, NOT a strategy. Writes COSTS.json (then hash+log it). Run only after the data pull is complete."""
import os, sys, json, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E, dataio as D
out = {"made": dt.datetime.now().strftime("%Y-%m-%d %H:%M"), "coins": {}}
for coin in ("BTC-USD", "ETH-USD", "SOL-USD"):
    g, sp, n, start, t_split = D.load_grid(coin)
    cs = E.cs_halfspread(g, 0, sp); rl = E.roll_halfspread(g, 0, sp); sr = E.s_range(g, 0, sp)
    out["coins"][coin] = {"start_ts": start, "start_utc": dt.datetime.fromtimestamp(start, dt.timezone.utc).isoformat(), "t_split": t_split,
                          "t_split_utc": dt.datetime.fromtimestamp(t_split, dt.timezone.utc).isoformat(), "split_index": sp, "n_bars": n,
                          "s_cs": cs["s_cs"], "cs_zero_share": cs["zero_share"], "cs_pairs": cs["pairs"], "roll_half_descriptive": rl, "s_rng": sr}
    print(coin, out["coins"][coin], flush=True)
json.dump(out, open(os.path.join(D.ROOT, "COSTS.json"), "w"), indent=1)
