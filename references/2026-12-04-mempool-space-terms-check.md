# Terms check: mempool.space hashrate and difficulty API

Written: 2026-12-04 08:10 MST (box clock America/Denver). Author: Crypto Researcher, Lead Brain 8 AM MST check-in follow-up. Paper / research only. The hashrate and difficulty API endpoints were not called in this check. Not legal advice.
Authority cited: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `1e807d002a0e62d69f6272951ffe882b8f209a38dd0d3c506612567b4a27bddc` (verified 2026-12-04 08:08 MST; Lead Brain prefix 1e807d00…). Items 8–16: (8) PatternPlus coverage-only, CC BY 4.0; (9) macro W2 primary, W1 descriptive; (10) GeckoTerminal dropped (robots binding), MEV BLOCKED, 2%/side DEX floor binds; (11) Bitstamp/Gemini/OKX US keyless top-of-book may be logged as labelled descriptive context only, never a cost source, never decides a Kraken verdict, Crypto.com and Deribit and data.binance.vision stay off-limits; (12) 2026-12-09 is a no-entry day (whole calendar day, jurisdiction) until the FOMC release time is verified from an official Federal Reserve source and logged; (13) Binance.US hold — superseded by item 14; (14) the Owner approved Binance.US as background info (08:07 MST); item 13 hold lifted; global Binance remains banned; Binance.US keyless data is labelled background/descriptive (tighten-only only via the item 16 path); (15) any other free keyless public source may be logged as labelled BACKGROUND/descriptive context after a logged terms check (skip any whose terms or robots bar automated collection; respect rate limits); (16) the Owner clarified 08:07 MST: background sources (including Binance.US) MAY inform a verdict only through a pre-registered spec that states exactly how, with Overseer review before use; they are never used for pass/fail costs (costs stay Kraken-primary) and never for trades. Default remains descriptive context.

Our use in `scripts/daily-pulls/daily_pull.py` (`fetch_mempool`): `GET https://mempool.space/api/v1/mining/hashrate/3d` and `GET https://mempool.space/api/v1/difficulty-adjustment`, once per daily run. This file does not edit `daily_pull.py`.

## Pages read (snapshots under `references/snapshots/2026-12-04-terms-checks/`)
| URL | Fetched (America/Denver) | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://mempool.space/robots.txt | 2026-12-04 08:06:42 MST | 200 | `c5dc4627bb07997a3e17c6ef367ccafafaaa07d7f0ae8b53d92141071befe1bd` | `Content-Type: text/html`. The body is the site's SPA shell (`<app-root>`), not a robots.txt rules file. No usable robots rules; `/api/` is not disallowed by a robots file. |
| https://mempool.space/terms-of-service | 2026-12-04 08:07:37 MST | 200 | `c5dc4627bb07997a3e17c6ef367ccafafaaa07d7f0ae8b53d92141071befe1bd` | Same SPA shell as robots.txt (identical sha256). The ToS text is not in the raw HTML. |
| https://mempool.space/docs/api/rest | 2026-12-04 08:07:40 MST | 200 | `c5dc4627bb07997a3e17c6ef367ccafafaaa07d7f0ae8b53d92141071befe1bd` | Same SPA shell. REST docs text not in the raw HTML. |
| https://raw.githubusercontent.com/mempool/mempool/master/frontend/src/app/components/terms-of-service/terms-of-service.component.html | 2026-12-04 08:09:23 MST | 200 | `aefa31c6e4a77e508acb5d1c3da1f393138ddfdc65fc475c659e2ef53fa0507e` | Published source of the ToS component used by the site. Updated: July 10, 2024. Used only because the live URL returned no text. |

A numeric published rate limit for the public REST API was **not measured** (the live docs page was an SPA shell; a guessed markdown path on GitHub returned 404).

## Verbatim points (from the published ToS component)
"The mempool.space website, the liquid.network website, the bitcoin.gob.sv website, their associated API services, and related network and server infrastructure (collectively, the 'Website') are operated by Mempool Holdings S.A. de C.V. in El Salvador."
"By accessing this Website, you agree to the following Terms of Service:"
The body is warranty and liability disclaimers, a no-advertising policy, a Bitcoin-only policy, and Mempool Accelerator terms. "WE MAKE NO GUARANTEE TO THE ACCURACY OF ANY DATA ON THIS WEBSITE, AND IT IS YOUR RESPONSIBILITY TO VERIFY ALL DATA OBTAINED FOR INACCURACIES AND OMISSIONS."
No clause in that component forbids automated use of the documented public REST API.

## Verdict: PASS WITH CONDITIONS
The live robots.txt is not a rules file. The ToS, as published in the project component that backs https://mempool.space/terms-of-service, covers associated API services and does not bar a documented public GET. Our use is two keyless GETs per daily run, internal paper archive only.
Conditions: only the two documented paths named above; honour 429 if one appears; no sign-in; no Accelerator or other write/pay endpoints; internal use; treat returned figures as unverified (per the ToS). Not a cost source and not a trade input (items 15–16) unless a later pre-registered, Overseer-reviewed spec says exactly how.
