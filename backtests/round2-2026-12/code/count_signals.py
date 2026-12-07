"""Round 2 APPENDIX A support: TRAIN-block signal counts and the 245-trade power flag. SIGNALS ONLY.
Reads prices only to evaluate entry conditions (flags, swings, bursts, limit-order touches). It does NOT compute any return, P&L, stop/target outcome,
t-stat or any other outcome statistic. HOLDOUT signals are NOT counted (the holdout is not inspected before its single run).
Run only after the master prereg is hashed. Writes COUNTS-train.tsv and prints a summary."""
import sys, time, json
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C, signals as S
OUT = Path(__file__).resolve().parent.parent
WARM = {"W": {"4h": 128, "1d": 128, "1w": 64}, "F": {"4h": 40, "1d": 40, "1w": 40}, "P": {"4h": 43, "1d": 31}}
SLOTS = 5

def spaced(entries, tf):
    """UPPER: per coin, entries spaced >= cooldown+1 native bars (min possible hold 1 bar), no cap."""
    out = []; last = {}
    for e in sorted(entries, key=lambda x: (x["t"], x["coin"])):
        if e["coin"] in last and e["t"] - last[e["coin"]] < (C.COOLDOWN[tf] + 1) * C.BAR[tf]: continue
        last[e["coin"]] = e["t"]; out.append(e)
    return out

def capped(entries, tf):
    """LOWER (approximate): global cap 5, one per coin, cooldown after exit, every position assumed to run to its full hold (outcome-free)."""
    open_ = {}; cool = {}; n = 0
    for e in sorted(entries, key=lambda x: (x["t"], x.get("t0", x["t"]), x["coin"])):
        for k in [k for k, v in open_.items() if v <= e["t"]]: cool[k] = open_.pop(k) + C.COOLDOWN[tf] * C.BAR[tf]
        if e["coin"] in open_ or len(open_) >= SLOTS or e["t"] < cool.get(e["coin"], 0): continue
        open_[e["coin"]] = e["t"] + e["hold"] * C.BAR[tf]; n += 1
    return n

def W_entries(tf):
    ent = []; raw_flags = 0; long_flags = 0
    for coin in C.COINS:
        df = C.native(coin, tf); c = df.c.values
        elig = C.eligible_from(df, WARM["W"][tf], tf); ok = set(C.block_slice(df, elig, "train"))
        pos, lg = S.phi_flags(c, tf)
        for p, l in zip(pos, lg):
            if p in ok:
                raw_flags += 1
                if l: long_flags += 1; ent.append(dict(coin=coin, t=int(df.index[p] + C.BAR[tf]), hold=C.MAXHOLD[tf]))
    return ent, dict(flags=raw_flags, long_flags=long_flags)

def P_entries(tf):
    ent = []; bursts = 0; buys = 0
    for coin in C.COINS:
        df = C.native(coin, tf)
        elig = C.eligible_from(df, WARM["P"][tf], tf); ok = set(C.block_slice(df, elig, "train"))
        b, buy = S.pulse(df.o.values, df.h.values, df.l.values, df.c.values, df.v.values, tf)
        bursts += sum(1 for p in np.flatnonzero(b) if p in ok)
        pos = S.decluster(np.flatnonzero(buy), S.PULSE_GAP[tf])
        for p in pos:
            if p in ok: buys += 1; ent.append(dict(coin=coin, t=int(df.index[p] + C.BAR[tf]), hold=C.MAXHOLD[tf]))
    return ent, dict(bursts=bursts, pulse_buys_declustered=buys)

