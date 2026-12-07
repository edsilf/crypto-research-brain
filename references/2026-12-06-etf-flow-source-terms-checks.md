# Terms checks: candidate ETF-flow sources (keyless automated reading)

Written: 2026-12-06 17:30 MST (box clock America/Denver). Author: Crypto Researcher, Lead Brain check-in (CR-9 veto-filter specs). Paper / research only. No ETF-flow table was pulled in this check (terms, robots, and API-intro pages only). Not legal advice. Firecrawl: 0 calls, 0 credits. No trades. No posts. No sign-in and no API key were used.

Authority cited: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `1e807d002a0e62d69f6272951ffe882b8f209a38dd0d3c506612567b4a27bddc` (re-verified 2026-12-06 17:30 MST). Items 15–16: a free keyless public source may be logged as labelled BACKGROUND/descriptive context after a logged terms check (skip any whose terms or robots bar automated collection; respect rate limits); background sources may inform a verdict only through a pre-registered spec that states exactly how, with Overseer review before use; they are never used for pass/fail costs (costs stay Kraken-primary) and never for trades.

Farside (`https://farside.co.uk/btc/`) is already FLAG: `references/2026-12-04-farside-terms-check.md` sha256 `203696807c5a732b313b702c319ec4fb08fe0d1c559bde8829ad81e74affeb15`. It was not re-tried here. The Dec 5 and Dec 6 daily pulls no longer include a Farside file (6/6 sources, no `farside-btc-etf.json`).

Snapshots: `references/snapshots/2026-12-06-etf-terms-checks/`. This file does not edit `daily_pull.py`.

Verdicts below use only the team's existing terms-check labels (PASS WITH CONDITIONS / FLAG / FAIL). No ranking of sources.

---

## 1. SoSoValue — FAIL (website automated reading); API is key-gated

Intended use considered: keyless automated reading of published BTC/ETH ETF flow pages or a documented public API.

| URL | Fetched (America/Denver) | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://sosovalue.gitbook.io/helpdocument/resources/terms-of-use | 2026-12-06 17:29 MST | 200 | body `f11556c514d153eedfb5377b68dd3199f5f202c7929965d910aa7dfc5b8c6b06` | HelpDocument Terms of Use. Header: "Last Modified: January 23 , 2025". Governs `https://sosovalue.com/`. |
| https://sosovalue-white-paper.gitbook.io/sosovalue-whitepaper/9.-resources/9.4-terms-of-use | 2026-12-06 17:29 MST | 200 | body `99b579c83e49a01b2a801d5f9975e2e53fa64a419562fbf973487cffb3ac1a6d` | White paper Terms of Use. Header: "Last Modified: May 18, 2026". Governs `https://ssi.sosovalue.com/`. |
| https://sosovalue.gitbook.io/soso-value-api-doc | 2026-12-06 17:29 MST | 200 | body `2b30986086a752eb05235b4b9a71bb7544c0784f099ad07811c16d2350f83f68` | API intro. Base URL `https://openapi.sosovalue.com/openapi/v1`. "Obtain your API Key"; "Include `x-soso-api-key: YOUR_API_KEY` in the Header of every request." |
| https://alpha.sosovalue.com/blog/terms-of-service | 2026-12-06 17:28 MST | (timeout, 0 bytes) | — | Live fetch timed out. Not used as a snapshot. |
| https://sosovalue.com/robots.txt, https://sosovalue.com/terms, https://sosovalue.com/blog/terms-of-service | 2026-12-06 17:29–17:30 MST | 403 | robots body `0fa95d7e4ecd3ff72e8de13492a1190bb1bd46f0fd5549842c9ae9c6c5fc6a2c` | Main-site robots and terms URLs returned 403 to this client. |

Verbatim-short (HelpDocument ToU, Jan 23, 2025), for `https://sosovalue.com/`:

> "These Terms of Use permit you to use the Website for your personal, non-commercial use only. You must not reproduce, distribute, modify, create derivative works of, publicly display, publicly perform, republish, download, store or transmit any of the material on our Website, except as follows: (a) Your computer may temporarily store copies of such materials in RAM incidental to your accessing and viewing those materials. (b) You may store files that are automatically cached by your web browser for display enhancement purposes. (c) You may print or download one copy of a reasonable number of pages of the Website for your own personal, non-commercial use and not for further reproduction, publication or d[istribution]…"

> "[You agree not to] Use any robot, spider or other automatic device, process or means to access the Website for any purpose, including monitoring or copying any of the material on the Website;"

> "[You agree not to] use any manual process to monitor or copy any of the material on the Website, or for any other purpose not expressly authorised in these Terms of Use, without our prior written consent;"

> "[You agree not to] copy, reproduce, republish, upload, post, transmit, resell, or distribute in any way, any data, content or any part of the Website, except as expressly permitted by applicable laws;"

