# Deribit terms check for the 2026 lookback options leg (2026-12-04 11:38 MST)
Verdict: RESTRICTIVE. No Deribit data was pulled. Options leg = not measured.

Checked BEFORE any Deribit API request (no API call was made for this lookback).
1. Terms of Service PDF, https://statics.deribit.com/files/TermsofServiceDeribit.pdf (HTTP 200, fetched 2026-12-04 11:38 MST,
   saved as terms/deribit-tos.pdf, sha256 07d88541a03065b829c6fb5b3e7699ea910ece9f4dcef3417a19922a3826a33b; the PDF says its
   latest changes were made on 29 January 2021). Article 2.4, verbatim:
   "2.4. Restricted jurisdictions: The access or use of our Platform and the services we offer is not allowed if you are
   located, incorporated or otherwise established in, or a resident of: (i) the United States of America; (ii) the Republic
   of Panama; ..."
   Article 11.1(c): when using the Platform you warrant that "you are not a resident or representative of an entity in the
   sense of article 2.4 of these Terms of Service".
2. Restricted Jurisdictions page, https://support.deribit.com/hc/en-us/articles/25944487427741-Restricted-Jurisdictions
   ("Updated October 06, 2026"; curl from the box got HTTP 403; content read via web search): lists "United States".
3. The terms do not grant a separate public-data or personal-use licence that would carve the public API out of "access or
   use of our Platform". Standing team position agrees: decisions/2026-12-04-lead-brain-written-approvals.md item 11
   ("Deribit and data.binance.vision stay off-limits"); references/2026-12-03-venue-alternatives.md (off-limits, ToS 2.4).
Free historical option data was also not verified (earlier Overseer 1 note: Tardis free files are first-of-month only, raw
replay paid). Needs a decision from Lead Brain/the Owner before any options data source is used.
