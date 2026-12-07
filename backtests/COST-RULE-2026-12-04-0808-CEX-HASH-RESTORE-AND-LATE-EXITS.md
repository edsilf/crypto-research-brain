# Amendment 2026-12-04-0808: CEX rules-hash restore (no rule-logic change) and late-processed exits after the 00:16–07:48 MST management outage

- Written: 2026-12-04 08:09 MST (America/Denver)
- Amends: pre-registered CEX method specs as pinned by COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md (sha256 `1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c`)
- Paper only. No real orders. Exit and mark logic is unchanged. This file documents a code-hash incident and an operational label for exits that should already have been taken under the registered rules.

## 1. What changed versus the pinned CEX hash (and what was restored)

After the 2026-12-03 23:54 DEX-sources amendment (sha256 `a23fe94aed421fa16c7aaab4bf1512661a150312bedac7bd84122ffa79b38082`, segment=dex only), `fleet/prereg.py` `shared.costs.fills` was rewritten as a single string for every method, including CEX. That documentation string is part of the canonical spec hash. CEX hashes therefore diverged from the 2326 pins, and `prereg.ensure()` correctly BLOCKED all six CEX methods on the runs that ended 2026-12-04 02:56:56 MST and 08:00:02 MST. Blocked methods did not mark or exit open CEX positions.

No CEX entry, exit, sizing, or cost-calculation code was changed by that fills-string edit. CEX fills continued (when not blocked) to use the live Kraken book mid for market marks and the registered level (or bar open on a gap) for stop/target fills, with costs from the Kraken-primary amendment.

### Diff (fills text only)

Diverged CEX `fills` string (caused hashes `34a36012cd07`, `42d3f7f9f519`, `64fc25c1de19`, `367c88494dc5`, `85d965787a79`, `dab8045de3d3` for the six CEX methods, in the order below):

```
gross at the reference (CEX market: live Kraken book mid; stop/target fills: the level; DEX: Jupiter executable quote at api.jup.ag/swap/v1/quote, Metis). DEX new entries are blocked (no allowed OHLC/trade source after GeckoTerminal was dropped and DexScreener was never allowlisted). Open DEX positions are marked and exited on the Jupiter quote. MEV is BLOCKED; the 2% per-side floor binds.
```

Restored CEX `fills` string (verbatim post-2326 / original registration wording):

```
gross at the reference (CEX market: live book mid; stop/target fills: the level; DEX: DexScreener mid); each profile charges its own round-trip cost, half booked at entry (entry leg measured twice) and trued up at exit with both measured legs
```

DEX methods keep the 2353 fills wording and their existing 2353 pins. After the restore, current CEX spec hashes again equal the 2326 pins (recomputed 2026-12-04 08:02 MST, before this file was hashed):

| method | pinned / current rules sha256 |
|---|---|
| trend_momentum@v1 | 54e3f01c13cf02cd9427f5c56fcd790f75ffa8e39f906c1a9f2a89fb90e511ee |
| pulse_veto@v1 | adf2c58a16d51feb62d13865bc49adddf257afce9297814f178e4b3536adcafb |
| pulse_fade@v1 | 6f18e034b7cc6d2c2b6d86451d0a39b69c08d8d3868d7eb49331ae8ed68da5c0 |
| timing_macro_weekend@v1 | ded66eb77fee2e3447082de63ad8f749b4a2b4df006efc56dcb90a5b78e8de92 |
| timing_hour21@v1 | 993e913159847f0f9847b4892d2da94f843baf361274372c7e9bc39941a16d0f |
| round_number_osler@v1 | f006b172b6b19f04b9b8a250c72d49b3e83b7b8bf75c88b65f2d2ac1ace62cf6 |

This amendment does **not** re-key those hashes to new values. It records that the accidental documentation-string drift was reverted and that the 2326 pins remain the accepted CEX hashes. It is not added to `spec.shared.costs.applied_amendments` (that would itself change the hash).

## 2. Late-processed exits, management outage 00:16–07:48 MST

Registered exit rules (unchanged): closed 1h Coinbase bars after `checked_through` are scanned stop-first; a bar opening beyond a level fills at its open; otherwise a stop/target that trades through the bar fills at the level; the run price is also checked each run; stop/target fills are costed with the Kraken book snapshot taken at the processing run (`book_ts`).

On the first successful CEX management run after the outage, missed closed bars are scanned under those rules. Any exit taken on a bar that should have been processed during the outage is labelled in `trades.csv` / `controls.csv` `note` as:

`late-processed exit, management outage 00:16–07:48`

The fill remains the registered fill (level or gap open), plus Kraken-primary costs at the processing-run book. Marks that were not updated on the blocked runs are refreshed from the current Kraken mid on that run.

### SOL short S-round_number_osler-v1-1796362028-2 (entry 67.185, stop 68.32460089201834, target 64.90579821596333, checked_through 2026-12-04 05:00 UTC)

Contemporaneous Kraken/Coinbase quote logs have no ticks at 07:35 MST (they were in a stall gap). Public OHLC fetched 2026-12-04 08:07 MST:

- Kraken 5-minute SOLUSD 14:35 UTC / 07:35 MST: O=65.63 H=65.63 L=64.88 C=65.02. Low 64.88 is below the target; open was not through the target.
- Coinbase 1h SOL-USD 14:00 UTC (the bar the fleet actually scans): O=65.89 H=65.99 L=64.4 C=64.76. Low is below the target; open was not through the target.
- Kraken 1h SOLUSD 14:00 UTC: O=65.87 H=66.0 L=64.42 C=64.77. Same conclusion.

A later target fill is **not** the registered fill, because an earlier closed bar already hit the stop (scan is stop-first):

- Coinbase 1h 10:00 UTC / 03:00 MST: O=66.47 H=68.39 L=66.4 C=66.99. High 68.39 >= stop 68.32460089201834; open 66.47 was not through the stop. Registered fill: **stop 68.32460089201834**, reason `stop`.
- Kraken 1h 10:00 UTC: O=66.49 H=68.36 L=66.41 C=66.98. Kraken 5-minute 10:25 UTC / 03:25 MST: O=67.82 H=68.36 L=67.73 C=68.01. Both confirm the stop was traded through before 07:35.

This trade must **not** be closed at the target. It is closed at the stop, with the late-processed label, when management is restored.

Other open CEX positions are also re-scanned under the same unchanged rules on that run (including the Osler SOL long and Osler ETH short, and the timing_macro_weekend TRUMP control, if their missed bars show a stop or target).
