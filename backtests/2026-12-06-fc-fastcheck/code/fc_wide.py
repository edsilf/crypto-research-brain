"""FUNDING-CARRY amendment FC-2 (wider history and coins) on Binance Vision public data (amendment FC-1, the Owner’s 00:58 MST rule change; DATA ONLY).
New units BTC-BN, ETH-BN, TOP25-BN x the LOCKED rules FC-SIGN / FC-BE30 / FC-BE15 (fc_engine.py unchanged; same thresholds, hysteresis,
fills, margin exit, costs, rows). Additions fixed by the amendment before any statistic: point-in-time TOP25 membership (entry only while a
member; a held pair exits only by the locked rule), the spot/perp mismatch guard on entry (|perp open / spot open - 1| <= 5% at the fill bar),
the equal-weight active-set book for TOP25, and the effective-N measures (reported, not gates). No outcome statistic is computed at import."""
import io, csv, json, math, zipfile
from pathlib import Path
import numpy as np, pandas as pd
import sf_params as P, sf_data as SD, sf_stats as SS, fc_engine as FC
import stats as ST
H, D = P.H, P.D
BN = P.SET_DIR / "data-binance"
FW_START_BN = 1577923200          # 2020-01-02 00:00 UTC: first UTC midnight after the first Binance USDT-M settlement (BTCUSDT/ETHUSDT 2020-01-01 00:00 UTC)
END_EXCL_BN = 1796083200          # 2026-12-01 00:00 UTC: last complete Binance Vision monthly funding archive (2026-11); no Dec 2026 file at fetch
BLOCK_A_BN = (P.SPLIT - FW_START_BN) / D; BLOCK_B_BN = (END_EXCL_BN - P.SPLIT) / D
POWER_N_BN = int(math.ceil(100 * BLOCK_A_BN / BLOCK_B_BN))        # = 138
TOPN = 25; LIQ_DAYS = 30; MISMATCH = 0.05; NEFF_GAP = 7 * D
UNITS_W = ("BTC-BN", "ETH-BN", "TOP25-BN")
FAMILY_W = [f"{r}|{u}" for r in FC.RULES for u in UNITS_W]
assert len(FAMILY_W) == 9 and POWER_N_BN == 138
WARM = 8 * D
STABLE = {"USDC", "BUSD", "TUSD", "USDP", "DAI", "FDUSD", "USDE", "PYUSD", "EUR", "GBP", "AEUR", "USD1", "XUSD", "RLUSD", "BFUSD", "FRAX", "LUSD",
          "USTC", "UST", "SUSD", "USDS", "EURI"}

# ---------------- Binance Vision readers (zip archives; headers optional; spot microseconds from 2025) ----------------
def _rows(zpath):
    with zipfile.ZipFile(zpath) as z:
        for n in z.namelist():
            for line in io.TextIOWrapper(z.open(n), encoding="utf-8"):
                r = line.strip().split(",")
                if r and r[0].strip().lstrip("-").isdigit(): yield r

def _ms(x):
    v = int(float(x)); return v // 1000 if v > 10 ** 14 else v      # microseconds -> ms

