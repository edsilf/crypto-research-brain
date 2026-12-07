# Terms check: Kraken public Ticker (primary) and Coinbase Exchange public ticker (fallback), whale snapshot price stamp

Written: 2026-12-04 21:45 MST (box clock America/Denver). Author: Crypto Researcher. Paper / research only, not legal advice.
Authority: The Owner via Lead Brain, 2026-12-04 21:33 MST (decisions.md entry "the Owner approves pulse backtests and forward-only whale tracking"; task rules: free keyless only, never sign in, a FLAG means do not use). Items 14-16 of decisions/2026-12-04-lead-brain-written-approvals.md (sha256 1e807d002a0e62d69f6272951ffe882b8f209a38dd0d3c506612567b4a27bddc): other free keyless sources are BACKGROUND/descriptive after a logged terms check; they may inform a verdict only through a pre-registered spec with Overseer review (here: whale-forward-paper-prereg-20261204.md); never a cost source, never a trade input.

Our use: one `GET https://api.kraken.com/0/public/Ticker?pair=XBTUSD,ETHUSD` per snapshot (last trade, bid, ask). Fallback only if that call fails: `GET https://api.exchange.coinbase.com/products/{BTC,ETH}-USD/ticker` (2 calls). Price stamp for scoring only; not a cost source, not a trade input. Kraken is already the primary cost basis of this desk and `fetch_kraken` (public OHLC) already runs in daily_pull.py.

## Pages read
| URL | Fetched | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://api.kraken.com/robots.txt | 2026-12-04 21:39:36 MST | 404 | `4eca6377389640dee689862c7ad03c3c49b1cbc16ace000925d204ec5b96b0f8` | No rules on the API host. |
| https://docs.kraken.com/api/docs/rest-api/get-ticker-information | 2026-12-04 21:39:37 MST | 200 | `c1caf83243b17e269df111709751d3cfe24e0e303d681050ef417d558bb2590f` | Ticker is a documented public REST endpoint. |
| https://docs.kraken.com/api/docs/guides/spot-rest-ratelimits and /guides/global-intro | 2026-12-04 21:39:37 MST | 200 | ratelimits `472808f1d99225c595b847bc35b08fc1ff42b54ecdcdd6d06f6e98e3b6fd0894` / intro `662c6ec0286d27b1beab23176ffc6213fe05f47dc95e4e80856c87e0a49c280a` | Docs describe per-IP REST rate limiting for public calls; exact public counter text not extracted (not measured). One call per snapshot is far below any published limit. |
| https://www.kraken.com/legal | 2026-12-04 21:39:37 MST | 200 | `e252dbd0d72da55b8364de8ae7e9311f7dfba45bff9591c9a04f6b435f9fc5be` | 600 KB page saved; Terms of Service not read clause by clause (not measured). |
| https://api.exchange.coinbase.com/robots.txt | 2026-12-04 21:44:32 MST | 401 | `9164bc05d19422ae7dacc48e15cb74d7678a51fcbec16cd259a55863cace8cea` | 401 body, not a rules file. |
| https://docs.cdp.coinbase.com/exchange/rest-api/rate-limits | 2026-12-04 21:44:33 MST | 200 | `b0020fcd6f43b5ed9cabf537ea4aaba6c37bb4439a2e6fc28376f4747ca0d9a9` | "Public endpoints are throttled by IP"; 10 requests per second per IP, bursts up to 15. Ticker doc (`...getproductticker`, sha `2d26db252497a5b6287bb0a2bf5b3b256795cdbd526cc4f890123a4a94414a70`) lists it as a public market-data endpoint. |

## Verdict: PASS WITH CONDITIONS
Documented public keyless endpoints, one call per snapshot, honour 429, internal archive only, no republication. Disclosed gap: the full Kraken and Coinbase terms of service were not read clause by clause; if Overseers want that read before use, the price stamp can be switched to the Kraken OHLC already collected by daily_pull.py (not measured whether its timing is close enough).
