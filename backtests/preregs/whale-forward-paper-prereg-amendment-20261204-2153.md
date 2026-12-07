# Amendment 1 to whale-forward-paper-prereg-20261204.md

Written: 2026-12-04 21:54 MST (box clock America/Denver). Author: Crypto Researcher, on Lead Brain's ruling of 2026-12-04 21:53 MST. The frozen prereg is not edited.
Frozen prereg: `backtests/preregs/whale-forward-paper-prereg-20261204.md` sha256 `0d8265f4a09b8a48c02701f26fb43c583c8e3e27d02a418b4c46aec8da67af14` (PREREG-LOG 2026-12-04 21:51 MST).
No real snapshot has been written to `forward/whales/`. No outcomes exist. No trades.

## 1. Lead Brain's Hyperliquid ruling (verbatim in substance), 2026-12-04 21:53 MST

"PASS WITH CONDITIONS. §1.6 covers the Interface, and we never use it. We only make read-only GETs to the public info API: no account, no wallet connection, no orders, and no data redistribution beyond our private brain."

(Note on wording: the documented info calls are HTTP POSTs to `https://api.hyperliquid.xyz/info`; the leaderboard is a GET of `https://stats-data.hyperliquid.xyz/Mainnet/leaderboard`. The ruling's "read-only GETs" is read as read-only public HTTP requests, including those POSTs. Nothing here uses the Interface.)

Source of the terms reading: `references/2026-12-04-hyperliquid-info-api-terms-check.md`, sha256 prefix `c7b64c35` (full: `c7b64c353b519ef965047e8be44e61ee22374b2c85ebc42191ead6d90c2a441b`).

## 2. Signal (3) stays PAUSED

Signal (3) (Hyperliquid top-trader tilt) may be un-paused only by a later dated amendment, after Overseer 3's next review window, and only if Overseer 3 does not object. Signal (3) stays PAUSED in `scripts/whales/whale_snapshot.py` for now. This amendment does not un-pause it.

## 3. Signal (2) authorized to build the frozen wallet list

Lead Brain authorized building the frozen wallet list now, from pre-start data only. The selection rule is unchanged from the frozen prereg. Two operational tightenings, both more conservative than the prereg text:

- Cutoff for fills and candles: 2026-12-05 00:00:00 UTC (Lead Brain, this ruling: no data after that instant is used for selection). The prereg named 2026-12-05 04:00:00 UTC; this amendment shortens the window by four hours. No fill or candle after 00:00 UTC is used.
- If fewer than 5 wallets qualify, signal (2) is BLOCKED (already in the prereg). The list, or a BLOCKED record, is written to `scripts/whales/frozen/` and chmod 444; its sha256 is recorded in a follow-up amendment if this file is already frozen when selection finishes.

Disclosure: no free historical leaderboard snapshot exists at 2026-12-05 00:00 UTC (not measured). Pool membership still uses the live leaderboard at selection time, which includes post-00:00 UTC account value, all-time PnL and volume. Fills and candles do not. That gap is disclosed; it is not removed.

Signal (2) stays PAUSED in code until the list is frozen. It may then be enabled only if at least 5 wallets qualified, by a dated comment and the follow-up amendment. `scripts/whales/whale_config_frozen.json` (chmod 444) is not edited.

## 4. First real log

Lead Brain approved the first real log for the 8 AM MST check-in on 2026-12-05, with signals (1) and (4) only. The forward paper tracking itself was approved by the Owner at 2026-12-04 21:33 MST (`decisions.md`). No trading. Free sources only. Signals (2) and (3) are not part of that first log unless a later amendment says otherwise (and (3) cannot be, under section 2).

## 5. Source citations (the Owner's SOURCES.md rule)

The whale idea is the Owner's own, proposed in chat: `decisions.md` entry "2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking."

Signal (3), the Hyperliquid top traders, also cites 0xGull's "4 insider wallets" post, as audited in `references/2026-12-04-linked-articles-audit.md` (sha256 `a283d57300e968531ef7fb1b4a810766c1391a8aadbabde9e6d09d8f990838e9`):

- URL: https://x.com/0xGull/status/2128858565850857487
- Posted: 2026-12-04 14:26:49 UTC = 2026-12-04 7:26 AM MST
- The Owner sent: 2026-12-04 10:48 AM MST
- Audit item #9 / section 4.9: the four Hyperliquid wallets are real (measured); the poster's own bot result is unverified/hype.

`references/SOURCES.md` does not exist yet (Brain Architect is creating it). Entry IDs will be cross-referenced when it exists.

## 6. What this amendment does not change

Horizons, metric, baseline, Holm family (m=24), paper period, minimum n, cost hurdle, "INSUFFICIENT (unproven)" label, and all numeric thresholds in the frozen prereg and `whale_config_frozen.json` are unchanged.
