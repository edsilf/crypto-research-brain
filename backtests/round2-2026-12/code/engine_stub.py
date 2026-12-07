"""STUB. The round-2 engine is NOT written and NOT run. It must implement PREREG-round2-2026-12-04.md sections 4 to 6 literally:
1h-step event loop (4.6), fills/exits (4.3-4.4), tie-break and global cap 5 (4.7), 0.5% risk / 1x / $10 min / R:R>=1.5 (5), Denver-day 2% stop (4.6),
cost rows pass/fail, 2x, maker, gross, 0.70/1.40 reference (6), equity_after per fill (9). Must be hashed before the TRAIN run."""
def run_book(variant, block, cost_row, signals, data):
    raise NotImplementedError("stub: engine not written; nothing is executed for outcomes before the prereg is cleared")
