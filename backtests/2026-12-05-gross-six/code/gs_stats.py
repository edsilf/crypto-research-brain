"""GROSS-SIX statistics (PREREG section 6). Plain functions on per-trade rows and daily equity points; DSR is the locked round-2 dsr
(r2_stats_copy.py, byte-identical copy of round2-2026-12/code/stats.py)."""
import math
from collections import defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd
import gs_common as GC
from r2_stats_copy import dsr as r2_dsr
DEN = ZoneInfo("America/Denver")
COLS = ["book", "strategy", "row", "block", "coin", "side", "entry_t", "exit_t", "entry_utc", "exit_utc", "entry_px", "exit_px", "notional", "eq_entry",
        "gross_usd", "cost_usd", "net_usd", "gross_ret", "net_ret", "gross_ret_on_eq", "net_ret_on_eq", "reason", "scored"]

def trades_df(rows):
    d = pd.DataFrame(rows)
    if not len(d): return pd.DataFrame(columns=COLS)
    d["strategy"] = [b[:-3] if str(b).endswith("-SP") else b for b in d.book]
    d["gross_ret"] = d.gross_usd / d.notional; d["net_ret"] = d.net_usd / d.notional
    d["gross_ret_on_eq"] = d.gross_usd / d.eq_entry; d["net_ret_on_eq"] = d.net_usd / d.eq_entry
    d["entry_utc"] = [GC.iso_utc(t) if t is not None and t == t else None for t in d.entry_t]
    d["exit_utc"] = [GC.iso_utc(t) if t is not None and t == t else None for t in d.exit_t]
    extra = [c for c in d.columns if c not in COLS]
    return d[COLS + extra]

def tstat(x):
    x = np.asarray(x, float)
    if len(x) < 3: return None
    sd = x.std(ddof=1)
    return float(x.mean() / (sd / math.sqrt(len(x)))) if sd > 0 else None

def equity_stats(daily):
    a = np.array([e for _, e in daily], float)
    if len(a) < 2: return dict(total_return=None, equity_end=None, max_dd=None, sharpe=None, daily_rets=np.array([]))
    pk = np.maximum.accumulate(a); r = a[1:] / a[:-1] - 1; sd = r.std(ddof=1) if len(r) > 2 else 0.0
    return dict(total_return=float(a[-1] / a[0] - 1), equity_end=float(a[-1]), max_dd=float(((a - pk) / pk).min()),
                sharpe=(float(r.mean() / sd * math.sqrt(365)) if sd > 0 else None), daily_rets=r)

def signflip_p(x, B, seed, two_sided=False):
    """sign-flip permutation p for mean(x) > 0 (one-sided) or |mean| (two-sided); p = (1 + #{perm >= obs}) / (1 + B). None if n < 3."""
    x = np.asarray(x, float); n = len(x)
    if n < 3: return None
    rng = np.random.default_rng(seed); obs = x.mean(); hits = 0; done = 0
    while done < B:
        k = min(2000, B - done); s = rng.choice(np.array([-1.0, 1.0]), size=(k, n)); m = (s * x).mean(axis=1)
        hits += int((np.abs(m) >= abs(obs) - 1e-15).sum()) if two_sided else int((m >= obs - 1e-15).sum()); done += k
    return (1 + hits) / (1 + B)

