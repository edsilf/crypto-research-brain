---
date: 2026-12-03
topic: Whale lineage, deeper. The funding route right before an informed-looking entry (fresh wallet, test transfer, probe-then-scale, single-target concentration, fast exit), and why amount-matching attribution fails. Wallet level only.
author: Backup Crypto Researcher
status: backup revision 2026-12-03 (after Overseers 1/2/3; REJECT for money, offline forward log allowed)
revision: 2026-12-03
overseer_verdict: REJECT for trading (Overseers 1 and 3); research feature, forward-logged, wallet level only. No alert to the Owner as a trade cue.
binance_us_execution: none. Cases are Hyperliquid perps and Polymarket. Neither is executable on Binance.US. No path.
builds_on: batch 02 funding-source tracing (backward funder walks). This file is about funding timing relative to a big entry.
evidence_strength: anecdote/claimed timelines (2 cases, selected on outcome); weak as a description, none as a tradable signal; false-alarm rate unknown
restriction: internal only; legal review before any wider use
---

# Change log (revision 2026-12-03)
- 22:20 MST (kept): person names removed; wallet address shortened.
- Removed the DOJ release paragraph, its link and its quoted figures entirely, per Overseer 3 (strictest): next to the Case B timeline they let a reader rebuild a person-level link. No wallet in this file is linked to any person, case or charge.
- Removed the "early attribution appears to conflict with the later indictment" reading; it depended on the removed match. The CEX amount-match lesson stays at wallet level.
- Case A: dropped the "named person" phrasing; kept only ZachXBT's "unconfirmed theories" note. 0xb317 fills marked claimed, not reproduced.
- Evidence class lowered to anecdote/claimed (selection on outcome, no sample, no false-alarm rate). Overseer 3.
- Test design limited to an offline forward log at wallet level that measures false alarms. Trading-oriented tests removed.
- "Illegal" changed to "likely unlawful; counsel to confirm". Added binance_us_execution and verdict lines.
- 2026-12-03 23:30 MST (cross-check raw/research/2026-12-04-crosscheck-backup-deep-dives.md, W5.3): Case A's first post-event withdrawal corrected from 22:31 to **22:32:57 UTC** (0xb317, 9,999,999 USDC). Verified in my saved Hyperliquid ledger <workspace>/backup-whale-deep/hl_0xb317d2bc2d3d2df5fa441b5bae0ab9d8b07283ae.json (time 2025-10-10 22:32:57.411 UTC).

# Fresh-wallet funding before a big, well-timed entry

## Where this came from (the Owner and Lead Brain)
The Owner told Lead Brain he had heard of whale groups that "all just kind of coordinate when to buy, sell" and called it "insider trading market manipulation type stuff" (Lead Brain transcript t23u/t24u). He also asked for "the lineage of where the buys come from" (t78u).

## Plain-English summary
In two well-known, after-the-fact cases, the trader did not use an old wallet. A new one was funded shortly before, sometimes with a tiny test transfer first. The entry came as a burst or a short probe-then-scale ladder, in one direction, followed by a fast exit. That shape is visible on public chains afterwards. Three cautions dominate: these wallets were found because they were right (selection on outcome); amount-and-timing matching through an exchange does not show who controls a wallet; and nobody has measured how many fresh wallets show the same shape before nothing happens.

