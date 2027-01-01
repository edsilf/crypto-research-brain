# Window-and-money guard (ops copy)

Added 2026-12-29 (late evening, MT) by the executor for Brain Architect, under the Owner's approval at 10:09 PM MT Dec 29, 2026 ("Yeah, go ahead and do all that"), following the rules-and-gates audit (audits/2026-12-29-rules-gates-audit.md, finding 1).

## What is here
- `window_and_money_guard.py`: byte-identical copy of `backtests/2026-12-29-corrected-prices-followup/tools/window_and_money_guard.py` (SHA-256 320c94607218cb03a023c2c619ea5fbb93f75fe1e8e13119e6b99fc46ae9266c).
- `test_guard.py`: byte-identical copy of `backtests/2026-12-29-corrected-prices-followup/tests/test_guard.py` (SHA-256 65c008aea565901751ac56969c024bb8ef082c0bd8e8f8b190037ac42ce8f37f). It loads the guard from this same folder.
- `CODE-HASHES.sha256`: hashes of the files above, so the tamper check watches them as locked code.
- All files here are read-only (mode 444).

## Why
The guard checks the strict Block A boundary (ts < 1704067200), refuses to call a money field reproduced when it is missing, flags every money difference beyond 256 ULPs, and screens OHLC bars for bad ticks. Batches 120 to 123 use it, but each batch reached it by a hard-coded path into the dated follow-up folder. This ops copy puts it next to the other guards (ops/block-a-guard/, ops/tradable-bars-guard/) so a new batch or a v1.1 user does not lose it.

## Rule for future batch loaders
- Future batch loaders import the guard from this folder:
  ```python
  import sys
  sys.dont_write_bytecode = True
  sys.path.insert(0, "<brain-root>/ops/window-money-guard")
  import window_and_money_guard as WG
  ```
- Pass the declared split on every call, for example `WG.check_block_a_boundary(max_ts, declared_split=1704067200)`, so the declared-split check runs (Batch 123's new loader code/load_b123.py does this).
- The dated original stays where it is and is not moved or deleted, because the running Batch 123 harness points at it by path. The two copies are byte-identical; if they ever differ, stop and report it.
- Test: `PYTHONDONTWRITEBYTECODE=1 python3 -B <brain-root>/ops/window-money-guard/test_guard.py` (8 of 8 passed on 2026-12-29).

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