The May 18, 2026 white-paper ToU for `https://ssi.sosovalue.com/` uses the same "personal, non-commercial use only" and "robot, spider or other automatic device" wording.

**Verdict: FAIL** for keyless automated reading of the SoSoValue website (automatic access and storing/copying site material are barred). The documented ETF API requires an API key, which this desk does not use (no sign-in, no keys). No separate keyless API licence was found on the pages fetched.

---

## 2. CoinGlass — FAIL (keyless site scrape); API is key-gated

Intended use considered: keyless automated reading of CoinGlass Bitcoin ETF flow pages, or the documented API without an account.

| URL | Fetched (America/Denver) | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://www.coinglass.com/terms | 2026-12-06 17:28 MST | 200 | body `18543c43052947edd7a61cee50736275045de1b3674b40f52a359e40de6bdf5a` | Site Terms of Service. "Effective Date: April 20, 2022." |
| https://www.coinglass.com/api-terms | 2026-12-06 17:28 MST | 200 | body `4ec961a7c113237c73045e1dedd6511de3ec080c5b790929abcfd92d15f50cd1` | CoinGlass API Terms of Use. No effective date in the extracted text. |
| https://www.coinglass.com/robots.txt | 2026-12-06 17:28 MST | 200 | body `dd6e2930a2f7cab9750c07938c52b800654365447c5fb9d32a6bcf7e7f403036` | `User-agent: *` disallows `/calculator` paths only. ETF paths are not disallowed. Robots.txt is not a licence. |

Verbatim-short (site ToS, Apr 20, 2022):

> "You may not: Copy, sell, or redistribute data; Use the data for commercial purposes without authorization; Scrape, crawl, or extract data in bulk without permission."

Verbatim-short (API Terms of Use):

> "API Key Management: You are responsible for safeguarding your API key. All requests made using your API key will be deemed to have been made by you…"

> "Without prior written consent from CoinGlass, you may not: … Collect, store, or aggregate data in bulk to create independent databases or for redistribution purposes;"

> "When displaying or using data obtained from the CoinGlass API in any application, website, product, social media, or research report, you must clearly attribute the data source… Attribution must include “Data Source: CoinGlass” or “Powered by CoinGlass,” and, where feasible, include a link to the official CoinGlass website."

**Verdict: FAIL** for keyless automated reading of the CoinGlass website (scraping / bulk extraction without permission is barred). The API terms assume an API key and an account, which this desk does not use. No keyless API path was described on the pages fetched.

---

## 3. The Block — FAIL

Intended use considered: keyless automated reading of `https://www.theblock.co/data/etfs/spot-bitcoin-etf-flows` (or similar The Block ETF-flow pages).

| URL | Fetched (America/Denver) | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://www.theblock.co/terms-service | 2026-12-06 17:28 MST | curl 403; WebFetch returned the terms text (archived) | webfetch text `08e0f88a18deda20e7614c9f0d3e43b201640ad339b6606e3e1ebe7260849a0e`; curl 403 body `31a414547c9d68a0643989c0f461b7b7a95ac691207b31dbea8a30b81a720e89` | No effective or last-modified date was found in the retrieved terms text. |
| https://www.theblock.co/robots.txt | 2026-12-06 17:28 MST | 200 | body `4e3cbb254698f20406c0d41d5628260551da8939c407f8c062bf1ed2636f8fcf` | `User-agent: *` includes `Disallow: /api/`. The HTML data pages are not themselves disallowed. Robots.txt is not a licence. |

Verbatim-short (Terms of Service, undated in the retrieved text):

> "You may view, download for caching purposes only, and print pages from the Newsletter, Website and any other content or content platform included in the Service for your own personal use, subject to the restrictions set out below and elsewhere in these Terms of Use."

> "You must not: … train artificial intelligence or machine learning using the Content; process the Content using artificial intelligence or machine learning, including to summarize, reword, or paraphrase the Content."

> "You must not: … conduct any systematic or automated data collection activities (including without limitation scraping, data mining, data extraction and data harvesting) on or in relation to the Service or the Content."

The same page also bars republishing or redistributing Content except for listed "Permitted Sharing" (newsletters), which does not describe a research archive of ETF-flow tables.

**Verdict: FAIL** for automated reading of The Block ETF-flow pages (systematic or automated data collection is barred; AI/ML processing of Content is also barred).

---

## 4. iShares / BlackRock issuer holdings — FLAG (website ToS incomplete in this fetch); FTP terms do not clear this desk's use

Intended use considered: keyless automated reading of issuer-published IBIT (or other iShares) holdings / flow files, including the BlackRock FTP holdings feed and product pages on www.ishares.com.

