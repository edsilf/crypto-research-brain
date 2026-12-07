"""FUNDING-CARRY runner (PREREG-FUNDING-CARRY.md). Family m = 12: rules {FC-SIGN, FC-BE30, FC-BE15} x units {BTC, ETH, SOL, MAJORS3}.
MAJORS3 = equal-weight, daily-rebalanced combination of the three coin books (trades pooled). Rows: PF (gating), PF_2X (gating, mean > 0),
KRF / BUS (sensitivity), GROSS (reference). Funding: OKX realized (primary); Hyperliquid (sensitivity, where its series covers the trade)."""
import numpy as np
import sf_params as P, sf_carry as CY, sf_data as SD, sf_stats as SS, fc_engine as FC
import stats as ST
H, D = P.H, P.D
UNITS = ("BTC", "ETH", "SOL", "MAJORS3")
FAMILY = [f"{r}|{u}" for r in FC.RULES for u in UNITS]
assert len(FAMILY) == 12                         # the locked OKX units; AMENDMENT FC-2 adds 9 more in fc_wide.py (FC Holm m = P.M["FC"] = 21)
ROWS = ("PF", "PF_2X", "KRF", "BUS", "GROSS")
WARM = 8 * D

def coins_of(u): return list(P.MAJORS) if u == "MAJORS3" else [u]

def load_pairs(cdir=None, spread=None, loaders=None):
    t0 = P.FW_START - WARM; t1 = P.END_EXCL + 2 * D
    pairs = {c: SD.fc_pair(c, t0, t1, (loaders or {}).get("okx") or CY.LOADERS["okx"], cdir) for c in P.MAJORS}
    meas = {c: SD.meas_rt(c, spread) for c in P.MAJORS}
    return pairs, meas

def mtm_daily_rows(pair, trades, days, rts):
    """CROSS-CHECK runtime only (no design change): same as calling mtm_daily once per row, one funding walk.
    Each row's equity path adds the SAME terms in the SAME order as a solo mtm_daily call. rts: {row: (rs, rf)}."""
    ex = sorted(trades, key=lambda t: t["entry_ts"]); rows = list(rts)
    out = {row: [] for row in rows}; eq = {row: 1000.0 for row in rows}
    j = 0; cur = None; run_t = None; run_f = 0.0; run_k = 0
    for d in days:
        while j < len(ex) and ex[j]["exit_ts"] <= d:
            for row in rows:
                v = ex[j].get(f"net_{row}")
                if v is not None: eq[row] *= (1 + v)
            j += 1
        cur = ex[j] if j < len(ex) and ex[j]["entry_ts"] <= d else None
        if cur is None:
            for row in rows: out[row].append(eq[row])
            continue
        i = pair.gi(int(d)); S0, F0 = cur["S0"], cur["F0"]; q = 1.0 / F0
        Sd = pair.so[i] if 0 <= i < len(pair.G) and not np.isnan(pair.so[i]) else S0
        Fd = pair.fo_ff[i] if 0 <= i < len(pair.G) and not np.isnan(pair.fo_ff[i]) else F0
        if cur is not run_t:                                          # RUNTIME FIX (no design change): running sum of the SAME terms in the SAME order as
            run_t = cur; run_f = 0.0; run_k = int(np.searchsorted(pair.T, cur["entry_ts"], side="right"))   # Pair.funding(entry_ts, d), so each day's value is bit-identical
        kb = int(np.searchsorted(pair.T, int(d), side="right"))
        for k in range(run_k, kb):
            ii = pair.gi(int(pair.T[k])); mk = pair.fo_ff[ii] if 0 <= ii < len(pair.G) and not np.isnan(pair.fo_ff[ii]) else F0
            run_f += pair.r[k] * q * mk
        run_k = max(run_k, kb); f = run_f
        for row in rows:
            rs, rf = rts[row]
            u = (Sd / S0 - 1 + q * (F0 - Fd) + f - rs / 2 - rf / 2) / 2
            out[row].append(eq[row] * (1 + u))
    return {row: np.array([1000.0] + out[row]) for row in rows}

def mtm_daily(pair, trades, days, row, rt_pair):
    """book equity per decision day (start 1,000), marking an open pair at the day's 1h open (spot + perp + funding to date, entry half-cost)."""
    return mtm_daily_rows(pair, trades, days, {row: rt_pair})[row]

def run_variant(v, pairs, meas, a, b, bus, masks=None, funding="okx", hl_pairs=None):
    """one variant in block [a, b). masks: optional {coin: int8 per decision day} (controls). Returns dict(trades, censored, skips, daily{row})."""
    rule, u = v.split("|"); days = FC.decision_days(a, b); out = dict(trades=[], censored=[], skips={}, daily={}, masks={})
    books = {row: [] for row in ROWS}
    for c in coins_of(u):
        pr = pairs[c]; rtp = sum(FC.rt_legs("PF", meas[c]))
        m = masks[c] if masks is not None else FC.rule_mask(pr, days, rule, rtp)
        out["masks"][c] = m
        F = hl_pairs[c] if funding == "hl" else None
        res = FC.simulate(pr, days, m, ROWS, meas[c], b, bus_pct=bus, funding_override=F)
        if funding == "hl":                                           # HL sensitivity: trades outside HL coverage are not measured
            for t in res["trades"]:
                if hl_pairs[c].apr7(int(t["entry_ts"]) - H) is None or len(hl_pairs[c].T) == 0 or hl_pairs[c].T[0] > t["entry_ts"] - 7 * D:
                    for row in ROWS: t[f"net_{row}"] = None
        out["trades"] += res["trades"]; out["censored"] += res["censored"]
        for k, n in res["skips"].items(): out["skips"][k] = out["skips"].get(k, 0) + n
        rts = {row: (FC.rt_legs(row, meas[c], bus) or (0.0, 0.0)) for row in ROWS}
        eqr = mtm_daily_rows(pr, res["trades"], days, rts)
        for row in ROWS: books[row].append(eqr[row])
    for row in ROWS:
        R = np.column_stack([np.diff(e) / e[:-1] for e in books[row]]).mean(axis=1)     # equal-weight daily rebalance
        out["daily"][row] = 1000.0 * np.concatenate([[1.0], np.cumprod(1 + R)])
    return out

