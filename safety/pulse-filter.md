# Pulse filter

Safety notes for the #1 idea ([[strategies/pulse-trade-gap-filter]]). Source write-up: [references/2026-12-03-ref-8no0x8-pulse-desk.md](../references/2026-12-03-ref-8no0x8-pulse-desk.md).

**Team rating (batch 05):** REJECT for the author's unverified screen-recorded P&L; no wallets or hashes.

## Use

Inter-trade gaps and similar "heartbeat" tells are a filter to study, not a license to trust a posted P&L. The suggested plan is to log live trade tapes.

Stale or paused quote windows are excluded from costs and verdicts (Lead Brain ruling R2). See ALERTS (not included in template) and [[DATA-INDEX]].

## Existing work

Pulse research already lives under `raw/research/` and in several `backtests/2026-12-03-pulse-*` folders. Leave those in place. Do not invent tape results here.
- 2026-12-04: The Owner approved testing pulse as an entry signal in backtests only. Live and paper use stays veto-only unless he OKs otherwise.