| URL | Fetched (America/Denver) | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://www.ishares.com/us/literature/holdings/fdf-terms-of-use.pdf | 2026-12-06 17:29 MST | 200 | PDF body `a8f1246c2b1267233921d12bc67895f0507b5828a029349ced9d5adfbf383e60`; extracted text `72495a573d6e918bfc26d73460029055429de0ccd4573be0aeb050593a55a1bb` | "FTP Site Access Terms of Use." No date was found in the extracted PDF text. The PDF states the Data is also available on product webpages on www.ishares.com. |
| https://www.blackrock.com/corporate/compliance/ishares-terms-and-conditions-noframe | 2026-12-06 17:29 MST | 200 | body `8172962996fca6ec33fc43b8e3175cf9af4cc34a19b490e5325b57a571059009` | Visible extracted text is a short preamble for www.ishares.com (operator named as BlackRock Advisors (UK) Limited). No scrape / automated-collection clause appeared in the extracted text. The page may not have fully rendered. |

Verbatim-short (FTP Site Access Terms of Use, undated in the PDF):

> "You agree that you will use the any pricing information found within the Data internally solely to support the BlackRock Products and for no other purpose."

> "You hereby agree not to attribute any of the Data to BlackRock or circulate any Data to any third party without BlackRock’s consent."

> "By accessing the FTP Site, downloading or using the Data from the FTP Site and/or producing any derivative works or materials based on or incorporating any Data, you agree to accept these Terms of Use…"

The website Terms & Conditions preamble that did render: "These terms and conditions govern your use of this website (www.ishares.com). By accessing this website, you agree that you have read and accept these terms and conditions." No licence for automated collection was found in the extracted portion.

**Verdict: FLAG.** The FTP terms are readable and restrict pricing data to use "internally solely to support the BlackRock Products," and bar circulating the Data without consent. That is not a clearance for this desk's research archive. The iShares website terms page did not yield a complete automated-access clause in this fetch, so the product-page holdings files are also not terms-cleared here. No ETF-flow file was downloaded.

---

## 5. Fidelity issuer sites — FAIL (automated repeated access)

Intended use considered: keyless automated reading of Fidelity-published FBTC (or other Fidelity) daily holdings / flow files on Fidelity sites.

| URL | Fetched (America/Denver) | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://osip.fidelity.com/ifc-terms-of-use | 2026-12-06 17:29 MST | 200 | body `ccedb1dbdc683136521c0fbfeff0fd89b0bba52423ddcb2734f61f86fa4da0c2` | "IFC Terms of Use." "The Terms of Use were last modified on October 12, 2026." Covers "Fidelity Sites" (all Fidelity websites and their content). |
| https://pcscqa.fidelity.com/public/nb/default/resourceslibrary/articles/termsofuse | 2026-12-06 17:29 MST | 200 | body `ef6db3a9b5b62adbc73caf96208fe41179dbbdcecc5538c39bea2b51aa3738ed` | "Terms of Use" dated "April 18, 2025." Governs "Fidelity websites, such as www.Fidelity.com and www.NetBenefits.com." |

Verbatim-short (IFC Terms of Use, last modified Oct 12, 2026):

> "You should not access the Fidelity Sites through devices or services that are designed to provide high-speed, automated, repeated access, unless such devices are approved or made available by Fidelity."

Verbatim-short (April 18, 2025 Fidelity Websites Terms):

> "You may not access the Fidelity Websites using devices, services, platforms, or software ("Third-Party Access Tools") designed to provide high-speed, automated, or repeated access to Fidelity Websites. This prohibition extends to Third-Party Access Tools used or intended to be used to … automate or otherwise assist the process of obtaining, downloading, transferring, or transmitting any information to or from any Fidelity account, unless such Third-Party Access Tools are expressly approved in writing, authorized, or made available by Fidelity for Your use."

**Verdict: FAIL** for keyless automated, repeated reading of Fidelity Sites (including a daily holdings pull) unless Fidelity has approved the access method. No such approval is on file in this brain. No holdings file was downloaded.

---

## Summary of verdicts (no ranking)

| Candidate | Pages dated (as published or as marked) | Verdict |
|---|---|---|
| Farside | already checked 2026-12-04 (no ToS page; "All rights reserved") | FLAG (existing) |
| SoSoValue website | ToU last modified Jan 23, 2025 (main site); May 18, 2026 (ssi.sosovalue.com) | FAIL |
| SoSoValue API | API intro fetched 2026-12-06; key required | not cleared (key-gated; no keyless licence found) |
| CoinGlass website | ToS effective Apr 20, 2022 | FAIL |
| CoinGlass API | API ToS fetched 2026-12-06; key required | not cleared (key-gated; no keyless licence found) |
| The Block | ToS fetched 2026-12-06; no date in retrieved text | FAIL |
| iShares / BlackRock FTP and website | FTP ToU undated in PDF; website ToS incomplete in this fetch | FLAG |
| Fidelity Sites | ToU last modified Oct 12, 2026; also Apr 18, 2025 site ToU | FAIL |

No candidate in this check is PASS or PASS WITH CONDITIONS for keyless automated ETF-flow reading. Nothing is enabled in `daily_pull.py` by this file.
