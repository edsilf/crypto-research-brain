#!/usr/bin/env python3
"""Reproduce the S10 Coinbase BTC-USD hourly volume/return profile.

Venue: Coinbase BTC-USD spot (product_id BTC-USD).
Original pull: Coinbase Advanced Trade public candles via the Coinbase MCP
connector (coinbase_products_candles), 1-hour granularity, fetched 2026-12-03.
Timezone: candle starts are Unix seconds in UTC. The sample sits entirely
after the 2026-11-01 US DST end, so New York is EST (UTC-5) throughout.
Do not treat day-of-week means as a finding: 2026-12-03 (Thursday, UTC)
is a single high-volume sell-off day.

Usage:
  python3 s10_hourly_profile.py
  python3 s10_hourly_profile.py --csv /path/to/coinbase_btc_usd_1h.csv
"""
from __future__ import annotations

import argparse
import csv
import statistics as st
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def load(path: Path):
    rows = []
    with path.open() as f:
        for r in csv.DictReader(f):
            ts = int(r["start_unix"])
            rows.append(
                {
                    "ts": ts,
                    "dt": datetime.fromtimestamp(ts, timezone.utc),
                    "open": float(r["open"]),
                    "high": float(r["high"]),
                    "low": float(r["low"]),
                    "close": float(r["close"]),
                    "volume": float(r["volume"]),
                }
            )
    rows.sort(key=lambda x: x["ts"])
    return rows


def main():
    here = Path(__file__).resolve().parent
    p = argparse.ArgumentParser()
    p.add_argument("--csv", default=str(here / "coinbase_btc_usd_1h.csv"))
    args = p.parse_args()
    rows = load(Path(args.csv))
    print(f"n={len(rows)}  {rows[0]['dt']}  to  {rows[-1]['dt']}  UTC")
    gaps = [
        (a["dt"], (b["ts"] - a["ts"]) // 3600)
        for a, b in zip(rows, rows[1:])
        if b["ts"] - a["ts"] != 3600
    ]
    print("gaps:", gaps or "none")

    mean_vol = st.mean(r["volume"] for r in rows)
    byh = defaultdict(list)
    for r in rows:
        ret = (r["close"] / r["open"] - 1) * 100
        byh[r["dt"].hour].append((r["volume"], abs(ret), ret))

    print("hour(UTC)  vol/mean  mean|ret|%  mean ret%   n")
    for h in range(24):
        xs = byh[h]
        vs, ar, rr = zip(*xs)
        print(
            f"{h:02d}  {st.mean(vs)/mean_vol:5.2f}  {st.mean(ar):.3f}  {st.mean(rr):+.3f}  {len(xs)}"
        )

    daily = defaultdict(lambda: [0.0, 0])
    for r in rows:
        d = r["dt"].date()
        daily[d][0] += r["volume"]
        daily[d][1] += 1
    full = {d: v[0] for d, v in daily.items() if v[1] == 24}
    bd = defaultdict(list)
    for d, v in full.items():
        bd[d.weekday()].append((d, v))
        print(f"  {d} {DOW[d.weekday()]:3s}  {v:.2f}")
    print("full days", len(full))
    for i in range(7):
        vals = [v for _, v in bd[i]]
        if vals:
            print(f"{DOW[i]} n={len(vals)} mean={st.mean(vals):.1f} vals={[round(v,1) for v in vals]}")
    wk = [v for d, v in full.items() if d.weekday() < 5]
    we = [v for d, v in full.items() if d.weekday() >= 5]
    print(
        f"weekday mean vol {st.mean(wk):.1f}  weekend mean {st.mean(we):.1f}  "
        f"ratio {st.mean(we)/st.mean(wk):.3f}  n_wk={len(wk)} n_we={len(we)}"
    )
    thu = bd[3]
    if thu:
        outlier = max(thu, key=lambda x: x[1])
        others = [v for d, v in thu if d != outlier[0]]
        print(
            f"Thursday outlier: {outlier[0]} volume={outlier[1]:.1f} "
            f"vs other Thursdays mean={st.mean(others):.1f}" if others else "n/a"
        )


if __name__ == "__main__":
    main()
