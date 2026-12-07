# Batch 07 Amendment 4 (F1): Binance.US depth is descriptive only; logger operations
Logged 2026-12-03 (time in PREREG-LOG.md). Due before 2026-12-04 17:00 MST. Sources: parent steer of Overseer 3 `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` section 7 / fix 6; Lead Brain written approvals `decisions/2026-12-04-lead-brain-written-approvals.md` (written 23:45 MST; the 23:35 MST ruling is the same scope as relayed). This amendment is filed before any F1 veto is scored or any holdout of F1 is read for a return test. Collection on the Kraken+Coinbase logger already began at 2026-12-03 23:24:58 MST (first row of `forward/depth10_log.csv`); that start is disclosed, not hidden. A Kraken SOL book measurement for the cost record uses the log's spread column plus a new live public Depth walk; that is a cost measurement, not an F1 score.

## 1. Binance.US depth — descriptive context only (not a veto yet)
- Binance.US depth and quotes may be logged, labelled "Binance.US", as descriptive context only.
- They are never a cost source and never decide a Kraken pass/fail verdict.
- They are never a veto input under this amendment. Lead Brain's written note also mentions a possible tighten-only veto arm; whether that arm may run waits on the Owner's decision and is not allowed yet. Spec (f) is not coded or scored here.
- The team "no Binance data" language in COMMON line 10, the Kraken-cost amendment, and the original F1 text is not silently edited. This amendment does not open global Binance (api.binance.com, data.binance.vision, Binance futures). It also does not, on its own, authorise a Binance.US veto.
- F1's data and thresholds stay as registered: Kraken + Coinbase L2, depth within 10 bps of mid, D_t vs trailing 7-day median, veto when D_t < 0.5, 7-day warm-up then a frozen 60-day window, record-only until the pre-registered bar. The Binance.US arm is not folded into F1.

## 2. depth10 truncation
The stored Binance.US depth10 files keep 10 levels, measured in the Researcher's prereg `2026-12-04-binanceus-depth-veto-prereg.md` (sha256 82dfa5e6330aa558e677128091f0567f… ) as about 4–5 bps of mid for BTC (about 4.2–4.6 bps) and about 6.6–7.9 bps for ETH. A "depth within 10 bps" metric on that file is censored for BTC. If Binance.US depth is logged as descriptive context, use the Researcher's D10 dollar-depth metric from that prereg, or a deeper keyless REST depth call. F1 itself already uses Kraken `Depth count=500` and Coinbase `level=2` (full book); those are not truncated at 10 bps (Overseer 3 live check: 500 Kraken levels covered 294 bps BTC bid to 1,666 bps SOL).

## 3. Logger operations
- `_shared/spread_logger.py`: the 72-hour stop is removed. The process runs until it is stopped. A pid/lock file prevents a second copy. On start, if the CSV already has rows, the gap between the last timestamp and the new start is written to `_shared/spread_logger_restarts.log`.
- `forward/depth_logger.py`: the same restart/gap check (pid/lock + `forward/depth_logger_restarts.log`). Do not start a second copy next to a running one.
- Restart procedure: write the new script, stop the old process, confirm it is gone, start exactly one new process, record the gap. Never run two writers to the same CSV.

F1 remains record-only until the warm-up and the frozen 60-day window close and the pre-registered bar is applied once.
