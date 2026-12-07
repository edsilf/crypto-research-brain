# Terms check: DexScreener (website Terms & Conditions and API Terms of Use)

Written: 2026-12-06 17:45 MST (box clock America/Denver). Author: Crypto Backtester. Overdue check: due 17:00 MST on 2026-12-04 (COMMON allowlist note in backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md; still marked MISSING in raw/research/researcher-backlog.md as of 17:31 MST today). Research / paper only. Not legal advice. Firecrawl: 0 calls. No trades. No posts. No sign-in and no API key were used. No DexScreener market-data API endpoint was called. This file does not edit paper-fleet code or re-allowlist the host.

**Verdict: OK-with-limits** (team label: **PASS WITH CONDITIONS**) for documented, keyless, rate-limited use of the public DexScreener API (`https://api.dexscreener.com`) for private research and backtesting. Website scraping of `https://dexscreener.com` is **not cleared**. This check does not, by itself, put DexScreener back on the paper-fleet allowlist or change a cost rule; that would need a separate allowlist decision after this filing.

Snapshots: `references/snapshots/2026-12-06-dexscreener-terms-check/` (index in `SNAPSHOTS.tsv`). Fetch window: 2026-12-06 17:42:43–17:45:04 MST, plain curl (no proxy, no header spoofing), plus a WebFetch read of the official docs pages already captured by curl.

---

## How DexScreener is used in this brain

The paper fleet previously called `https://api.dexscreener.com/tokens/v1/solana/{mints}` for pair mids, liquidity/volume filters and memecoin rotation (see `backtests/paper-fleet/fleet/data.py`). On 2026-12-03 at 23:53–23:54 MST, DexScreener was dropped because it was not on the Researcher allowlist and its terms had not been checked (`backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md`; the HTTP layer refuses any host containing "dexscreener"). Historical DexScreener marks were kept and labelled in `backtests/paper-fleet/data/SOURCE-LABELS-2026-12-03.md`. The 2026-12-04 DEX-cost terms check stated that DexScreener "is NOT among the three sources approved today and its terms were NOT checked here." No current production pull uses DexScreener. This note fills the missing terms check only.

---

## What was read (2026-12-06, 17:42:43–17:43:48 MST)

Official terms and API docs live on `https://docs.dexscreener.com/` (GitBook). Markdown versions are published by appending `.md` to the page URL (stated in `https://docs.dexscreener.com/llms.txt`). Those `.md` files are treated as the official dated text. Quotes below are from those files; GitBook agent-instruction footers are not part of the terms.

| Document | URL | Last-updated date as published | HTTP | sha256 of saved body | Note |
|---|---|---|---|---|---|
| Terms & Conditions | https://docs.dexscreener.com/privacy/terms-and-conditions.md | **Last updated: April 26, 2025** | 200 | `0d7910fb56185916ff843547551ec11c00ed940f6347f9a43a2782e870d4e0a5` | Governs the Website / Platform at https://dexscreener.com and the App. HTML sibling also 200. |
| API Terms of Use Agreement | https://docs.dexscreener.com/api/api-terms-and-conditions.md | **Last updated: August 18, 2023** | 200 | `7fadc42677f4025da0615e0822f1a2bef3439a2a5996d4e85f16f8088cc7cba8` | Governs the API Services. HTML sibling also 200. |
| API reference | https://docs.dexscreener.com/api/reference.md and the HTML page | no last-updated date on the page | 200 | md `c16896e01173c3fd5c9d39b1d0102defeeb63b5dda4318e8dff4cc05449fc8a0`; HTML `9640ce3fda717c651febfb31a3b68979f1d7ed237107eca0cf8be64eacfcdcd3` | Per-endpoint rate limits. |
| OpenAPI spec linked from the API reference | GitBook file `openapi-spec.yml` (URL in SNAPSHOTS.tsv) | `info.version: 1.0.0`; no date field | 200 | `e40964ed9f7c598680b80abf4d296c23f20d67991735ada30c4a9a5ef5d12992` | Same rate-limit summaries for the pair/token paths. |
| Disclaimer | https://docs.dexscreener.com/privacy/disclaimer.md | (header "Disclaimer"; no separate date line in the md body beyond the site ToS date on the HTML sibling) | 200 | `1322c0c09b7d9fc519870b277ffc5ccd0afa86102cac92d8523ed412e6a04ba6` | Incorporated by the website Terms. |
| Privacy Policy | https://docs.dexscreener.com/privacy/privacy-policy.md | **Last updated: April 26, 2025** | 200 | `09cc32659f4293f2fc1673817910f93106ecf434dc2f9a05e2fb5ea9d289bf97` | Incorporated by the website Terms. Read; not the basis of the verdict. |
| FAQ | https://docs.dexscreener.com/faq.md | no date | 200 | `c6b5f4bb6f266e3859fb767d8b753f00abf8b4ca8444430fb9eb9cc64fa53933` | Describes "our free API". |
| docs robots.txt | https://docs.dexscreener.com/robots.txt | n/a | 200 | `c948fdfc013d4c2807aa683253321230ee463831686cee2fd0e1e3b7704262e3` | `User-agent: *` / `Allow: /`. |
| api.dexscreener.com robots.txt | https://api.dexscreener.com/robots.txt | n/a | 404 | `76349265e5506d1eba164f3909bd48be1be581943493355b3aad7ddc8ad908b7` | Body is an Express-style "Cannot GET /robots.txt" HTML page. |
| dexscreener.com robots.txt, /terms, /terms-of-service, /legal | https://dexscreener.com/robots.txt and the three paths | not read | **403** | see SNAPSHOTS.tsv | Cloudflare "Just a moment..." challenge pages. **NEEDS_BROWSER** for those four URLs. Official terms were instead read from docs.dexscreener.com, which loaded. |

