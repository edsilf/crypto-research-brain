# Block A guarded data loader

Created 2026-12-27 13:49:18 MST by Lead Brain after the earlier-runs check loaded data from 2024 onward.

Usage:
```python
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "<brain-root>/ops/block-a-guard")
from block_a_loader import load_block_a, validate_frame

df = load_block_a("BTC", interval="1d", corrected=True)
```

- The loader accepts only coin, interval (`1d` or `1h`) and original/corrected selection. It reads checksum-verified, physically truncated copies and rejects data at or after 2024-01-01 00:00 UTC.
- Call `validate_frame` on every input at the strategy engine boundary, including cached, derived and resampled data, before calculating indicators.
- The earlier corrected-data files under `backtests/2026-12-27-corrected-prices-retest/corrected-data/` still contain rows through December 2026. Do not read those files without a predicate filter.
- For older studies that need other snapshots, create a separate truncated copy using a read-time filter, verify it, and stop if the boundary cannot be verified. Never load the full file first and filter afterward.
- This is a Python loader, not an operating-system restriction. It protects runs that use it.
- Test: `python3 -B <brain-root>/ops/block-a-guard/test_block_a_loader.py`.
- Test result: synthetic boundary tests passed; all 108 approved files passed; all 23 daily coins match the corrected inputs.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
