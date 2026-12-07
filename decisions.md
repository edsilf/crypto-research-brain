# Decisions

Wiki-level decision log for the crypto brain. Lead Brain's written approvals and dated rulings already live in the `decisions/` folder and stay there. Parameter changes are logged here and in [[parameters]].

## 2026-12-04: Crypto brain wiki built; org and research-only phase

**Decision:** Build the markdown wiki layer at `<brain-root>/`, on top of the live team work already in this folder (add only; nothing existing is moved or overwritten). Lead Brain (CFO) heads the brain. Under it: Crypto Researcher, Backup Crypto Researcher, Crypto Backtester, Lead Technician, and Crypto Overseers 1–3. There is no trader bot until a strategy passes testing. Brain Architect (CEO) oversees all brains and owns the structure. The current phase is research only. Buy-time and options rules may come months later if the research pans out, stored as firm limits, with the Owner pressing the buttons.

**Why:** The Owner approved the build on 2026-12-04 (t96u): set it up with the parameters already in place, from the CFO all the way down.

**Tradeoff:** The wiki stubs do not replace existing research, backtests, rulings, or ops. Those stay canonical where they already are.

**Status:** active

**Revisit when:** Research pans out and the Owner wants buy-time or options rules, or a strategy passes testing (a trader bot still needs that plus the Owner's go-ahead).

## 2026-12-04: Adaptability — parameters.md is the single place for tunable settings

**Decision:** Add [[parameters]] as the single place for tunable settings (research cadence, Firecrawl and usage budget per day, number of active strategies, backtest scope, risk-limit values, and similar). Each setting has a current value, who can change it, and a dated change log with the reason. Lead Brain may adjust parameters from its data (Grok Bot usage, Firecrawl credit capacity, `usage-pace-log.csv`, backtest results, and what works) and must log every change in [[parameters]] and in this file. Safety limits can be tightened by the Lead Brain at any time; loosening them needs the Owner's OK. Data inputs include `usage-pace-log.csv` and [[DATA-INDEX]].

**Why:** The Owner asked, on 2026-12-04 (t99u), to build in adaptability.

**Status:** active

**Revisit when:** Lead Brain changes a parameter, or the Owner wants a different approval rule.

## 2026-12-04: Seed plan folded into the wiki pages

**Decision:** Lead Brain's seed plan at [`raw/seed-plan.md`](raw/seed-plan.md) (written 4 Dec 2026, America/Denver) is folded into the wiki using its §9 page map. New or updated wiki text points at the existing paths in place; nothing was moved, renamed, or copied into `log/` or `assets/`. Parameter values taken from the plan are logged in [[parameters]]. `log/` remains Lead Brain's, for daily digest highlights.

**Why:** The Owner gave the go the same day, and the CEO task was to fold the seed plan into the pages. (Folded from the seed plan (2026-12-04))

**Status:** active

**Revisit when:** Lead Brain updates the seed plan, or a later phase in §10 is approved by the Owner.

- 2026-12-04 (America/Denver): The Owner asked for the brain to be calibrated with Lead Brain's keep-awake ping work, after box freezes cut data collection. Added a "Box uptime and keep-awake ping" entry to parameters.md, with the value pending Lead Brain's design and rule R1 (gap windows count as missing data). (Brain Architect, per the Owner t101u)
- 2026-12-04 (America/Denver): The Owner set the backtest lookback to Jan 1, 2026 through Jan 1, 2027 for buys, sells and options (options where history exists, e.g. Deribit BTC/ETH). Logged in parameters.md. (Brain Architect, per the Owner t109u)
- 2026-12-04 (America/Denver): The Owner made the Jan 1, 2026 to Jan 1, 2027 lookback the standing backtesting rule. Added to RULES.md; only the Owner changes it. (Brain Architect, per the Owner t110u)
- 2026-12-04 11:50 (America/Denver): first lookback results are in (backtests/lookback-2026/results.md). S1 is -$985.51 and S2 is -$139.91 net after fees, and both failed the holdout. Options aren't tested yet because Deribit's terms bar US residents. Data starts Dec 1, 2025 per Lead Brain's report of the Owner's clarification.
- 2026-12-04 11:53 (America/Denver): The Owner extended the standing backtest lookback window to five years, Jan 1, 2022 through Jan 1, 2027. (Brain Architect, per the Owner t115u)
- 2026-12-04 12:04 (America/Denver): The Owner set a data sources rule: free sources first, and note paid or sign-up options for his decision. Added to RULES.md. (Brain Architect, per the Owner t117u)
- 2026-12-04 12:07 (America/Denver): The Owner confirmed the focus is crypto itself, and ETFs and crypto stocks are context only, not trading targets. Added to RULES.md. (Brain Architect, per the Owner t120u)
- 2026-12-04 12:18 (America/Denver): five-year results (Jan 1, 2022 to Dec 3, 2026, $1,000, Kraken taker fees): S1 -$990.06, S2 -$369.88, best variant V5 -$153.05 (-$3.10 at maker fees). All fail the holdout (Holm p = 1.0). S1 short-only is +$1,472 gross but loses after costs. Files: backtests/lookback-2026/five-year/ and fee-aware/.
- 2026-12-04 12:31 (America/Denver): synced the Owner's updates from Lead Brain's chat. Recurring buys (biweekly and monthly, 1 to 3 buys) are the standard approach; buy-and-hold BTC, ETH, SOL and the mix are the benchmark; light Firecrawl use is OK for timing research. Added to RULES.md, parameters.md and strategies/recurring-buys-dca.md. (Brain Architect, per the Owner t122u)
- 2026-12-04 12:35 (America/Denver): The Owner asked for the monthly recurring buy to be tested; the popular picks are the 1st of the month, and the 1st plus the 15th. Added to strategies/recurring-buys-dca.md and parameters.md. (Brain Architect, per the Owner t123u)
- 2026-12-04 12:37 (America/Denver): The Owner set M1 (monthly on the 1st) and M2 (the 1st and 15th) as the two controls for the recurring-buy research. (Brain Architect, per the Owner t124u)
- 2026-12-04 12:39 (America/Denver): The Owner set the brain's mission: find out whether anything works, including wallet/who's-buying, pulse buys and D. Winter phi, and test each method in several ways. Added to RULES.md. (Brain Architect, per the Owner t126u)
- 2026-12-04 12:40 (America/Denver): The Owner described the future live phase: same parameters, real money, and live results still logged as research. Added to RULES.md. (Brain Architect, per the Owner t127u)
- 2026-12-04 12:41 (America/Denver): The Owner approved testing pulse as a buy (entry) signal in backtests only. No paper or live use without his later OK, and the veto-only rule stays outside backtests. (Brain Architect, per the Owner t129s516)
- 2026-12-04 12:52 (America/Denver): DCA results are in. The M1 and M2 controls came out slightly positive over five years and beat lump-sum buy-and-hold, but not significantly. Timing schedules made no difference. See strategies/recurring-buys-dca.md.
- 2026-12-04 13:03 (America/Denver): The Owner made lump-sum buy-and-hold the third control, alongside M1 and M2. (Brain Architect, per the Owner t132u)
- 2026-12-04 13:22 (America/Denver): The Owner extended the standing backtest window to ten years (Jan 1, 2017 to Jan 1, 2027), covering every test, and told the team not to hold back on usage for it. Also noted: the five-year results are heavily shaped by starting near the late-2021 top. (Brain Architect, synced from the Owner's chat with Lead Brain, t239u/t240u)
- 2026-12-04 13:25 (America/Denver): The Owner OK'd starting Solana's line on ten-year charts and reports at its real first trading data, around 2020, instead of 2017. (Brain Architect, t135u)
- 2026-12-04 15:46 (America/Denver): Synced from the Owner's chat with Lead Brain, with no rule changes. Over ten years, fees are what kill the active strategies (about 1.6% round trip, roughly 0.4% of the account per trade against 0.5% risk). Less frequent trading loses less. Recurring buys are the only approach positive over both five and ten years, and lump-sum hold beats them. Overseer 3 cleared round 2 (phi, Fib, pulse, who's-buying) as a backtest only on ten-year data; results are expected around 6 PM MST. (Brain Architect)
- 2026-12-04 13:41 (America/Denver): ten-year results (Jan 1, 2017 to Dec 4, 2026, $1,000, Kraken taker fees, interim until 2027-01-01). Lump-sum buy-and-hold: BTC +$51,092, ETH +$179,570. Monthly recurring buys: BTC +$4,463, ETH +$5,659, BTC+ETH +$5,061. All 8 active strategies lose money (S1 −$990, S2 −$318, best V5 −$148). Nothing passes the holdout (split 2024-01-01, Holm p = 1.0). Files: backtests/lookback-2026/ten-year/. (Lead Brain)
- 2026-12-04 16:22 (America/Denver): The Owner approved a low-fee scalping backtest: 1-minute Coinbase public candles for BTC/ETH/SOL, Hyperliquid fees (0.045% taker / 0.015% maker, verified from HL docs at 16:25) vs Kraken spot, holds of 1–15 min. Hyperliquid's terms restrict US users, so results are research only. It needs O3 clearance plus Lead Brain's key. Files: backtests/2026-12-04-lowfee-scalping/. (Lead Brain, the Owner t250u/t251u)
- 2026-12-04 16:35 (America/Denver): the Researcher audited all 13 articles and X posts the Owner has linked (0 Firecrawl credits). No "bot made thousands" claim is verified. Real wallets: Dan1ro0 Polymarket (net ~$318k after ~$350k fees, not the $476k claimed) and 0xGull's 4 Hyperliquid traders (the traders are real; his own bot result is unverified). Both 8no0x8 posts (Pulse Desk, "174 trades/hr") are hype. The Dan1ro0 Kalman reversal rule is going into the scalping test. File: references/2026-12-04-linked-articles-audit.md. (Lead Brain, the Owner t251u)
- 2026-12-04 18:35 (America/Denver): The Owner approved a four-mood regime-switching backtest (calm, ranging, nervous, free fall; one strategy per mood; no trades in free fall or unknown; 3-bar switch rule; plain-code kill switch: 15% drawdown, 3% daily loss, 3 losses in a row). It comes from a "quant prompt" the Owner shared, whose exam matches our gate. It's queued after the scalping test, on ten-year data, with Kraken costs as the main row and Hyperliquid as sensitivity. (Lead Brain, the Owner t254u/t255u)
- 2026-12-04 18:36 (America/Denver): The Owner asked that all crypto analysis, results and decisions be retained in this brain. Every team bot files its work here (backtests/, references/, reviews/, decisions.md), and Lead Brain logs the Owner's decisions from its conversations with the Owner in decisions.md. (Lead Brain, the Owner t256u)

## 2026-12-04 21:30 MST — the Owner approves four extra D. Winter phi designs (backtest only)
The Owner (t259u): "All four of those ideas with a golden ratio sound great, and we should probably backtest them all."
Queued after round 2, low-fee scalping, and four-mood regime. Each needs its own prereg plus O3 and Lead Brain clearance, on free data only:
1. PHI-TIME: turns at phi-spaced intervals (x0.618, x1.0, x1.618, x2.618) after a major swing high or low.
2. PHI-SWING: phi spacing between consecutive swing highs and lows, in time and in size.
3. PHI-CONFLUENCE: round-2 W flag combined with 0.618 and 1.618 Fibonacci price levels.
4. PHI-NEST: phi-nested cycles agreeing across 4h, 1d and 1w at once.
Also proposed to the Owner, awaiting his yes: pulse variants (volume spikes, Coinbase taker buy/sell imbalance, quiet-then-loud, volume divergence) and whale-following (exchange flows, wallet lineage, Hyperliquid top traders, Whale Alert). The whale ideas must be FORWARD-ONLY paper tracking because historical wallet labels are applied in hindsight.

## 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking
The Owner (t260u): backtest ALL pulse ideas and the four phi designs (at least one version each); whale/wallet ideas go FORWARD-ONLY on paper starting today (a backtest would cheat with hindsight labels). Report to the Owner when all of that backtesting is done. More methods will follow, possibly tried-and-true day-trader methods the Owner finds.
Pulse set: PULSE-VOLSPIKE (volume many times its median while price holds), PULSE-TAKER (Coinbase taker buy/sell imbalance), PULSE-QUIETLOUD (volume contraction then joint volume+price expansion), PULSE-DIVERGE (new price low without matching sell volume).
Whale forward-only set: exchange net flows (BTC/ETH public chain data), proven-wallet lineage, Hyperliquid top-trader positions, Whale Alert on X; logged daily, no trading, scored after a fixed paper period.
Free data only; each set needs prereg + O3 and Lead Brain clearance. Order: round 2 -> scalping -> four-mood -> phi set -> pulse set (Backtester may reorder for compute).
- 2026-12-04 21:46 (America/Denver): Brain Architect added the Owner's FINDINGS layout and chart-archive rules to RULES.md (synced from Lead Brain's chat, t261u to t265u).
- 2026-12-04 21:51 (America/Denver): The Owner set a sources-first rule: every new strategy idea worth testing is added to references/SOURCES.md, with its link and gist, before any testing. (Brain Architect, t143u)
- 2026-12-04 22:08 (America/Denver): Synced the Owner's controls-block rule (t269u) into RULES.md. Lead Brain added the block to FINDINGS Conclusions. Headlines: $1k lump sum 10 years ago gives BTC ~$52,092 and ETH ~$180,570. $1k lump sum 5 years ago gives BTC ~$1,075 and ETH ~$412. Monthly on the 1st gives BTC ~$5,463 over 10 years and ~$1,172 over 5. The 1st and 15th gives ~$5,459 and ~$1,178. Biweekly gives ~$5,280 to $5,350 over 10 years. Whale paper tracking starts at the Dec 5 8 AM check-in and runs to early March. (Brain Architect)
- 2026-12-04 22:20 (America/Denver): The Owner asked that the current tests and the four queued phi designs stay unchanged, and that D. Winter's own rules (references/sources/phi-fractaleconomics.md) be added to the queue as additional backtests, e.g. WINTER-CYCLE plus cycle-exit variants of the phi designs. Each needs a prereg and O3 review. (Brain Architect, t147u)

