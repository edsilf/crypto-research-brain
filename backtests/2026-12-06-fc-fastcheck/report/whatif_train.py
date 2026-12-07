"""CROSS-CHECK, NOT OFFICIAL. 'What if I had started' table for the FC train block only.
$1,000 invested at 00:00 America/Denver on 2025-12-06, 2021-12-06 and 2016-12-06 (or the earliest train/data date, stated),
valued at the last train-block mark after PF fees, beside the locked buy-and-hold function over the same dates.
If the requested start is on or after the train-block end, the result is not measured (this copy does not run holdout).
Strategy values are sliced from the already-written train daily_eq (no new strategy run). Buy-and-hold is SS.buy_hold
over [start, train_end), same coins and spot PF costs as the locked baselines. Run: python3 -B report/whatif_train.py
"""
from __future__ import annotations
import json, sys
from pathlib import Path
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import numpy as np
HERE = Path(__file__).resolve().parent; SET = HERE.parent; sys.path.insert(0, str(SET / "code")); sys.dont_write_bytecode = True
import sf_env; sf_env.init()
import sf_params as P, fc_engine as FC, sf_stats as SS
DENVER = ZoneInfo("America/Denver")
STAMP = "CROSS-CHECK, NOT OFFICIAL"
ASKS = ("2016-12-06", "2021-12-06", "2025-12-06")  # chronological in the table

def ts_denver_midnight(iso_date):
    d = datetime.fromisoformat(iso_date).replace(tzinfo=DENVER)
    return int(d.timestamp()), d

def fmt(ts):
    if ts is None: return "not measured"
    u = datetime.fromtimestamp(ts, timezone.utc)
    m = u.astimezone(DENVER)
    return f"{m.strftime('%Y-%m-%d %H:%M')} America/Denver ({u.strftime('%Y-%m-%d %H:%M')} UTC)"

def money(x):
    if x is None: return "not measured"
    return f"${x:,.2f}"

def pct(x):
    if x is None: return "not measured"
    return f"{x*100:.2f}%"

def is_bn(v): return v.endswith("-BN")

def train_block(v):
    if is_bn(v):
        import fc_wide as W; return W.blocks_w("train")
    return (P.FW_START, P.SPLIT)

def days_of(v):
    a, b = train_block(v); return FC.decision_days(a, b), a, b

def slice_eq(daily_eq, days, t_start):
    """$1000 at first decision day >= t_start (or at eq[0] if t_start <= days[0]), valued at daily_eq[-1]."""
    eq = np.asarray(daily_eq, float)
    if len(eq) != len(days) + 1: return None, "daily_eq length does not match train decision days + 1"
    if t_start <= int(days[0]):
        i = 0
    else:
        i = int(np.searchsorted(days, t_start, side="left"))
        if i >= len(days): return None, "no train decision day on or after the start"
    start_e, end_e = float(eq[i]), float(eq[-1])
    if start_e == 0 or not np.isfinite(start_e) or not np.isfinite(end_e): return None, "non-finite equity at start or end"
    used = int(days[0]) if i == 0 else int(days[i])
    return dict(value=1000.0 * end_e / start_e, ret=end_e / start_e - 1.0, start_ts=used, end_ts=int(days[-1]), i=i), None

def bh_value(v, t_start, b, pairs, meas, universe):
    import fc_pipeline as FP_, fc_wide as W
    if is_bn(v):
        rule, u = v.split("|")
        cs = W.coins_of_w(u, universe) if u != "TOP25-BN" else sorted({x["perp"] for x in universe if x["R"] == W.month_start(t_start)})
        cs = [c for c in cs if c in pairs]
        ser = {c: (pairs[c].G[~np.isnan(pairs[c].so)], pairs[c].so[~np.isnan(pairs[c].so)]) for c in cs}
        bh = SS.buy_hold(ser, t_start, b, {c: FC.rt_legs("PF", meas[c])[0] for c in cs})
    else:
        rule, u = v.split("|"); cs = FP_.coins_of(u)
        ser = {c: (pairs[c].G, np.where(np.isnan(pairs[c].so), np.nan, pairs[c].so)) for c in cs}
        ser = {c: (G[~np.isnan(o)], o[~np.isnan(o)]) for c, (G, o) in ser.items()}
        bh = SS.buy_hold(ser, t_start, b, {c: FC.rt_legs("PF", meas[c])[0] for c in cs})
    tr = bh.get("total_return")
    if tr is None: return dict(value=None, ret=None, coins=bh.get("coins"), reason="buy-and-hold had no coins with a bar in the first 7 days")
    return dict(value=1000.0 * (1 + tr), ret=tr, coins=bh.get("coins"), reason=None)

