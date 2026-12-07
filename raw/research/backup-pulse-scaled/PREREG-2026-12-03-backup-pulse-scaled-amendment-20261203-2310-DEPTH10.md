---
date: 2026-12-03
topic: AMENDMENT (collection change: Binance.US top-10 depth snapshots; Deribit not collected) to PREREG-2026-12-03-backup-pulse-scaled.md
parent_prereg: raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md
parent_sha256: a960772f504d0ee0f2a5dcbe38a75706b5dc6ff29de0f3bedb70273204272dd2
also_read_with: COST beff8a85f119e1e2f144d3188ec4503bbfd8087bdecff5ae48b62527f292f91d; LOGGER bac8f95691b50d5df23eafc66fc2f18ae60911efa7ad164fa550a33828f24d5b; HOLM 2064ea600f55851e619b08517518d80dcba175a80a8057706f0b6722972b9b8b
author: Backup Crypto Researcher
written: 2026-12-03 23:10 MST, before the depth code. Requested by Lead Brain (CFO). No calibration or holdout metric computed.
status: FROZEN at logging time. The parent prereg and earlier amendments are not edited.
---

# 1. Added collection: Binance.US top-10 book (L2 sample)
- **Pairs:** Binance.US BTCUSD, ETHUSD, SOLUSD (the primary USD pairs on the execution venue). No other pairs or venues.
- **Source:** public keyless websocket partial-depth stream `<sym>depth10@1000ms` on wss://stream.binance.us:443, on the same connection as the existing bookTicker/trade streams. No REST polling, so no added REST rate-limit load.
- **Sampling:** one snapshot per pair every **15 s** (the first message received at least 15 s after the previous stored snapshot).
- **File:** <brain-root>/raw/quotes/binanceus/depth10/<YYYY-MM-DD>.csv.gz (UTC date of receipt), gzip-appended about every 10 s.
- **Columns:** ts_utc (receipt), venue, pair, last_update_id, b1_px, b1_sz … b10_px, b10_sz, a1_px, a1_sz … a10_px, a10_sz.
- The L1 quote log (LOGGER amendment) is unchanged and stays the source of mid and spread.

# 2. Use in the test (slippage term of the COST amendment)
- For Binance.US BTCUSD/ETHUSD/SOLUSD only: slippage = cost of walking the most recent depth10 snapshot taken ≤ 30 s before the entry (or exit) time, for the parent's $1,000 notional, measured vs the L1 mid at that time. If no snapshot is that recent, or $1,000 exceeds the 10 levels, slippage = 0 for that leg and the case is tallied ("slippage_missing" / "depth_exhausted").
- All other venue-pairs keep slippage = 0 as in the parent. The **0.70% round-trip binding floor** still governs pass/fail, with the 2x hurdle. The Binance.US sensitivity rows (0.14% / 0.18% RT) use the same slippage rule.
- Depth snapshots never act as a signal input to V1, P1 or P2.

# 3. Not collected: Deribit options (RR25 / ATM IV)
Deribit's Terms of Service (2.4) bar access to or use of its Platform from the United States; 11.1(h) bans automated data collection. See raw/research/2026-12-03-backup-deribit-terms-check.md. Nothing is collected, and no options-derived variable enters this test.