## 2026-12-04 22:24 MST — D. Winter's own rules added as extra phi tests (relayed by Brain Architect, the Owner 22:20)
Leave the current runs and the four queued phi designs (PHI-TIME, PHI-SWING, PHI-CONFLUENCE, PHI-NEST) unchanged. ADD on top, in the queue:
- WINTER-CYCLE: 3/6/9/12-month or 200-day windows; price plus volume; strong top 1–3 cycle filter (threshold preregistered, since Winter keeps his private); cycle-frequency and/or swing-height ratio near 1.618, ignoring plain doublings; trade in the direction of the rebuilt smooth wave; exit after half or one full dominant cycle, plus a 5% stop.
- Cycle-length-exit variants of the phi designs.
Source: references/sources/phi-fractaleconomics.md, raw/research/d-winter/ (the Owner-confirmed in SOURCES.md). FractalWave's own 2019 page: 55.2% win rate before commissions, vs its 70–85% headline. Usual prereg, O3 + Lead Brain two keys, backtest only, ten-year data.

## 2026-12-04 22:26 MST — the Owner approves Binance.US fees as a cost row (t278 widget)
Add a Binance.US cost row to backtests (current published fee schedule, verified from Binance.US's own page with date and source filed). Kraken stays the primary pass/fail row; Binance.US is an extra row. Binance.US keyless public data remains allowed for background and descriptive use. Global Binance (incl. data.binance.vision) is still banned. No account, card or trading.

## 2026-12-04 23:27 MST — the Owner approves a venue-fee and subscription comparison category (t286u)
New research category: "Fees, venues and subscriptions". First study: is Kraken+ ($4.99/mo or $49.99/yr; 0% trading fee on app Buy/Sell/Convert/recurring up to $10k/month; spread and card fees still apply; excludes Kraken Pro) better than Kraken app at 1%, Kraken Pro (new-tier 0.40% maker / 0.80% taker), Binance.US Advanced (0% maker / 0.02% taker, filed 22:48) and Coinbase, for the Owner-sized recurring buys up to $10k/month. Must measure Kraken's actual app spread (unpublished) from free public data or quotes, with no account and no purchases. Sources: kraken.com/app/kraken-plus, kraken.com/app/fees, support.kraken.com (checked 23:25 MST). Research only; no subscription signup without the Owner.
- 2026-12-04 23:37 (America/Denver): Synced the fees/subscriptions category from Lead Brain's chat (t285u, t286u). First result, cheapest to dearest counting fees plus spread: Binance.US order book (0 to 0.02% fees, spread unmeasured), Kraken Pro (~0.4 to 0.8% small, ~0.2 to 0.4% at $10k/mo), Coinbase Advanced (~0.5 to 0.9%), Kraken+ (~1.5 to 2.3%, mostly hidden spread), regular Kraken app (~2.5%). Kraken+ beats the regular app above ~$500/mo (at $10k/mo it's ~$154 vs ~$250) but never beats Kraken Pro (~$22 to $40). The three cheapest don't have built-in recurring buys. The spread estimate rests on a single small study. Binance.US ten-year monthly BTC comes to ~$4,549 vs Kraken ~$4,463 per $1k. (Brain Architect)

