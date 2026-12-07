"""Hypothetical-$ board, all_trades.csv, and DATA-INDEX.md. Called from build_data.py."""

from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("<brain-root>")
BACKTESTS = ROOT / "backtests"
PAPER = BACKTESTS / "paper-fleet"
OUT = Path("<brain-root>/dashboard")
TZ_NAME = "Mountain Time"

B07 = {
    "2026-12-03-b07-stablecoin-supply": {
        "id": "stablecoin-supply", "name": "Stablecoin supply growth",
        "primary": "USDC_BTC", "family": "other",
        "note": "Holdout of the USDC_BTC variant; that forward money arm is shelved.",
    },
    "2026-12-03-b07-coinbase-premium": {
        "id": "coinbase-premium", "name": "Coinbase premium",
        "primary": "A_W7", "family": "other",
        "note": "Context only: the reference venue was OKX global, which is not allowed for a verdict.",
    },
    "2026-12-03-b07-xs-momentum": {
        "id": "xs-momentum", "name": "Cross-sectional momentum J1K1",
        "primary": "J1K1", "family": "other", "co_primary": "J2K2",
    },
    "2026-12-03-b07-fear-greed": {
        "id": "fear-greed", "name": "Fear & Greed extreme fear",
        "primary": "SOL_H7", "family": "other",
    },
    "2026-12-03-b07-15m-reversal": {
        "id": "reversal-15m", "name": "15-minute reversal after taker flow",
        "primary": "U_SOL", "family": "other",
    },
    "2026-12-03-b07-mstr-8k": {
        "id": "mstr-8k", "name": "MSTR Monday purchase filing",
        "primary": "event_24h", "family": "other",
    },
    "2026-12-03-b07-ethbtc-rotation": {
        "id": "ethbtc-rotation", "name": "ETH/BTC rotation",
        "primary": "ETH_20_100", "family": "other",
        "weeks_file": True,
    },
    "2026-12-03-b07-liquidation-proxy": {
        "id": "liquidation-proxy", "name": "Liquidation proxy (SOL)",
        "primary": "SOL_liq_proxy_24h", "family": "other",
        "note": "Disallowed as a buy rule (no stop); figures are the measured holdout only.",
    },
    "2026-12-03-b07-hash-ribbons": {
        "id": "hash-ribbons", "name": "Hash ribbons",
        "primary": "ribbon_H90", "family": "other",
    },
    "2026-12-03-b07-sol-dex-volume": {
        "id": "sol-dex-volume", "name": "SOL DEX volume",
        "primary": "solana_dexvol_7d", "family": "other",
    },
}

OLDER = {
    "2026-12-03-time-of-day": {
        "id": "hour-of-day-directional", "name": "Hour-of-day directional entry",
        "family": "timing",
        "cost_label": "0.70% floor (this test predates the Kraken-primary rule)",
        "kt1_path": ("rows", "KT1", "holdout"),
    },
    "2026-12-03-funding-rate-windows": {
        "id": "funding-windows", "name": "Funding-rate windows",
        "family": "timing",
        "cost_label": "0.70% floor (this test predates the Kraken-primary rule)",
        "kt1_path": ("datasets", "hyperliquid|BTC|KT1", "holdout"),
    },
    "2026-12-03-macro-fomc-cpi-nfp": {
        "id": "fomc-fade", "name": "FOMC / CPI / NFP fade",
        "family": "timing",
        "cost_label": "0.70% floor (this test predates the Kraken-primary rule)",
    },
    "2026-12-03-quiet-vol-breakout": {
        "id": "quiet-vol-breakout", "name": "Quiet-vol 4h breakout",
        "family": "timing",
        "cost_label": "0.70% floor (this test predates the Kraken-primary rule)",
    },
    "2026-12-03-round-number-levels": {
        "id": "round-numbers", "name": "Round-number levels",
        "family": "phi",
        "cost_label": "0.70% floor (test's own pass/fail cost)",
    },
    "2026-12-03-fib-kraken-alt-swings": {
        "id": "phi-levels", "name": "Phi / Fibonacci levels",
        "family": "phi",
        "cost_label": "The test's own stated costs (not recosted at the Kraken-primary rule)",
    },
}

KRAKEN_COST = "Kraken-primary pass/fail (0.80%/side + spread/slippage, 0.70% floor; 2x hurdle 3.20% RT)"
MAX_CHART_POINTS = 80
MAX_TRADE_DOTS = 120


def _num(v):
    if v is None or v == "":
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _parse_dt(s: str | None):
    if not s:
        return None
    raw = str(s).strip().replace("Z", "+00:00")
    raw = re.sub(r"(\.\d{6})\d+", r"\1", raw)
    try:
        return datetime.fromisoformat(raw)
    except ValueError:
        try:
            return datetime.strptime(str(s)[:10], "%Y-%m-%d")
        except ValueError:
            return None


