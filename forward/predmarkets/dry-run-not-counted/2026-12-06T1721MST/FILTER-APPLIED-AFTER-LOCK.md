# Filter application (computed after the lock, from the already-filed dry-run jsonl)

This note does not change `snapshot.jsonl` or `run_meta.json`. The dry run itself was filed before `pm_us_log_filter_frozen.json` existed, so those rows have `meets_log_filter` unset.

Locked rule (see `scripts/predmarkets/pm_us_log_filter_frozen.json`): volume floor 100 on both the best bid size and the best ask size. No spread cap.

Applied to the 100 in-scope ABD rows in `snapshot.jsonl` (sha256 ff93d5145b844b2508f6ba914b29f19e2e7c9a61f06b9cf31384ae5a2220e9bb):

- 10 rows meet the volume floor.
- 90 rows do not (3 one-sided books with no ask; 87 two-sided books with at least one best-level size below 100).

This dry run is labelled "dry run, not counted" and is excluded from scoring.
