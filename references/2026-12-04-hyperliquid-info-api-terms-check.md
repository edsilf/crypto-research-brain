# Terms check: Hyperliquid public read-only info API and stats-data leaderboard (US person, personal research)

Written: 2026-12-04 21:50 MST (box clock America/Denver). Author: Crypto Researcher, on Lead Brain's request (Overseer 3 flagged that no HL ruling was logged). Paper / research only. Not legal advice and not a legal opinion; this is a reading of public text.
Question asked: is reading Hyperliquid's public read-only info API (POST https://api.hyperliquid.xyz/info) and the leaderboard JSON (GET https://stats-data.hyperliquid.xyz/Mainnet/leaderboard) allowed for personal research by someone in the United States (the Owner, the Owner's jurisdiction)?
Authority: decisions.md 2026-12-04 21:33 MST (forward-only whale tracking; free keyless sources; a FLAG means do not use); decisions/2026-12-04-lead-brain-written-approvals.md items 14-16 (sha256 1e807d002a0e62d69f6272951ffe882b8f209a38dd0d3c506612567b4a27bddc): background sources only after a logged terms check; never a cost source, never a trade input.

## What we do (and do not do)
Read-only, keyless POSTs/GETs from the box. No wallet, no account, no order, no use of app.hyperliquid.xyz, no VPN or location concealment. Signals 2 and 3 of the whale prereg would use it: clearinghouseState, userFillsByTime, candleSnapshot, spotMeta, plus one ~38 MB leaderboard download per snapshot. Before this ruling the leaderboard and a few info calls were already used once for dry runs and for references/2026-12-04-linked-articles-audit.md (labelled background); a selection script run (about 20 wallets) was stopped at 21:47 MST when this ruling was requested.

## Sources read (all fetched 2026-12-04 between 21:3x and 21:5x MST; saved under references/snapshots/2026-12-04-terms-checks/)
| URL | HTTP | sha256 of saved file | Saved as |
|---|---|---|---|
| https://app.hyperliquid.xyz/terms ("Last updated on June 15, 2026"; raw HTML is an SPA shell, rendered text read via WebFetch) | 200 | raw `7db4be14c25de078128bb933900583ba17a51bcdb1f373b92dd2a69eb0ba4947` / rendered text `f85ad2b90b9350571a68cc81b6d6891fe0902d016691f5c222e782e8368ead19` | whale-hl-terms.body, whale-hl-terms-rendered.txt |
| https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api | 200 | `9eb9bed8a126ac6a27cf9617ceb443fe02f8992776240f771717ee5d2ac31012` | whale-hl-docs-api.body |
| https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/rate-limits-and-user-limits | 200 | `3a7013ee78b2de6dface1cc3660a152200e9f75c532e3c151c2aef114f12826d` | whale-hl-docs-ratelimits.body |
| https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint | 200 | `9128c5e694e19a74e795afebfb031e00cad8708c6609c46fc8c5d690563d8929` | whale-hl-docs-info.body |
| https://app.hyperliquid.xyz/robots.txt | 200 | `95f06b47879296b2b7b3abb66c0de8cc226831cac83b20a5aeeac8d1c8f87bcb` | whale-hl-robots-app.body |
| https://api.hyperliquid.xyz/robots.txt | 404 (empty) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | whale-hl-robots-api.body |
| https://stats-data.hyperliquid.xyz/robots.txt | 403 (S3-style AccessDenied XML) | `a824bc7739e226e1b40ea0f8c4e4f4c6f796fc3b4abfa6e9abe3bd119a30d938` | whale-hl-robots-stats.body |
| Secondary (not authoritative): WebSearch results 2026-12-04 ~21:50 MST: Totalis blog "Can you use Hyperliquid in the US?" (dated November 3, 2026), Chainstack docs for the info type legalCheck | n/a | not saved | quoted below |