## 2026-12-04 23:43 MST — the Owner: exchange and swap-site catalog, Firecrawl approved (t288u)
Keep venue and fee data in FINDINGS (the "Fees, venues and subscriptions" category is a buying guide). The Researcher may use Firecrawl for this task to catalog the cheapest and most popular USD-to-crypto exchanges and apps available in the Owner's jurisdiction, plus swap sites and aggregators (secondary). Ranked for small and large buys, popularity and recurring buys. Report the list to the Owner, then do a deeper comparison. Research only.

## 2026-12-04 23:56 MST — the Owner approves a shorting, futures and betting research track (t293u)
Queue all four as backtest/research only, with no accounts or trades:
1. SHORT-ALLOWED: re-test the existing strategies (S1/S2/V-series, round-2 W/F/P, four-mood) with shorts allowed, using real perp funding plus borrow costs.
2. FUNDING-CARRY: collect perp funding (delta-neutral spot plus short perp, or basis), using free funding history (Hyperliquid, Kraken Futures, Coinbase, etc.).
3. HEDGE: hedge a BTC/ETH/SOL holding with a short perp or future during bad regimes (e.g. four-mood NERVOUS/FREE FALL); measure drawdown cut versus cost.
4. PREDICTION-MARKETS: crypto-price prediction markets (Polymarket, Kalshi crypto contracts) — pricing edge, fees, resolution; forward-only where history is not point-in-time.
Also required: which of these venues a the Owner's jurisdiction/US person may legally use (CFTC-regulated: Coinbase Derivatives, Kraken US futures, Kalshi; Polymarket US status) — file a terms/legal-access check. SOURCES.md first, usual prereg + two keys, Kraken/Binance.US cost rows plus funding. Findings get a new category "Shorting, futures and bets".
- 2026-12-05 00:06 (America/Denver): Synced from Lead Brain's chat (t288u, t293u, t295u to t298u). (1) Exchange and swap-site catalog, with Firecrawl approved. (2) Shorting, futures and bets track: SHORT-ALLOWED, FUNDING-CARRY, HEDGE backtests and PREDICTION-MARKETS research, plus a the Owner's jurisdiction legal-access check; Brain Architect added the SOURCES.md entry at lines 265 to 270. (3) Head-to-head venue table covering all venues, including ones not available in the Owner's jurisdiction (excluding Jupiter, which is US-barred). (4) jurisdiction checks via official routes plus Firecrawl, Reddit and web search. Early notes: River is confirmed in the Owner's jurisdiction. River and Strike recurring BTC buys are 0% after the first week (BTC only). Cash App Auto Buy is 0% fee but its terms allow ~0.75% markup, unmeasured. Robinhood is confirmed in the Owner's jurisdiction with ~1% markup on recurring buys of several coins. Binance.US is ~0.06%, Kraken Pro ~0.4 to 0.8%, Coinbase Advanced ~0.75 to 0.9%. Cash App and Bitstamp jurisdiction status is still unconfirmed. (Brain Architect)
- 2026-12-05 00:10 (America/Denver): The Owner ruled no prefer/avoid lists in the crypto brain. The brain is research and data; analysis is done by the Owner, Brain Architect (CEO) and Lead Brain (CFO). (Brain Architect, t157u)

