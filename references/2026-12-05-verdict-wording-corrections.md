# Verdict-wording corrections (the Owner's 00:10 rule)

Written: 2026-12-05 00:23 MST (America/Denver). Author: Crypto Researcher (executor). Authority: The Owner's rule via Brain Architect, 2026-12-05 00:10 MST (decisions.md): the crypto brain holds no prefer, avoid, buy or skip lists and no venue verdicts. Lead Brain approved this sweep at 00:18 MST Dec 5: add a dated correction line to `2026-12-03-venue-alternatives.md` and to any other brain file with venue/source verdict wording such as "off the list", "do not use" or "NOT USABLE"; restate as facts; leave the original text in place.

Search used: `rg -il "off the list|do not use|don't use|NOT USABLE|avoid|skip list|prefer list"` under `<brain-root>/`, then a tighter pass on `off the list|do not use|don't use|NOT USABLE|skip list|prefer list|off any list|not usable|OFF-LIMITS`. Hits were judged in or out of scope. No frozen/444 files and no Overseer review files were edited. Firecrawl: 0 calls. No messages sent.

Editable in-scope files were backed up to `references/2026-12-05-wording-correction-backups/*.before-0018` (the earlier 00:15 copies in the same folder were left untouched) and received one top-line correction. Dashboard `.tsx` files received a comment-level note only; visible rendering was not changed.

## 1. Frozen / 444 files listed rather than edited

In-scope verdict wording remains in these files. Facts are recorded here; the files themselves were not changed.

### 1.1 `backtests/preregs/prediction-markets-crypto-forward-prereg-amendment-20261205-0008.md` (chmod 444, sha256 `3fab7e85564a29c8abda2128059eb80ba18232551a9a86d641b810e80f1be6bd`)

- Line 21: `Kalshi is NOT USABLE for the Owner.`
- Facts: On 2026-04-06 the Owner's jurisdiction's Gambling Control Division wrote to Kalshi that its event contracts are illegal gambling. `KalshiEX v. Knudsen`, D. Mont. 6:26-cv-00028, was dismissed 2026-09-21 with a standstill tied to `KalshiEX v. Assad`, 9th Cir. 25-7516. The Kalshi Developer Agreement v1.1 limits the API to a member's own trading (logged FAIL for research storage).
- Already withdrawn, without editing this file, by `backtests/preregs/prediction-markets-crypto-forward-prereg-amendment-20261205-0016-correction.md` (sha256 `465815ef8e52c71c2ac21bc74fc517ae9466609a5c99e97544ae79a3967eec42`, chmod 444).

### 1.2 `references/2026-12-04-jupiter-terms-check.md` (chmod 444, sha256 `32a57b3f16412f956a9f69df7865c6c867b098b3866577d4ef175891addaea86`)

- Line 63: `Interface (jup.ag) and Mobile App: not usable by US persons, including jurisdiction residents.`
- Facts: Jupiter's Terms of Use (file dated 21 January 2025) state that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States." the Owner's jurisdiction is not named separately; it is inside "the United States."

### 1.3 Frozen / archived research notes (mode 644, marked frozen or stored as an archive snapshot)

These were not edited.

- `raw/research/2026-12-03-batch-07-broad-sweep.md` (frontmatter `build_state` includes "then frozen"), line 211: `Deribit options are not a venue the Owner can trade; at most a spot filter.`
- `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` (archived live-spec snapshot), same sentence at line 211.
- Facts: Deribit Terms of Service §2.4 and the Restricted Jurisdictions page (updated 2026-10-06) prohibit access or use of the platform and services by a person located, incorporated, otherwise established in, or a resident of the United States.

### 1.4 Already-corrected 444 file (listed only)

- `backtests/preregs/prediction-markets-crypto-forward-prereg-amendment-20261205-0016-correction.md` (chmod 444) is the 00:16 withdrawal of the 0008 "NOT USABLE" sentence. It quotes the withdrawn wording as a historical record. Not edited.

## 2. Overseer review files listed rather than edited

`raw/reviews/overseer-*/` was left unedited. In-scope verdict wording for the authors:

- Overseer 1, `raw/reviews/overseer-1/2026-12-03-venue-alternatives-verdict.md` line 12: `Hodl Hodl is correctly off the list.` Fact: Hodl Hodl Terms of Service §2.2 prohibit US persons (citizen, permanent resident, tax resident, or currently located in the United States, including all states, DC, Puerto Rico, U.S. Virgin Islands, and territories) from using any Hodlex Ltd Service.
- Overseer 3, `raw/reviews/overseer-3/2026-12-03-venue-alternatives-review.md` line 107: `Deribit is OFF-LIMITS for US use (ToS §2.4, Restricted Jurisdictions updated 2026-10-06) and is removed from the best-sources list`. Fact: those Deribit ToS and Restricted Jurisdictions clauses, as quoted in section 1.3.

Other "do not use" lines in Overseer 1/2/3 venue-fees and related reviews (for example, do not use unverified OKX US VIP9 figures, do not use 0.14% as an all-in, do not use the Coinbase Exchange table as the Advanced default, do not use stale marketing comparison tables, do not use 1.40% as a pass/fail cost, do not use raw Binance.US 24h volumes on symbols with a zero bid/ask) were judged out of scope as measurement or fee-table instructions, not venue prefer/avoid lists. They are noted so the authors can see they were reviewed and left in place.

## 3. Hits judged out of scope (left alone)

Grouped. These were not edited.

