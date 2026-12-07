> Correction 2026-12-05 00:23 MST (the Owner's rule via Brain Architect 00:10, approved by Lead Brain 00:18): verdict wording below ("not usable from the US", "Not usable from the US, including the Owner's jurisdiction", "not a venue the Owner can use") is withdrawn; facts: Jupiter's Terms of Use (file dated 21 January 2025) state that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States."

<!-- CORRECTION 2026-12-05 00:16 MST: Venue-verdict wording in this file ("not usable from the US", "not a venue the Owner can use") is withdrawn. The fact is Jupiter's Terms of Use (file dated 21 January 2025): it "does not interact with digital wallets located in, established in, or a resident of the United States." Dec 3 quote figures remain research measurements by a US-located reader, with that Terms fact attached. See references/2026-12-05-jupiter-wording-correction.md. This file's body is not rewritten. -->

# Flag: Jupiter cost rows are RESEARCH-ONLY (not a venue the Owner can use)
Written 2026-12-04 23:58 MST (America/Denver, box clock) by the Crypto Researcher, for the Owner via Lead Brain (follow-up 23:53 MST). Authority: full Terms of Use read in [2026-12-04-jupiter-terms-check.md](2026-12-04-jupiter-terms-check.md).

**Label.** Every Jupiter fee, quote, spread or "venue" row listed below is **RESEARCH-ONLY**. It is a measurement or a published fee on Jupiter's quote API or docs. It is **not** a venue a US person, including a person in the Owner's jurisdiction, can use. The official Terms of Use (file dated 21 January 2025) say Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States" and forbid using a VPN to get around that list. The jup.ag Interface and the Jupiter Mobile App are not usable from the US.

The 2% per-side DEX floor in the team cost rule is unchanged. These rows are not deleted; they are flagged.

Frozen or chmod-444 files were not edited. Editable files that carry these rows got a short dated pointer to this note; backups and the edit list are in section 3.

## 1. Affected files and rows

### Frozen / chmod 444 (listed only; not edited)
| File | Rows / sections | What it holds |
|---|---|---|
| `references/2026-12-04-dex-cost-source-terms-check.md` (444) | Title; verdict table row "Jupiter swap quote"; section 1 (Jupiter licence, rate limits, conditions for use) | Approved the keyless quote API as a research source. Did not decide US Interface access. |
| `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` (444) | Line 14 (Jupiter public quote as the swap/LP component) | Cost-rule amendment: fills priced off a Jupiter quote. |
| `backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md` (444) | Title; lines 3, 8+ (Jupiter allowlisted host; never `/swap` or `/execute`) | Allowlists `api.jup.ag` for quote GETs. |
| `backtests/paper-fleet/preregistration/pulse_fade_dex.md` (444) | fill clause ~line 21; cost model ~lines 93–95 (same pattern as the other DEX preregs) | DEX paper methods log a Jupiter quote cost; `dex_floor` uses that quote. |
| `backtests/paper-fleet/preregistration/pulse_veto_dex.md` (444) | lines 21, 112, 114 | Same. |
| `backtests/paper-fleet/preregistration/trend_momentum_dex.md` (444) | lines 21, 93, 95 | Same. |
| Other frozen preregs that mention Jupiter only as part of the shared DEX cost wording (444; not a fee table): `backtests/paper-fleet/preregistration/launch_bundle_screen.md`, `lineage_graveyard.md`, `pulse_fade.md`, `pulse_veto.md`, `smart_money_shadow.md`, `timing_macro_weekend.md`, `trend_momentum.md`; `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md`, `2026-12-04-fng-spread-context-prereg.md`, `2026-12-04-launch-bundle-screen-prereg.md`, `2026-12-04-macro-no-entry-windows-prereg.md`, `2026-12-04-pump-group-avoid-list-prereg.md`, `2026-12-04-rug-dev-veto-prereg.md`, `2026-12-04-stablecoin-supply-btc-filter-prereg.md`, `2026-12-04-token-unlock-filter-prereg.md`, `common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md`, `rug-dev-veto-and-launch-bundle-screen-prereg-amendment-20261204-0802-FREEZE.md`, `rug-dev-veto-prereg-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST.md`, and (if present) `launch-bundle-screen-prereg-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST.md`. | Shared cost-rule language | Frozen; listed so a later amendment can retag them. |

### Editable files that carry the Dec 3 measurements or treat Jupiter as a usable venue
| File | Rows / sections | What it holds |
|---|---|---|
| `references/fees.md` | Item 7 (line 33); venue table row "Jupiter Swap V2" (line 81); section 5.1 (from line 294) including the live SOL/USDC table (2.68–4.45 bps at $100–$10k, 2026-12-03 22:04:43 MST); summary rows at lines 436 and 465; open item 3 (line 497) | Primary published measurements. |
| `references/2026-12-03-backup-fees-gaps.md` | Section 6 "Jupiter Swap V2 fee table -> FILLED" (from line 52), including the same 2.68 bps row at line 67 and the open item at line 100 | Backup Researcher's source measurements copied into fees.md. |
| `references/2026-12-03-venue-alternatives.md` | Front-matter `extends` (line 7); table rows at lines 74 and 76; live-quote row at line 251 | Lists Jupiter among venues and quotes the 2.68–4.45 bps figures. |
| `backtests/paper-fleet/fleet/dexcost.py` | Module docstring (Jupiter public quote in costs.py) | DEX cost helper. |
| `backtests/paper-fleet/fleet/costs.py` | `jupiter_exec` / docstring around lines 70–75 | Paper fill priced from a Jupiter executable quote. |
| `backtests/paper-fleet/README.md` | lines 5, 7, 34, 89, 95 | Fleet uses Jupiter quotes for DEX marks and exits. |
| `backtests/paper-fleet/dex_cost_model.json` | `components.swap_lp_fee_and_price_impact` ("fills are at the Jupiter executable quote...") | Live model snapshot. **Not edited** (JSON schema risk); flagged here only. |
| `references/snapshots/2026-12-03-2351MST-jupiter-sol-usdc-quote-both-hosts/README.txt` | whole file | Host-check of the quote API. **Not edited** (raw snapshot note). |
| `references/2026-12-exchange-catalog.md` | Headline bullet on Jupiter (lines 8, 11); swap table row (line 125); unavailable list (line 135) | Earlier catalog marked US unavailability as a `[claim]` because the Terms had not been read in full. **Catalog not edited** (already hashed). Correction is in [2026-12-exchange-catalog-addendum-20261204.md](2026-12-exchange-catalog-addendum-20261204.md): Jupiter is not usable from the US, official. |

Not flagged: `JUPITER-USD` price CSVs (the JUP token, not the venue); archive copies under `paper-fleet/archive/`; `.bak*` files.

## 2. How to read the numbers from here
- Keep the 2.68–4.45 bps SOL/USDC `/order` figures as a research observation of quoted platform fee plus impact, on 2026-12-03 22:04:43 MST, at $100–$10k.
- Do not treat Jupiter as an on-ramp, a swap venue, or a paper-trading venue available to the Owner from the Owner's jurisdiction.
- A later cost-rule amendment, if Lead Brain wants one, should say so in a new dated COST-RULE file. This flag is not that amendment.

## 3. Edits made 2026-12-04 23:58 MST
Backups (byte-for-byte copies from just before the edit) are in `<workspace>/exchange-catalog/backups-20261204-jupiter-flag/`.

| File | Edit |
|---|---|
| `references/fees.md` | Dated RESEARCH-ONLY pointer inserted immediately after the opening YAML front matter. |
| `references/2026-12-03-venue-alternatives.md` | Same, immediately after the opening YAML front matter. |
| `references/2026-12-03-backup-fees-gaps.md` | Same, immediately after the opening YAML front matter. |
| `backtests/paper-fleet/fleet/dexcost.py` | Dated comment added at the top of the file. |
| `backtests/paper-fleet/fleet/costs.py` | Dated comment added at the top of the file. |
| `backtests/paper-fleet/README.md` | Dated note added at the top of the file. |
| `references/SOURCES.md` | Related-pages lines for the swap-sites entry now point at the terms check, this flag, and the catalog addendum. |

No other files were edited. No 444 or frozen file was touched. The catalog hash is unchanged.
