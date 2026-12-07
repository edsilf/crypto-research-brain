# M-0060 Wallet lineage

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **forward paper**

## CFO's note

This watches wallets that appear to have a long record of buying near lows, but only from today forward. The idea is that a genuine long-term “bought the dip” record might be useful if it is not picked with hindsight. A backtest would cheat by using labels we would not have had at the time, so none was run. There is no historical verdict yet; results depend on the forward watch.

| Field | Detail |
|---|---|
| Also known as | wallets with a long record of buying near lows |
| What it is | Watch wallets with a long record of buying near lows, from today forward. |
| Where the idea came from | Lineage / smart-wallet observation, forward only. |
| Suggested by | the Owner, Dec 4, 2026, 9:33 PM MST |
| Pre-registered / locked | whale-forward-paper prereg 2026-12-04 |
| Run dates | paper log starting Dec 4, 2026 |
| PREREG file(s) | backtests/preregs/whale-forward-paper-prereg-20261204.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a backtest
- **In plain words:** No backtest (hindsight labels would cheat). Related Dec 3 lineage research items are listed separately.
- **Results files listed:** not in files as a finished results.md
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0060.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0060.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | PREREG / plan | `backtests/preregs/whale-forward-paper-prereg-20261204.md` | listed in the catalog (prereg_path); mentions 1 line(s): L14; e.g. “/ 2 / wallets with a long record of buying near lows (frozen list) / PAUSED 2026-12-04: pending HL terms rulin” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2153.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2233.md` |  |
| 2026-12-04 21:30 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L62` | 2026-12-04 21:30 MST — the Owner approves four extra D. Winter phi designs (backtest only) |
| 2026-12-04 21:33 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L71` | 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking |
| 2026-12-04 21:51 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L199` | whale forward-only paper tracking PREREG (4 signals x BTC/ETH x +24h/+72h/+7d, Holm m=24, min n=30 events/signal-coin, paper 2026-12-05..2027-03-04, scoring >= 2027-03-12 (sha 0d8265f4a09b) |
| 2026-12-04 21:55 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L200` | whale-forward-paper AMENDMENT 1: Lead Brain HL ruling PASS WITH CONDITIONS (21:53 MST); S3 stays PAUSED until later amendment after O3 review window with no objection; S2 aut (sha 3b0121b7c7d2) |
| 2026-12-04 22:34 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L218` | whale-forward-paper AMENDMENT 2: S2 frozen selection BLOCKED (0 of 60 wallets qualified, none had >=30 BTC/ETH buy events); S2 stays PAUSED in code; S3 stays PAUSED pendi (sha ac2ad11c5186) |
| ~2026-12-04 23:14 | README | `strategies/README.md` | mentions 1 line(s): L39; e.g. “From [`raw/seed-plan.md`](../raw/seed-plan.md) §1 and §7: keep researching and testing all kinds of methods, espe” |
| ~2026-12-04 23:15 | Study file | `raw/seed-plan.md` | mentions 1 line(s): L13; e.g. “Keep researching and testing all kinds of methods, especially exotic ones (pulse rhythm, wallet lineage, phi r” |
| ~2026-12-06 18:23 | Study file | `HOME.md` | mentions 1 line(s): L90; e.g. “**Scope (seed plan §1):** one crypto brain covering crypto, crypto ETFs, and crypto stocks (for example MSTR a” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 2 line(s): L171, L243; e.g. “### Wallet lineage (who funded a wallet, rug-dev graveyards, launch bundles)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L360, L575, L805, L821, L1268; e.g. “- **Synopsis:** A historical backtest of "follow the smart wallets" would cheat, because old wallet labels are” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L610; e.g. “/ M-0060 / Wallet lineage / forward paper / forward paper only: needs live or forward data; no historical rule” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L128; e.g. “/ M-0060 / Wallet lineage / forward paper / forward paper only: needs live or forward data; no historical rule” |

Trail size: 15 items. FINDINGS.md conclusion IDs mentioning this method: C-09.

By type: Amendment / addendum ×2; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; PREREG / plan ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×2; README ×1; Results ×1; SOURCES.md line ×1; Study file ×3.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
