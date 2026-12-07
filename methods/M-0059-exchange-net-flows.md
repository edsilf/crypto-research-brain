# M-0059 Exchange net flows

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **forward paper**

## CFO's note

This is a paper log of public-chain exchange inflows and outflows, starting December 4, 2026 and going forward. The idea is that coins moving onto or off exchanges might precede price changes. A historical backtest was not used, because hindsight labels on “which wallet is an exchange” would cheat. The Owner asked that whale tracking be forward-only. There is no backtest verdict; this is a live log, not a finished test.

| Field | Detail |
|---|---|
| Also known as | BTC/ETH public chain net flows; ETH exchange netflow |
| What it is | Paper log of public-chain exchange net flows, starting Dec 4, 2026, because a backtest would cheat with hindsight labels. |
| Where the idea came from | Whale / flow timing. |
| Suggested by | the Owner, Dec 4, 2026, 9:33 PM MST (whale ideas stay forward-only) |
| Pre-registered / locked | Approved Dec 4, 2026, 9:33 PM MST; whale-forward-paper prereg 2026-12-04 |
| Run dates | paper log starting Dec 4, 2026 |
| PREREG file(s) | backtests/preregs/whale-forward-paper-prereg-20261204.md (amendments 2153 and 2233) |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a backtest
- **In plain words:** No backtest. FINDINGS as of late Dec 4 noted the daily log file was not yet in the brain as of 9:45 PM MST; later amendments exist under backtests/preregs/whale-forward-paper-*. Check those files for the current log path. CB-5 note (Dec 6, 2026): the backtest overlay on trend rules is superseded. The Owner said on Dec 4 (9:33 PM MST) to track whales forward only, and the Coin Metrics flow data failed the terms check; no PREREG written. See backtests/STATUS-CB5-2026-12-06.md.
- **Results files listed:** not in files as a finished results.md
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0059.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0059.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-etf-flow-timing.md` | mentions 1 line(s): L43; e.g. “- **E3 (DWF primary, now read):** sample is daily net flows for all US spot Bitcoin ETFs vs Coinbase BTC price” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-bitfinex-alpha-2026-12-02.txt` | mentions 2 line(s): L45, L76; e.g. “Figure 2. US spot bitcoin ETF daily net flows, iShares Bitcoin Trust against all other funds combined (Source:” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md` | mentions 1 line(s): L148; e.g. “Nothing is approved as a trading rule. Nothing moves to paper. A hit may block or shrink; a clean result is no” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-whale-deep-review.md` | mentions 5 line(s): L28, L158, L173, L301, L338; e.g. “/ 5 / ETH exchange netflow / SHRINK / Context display only. Never a buy/skip/DCA trigger. Offline PIT test nee” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/whale-forward-paper-prereg-20261204.md` | listed in the catalog (prereg_path) |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2153.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2233.md` |  |
| 2026-12-04 21:33 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L71` | 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking |
| 2026-12-04 21:51 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L199` | whale forward-only paper tracking PREREG (4 signals x BTC/ETH x +24h/+72h/+7d, Holm m=24, min n=30 events/signal-coin, paper 2026-12-05..2027-03-04, scoring >= 2027-03-12 (sha 0d8265f4a09b) |
| 2026-12-04 21:55 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L200` | whale-forward-paper AMENDMENT 1: Lead Brain HL ruling PASS WITH CONDITIONS (21:53 MST); S3 stays PAUSED until later amendment after O3 review window with no objection; S2 aut (sha 3b0121b7c7d2) |
| 2026-12-04 22:34 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L218` | whale-forward-paper AMENDMENT 2: S2 frozen selection BLOCKED (0 of 60 wallets qualified, none had >=30 BTC/ETH buy events); S2 stays PAUSED in code; S3 stays PAUSED pendi (sha ac2ad11c5186) |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-07-sweep-data/cryptoquant-coinbase-premium.md` | mentions 4 line(s): L107, L125, L153, L157; e.g. “Cross-check [exchange netflow](https://cryptoquant.com/asset/btc/chart/exchange-flows/exchange-netflow-total),” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L261; e.g. “### ETH exchange netflow” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L167; e.g. “- **How we test it:** **Forward-only paper log, not a backtest.** Wallet labels like "smart" are applied after” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 4 line(s): L360, L574, L804, L1235; e.g. “- **Synopsis:** A historical backtest of "follow the smart wallets" would cheat, because old wallet labels are” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L609; e.g. “/ M-0059 / Exchange net flows / forward paper / forward paper only: needs live or forward data; no historical ” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L127; e.g. “/ M-0059 / Exchange net flows / forward paper / forward paper only: needs live or forward data; no historical ” |

Trail size: 17 items. FINDINGS.md conclusion IDs mentioning this method: C-09.

By type: Amendment / addendum ×2; Dashboard row ×1; Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Overseer review / clearance ×2; PREREG / plan ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×2; Research note ×3; Results ×1; SOURCES.md line ×1; Study file ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
