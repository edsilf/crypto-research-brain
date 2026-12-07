#!/usr/bin/env python3
"""Shared helpers for the 2026-12-03 phi follow-up backtests."""
from __future__ import annotations
import json, math
from pathlib import Path
import numpy as np
import pandas as pd

PAIRS = ["XBTUSD", "ETHUSD", "SOLUSD"]
FEE_BPS = 10
SLIP_BPS = 10
COST_PER_FILL = (FEE_BPS + SLIP_BPS) / 10_000.0  # 20 bps
COST_RT = 2 * COST_PER_FILL  # 40 bps
RISK_FRAC = 0.005
TRAIN_FRAC = 0.70
SEED = 20261203
PHI = 1.6180339887


def load_ohlc(data_dir: Path, pair: str, tf: str) -> pd.DataFrame:
    p = Path(data_dir) / f"{pair}_{tf}.csv"
    d = pd.read_csv(p)
    d = d.sort_values("timestamp").reset_index(drop=True)
    d["date"] = pd.to_datetime(d["timestamp"], unit="s", utc=True)
    for c in ("open", "high", "low", "close", "volume"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d[(d["high"] > 0) & (d["low"] > 0)].reset_index(drop=True)
    return d


def wick_stats(d: pd.DataFrame) -> dict:
    bl = d[["open", "close"]].min(axis=1)
    bh = d[["open", "close"]].max(axis=1)
    badl = int((d["low"] < 0.5 * bl).sum())
    badh = int((d["high"] > 1.5 * bh).sum())
    return {"n_bars": int(len(d)), "wicks_low_gt_50pct_body": badl, "wicks_high_gt_50pct_body": badh}


def holm(ps: dict) -> dict:
    ks = sorted(ps, key=lambda k: ps[k])
    m = len(ks)
    adj, run = {}, 0.0
    for i, k in enumerate(ks):
        run = max(run, min(1.0, (m - i) * ps[k]))
        adj[k] = run
    return adj


def sharpe_daily(dates, values, min_n=10):
    """dates: datetime64 or Timestamp, values: equity. Annualized with sqrt(365), rf=0."""
    s = pd.Series(values, index=pd.to_datetime(dates, utc=True)).sort_index()
    s = s[~s.index.duplicated(keep="last")]
    daily = s.resample("1D").last().dropna()
    rets = daily.pct_change().dropna()
    if len(rets) < min_n or float(rets.std(ddof=1) or 0) == 0:
        return None
    return float(rets.mean() / rets.std(ddof=1) * math.sqrt(365))


def max_drawdown_pct(values) -> float | None:
    if values is None or len(values) < 2:
        return None
    arr = np.asarray(values, dtype=float)
    peak = np.maximum.accumulate(arr)
    dd = (arr - peak) / peak
    return float(-dd.min() * 100.0)


def buy_and_hold(pairs_data: dict, start_ts: int, end_ts: int, start_eq=100.0):
    """Equal weight, 40 bps RT, equity marked on the union of daily closes in [start_ts, end_ts].
    pairs_data: pair -> DataFrame with timestamp, close, date.
    Returns (dates_iso, values, total_return_pct) or empty if no pair has two closes.
    """
    series = []
    for pair, d in pairs_data.items():
        sl = d[(d["timestamp"] >= start_ts) & (d["timestamp"] <= end_ts)]
        if len(sl) < 2:
            continue
        # mark at each bar close, then we will resample daily outside if needed
        px = sl[["timestamp", "close", "date"]].copy()
        px["ret"] = px["close"] / px["close"].iloc[0]
        series.append(px)
    if not series:
        return [], [], None
    # use the first pair's timeline if all daily; for mixed, align on timestamp union
    # Equal weight on available pairs at each timestamp via reindex-ffill of normalized prices
    frames = []
    for px in series:
        frames.append(px.set_index("timestamp")["ret"])
    aligned = pd.concat(frames, axis=1).sort_index().ffill()
    # only start once each contributing pair has a value; drop rows still NaN
    aligned = aligned.dropna(how="any")
    if aligned.empty:
        return [], [], None
    port = aligned.mean(axis=1)  # equal weight of gross price ratios
    # apply 40 bps RT on the final (and conceptually entry) return
    gross_final = float(port.iloc[-1])
    net_final = gross_final * (1.0 - COST_RT)
    port_net = port / port.iloc[0]  # starts at 1
    # scale so the last value reflects the RT cost at the end (entry cost also): multiply entire path by (1-COST_RT/2)^2 approx
    # Cleaner: charge half RT at start and half at end
    port_net = port_net * (1.0 - COST_PER_FILL)
    last_idx = port_net.index[-1]
    port_net.loc[last_idx] = port_net.loc[last_idx] * (1.0 - COST_PER_FILL)
    values = (start_eq * port_net).tolist()
    # map timestamp to date
    ts_to_date = {}
    for px in series:
        for ts, dtv in zip(px["timestamp"], px["date"]):
            ts_to_date[int(ts)] = pd.Timestamp(dtv)
    dates = []
    for ts in port_net.index:
        dtv = ts_to_date.get(int(ts))
        if dtv is None:
            dtv = pd.to_datetime(int(ts), unit="s", utc=True)
        dates.append(dtv.strftime("%Y-%m-%dT%H:%M:%SZ"))
    total = (values[-1] / start_eq - 1.0) * 100.0
    return dates, values, float(total)


def equity_from_trades(trades, pairs_data, start_ts, end_ts, start_eq=100.0):
    """Build a daily-marked equity path.

    trades: list of dicts with keys pair, side (+1 long/-1 short), entry_ts, exit_ts,
            entry_px, exit_px, stop_px, net_ret (already net of costs, as a fraction of notional).
    Skip a trade if that pair already has a position. Size so that a stop hit is RISK_FRAC of equity.
    Unrealized marks at daily 00:00 UTC closes (last bar with timestamp < next midnight).
    """
    if not trades:
        return [], [start_eq], 0
    tr = sorted(trades, key=lambda t: (t["entry_ts"], t["exit_ts"]))
    # daily mark timestamps: union of daily midnights covering the window, using any pair's daily-like stamps
    # We take, for each UTC date, the last bar timestamp of that date among all pairs.
    all_bars = []
    for d in pairs_data.values():
        sl = d[(d["timestamp"] >= start_ts) & (d["timestamp"] <= end_ts)][["timestamp", "date", "close", "pair"] if "pair" in d.columns else ["timestamp", "date", "close"]]
        all_bars.append(sl.assign(_src=True))
    # close lookup per pair
    close_at = {p: dict(zip(d["timestamp"].astype("int64"), d["close"])) for p, d in pairs_data.items()}
    date_of = {}
    daily_last = {}  # date -> {pair: (ts, close)}
    for p, d in pairs_data.items():
        sl = d[(d["timestamp"] >= start_ts) & (d["timestamp"] <= end_ts)]
        days = pd.to_datetime(sl["date"], utc=True).dt.strftime("%Y-%m-%d")
        for ts, day, cl in zip(sl["timestamp"].astype("int64"), days, sl["close"]):
            daily_last.setdefault(day, {})[p] = (int(ts), float(cl))
            date_of[int(ts)] = day
    days = sorted(daily_last)
    if not days:
        return [], [start_eq], 0

    equity = start_eq
    open_pos = {}  # pair -> position dict
    taken = 0
    path_dates = []
    path_vals = []
    ti = 0
    # process day by day: apply entries/exits whose ts falls in this day, then mark
    # Need finer than daily for correct skip logic. Walk trades + daily marks in time order.
    events = []
    for t in tr:
        events.append((t["entry_ts"], 0, "entry", t))
        events.append((t["exit_ts"], 1, "exit", t))
    for day in days:
        # mark at the latest ts that day
        mts = max(v[0] for v in daily_last[day].values())
        events.append((mts, 2, "mark", day))
    events.sort(key=lambda x: (x[0], x[1]))

    realized_ids = set()
    pos_id = 0
    trade_id = {}
    for _ts, _ord, typ, payload in events:
        if typ == "entry":
            t = payload
            if t["pair"] in open_pos:
                continue
            stop_dist = abs(t["entry_px"] - t["stop_px"]) / t["entry_px"] if t["entry_px"] else None
            if not stop_dist or stop_dist <= 0:
                continue
            notional = RISK_FRAC / stop_dist * equity
            open_pos[t["pair"]] = dict(side=t["side"], entry_px=t["entry_px"], entry_ts=t["entry_ts"],
                                       exit_ts=t["exit_ts"], exit_px=t["exit_px"], stop_px=t["stop_px"],
                                       net_ret=t["net_ret"], notional=notional, entry_eq=equity)
            taken += 1
            trade_id[id(t)] = True
        elif typ == "exit":
            t = payload
            pos = open_pos.get(t["pair"])
            if not pos or pos["entry_ts"] != t["entry_ts"]:
                continue
            # apply net return on the sized notional
            equity = equity + pos["notional"] * t["net_ret"]
            if equity <= 0:
                equity = 1e-12
            del open_pos[t["pair"]]
        else:
            day = payload
            # MTM
            marked = equity
            for p, pos in open_pos.items():
                if p in daily_last[day]:
                    cl = daily_last[day][p][1]
                    # unrealized on notional, without extra costs
                    ur = pos["side"] * (cl / pos["entry_px"] - 1.0)
                    marked = marked + pos["notional"] * ur
            if marked <= 0:
                marked = 1e-12
            path_dates.append(day)
            path_vals.append(float(marked))
    if not path_dates:
        return [], [start_eq], 0
    # if still open at end (shouldn't if trades have exits), already marked
    return path_dates, path_vals, taken


def tstat_vs0(x):
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    if len(x) < 3:
        return None
    m = x.mean()
    s = x.std(ddof=1)
    if s == 0:
        return None
    return float(m / s * math.sqrt(len(x)))


def json_sanitize(o):
    if isinstance(o, dict):
        return {str(k): json_sanitize(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [json_sanitize(v) for v in o]
    if isinstance(o, (np.floating,)):
        if not np.isfinite(o):
            return None
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, float) and not math.isfinite(o):
        return None
    if o is pd.NA:
        return None
    return o


def append_or_write_results(path: Path, payload: dict):
    path = Path(path)
    payload = json_sanitize(payload)
    if path.exists():
        try:
            old = json.loads(path.read_text())
        except Exception:
            old = None
        if isinstance(old, dict):
            runs = list(old.get("runs") or [])
            # keep prior runs, then add this payload's runs and refresh top-level
            for r in payload.get("runs") or []:
                runs.append(r)
            payload["runs"] = runs
    path.write_text(json.dumps(payload, indent=1))


def equity_pairs(dates, values):
    out = []
    for a, b in zip(dates, values):
        out.append([a, float(b)])
    return out
