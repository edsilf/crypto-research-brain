# Deviations / clarifications (plan unchanged)
1. A crash-test of run_pump.py on a partial pull (38 of 160 pairs) was run before the full pull finished; its outputs were deleted and not used for any choice.
2. 'Non-spike' matched pool = bars with volume < 5x the trailing median (same pair, same UTC hour-of-day, same segment); fallback to the same pair any hour if the pair-hour pool is empty.
3. MAE60 uses the min low over the next up-to-60 existing bars from the fill bar (bars missing for no-trade minutes), not strictly 60 clock minutes.