A full fetch table is in `references/snapshots/2026-12-06-dexscreener-terms-check/SNAPSHOTS.tsv`. WebSockets docs and boosting terms were also saved; they are not used in the verdict.

---

## Exact clauses (API Terms of Use Agreement, last updated August 18, 2023)

Quotes are from `api-terms-and-conditions.md.body`. The apostrophe in "Screener’s" is U+2019, as in the source.

**License and non-compete (section 1, Scope of Use):**

> You are granted a limited, non-exclusive, non-transferable, non-assignable, and revocable license to use the API Services and any updates. Users cannot utilize the API Services to construct, enhance, or market a product or service whose primary purpose is to compete directly with DEX Screener’s product or the API Services itself.

**Resale and third-party availability (section 2, Resell Restrictions):**

> You are prohibited from assigning, selling, marketing, licensing, or otherwise dealing in any way with the API Services for any unauthorized purpose, including but not limited to making the API Services, or any portion thereof, available for third parties.

**Ownership of the API and of data obtained through it (section 3, Licensing):**

> The Company continues to own all right, title, interest, and copyright in and to the API Services. Users do not gain ownership of any technological or intellectual property rights in or to the API Services or the data obtained through it.

This is an ownership clause. It does not, in the text read today, say that storing responses for internal analysis is forbidden. It also does not grant the user ownership of those responses.

**Commercial and non-commercial use; free and paid tiers (section 4, Commercial Use):**

> The API Services may be used for both non-commercial and commercial purposes, subject to the limitations set forth in this Agreement. Users have the option to choose between a free and paid version of the API Services, with the specifications, such as rate limiting and requests per second, detailed during the API Services checkout stage.

**Termination at will (section 5):**

> We reserve the right to suspend or terminate your access to the API Services and/or this Agreement, at our sole discretion, at any time, with or without notice, and without any liability to you.

**Modifications take effect on posting (section 8):**

> We may modify this Agreement at any time, with such modified terms effective immediately upon posting. By continuing use of the API Services, you accept and agree to be bound by such modifications.

No attribution requirement, no United States residency ban, and no clause forbidding automated calls to the documented API appear in this API Terms text. A required-attribution rule is **not stated**.

The FAQ (faq.md) says, of Discord bots: "We don't have any Discord bots yet, but you can always build your own bot using our free API" (linking the API reference). That is a published description of a free API, not a substitute for the API Terms.

---

## Published API rate limits and keyless access

The API reference names the host `https://api.dexscreener.com`. The linked OpenAPI file (`info.title: DEX Screener API`, `info.version: 1.0.0`) has no `securitySchemes` block and no root `security` requirement. Per-endpoint published limits, taken from the OpenAPI summaries (and confirmed on the API reference HTML), are:

- **60 requests per minute:** token-profiles, community-takeovers, ads, token-boosts, and orders paths.
- **300 requests per minute:** `/latest/dex/pairs/{chainId}/{pairId}`, `/latest/dex/search`, `/token-pairs/v1/{chainId}/{tokenAddress}`, and **`/tokens/v1/{chainId}/{tokenAddresses}`** ("Get one or multiple pairs by token address (rate-limit 300 requests per minute)"). That last path is the one the paper fleet used.

The API reference HTML and `api-reference.md` also list `/token-profiles/recent-updates/v1` and the `/metas/...` paths at 60 requests per minute; those three paths are not in the OpenAPI file saved today. See `RATE-LIMITS-EXTRACT.txt` (sha256 `4827532fd91d927f59da31d95a4216beedbd96a1be5690e36e02b16b47f1bb67`).

Section 4 of the API Terms says rate limiting and requests per second for free vs paid versions are "detailed during the API Services checkout stage." The numbers above are the limits published on the public reference and OpenAPI for these GET paths. A tighter paid-tier or checkout figure was not posted on the pages read, and no checkout was used.