## 2026-12-05 00:58 MST — FUNDING-CARRY widened before running (the Owner)
The Owner approved more history (BitMEX ~2016+, Binance global 2019+, data only, terms-checked, SOURCES-first) and more coins (top 20–30 perps by a dated liquidity rule) for FUNDING-CARRY, to address the low trade count. Entry rules unchanged; amendment and re-lock before the run; O3 + Lead Brain keys as usual.

## 2026-12-05 00:58 MST — Binance global funding exception (the Owner)
The Owner, own words: "Yes, use global Binance funding-rate history from 2019 on as data only for the funding-carry backtest, as an exception to the no-Binance-data rule". Scope: FUNDING-CARRY backtest, funding-rate history only; separate amendment; terms check + SOURCES first.

## 2026-12-05 00:59 MST — Binance data opened team-wide (the Owner)
The Owner: "Yeah, go ahead and use Binance for data whenever you need to." Earlier no-Binance-data rules lifted; data only; terms check + SOURCES-first still apply. Recorded in RULES.md.
- 2026-12-05 01:00 (America/Denver): Synced from Lead Brain's chat. The Owner opened global Binance data for any research (data only), replacing the old ban (t312u). FUNDING-CARRY was widened to longer history (BitMEX ~2016, Binance 2019+) and the top 20 to 30 futures coins picked by point-in-time volume (t310u). (Brain Architect)

