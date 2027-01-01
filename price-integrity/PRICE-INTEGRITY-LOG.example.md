# Price-integrity log (template)

> **EXAMPLE DATA.** Every entry below is made up to show the format. None of these values comes from real market data.

A price-integrity log keeps one dated, written record of every price gap between data sources that is larger than the normal spread between big venues. The entry fields and status values are described in README.md.

**How an entry gets made.** When any seat notices a cross-source price gap above the normal spread, it is added here as a dated entry. The overseer seat that reviews studies later rules on whether the gap is flagged, swapped or kept, and that ruling is added as a new dated line under the entry. The raw data is never edited in place.

---

## PI-E01 · Example asset A, daily bar 2026-01-15 (UTC) · Source X vs Source Y — EXAMPLE DATA

- **Date found:** 2026-01-20 (EXAMPLE DATA), found by the Backtester.
- **Asset and bar date:** Example asset A, daily bar opening 2026-01-15 00:00 UTC.
- **Sources and prices (close):** Source X $1,000.00; Source Y $1,060.00.
- **Gap:** Source X is $60.00 low, about 5.7% below Source Y (-566 bps).
- **Usual gap:** about 1 to 2 bps (median absolute close difference between the two sources).
- **Likely cause:** this looks like a bad print in Source X's daily candle. The close equals that bar's low, and the next day's open is close to Source Y's close.
- **Who found it:** the Backtester. Flagged by the Lead Brain.
- **Raw data:** not changed.
- **What was decided and by whom:** nothing decided yet; the overseer seat rules at its next review batch on whether to flag the day or swap in Source Y's price.
- **Status:** open

---

## PI-E02 · Example asset A, daily bar 2026-02-03 (UTC) · Source X history revised after the fact — EXAMPLE DATA

- **Date found:** 2026-02-10 (EXAMPLE DATA), found by the Backtester while comparing an earlier download with a later one.
- **Asset and bar date:** Example asset A, daily bar opening 2026-02-03 00:00 UTC.
- **Sources and prices (close):** Source X, earlier download $2,000.00; Source X, later download $2,003.00; Source Y for comparison $2,002.80.
- **Gap:** Source X revised by +$3.00, about +0.15% (+15 bps) against its earlier value.
- **Usual gap:** about 1 to 2 bps.
- **Likely cause:** Source X appears to have revised this candle after the earlier download. The revised value sits close to Source Y's.
- **Who found it:** the Backtester.
- **Note:** a source's history can change after the fact, which is one reason a stable source is chosen as the pass/fail venue.
- **Raw data:** not changed.
- **What was decided and by whom:** logged as a flag; no swap needed for now.
- **Status:** flagged

---

## PI-E03 · Example asset B, hourly bar 2026-03-10 14:00 (UTC) · Source X vs Source Y — EXAMPLE DATA

- **Date found:** 2026-03-11 (EXAMPLE DATA), found by the Lead Technician.
- **Asset and bar date:** Example asset B, hourly bar opening 2026-03-10 14:00 UTC.
- **Sources and prices (close):** Source X $50.00; Source Y $50.40.
- **Gap:** Source X is $0.40 low, about 0.8% below Source Y (-79 bps).
- **Usual gap:** about 2 to 3 bps for hourly bars.
- **Likely cause:** thin trading in that hour may have left a stale price on Source X.
- **Who found it:** the Lead Technician.
- **What was decided and by whom:** the overseer seat ruled on 2026-03-12 (EXAMPLE DATA) that the bar stays flagged for studies that use hourly bars, and that raw data stays as it is.
- **Status:** flagged

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