def load_klines(folder):
    folder = Path(folder); out = []
    for z in sorted(folder.glob("*.zip")):
        for r in _rows(z): out.append((_ms(r[0]) // 1000, float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[7])))
    if not out: return pd.DataFrame(columns=["ts", "o", "h", "l", "c", "qv"])
    df = pd.DataFrame(out, columns=["ts", "o", "h", "l", "c", "qv"]).drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
    df["ts"] = df.ts.astype(np.int64); return df

def load_bn_funding(perp, root=None):
    rows = {}
    for z in sorted((Path(root or BN) / "funding" / perp).glob("*.zip")):
        for r in _rows(z):
            try: v = float(r[2])
            except (ValueError, IndexError): continue
            if v != v: continue
            T = int(round(_ms(r[0]) / 1000.0 / H)) * H; rows[T] = v                    # calc_time carries a few ms of jitter
    T = np.array(sorted(rows), dtype=np.int64); return T, np.array([rows[t] for t in T], float)

def load_universe(root=None):
    """TOP25-monthly.csv -> list of dict(R, rank, perp, spot, mult, vol30)"""
    p = Path(root or BN) / "universe" / "TOP25-monthly.csv"
    return [dict(R=int(r["R"]), rank=int(r["rank"]), perp=r["perp"], spot=r["spot"], mult=float(r["mult"]), vol30=float(r["vol30"])) for r in csv.DictReader(open(p))]

def bn_pair(perp, spot, mult, t0, t1, root=None, fund=None):
    root = Path(root or BN)
    s = load_klines(root / "spot-1h" / spot); f = load_klines(root / "um-1h" / perp)
    if len(f): f[["o", "h", "l", "c"]] = f[["o", "h", "l", "c"]] / mult
    lo = int(max(t0, (min(s.ts.min(), f.ts.min()) if len(s) and len(f) else t0) // H * H))
    G = np.arange(lo, t1, H, dtype=np.int64)
    sg = SD.on_grid(s, G); fg = SD.on_grid(f, G)
    T, r = fund if fund is not None else load_bn_funding(perp, root)
    return FC.Pair(perp, G, sg["o"], sg["h"], sg["l"], sg["c"], fg["o"], fg["h"], fg["l"], fg["c"], T, r)

# ---------------- membership, entry permission, masks ----------------
def month_start(t):
    d = pd.Timestamp(int(t), unit="s", tz="UTC"); return int(pd.Timestamp(year=d.year, month=d.month, day=1, tz="UTC").timestamp())

_MD_CACHE = {}
def member_days(universe, perp, days):
    """bool per decision day: perp is in the TOP25 of the rebalance month containing the day.
    CROSS-CHECK runtime only (no design change): cache by (perp, day range, membership set) so the 1,000-draw control loop
    does not rebuild the same pandas month-starts for every draw. Values are bit-identical to the uncached loop."""
    days = np.asarray(days, np.int64)
    Rs = frozenset(u["R"] for u in universe if u["perp"] == perp)
    key = (perp, int(days[0]) if len(days) else 0, int(days[-1]) if len(days) else 0, int(len(days)), Rs)
    hit = _MD_CACHE.get(key)
    if hit is None:
        hit = np.array([month_start(int(d)) in Rs for d in days], bool)
        _MD_CACHE[key] = hit
    return hit

def basis_ok(pair, days):
    """entry permission: spot and perp opens both present at the fill bar (decision + 1 h) and |perp/spot - 1| <= 5%"""
    out = np.zeros(len(days), bool)
    for k, d in enumerate(days):
        i = pair.gi(int(d) + H)
        if 0 <= i < len(pair.G):
            so, fo = pair.so[i], pair.fo[i]
            out[k] = bool(so == so and fo == fo and so > 0 and abs(fo / so - 1.0) <= MISMATCH)
    return out

def rule_mask_m(pair, days, rule, rt_pf_total, allow):
    """the LOCKED FC rule (fc_engine.rule_mask: enter above threshold, exit when APR7 <= 0, -1 when coverage fails) with one addition:
    a NEW entry also needs allow[k]. A held pair is never closed by allow (exits only by the locked rule). With allow all True this equals
    fc_engine.rule_mask exactly (self-test). Flat days without permission are -1 (outside the eligible set for controls)."""
    thr = 0.0 if rule == "FC-SIGN" else rt_pf_total * 365.0 / FC.MIN_HOLD_BE[rule]
    st = np.zeros(len(days), np.int8); cur = 0
    for k, d in enumerate(days):
        a = pair.apr7(int(d))
        if a is None: st[k] = -1; cur = 0; continue
        if cur == 0:
            if not allow[k]: st[k] = -1; continue
            if (a > thr) if rule == "FC-SIGN" else (a >= thr): cur = 1
        elif a <= 0: cur = 0
        st[k] = cur
    return st

def coins_of_w(u, universe):
    if u == "BTC-BN": return ["BTCUSDT"]
    if u == "ETH-BN": return ["ETHUSDT"]
    return sorted({x["perp"] for x in universe})

def allow_for(u, pair, days, universe):
    ok = basis_ok(pair, days)
    return ok & member_days(universe, pair.coin, days) if u == "TOP25-BN" else ok

def base_masks(v, pairs, meas, a, b, universe):
    rule, u = v.split("|"); days = FC.decision_days(a, b); mm = {}
    for c in coins_of_w(u, universe):
        if c not in pairs: continue
        pr = pairs[c]; mm[c] = rule_mask_m(pr, days, rule, sum(FC.rt_legs("PF", meas[c])), allow_for(u, pr, days, universe))
    return mm

# ---------------- variant run (same trade engine, rows and costs as the locked units) ----------------
ROWS = ("PF", "PF_2X", "KRF", "BUS", "GROSS")
def run_variant_w(v, pairs, meas, a, b, bus, universe, masks=None):
    import fc_pipeline as FP_
    rule, u = v.split("|"); days = FC.decision_days(a, b); out = dict(trades=[], censored=[], skips={}, daily={}, masks={})
    mm = masks if masks is not None else base_masks(v, pairs, meas, a, b, universe)
    rets = {row: [] for row in ROWS}; act = []
    for c in coins_of_w(u, universe):
        if c not in pairs or c not in mm: continue
        pr = pairs[c]; m = mm[c]; out["masks"][c] = m
        res = FC.simulate(pr, days, m, ROWS, meas[c], b, bus_pct=bus)
        for t in res["trades"]: t["unit_coin"] = c
        out["trades"] += res["trades"]; out["censored"] += res["censored"]
        for k, n in res["skips"].items(): out["skips"][k] = out["skips"].get(k, 0) + n
        held = np.zeros(len(days), bool)
        for t in res["trades"] + [dict(entry_ts=x["entry_ts"], exit_ts=b) for x in res["censored"]]:
            held |= (days >= t["entry_ts"]) & (days < t["exit_ts"])
        mem = member_days(universe, c, days) if u == "TOP25-BN" else np.ones(len(days), bool)
        act.append(mem | held)
        rts = {row: (FC.rt_legs(row, meas[c], bus) or (0.0, 0.0)) for row in ROWS}
        eqr = FP_.mtm_daily_rows(pr, res["trades"], days, rts)
        for row in ROWS: rets[row].append(np.diff(eqr[row]) / eqr[row][:-1])
    A = np.column_stack(act) if act else np.zeros((len(days), 0), bool)
    for row in ROWS:
        if not rets[row]: out["daily"][row] = 1000.0 * np.ones(len(days) + 1); continue
        Rm = np.column_stack(rets[row]); n_act = A.sum(axis=1)
        R = np.where(n_act > 0, (Rm * A).sum(axis=1) / np.maximum(n_act, 1), 0.0)       # equal weight over the day's active set
        out["daily"][row] = 1000.0 * np.concatenate([[1.0], np.cumprod(1 + R)])
    out["n_active_mean"] = float(A.sum(axis=1).mean()) if A.size else 0.0
    return out

# ---------------- effective N ----------------
def neff_cluster(intervals, gap=NEFF_GAP):
    """count-only effective N: trades (or rule runs) pooled across the unit's coins, linked when one starts within `gap` of the running
    cluster's latest end (overlap across coins, or back-to-back runs on one coin); N_eff = number of clusters."""
    n = 0; end = None
    for s, e in sorted(intervals):
        if end is None or s > end + gap: n += 1; end = e
        else: end = max(end, e)
    return n

def neff_weeks(starts): return len({int(s) // (7 * D) for s in starts})

def deff_funding(pairs, coins, a, b, k_bar):
    """run-time only (funding-level statistic): Kish design effect 1 + (k_bar - 1) x rho_bar, rho_bar = mean pairwise Pearson correlation of
    daily funding sums across the unit's coins over [a, b) on days both coins have settlements (pairs with >= 60 common days)."""
    days = FC.decision_days(a, b); M = {}
    for c in coins:
        if c not in pairs: continue
        p = pairs[c]; v = np.full(len(days), np.nan)
        for k, d in enumerate(days):
            i0 = np.searchsorted(p.T, d, side="right"); i1 = np.searchsorted(p.T, d + D, side="right")
            if i1 > i0: v[k] = float(p.r[i0:i1].sum())
        M[c] = v
    cs = list(M); rs = []
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            x, y = M[cs[i]], M[cs[j]]; ok = ~np.isnan(x) & ~np.isnan(y)
            if ok.sum() >= 60 and x[ok].std() > 0 and y[ok].std() > 0: rs.append(float(np.corrcoef(x[ok], y[ok])[0, 1]))
    rho = float(np.mean(rs)) if rs else None
    return dict(rho_bar=rho, n_pairs=len(rs), k_bar=k_bar, deff=(1 + (k_bar - 1) * rho) if (rho is not None and k_bar >= 1) else None)

def nw_t(daily_ret, lag):
    """Newey-West (Bartlett) t of the mean daily book return, lag = ceil(mean holding days)"""
    x = np.asarray(daily_ret, float); n = len(x)
    if n < 10 or lag < 0: return None
    m = x.mean(); e = x - m; s = (e @ e) / n
    for L in range(1, min(lag, n - 1) + 1): s += 2 * (1 - L / (lag + 1)) * (e[L:] @ e[:-L]) / n
    return float(m / math.sqrt(s / n)) if s > 0 else None

def neff_from_trades(trades):
    iv = [(int(t["entry_ts"]), int(t["exit_ts"])) for t in trades]
    return dict(n=len(iv), neff_cluster=neff_cluster(iv), neff_weeks=neff_weeks([s for s, _ in iv]))

def neff_from_masks(masks, days):
    """Appendix counts: rule runs (entry day .. exit day) per coin, pooled -> n runs, N_eff (cluster), distinct entry weeks"""
    import fc_pipeline as FP_
    iv = []
    for c, m in masks.items():
        for s, e in FP_.runs_of(m): iv.append((int(days[s]), int(days[e]) if e < len(days) else int(days[-1]) + D))
    return dict(n=len(iv), neff_cluster=neff_cluster(iv), neff_weeks=neff_weeks([s for s, _ in iv]))

def flag(n, power_n):
    return "UNDERPOWERED-BY-COUNT" if n < power_n else ("AT-RISK" if n < 1.5 * power_n else "OK-BY-COUNT")

# ---------------- evaluation ----------------
def evaluate_w(v, r, ctrl, pairs, a, b, universe):
    import fc_pipeline as FP_
    s = FP_.evaluate(v, r, ctrl)
    s.update(neff_from_trades(r["trades"])); s.pop("n", None); s["n"] = len([t for t in r["trades"] if t.get("net_PF") is not None])
    rule, u = v.split("|"); hold = [t["hold_days"] for t in r["trades"]]
    eq = np.asarray(r["daily"]["PF"]); dr = np.diff(eq) / eq[:-1]
    s["nw_t"] = nw_t(dr, int(math.ceil(np.mean(hold))) if hold else 0)
    s["deff"] = deff_funding(pairs, coins_of_w(u, universe), a, b, r.get("n_active_mean", 1.0) if u == "TOP25-BN" else 1.0)
    s["neff_deff"] = (s["n"] / s["deff"]["deff"]) if s["deff"]["deff"] else None
    s["flag_neff"] = "N_eff < 100: dependent sample" if s["neff_cluster"] < 100 else None
    return s

def baselines_w(v, pairs, meas, a, b, bus, universe):
    """buy-and-hold: equal weight over the unit's coins at the block's first rebalance (TOP25: members of the month containing a), Binance spot
    opens, spot PF RT; always-in carry: every eligible (covered, permitted) day held."""
    rule, u = v.split("|")
    cs = coins_of_w(u, universe) if u != "TOP25-BN" else sorted({x["perp"] for x in universe if x["R"] == month_start(a)})
    cs = [c for c in cs if c in pairs]
    ser = {c: (pairs[c].G[~np.isnan(pairs[c].so)], pairs[c].so[~np.isnan(pairs[c].so)]) for c in cs}
    bh = SS.buy_hold(ser, a, b, {c: FC.rt_legs("PF", meas[c])[0] for c in cs})
    mm = {c: np.where(m >= 0, 1, -1).astype(np.int8) for c, m in base_masks(v, pairs, meas, a, b, universe).items()}
    r = run_variant_w(v, pairs, meas, a, b, bus, universe, masks=mm); x = [t["net_PF"] for t in r["trades"]]
    sm = SS.summary(x, [t["entry_ts"] for t in r["trades"]], r["daily"]["PF"]); sm.pop("daily", None)
    return dict(buy_hold=bh, always_in=sm)

def controls_w(v, pairs, meas, a, b, bus, universe, base, B, seed):
    import fc_pipeline as FP_
    res = {}
    for j, kind in enumerate(FP_.CTRL):
        rng = np.random.default_rng(seed + 7919 * j); vals = np.zeros(B)
        for k in range(B):
            mm = {c: FP_.ctrl_mask(base[c], rng, kind) for c in base}
            r = run_variant_w(v, pairs, meas, a, b, bus, universe, masks=mm)
            x = [t["net_PF"] for t in r["trades"]]; vals[k] = float(np.mean(x)) if x else 0.0
        res[kind] = vals
    return res

def load_pairs_w(root=None, spread=None, universe=None, fund_loader=None):
    """all coins ever in TOP25 plus BTCUSDT and ETHUSDT; grid FW_START_BN - 8 days .. END_EXCL_BN + 2 days"""
    universe = universe if universe is not None else load_universe(root)
    spot = {x["perp"]: (x["spot"], x["mult"]) for x in universe}
    spot.setdefault("BTCUSDT", ("BTCUSDT", 1.0)); spot.setdefault("ETHUSDT", ("ETHUSDT", 1.0))
    t0 = FW_START_BN - WARM; t1 = END_EXCL_BN + 2 * D; pairs = {}; meas = {}
    for perp, (sp, mult) in sorted(spot.items()):
        pairs[perp] = bn_pair(perp, sp, mult, t0, t1, root, fund=(fund_loader(perp) if fund_loader else None))
        base = sp[:-4] if sp.endswith("USDT") else sp
        meas[perp] = SD.meas_rt(base, spread)                 # Kraken measured RT by base symbol; absent -> fee only (flagged lower bound)
    return pairs, meas, universe

def blocks_w(stage): return (FW_START_BN, P.SPLIT) if stage == "train" else (P.SPLIT, END_EXCL_BN)
