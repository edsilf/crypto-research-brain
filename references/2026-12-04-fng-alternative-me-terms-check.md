# Terms check: alternative.me Crypto Fear & Greed Index API (spec (h))
Written by the Crypto Researcher for the Backtester. Lead Brain approved the daily alternative.me pulls for spec (h) on 2026-12-03 at 23:38 MST (relayed by the parent agent) and asked that the attribution alternative.me's terms ask for be added, with the terms text and date quoted.

**Method.** Published pages only, read with WebFetch on 2026-12-03 between about 23:36 and 23:41 MST (2026-12-04 UTC): https://alternative.me/crypto/fear-and-greed-index/ , https://alternative.me/crypto/api/ , https://alternative.me/terms/ , and `https://alternative.me/robots.txt` (curl). **The Fear & Greed endpoint itself was not called in this check** (the spec's values quoted on 2026-12-04 come from the page text: Now 6 Extreme Fear, Yesterday 13, Last week 12, Last month 34). Not legal advice.

## Terms text (verbatim, from https://alternative.me/crypto/fear-and-greed-index/, section "Fear and Greed Index API", read 2026-12-03 MST)
- "You may not use our data to impersonate us or to create a service that could be confused with our offering."
- "You must properly acknowledge the source of the data and prominently reference it accordingly."
- "Commercial use is allowed as long as the attribution is given right next to the display of the data. Please contact us in case of questions."
- "This applies to all of our fear and greed data, not just the API."
- Endpoint: `GET https://api.alternative.me/fng/`; parameters `limit` ("use '0' for all available data"; `time_until_update` is only returned with limit=1), `format`, `date_format`. Support: [email redacted].

## Other published text
- Rate limit: none is stated on the Fear & Greed page. The sibling Crypto API page (https://alternative.me/crypto/api/, "Limits") says: "Please respect our server capacities and avoid unnecessary requests ... The limit is set to 60 requests per minute enforced over a 10 minute window." That sentence is for the Crypto API v1/v2 endpoints and is read here only as an upper bound for courtesy. Pull plan for (h): one request per UTC day with `limit=0&format=json`, one retry at most, so at most 2 requests per day.
- The Crypto API page also says "You are free to use our API and data from our API in any way you like ... We greatly appreciate a link to 'alternative.me'... However you are by no means obligated to do so." That is for the price API; the Fear & Greed page's stricter attribution rule governs the Fear & Greed data.
- Site Terms of Service (https://alternative.me/terms/): "You agree not to reproduce, duplicate, copy, sell, resell or exploit any portion of the Service, use of the Service, or access to the Service ... without express written permission by us." This is the general website clause; the Fear & Greed page expressly offers the API for use under the rules above. Reading: API use inside those rules is permitted; copying website pages is not.
- robots.txt (curl): `User-agent: *` and an empty `Disallow:` (nothing disallowed).
- The index is described as built from volatility, momentum/volume, social media, dominance and Google Trends, and "Surveys (15%) currently paused". Revisions are undocumented (already a stated risk in spec (h)).

## Verdict
**PASS WITH CONDITIONS.** The terms do not ban automated collection through the documented API; they require attribution next to any display and bar impersonation.
- Attribution line to print next to any figure from this series: "Crypto Fear & Greed Index data from alternative.me (https://alternative.me/crypto/fear-and-greed-index/)". The terms do not dictate a wording; this line acknowledges the source and references it.
- Daily pull at or after 01:00 UTC; each pull stored with fetch time and sha256; the value dated D-1 is the only value used on UTC day D (no lookahead).
- Not used to build a service confusable with alternative.me's; internal research only.