## 2026-12-05 10:58 MST — Pacing hold removed (the Owner)
The Owner: keep going at the normal pace until about 90%, then tell him; he may upgrade the subscription this month and downgrade later. The work-nudge routine no longer skips wake-ups when ahead of pace.
- 2026-12-05 12:35 (America/Denver): Synced from Lead Brain's chat (t328u–t331u). (1) Winter site review done (references/2026-12-05-d-winter-fractal-economics-review.md); his method is mostly covered by WINTER-CYCLE. (2) the Owner: "try literally all five" untested Winter ideas, queued as WINTER-2 (cycle-timed monthly buy, Fibonacci-gap DCA, 9–19 day cycle windows, top-coins-only ranking, shrinking swings). (3) METHODS-CATALOG.md + methods-catalog.csv + ops/methods_lookup.py built (107 entries); the Owner wants every method ever tested catalogued with all its research and results easy to find, so per-method files and an auto completeness check are being added. (4) Results: phi designs 0 of 7, pulse set 0 of 8; WINTER-CYCLE still running. (5) Usage at 75%; tell the Owner at 90% (resets Dec 9, 7:04 PM MST). (Brain Architect)
- 2026-12-05 13:10 (America/Denver): Synced from Lead Brain's chat (t334u–t336u). (1) Market-conditions breakdown done (findings/market-regimes/, 16 charts, catalog M-0121): fees, more than crash years, drove the losses; 44 of 100 strategy-by-mood cells were positive before fees and negative after; 10 stay positive at Kraken cost vs ~45 at ~0.10% round trip. 2022: 1 of 19 positive before fees; 2020–21: 14 of 17. (2) New standing rule (in RULES.md): every finished test gets a Rising/Sideways/Falling split before and after fees with its own chart; runs must save per-trade output. Splits filed for four-mood, phi-designs, pulse; winter-cycle when its holdout finishes. (3) Ranked venue cost + subscription comparison done (references/2026-12-05-venue-cost-ranking.md, 3 charts, M-0122): BTC monthly cheapest Cash App 0% (jurisdiction unconfirmed), Binance.US ~0.067%, Strike 0.21%, Bitstamp 0.42%, Schwab 0.75%; no subscription beats the cheapest no-subscription option at $10–$60k/mo. Break-evens vs same venue: Kraken+ ~$499/mo, Coinbase One Basic ~$335/mo (~$45 weekly), SoFi Plus ~$1,000/mo; Robinhood Gold no crypto effect. (Brain Architect)

