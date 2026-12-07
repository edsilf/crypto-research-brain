# Amendment 5 (2026-12-04 21:50 MST): two-key run guard

This addendum does not change any locked prereg, code hash set, snapshot, or result file. It only adds a future-run driver.

## Rule
Future real-data runs of this family must use `code/run_round2_v5.py train|holdout --review <sha256 prefix of the clearance review, >= 8 hex>`.

The driver refuses unless PREREG-LOG has BOTH:
- a CLEARED row whose description column names LEAD-BRAIN, and
- a separate CLEARED row whose description column names OVERSEER 3,

each containing that review prefix. Neither key alone suffices. The same row cannot satisfy both. On refusal, nothing is read.

## Relation to the completed Round 2 run
Round 2 itself was launched under locked `run_round2_v4.py`, whose guard could not tell the two keys apart. Both keys were in fact present before launch (Overseer 3 CLEARED 14:57 MST and Lead Brain CLEARED 15:00 MST, review sha 117308c0…dc161). This amendment closes that gap for any later run. It is not a re-run and does not authorize paper, live, orders, or fund movement.