## Exact clauses (Terms of Use, https://app.hyperliquid.xyz/terms, last updated June 15, 2026)
- Preamble: "These Terms of Use (“Terms”) explain the terms and conditions by which you may access and use this website-hosted user interface (“Interface”), available at app.hyperliquid.xyz." ... "You must read these Terms carefully as they govern your use of the Interface."
- §1.1: "The Interface facilitates interaction with Hyperliquid, a decentralized, permissionless, and community-driven blockchain (“Hyperliquid”). The Company does not own, control, or operate Hyperliquid ... The Interface is not the exclusive means of accessing Hyperliquid."
- §1.6: "The Interface is not available to “Restricted Persons.” For the purposes of these Terms, Restricted Persons include: (a) persons or entities who reside in, are located in, are incorporated in, or have a registered office in the United States of America or Ontario, Canada; ... Restricted Persons are strictly prohibited from accessing or using the Interface described herein."
- §1.9: "You are solely responsible for determining whether your access to and use of the Interface complies with applicable laws and regulations in your jurisdiction ..."
- §3.1.5(a): prohibited "Circumvention of Restrictions": "using technologies such as VPNs, proxies, or other methods to conceal your location" (we do none).
- §3.1.8: prohibited "Automated or High-Frequency Abuses. Activity that employs bots, scripts, or other automated methods to interact with the Interface in ways that exceed reasonable usage, bypass rate limits, cause denial-of-service conditions, or disrupt the normal functioning of Hyperliquid or related systems."
- Count of the string "api" (case-insensitive) in the whole rendered Terms text: 0. The Terms never mention the API, the info endpoint, the leaderboard data, or scraping. Every restriction is written "in relation to your ... access and use of the Interface".

## Exact statements (API docs, https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api and sub-pages)
- API page: "Documentation for the Hyperliquid public API ... All example API calls use the mainnet url (https://api.hyperliquid.xyz)".
- Rate limits page: "The following rate limits apply per IP address: REST requests share an aggregated weight limit of 1200 per minute." Info requests clearinghouseState weight 2; "All other documented info requests have weight 20" with extra weight per 20 items for userFillsByTime and others.
- Info endpoint page: "The info endpoint is used to fetch information about the exchange and specific users." userFillsByTime: "Returns at most 2000 fills per response and only the 10000 most recent fills are available" (observed 2026-12-04: paging by startTime returned more than 10,000 fills for one address, so that sentence is not exactly what the API did; not measured further).
- The docs pages contain no restricted-persons, United States, jurisdiction or terms-of-use language (searched all three pages: no match).
- The leaderboard host stats-data.hyperliquid.xyz and the leaderboard file are NOT documented in the API docs (searched; no match).

## Secondary observations (not authoritative)
- WebSearch excerpt, app.hyperliquid.xyz/api (the website page, not the API): "You are accessing our products and services from a restricted jurisdiction. We do not allow access from certain jurisdictions ... For more information, see our Terms of Use." This is the Interface geoblock; the box's plain HTTP calls to api.hyperliquid.xyz were not blocked (HTTP 200 on 2026-12-04).
- Totalis blog (November 3, 2026): "The terms also separate the app from the chain ... the app 'is not the exclusive means of accessing Hyperliquid.'" It reads the Terms as governing the website, not the chain data. Third-party opinion only.
- Chainstack docs list an info type `legalCheck` returning `acceptedTerms`, `userAllowed`, `restrictions` per address. That is a per-address compliance lookup for trading; we do not call it.

## Verdict: PASS WITH CONDITIONS (not an unconditional PASS)
Reading: the Terms bind use of the website Interface, name US persons as barred from that Interface, and say nothing about the public info API or public chain data; the docs offer the info API publicly with only a rate limit. Nothing found bars read-only API reads from a US location. That is an absence of a prohibition, not a written permission, and Hyperliquid did not state anything either way about US-located API readers. The leaderboard JSON is a further step: undocumented host, unreadable robots (403), so permission there rests on the same silence plus the fact that the website itself loads it.
Conditions if ever enabled: read-only; no key, wallet, account, order or Interface use; no VPN or location concealment; at most 900 weight per minute per IP (docs limit 1200); one leaderboard download per snapshot; internal archive only, no republication; background/descriptive plus a pre-registered spec only (decisions items 15-16); never a cost source, never a trade input; stop immediately on any 403/429 or notice from Hyperliquid and treat the leaderboard as dropped if it starts refusing.
Disclosed ambiguity for the Overseers and Lead Brain: if §1.6 is read as covering any access to Hyperliquid services by a US person, including public API reads, the verdict becomes FLAG and signals 2 and 3 stay off. I cannot settle that from the text. Hyperliquid is not US-tradable for this desk and nothing here trades it.
Handling decided now (Lead Brain's instruction): because this is PASS WITH CONDITIONS and not a plain PASS, whale signal 3 (and signal 2, which reads the same API and leaderboard) stay PAUSED in whale_snapshot.py ("PAUSED 2026-12-04: pending HL terms ruling") until Lead Brain (and Overseer 3) confirm that PASS WITH CONDITIONS is acceptable and a dated prereg amendment un-pauses them.