# ---------------- controls (PREREG-FUNDING-CARRY sec 9) ----------------
def runs_of(m):
    v = np.concatenate([[0], (m == 1).astype(np.int8), [0]]); d = np.diff(v)
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))

def ctrl_mask(m, rng, kind):
    """m: int8 per day (1 hold / 0 flat / -1 ineligible). Ineligible days keep -1 in every control."""
    el = np.flatnonzero(m >= 0); out = m.copy(); sub = (m[el] == 1).astype(np.int8)
    if len(el) == 0: return out
    if kind == "shift":
        ms = MIN_SHIFT_D if len(el) > 2 * MIN_SHIFT_D + 1 else 0                 # offsets within +-30 days of zero are excluded
        sub = np.roll(sub, int(rng.integers(ms, len(el) - ms)) if len(el) > 2 * ms else 0)
    elif kind == "block7":
        nb = int(np.ceil(len(sub) / 7)); blocks = [sub[i * 7:(i + 1) * 7] for i in range(nb)]; rng.shuffle(blocks); sub = np.concatenate(blocks)[:len(el)]
    elif kind == "random":
        lens = sorted([e - s for s, e in runs_of(sub)], reverse=True); sub = np.zeros(len(el), np.int8)
        for L_ in lens:
            for _ in range(500):
                s = int(rng.integers(0, max(1, len(el) - L_ + 1)))
                if not sub[max(0, s - 1): s + L_ + 1].any(): sub[s:s + L_] = 1; break
    else: raise ValueError(kind)
    out[el] = sub; return out

CTRL = ("random", "shift", "block7")
MIN_SHIFT_D = 30
def controls(v, pairs, meas, a, b, bus, base_masks, B, seed):
    """B draws per control kind -> {kind: array of pooled mean net_PF (0 if a draw has no trade)}"""
    res = {}
    for j, kind in enumerate(CTRL):
        rng = np.random.default_rng(seed + 7919 * j); vals = np.zeros(B)
        for k in range(B):
            mm = {c: ctrl_mask(base_masks[c], rng, kind) for c in base_masks}
            r = run_variant(v, pairs, meas, a, b, bus, masks=mm)
            x = [t["net_PF"] for t in r["trades"]]; vals[k] = float(np.mean(x)) if x else 0.0
        res[kind] = vals
    return res

def evaluate(v, r, ctrl):
    tr = r["trades"]; x = [t["net_PF"] for t in tr]; et = [t["entry_ts"] for t in tr]
    s = SS.summary(x, et, r["daily"]["PF"]); x2 = [t["net_PF_2X"] for t in tr]
    s["mean_2x"] = float(np.mean(x2)) if x2 else None
    for row in ("KRF", "BUS", "GROSS"):
        xs = [t[f"net_{row}"] for t in tr if t.get(f"net_{row}") is not None]; s[f"mean_{row}"] = float(np.mean(xs)) if xs else None
    s["ctrl_p"] = {k: ST.perm_p(s["mean"], c) for k, c in ctrl.items()} if ctrl else {}
    s["censored"] = len(r["censored"]); s["skips"] = r["skips"]
    s["funding_sum"] = float(np.sum([t["funding"] for t in tr])) if tr else None; s["gross_sum"] = float(np.sum([t["gross"] for t in tr])) if tr else None
    s["margin_exits"] = int(sum(t["reason"] == "margin_exit" for t in tr))
    return s

def baselines(v, pairs, meas, a, b, bus):
    """buy-and-hold of the unit's coins (OKX spot opens, spot PF RT) and always-in carry (rule mask = 1 on every eligible day)."""
    rule, u = v.split("|"); cs = coins_of(u)
    ser = {c: (pairs[c].G, np.where(np.isnan(pairs[c].so), np.nan, pairs[c].so)) for c in cs}
    ser = {c: (G[~np.isnan(o)], o[~np.isnan(o)]) for c, (G, o) in ser.items()}
    bh = SS.buy_hold(ser, a, b, {c: FC.rt_legs("PF", meas[c])[0] for c in cs})
    days = FC.decision_days(a, b); mm = {}
    for c in cs:
        m = FC.rule_mask(pairs[c], days, rule, sum(FC.rt_legs("PF", meas[c]))); mm[c] = np.where(m >= 0, 1, -1).astype(np.int8)
    r = run_variant(v, pairs, meas, a, b, bus, masks=mm); x = [t["net_PF"] for t in r["trades"]]
    sm = SS.summary(x, [t["entry_ts"] for t in r["trades"]], r["daily"]["PF"]); sm.pop("daily", None)
    return dict(buy_hold=bh, always_in=sm)
