---
date: 2026-12-03
topic: Pulse deep-dive E — can bots fake a "human heartbeat"? Evidence from open-source volume bots, exchange TWAP options, and my sample
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: ACCEPT as risk-raising evidence. "Ragged/ALIVE" can never count in favour of a buy. MACHINE/clockwork = lazy-bot veto only (SHRINK).
evidence_strength: strong (that timing can be and is randomized by available tools) — so "ragged gaps = human" is REJECTED as a safety signal
---

# Change log (revision 2026-12-03)
- Removed the unsupported consensus remark from the MACHINE line. The clockwork veto is now stated as the reviewed rule: lazy-bot veto only; absence of clockwork never clears a token (O2 E2, O3 1a).
- Sample CVs qualified. The BTC same-size stream's CV 2.28 mostly reflects **sub-second clumping**: median gap 0.082 s, 596 of 917 gaps < 0.5 s (rechecked), not human-like jitter. The BONK/WIF same-size streams span ~3 and ~1.7 days with median gaps 135 s and 196 s, so their CVs are weak evidence (O1 #5).
- A5- repo: GitHub reports a 2016 creation date despite 2025 Solana/Pump.fun content, so provenance is unclear (O1).
- Added: legitimate TWAP drips also look like clockwork, so a timing-only kill rule misfires on real algos (O2 C3, O3).

# Plain-English summary
The core claim in the 8no0x8 post the Owner flagged is: "Bots can draw any candle they want. They still can't fake a human heartbeat." Batch 03 argued this from academic timing-entropy results. This file adds **direct evidence from the tools themselves**. Free, public Solana volume bots on GitHub advertise randomized intervals, randomized sizes, and rotation across up to 100 generated wallets: the exact "ragged gaps, many wallets" pattern the Pulse Desk labels **ALIVE**. A major exchange (Hyperliquid) offers ±20% size randomization on TWAPs as a built-in button. In my own sample, an identical-size BTC buy stream (almost certainly automated) had *ragged* timing (CV 2.28). The heartbeat can be faked, and it is.

# Evidence, classed
| Source (date) | What it says | Class |
|---|---|---|
| A5-/solana-market-maker-volume-bot (GitHub, 272★, pushed 2025-11-03; GitHub shows a 2016 creation date, so provenance is unclear) | "Multi-wallet stealth: Rotate across many wallets to avoid obvious patterns"; "Stealth market maker: randomized intervals, buy/sell ratios, wallet rotation"; config `WALLET_COUNT=100`, `INTERVAL=10`, `MIN/MAX_SELL_DELAY_HOURS=24/72`; "SEO-optimized … for Pump.fun and Raydium" | **claim/README** (tool exists; not run by me) https://github.com/A5-/solana-market-maker-volume-bot |
| cicere/pumpswap-volume-bot (GitHub, 311★, 2025-07-16) | "Same-TX or human mode"; "Randomized transaction sizes for realistic PumpSwap activity"; "back-and-forth trades between ephemeral wallets"; suggests 3–5 s delay between cycles | claim/README https://github.com/cicere/pumpswap-volume-bot |
| imcrazysteven/Pumpfun-Volume-Bot (GitHub, 39★, 2025-09-09) | Multi-wallet distribution; `BUY_INTERVAL_MIN=30`, `BUY_INTERVAL_MAX=120` (random range) | claim/README https://github.com/imcrazysteven/Pumpfun-Volume-Bot |
| PanoramaSt/pumpfun-bundler (GitHub, 29★, 2024-09-09) | "bundle up to 28 wallets, undetected" | claim/README https://github.com/PanoramaSt/pumpfun-bundler |
| GitHub search "solana volume bot" (2026-12-03) | 337 repositories; "pump.fun volume bot" 76 | measured (search count) |
| Hyperliquid docs, TWAP "Randomize" | Suborder size "adjusted randomly up to ±20%" | documentation https://hyperliquid.gitbook.io/hyperliquid-docs/trading/order-types |
| Leakage-aware actor classification (arXiv, 2026-07-29; cited in batch 03) | Timing entropy: organic 3.33 vs MEV/Sybil 3.17 (barely separable) | measured (see batch 03 file) |
| **My run** (`backup-pulse-sample/same_size_rhythm.json`) | Coinbase BTC-USD 0.00019392-BTC buys: n = 918 in 27.7 min, gap CV **2.28**, but median gap 0.082 s and 596 of 917 gaps < 0.5 s, so the CV is mostly sub-second clumping. BONK 41,000,000-unit buys: n = 527, CV 1.97, and WIF 687.12-unit: n = 193, CV 2.02, span ~3 and ~1.7 days (median gaps 135 s / 196 s per O1), so those are weak evidence. What stands: size repetition reveals automation that timing CV misses | measured; operator unknown; no trading use |
| Search-result summaries on fake-volume spotting (OpenLiquid, Scorplabs blogs; r/solana threads) | Common tells: many trades from few "makers", fixed amounts, flat price on high volume, wallets funded from one source. Reddit threads **not read** (blocked) | claim (vendor/blog), unverified |

# What this means for the Pulse Desk's three states
- **MACHINE (clockwork, few wallets)** catches only lazy bots. It can be used as an advisory skip/veto only, never as a pass. It can also hit legitimate TWAP/algo drips, which look clockwork by design. On the CEX BTC sample, clockwork 10-s windows were ~0, so it would rarely fire on majors.
- **ALIVE (ragged, many wallets)** is what a volume bot with 100 wallets and random 30–120 s intervals produces. It never counts in favour of a buy ("ragged = human = safe" is REJECTED).
- **Better tells than timing** (from batch 03 + these READMEs): funder clustering of the "many wallets" (they're generated and funded from one main wallet; see the READMEs' "distribute SOL" steps), net position per wallet ≈ 0 (back-and-forth), same-tx buy+sell (WT1 rule, Meme Coin Factories), size repetition.

# Concrete test design
1. **Adversarial simulation.** Generate synthetic flow with the documented bot settings (100 wallets, uniform 30–120 s intervals, ±20% sizes, back-and-forth) and mix it with real pump.fun flow. Measure how often a gap-CV classifier says ALIVE (expected: almost always) vs a funder-cluster + netting classifier.
2. **Ground truth from a known bot.** Find tokens where the deployer publicly used a named volume service, if traceable. Otherwise use WT1-labelled tokens.
3. **CEX check.** Size-repetition streams (like the ~$10 BTC drip, counted on taker events so aggregated fills aren't double-counted) vs gap CV, on Binance.US plus Coinbase/Kraken proxies. Report how many streams each method flags. Descriptive only; pre-registered in `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md`.

# Risks
- READMEs are marketing. I didn't run any of these tools and won't (running them would be wash trading).
- Some repos with "volume booster" names may be scams themselves (wallet-key stealers). Classic warning for repos that ask for private keys; not verified for these specific repos.
- Synthetic adversaries may be easier or harder than real ones.

# Hype / pump flags
- **Pump sign:** volume and "unique wallets" rising while price is flat and wallets net to zero.
- **Hype:** "bots can't fake a heartbeat". Public tools exist specifically to fake it.
