# Terms check: whale_alert posts read through the x MCP (whale signal 4)

Written: 2026-12-04 21:45 MST (box clock America/Denver). Author: Crypto Researcher. Paper / research only, not legal advice.
Authority: The Owner via Lead Brain, 2026-12-04 21:33 MST (decisions.md entry "the Owner approves pulse backtests and forward-only whale tracking"; task rules: free keyless only, never sign in, a FLAG means do not use). Items 14-16 of decisions/2026-12-04-lead-brain-written-approvals.md (sha256 1e807d002a0e62d69f6272951ffe882b8f209a38dd0d3c506612567b4a27bddc): other free keyless sources are BACKGROUND/descriptive after a logged terms check; they may inform a verdict only through a pre-registered spec with Overseer review (here: whale-forward-paper-prereg-20261204.md); never a cost source, never a trade input.

Our use: the pre-connected `x` MCP namespace (no sign-in, no key handled by us): `get_users_by_username` (once, id 1039833297751302144 for whale_alert) and `get_users_posts` (25 posts per call, hard cap confirmed by the tool: "max_results was lowered from 100 to 25"), about 6-7 calls per daily snapshot for 24 h of posts (145 posts in the 24 h dry run). Limits shown by the tool: 30 reads/minute and 1000/day; the dry run used 8 reads. Posts are parsed to numbers; only parsed fields and post ids are logged, not post text.

## Pages read
| URL | Fetched | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://developer.x.com/en/developer-terms/agreement-and-policy | 2026-12-04 21:39:39 MST | 200 | `3c736a9f990e05879d849ccbf751e08ea9326ccb63f0a9363d37831efe71470b` | Developer Agreement and Policy. Points that matter: offline copies of X Content must be kept current and deleted or modified when X deletes or modifies the post; publicly displayed Posts must keep integrity; no use of the API to measure X itself (aggregate X metrics, benchmarking); no public disclosure of research on policy-violating behaviour. Our use is internal, numeric, about on-chain transfers, not about X behaviour. |
| https://x.com/robots.txt | 2026-12-04 21:39:39 MST | 200 | `8307d26fa8e8042778d1c5e70f9034319685586978d2996e7d2863d43850883f` | Crawler rules for the website; we do not crawl x.com. |
| https://x.com/en/tos | 2026-12-04 21:39:39 MST | 200 | `c4364582203fbc233598ac1d81cfc62451d185c11efa3066083da05f31a76bd0` | Consumer ToS, page loaded (JS shell, 170 KB); not parsed clause by clause. |
| https://whale-alert.io/terms and /robots.txt | 2026-12-04 21:39:39 MST | 404 | `746b9681b88ca8bd3d4f26c34cf171a386c6bad7196401d32f17c4ba8c3c11c4` | Page not found: Whale Alert's own terms were NOT read. We do not touch whale-alert.io or its API; only its public X posts. |

## Verdict: PASS WITH CONDITIONS
Conditions: read-only via the connected x tools; stay well under 30/minute and 1000/day; keep only parsed fields plus post ids (so a deletion can be honoured by removing a row), never post text and never republish posts; no public disclosure; internal paper archive; descriptive plus the pre-registered signal 4 spec only; never a trade input. Not read: Whale Alert's own terms (404) and the X consumer ToS in full. The tool is the Owner's pre-connected integration; it is the only way to read these posts here and no cron job can call it (see prereg: signal 4 needs an agent turn per snapshot).
