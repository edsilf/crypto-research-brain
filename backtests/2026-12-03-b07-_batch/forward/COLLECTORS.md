# Forward collectors (batch 07)
Public, keyless. Each refuses to write a forward log before its registered start. Dry-run once on 2026-12-03 23:50 MST (America/Denver) with `--dry-run`: fetches ran, no log directories were created. Without `--dry-run` before the start date, exit code is 2 and nothing is written.

Point a scheduled routine at these exact paths (working directory may be anything; the scripts write under `forward/`):

- `<brain-root>/backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.py`
  Daily DefiLlama stablecoin-supply pull (all / USDT / USDC). Registered start: 2026-12-05 00:00 America/Denver. F2 scoring is SHELVED (Amendment 3); this collector only archives the raw series that (g) also needs. Writes under `forward/item1_defillama_daily/` with fetch time UTC/MST and sha256.

- `<brain-root>/backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py`
  Monday F3 collector: SEC EDGAR Strategy CIK 1050446 8-Ks (User-Agent set; sentence regex + BTC Update table parser) and Coinbase/Kraken public BTC tickers. Registered start: 2026-12-07 00:00 America/Denver (first Monday). Writes under `forward/item9_monday/`.

Dry-run logs (not forward data): `collect_item1_daily.dryrun.log`, `collect_item9_monday.dryrun.log` in this folder.

## Scheduling (added 2026-12-03 23:56 MST)
Run by `collectors_loop.sh` (box background loop, pid in `collectors_loop.pid`, log `collectors_loop.log`): item1 daily at/after 08:15 MST, item9 Mondays at/after 07:30 MST. Restart the loop after any box replacement. Replaces the two bot routines.

## Data gap note, 2026-12-06 18:31 MST (Lead Technician, audit SA-02(b); the lines above are unchanged)

Live minute coverage is in `ops/cr9/COVERAGE.md` (UTC days; the file is regenerated every 2 minutes). The figures below were read from that file at 2026-12-06 18:28 MST (America/Denver). They were not invented.

- Dec 5 box-replacement outage: the L1 quote series has a longest gap of 892 minutes on UTC day 2026-12-05. The spread logger and the depth logger were down about 42.5 hours, from 2026-12-04 23:16 MST to 2026-12-06 17:46 MST (`ops/INCIDENTS.csv` row 452, type collector_down, 153,051 seconds). Those files were not backfilled.
- Dec 6 host VM stalls: 263 stalls from 2026-12-05 14:06 MST to 2026-12-06 14:58 MST (snapshot pauses and memory balloon). Coverage on UTC day 2026-12-06 is below the 95 percent qualifying bar.
- Coverage by UTC day, from `ops/cr9/COVERAGE.md` at 18:28 MST: 2026-12-05 L1 31.67 percent and depth10 30.83 percent (Lead Brain's rounded figures 31.7 percent and 30.8 percent match); 2026-12-06 L1 81.46 percent and depth10 80.56 percent (rounded 81.5 percent and 80.4 percent); 2026-12-07 (day in progress at that stamp) L1 6.18 percent and depth10 6.04 percent. Qualifying days so far: L1 0, depth10 0. Use `ops/cr9/COVERAGE.md` for the live numbers.