def _fmt_day(s) -> str:
    dt = _parse_dt(s) if not isinstance(s, datetime) else s
    if not dt:
        return str(s)[:10] if s else ""
    return dt.strftime("%b %-d, %Y")


def _fmt_window(start, end) -> str:
    if not start and not end:
        return "—"
    a, b = _fmt_day(start), _fmt_day(end)
    if a and b:
        return f"{a} – {b}"
    return a or b


def _window_from(obj):
    if not isinstance(obj, dict):
        return None, None
    w = obj.get("test_window") or obj.get("holdout_window") or {}
    if isinstance(w, dict):
        return w.get("start"), w.get("end")
    return None, None


def _curve_pairs(raw) -> tuple[list[str], list[float]]:
    dates, vals = [], []
    if raw is None:
        return dates, vals
    if isinstance(raw, dict) and "values" in raw:
        values = raw["values"]
        labels = raw.get("labels") or raw.get("dates") or [""] * len(values)
        for i, v in enumerate(values):
            n = _num(v)
            if n is None:
                continue
            dates.append(str(labels[i]) if i < len(labels) else "")
            vals.append(n)
        return dates, vals
    if isinstance(raw, list) and raw:
        if isinstance(raw[0], (list, tuple)) and len(raw[0]) >= 2:
            for item in raw:
                n = _num(item[1])
                if n is None:
                    continue
                dates.append(str(item[0]))
                vals.append(n)
        elif isinstance(raw[0], dict):
            for item in raw:
                n = _num(item.get("equity") or item.get("v") or item.get("y") or item.get("value"))
                if n is None:
                    continue
                dates.append(str(item.get("t") or item.get("date") or item.get("time") or ""))
                vals.append(n)
    return dates, vals


def _ends(dates, vals):
    if not vals:
        return None, None, None, None
    return dates[0], vals[0], dates[-1], vals[-1]


def _origin(vals: list[float]) -> float:
    """Unit of the official curve: 1.0 for unit capital, 100 for index-100 series."""
    if not vals:
        return 1.0
    f = abs(vals[0])
    if 50 <= f <= 500:
        return 100.0
    return 1.0


def _to_usd(vals: list[float], already_usd: bool = False) -> list[float]:
    if already_usd:
        return list(vals)
    if not vals:
        return []
    o = _origin(vals)
    return [v * 1000.0 / o for v in vals]


def _usd_from_path(vals: list[float]) -> float | None:
    if not vals:
        return None
    o = _origin(vals)
    if o == 0:
        return None
    return 1000.0 * vals[-1] / o


def _usd_from_return(ret: float | None) -> float | None:
    if ret is None:
        return None
    return 1000.0 * (1.0 + ret / 100.0)


def _sparse_labels(dates: list[str], n_keep=6) -> list[str]:
    k = len(dates)
    if k == 0:
        return []
    keep = {0, k - 1}
    if k > 2:
        for j in range(1, min(n_keep, k) - 1):
            keep.add(round(j * (k - 1) / (n_keep - 1)))
    return [_fmt_day(d) if i in keep else "" for i, d in enumerate(dates)]


def _downsample(dates, vals, n=MAX_CHART_POINTS):
    if len(vals) <= n:
        return list(dates), list(vals)
    idxs = sorted({round(i * (len(vals) - 1) / (n - 1)) for i in range(n)})
    idxs[0] = 0
    idxs[-1] = len(vals) - 1
    return [dates[i] for i in idxs], [vals[i] for i in idxs]


def _lookup(dates, vals, t: str):
    """Last official point on or before t. No interpolation. None if t is before the first point or after the last official date."""
    key = str(t)[:10]
    if not dates:
        return None
    last_date = str(dates[-1])[:10]
    if key > last_date:
        return None
    last = None
    for d, v in zip(dates, vals):
        if str(d)[:10] <= key:
            last = v
        else:
            break
    return last


def _deep(d, path):
    cur = d
    for pth in path:
        if not isinstance(cur, dict) or pth not in cur:
            return None
        cur = cur[pth]
    return cur


def _load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _b07_trades(folder: Path, primary: str) -> list[dict]:
    p = folder / "exports" / "trades_all_variants.csv"
    if not p.exists():
        return []
    out = []
    with p.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if (row.get("variant") or "") != primary:
                continue
            if (row.get("segment") or "").lower() != "holdout":
                continue
            out.append({
                "entry_time": row.get("entry_time"),
                "exit_time": row.get("exit_time"),
                "side": row.get("side") or "long",
                "asset": row.get("asset"),
                "gross_bps": _num(row.get("gross_bps")),
                "net_bps": _num(row.get("net_bps_PF") or row.get("net_bps")),
                "variant": row.get("variant"),
            })
    out.sort(key=lambda r: r.get("exit_time") or r.get("entry_time") or "")
    return out


