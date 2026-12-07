# Paper-fleet host allowlist: api.dexscreener.com

Decision time: 2026-12-06 6:35 PM MST (America/Denver). Filed 2026-12-06 shortly after. Paper only. No real trades, no fund moves, no Firecrawl, no messages.

(Dec 6, 2026 6:35 PM, Lead Brain) allowed: keyless public API, ≤60 req/min, per terms check 519e9b4f; website scraping off

Authority: Lead Brain. Terms check: `references/2026-12-06-dexscreener-terms-check.md` sha256 `519e9b4ff45b810f82f738ec04275087ff1df9519bd402c084961ea2e78b63d8` (verdict OK-with-limits / PASS WITH CONDITIONS).

## What changed

- Allowlisted exact host `api.dexscreener.com` only (`fleet/config.py` `ALLOWED_HOSTS_EXACT`, checked in `fleet/http.py` `_host` before the fragment denylist).
- Website hosts stay refused: `dexscreener.com`, `www.dexscreener.com`, `docs.dexscreener.com`, and any other host containing "dexscreener" that is not the exact API host. The "dexscreener" fragment remains in `FORBIDDEN_HOST_FRAGMENTS`.
- Rate limit: existing per-host `THROTTLE` gap set to **1.05 seconds** for `api.dexscreener.com` (about 57 requests/min), at or under the 60/min cap, including on endpoints whose published limit is 300/min.
- Memecoin rotation stays frozen (GeckoTerminal is still dropped). DEX marks stay on the Jupiter quote. DEX new entries stay blocked (no allowed OHLC/trade source). This filing does not switch those call sites onto DexScreener.
- `fleet_loop.sh` execs `run_fleet.py` fresh each hour at :12; no restart after code changes. The loop was not restarted.

The 2026-12-03 23:53 drop (not allowlisted; HTTP refused any host containing "dexscreener") is unchanged as history: `backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md`. That file was not edited.

## Connectivity test (one call)

At 2026-12-06 18:38:59 MST, one GET to `https://api.dexscreener.com/tokens/v1/solana/So11111111111111111111111111111111111111112` was made through `fleet.http.Client` (tries=1). Purpose: confirm the allowlisted host works. The response was not used for a paper or live trade. Result: OK; `calls={'api.dexscreener.com': 1}`; payload was a list of 1 pair (SOL/USDC, has priceUsd). Record: `2026-12-06-1835-DEXSCREENER-API-ALLOWLIST-test-call.json`.
