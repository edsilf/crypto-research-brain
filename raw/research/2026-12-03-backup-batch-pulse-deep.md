---
date: 2026-12-03
topic: Backup batch — deeper dive on order-flow "pulse" buys (beyond main batch 03)
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: SHRINK overall. A–D are veto/pause-only signals. A as an entry, any entry in B/C/D, and any trading use of the sample numbers are REJECTED. E, F (finding), G (inventory, SHRINK-noted) and the H method are accepted as evidence or inventory.
tools: ReadTranscript (the Owner ↔ Lead Brain chat), x API (posts, user timeline), arXiv API + full-text PDFs (pdftotext), WebSearch/WebFetch, GitHub REST search + READMEs, DexScreener/PumpPortal docs, Coinbase/Kraken public trade endpoints, Binance.US public endpoints (availability probe only, see backup-pulse-scaled/FEASIBILITY.md). Firecrawl tried for Reddit (unsupported site). No trades, transfers, or posts made.
---

# Change log (revision 2026-12-03)
- Reviews applied: `raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md`, `overseer-2/2026-12-03-backup-batch-pulse-deep-review.md`, `overseer-3/2026-12-03-backup-batch-pulse-deep-review.md`. Where they differed, the stricter was used.
- Index re-framed: A–D are veto/pause only, with REJECT lines for entry uses. Removed the unsupported consensus remark from file E.
- Venue: The Owner buys on a spot venue (per owner). All "where the Owner trades" wording for Coinbase/Kraken removed; they are proxies.
- Numbers fixed across files:
  - F1 94.5% tied to the 317-event Binance CV, and 2020 vs 2023 feature importances separated (A).
  - VIP lead 1–10 s (2023) vs 3 s (2020) (A).
  - Rubin-S holdout R² −0.28% at 1 s / −1.95% at 100 ms (B).
  - Easley AUC: now the paper's table figures, aggregated 0.538 / 0.530 (B; follow-up below).
  - Silantyev kept unverified (B).
  - Adjacent-minute TFI: BONK −0.184, WIF −0.027 (B, H).
  - $20/$30 drips = aggregated $10 fills (C, H).
  - 8no0x8: 16 of 23 at 19:30:00 UTC (F).
  - 78.3% multi-print, 2.326x all / 2.55x buys (G, H).
  - Burst threshold look-ahead disclosed; BONK/WIF t-stats caveated (H).
  - results.json mtime 22:05 MST explained (H).
- Removed tests: "buy at detection" entry, social-burst lead / trade-ahead-of-pump-schedules, CVD divergence fade, Hyperliquid TWAP-follow, wallet-score replication, post-cascade bounce, per-event early warning.
- Scaled test: frozen prereg `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md` (sha256 in `backup-pulse-sample/PREREG-HASH-LOG.md`); feasibility and blockers in `backup-pulse-scaled/FEASIBILITY.md`.
- Follow-up 2026-12-03 22:48 MST: Overseer 3 withdrew its OAX correction (the "4+ BTC sell at +41%" detail), so file A's quoted "over 4 Bitcoins" passage stands. Also synced with the B and A follow-ups: Easley AUC is now the paper's table (0.538 / 0.530); Rubin-S is the per-day mean holdout R²; the fast setting is 5-s/50-min (2020) vs 35 min (2023).
- 2026-12-03 23:30 MST (cross-check raw/research/2026-12-04-crosscheck-backup-deep-dives.md): B row: Easley's 0.54–0.61 band is in that paper's own text while Table 2 shows 0.538 / 0.530; both are now stated and the earlier ELOZ-only attribution is withdrawn (P3.2). A row: La Morgia 2020's random 50/50 split added (P1.5). F row: count unchanged at 16 of 23, because the cross-check's 18 of 27 did not reproduce on my 23:28 MST re-pull; see the 8no0x8 file's change log (P4.5).