- **Third-party raw pages and captures:** `*-data/`, `raw/research/sources/`, snapshots, EDGAR, `.html`/`.txt` captures, `tools-review/` clones.
- **Backup files:** `*.bak*`, and `references/2026-12-05-wording-correction-backups/` (including the 00:15 pre-reword copies and the new `*.before-0018` copies).
- **Data-licence / terms-check results:** "FAIL (do not use)", "FLAG means do not use", and similar in `references/2026-12-04-kalshi-terms-check.md`, `references/2026-12-04-polymarket-terms-check.md`, `references/2026-12-04-hyperliquid-info-api-terms-check.md`, `references/2026-12-04-whale-defillama-cex-terms-check.md`, `references/2026-12-04-whale-kraken-coinbase-ticker-terms-check.md`, `references/2026-12-04-whale-x-whale-alert-terms-check.md`. These encode a terms-check result for a data source, not a buy/avoid list.
- **Team data-source rules (not trading verdicts):** "OFF-LIMITS for tradable tests" / "do not use or recommend it as a tradable price source" for data.binance.vision; "venues we do not use" for earlier SOL history on global Binance in the ten-year DCA amendment (`AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md`, 444), `results.md`, `results.json`, and `run_dca10.py`; "Skipped: Crypto.com (terms forbid automated collection)" and "Off-limits: Deribit, data.binance.vision" as logger data-source lines in `FINDINGS.md` and `dashboard/what-works.md`; "Do not add Crypto.com Exchange (T&C 13.2(e))" in venue-alternatives and fees changelogs.
- **Research or engineering "do not use" (not a venue/token prefer-or-avoid list):** stale blog/landing-page competitor tables; "do not use as the Advanced default" / "Do not use the Exchange table"; "do not use 0.14% all-in"; "Do not use Advanced 1 unless a later snapshot shows it"; "do not use the global [OKX] figure for a US user"; OKX US VIP9 figures "do not use"; Robinhood unofficial API "do not use; undocumented"; stale Robinhood newsroom comparison "do not use as evidence of today's spreads"; Coinbase docs example payload "Do not use it as the live schedule" (`2026-12-03-backup-fees-gaps.md`); catalog heading "NOT MEASURED (do not use as numbers)"; time-of-day and clean-creator test plans "not usable" for a data series or a MELT field (444); pulse specs "Do not use WT2 as the primary label", "do not use lengthening gaps as an entry or exit rule" until a holdout exists, "Do not use the 8no0x8 P&L" or retracted Kamat numbers; "not usable here" for Google Trends; "don't use either as an executable return" (Korean listing snippets); "Do not use paid funded-by endpoints" unless approved; "Do not use the author's P&L or size numbers" (`safety/rug-dev-graveyard.md`); "Not usable for the question" in abstract checks; "do not use BTC after about Apr" as a supply-series caveat; common-veto and F&G amendments "not usable as live" for a descriptive gate; `run_fleet.py` "NOT usable" for a DEX cost-model flag; dashboard/page text "Reject means do not use it" (filter-status glossary, not a venue). 444 files in this group were also left unedited: time-of-day test plans and amendment, clean-creator `test_plan.md`, round-number cost-rule amendment, common-veto ALLOWLIST-COSTS-BINANCE amendment, ten-year BH amendment, whale/FNG/Hyperliquid terms checks.
- **The rule itself, or files that already state it without issuing a verdict:** `RULES.md` line 150; wording-rule sentences in `references/2026-12-exchange-head-to-head.md` and `references/2026-12-exchange-head-to-head-addendum-20261205-0017.md` (the addendum is 444).
- **Historical logs and prior correction write-ups quoting withdrawn wording:** `backtests/PREREG-LOG.md`, `reviews/OVERSEER3-QUEUE.md`, `raw/research/researcher-backlog.md`, `references/SOURCES.md` (00:16 add-only note), `references/2026-12-05-jupiter-wording-correction.md`.
- **Strategy-name / test-definition "avoid list" preregs:** `2026-12-04-pump-group-avoid-list-prereg.md` and its 444 amendments. These name a pre-registered filter to be tested; they are not a desk prefer/avoid list of tokens the Owner should or should not buy.
- **Tool-stack recommendation, not a trading venue:** `raw/research/2026-12-04-github-tools-review.md` (444) "Don't use as a running stack."

## 4. Editable files that received a 00:23 MST correction line

Original body text was left in place. Dashboard rendering was not changed.

- `references/2026-12-03-venue-alternatives.md` — Hodl Hodl / Bybit / Bitget "off the list" / "do not use", and Deribit "OFF-LIMITS" / "do not use for trading".
- `references/fees.md` — "Do not use Kraken Instant or Coinbase simple buy as a 'cheap BTC' default" and "Avoid for 'cheap BTC'".
- `references/2026-12-04-jupiter-research-only-flag.md` and `references/2026-12-exchange-catalog-addendum-20261204.md` — official 00:18-format line on residual "not usable" / "not a venue the Owner can use" wording (a 00:16 HTML comment was already present).
- `references/2026-12-04-us-derivatives-prediction-markets-access.md` — official 00:18-format line on "What a the Owner's jurisdiction person can use", "are barred", "Cheapest per-side cost seen" (a 00:16 HTML comment was already present).
- `dashboard/page.canvas.tsx` and `dashboard/page_template.tsx` — comment-level note next to the visible "Off-limits" property (Deribit and data.binance.vision); rendering unchanged. Visible "Primary venue: Kraken Pro" was treated as a logger-primary description and was not edited.
