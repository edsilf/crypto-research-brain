# Cost and data-source amendment: Jupiter allowlisted host, DexScreener dropped, GeckoTerminal dropped (Lead Brain 23:50 MST)
- Written 2026-12-04T06:54:00Z UTC (2026-12-03 23:54 MST); chmod 444; sha256 logged in backtests/PREREG-LOG.md BEFORE any paper-fleet code was changed for it.
- PAPER ONLY. Read-only public GET endpoints and read-only Solana RPC only. No wallet, no signing, never Jupiter `/swap` or `/execute`, no Jito bundle POST, no messages, no trades.
- Does not edit earlier hashed files: COST-RULE-2026-12-03-2220.md, COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md, COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md (the 2340 suffix is explained in a separate dated note; that file is not renamed), or any preregistration/*.md. Those files stay chmod 444.
- Authority: Crypto Researcher veto/filter COMMON amendment tag 20261203-2348 (allowlist; DexScreener not approved); Lead Brain decision 23:50 MST in `backtests/preregs/2026-12-04-veto-filter-prereg-amendment-20261203-2352-LEAD-BRAIN-DECISIONS-PATTERNPLUS-MACRO-GECKO.md` (sha256 0eda72f797ec888aecac1d63eb25e0811a03af099eedfb2d8471c3d8478798d2) dropping GeckoTerminal because its robots.txt is binding.
- Applies to the paper fleet going forward from the first `run_fleet.py` pass after this row is logged (fleet_loop.sh at :12). Past results, trades, archived GeckoTerminal tapes and DexScreener marks are NOT rewritten; they are kept and labelled.

## 1. Jupiter host (COMMON S7 allowlist)
- The fleet's only Jupiter endpoint is `GET https://api.jup.ag/swap/v1/quote` (Swap V1 / Metis; label displayed figures "Metis").
- `lite-api.jup.ag` is no longer called. The COMMON amendment noted a claimed lite-api shutdown on 2026-10-30.
- Check at 2026-12-03 23:51 MST (box clock; UTC 2026-12-04T06:51:51Z): BOTH hosts returned HTTP 200 to a keyless SOL→USDC quote (0.1 SOL, slippageBps=50). The claimed shutdown is therefore NOT confirmed at that time. Evidence: `references/snapshots/2026-12-03-2351MST-jupiter-sol-usdc-quote-both-hosts/` (README.txt sha256 3e453594fafb4215deecef5530c3afe0144654481683b9dff4fe22ae4e39d6fe). api.jup.ag outAmount 6760161 (body sha256 a931dd89091af6b782edd5493055626cb90566d109f95e449b934e6ab473dacd); lite-api.jup.ag outAmount 6759714 (body sha256 a1568506d14fc227005a42afa4640512bebd2a2836bbcd4dd9862d20382d28c4).
- Rate cap (COMMON): 12 requests per minute shared, published keyless limit 0.5/s / 30/min; honour 429 and `x-ratelimit-reset`. Fleet throttle: 5.1 s between calls to api.jup.ag.

## 2. DexScreener is not used
- DexScreener is not on the allowlist and its terms were not checked (COMMON 2348). Every DexScreener call is removed from the fleet. The HTTP layer refuses any host containing "dexscreener".
- DEX mid / mark / market-fill reference is the Jupiter executable quote at the paper (or position) size: implied price = paid USD / received tokens (buy) or received USD / sold tokens (sell), from `api.jup.ag/swap/v1/quote`. This also closes the earlier USELESS mid-vs-executable gap (DexScreener mid was ~2.7% worse than the Jupiter quote).
- Positions whose entry or last mark used a DexScreener mid keep those historical prices unchanged (listed in paper-fleet/data/SOURCE-LABELS-2026-12-03.md and in this amendment's appendix). Subsequent marks use Jupiter.

## 3. GeckoTerminal is dropped (Lead Brain 23:50 MST)
- api.geckoterminal.com robots.txt is binding. GeckoTerminal is removed from the allowlist. The fleet makes no GeckoTerminal call, including as a mid or OHLC fallback. The HTTP layer refuses any host containing "geckoterminal".
- No allowed public, keyless, terms-compliant DEX OHLC or trade-tape source is on the allowlist once GeckoTerminal and DexScreener are removed (Jupiter quote is a price, not OHLC or a trade tape; Birdeye-with-key and DexScreener are not used without approval; public RPC trade-tape reconstruction is not built).
- Therefore every DEX method whose signals need pool candles or a trade tape is BLOCKED for new entries, reason: "no allowed DEX OHLC/trade source". That is all six DEX methods:
  - trend_momentum_dex (needs 1h bars)
  - pulse_veto_dex (needs 1h bars and a trade tape)
  - pulse_fade_dex (needs 1h bars and a trade tape)
  - lineage_graveyard (needs 1h bars)
  - smart_money_shadow (needs a trade tape and 1h bars)
  - launch_bundle_screen (already a stub; also needs launch-window transactions)
- Open DEX paper positions stay open and are marked and exited under their existing stop / target / time-stop rules, using the Jupiter executable quote as the mark (and as the market-exit fill). New hourly bar scans are not possible without an allowed OHLC source; the run price and the time stop are still checked each pass. No new DEX entries.
- Memecoin rotation that used GeckoTerminal PumpSwap pages or DexScreener pools is frozen; the existing universe file is kept as labelled history. Coins with open positions remain tracked for marks only.

## 4. MEV component and the 2% floor
- The MEV/sandwich allowance was measured from the archived GeckoTerminal trade tape. That scan is not used going forward. The MEV component is unmeasured and stays BLOCKED.
- Past tapes (`data/dex_trades/`), `data/dex_tx_costs.csv`, and the MEV section of earlier `dex_cost_model.json` files are kept as labelled historical GeckoTerminal-derived data and are not deleted or rewritten.
- DEX pass/fail per leg = max(measured all-in without MEV, 2% per side). With fills at the Jupiter executable price, swap fee and price impact are already in the fill, so the only remaining measured add-on is network cost (base fee + priority fee from the already-sampled historical transactions + Jito public tip_floor p75). That add-on is a few basis points, so the 2% per-side floor binds. The 2x hurdle is 2 × that pass/fail cost.
- Measured all-in without MEV may be logged as a sensitivity row. It is not a complete all-in and is not a pass.
- DEX verdicts stay BLOCKED while MEV is unmeasured and while signals have no allowed OHLC/trade source, even when a floor P&L is reported as a labelled lower bound. Paper results are never self-approved.

## Appendix — open DEX paper positions at the switch (DexScreener entry marks; GeckoTerminal candles in the source string)
All are shorts opened in the 2026-12-04T06:40:49Z fleet pass, entry at the then DexScreener mid; those entry prices are kept.
- trend_momentum_dex strategy USELESS short entry 0.08141 (S-trend_momentum_dex-v1-1796366449-1) and its random control on USELESS at the same price
- pulse_fade_dex strategy USELESS short entry 0.08141 (S-pulse_fade_dex-v1-1796366449-1); random control PUMP short entry 0.002616
- lineage_graveyard strategy USELESS short entry 0.08141 (S-lineage_graveyard-v1-1796366449-1); random control FARTCOIN short entry 0.07889
pulse_veto_dex, smart_money_shadow and launch_bundle_screen had no open positions.