def F_entries(tf):
    ent = []; legs = 0; elig_legs = 0; orders = 0
    for coin in C.COINS:
        df = C.native(coin, tf); o, h, l, c = (df[k].values for k in "ohlc")
        assert not np.isnan(c).any(), (coin, tf)
        atr = C.atr_wilder(h, l, c, 14)
        elig = C.eligible_from(df, WARM["F"][tf], tf); ok = set(C.block_slice(df, elig, "train"))
        hr = C.load_raw("1h", coin); hts = hr.ts.values; hl = hr.l.values; hh = hr.h.values
        for conf, ia, A, ib, B in S.zigzag_up_setups(h, l, atr):
            if conf not in ok or ia < elig: continue
            legs += 1
            leg = B - A
            if leg <= 0: continue
            L = B - S.FIB_R * leg; Sx = B - S.FIB_STOP_R * leg
            if (l[ib + 1:conf + 1] <= L).any(): continue            # level already crossed before confirmation
            elig_legs += 1
            D = max(ib - ia, 1); close_t = int(df.index[conf] + C.BAR[tf]); exp_t = close_t + max(3, 3 * D) * C.BAR[tf]
            i0 = np.searchsorted(hts, close_t); i1 = np.searchsorted(hts, exp_t)
            if i1 <= i0: continue
            lo = hl[i0:i1]; hi = hh[i0:i1]
            f = np.flatnonzero(lo <= L); f = f[0] if len(f) else None
            if f is None: continue
            cx = np.flatnonzero((hi > B) | (lo <= Sx)); cx = cx[0] if len(cx) else None
            if cx is not None and cx < f: continue                 # cancelled before the fill bar
            orders += 1
            fill_t = int(hts[i0 + f])
            if fill_t >= C.TRAIN_END_EXCL: continue
            ent.append(dict(coin=coin, t=fill_t, t0=close_t, hold=min(3 * D, C.MAXHOLD[tf])))
    return ent, dict(confirmed_up_legs_eligible=legs, setups_not_crossed=elig_legs, filled_orders_before_cancel=orders)

def veto_estimate():
    """P-veto power estimate: reads ONLY columns sym and entry_mst of the existing S1 trade list (no return column)."""
    f = C.SNAP.parent.parent / "lookback-2026/five-year/outputs/S1_combined_pf_trades.csv"
    s1 = pd.read_csv(f, usecols=["sym", "entry_mst"])
    loc = pd.to_datetime(s1.entry_mst.str.replace(r" (MST|MDT)$", "", regex=True)).dt.tz_localize("America/Denver", ambiguous="NaT", nonexistent="shift_forward")
    s1["t"] = (loc.dt.tz_convert("UTC") - pd.Timestamp("1970-01-01", tz="UTC")) // pd.Timedelta(seconds=1)
    s1 = s1.dropna(subset=["t"]); s1 = s1[(s1.t >= C.TRAIN_START) & (s1.t < C.TRAIN_END_EXCL)]
    n = 0; veto = 0; cache = {}
    for sym, t in zip(s1.sym, s1.t):
        n += 1
        if sym not in cache:
            df = C.native(sym, "4h"); b, _ = S.pulse(df.o.values, df.h.values, df.l.values, df.c.values, df.v.values, "4h"); cache[sym] = (df.index.values, b)
        ts, b = cache[sym]; p = np.searchsorted(ts, t - C.BAR["4h"], side="right") - 1
        if p >= 0 and b[max(p - 2, 0):p + 1].any(): veto += 1
    return dict(s1_train_entries_in_existing_list=n, would_be_vetoed=veto)


