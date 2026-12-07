"""four-mood PREREG section 12: Block A (train) signal COUNTS and power flags. Reads prices only to build regimes and entry conditions;
computes no return, no P&L, no stop/target outcome. Writes COUNTS-train-v2.json (Amendment 4; v1 COUNTS-train.json kept as history) (the appendix is written from it)."""
import sys, json, math
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import fm_params as PR, fm_regime as RG, fm_pipeline as FP
from killswitch import stale_ok
import run_fourmood as RF                          # load_ctx only (no guard: counts are outcome-free)
H = PR.H
def fm_counts(ctx, v, unit):
    names = PR.UNITS[unit]; coins = ctx.coins(names, PR.BASE); G = ctx.G; subs = {FP.EN.SUB_ID[x] for x in PR.FM_VARIANTS[v]}
    ga = int((PR.WINDOW_START - G[0]) // H); gb = int((PR.SPLIT - G[0]) // H)
    raw = {}; by_sub = {}; rr_skip = {}
    for c in coins:
        el = FP.elig_ts(c); ev = []
        for s in np.where(np.isin(c.intent_base, list(subs)))[0]:
            g = s + 1
            if g < ga or g >= gb or G[g] < el or not c.present[g] or not stale_ok(c.present, c.ph, G, s): continue
            sub = int(c.intent_base[s])
            if sub == 2:
                a, tgt, st = c.payload(2, s, PR.BASE); E = c.o[g]
                if E >= tgt or E <= st: continue
                if (tgt - E) / (E - st) < PR.RR_MIN - PR.RR_TOL: rr_skip[c.name] = rr_skip.get(c.name, 0) + 1; continue   # Amendment 4 item 3
            ev.append((g, sub))
        raw[c.name] = ev
    hold = {1: PR.BASE["HOLD_C"], 2: PR.BASE["HOLD_R"], 3: PR.BASE["HOLD_N"]}
    def walk(mode):
        evs = sorted((g, n, sub) for n, e in raw.items() for g, sub in e); busy = {n: -1 for n in raw}; lastn = {n: -10**9 for n in raw}; ends = []; cnt = 0; per = {}
        for g, n, sub in evs:
            if g < busy[n]: continue
            if sub == 3 and g < lastn[n] + PR.BASE["NERV_SPACING"]: continue
            dur = 1 if mode == "upper" else hold[sub]
            if mode == "lower" and unit == "BASKET":
                ends = [e for e in ends if e > g]
                if len(ends) >= PR.BASE["K_MAXOPEN"]: continue
                ends.append(g + dur)
            busy[n] = g + dur + PR.BASE["COOLDOWN"]; cnt += 1; per[sub] = per.get(sub, 0) + 1
            if sub == 3: lastn[n] = g
        return cnt, {FP.EN.SUB_NAME[k]: x for k, x in per.items()}
    up, upd = walk("upper"); lo, lod = walk("lower")
    return dict(raw_signals=sum(len(e) for e in raw.values()), upper=up, lower=lo, upper_by_sub=upd, lower_by_sub=lod, range_rr_below_1_5_skipped=sum(rr_skip.values()))

def rf_counts(ctx, unit):
    names = PR.UNITS[unit]; coins = ctx.coins(names, PR.BASE); G = ctx.G
    ga = int((PR.WINDOW_START - G[0]) // H); gb = int((PR.SPLIT - G[0]) // H); on = np.zeros(gb - ga, bool)
    for c in coins:
        el = FP.elig_ts(c); s = np.arange(ga, gb) - 1
        m = np.isin(c.conf[s], (RG.CALM, RG.RANGING, RG.NERVOUS)) & (G[ga:gb] >= el) & c.present[ga:gb]; on |= m
    segs = int(((on[1:]) & (~on[:-1])).sum() + (1 if on[0] else 0))
    return dict(segments_exact=segs, upper=segs, lower=segs)

def s1_counts(ctx, unit, filtered=True):
    names = PR.UNITS[unit]; cb = {c.name: c for c in ctx.coins(names, PR.BASE)}; f = FP.s1_filter_from(cb); out = {}
    ev = []
    for n in names:
        for t, (side, a) in ctx.s1data[n]["sig"].items():
            if not (PR.WINDOW_START <= t < PR.SPLIT): continue
            if filtered and not f(n, t)[0]: continue
            ev.append((t, n))
    ev.sort()
    def walk(dur_h, cap):
        busy = {n: -1 for n in names}; ends = []; cnt = 0
        for t, n in ev:
            if t < busy[n]: continue
            ends = [e for e in ends if e > t]
            if len(ends) >= cap: continue
            ends.append(t + dur_h * H); busy[n] = t + dur_h * H; cnt += 1
        return cnt
    return dict(raw_signals=len(ev), upper=walk(1, 5), lower=walk(48, 5))

def s2_counts(ctx, filtered=True):
    S = ctx.S; cb = {c.name: c for c in ctx.coins(ctx.s2_names, PR.BASE)}; f = FP.s1_filter_from(cb)
    t = (PR.WINDOW_START // PR.D) * PR.D; prev = set(); pick_weeks = 0; new_entries = 0; weeks = 0; thin = 0
    while t < PR.SPLIT:
        if datetime.fromtimestamp(t, timezone.utc).weekday() == 6 and t >= PR.WINDOW_START:
            weeks += 1; picks, n = S.s2_picks(ctx.s2data, t); cur = set()
            if picks is None: thin += 1
            for p in (picks or []):
                if (not filtered) or f(p[0], t)[0]: cur.add(p[0])
            pick_weeks += len(cur); new_entries += len(cur - prev); prev = cur
        t += PR.D
    return dict(weeks=weeks, weeks_too_few_eligible=thin, upper=pick_weeks, lower=new_entries)

if __name__ == "__main__":
    ctx = RF.load_ctx(); thr = math.ceil(100 / PR.R_HOLDOUT); out = dict(threshold=thr, R=PR.R_HOLDOUT, written=datetime.now().astimezone().isoformat(timespec="seconds"), amendment="AMENDMENT-4-2026-12-05-O3-REVIEW (RANGING R:R >= 1.5 at the fill; family 25 unchanged)", members={}, refs={}, regime_share_train={})
    for m in PR.family():
        v, u = m.split("|")
        if v in PR.FM_VARIANTS: c = fm_counts(ctx, v, u)
        elif v == "RF-HOLD": c = rf_counts(ctx, u)
        elif v == "S1+RF": c = s1_counts(ctx, u)
        else: c = s2_counts(ctx)
        c["flag"] = "UNDERPOWERED-BY-COUNT" if c["upper"] < thr else ("AT-RISK" if c["lower"] < thr else "OK-BY-COUNT")
        c["expected_holdout_upper"] = round(c["upper"] * PR.R_HOLDOUT, 2); c["expected_holdout_lower"] = round(c["lower"] * PR.R_HOLDOUT, 2)
        out["members"][m] = c; print(m, c, flush=True)
    for u in ("BTC", "ETH", "SOL", "BASKET"): out["refs"][f"S1 unfiltered|{u}"] = s1_counts(ctx, u, False)
    out["refs"]["S2 unfiltered|U27"] = s2_counts(ctx, False)
    G = ctx.G; ga = int((PR.WINDOW_START - G[0]) // H); gb = int((PR.SPLIT - G[0]) // H)
    for c in ctx.coins(["BTC", "ETH", "SOL"], PR.BASE):
        el = int((FP.elig_ts(c) - G[0]) // H); lo = max(ga, el); x = c.conf[lo:gb][c.present[lo:gb]]
        out["regime_share_train"][c.name] = dict(bars=int(len(x)), first_eligible_utc=datetime.fromtimestamp(int(G[lo]), timezone.utc).strftime("%Y-%m-%d %H:%M"),
                                                 **{RG.NAMES[k]: int((x == k).sum()) for k in range(5)})
    (ROOT / "COUNTS-train-v2.json").write_text(json.dumps(out, indent=1, default=int)); print("written COUNTS-train-v2.json")