## Case A: Hyperliquid BTC/ETH shorts before the Oct 10, 2025 tariff post (hops re-checked by me and by Overseers 1–3; full table in the worked-traces file)
- BTC-short wallet 0xb317d2bc… had exactly one Hyperliquid ledger entry before 2025-10-10 00:00 UTC: an 80,000,000 USDC deposit at 2025-10-09 16:39:54 UTC [10:39 MST]. Its USDC came from 0x4f9a37bc… about five minutes earlier (Arbitrum block 387769482).
- 0x4f9a37 first received a 100 USDC test transfer (2025-10-08 02:27:23 UTC), then 153,688,704 USDC 2.5 minutes later and 210,183,741.76 USDC at 05:58:10 UTC, all from 0x757f88e9….
- ETH-short wallet 0x2ea18c23… was not fresh (86 ledger entries before Oct 10). Funded 30,000,000 USDC at 03:08:18 UTC Oct 10, deposited 03:18:59, first short fill 03:49:47 UTC [21:49 MST Oct 9].
- Reported by others (claim, not reproduced): The Block quoted Coffeezilla saying the BTC wallet's last short came at 20:49 GMT, one minute before the tariff post (https://www.theblock.co/news/markets/2025-10-12-hyperliquid-whale-who-made-150-million-with-short-bet-opens-new-160-million-short-374290, 2025-10-12). The free fills endpoint returned 0 fills for this wallet in my pull and on a live re-pull (2026-12-03 22:30 MST).
- Attribution: ZachXBT called the person-level theories "unconfirmed theories" (same article). Specter: "While I can't confirm 100% since most inflows came from CEXs" (https://threadreaderapp.com/thread/1977012871386325172, 2025-10-11). No person-level link is kept.

## Case B: Polymarket contracts on a January 2026 political-event outcome in Venezuela (third-party published timelines; UNVERIFIED; not re-traced by me)
- Wallet 0x31a56e… (as published by third parties; not attributed to anyone): "funded: December 26, 2025 at 21:13 UTC", a "$96 probe", then $1k → $5k → $6k → $7k, and a "final $20k push" between 01:38 and 02:58 UTC on Jan 3, 2026, about 3 hours before the event resolved in public news (108 Capital, https://108capital.substack.com/p/something-did-happen, 2026-01-05). Total in about $32.5K and cashout $436,759.61 per a second third-party newsletter (URL withheld pending legal review: its slug asserts an identity). A third research write-up (4pillars FP Research, 2026) reports the same timeline; its URL is withheld for the same reason. 108 Capital also shows a "sleeper" wallet funded Dec 29 that deployed $25,090 "in 6 minutes", and a "patient sniper" funded Dec 24 with exactly one trade.
- **Amount-matching lesson (wallet level):** a public tracker relayed, on 2026-01-05, an analyst's claim matching this wallet's funding to a near-identical SOL amount sent to the same exchange about 23 hours earlier by a different wallet. **Source removed pending legal review** (its headline names a person). A CEX amount-and-timing match is not evidence of control: similar-size deposits and withdrawals at an exchange are common and unlinked. Class: claim.

## The recurring shape (from A and B; descriptive, selected on outcome, not a detector)
1. New or near-new wallet on the venue.
2. Funded hours to days before; sometimes a tiny test transfer first (A: 100 USDC, then about $364M).
3. Burst entry (A: thousands of fills; B "sleeper": 6 minutes) or a short probe-then-scale ladder (B: $96 probe, then about $20K in the last 80 minutes).
4. One direction, one narrow cluster of markets.
5. Fast exit (A: withdrawals from 2025-10-10 22:32:57 UTC in about $10M chunks (first: 9,999,999 USDC by 0xb317); B: cashout the same day).

## Allowed test (offline, forward-logged, wallet level only, no money)
- Log, going forward, wallets on Hyperliquid (free info API) or Polymarket (free Gamma/Data APIs) whose first deposit came ≤48 h before a **scheduled public** event or a ≥5% BTC 1-hour move, with position size and direction. Record the later outcome.
- Compare with the same count in random non-event hours. The output is the **false-alarm rate** (fresh, large, directional wallets per hour with nothing behind them). No names, no inference of identity, no alert to the Owner.
- Baseline warning: Nechepurenko (https://arxiv.org/abs/2605.02286, 2026-05-04, preprint) reports "Pre-event drift is mild, and short-window variants (30-min, 2-hour) are exactly zero" on the largest Iran-cluster contract.
- Prereg, hash and log before code.

## Risks
- **Selection on outcome:** both cases were found because they were right.
- **False attribution:** CEX and bridge hops make amount matching unreliable (case B). All Hyperliquid–Arbitrum hops pass through the bridge 0x2df1c51e…, a service address.
- **Bait wallets:** a fresh wallet opening a big public position can be a decoy for a squeeze.
- **Exit liquidity:** the informed entry is done before any alert (B: final buys about 3 h before the event).
- **Legal (MNPI):** following suspected insiders ahead of an event raises a material-nonpublic-information question. Likely unlawful in many settings; counsel to confirm. REJECT for money. This is the highest-risk file in the batch.
- **Privacy:** no person-level links, internal only.
- **Unknowns:** false-alarm rate: unknown (the key safety input). Whether any alert is fast enough to act on: unknown.

- 2026-12-03 22:52 MST (re-review leftovers, legal caution): Case B renamed to a neutral market description; dropped the identity-asserting URL slugs (4pillars, newsletter) and the Lookonchain link (headline names a person; source removed pending legal review). Wallet level only.
