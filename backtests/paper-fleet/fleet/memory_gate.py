"""Paper memory gate — SHADOW books only until Overseer 3 approves the 2026-12-04-1109-MEMORY-GATE amendment.
The gate may only skip. It never changes size or any other live-book rule. Leakage: a loss is usable only after exit_time.
"""
from __future__ import annotations

import csv
import copy
import os
import sys
from datetime import datetime, timezone

from . import config, book as B

MEM = os.path.join(config.BRAIN_ROOT, "memory")
LOSSES = os.path.join(MEM, "losses.csv")
SKIPS = os.path.join(MEM, "gate_skips.csv")
SKIP_COLS = ["timestamp", "run_id", "book", "method", "coin", "side", "candidate_entry_time",
             "matched_record_id", "score", "action"]

WEIGHTS = dict(coin_match=20, side_match=15, method_match=10, pattern_tag_match=25,
               tod_sim=10, trend_sim=10, vol_sim=10)
assert sum(WEIGHTS.values()) == 100

# lazy import of pattern_rules
_pr = None

def _rules():
    global _pr
    if _pr is None:
        sys.path.insert(0, config.BRAIN_ROOT)
        from memory import pattern_rules as pr
        _pr = pr
    return _pr


def _parse(ts):
    return _rules().parse_ts(ts)


def _norm_coin(c):
    c = (c or "").upper()
    if c == "XBT":
        return "BTC"
    if c == "XDG":
        return "DOGE"
    return c


def load_losses():
    if not os.path.exists(LOSSES) or os.path.getsize(LOSSES) == 0:
        return []
    with open(LOSSES, newline="") as f:
        return list(csv.DictReader(f))


def usable_losses(rows, decision_ts):
    out = []
    for r in rows:
        xt = _parse(r.get("exit_time"))
        if xt is None or decision_ts is None:
            continue
        if xt <= decision_ts:
            out.append(r)
    return out


def _tod_hour(entry_time):
    dt = _parse(entry_time)
    if dt is None:
        return None
    return dt.astimezone(_rules().DENVER).hour


def score_pair(C, R):
    """C and R are dicts with coin, side, method, pattern_tag, time_of_day, trend, volatility."""
    f = {}
    f["coin_match"] = 100.0 if _norm_coin(C.get("coin")) == _norm_coin(R.get("coin")) else 0.0
    f["side_match"] = 100.0 if (C.get("side") or "").lower() == (R.get("side") or "").lower() else 0.0
    f["method_match"] = 100.0 if (C.get("method") or "") == (R.get("method") or "") else 0.0
    ct, rt = C.get("pattern_tag") or "missing", R.get("pattern_tag") or "missing"
    f["pattern_tag_match"] = 100.0 if ct == rt and ct not in ("missing", "", None) else 0.0
    hC, hR = C.get("tod_hour"), R.get("tod_hour")
    if hC is None:
        hC = int(C["time_of_day"]) if (C.get("time_of_day") not in (None, "", "missing")) else None
    if hR is None:
        try:
            hR = int(R["time_of_day"]) if (R.get("time_of_day") not in (None, "", "missing")) else _tod_hour(R.get("entry_time"))
        except (TypeError, ValueError):
            hR = None
    if hC is None or hR is None:
        f["tod_sim"] = 0.0
    else:
        d = min(abs(hC - hR), 24 - abs(hC - hR))
        f["tod_sim"] = 100.0 * (1 - d / 12.0)
    trC, trR = C.get("trend"), R.get("trend")
    f["trend_sim"] = 100.0 if trC in ("up", "down", "flat") and trC == trR else 0.0
    vC, vR = C.get("volatility"), R.get("volatility")
    f["vol_sim"] = 100.0 if vC in ("high", "normal", "low") and vC == vR else 0.0
    num = sum(WEIGHTS[k] * f[k] for k in WEIGHTS)
    den = sum(WEIGHTS.values())
    return num / den, f


def candidate_features(method, coin, side, decision_ts):
    pr = _rules()
    iso = decision_ts.strftime("%Y-%m-%dT%H:%M:%SZ") if hasattr(decision_ts, "strftime") else str(decision_ts)
    facts, tag, _ = pr.tag_and_facts(coin, side, iso)
    tod = facts.get("time_of_day")
    try:
        hour = int(tod) if tod not in (None, "missing") else None
    except ValueError:
        hour = None
    return dict(method=method, coin=coin, side=side, pattern_tag=tag, tod_hour=hour,
                time_of_day=tod, trend=facts.get("trend"), volatility=facts.get("volatility"),
                facts=facts)


def best_match(C, usable):
    best = None  # (score, exit_ts, record_id, row)
    for R in usable:
        s, _ = score_pair(C, R)
        xt = _parse(R.get("exit_time"))
        rec = R.get("record_id") or ""
        tup = (s, xt or datetime(1970, 1, 1, tzinfo=timezone.utc), rec, R)
        if best is None or s > best[0] + 1e-12:
            best = tup
        elif abs(s - best[0]) <= 1e-12:
            # ties: earliest exit_time, then earliest record_id
            if xt is not None and (best[1] is None or xt < best[1] or (xt == best[1] and rec < best[2])):
                best = tup
    if best is None:
        return 0.0, ""
    return best[0], best[2]