def decide_start(ask_date, a, b):
    t_req, d_req = ts_denver_midnight(ask_date)
    if t_req >= b:
        return None, t_req, f"not measured: {ask_date} 00:00 America/Denver is on or after the train-block end ({fmt(b)}); this copy does not run holdout"
    if t_req < a:
        return a, t_req, f"requested {ask_date} 00:00 America/Denver is before this unit's train/data start; used earliest train date {fmt(a)}"
    return t_req, t_req, None

def run():
    src = SET / "results" / "FC" / "results-train.json"
    if not src.exists(): sys.exit("REFUSED: results-train.json not written yet")
    d = json.loads(src.read_text())
    # load data once (read-only via the copy's symlinks / params paths)
    import fc_pipeline as FP_, fc_wide as W, sf_data as SD
    SD  # noqa
    pairs_okx, meas_okx = FP_.load_pairs()
    pairs_bn, meas_bn, U = W.load_pairs_w()
    rows = []; notes = {}
    for n, r in d["variants"].items():
        days, a, b = days_of(n)
        end_mark = int(days[-1]) if len(days) else None
        for ask in ASKS:
            t_use, t_req, why_start = decide_start(ask, a, b)
            rec = dict(variant=n, ask=ask, t_req=t_req, block_a=a, block_b=b, end_ts=end_mark)
            if t_use is None:
                rec.update(strategy="not measured", bh="not measured", reason=why_start); rows.append(rec); continue
            sl, err = slice_eq(r["daily_eq"], days, t_use)
            if err:
                rec.update(strategy="not measured", bh="not measured", reason=err, start_note=why_start); rows.append(rec); continue
            # B&H window starts at the same timestamp used for the strategy slice (t_use, possibly earliest data date)
            pairs, meas, uni = (pairs_bn, meas_bn, U) if is_bn(n) else (pairs_okx, meas_okx, None)
            bh = bh_value(n, sl["start_ts"], b, pairs, meas, uni)
            rec.update(strategy=sl, bh=bh, start_note=why_start, used_start=sl["start_ts"])
            rows.append(rec)
    out = dict(STAMP=STAMP, valuation="last train-block decision-day mark, PF fees already in daily_eq / buy_hold",
               timezone="America/Denver midnights as requested; decision days are UTC midnights; the first decision day on or after the start is used",
               rows=rows)
    (SET / "results-crosscheck-whatif.json").write_text(json.dumps(out, indent=1, default=str))
    # markdown
    L = [STAMP, "", "## What if I had started ($1,000, train block only) CROSS-CHECK, NOT OFFICIAL", "",
         "Requested starts are 00:00 America/Denver on 2016-12-06, 2021-12-06 and 2025-12-06. "
         "If the requested date is before this unit's train/data start, the earliest train date is used and stated. "
         "If the requested date is on or after the train-block end, the cell is not measured (this copy does not run holdout, so Dec 6 2025 cannot be valued). "
         "The strategy value is $1,000 grown by the already-written train daily equity from the first UTC-midnight decision day on or after the start, to the last train decision day, after PF fees. "
         "Buy-and-hold uses the locked `buy_hold` function on the same coins and spot PF costs, over the same dates.", ""]
    # per-ask sections for readability
    for ask in ASKS:
        t_req, _ = ts_denver_midnight(ask)
        L += [f"### Requested start: {ask} 00:00 America/Denver ({fmt(t_req)})", "",
              "| variant | start actually used | valued at (last train mark) | $1,000 in the strategy (after PF fees) | strategy total return | $1,000 buy-and-hold (after spot PF fees) | B&H total return | note |",
              "|---|---|---|---:|---:|---:|---:|---|"]
        for rec in rows:
            if rec["ask"] != ask: continue
            if rec.get("reason") and rec.get("strategy") == "not measured":
                L.append(f"| {rec['variant']} | not measured | {fmt(rec.get('end_ts'))} | not measured | not measured | not measured | not measured | {rec['reason']} |")
                continue
            sl, bh = rec["strategy"], rec["bh"]
            note = rec.get("start_note") or ""
            if isinstance(bh, dict) and bh.get("reason"): note = (note + "; " if note else "") + bh["reason"]
            L.append(f"| {rec['variant']} | {fmt(sl['start_ts'])} | {fmt(sl['end_ts'])} | {money(sl['value'])} | {pct(sl['ret'])} | {money(bh['value'])} | {pct(bh['ret'])} | {note or '—'} |")
        L.append("")
    text = "\n".join(L)
    (SET / "results-crosscheck-whatif.md").write_text(text + "\n")
    print("wrote results-crosscheck-whatif.md")
    return text

if __name__ == "__main__":
    run()
