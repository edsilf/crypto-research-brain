#!/usr/bin/env python3
"""Recurrence-prevention guard for Block A window boundaries, money discrepancies, and bad-tick detection.

Prevents the confirmed failure modes from the 2026-12-27 / 2026-12-29 audits:
  1. Window mismatch (SPLIT=1704128400 / 2024-01-01 17:00 UTC leaking 17h of Block B into Block A vs ts < 1704067200).
  2. False reproduced_saved=True when a strategy type (e.g. DCA) omits total_return and stores final_value instead.
  3. Unmarked resulting-money discrepancies (zero minimum cutoff; only <=256 ULP floating-point rounding ignored).
  4. Uncaught extreme OHLCV bad ticks / listing spikes in Block A price files.
"""
import math
import struct

BLOCK_A_CUTOFF_TS = 1704067200  # 2024-01-01 00:00:00 UTC (strict exclusive upper bound)
MAX_FP_ULPS = 256


def ulp_distance(a: float, b: float) -> int:
    """IEEE-754 float64 ULP distance between two finite floats."""
    if not (math.isfinite(a) and math.isfinite(b)):
        return 10**18
    if a == b:
        return 0
    ia = struct.unpack(">q", struct.pack(">d", a))[0]
    ib = struct.unpack(">q", struct.pack(">d", b))[0]
    if ia < 0:
        ia = (1 << 63) - ia
    if ib < 0:
        ib = (1 << 63) - ib
    return abs(ia - ib)


def check_block_a_boundary(max_ts: int, declared_split: int | None = None) -> dict:
    """Verify strict Block A upper bound (< 2024-01-01 00:00 UTC)."""
    violations = []
    if max_ts >= BLOCK_A_CUTOFF_TS:
        violations.append(f"max_ts={max_ts} >= {BLOCK_A_CUTOFF_TS} (Block B leak)")
    if declared_split is not None and declared_split > BLOCK_A_CUTOFF_TS:
        violations.append(f"declared_split={declared_split} > {BLOCK_A_CUTOFF_TS} (e.g. legacy 17:00 UTC SPLIT)")
    return {"ok": len(violations) == 0, "violations": violations}


def compare_money_field(saved_val, rerun_val, field_name: str, saved_split: int | None = None, rerun_split: int | None = None) -> dict:
    """Compare a resulting-money field with zero minimum cutoff.

    Refuses to report SAME/reproduced when either value is None/missing (fixes the DCA total_return bug).
    """
    if saved_val is None or rerun_val is None:
        return {
            "status": "MISSING_FIELD",
            "reproduced": False,
            "field": field_name,
            "reason": f"Cannot mark reproduced when {field_name} is missing (saved={saved_val}, rerun={rerun_val})",
        }
    a = float(saved_val)
    b = float(rerun_val)
    if a == b:
        return {"status": "SAME", "reproduced": True, "field": field_name, "ulps": 0, "pct_change": 0.0}
    ulps = ulp_distance(a, b)
    pct = ((b - a) / abs(a) * 100.0) if a != 0.0 else float("inf")
    if ulps <= MAX_FP_ULPS:
        return {"status": "FP_ROUNDING", "reproduced": True, "field": field_name, "ulps": ulps, "pct_change": pct}
    cause_hint = "window_boundary_mismatch" if (saved_split is not None and rerun_split is not None and saved_split != rerun_split) else "unexplained_money_diff"
    return {
        "status": "DIFFERENT",
        "reproduced": False,
        "field": field_name,
        "saved": a,
        "rerun": b,
        "diff": b - a,
        "pct_change": pct,
        "ulps": ulps,
        "cause_hint": cause_hint,
    }


def scan_bar_anomaly(o: float, h: float, l: float, c: float) -> list[str]:
    """Flag single-bar bad ticks / extreme listing spikes on OHLC bars."""
    flags = []
    if min(o, h, l, c) <= 0:
        flags.append("non_positive_price")
    if l > h or l > min(o, c) or h < max(o, c):
        flags.append("ohlc_invariant_broken")
    body_lo = min(o, c)
    body_hi = max(o, c)
    if body_lo > 0 and l < 0.25 * body_lo:
        flags.append(f"low_crash({l / body_lo:.4f}x)")
    if body_hi > 0 and h > 2.2 * body_hi:
        flags.append(f"high_spike({h / body_hi:.2f}x)")
    return flags