# Index
| # | Idea | One-line takeaway | Allowed use (post-review) | File |
|---|---|---|---|---|
| A | Rush orders = buy-burst signature of coordinated pumps (the Owner's "whale groups all buy at once") | Same-millisecond market-buy bursts flagged announced pumps at 25-s resolution in labelled 2018–2021 Binance data. F1 91.8% (2020, 104 events); 94.5% (2023, 317-event 5-fold CV). Random CV; the 2020 paper also has a random (not time-ordered) 50/50 train/test split, 91.1% precision / 89.9% recall at the threshold picked on the train set, with test "very similar". No out-of-time holdout. Higher tiers act 1–10 s earlier (3 s in 2020); insiders rest sells above. Pumped coins average ~30% lower a year later | **Veto/stay-out only** (SHRINK). Manual checklist until a pre-registered read-only test on Binance.US. Entry = **REJECT** | `2026-12-03-backup-pulse-rush-orders-coordinated-pumps.md` |
| B | Signed buy pressure (TFI/CVD, OFI, VPIN, Coinbase buyer ratio) | Explains same-interval moves (my run: corr +0.22 to +0.32). Forward: Rubin-S per-day mean holdout R² −0.28% at 1 s, edge 0.085 bps. VPIN/Roll predict next-day volatility-regime changes (Table 2 aggregated AUC 0.530–0.538; the paper's text states .54–.61 per feature and >.55 averaged, so text and table disagree), not direction | Explanation = background (ACCEPT). VPIN/lagged TFI = **research-only pause** (SHRINK). Direction/entry and buyer ratio as a signal = **REJECT** | `2026-12-03-backup-pulse-signed-flow-imbalance.md` |
| C | Whale execution footprints (metaorders, public Hyperliquid TWAPs, wallet-identified flow) | Whales split orders (square-root impact well measured). Hyperliquid TWAPs show intent, not outcome. Wallet identity adds 10.88% → 12.31% 1-s R², pre-cost, no profit shown. The sample drip is 918 single-print ~$10 buys (the $20/$30 sizes are aggregates) | Context + research-only drip feature (SHRINK). Any entry/copy = **REJECT** | `2026-12-03-backup-pulse-whale-execution-footprints.md` |
| D | Forced-flow pulses: liquidation cascades (x_insider4 "Liq Mapper/Funding Watch") | Oct 2025 cascade was front-loaded (87.8% of forced selling in 30 min). No variable is event-invariant; variance compression is population-level only | **Block-only reactive pause**, backtest first (SHRINK). Per-event early warning, bounce entry and x_insider4 = **REJECT** | `2026-12-03-backup-pulse-liquidation-bursts.md` |
| E | Can bots fake the heartbeat? | Yes. Public volume bots ship randomized intervals/sizes and 100-wallet rotation; Hyperliquid offers ±20% TWAP size randomization. "Ragged = human = safe" fails. The sample CV 2.28 is mostly sub-second clumping | ACCEPT as risk-raising evidence. Clockwork = lazy-bot advisory veto only; ragged never counts for a buy | `2026-12-03-backup-pulse-bots-fake-the-heartbeat.md` |
| F | 8no0x8 account pattern | 16 of 23 original posts at exactly 19:30:00 UTC (20 of 23 within 19:30:00–19:31:10); four different systems credited with big wins in 6 days; templated hype openers | ACCEPT the finding; every P&L claim **REJECT** as evidence | `2026-12-03-backup-pulse-8no0x8-account-pattern.md` |
| G | "The devices it uses": data/tool stack | Each Pulse Desk metric mapped to a feed. Binance.US public trades give ms timestamps + isBuyerMaker but only the latest 1,000. CEX feeds have no wallet IDs. PumpPortal trades are metered and need a funded wallet | Inventory for read-only research (SHRINK-noted). Funded/metered feeds only with the Owner's approval | `2026-12-03-backup-pulse-tool-stack-devices.md` |
| H | Sample run on Coinbase/Kraken (proxies, not Binance.US) | Coinbase BTC: 57.0% of prints share a timestamp with the previous print; 78.3% sit in multi-print timestamps; 2.326x print inflation (2.55x for buys). Clockwork windows ~0. Burst threshold was look-ahead; TFI explains, doesn't predict | Method ACCEPT. Any trading use **REJECT** | `2026-12-03-backup-pulse-sample-run.md` + `backup-pulse-sample/` |

# Coverage of what the Owner shared/discussed with Lead Brain (from its conversation with the Owner)
| Item | Date shared | Where covered |
|---|---|---|
| x.com/8no0x8/status/2128572480688160982 ("heartbeat" Pulse Desk; ALIVE/MACHINE/FLATLINE; 10-s gap window; 5 agents; buys/min, jitter, unique wallets, mcap) | Dec 3, 7:08 PM MST | Batch 03 (post/video/thread); here: F (account), E (heartbeat claim), G (devices), H (measured on real data) |
| Quoted guide x.com/8no0x8/status/2110366846566183383 | Oct 14 (quoted) | Batch 03 read it (no pulse method; says the AI shouldn't sit in the trading path). Referenced in B/F |
| "Please note that 'pulse method' and the devices it uses" | Dec 3, 7:10 PM MST | G |
| "Lineage of whales … and pulse buy stuff" (Dec 3, 9:26 PM MST) + the Owner's Nov whale-coordination remarks (whales in a Reddit group all buy/sell at set times) | Nov / Dec 3 | A (coordinated pump bursts, PERSEUS masterminds), C (how whales execute) |
| x.com/x_insider4/status/2125646538311455146 (Fable: Funding Watch, Liq Mapper, Whale Watch) | Nov 26, 6:18 AM MST | D (liquidation pulses), C (Whale Watch → wallet flow) |
| Coinbase alert "buyers outnumbering sellers 3.7 to 1" (Lead Brain's Nov 21 email digest) | Nov 21 | B (what the stat measures: users, not dollars) |
| x.com/mikoggez/status/2127055985369928046 (rug graveyard / dev funding) | Nov 29 | Whale lineage, not pulse. Batch 02 covers it; E links funder clustering as the better bot tell |
| x.com/Dan1ro0/status/2124620166893891891 (Kalman, Polymarket 5-min BTC) | Nov 25 | Not a pulse method; similar "Kalman on the hype" memecoin claim from 8no0x8 noted in F |
| Validation refs: RohOnChain 2125983264603320331, x_insider4 four gates, 51bodila list, 0x_exit desk, RetroChainer, tsukiema | Nov 25–29 | Used only as test rules (70/30 day-blocked, t > 3, block permutation, 100+ trades); costs now follow the team cost rule (max(taker + measured spread + slippage, 0.70% RT CEX / 2% per side DEX), also at 2x) |

# What's new vs main batch 03
- Full-text mechanics of rush orders (same-millisecond grouping, 25-s/7-h windows, 2020 vs 2023 feature importances, VIP 1–10 s head start, insider sell-limit), plus 2026 Telegram-scale and long-run outcome studies (A).
- Signed-flow literature and a pre-registered holdout showing explain ≠ predict (negative holdout R²), and the Coinbase buyer-ratio definition (B).
- Whale execution mechanics and public TWAP data; wallet-identity flow study from Nov 2026 (C).
- Liquidation-burst pulses (D). Direct tool evidence that bots randomize timing (E). Author-account audit (F). Feed inventory incl. Binance.US (G).
- First measurement on US-accessible proxy venues (Coinbase/Kraken) (H).

# Soonest testable (read-only, veto/pause/descriptive only; see the frozen prereg)
1. **Rush-order z as a veto** on Binance.US (venue) plus Coinbase/Kraken proxies, threshold frozen on a prior window. Report alerts per pair per month and losers avoided vs good entries blocked. Thin Binance.US pairs may make it degenerate.
2. **Forced-flow / VPIN-TFI pause** vs a random pause at the same rate (drawdown, block permutation, cost rule).
3. **Same-size drip vs gap-CV** (descriptive), counted on taker events.
4. **Adversarial bot simulation** (100 wallets, 30–120 s random intervals, ±20% sizes) to score gap-CV vs funder-cluster/netting classifiers (on-chain only; no bot is run).
Removed: Hyperliquid TWAP-follow, any entry test, and any "trade ahead of pump schedules" test.

# Sources I couldn't reach
- **Reddit** (r/algotrading order-book-imbalance thread; r/solana volume-bot threads): curl `.json` → 403, Firecrawl → "unsupported site", WebFetch old.reddit → 403. Only search-engine summaries used, labelled as such.
- **x_insider4 full note text**: X API returned truncated text; the fuller wording comes from Lead Brain's earlier read with the Owner.
- **8no0x8 trailing t.co links**: expanded URLs not returned by the API call.
- **Silantyev 2019 R² figures**: journal PDF body not re-read. The 75.2% 1-h TFI figure is reported by Overseers from the author's 2018 Medium essay; OFI ~55% unverified. Labelled unverified.
- Kraken public API rate-limited twice (succeeded on retry).

NEEDS_BROWSER: https://www.reddit.com/r/algotrading/comments/1pgsphr/algo_only_based_on_orderbook_imbalance_could_it/ (the site refuses fetches; open it in a browser)
