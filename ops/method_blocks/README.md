# ops/method_blocks/ (supplied page blocks)

Drop a markdown file here to fill a block on a method page. The page builder (`ops/methods_build.py`) shows the file as written under the matching heading; nothing is estimated or filled in by the builder.

| File name | Block on the method page |
|---|---|
| `M-0001.venues.md` | Fees: before and after, five cheapest venues |
| `M-0001.whatif.md` | What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold |
| `M-0001.regimes.md` | Rising, Sideways and Falling markets |

A file can also say "NOT APPLICABLE because ..." in plain words; that counts as stated. Until a file or an existing study table is found the page shows "NOT YET SUPPLIED", and `ops/catalog_check.py` (rule R-BLOCKS) counts it for tested methods. Then run `python3 ops/methods_build.py`.
Created 2026-12-06 by the Lead Technician (audit SA-03, SA-04, SA-05).
