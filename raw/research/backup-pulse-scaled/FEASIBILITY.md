---
date: 2026-12-03
topic: Feasibility of the scaled pulse test (PREREG-2026-12-03-backup-pulse-scaled.md, sha256 a960772f504d0ee0f2a5dcbe38a75706b5dc6ff29de0f3bedb70273204272dd2)
author: Backup Crypto Researcher
status: blocker documented — scaled run NOT done
---

# Probes (2026-12-03 ~22:28 MST; single public GET calls, no keys; written after the prereg was frozen at 22:28:06 MST)
| Need | Probe | Result |
|---|---|---|
| Binance.US historical trades by time | `GET api.binance.us/api/v3/aggTrades?symbol=BTCUSD&startTime=<30 d ago>&endTime=+1h&limit=1000` | Works without a key. 678 agg trades in that hour (2026-11-04 05:28–06:28 UTC = Nov 3 10:28–11:28 PM MST, a quiet US-night hour). aggTrades merge same-price same-taker fills, so they are not raw prints |
| Binance.US raw historical prints | `GET /api/v3/historicalTrades?symbol=BTCUSD&fromId=1&limit=2` | Worked **without a key** (returned 2023-02-06 prints with ms time + isBuyerMaker). Paging by id is possible |
| Binance.US thin pair | aggTrades BONKUSD, same hour | 0 trades (consistent with O1: last 1,000 BONKUSD trades span ~42 days) |
| Binance.US L1 quote | `GET /api/v3/ticker/bookTicker?symbol=BTCUSD` | Current snapshot only (bid 51,569.75 / ask 51,570.06 at probe). No historical endpoint found |
| Kraken historical trades | `GET /0/public/Trades?pair=XBTUSD&since=<30 d ago>` | Works (float-second stamps, taker side) |
| Coinbase historical trades | `GET /products/BTC-USD/trades?after=900000000` | Works; cursor reached 2025-11-10 prints |
| Historical L1 / mid quotes (any of the 3) | Public docs and endpoints checked: bookTicker / ticker / book | **None free**. Only live snapshots or WebSocket streams |

# Verdict
- **Trades: feasible.** 20+ sessions of historical trades on all three venues can be pulled free (Binance.US via historicalTrades/aggTrades, Kraken via `since`, Coinbase via cursor). This supports only the prereg's descriptive D1–D3 (D3 needs mids, so only D1–D2).
- **Blocker: mid quotes.** The prereg requires mid quotes and measured spreads for every return metric (V1, P1, P2) and forbids falling back to last-trade prices. No free historical L1 exists on these venues, so the 20+ sessions must be **logged live going forward**. That is at least 20 UTC days, plus days lost to gaps (< 5% missing rule): realistically ~3–4 weeks of a continuously running logger before the holdout can even be computed.
- **Second blocker (Binance.US alts):** BONKUSD showed 0 trades in a sampled hour, so the memecoin extension on the Owner's venue is likely degenerate, as the prereg anticipates.
- Not done: no scaled-run code written, no logger started. A multi-week daemon on the shared box is a decision for the parent/the Owner. The prereg is ready for it.

# Option that does not violate the prereg (needs a go-ahead)
Start a read-only WebSocket logger (trades + L1 for the 9 primary venue-pairs) now. After ≥ 20 qualifying sessions per venue, freeze thresholds on the calibration 70% via a dated amendment with its own sha256, then run the holdout once.
