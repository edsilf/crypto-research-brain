# Terms check: Polymarket (international, polymarket.com: Gamma / CLOB / Data APIs) and Polymarket US (QCX LLC, public gateway https://gateway.polymarket.us), for the prediction-markets study

Written: 2026-12-05 ~00:08 MST (box clock America/Denver). Author: Crypto Researcher (executor). Paper / research only. Not legal advice.
Authority: The Owner via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u), item 4; approvals items 15-16 (logged terms check before any pull; FLAG/FAIL = do not use; background never a cost source or a trade input). Precedent for form: references/2026-12-04-hyperliquid-info-api-terms-check.md and Lead Brain's 21:53 ruling.

## Pages read
| URL | Fetched (MST) | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://polymarket.com/tos ("Effective as of August 11, 2026") | 2026-12-04 23:57:01 | 200 | `7e1ea87820317cedbdad24f2b4bb7b81b721cc3de088654ed00384da0e735ba0` | Read the scope, restricted-persons and prohibited-use sections. |
| https://help.polymarket.com/en/articles/13364163-geographic-restrictions | 23:57:54 | 200 | `3731f42b45363a8e9527aad32d7f04f06f8fdac2942793df77c920ce34994e4c` | "US / United States" in the blocked list. |
| https://help.polymarket.com/en/articles/15458828-website-vs-app-what-s-the-difference (June 25, 2026) | 23:57:54 | 200 | `c555b412efdb82948eaed24ada75c3137d529646f70b3344ffcf187489160cc9` | "Polymarket.com is not accessible for US residents. US users cannot deposit funds or place trades on the website." |
| https://docs.polymarket.com/api-reference/geoblock | 23:57:54 | 200 | `e273972feac2cafa4dad3283e67a35f9bde0a5388248fa45e4f329e4b20267ba` | Geoblock list referenced by the ToS. |
| https://docs.polymarket.com/polymarket-learn/trading/fees | 23:57:01 | 200 | `238e70b18eaf437c29bae8ac5d5f4015a72b22a9bba2c5d226842ea3819c32d5` | Fee formula and crypto rates. |
| https://polymarket.us/trust | 23:57:54 | 200 | `b9cc485ebede6da07c37ee41b2f17cdb44a79416bec5f71b6183e4f213ec5121` | "Polymarket US is a legal, federally regulated exchange ... registered with and regulated by the CFTC"; "*Trading currently not available in Nevada." |
| https://docs.polymarket.us/api-reference/introduction.md | 23:59:35 | 200 | `06c4cf2f0b34587683b3d99fa4e8f3a2ec0ec5785bdb0edef0d84d9df2353c7f` | "Use the public API to browse what's available on Polymarket US. No API key needed. ... If you're building something that displays market information - prices, odds, order books - this is all you need." |
| https://docs.polymarket.us/api-reference/price-history/get-price-history.md | 23:59:34 | 200 | `987df2f8dc0f269a458dc8609ada838a738cf8afc57559b700fa05c5db5ca0d9` | Keyless (security: []), timestamped book-derived display prices; "observe the 20 requests/second/IP public limit"; cache identical responses >= 30 s. |
| https://docs.polymarket.us/api-reference/rate-limits.md | 23:59:34 | 200 | `cb80260e5ebb37b4773ba2c93eb765d897c28f7888d0c8a7ff49ad0d0ebd5c7b` | Per-IP limits; back off on 429. |
| https://docs.polymarket.us/partners/onboarding/legal-agreements.md | 23:59:34 | 200 | `47c44bdfad443827f7a9b09b63a8ce6c6c711102889aa4083c0b9da2431bce53` | Five-document legal set for account holders ("No additional terms and conditions apply beyond these five"); none is an API-data licence for non-account readers. |
| https://www.polymarketexchange.com/files/legal/Website%20Terms%20of%20Use%20(2026.05.27).pdf | 23:59:24 | 200 | `44de3ddf7f42a77f6feee10594f8e1d7ead6e17e3c3c99ca94a80af90fefde0c` | Covers www.polymarketexchange.com (the exchange's legal site), not the gateway API by its own words. |
| https://polymarket.us/terms | 23:59:09 curl + WebFetch | 200 | `27f3c59b6e20ab9b24bf452eb06a512ee12cb867f954f317fbc06cd22386330a` | A referral/sign-up page, not terms. Polymarket US app terms for non-account API readers: NOT FOUND. |

## Polymarket international (polymarket.com and its Gamma/CLOB/Data APIs)
- ToS line: "USE OF THE SITE, PLATFORM OR TECHNOLOGY FEATURES FOR TRADING IS NOT PERMITTED BY PERSONS ... WHO RESIDE IN, ARE LOCATED IN ... THE UNITED STATES OF AMERICA". "If you are in a Restricted Jurisdiction ... you are only permitted to use the Content Features".
- Acceptance covers API use: "BY ACCESSING, INTERACTING WITH OR USING THE SITE, ANY FEATURE OR ANY OTHER INTERFACE (INCLUDING BY CONNECTING VIA AN API ...)".
- Prohibited: "Use any data mining tools, robots, crawlers, or similar data gathering and extraction tools to scrape or otherwise remove data from the Site, any other Interface, or Features"; also "Use any manual process to monitor or copy any of the material ... without our prior written consent".
- Data clause bars "Capital Market Clients" and data distributors; the Owner is a retail individual, so that clause alone would not bar us.
**Verdict: FLAG (do not pull).** A US person may use only the Content Features, and the anti-scraping and anti-monitoring clauses are broad enough to cover a scripted price-history pull. Disclosed: the Dec 4 linked-articles audit already read the Polymarket Data API and Gamma search once for the Dan1ro0 account (labelled background, before this ruling). Those numbers are kept as already-filed background. No new calls.

## Polymarket US public gateway (https://gateway.polymarket.us, keyless)
- The operator documents the gateway as public, keyless, and meant for apps that display prices, odds and order books. It publishes a per-IP rate limit for it.
- No terms written for keyless gateway readers were found. The exchange's Website Terms of Use (May 27, 2026) are for www.polymarketexchange.com and say: "The Site is intended only for your personal and non-commercial use", and ban "derivative works ... using prices published on the Site to settle your contracts outside of PMUS, creating indices that include such prices, or other uses of such prices to develop your own content." If someone reads those terms as covering the gateway, a stored calibration dataset is borderline "own content".
- US persons are the intended users. Only Nevada is excluded for trading (polymarket.us/trust), and we would not trade anyway.
**Proposed verdict: PASS WITH CONDITIONS, held for Lead Brain's ruling and Overseer 3's window, as with Hyperliquid.**
Conditions:
- personal, non-commercial research only;
- keyless GETs to documented public endpoints only (markets, events, BBO/order book, price-history, settlement);
- at most 2 requests a second, which is well under the published 20 a second, with each identical response cached for 30 seconds or more;
- back off on 429;
- private brain storage only, with no redistribution, no published index and no settlement use;
- no account, no app, no sign-in, no order.

If that Website ToU clause is read as covering the gateway, the verdict becomes FLAG.
**Until Lead Brain rules, no gateway call is made.** None was made for this check.

## Consequence for this study
Free point-in-time history that terms allow now: none. Kalshi is FAIL, Polymarket international is FLAG and Polymarket US is pending a ruling. So no descriptive calibration was run (n = 0, NOT MEASURED). The forward prereg names Polymarket US as its only snapshot source, and its clock starts only after a ruling and a dated amendment approving a logger.
