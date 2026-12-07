# Fee-aware five-year variant charts (archived)

**Category:** Active trading rules  
**What this group was:** An earlier fee-aware chart set for V1–V6 plus an overlay, drawn while the five-year lookback was being run.  
**Data window:** The five-year lookback (Jan 1, 2022 through Dec 4, 2026, America/Denver), $1,000 start, with Kraken fee rows.  
**Charts made:** Dec 4, 2026, 12:14 PM MST (V1–V6) and 12:45 PM MST (overlay).  
**Source (left in place, not deleted):** `backtests/lookback-2026/fee-aware/charts/`

## What these charts show

- `V1_S1_short_only.png`, `V2_S1_min_move_3x.png`, `V3_S1_wide_slow.png`, `V4_S1_fee_cap_0.1pct.png`, `V5_S2_biweekly.png`, `V6_S1_short_only_min_move_3x.png` — each variant's account value under the fee-aware five-year run.
- `overlay.png` — those variants together.

This set does not include separate S1 or S2 charts (those lived in the five-year and one-year folders).

## Why they were replaced

These were an intermediate fee-aware picture of the five-year variants. The later ten-year strategy charts are the main exhibit: they use the same rules on a longer window and already include the fee rows (taker as the main line, maker and no-fee as what-ifs). Kept here so the earlier picture is not lost.

## Replaced by

- [Ten-year overlay](../../../active-trading/charts/overlay.png)
- [Ten-year V1](../../../active-trading/charts/V1_S1_short_only.png)
- [Ten-year V2](../../../active-trading/charts/V2_S1_min_move_3x.png)
- [Ten-year V3](../../../active-trading/charts/V3_S1_wide_slow.png)
- [Ten-year V4](../../../active-trading/charts/V4_S1_fee_cap_0.1pct.png)
- [Ten-year V5](../../../active-trading/charts/V5_S2_biweekly.png)
- [Ten-year V6](../../../active-trading/charts/V6_S1_short_only_min_move_3x.png)

Related archived group: [five-year-S1-S2](../five-year-S1-S2/README.md).
