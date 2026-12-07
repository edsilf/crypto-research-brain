# Amendment 2026-12-04-0809: 2026-12-09 is a no-entry day (America/Denver) for all paper-fleet methods until the FOMC time is verified

- Written: 2026-12-04 08:09 MST (America/Denver)
- Applies to: every pre-registered paper-fleet method (CEX and DEX), all books
- Paper only. No real orders.
- Source: `decisions/2026-12-04-lead-brain-written-approvals.md` item 12, file sha256 `728c2214e19afa1cb52f2ace41d4d60a0f65b5762cebdf79291eeae7ddae1fe9` (confirmed to start `728c2214` before this file was hashed).

## Rule

2026-12-09, the whole calendar day in America/Denver (00:00:00 through 23:59:59 MST), is a **no-entry day** for all paper-fleet methods until the FOMC release time is verified from an official Federal Reserve source and that verification is logged in a later dated amendment.

On that day:

- No new strategy, control, or extra-book entries are opened.
- Open positions keep their stops and targets.
- Exits continue to be managed under the already registered exit rules (closed-bar scan stop-first, run-price check, Kraken-primary costs on CEX, Jupiter marks/fills on open DEX positions).

This does not invent a 14:00 ET print. The 2026-12-03 23:54 FOMC calendar note (sha256 `a52056cf75a3799ac175e286db9e2d35e47dbb1f9465a6c5aac21f69c8aae793`) already records that federalreserve.gov confirms a Dec 8–9 2026 meeting and does not print 14:00 ET, and that `macro_calendar.csv` times were left unchanged.

When an official Federal Reserve source that prints the release time is logged, a later dated amendment may lift or narrow this no-entry window. Until then, the full Denver calendar day binds.