---

## Website Terms (last updated April 26, 2025) — relevant to scraping the site, not to the documented API

The website Terms apply to the "Website (or 'Platform')", defined as "DEX Screener Inc.-provided services, excluding third-party services, accessible from https://dexscreener.com and the DEX Screener App." They incorporate the Privacy Policy and Disclaimer. The API has its own agreement, quoted above.

There is no general "no robots / no scraping" sentence in the website Terms text read today. Two prohibited-activity bullets bear on automated website use:

**Abusive Activity:**

> Actions which impose an unreasonable or disproportionately large load on Our infrastructure, or detrimentally interfere with, intercept, or expropriate any system, data, or information; transmit or upload any material to Our Services that contains viruses, trojan horses, worms, or any other harmful or deleterious programs; attempt to gain unauthorized access to Our Website or Services, other computer systems or networks connected to Our Services or Website, through password mining or any other means; use Our Services or Website or information of another party to access or use Our Services; or transfer Your account access or rights to Your account to a third party, unless by operation of law or with the express permission of Us.

**Abuse Other Users** (this bullet is about information *about others*, and names email addresses):

> … harvest or otherwise collect information from Our Website or Services about others, including without limitation email addresses, without proper consent.

**Intellectual Property Infringement** includes:

> use of Our intellectual property, name, or logo, including use of Our trade or service marks, without express consent from Us or in a manner that otherwise harms Us or Our brand; any action that implies an untrue endorsement by or affiliation with Us.

**United States Legal Compliance** (not a US-residency ban):

> You represent and warrant that (i) You are not located in a country that is subject to the United States government embargo, or that has been designated by the United States government as a "terrorist supporting" country, and (ii) You are not listed on any United States government list of prohibited or restricted parties.

`https://dexscreener.com` (robots.txt, /terms, /terms-of-service, /legal) returned HTTP 403 Cloudflare challenge pages to curl from this box. Those four URLs are **NEEDS_BROWSER**. Automated reading of the website was not attempted beyond that failed fetch. Website scraping is not cleared.

docs.dexscreener.com `robots.txt` allows `/` for `User-agent: *` and includes `Content-Signal: ai-train=yes, search=yes, ai-input=yes`. The API host has no robots.txt (404).

---

## Allowed uses, limits, and anything that would forbid our use

**Allowed (on the text read today), for private research and backtesting, via the documented public API only:**

- Section 4 expressly allows "both non-commercial and commercial purposes, subject to the limitations set forth in this Agreement." Private historical or paper research is inside the non-commercial side of that sentence. A documented keyless GET, inside the published per-endpoint rate limit, is the use the public API reference describes.
- No clause in the API Terms forbids automated access to the API itself. Website scraping is a different path and is not cleared.

**Limits (conditions of the PASS):**

1. Use only documented API paths on `api.dexscreener.com`. Do not scrape `dexscreener.com`. Honour the published per-endpoint rate limits (60 or 300 requests per minute as listed). Honour 429s if they appear. Stay well under the cap if several jobs share one IP.
2. Do not "construct, enhance, or market a product or service whose primary purpose is to compete directly with DEX Screener’s product or the API Services itself." A private backtest or paper screen is not such a product; a public DexScreener-like app would be a different question and is not authorized by this note.
3. Do not assign, sell, license, or "mak[e] the API Services, or any portion thereof, available for third parties." Internal storage in this brain for the Owner's team is the use considered here. Public redistribution of API responses, or offering the API (or a slice of it) to anyone outside the team, is not allowed on this text.
4. Do not claim ownership of data obtained through the API (section 3). Keep any retained responses labelled as DexScreener API data. Historical paper-fleet marks already have that label.
5. The license is revocable. Access may be suspended or terminated at DexScreener's sole discretion, with or without notice. Terms may change immediately on posting.
6. Do not use the DexScreener name or logo, or imply an endorsement, without their express consent (website Terms, Intellectual Property Infringement).
7. This terms check is not an allowlist. The paper fleet still refuses the host. Re-enabling a call would need a separate, dated allowlist decision and would have to stay inside the conditions above. No market-data request is made by this file.

**Nothing in the text read today forbids** the narrow use in condition 1–7 (private, keyless, rate-limited API reads for research and backtesting, no redistribution, no competing product). A clause that would make that use **NOT OK** was not found. The website ToS "expropriate any system, data, or information" bullet is quoted above and is not treated as a ban on the documented API; it is one reason website scraping is not cleared.

---

## What this does not do

- It does not enable DexScreener in `run_fleet.py` or any other puller.
- It does not call `/tokens/v1/` or any other market-data path.
- It does not decide paper trading. Paper trading still needs a passing test and the Owner's approval.
- It is not a reading of Boosting Terms, the mobile app privacy policy, or a paid-API checkout page.