def decide(score):
    if score >= 80:
        return "skip"
    if score >= 60:
        return "pending_recheck"
    return "clear"


def log_skip(row):
    os.makedirs(MEM, exist_ok=True)
    new = not os.path.exists(SKIPS)
    with open(SKIPS, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=SKIP_COLS, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in SKIP_COLS})


def _ensure_shadow_books(mst, segment):
    if "shadow_gated" not in mst or not isinstance(mst.get("shadow_gated"), dict):
        src = mst.get("strategy") or B.new_book(segment)
        mst["shadow_gated"] = copy.deepcopy(src)
    if "shadow_ungated" not in mst or not isinstance(mst.get("shadow_ungated"), dict):
        src = mst.get("strategy") or B.new_book(segment)
        mst["shadow_ungated"] = copy.deepcopy(src)
    mst.setdefault("shadow_pending", [])


def run_shadow(ctx, m, mst, items, marks, trade_row_fn, append_csv_fn, cols):
    """Apply the same candidate entries to shadow_ungated (no gate) and shadow_gated (gate may skip).
    Does not modify strategy/control books. items is a list of entry dicts already produced for the live book.
    """
    from . import memory_gate as _self  # noqa
    _ensure_shadow_books(mst, m.segment)
    rows_g, rows_u = [], []
    # exits first
    from run_fleet import process_exits  # called from run_fleet; ok at runtime
    process_exits(ctx, m, mst, mst["shadow_gated"], marks, rows_g, "shadow_gated")
    process_exits(ctx, m, mst, mst["shadow_ungated"], marks, rows_u, "shadow_ungated")

    if m.stub or m.segment == "dex":
        _write_shadow(rows_g, rows_u, append_csv_fn, cols)
        return
    denver_day = datetime.fromtimestamp(ctx.now, _rules().DENVER).strftime("%Y-%m-%d")
    if denver_day in getattr(config, "NO_ENTRY_DATES_AMERICA_DENVER", ("2026-12-09",)):
        _write_shadow(rows_g, rows_u, append_csv_fn, cols)
        return

    decision = datetime.fromtimestamp(ctx.now, timezone.utc)
    losses = usable_losses(load_losses(), decision)
    wanted = [it for it in items if it.get("book", "strategy") == "strategy"]
    wanted_keys = {((it["coin"].get("sym") or "").upper(), it["side"]) for it in wanted}

    # resolve pendings
    still_pending = []
    pending = list(mst.get("shadow_pending") or [])
    handled = set()
    for p in pending:
        key = (p.get("coin", "").upper(), p.get("side"))
        if key not in wanted_keys:
            # method no longer wants the entry; drop
            continue
        it = next(it for it in wanted if (it["coin"].get("sym") or "").upper() == key[0] and it["side"] == key[1])
        C = candidate_features(m.name, it["coin"]["sym"], it["side"], decision)
        score, rid = best_match(C, losses)
        action = "skip_after_recheck" if score >= 60 else "clear_after_recheck"
        log_skip(dict(timestamp=ctx.now_iso, run_id=ctx.now_iso, book="shadow_gated", method=m.name,
                      coin=it["coin"]["sym"], side=it["side"], candidate_entry_time=ctx.now_iso,
                      matched_record_id=rid, score=f"{score:.4f}", action=action))
        handled.add(key)
        if action == "clear_after_recheck":
            # enter on gated if ordinary rules allow (same size path as do_open)
            from run_fleet import do_open
            do_open(ctx, m, mst["shadow_gated"], it, marks, rows_g, "shadow_gated", "G")
        # skip otherwise — no size change
        # ungated is handled in the main item loop below

    # new / remaining items
    from run_fleet import do_open
    for it in wanted:
        key = ((it["coin"].get("sym") or "").upper(), it["side"])
        # ungated always tries ordinary entry
        do_open(ctx, m, mst["shadow_ungated"], it, marks, rows_u, "shadow_ungated", "U")
        if key in handled:
            continue
        C = candidate_features(m.name, it["coin"]["sym"], it["side"], decision)
        score, rid = best_match(C, losses)
        action = decide(score)
        if action == "clear":
            do_open(ctx, m, mst["shadow_gated"], it, marks, rows_g, "shadow_gated", "G")
            # do not log clears of first look (only skips / pending / recheck outcomes are required)
        else:
            log_skip(dict(timestamp=ctx.now_iso, run_id=ctx.now_iso, book="shadow_gated", method=m.name,
                          coin=it["coin"]["sym"], side=it["side"], candidate_entry_time=ctx.now_iso,
                          matched_record_id=rid, score=f"{score:.4f}", action=action))
            if action == "pending_recheck":
                still_pending.append(dict(coin=it["coin"]["sym"], side=it["side"], first_score=score,
                                          matched_record_id=rid, first_ts=ctx.now_iso))
    mst["shadow_pending"] = still_pending
    _write_shadow(rows_g, rows_u, append_csv_fn, cols)


def _write_shadow(rows_g, rows_u, append_csv_fn, cols):
    os.makedirs(config.SHADOW_DIR, exist_ok=True)
    if rows_g:
        append_csv_fn(config.SHADOW_TRADES, cols, rows_g, always_header=True)
    if rows_u:
        append_csv_fn(config.SHADOW_CONTROLS, cols, rows_u, always_header=True)
