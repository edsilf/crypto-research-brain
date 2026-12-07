# AMENDMENT 4 (2026-12-03 22:59 MST) to test_plan.md: Overseer 1 and Overseer 3 fixes (macro windows)
Logged before any results.md / results.json / script / events.csv edits that apply it. Does not change the 2A windows, the 2B dummy process, the 2C method, the cost floor, or the 2x hurdle. No new holdout evaluation is run. Sources: `raw/reviews/overseer-1/2026-12-03-backtest-timing-batch-verdict.md` and `raw/reviews/overseer-3/2026-12-03-timing-backtests-review.md`.

## Verdict wording
The directional fade / entry claim has no passing path and is uninformative on profitability (holdout n=7 by construction cannot meet n≥100). Status remains rejected-for-money for any entry. 2A remains ACCEPTED as a tighten-only no-entry veto only.

## 2C is context only
2C stays exploratory, context only, not an edge. The sign-switch / "persistence" figure is mechanical: the N-hour return is measured from t and therefore includes the first 5-minute move. A low switch fraction at short horizons follows from that construction. It is not a trade and does not relax any gate.

## FOMC 2026-12-09 time: verified
The FOMC statement time Wednesday 2026-12-09 14:00 ET (2:00 p.m. ET; 12:00 MST; 19:00 UTC) is marked verified, following Overseer 3's check of the Fed calendar JSON (press conference 2:30 p.m. ET). The `events.csv` note for that row will be updated from "unverified" to "verified". Window length is unchanged.

## Live OOS is record-only
The live prints (NFP 2026-12-04 08:30 ET / 06:30 MST, FOMC 2026-12-09 14:00 ET / 12:00 MST, CPI 2026-12-10 08:30 ET / 06:30 MST) are a pre-registered log only, not a pass/fail test. `live_event_check.py` remains record-only (writes only `live_log.md`, refuses before t+4h31m, FOMC requires `--fed-url`). n=3 cannot validate or loosen any gate.

## Fees, archive, exports, no paper (common)
Coinbase Advanced Intro 0.50%/0.90% is verified (snapshot sha256 10362695…3b91 and the 22:58 MST `advanced-vip` page); drop "unverified". Binance.US 0%/0.02% and Kraken Pro T1 0.40%/0.80% are verified from the 22:58 MST official-page snapshots. Buy/Convert remains not measured. Event-minute spreads are not measured (the live events have not printed; the spread logger has only an off-peak evening sample). Do not use any measured all-in below the 70 bps floor. Intermediate/placeholder outputs move to `backtests/_archive/2026-12-03-not-results/`. Cell-level tables and stored equity curves will be exported to CSV from existing artifacts; trade-level series are not exported this turn. No promotion to paper.