def book_stats(trades, daily, book, row, block, B=10000):
    d = trades[trades.scored.astype(bool)] if len(trades) else trades; n = int(len(d)); es = equity_stats(daily)
    x = d.net_ret_on_eq.values if n else np.array([]); g = d.gross_ret_on_eq.values if n else np.array([])
    out = dict(book=book, row=row, block=block, trades=n, wins=int((d.net_usd > 0).sum()) if n else 0,
               win_rate=(float((d.net_usd > 0).mean()) if n else None), total_return=es["total_return"], equity_end=es["equity_end"],
               max_dd=es["max_dd"], sharpe=es["sharpe"], net_usd=float(d.net_usd.sum()) if n else 0.0, gross_usd=float(d.gross_usd.sum()) if n else 0.0,
               cost_usd=float(d.cost_usd.sum()) if n else 0.0, mean_net_ret_on_eq=(float(x.mean()) if n else None), t=tstat(x),
               mean_gross_ret_on_eq=(float(g.mean()) if n else None), t_gross=tstat(g),
               mean_net_ret=(float(d.net_ret.mean()) if n else None), mean_gross_ret=(float(d.gross_ret.mean()) if n else None),
               t_net_on_notional=tstat(d.net_ret.values) if n else None, excluded_gap_overlap=int(len(trades) - n) if len(trades) else 0,
               insufficient_sample=(n < 100))
    out["signflip_p"] = signflip_p(x, B, GC.seed_of(f"gs|signflip|{book}|{row}|{block}")) if n >= 3 else None
    return out, es["daily_rets"]

def month_pnl(daily):
    bk = defaultdict(float)
    for (t0, e0), (t1, e1) in zip(daily, daily[1:]):
        dt = datetime.fromtimestamp(t1 - 1, DEN); bk[(dt.year, dt.month)] += e1 - e0
    return bk

def paired_vs(x_daily, c_daily, tag, B=10000):
    """strategy minus control: delta net USD (end equity difference), monthly P&L differences, two-sided paired sign-flip p, bootstrap 95% CI."""
    if x_daily is None or c_daily is None: return dict(status="not measured")
    mx, mc = month_pnl(x_daily), month_pnl(c_daily); keys = sorted(set(mx) | set(mc)); d = np.array([mx.get(k, 0.0) - mc.get(k, 0.0) for k in keys])
    if len(d) < 3: return dict(status="not measured", why="fewer than 3 months")
    r = np.random.default_rng(GC.seed_of("gs|boot|" + tag)); boots = d[r.integers(0, len(d), size=(B, len(d)))].sum(axis=1); lo, hi = np.percentile(boots, [2.5, 97.5])
    return dict(status="measured", delta_end_equity_usd=float(x_daily[-1][1] - c_daily[-1][1]), sum_monthly_diff_usd=float(d.sum()), n_months=int(len(d)),
                paired_sign_p_two_sided=signflip_p(d, B, GC.seed_of("gs|sign|" + tag), two_sided=True), boot_ci95_sum_usd=[float(lo), float(hi)])

def dsr_block(series_by_book, n_cum):
    """series_by_book: book -> daily returns (Kraken taker). var_sr across the books; DSR at N = n_cum for each."""
    srs = {k: (float(np.mean(v) / np.std(v, ddof=1)) if len(v) > 2 and np.std(v, ddof=1) > 0 else 0.0) for k, v in series_by_book.items()}
    var_sr = float(np.var(list(srs.values()), ddof=1)) if len(srs) > 1 else 0.0
    return dict(var_sr=var_sr, n=n_cum, per={k: r2_dsr(v, n_cum, var_sr) for k, v in series_by_book.items()})

def edge_bar(stA, stB):
    """information only (PREREG sec 1): n >= 100 and t > 3 on Block A, t > 3 on Block B, Kraken taker row."""
    if stA is None or stB is None: return dict(met=None, note="not measured")
    a_ok = stA["trades"] >= 100 and stA["t"] is not None and stA["t"] > 3; b_ok = stB["t"] is not None and stB["t"] > 3
    return dict(met=bool(a_ok and b_ok), blockA_n=stA["trades"], blockA_t=stA["t"], blockB_n=stB["trades"], blockB_t=stB["t"],
                note="information only; not a gate (descriptive study)")

def n_cum_from_log(text, floor):
    import re
    found = [int(x) for x in re.findall(r"N_CUM\s*=?\s*(\d+)", text)]
    return max([floor] + found), (max(found) if found else None)
