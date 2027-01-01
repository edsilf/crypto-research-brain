# price-integrity/ — dated log of price gaps between data sources

Created 2026-12-09, about 9:40 AM MT, by the Lead Brain (CFO). This folder holds the price-integrity log, a new standing log directed by the owner on Dec 9, 2026 (9:37 AM MT, relayed by the CEO). Approved by the owner for v1.1 at 9:38 AM MT.

## Purpose

This folder keeps one dated, written record of every case where two data sources disagree on a price by more than they normally do. Having the gaps in one place makes it easy to see which days or candles are suspect, which studies read them, and what was decided about each one.

- **README.md**: this guide.
- **PRICE-INTEGRITY-LOG.md**: the dated, add-only log of real gaps found in this brain (internal; not part of the scrubbed export template).
- **PRICE-INTEGRITY-LOG.example.md**: a generic template with made-up EXAMPLE DATA for the v1.1 export.

## When to log

Any price gap between data sources that is larger than the normal spread between big venues gets logged, with the date it was found. Examples:
- one exchange's daily candle is far away from another exchange's for the same bar;
- the same source gives a different value for a past bar on a later download (a history revision).

As a rough guide, big spot venues usually differ by only a small fraction of a percent on daily closes. A gap of several percent is far outside that range.

## Fields in each entry

1. **Date found** (with time zone, and the time if known).
2. **Asset and bar date**: the coin or asset, the timeframe, and the date of the bar.
3. **Each source and its price**.
4. **The gap** in $ and in % (and in bps when useful), with the base used for the %.
5. **The usual gap** between the sources.
6. **Likely cause**, worded as a likelihood (for example, "this looks like a bad print").
7. **Who found it** (seat title).
8. **What was decided and by whom** (seat titles).
9. **Status**: one of the four values below.

Also useful: the data file path, and which studies read it.

## Status values

| Status | Meaning |
|---|---|
| open | The gap is logged and waiting for a ruling. |
| flagged | The bar is marked as suspect, and the ruling or note stays attached to it. |
| swapped | A ruling replaced the suspect value with the other source's value in the study inputs (through a derived copy, never by editing raw data). |
| kept | A ruling kept the value as it is. |

## Rules

- **The raw data is never edited in place.** Gaps are recorded here, and any correction is applied through a derived copy or a study setting.
- Add-only. Earlier entries are not rewritten; a later ruling or outcome is added as a new dated line under the entry.
- The overseer seat that reviews studies rules on whether a gap is flagged, swapped or kept.
- Descriptive wording: "this looks like a bad print", not a use or don't-use list.

## Alarm line (added 2026-12-09 10:07)
Any gap over 1% between big venues is treated as an alarm. It is logged the same day, and the bar is held out of studies until the overseer rules. Normal spreads between big venues are a few hundredths of a percent.

Clarified 2026-12-09 10:08: the alarm is at 1% or more, and the owner is alerted on each one.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
