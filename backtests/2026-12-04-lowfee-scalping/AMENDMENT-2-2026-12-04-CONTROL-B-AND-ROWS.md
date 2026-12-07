# AMENDMENT 2 to PREREG.md — shuffled-timing B 1,999 -> 4,999; control rows; shuffle skip rule

Written 2026-12-04 16:49 MST, BEFORE any strategy outcome on real data exists (synthetic engine runs only). PREREG.md and AMENDMENT-1 are unchanged (chmod 444).
Reason (found by the synthetic self-test, run log logs/selftest-run1-FAILED-holm-infeasible-B1999.log): with B = 1,999 shuffles the smallest attainable p is 1/2,000 = 0.0005, and Holm at m = 126 (Amendment 1) multiplies it to 0.063 > 0.05, so NO variant could ever pass, even a planted edge with t_gate 88. PREREG section 9 (B = 1,999) was sized for m = 90 only (0.0005 x 90 = 0.045); Amendment 1 raised m without raising B. This is a feasibility fix of the control, not a loosening of any threshold.
Changes:
1. Shuffled-timing B = 4,999 (smallest p = 0.0002; 0.0002 x 126 = 0.0252 < 0.05). Random-entry B stays 4,999. Replaces "B = 1,999" in PREREG section 9.
2. Controls (random-entry and shuffled-timing) are computed only for the rows HL_TT_SLIP (gate row) and HL_TT_SLIP_2X (robustness row) when the cell passes the screen (n >= 100, mean net > 0, t_gate > 3). Other rows show "not computed" for controls (they never feed Holm or a verdict).
3. Shuffle skip rule: the shuffled-timing control is skipped when the random-entry p >= 0.05, because the combined p = max(p_random, p_shuffle) is then already >= 0.05 and cannot pass Holm (and cannot change the Holm-adjusted p of any variant with p < 0.05). The cell is recorded with p_combined = p_random and p_combined_is_lower_bound = true.
Everything else (m = 126, per-coin m = 42, gates, cost rows, split, verdict labels) is unchanged. Self-test must be re-run and pass on the amended engine before the code lock.