def s1_signal_veto_estimate():
    """Amendment 1 power estimate: S1 ENTRY SIGNALS (conditions only; no exits, no returns) on TRAIN, and how many the veto rule would remove.
    S1 entry logic mirrors lookback.py s1_signals (300-bar linear EMA/ATR weights, Donchian 48). UPPER = every signal bar; LOWER = per coin spacing >= 48 h."""
    N, DON = 300, 48
    k = 2 / 101; w = np.zeros(N); w[:100] = 1 / 100
    for j in range(100, N): w *= (1 - k); w[j] += k
    wa = np.zeros(N - 1); wa[:14] = 1 / 14
    for j in range(14, N - 1): wa *= 13 / 14; wa[j] += 1 / 14
    from numpy.lib.stride_tricks import sliding_window_view as swv
    tot_up = tot_lo = v_up = v_lo = 0; per = {}
    for coin in C.COINS:
        d = C.load_raw("1h", coin); ts = d.ts.values.astype(np.int64); h, l, c = d.h.values, d.l.values, d.c.values
        assert (np.diff(ts) == 3600).all(), coin
        tr = np.maximum(h[1:] - l[1:], np.maximum(np.abs(h[1:] - c[:-1]), np.abs(l[1:] - c[:-1])))
        if len(ts) < N + 1: continue
        cw = swv(c, N); i0 = N - 1; E = cw @ w                      # EMA at bar i = i0 + row
        A = swv(tr, N - 1) @ wa                                    # tr[i-N+1 : i] (N-1 values) ends at bar i
        idx = np.arange(i0, len(ts) - 1); e = E[:len(idx)]; a = A[:len(idx)]
        hi = swv(h, DON)[:-1]; lo = swv(l, DON)[:-1]                # window ending at bar i-1 ...
        hmax = np.full(len(ts), np.nan); lmin = np.full(len(ts), np.nan)
        hmax[DON:] = hi.max(axis=1); lmin[DON:] = lo.min(axis=1)    # hmax[i] = max(h[i-DON:i])
        long_ = (c[idx] > hmax[idx]) & (c[idx] > e); short_ = (c[idx] < lmin[idx]) & (c[idx] < e)
        sig = (long_ | short_) & (a > 0)
        fill = ts[idx] + 3600; fill = fill[sig]
        fill = fill[(fill >= C.TRAIN_START) & (fill < C.TRAIN_END_EXCL)]
        df4 = C.native(coin, "4h"); b4, _ = S.pulse(df4.o.values, df4.h.values, df4.l.values, df4.c.values, df4.v.values, "4h"); t4 = df4.index.values
        def vetoed(T):
            p = np.searchsorted(t4, T - C.BAR["4h"], side="right") - 1
            return p >= 0 and bool(b4[max(p - 2, 0):p + 1].any())
        lo_list = []; last = -10**12
        for T in fill:
            if T - last >= 48 * 3600: lo_list.append(T); last = T
        nu, nl = len(fill), len(lo_list); vu = sum(vetoed(T) for T in fill); vl = sum(vetoed(T) for T in lo_list)
        per[coin] = dict(signals_upper=nu, signals_lower_48h=nl, vetoed_upper=int(vu), vetoed_lower=int(vl))
        tot_up += nu; tot_lo += nl; v_up += vu; v_lo += vl
    return dict(s1_signals_upper=tot_up, s1_signals_lower_48h=tot_lo, would_be_vetoed_upper=int(v_up), would_be_vetoed_lower=int(v_lo), per_coin=per,
                note="approximate: BURST history available only after 43 4h bars; coins' S1 eligibility = 300 bars; no exit or return used")

def run():
    rows = []; timing = {}
    for name, fn in (("W", W_entries), ("F", F_entries), ("P", P_entries)):
        for tf in (("4h", "1d", "1w") if name != "P" else ("4h", "1d")):
            t0 = time.perf_counter(); ent, info = fn(tf); dt = time.perf_counter() - t0
            up = spaced(ent, tf); lo = capped(ent, tf)
            rows.append(dict(variant=f"{name}-{tf}", raw_entries=len(ent), UPPER=len(up), LOWER_approx=lo, **info,
                             flag=("UNDERPOWERED-CONFIRMED" if len(up) < 245 else ("AT-RISK" if lo < 245 else "ok")),
                             expected_holdout_upper=round(0.408 * len(up), 1), expected_holdout_lower=round(0.408 * lo, 1), seconds=round(dt, 1)))
            pd.DataFrame(ent).to_csv(OUT / f"COUNTS-train-entries-{name}-{tf}.csv", index=False)
            print(rows[-1], flush=True)
    t0 = time.perf_counter(); v = s1_signal_veto_estimate(); v["seconds"] = round(time.perf_counter() - t0, 1); print("P-veto", {k: x for k, x in v.items() if k != "per_coin"})
    pd.DataFrame(rows).to_csv(OUT / "COUNTS-train.tsv", sep="\t", index=False); json.dump(v, open(OUT / "COUNTS-train-veto.json", "w"), indent=1)

if __name__ == "__main__": run()