def _compound(trades: list[dict], start=1000.0):
    equity = start
    gross_eq = start
    points = []
    rows = []
    first_t = trades[0].get("entry_time") if trades else None
    if first_t:
        points.append({"date": first_t, "equity": start, "gross_equity": start, "kind": "start"})
    for t in trades:
        g_bps, n_bps = t.get("gross_bps"), t.get("net_bps")
        gross_usd = equity * g_bps / 10000.0 if g_bps is not None else None
        net_usd = equity * n_bps / 10000.0 if n_bps is not None else None
        if n_bps is not None:
            equity = equity * (1.0 + n_bps / 10000.0)
        if g_bps is not None:
            gross_eq = gross_eq * (1.0 + g_bps / 10000.0)
        pt_date = t.get("exit_time") or t.get("entry_time")
        points.append({"date": pt_date, "equity": equity, "gross_equity": gross_eq, "kind": "trade"})
        rows.append({
            **t,
            "gross_usd": gross_usd,
            "net_usd": net_usd,
            "equity_after": equity,
        })
    return points, rows, equity, gross_eq


def _pack_chart(dates, values, baseline, mode: str):
    allv = list(values) + list(baseline or [])
    if not allv:
        return None
    pad = (max(allv) - min(allv)) * 0.05 or 1.0
    floor = min(allv) - pad
    if min(allv) >= 0:
        floor = max(0.0, floor)
    return {
        "mode": mode,
        "labels": _sparse_labels(dates),
        "values": [round(x, 2) for x in values],
        "baseline": [round(x, 2) for x in (baseline or [])],
        "has_baseline": bool(baseline) and len(baseline) == len(values),
        "dates": [str(x)[:10] for x in dates],
        "n_points": len(values),
        "ceiling": round(max(allv) + pad, 2),
        "floor": round(floor, 2),
    }


def _chart_from_pairs(dates, strat, bh, trade_dots=None, bh_dates=None, already_usd=False, clip_end=None):
    """Official paths are scaled from their native unit (1.0 or 100 = $1,000). Trade dots are already in $."""
    bh_dates = bh_dates or dates
    # Clip trailing calendar padding so we do not invent a buy-and-hold point past its last official date
    if clip_end and dates and strat:
        ce = str(clip_end)[:10]
        kept = [(d, v) for d, v in zip(dates, strat) if str(d)[:10] <= ce]
        if kept:
            dates, strat = [k[0] for k in kept], [k[1] for k in kept]
        if bh and bh_dates:
            kept_b = [(d, v) for d, v in zip(bh_dates, bh) if str(d)[:10] <= ce]
            if kept_b:
                bh_dates, bh = [k[0] for k in kept_b], [k[1] for k in kept_b]

    if trade_dots and 2 <= len(trade_dots) <= MAX_TRADE_DOTS:
        d = [p["date"] for p in trade_dots]
        v = [p["equity"] for p in trade_dots]
        bh_v = []
        if bh and bh_dates:
            bh_usd = _to_usd(bh, already_usd=already_usd)
            looked = [_lookup(bh_dates, bh_usd, t) for t in d]
            if all(x is not None for x in looked):
                bh_v = looked
        return _pack_chart(d, v, bh_v, "trades")

    if not strat or not dates:
        return None
    s_usd = _to_usd(strat, already_usd=already_usd)
    d2, s2 = _downsample(dates, s_usd)
    bh2 = []
    if bh and bh_dates:
        bh_usd = _to_usd(bh, already_usd=already_usd)
        looked = [_lookup(bh_dates, bh_usd, t) for t in d2]
        if all(x is not None for x in looked):
            bh2 = looked
    return _pack_chart(d2, s2, bh2, "official_path")


def _from_results(folder: Path, meta: dict, kind: str, cost_label: str) -> dict | None:
    path = folder / "results.json"
    if not path.exists():
        return None
    data = _load_json(path)
    ret = _num(data.get("total_return_pct"))
    bh_ret = _num(data.get("baseline_return_pct"))
    trades_n = _num(data.get("trade_count"))
    mean_gross = _num(data.get("mean_gross_bps"))
    mean_net = _num(data.get("mean_net_bps"))
    start, end = _window_from(data)
    ec = data.get("equity_curve") or {}
    sd, sv = _curve_pairs(ec.get("strategy") if isinstance(ec, dict) else ec)
    bd, bv = _curve_pairs(ec.get("baseline") if isinstance(ec, dict) else None)
    # Prefer the official reported return for ending $. Fall back to the official curve unit.
    end_usd = _usd_from_return(ret) if ret is not None else _usd_from_path(sv)
    bh_usd = _usd_from_return(bh_ret) if bh_ret is not None else _usd_from_path(bv)
    # Window: prefer the official path dates over a wider test_window that starts before the curve
    if sd:
        start = start if start and str(start)[:10] >= str(sd[0])[:10] else sd[0]
        if not end:
            end = sd[-1]
        # if the stated window starts years before the path, use the path
        if start and sd and str(start)[:10] < str(sd[0])[:10]:
            start = sd[0]
        if end and sd and str(end)[:10] > str(sd[-1])[:10]:
            end = sd[-1]
        # clip padded strategy tails (e.g. FOMC going to Dec 31) to the last baseline date or stated end, whichever is earlier and still on the path
        clip = None
        if bd:
            clip = str(bd[-1])[:10]
        if end and (clip is None or str(end)[:10] < clip):
            clip = str(end)[:10]
    else:
        clip = str(end)[:10] if end else None
    return {
        "id": meta["id"],
        "name": meta["name"],
        "family": meta.get("family") or "other",
        "source": kind,
        "variant": meta.get("primary") or "",
        "trades": int(trades_n) if trades_n is not None else None,
        "small_sample": (trades_n is None) or (trades_n < 100),
        "window": _fmt_window(start, end),
        "window_start": start,
        "window_end": end,
        "clip_end": clip if sd else None,
        "cost_label": cost_label,
        "return_pct": ret,
        "baseline_pct": bh_ret,
        "end_usd": end_usd,
        "bh_usd": bh_usd,
        "gross_end_usd": None,
        "mean_gross_bps": mean_gross,
        "mean_net_bps": mean_net,
        "note": meta.get("note") or "",
        "dates": sd,
        "strat": sv,
        "bh": bv,
        "bh_dates": bd,
        "folder": folder.name,
    }


