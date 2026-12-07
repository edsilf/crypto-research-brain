---
date: 2026-12-03
topic: Pulse deep-dive F — the 8no0x8 account behind the "Pulse Desk" post: posting rhythm and profit-claim pattern (beyond the single-post review in batch 03)
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: ACCEPT the finding (scheduled template feed). REJECT every P&L claim as evidence.
evidence_strength: hype (source credibility check; nothing here tests the pulse idea itself)
---

# Change log (revision 2026-12-03)
- Count corrected to **23 original posts**. Two of the 25 API results are link-only self-thread replies (`replied_to` the account's own post): 2026-11-21 19:30:00 UTC (id 2124223824883224613) and 2026-11-19 13:38:05 UTC (id 2123410485727117494). Rechecked from my saved API response (O2/O3). **16 of 23 at exactly 19:30:00 UTC; 20 of 23 between 19:30:00 and 19:31:10.** The old "17 of 25 / 21 of 25" is withdrawn.
- Wording: the API call excluded retweets but returned these two replies, so "replies/reposts excluded" was wrong.
- 2026-12-03 23:30 MST (cross-check raw/research/2026-12-04-crosscheck-backup-deep-dives.md, P4.5): the cross-check reports 18 of 27 posts at exactly 19:30:00 UTC (22 of 27 in 19:30:00–19:31:10) for Nov 14–Dec 3. **Not reproduced:** my re-pull at 23:28 MST (X API get_users_posts, user 1501686387774476295, 2026-11-14T00:00Z–2026-12-04T00:00Z, retweets and replies excluded; one page of 25, next page empty) again returned 25 items = 23 originals + the same 2 self-replies. That gives 16 of 23 (17 of 25 with replies) at exactly 19:30:00 and 20 of 23 in 19:30:00–19:31:10. The counts above are kept and the discrepancy is noted. **Confirmed:** at least one post fell in 19:30:00–19:31:10 UTC on each of the 20 days Nov 14–Dec 3. Saved: <workspace>/backup-pulse-work/8no0x8_posts_recheck_2026-12-03-2328.txt.

# Plain-English summary
Batch 03 took apart the single post the Owner shared (x.com/8no0x8/status/2128572480688160982, 2026-12-03 19:30:01 UTC = 12:30 PM MST). I pulled the author's recent timeline via the X API: 25 items, of which 23 are original posts and 2 are link-only self-replies (Nov 14 → Dec 3, 2026) to see whether the "Pulse Desk" is part of a track record or a content template. It looks like a **scheduled content feed**. 16 of 23 original posts went out at exactly 19:30:00 UTC (12:30 PM MST), and 20 of 23 between 19:30:00 and 19:31:10. Nearly every post opens with a stock exclamation ("holy f*cking sh*t", "this is an actual f*cking gold", "I can't f*cking believe"). Several **different** trading systems are each credited with big wins in the same three weeks. Ironically, the account itself posts on a clockwork rhythm.

# Measured (my read of the X API, 2026-12-03 ~9:55 PM MST)
- User id 1501686387774476295. 25 items returned (retweets excluded), 2026-11-14 19:30:55 UTC → 2026-12-03 19:30:01 UTC. 2 are link-only self-thread replies, leaving **23 original posts**.
- Original-post times (n = 23): `19:30:00` ×16, `19:30:01` ×2, `13:30:00` ×1, `13:30:01` ×1, `19:31:10` ×1, `19:30:55` ×1, `13:38:02` ×1. The two self-replies were at 19:30:00 and 13:38:05.
- Trading-result claims in that window (quoted from post text):
  - 2026-11-28: "turned $358 into $13,316 · $25 per entry · 148 entries an hour" (Kalman filter "on the hype", memecoins). https://x.com/8no0x8/status/2126760538570948991
  - 2026-11-30: "A 16-year-old CS student in China just wired 64 agents into a single trading Grok Bot. His dashboard is sitting at +$184,434.36." https://x.com/8no0x8/status/2127394717138846030
  - 2026-12-01: "Only 14 tokens out of 2,722 … launches survived every filter … ran it for 9 days: +$6,531.40." https://x.com/8no0x8/status/2127847702092226800
  - 2026-12-03: Pulse Desk "+$82,738 → +$161,798 in four hours" (batch 03 review).
- Other posts in the window are GitHub-repo listicles and AI-agent productivity claims (e.g., "$20,000 billed" in 3 days, 2026-11-16).
- Impressions at fetch: the Pulse post 3,250; the account's most-viewed in the window 17,636 (2026-11-25 repo list).

# Classification
All P&L figures: **screenshot/dashboard claims** (class c). No wallets, fills, or code are linked in the posts I read. Each trailing link is a t.co short link; expanded URLs were not returned by the API call (not verified where they lead).

# Why it matters for the brain
- The same account credits a Kalman memecoin bot, a 64-agent desk, a 2,722-launch filter, and a heartbeat desk with wins within 6 days. That pattern fits engagement content, not one tested strategy.
- The pulse *idea* still stands or falls on our own tests (see the other backup-pulse files), not on this account.

# Test / follow-up
- None for trading. No contact with the author is planned or made. Any P&L claim stays REJECTED as evidence unless fills or wallet transactions appear publicly.

# Risks of this check
- 23 original posts is a short window. A scheduler doesn't prove anything is fake, only that it's templated content.
