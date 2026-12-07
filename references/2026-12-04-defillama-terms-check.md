# Terms check: DefiLlama stablecoins official public API

Written: 2026-12-04 08:10 MST (box clock America/Denver). Author: Crypto Researcher, Lead Brain 8 AM MST check-in follow-up. Paper / research only. The stablecoin chart endpoint was not called in this check. Not legal advice.
Authority cited: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `1e807d002a0e62d69f6272951ffe882b8f209a38dd0d3c506612567b4a27bddc` (verified 2026-12-04 08:08 MST; Lead Brain prefix 1e807d00…). Items 8–16: (8) PatternPlus coverage-only, CC BY 4.0; (9) macro W2 primary, W1 descriptive; (10) GeckoTerminal dropped (robots binding), MEV BLOCKED, 2%/side DEX floor binds; (11) Bitstamp/Gemini/OKX US keyless top-of-book may be logged as labelled descriptive context only, never a cost source, never decides a Kraken verdict, Crypto.com and Deribit and data.binance.vision stay off-limits; (12) 2026-12-09 is a no-entry day (whole calendar day, jurisdiction) until the FOMC release time is verified from an official Federal Reserve source and logged; (13) Binance.US hold — superseded by item 14; (14) the Owner approved Binance.US as background info (08:07 MST); item 13 hold lifted; global Binance remains banned; Binance.US keyless data is labelled background/descriptive (tighten-only only via the item 16 path); (15) any other free keyless public source may be logged as labelled BACKGROUND/descriptive context after a logged terms check (skip any whose terms or robots bar automated collection; respect rate limits); (16) the Owner clarified 08:07 MST: background sources (including Binance.US) MAY inform a verdict only through a pre-registered spec that states exactly how, with Overseer review before use; they are never used for pass/fail costs (costs stay Kraken-primary) and never for trades. Default remains descriptive context.

Our use in `scripts/daily-pulls/daily_pull.py` (`fetch_defillama`): `GET https://stablecoins.llama.fi/stablecoincharts/all`, once per daily run. This file does not edit `daily_pull.py`.

## Pages read (snapshots under `references/snapshots/2026-12-04-terms-checks/`)
| URL | Fetched (America/Denver) | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://stablecoins.llama.fi/robots.txt | 2026-12-04 08:06:48 MST | 404 | `76349265e5506d1eba164f3909bd48be1be581943493355b3aad7ddc8ad908b7` | HTML `Cannot GET /robots.txt`. No robots rules on the API host. |
| https://defillama.com/robots.txt | 2026-12-04 08:06:52 MST | 200 | `1d7188c396a799e9c184a07531c23d92674b9a8f93196c882b98aeffda2e3369` | `User-agent: *` / `Allow: /`. |
| https://defillama.com/terms | 2026-12-04 08:08:35 MST | 200 | `d2733fb9d9a68586f139c1ab27480ae5560408d99ce55e8ef0527618b58a3354` | Terms of Use, Effective Date: 24 June 2025. |
| https://api-docs.defillama.com/ | 2026-12-04 08:08:39 MST | 200 | `003fd506def1a87a2a023397ef366fbf33fed5922767102287dbff33e0cea30e` | Names free hosts, including `stablecoins.llama.fi`, as official and rate limited; they never read a key. |
| https://api-docs.defillama.com/llms-free.txt | 2026-12-04 08:10:33 MST | 200 | `629a032f878cd381bf659ce24437fb9c4de7387008caad2077529b1d1973678d` | Documents `GET /stablecoincharts/all` with base URL `https://stablecoins.llama.fi`. |

A numeric free-tier request cap is **not published** on the pages read (only that free hosts "are rate limited" and that 429 means the request belongs on pro-api). Honour 429. No key is used.

## Verbatim points (https://defillama.com/terms, clause 8)
"You may view the Site and its data under a limited licence; you agree not to: ... programmatically access any API other than our official public API; copy, scrape, harvest or otherwise exploit the Content & Data for commercial purposes without prior written consent; ... use robots, spiders or other automated means to access the Site for any purpose."
Clause 7 grants a "revocable, non-transferable, non-exclusive licence to access and use the Site for personal, non-commercial purposes." The official public API is carved out of the programmatic-access ban. "republish the data in any form without permission" is also prohibited.

## Verdict: PASS WITH CONDITIONS
`https://stablecoins.llama.fi/stablecoincharts/all` is a documented official free public API path, not a scrape of defillama.com. Clause 8 allows programmatic access to the official public API and bars robots against the Site. No robots file on the API host forbids the path.
Conditions: this official documented free path only (no Pro host, no API key, no site scrape); one GET per daily run unless a retry on 429/5xx; honour 429; internal paper archive only; no republication of the data; not a pass/fail cost source and not a trade input (items 15–16) unless a later pre-registered, Overseer-reviewed spec says exactly how. If Overseers read "commercial purposes" in clause 8 as covering this desk, pause `fetch_defillama` until written consent exists. That reading is disclosed; it is not applied as a disable in this block.
