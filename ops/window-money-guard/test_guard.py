#!/usr/bin/env python3
"""Self-tests for window_and_money_guard.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import window_and_money_guard as G

def run_tests():
    # 1. Catch legacy 17h SPLIT=1704128400 leak
    r1 = G.check_block_a_boundary(1704063600, declared_split=1704128400)
    assert not r1["ok"] and any("declared_split" in v for v in r1["violations"]), r1

    # 2. Catch actual 2024-01-01 bar in Block A
    r2 = G.check_block_a_boundary(1704067200, declared_split=1704067200)
    assert not r2["ok"] and any("max_ts" in v for v in r2["violations"]), r2

    # 3. Pass strict Block A (< 1704067200)
    r3 = G.check_block_a_boundary(1704063600, declared_split=1704067200)
    assert r3["ok"], r3

    # 4. Refuse reproduced=True when DCA total_return is missing (None)
    r4 = G.compare_money_field(None, None, "total_return")
    assert r4["status"] == "MISSING_FIELD" and not r4["reproduced"], r4

    # 5. Flag tiny 0.0021% money discrepancy (phi-designs PHI-CONF-4h) with no minimum cutoff
    r5 = G.compare_money_field(874.686615175773, 874.6686019578248, "pf_final_equity",
                               saved_split=1704128400, rerun_split=1704067200)
    assert r5["status"] == "DIFFERENT" and not r5["reproduced"] and r5["cause_hint"] == "window_boundary_mismatch", r5

    # 6. Allow verified tiny floating-point rounding (<= 256 ULPs)
    a = 1000.0
    b = a + 1e-13
    r6 = G.compare_money_field(a, b, "equity")
    assert r6["status"] == "FP_ROUNDING" and r6["reproduced"], r6

    # 7. Catch all 4 confirmed bad/suspect bars
    assert G.scan_bar_anomaly(1173.13, 1190.99, 0.06, 1178.85), "missed BTC 2017-04-15"
    assert G.scan_bar_anomaly(350.94, 352.00, 0.10, 325.41), "missed ETH 2017-06-21"
    assert G.scan_bar_anomaly(3100.0, 9500.0, 3100.0, 3746.84), "missed BCH 2017-12-20"
    assert G.scan_bar_anomaly(0.0000199, 0.000055, 0.00001545, 0.00002361), "missed BONK 2023-12-14"

    # 8. Normal bar passes cleanly
    assert G.scan_bar_anomaly(1173.13, 1190.99, 1169.91, 1178.85) == [], "false positive on clean bar"

    print("ALL 8 TESTS PASSED (0 failed)")

if __name__ == "__main__":
    run_tests()
