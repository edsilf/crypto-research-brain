# 2026-12-05-weekly-dow (WEEKLY-DOW, BACKTEST ONLY)
PREREG.md (locked) -> code/ (locked via prereg/CODE-HASHES.sha256) -> selftest/ (synthetic, 98/98) -> APPENDIX-A-counts.json (Block A counts only) -> REVIEW-PACKET-for-O3.md.
No outcome has been run on real prices. After Overseer 3 + Lead Brain clearance rows: `nice -n 19 python3 -B code/run_wd.py train --review <hex8+> [--cum-trials N]`, log results/picks-train.json's sha, then `holdout`, then `final`.
Data: data/ (copied M-0008 ten-year files, hashed in data/MANIFEST.tsv). Source cites: references/SOURCES.md lines 329-330. Data source: Coinbase Exchange public candles (as M-0008); Kraken spread CSV 2026-12-03 for costs.
