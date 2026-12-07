---
date: 2026-12-03
topic: Deribit terms check — may a US-based person run a keyless public market-data job (BTC options RR/ATM IV)?
author: Backup Crypto Researcher
status: verdict = NOT ALLOWED / at best unclear → NOTHING COLLECTED
sources_fetched: 2026-12-03 ~23:08–23:09 MST; copies + SHA256SUMS in raw/research/sources/deribit/
---

# Verdict
**Collect nothing.** Deribit's Terms of Service bar *access to or use of* the Platform for anyone located in the United States. The Platform is defined as the application and its underlying infrastructure, and the API is an interface to it. The ban is not limited to trading accounts. Separately, the Terms prohibit "systematic or automated data collection", and they limit Market Data to personal use. An hourly scripted snapshot job run by a US-located user falls squarely inside these clauses. No Deribit endpoint was called; no `deribit/` quote folder was created.

# Clauses (verbatim; ligature gaps from PDF extraction repaired)
Source 1: Terms of Service Deribit (DRB Panama Inc.), https://statics.deribit.com/files/TermsofServiceDeribit.pdf. Fetched 2026-12-03 23:08 MST; copy `sources/deribit/TermsofServiceDeribit_2026-12-03.pdf` / `.txt`. The PDF shows no version date in its text.
- Scope (preamble): "These Terms of Service apply to the Website and all of your use of the Website and your use of any of our services … By accessing and using the Website and/or using any of our services in any manner, you acknowledge that you have read, understood and agree to these Terms of Service."
- Definitions (1.1):
  - "**Platform**: the application and underlying infrastructure made available by us which you can access remotely and where you can access your Account and trade Products".
  - "**API**: an Application Programming Interface with the Platform that enables you to externally manage your Account and trade Products".
  - "**Market Data**: any data concerning the trading of our Products, including but not limited to prices, indices, volume and positions that are made available by us via our Platform (including, without limitation, through the API)".
- **2.4 Restricted jurisdictions:** "The access or use of our Platform and the services we offer is not allowed if you are located, incorporated or otherwise established in, or a resident of: (i) the United States of America; (ii) the Republic of Panama; (iii) any other jurisdiction designated as a restricted area on our Website …"
- **4.6 Use of Market Data:** "The use of Market Data and/or Derived Data is for personal use only. You are not allowed to aggregate, resell, publish, forward or in any other way process Market Data and/or Derived Data (except for personal use) without explicit approval from us."
- **11.1(c), (h)** (warranties "when using your Account and/or the Platform"):
  - "(c) you are not a resident or representative of an entity in the sense of article 2.4 …"
  - "(h) you will not … conduct any systematic or automated data collection activities (including without limitation scraping, data mining, data extraction and data harvesting) on our systems".
- **13.2 License:** the access right is granted "under the condition that you comply with these Terms of Service". A US-located user fails 2.4, so no license applies.

Source 2: Deribit Support, "Restricted Jurisdictions" (updated October 06, 2026), https://support.deribit.com/hc/en-us/articles/25944487427741-Restricted-Jurisdictions. Fetched 2026-12-03 ~23:09 MST via WebFetch (curl got a Cloudflare challenge); copy `sources/deribit/restricted-jurisdictions_2026-12-03_webfetch.md`.
- "The access and use of our platform, and the services we offer, are not allowed if you are located, incorporated or otherwise established in, or a resident of, any of the jurisdictions in the overview below:" … "United States", "Virgin Islands (U.S.)", plus Canada, Japan, Puerto Rico, Guam, American Samoa and others.

Source 3: Restricted Jurisdictions Statement (corporate declaration, v9 Aug 2025), https://statics.deribit.com/files/StatementRestrictedCountriesDeribit.pdf. Fetched 2026-12-03 23:08 MST.
- "…you are not allowed to use our services within any of the countries in the list below" (incl. United States).

Source 4: Deribit API docs, "Access Scope", https://docs.deribit.com/articles/access-scope. Fetched 2026-12-03 23:08 MST.
- "If you only plan to use `public` methods, you can use the default scope values." This is technical only. No separate API terms page granting public-data access was found on the docs page, and nothing overrides ToS 2.4.

# Does the US restriction cover keyless API access, or only trading accounts?
- The wording of 2.4 is "access or use of our **Platform** and the services". The Platform is the remotely accessible application and infrastructure. Market Data is defined as data made available "via our Platform (including … through the API)", so calling the public API is access to and use of the Platform. The restriction is **not** worded as limited to opening an account or trading.
- Some clauses read as account-oriented: the API definition mentions managing an Account, 11.1 is framed "when using your Account and/or the Platform", and the 2.4 remedy is account termination. That is an ambiguity, not a permission. Nothing in the Terms affirmatively allows US-located keyless access. The brief's rule is "unclear or forbid → collect nothing".
- 11.1(h) (no systematic or automated data collection) and 4.6 (personal use only; no aggregating/processing without approval) would independently cover a scheduled snapshot job feeding a team research store.
- This is a reading of the Terms, not legal advice. Explicit written permission from Deribit ([email redacted]) would be the only clean route. That would be a message to an outside party, which needs the Owner's approval and is not sent.

# Alternatives (not implemented; for Lead Brain/the Owner to decide)
- Public crypto-options IV data from US-accessible venues or index providers, if their terms allow it (not checked here).
- Any vendor Deribit-derived data (e.g. an index licensed from Deribit) would need its own terms check.
