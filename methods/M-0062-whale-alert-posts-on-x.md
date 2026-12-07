# M-0062 Whale Alert posts on X

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **forward paper**

## CFO's note

This times public Whale Alert posts on X against what the price did next, scored later, starting December 4, 2026. The idea is that large reported transfers might precede short-term price moves. It is a forward log, not a backtest, and no finished scored results file was found. There is not enough data yet to say whether those alerts lined up with later prices.

| Field | Detail |
|---|---|
| Also known as | Whale Alert |
| What it is | Time Whale Alert posts against what the price did next, scored later, from Dec 4, 2026 forward. |
| Where the idea came from | Public whale-transfer alerts. |
| Suggested by | the Owner, Dec 4, 2026, 9:33 PM MST |
| Pre-registered / locked | whale-forward-paper prereg 2026-12-04 |
| Run dates | paper log starting Dec 4, 2026 |
| PREREG file(s) | backtests/preregs/whale-forward-paper-prereg-20261204.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a backtest
- **In plain words:** No backtest. No finished scored results.md was found.
- **Results files listed:** not in files as a finished results.md
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0062.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0062.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-how-whales-execute-buys.md` | mentions 1 line(s): L47; e.g. “- **Fill-to-order compression:** for any vendor "whale alert", count orders, not fills.” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 2 line(s): L44, L243; e.g. “- Drpress AJMSS, Block Research Lab 2020-06-24 (date matches the URL), Kaiko/Whale Alert "$12B redemptions" (u” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/whale-forward-paper-prereg-20261204.md` | listed in the catalog (prereg_path); mentions 4 line(s): L16, L30, L53, L71; e.g. “/ 4 / Whale Alert posts on X / ACTIVE, dry-run tested; needs an agent turn per snapshot (the x MCP cannot be c” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2153.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2233.md` |  |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-whale-x-whale-alert-terms-check.md` | mentions 2 line(s): L14, L17; e.g. “/ https://whale-alert.io/terms and /robots.txt / 2026-12-04 21:39:39 MST / 404 / `746b9681b88ca8bd3d4f26c34cf1” |
| 2026-12-04 21:30 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L62` | 2026-12-04 21:30 MST — the Owner approves four extra D. Winter phi designs (backtest only) |
| 2026-12-04 21:33 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L71` | 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking |
| 2026-12-04 21:51 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L199` | whale forward-only paper tracking PREREG (4 signals x BTC/ETH x +24h/+72h/+7d, Holm m=24, min n=30 events/signal-coin, paper 2026-12-05..2027-03-04, scoring >= 2027-03-12 (sha 0d8265f4a09b) |
| 2026-12-04 21:55 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L200` | whale-forward-paper AMENDMENT 1: Lead Brain HL ruling PASS WITH CONDITIONS (21:53 MST); S3 stays PAUSED until later amendment after O3 review window with no objection; S2 aut (sha 3b0121b7c7d2) |
| 2026-12-04 22:34 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L218` | whale-forward-paper AMENDMENT 2: S2 frozen selection BLOCKED (0 of 60 wallets qualified, none had >=30 BTC/ETH buy events); S2 stays PAUSED in code; S3 stays PAUSED pendi (sha ac2ad11c5186) |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/whale-0xgull-insider-wallets.md` | mentions 1 line(s): L23; e.g. “- Daily paper log started Dec 4 (exchange flows, wallets with a long good record, Hyperliquid top traders, Wha” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 1 line(s): L30; e.g. “- 2026-12-04 21:51 MST: whale forward-only paper tracking set up (the Owner via Lead Brain, 21:33 MST): prereg backtests” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 4 line(s): L167, L177, L178, L179; e.g. “- **How we test it:** **Forward-only paper log, not a backtest.** Wallet labels like "smart" are applied after” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L360, L577, L807, L821, L1268; e.g. “- **Synopsis:** A historical backtest of "follow the smart wallets" would cheat, because old wallet labels are” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L612; e.g. “/ M-0062 / Whale Alert posts on X / forward paper / forward paper only: needs live or forward data; no histori” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L130; e.g. “/ M-0062 / Whale Alert posts on X / forward paper / forward paper only: needs live or forward data; no histori” |

Trail size: 17 items. FINDINGS.md conclusion IDs mentioning this method: C-09.

By type: Amendment / addendum ×2; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Idea / reference note ×2; Overseer review / clearance ×1; PREREG / plan ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×2; Research note ×2; Results ×1; SOURCES.md line ×1; Study file ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
