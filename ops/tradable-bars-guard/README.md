# Tradable-bars guard

Reusable check for RULES.md "No trades on placeholder or zero-volume bars" (2026-12-27 14:22:07 MST).

A bar is tradable only when it is not marked placeholder and its volume is finite and greater than zero.

- `tradable_mask` marks tradable bars.
- `resolve_entry` skips a new entry that would fill on a non-tradable bar.
- `resolve_exit` defers an exit, stop, reduction, or restoration to the next tradable bar, or returns None if none remains.
- `mark_price_index` gives the last tradable close for an unfilled deferred exit at the end of the window.
- `verify_fills` checks that every executed fill is on a tradable bar.
- `aggregate_tradable` judges an aggregated bar by the bar the engine actually filled on.

Tests: `python3 -B test_tradable_bars.py` (mask, entry skip, exit defer, verify, aggregate).

This helper does not modify sealed results or locked harnesses. Price data is not altered.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
