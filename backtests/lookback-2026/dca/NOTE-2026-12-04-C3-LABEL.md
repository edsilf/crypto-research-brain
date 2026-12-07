# Note: lump-sum buy-and-hold is labelled C3 (labelling only)
Written 2026-12-04 13:09 MST (America/Denver). chmod 444; sha256 in backtests/PREREG-LOG.md.
This is a labelling note, not an amendment. It does not edit PLAN-2026-12-04-1232-DCA.md or Amendments 1–3, and it does not change any number, rule, cost, window, test, Holm family, or seed.

## Label
Lump-sum buy-and-hold is now the formal third control, labelled **C3 (lump-sum B&H)**, alongside M1 and M2.
Use that exact display string in every DCA report, table and chart (dca/results.md, dca/charts/overlay.png legend, and any later refresh from update.py / the daily loop).

JSON keys already on disk stay as they are (`bh_levels`, `controls_vs_bh`, `vs.BH`, and the compare/bootstrap seed name `"BH"`). A `labels` field (and `C3_label`) is added so the display name is stored without renaming keys. Changing the seed name would change confidence intervals on a rerun; that is not done.

## Scope
Labelling only. Relayed from the Owner via Lead Brain. No recomputation is required for the label to appear; reports and the overlay chart are regenerated from stored outputs.