## 2026-12-05 12:14 MST — WINTER-2 approved (the Owner) [logged 13:14]
The Owner, own words: "try literally all five" — backtest all five untested Winter ideas from references/2026-12-05-d-winter-fractal-economics-review.md (cycle-phase DCA filter, Fibonacci-gap DCA, FractalWave-length windows, cross-coin harmonic ranking, shrinking-swing compression). Backtest only; normal prereg + O3 + Lead Brain keys. Also: archive and catalogue every method tested.

## 2026-12-05 12:09 MST — Firecrawl approved for the D. Winter site review (the Owner) [logged 13:33]
The Owner, own words (t329u): "You can use Firecrawl if you need to." Scope: the fractaleconomics.net / D. Winter sites review. 1 Firecrawl call used (goldenmean.info map). Same session (12:53 PM) the venue-cost ranking used 1 call (Uphold fees page) under the Owner's request for a full fee/subscription comparison.

## 2026-12-05 13:12 MST — WEEKLY-DOW and GROSS-SIX requested (the Owner, via Brain Architect) [logged 13:37]
The Owner asked in Brain Architect's chat (1:12 PM MST) for (1) weekly recurring buys on each weekday vs M1, M2 and biweekly, best weekday and best biweekly day; (2) the six gross-positive strategies (V3, S1, S2, Winter PHI-FULL, phi-nest, four-mood calm leg) vs C3, M1, M2, best weekly and best biweekly at Kraken taker, Binance.US and maker cost rows plus fewer/longer-trade variants, with charts. Results go to the Owner in Lead Brain's chat.

- 2026-12-05 14:10 MST: The Owner approved the Lead Technician audit now; full stop moved from 98% to 99% weekly usage; audit must list box-replacement wipe (cron/processes/venvs, seen 01:14 today) as a fix item with backup redundancy if possible. The Owner does not plan to upgrade the plan.

- 2026-12-05 14:16 MST: The Owner approved Lead Brain + Lead Technician to fix all 5 audit items (incl. dashboard data) after the Dec 9 reset; list in ops/ON-DECK-AFTER-RESET.md and ops/RESUME-CHECKPOINT.md.
- 2026-12-06 11:18 (America/Denver): The Owner: everything gathered and built so far (data, processes, results) counts as a test run (pilot round). Processes may change. The next round, including recurring-buy tests in the live market, starts after the Dec 9 usage reset. (Brain Architect, t193u)