def build_money_board(methods: list[dict] | None = None, paper: dict | None = None) -> dict:
    rows = []
    all_trade_rows = []
    charts = []

    # Batch 07 (Kraken-primary)
    for folder_name, meta in B07.items():
        folder = BACKTESTS / folder_name
        rec = _from_results(folder, meta, "backtest", KRAKEN_COST)
        if not rec:
            continue
        trades = _b07_trades(folder, meta["primary"])
        rec["trade_file_n"] = len(trades)
        if trades:
            points, trows, last, gross_last = _compound(trades)
            rec["gross_end_usd"] = gross_last
            rec["trade_path_end_usd"] = last
            rec["chart"] = _chart_from_pairs(
                rec["dates"], rec["strat"], rec["bh"], points,
                bh_dates=rec.get("bh_dates"), clip_end=rec.get("clip_end"),
            )
            if rec["chart"] and rec["chart"]["mode"] == "official_path" and len(trades) > MAX_TRADE_DOTS:
                rec["chart_note"] = (
                    f"Line is the official holdout account path (equity 1.0 = $1,000) under the Kraken-primary cost. "
                    f"{len(trades):,} trades is too many to mark individually on a phone."
                )
            elif rec["chart"] and rec["chart"]["mode"] == "trades":
                rec["chart_note"] = (
                    "Each dot is a holdout trade exit. The line is the account after that trade, starting at $1,000, "
                    "under the Kraken-primary cost. The dashed line is buy-and-hold."
                )
            for tr in trows:
                all_trade_rows.append({
                    "strategy": rec["name"],
                    "method_id": rec["id"],
                    "source": "backtest",
                    "variant": tr.get("variant") or rec["variant"],
                    "asset": tr.get("asset") or "",
                    "side": tr.get("side") or "long",
                    "entry_time": tr.get("entry_time") or "",
                    "exit_time": tr.get("exit_time") or "",
                    "gross_usd": tr.get("gross_usd"),
                    "net_usd_kraken": tr.get("net_usd"),
                    "equity_after": tr.get("equity_after"),
                    "cost_basis": "Kraken-primary PF",
                })
        else:
            rec["chart"] = _chart_from_pairs(
                rec["dates"], rec["strat"], rec["bh"], None,
                bh_dates=rec.get("bh_dates"), clip_end=rec.get("clip_end"),
            )
            if rec["chart"]:
                rec["chart_note"] = (
                    "Official holdout account path. Equity 1.0 (or 100 on an index-100 path) is a $1,000 start, "
                    "under the Kraken-primary cost. No per-trade file was found for this primary, so the line has no trade dots."
                )
        # J2K2 as a second measured row (no extra chart required if no curve in headline file)
        if meta.get("co_primary"):
            data = _load_json(folder / "results.json")
            ho = _deep(data, ("rows", "J2K2", "holdout", "strategy"))
            if isinstance(ho, dict) and ho.get("total_pct") is not None:
                j2 = dict(rec)
                j2.update({
                    "id": "xs-momentum-j2k2",
                    "name": "Cross-sectional momentum J2K2",
                    "variant": "J2K2",
                    "trades": int((_deep(data, ("rows", "J2K2", "holdout")) or {}).get("entries") or ho.get("n") or 0) or rec.get("trades"),
                    "return_pct": _num(ho.get("total_pct")),
                    "end_usd": _usd_from_return(_num(ho.get("total_pct"))),
                    "bh_usd": rec.get("bh_usd"),
                    "chart": None,
                    "note": "Co-primary of the same test; ending $ is from the reported holdout total, not a second equity file.",
                    "gross_end_usd": None,
                    "dates": [], "strat": [], "bh": [],
                })
                j2["small_sample"] = (j2["trades"] or 0) < 100
                rows.append(j2)
        rows.append(rec)

    # Older strategy backtests
    for folder_name, meta in OLDER.items():
        folder = BACKTESTS / folder_name
        rec = _from_results(folder, meta, "backtest", meta["cost_label"])
        if not rec:
            continue
        # optional KT1 ending $ (measured total, no invented path)
        if meta.get("kt1_path"):
            data = _load_json(folder / "results.json")
            ho = _deep(data, meta["kt1_path"])
            if isinstance(ho, dict):
                kt = _num(ho.get("total_pct") or ho.get("total_return_pct"))
                rec["kraken_t1_end_usd"] = _usd_from_return(kt)
                rec["kraken_t1_return_pct"] = kt
        rec["chart"] = _chart_from_pairs(
            rec["dates"], rec["strat"], rec["bh"], None,
            bh_dates=rec.get("bh_dates"), clip_end=rec.get("clip_end"),
        )
        if rec["chart"]:
            rec["chart_note"] = (
                "Official holdout account path. Equity 1.0 (or 100 on an index-100 path) is a $1,000 start, "
                f"at this test's own pass/fail cost ({meta['cost_label']}). "
                "No per-trade file was available to place a dot at each fill."
            )
        rows.append(rec)

    # Paper fleet
    paper = paper or {}
    status = {r.get("method"): r for r in (paper.get("status_rows") or [])}
    results_dir = PAPER / "results"
    paper_rows_raw = []
    trades_csv = PAPER / "trades.csv"
    if trades_csv.exists():
        with trades_csv.open(newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                if (row.get("book") or "") != "strategy":
                    continue
                paper_rows_raw.append(row)

    def _dedupe_paper(rows):
        """Prefer a closed row over a stale open row for the same fill."""
        best = {}
        order = []
        for r in rows:
            key = r.get("trade_id") or (r.get("method"), r.get("coin"), r.get("entry_time") or r.get("timestamp"))
            prev = best.get(key)
            if prev is None:
                best[key] = r
                order.append(key)
            else:
                prev_closed = (prev.get("status") or "").lower() == "closed"
                new_closed = (r.get("status") or "").lower() == "closed"
                if new_closed and not prev_closed:
                    best[key] = r
                elif new_closed and prev_closed:
                    # keep the later exit
                    if (r.get("exit_time") or "") >= (prev.get("exit_time") or ""):
                        best[key] = r
        return [best[k] for k in order]

    paper_rows_raw = _dedupe_paper(paper_rows_raw)
    paper_ledger_ids = set()

    PAPER_LEDGER = {
        "trend_momentum": "trend-momentum",
        "trend_momentum_dex": "trend-momentum",
        "pulse_fade": "lengthening-gaps",
        "pulse_fade_dex": "lengthening-gaps",
        "timing_macro_weekend": "fomc-fade",
        "timing_hour21": "hour-of-day-directional",
        "round_number_osler": "round-numbers",
        "lineage_graveyard": "rug-dev-graveyard",
        "launch_bundle_screen": "launch-bundle",
        "smart_money_shadow": "smart-money-copy",
        "pulse_veto": "gap-regularity",
        "pulse_veto_dex": "gap-regularity",
    }

    if results_dir.exists():
        for path in sorted(results_dir.glob("*.json")):
            data = _load_json(path)
            mid = data.get("method")
            st = status.get(mid) or {}
            name = st.get("display_name") or mid
            ret = _num(data.get("total_return_pct"))
            bh_ret = _num(data.get("baseline_return_pct"))
            eq_last = st.get("equity")
            n_closed = int(st.get("closed") or 0)
            n_open = int(st.get("open_trades") or 0)
            n_tr = int(_num(data.get("trade_count")) or n_closed or 0)
            untouched = (n_closed == 0 and n_open == 0
                         and (eq_last is None or abs(eq_last - 1000) < 1e-6)
                         and (ret is None or abs(ret) < 1e-9))
            if untouched:
                continue
            end_usd = eq_last if eq_last is not None else (_usd_from_return(ret) if ret is not None else None)
            if end_usd is None:
                continue
            ec = data.get("equity_curve") or {}
            raw_s = ec.get("strategy") if isinstance(ec, dict) else None
            raw_b = ec.get("baseline") if isinstance(ec, dict) else None
            sd, sv = _curve_pairs(raw_s)
            bd, bv = _curve_pairs(raw_b)
            mtrades = [r for r in paper_rows_raw if r.get("method") == mid]
            # start of the $1,000 book
            start_t = None
            if isinstance(data.get("test_window"), dict):
                start_t = data["test_window"].get("start")
            if not start_t:
                start_t = (mtrades[0].get("entry_time") if mtrades else (sd[0] if sd else data.get("last_run")))
            points = [{"date": start_t, "equity": 1000.0, "kind": "start"}]
            running = 1000.0
            method_trade_rows = []
            for r in mtrades:
                status_t = (r.get("status") or "").lower()
                net = _num(r.get("pnl"))
                gross = _num(r.get("gross_pnl"))
                t_exit = r.get("exit_time") or r.get("timestamp")
                t_entry = r.get("entry_time") or r.get("timestamp")
                if status_t == "closed" and net is not None:
                    running = running + net
                    points.append({"date": t_exit or t_entry, "equity": running, "kind": "trade"})
                    method_trade_rows.append({
                        "strategy": name,
                        "method_id": mid,
                        "source": "paper",
                        "variant": "",
                        "asset": r.get("coin") or "",
                        "side": r.get("side") or "",
                        "entry_time": t_entry or "",
                        "exit_time": t_exit or "",
                        "gross_usd": gross,
                        "net_usd_kraken": net,
                        "equity_after": running,
                        "cost_basis": "Kraken-primary PF" if (r.get("segment") or "").lower() == "cex" else "DEX pass/fail",
                    })
                elif status_t == "open":
                    method_trade_rows.append({
                        "strategy": name,
                        "method_id": mid,
                        "source": "paper",
                        "variant": "open",
                        "asset": r.get("coin") or "",
                        "side": r.get("side") or "",
                        "entry_time": t_entry or "",
                        "exit_time": "",
                        "gross_usd": gross,
                        "net_usd_kraken": net,
                        "equity_after": end_usd,
                        "cost_basis": "Kraken-primary PF" if (r.get("segment") or "").lower() == "cex" else "DEX pass/fail",
                    })
            if end_usd is not None and (not points or abs(points[-1]["equity"] - end_usd) > 0.05):
                last_t = (sd[-1] if sd else None) or data.get("last_run") or start_t
                points.append({"date": last_t, "equity": end_usd, "kind": "mark"})
            if n_closed == 0 and n_open:
                chart_note = (
                    "Live paper account, starting at $1,000. The last point is the official mark on an open trade; "
                    "nothing has closed yet. Small sample."
                )
            else:
                chart_note = "Live paper account, starting at $1,000. Dots are actual paper fills or official marks. Small sample."
            rec = {
                "id": mid,
                "name": f"{name} ({(data.get('segment') or st.get('segment') or '').upper()})",
                "family": "paper",
                "source": "paper",
                "variant": data.get("segment") or "",
                "trades": n_tr,
                "open_trades": n_open,
                "small_sample": True,
                "window": "Live paper, from Dec 3, 2026",
                "cost_label": KRAKEN_COST if (data.get("segment") == "cex") else "DEX pass/fail (2%/side floor binds)",
                "return_pct": ret,
                "baseline_pct": bh_ret,
                "end_usd": end_usd,
                "bh_usd": _usd_from_return(bh_ret) if bh_ret is not None else (bv[-1] if bv else None),
                "gross_end_usd": None,
                "note": ("Live forward paper. Small sample. " + (
                    "Blocked for new entries." if (st.get("status") == "Blocked" or (data.get("verdict") or "").upper() == "BLOCKED") else ""
                )).strip(),
                "dates": sd, "strat": sv, "bh": bv, "bh_dates": bd,
                "chart": _chart_from_pairs(
                    sd, sv, bv, points if len(points) >= 2 else None,
                    bh_dates=bd, already_usd=True,
                ),
                "chart_note": chart_note,
                "ledger_id": PAPER_LEDGER.get(mid) or mid.replace("_", "-"),
            }
            rows.append(rec)
            all_trade_rows.extend(method_trade_rows)
            if rec.get("ledger_id"):
                paper_ledger_ids.add(rec["ledger_id"])
                paper_ledger_ids.add(mid)

    # Strip bulky raw series from the payload rows (keep chart only)
    slim = []
    for r in rows:
        if r.get("end_usd") is None:
            continue
        chart = r.get("chart")
        slim.append({
            "id": r["id"],
            "name": r["name"],
            "family": r["family"],
            "source": r["source"],
            "variant": r.get("variant") or "",
            "trades": r.get("trades"),
            "open_trades": r.get("open_trades") or 0,
            "small_sample": bool(r.get("small_sample")),
            "window": r.get("window") or "—",
            "cost_label": r.get("cost_label") or "",
            "return_pct": r.get("return_pct"),
            "baseline_pct": r.get("baseline_pct"),
            "end_usd": r.get("end_usd"),
            "bh_usd": r.get("bh_usd"),
            "gross_end_usd": r.get("gross_end_usd"),
            "kraken_t1_end_usd": r.get("kraken_t1_end_usd"),
            "mean_gross_bps": r.get("mean_gross_bps"),
            "mean_net_bps": r.get("mean_net_bps"),
            "note": (r.get("note") or "").strip(),
            "chart": chart,
            "chart_note": r.get("chart_note") or "",
        })

    slim.sort(key=lambda r: -(r["end_usd"] if r["end_usd"] is not None else -1e18))

    # no $ result: catalog methods with no money row (backtest or paper)
    have = {r["id"] for r in slim}
    have.add("xs-momentum")
    have |= paper_ledger_ids
    for r in slim:
        if r.get("source") == "paper":
            have.add((r.get("id") or "").replace("_", "-"))
            have.add((r.get("id") or "").replace("_dex", "").replace("_", "-"))
    no_result = []
    for m in methods or []:
        mid = m["id"]
        if mid in have or mid in {"xs-momentum-j2k2"}:
            continue
        if any(
            mid == r.get("id")
            or mid.replace("-", "_") == r.get("id")
            or mid in (r.get("id") or "")
            or mid.replace("-", "_") in (r.get("id") or "")
            for r in slim
        ):
            continue
        no_result.append({
            "id": mid,
            "name": m["name"],
            "use": m.get("use") or "",
            "reason": "Filter or research-only; no trade P&L in the results files." if (m.get("use") == "Filter")
            else "No measured trade P&L in the results files yet.",
        })

    backtest_rows = [r for r in slim if r["source"] == "backtest"]
    paper_rows = [r for r in slim if r["source"] == "paper"]
    gross_rows = [r for r in slim if r.get("gross_end_usd") is not None and r.get("end_usd") is not None]

    def bars(rs, value_key, display_prefix="$"):
        out = []
        for r in sorted(rs, key=lambda x: -(x.get(value_key) or 0)):
            v = r.get(value_key)
            if v is None:
                continue
            label = r["name"]
            if r.get("small_sample"):
                label += " (small sample)"
            out.append({
                "label": label,
                "value": round(v, 2),
                "display": f"${v:,.0f}",
                "meta": r.get("window") or "",
            })
        return out

    return {
        "rows": slim,
        "backtest_rows": backtest_rows,
        "paper_rows": paper_rows,
        "no_result": no_result,
        "bars_backtest": bars(backtest_rows, "end_usd"),
        "bars_paper": bars(paper_rows, "end_usd"),
        "gross_vs_net": [
            {
                "name": r["name"] + (" (small sample)" if r.get("small_sample") else ""),
                "net": round(r["end_usd"], 2),
                "gross": round(r["gross_end_usd"], 2),
            }
            for r in sorted(gross_rows, key=lambda x: -(x["end_usd"] or 0))
        ],
        "n_with_money": len(slim),
        "all_trades": all_trade_rows,
    }


def write_all_trades(board: dict, path: Path | None = None) -> Path:
    path = path or (OUT / "all_trades.csv")
    fields = [
        "strategy", "method_id", "source", "variant", "asset", "side",
        "entry_time", "exit_time", "gross_usd", "net_usd_kraken", "equity_after", "cost_basis", "status",
    ]
    rows = board.get("all_trades") or []
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for r in rows:
            out = {k: ("" if r.get(k) is None else r.get(k)) for k in fields}
            # status column (Technician 2026-12-06): open positions have no realized P&L; closed rows do.
            out["status"] = "open" if r.get("variant") == "open" and r.get("source") == "paper" else "closed"
            w.writerow(out)
    return path


def write_data_index(board: dict | None = None, path: Path | None = None) -> Path:
    path = path or (OUT / "DATA-INDEX.md")
    now = datetime.now().strftime("%b %-d, %Y, %-I:%M %p") + f" ({TZ_NAME})"
    n_trades = len((board or {}).get("all_trades") or [])
    n_money = (board or {}).get("n_with_money") or 0
    lines = [
        "# Crypto data index",
        "",
        f"Generated {now}. This is the central list of team data so it is easy to chart later. Paths are under `<brain-root>` unless noted.",
        "",
        "## Dashboard outputs (rebuild with `python3 dashboard/build_data.py`)",
        "",
        "- `dashboard/data.json` — compiled scoreboard: methods, overseer verdicts, backtests, paper fleet, batch 07, cost rules, and the hypothetical-$ board.",
        "- `dashboard/what-works.md` — plain-text ledger of every method.",
        f"- `dashboard/all_trades.csv` — tidy per-trade file ({n_trades:,} rows this run). Columns: strategy, method_id, source (backtest or paper), variant, asset, side, entry_time, exit_time, gross_usd, net_usd_kraken, equity_after, cost_basis, status (`open` = paper position still open, gross/net blank and not counted in P&L; `closed` = realized trade; filter on status before counting or averaging). Rebuilt every run from holdout trades of each test's primary variant and from the paper-fleet strategy book. Full variant trees stay in the export folders below.",
        f"- `dashboard/DATA-INDEX.md` — this file.",
        "- `dashboard/page_template.tsx` and `dashboard/make_page.py` — rebuild the Scoreboard Page from `data.json`.",
        "",
        "## Hypothetical $ board",
        "",
        f"- {n_money} methods currently have a measured dollar result in `data.json` under `money`.",
        "- Account paths start at $1,000. Batch 07 figures are at the Kraken-primary cost. Some earlier tests still use their original 0.70% floor path; that is labelled. A Kraken T1 ending $ is included when the results file reports it, without inventing a new path.",
        "",
        "## Cost rules",
        "",
        "- `backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md` — CEX pass/fail (Kraken Pro 0.80%/side + measured spread/slippage, 0.70% RT floor, 2x hurdle at least 3.20% RT).",
        "- `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` — DEX measured components, 2%/side floor.",
        "- `backtests/COST-RULE-2026-12-03-2220.md` — superseded CEX line; kept as a reference.",
        "- `backtests/_shared/cost_model.json` and `spread_log.csv` — measured book snapshots.",
        "- `backtests/PREREG-LOG.md` — frozen plan and amendment hashes.",
        "",
        "## Paper fleet",
        "",
        "- `backtests/paper-fleet/results/*.json` — one file per method: returns, equity curve, verdict, blocked reasons.",
        "- `backtests/paper-fleet/trades.csv` — live paper fills (strategy and control books).",
        "- `backtests/paper-fleet/state/fleet_state.json` — open positions and cash by cost profile.",
        "- `backtests/paper-fleet/rescore/` — old vs new cost-rule marks for trades that were open at the Kraken amendment.",
        "- `backtests/paper-fleet/dex_cost_model.json` and `data/dex_cost_measurements.csv` — DEX cost components.",
        "- `backtests/paper-fleet/runs.csv`, `logs/` — run times. The loop is hourly at :12 (`fleet_loop.sh`).",
        "- `backtests/paper-fleet/archive/` — frozen copies from before later amendments. Do not mix with the live book.",
        "",
        "## Backtests",
        "",
        "- Each folder `backtests/2026-12-03-<test>/` holds `results.json` / `results.md`, and often `exports/` (trade lists, equity curves, gates).",
        "- Batch 07 holdout trades: `backtests/2026-12-03-b07-<name>/exports/trades_all_variants.csv` (variant, segment, entry/exit, gross_bps, net_bps_PF). Weekly tests use `exports/weeks_*.csv`.",
        "- Batch 07 summary: `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md`.",
        "- Filter tests (no dollar path): `2026-12-03-launch-bundle-screen`, `2026-12-03-rug-deployer-graveyard`.",
        "",
        "## Quote logger and history archive",
        "",
        "- Live logger process and notes: `<workspace>/backup-pulse-logger/` (started 22:44 MST Dec 3, 2026; venues added 23:23 MST).",
        "- **Known holes:** Dec 4 VM pauses and Dec 4 21:26:51 to Dec 5 14:06:54 MST (box replaced); not backfilled; see GAP-DISCLOSURE-2026-12-04.md. Do not chart or average quotes across these holes without showing the gap.",
        "- **Data gap (2026-12-06 18:31 MST, Lead Technician, SA-02(b)):** Dec 5 box-replacement outage: L1 longest gap 892 minutes on UTC day 2026-12-05; spread and depth loggers down about 42.5 hours, 2026-12-04 23:16 MST to 2026-12-06 17:46 MST (INCIDENTS.csv row 452). Dec 6 host VM stalls: 263 stalls from 2026-12-05 14:06 MST to 2026-12-06 14:58 MST (snapshot pauses and memory balloon). Coverage at 18:28 MST from ops/cr9/COVERAGE.md (UTC days): 2026-12-05 L1 31.67 percent and depth10 30.83 percent; 2026-12-06 L1 81.46 percent and depth10 80.56 percent; 2026-12-07 (in progress) L1 6.18 percent and depth10 6.04 percent; qualifying days so far L1 0 and depth10 0. Live numbers: `ops/cr9/COVERAGE.md`. Not backfilled. Do not chart or average across these holes without showing the gap.",
        "- Quote files: `raw/quotes/<venue>/YYYY-MM-DD.csv.gz` (coinbase, kraken, binanceus, gemini, bitstamp, okxus).",
        "- `raw/quotes/GAP-DISCLOSURE-2026-12-04.md` — disclosed holes in the quote logs.",
        "- History archive: `raw/history/` (`coinbase`, `kraken`, `alternative_me`, `manifest.json`, `fetch_history.py`). Coin Metrics files that used to live in `raw/history/coinmetrics/` were quarantined under Lead Brain ruling R3 on 2026-12-04 to `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/history/coinmetrics/` (see that folder's MANIFEST.md). Also quarantined the same day: `raw/coinmetrics-vintages/` and `raw/research/daily/2026-12-04/coinmetrics-btc-eth.json`.",
        "",
        "## Research, reviews, and preregs",
        "",
        "- Research notes: `raw/research/` (including `backup-pulse-scaled/` preregs and venue amendments).",
        "- Overseer reviews: `raw/reviews/overseer-1/`, `overseer-2/`, `overseer-3/`.",
        "- Veto and filter preregs: `backtests/preregs/`.",
        "- Venue and fee notes: `references/`.",
        "- Written decisions: `decisions/`.",
        "",
        "Do not invent figures. If a path or a cost is missing from these files, it is not on the scoreboard.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