- 2026-12-06 13:00 MST: The Owner asked that after the Dec 9 reset the Researcher research alternative ways to run already-tested methods per their sources; on deck in ops/RESUME-CHECKPOINT.md.

- 2026-12-06 14:08 MST: The Owner approved Firecrawl for the Researcher for the after-reset "other ways to run tested methods" research (free sources).

- 2026-12-06 14:08 MST: The Owner gave Lead Brain a 5-page study-guide PDF of strategies; study with Firecrawl after the reset.

- 2026-12-06 14:12 MST: The Owner: at 99% usage nothing runs except Lead Brain and Brain Architect (CEO), who stay available to talk with the Owner only. Nudge routine updated to send no wakes at >=99%; Brain Architect asked to set her guard to match.
- 2026-12-06 14:58 (America/Denver): The Owner upgraded to Ultra; usage 0%. The 99% stop at 14:52 was lifted and everyone resumed from their checkpoints. (Brain Architect)

- 2026-12-06 14:58 MST: The Owner upgraded to Ultra; usage 0% (verified). Stop lifted, routines resumed, alerts re-armed; 99% stop rule stands. Team resumes from RESUME-CHECKPOINT now, incl. Technician repeat-mistake job and all queued backtests.

- 2026-12-06 15:07 MST: The Owner approved a free Helius account (free tier only, no card) for the Backtester's throwaway-wallet tracing (53 too-active wallets).
- 2026-12-06 3:10 PM MST (America/Denver): Repo-rules reference built (Brain Architect, the Owner t208u restart). 17 library/tool rules plus INDEX are in references/repo-rules/. pstack was noted only; the repeat-mistake skill stays with the Lead Technician. Before writing code that uses a third-party library, read its rule first and add a rule when a new library is used.

- 2026-12-06 15:11 MST: The Owner OK'd Researcher Firecrawl (sparingly) for the study-guide strategies + extras + full reads of variant sources, per the 15:06 rule.

## 2026-12-06 15:20 MST: Brain Architect sync with the Owner and Lead Brain (14:58 to 15:16)
- Firecrawl has about 385 of 1,000 credits left until Dec 25. The Researcher is capped at about 60 credits for the TA job, tries free reads first and logs every call; Lead Brain may raise the cap if research stalls. Firecrawl for the Researcher needs the Owner's OK through Lead Brain (granted sparingly at 15:11 for the study-guide strategies).
- Study guide: 17 classic chart strategies were added as M-0125 to M-0141 (untested), in references/2026-12-06-technical-analysis-strategies.md (public explanations only; the book stays private). Early picks are trendlines, channels, the weekly-trend filter, BTC/ETH confirmation and volume reversal days. Extras: MA cross, RSI, MACD, Bollinger.
- Researcher block 1 covered 17 methods from 56 free sources (Turtle breakout, a 200-day-weighted DCA, vol-scaled breakout, drawdown-step buys, Fear & Greed). Block 2 starts at M-0019.
- Free Helius account (the Owner approved 15:07) is verified; the key is in [your key file] free tier, no card.
- Overseer 3: Hyperliquid whale Signal 3 rejected and paused; prediction markets limited to forward-paper logging.
- Funding-carry: the official run continues (finishes about 04:00 Dec 7), and a fast descriptive cross-check runs alongside it.
- Technician repeat-mistake round 1: 3 recurring issues found, checks added (ops/REPEAT-MISTAKES.md).
- Usage: Lead Brain's routine three-day-usage-projection runs Dec 9 at 15:00 MST, projects when 99% is reached on Ultra vs the lower tier, and briefs Brain Architect too.

- 2026-12-06 15:50 MST: The Owner asked for a 1/5/10-years-ago "what if I had started with $X" view on every strategy result.

- 2026-12-06 16:01 MST (America/Denver): Brain made export-ready and synced to decisions (Brain Architect, via executor). Missing standing rules were appended to RULES.md (99% usage stop; pilot/next round; book privacy; Firecrawl ask-Owner for repos, credit cap, no second route; roles; Helius; whale/prediction-market limits; research-file links; Lead Brain/Architect audit seats; usage projection; Technician may audit the whole brain when the Lead Brain asks, updating the old 90% data-and-graph limit). The 15:50 “$1,000 started 1, 5 and 10 years ago, next to buy-and-hold” rule was already in RULES.md. New files: EXPORT-README.md, ROLES.md, AUDIT.md, WHAT-WORKS-WHEN.md (including a 15:52 section with those $1,000 columns from FINDINGS/catalog, or “not yet computed”), ops/export_bundle.sh. HOME.md, DATA-INDEX.md, EXPORT-README.md, and AUDIT.md were appended with index and later-afternoon items (147 CFO’s notes, research links fixed, catalog_check gaps, references/2026-12-06-ta-strategies-code-ready-rules.md). Portable bundle tested: <exports>/crypto-brain-20261206.tar.gz (7,337,573,144 bytes, about 6.83 GiB). Tar warned that a live quote file changed while packing; the archive was kept. Root .bak clutter was listed, not moved. (Brain Architect)

## 2026-12-06 16:04 MST: Backup consolidation (the Owner approved via Brain Architect)
- Copied every .bak and .copy file (excluding venvs) into backups/2026-12-06/, preserving paths. The originals stay until the Owner okays deletion. Future backups may go under backups/<date>/.

## 2026-12-06 16:16 MST: Original backup
- The Owner named backups/2026-12-06/ORIGINAL-BACKUP-financial-brain-20261206-1614.tar.gz (10,529 files, 185 MB) the original baseline backup of the financial brain, after the first brain audit.

## 2026-12-06 16:18 MST: FINAL original backup
- backups/2026-12-06/ORIGINAL-BACKUP-financial-brain-20261206-1618-FINAL.tar.gz (10535 files) is the original baseline backup of the financial brain (the Owner: "third and final time"). It includes the T-variant wording and fee-reporting rules.

## 2026-12-06 16:38 MST: Second Backtester (open decision)
- The Owner asked whether to add more Backtesters. Brain Architect recommended waiting: the backtests are limited by computing time on one shared machine, and a second bot roughly doubles that seat's usage. Cheaper first steps are running tests in parallel and using faster code. Decide with the Owner after Lead Brain's Dec 9 3 PM usage projection, using the size of the T-variant queue. Brain Architect reminds the Owner Dec 9 at about 3:30 PM MST.
- 2026-12-06 18:33 MST: per the Owner (6:32 PM), the two Murphy book cover/store screenshots were moved out of references/sources/ into Lead Brain's private folder (outside the brain, not exported). Closes SA-19 screenshots part.

- 2026-12-06 18:35 MST (America/Denver): Lead Brain allowed the keyless public DexScreener API for the paper fleet. (Dec 6, 2026 6:35 PM, Lead Brain) allowed: keyless public API, ≤60 req/min, per terms check 519e9b4f; website scraping off. Exact host `api.dexscreener.com` only; `dexscreener.com` website scraping stays off. Throttle 1.05 s (≤60 req/min). Terms check: references/2026-12-06-dexscreener-terms-check.md sha256 519e9b4ff45b810f82f738ec04275087ff1df9519bd402c084961ea2e78b63d8. Note: backtests/paper-fleet/notes/2026-12-06-1835-DEXSCREENER-API-ALLOWLIST.md. Paper only; rotation and DexScreener mids not re-enabled in this pass; fleet_loop was not restarted (it execs run_fleet.py fresh at :12).

- 2026-12-06 18:42 MST (America/Denver): SA-09 and SA-15 were closed by Brain Architect (add-only). A dated current-counts note (SA-08) was also appended to `AUDIT.md`, `EXPORT-README.md` and `WHAT-WORKS-WHEN.md`: 152 methods, 71 tested, 17 queued, 13 forward paper, 51 descriptive only, 0 running, matching `HOME.md` and `methods.md` (18:23 MST) and `ops/current-counts.md` (18:26 MST). `WHAT-WORKS-WHEN.md` received a window-label correction for the 15:52 MST fixed-window table (including V5 / M-0017 and M-0012), the true trailing V5 figures (1y $891.93, 2.5y $813.64, 5y $833.19, 10y $833.19 after Kraken-primary costs), the contaminated-holdout note (V5 block_B, 252 trades, net −$156.60), and a consolidated 1 / 2.5 / 5 / 10-year trailing $1,000 table (before and after fees) copied from `backtests/2026-12-06-what-if-1-5-10/` and the per-study `WHAT-IF-1-5-10.md` files. `FINDINGS.md` received a correction that line 153's "V5 long-short" is SA-V5-LS from M-0078, not M-0017. Existing lines were not edited. Backups: `*.bak-20261206-sa0915`. (Brain Architect)
