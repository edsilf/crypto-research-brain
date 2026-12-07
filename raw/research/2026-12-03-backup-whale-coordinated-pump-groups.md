---
date: 2026-12-03
topic: Coordinated whale and pump groups (Telegram/Discord/Reddit). How they buy, how insiders pre-position, what happens to late buyers. The Owner's "whales in a Reddit group coordinate buys" idea.
author: Backup Crypto Researcher
status: backup revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: ACCEPT the phenomenon; SHRINK to veto/avoid only; joining, copying, front-running or timing around a group = REJECT outright.
binance_us_execution: avoid-only. The Owner can apply a manual skip on Binance.US: a coin that moved sharply with no catalyst and with promotional chatter is skipped. It may only block a buy, never add one. The automated minute-bar flag is offline-only until it passes the pipeline. For DEX paper trades only, a sell simulation (honeypot check) is mandatory before any buy and is never a reason to buy.
builds_on: not in batch 02. Overlaps backup-pulse-rush-orders-coordinated-pumps.md (see De-duplication).
evidence_strength: strong for the phenomenon (several measured datasets, 2018–2026, mostly CEX small caps and Telegram); moderate as a veto idea (untested on the Owner's venue); joining = likely unlawful and loss-making
---

# Change log (revision 2026-12-03)
- Restored the Xu & Livshits context: the "60%" is a model backtest on a 9-coin test sample with assumed profit, only for small retail size, in 2018–19 market structure. Overseer 3; matches the pulse file.
- Karbalaii events are now labelled algorithm-flagged, not confirmed pumps (my earlier "confirmed P&D events" was wrong). Its single citation in this batch lives here. Overseers 2, 3.
- "Illegal" changed to "likely unlawful market manipulation in many jurisdictions; counsel to confirm". The exclusion stands either way. Overseer 3.
- De-duplicated against backup-pulse-rush-orders-coordinated-pumps.md: this file keeps the veto and legal framing; detection timing and rush-order thresholds stay in the pulse file. Overseers 2, 3.
- Allowed-use section and the binance_us_execution line added. The minute-bar veto now needs X/Y/Z tuned on 70% only, a "no catalyst found" condition, and an offline test before any use.
- Removed the USENIX venue note I had not re-checked (the pulse file cites it).
- 2026-12-03 23:30 MST (cross-check raw/research/2026-12-04-crosscheck-backup-deep-dives.md, W3.5): Cernera denominator corrected. 99.3% = 2,611 of about 2,629 honeypot ("Bait-and-Trap") operations (71.5% of 3,677), not 99.3% of all 3,677 events. Verified against arXiv 2610.10149 full text (classification text "we classify 2,629 opera[tions]", the 2,629 (71.5%) / 1,048 (28.5%) table, and Table 2 "Token creator ↑ $7,104,516 $2,721 2,611 (99.3%)"). The veto conclusion is unchanged.

# Coordinated pump groups

## Where this came from (the Owner and Lead Brain)
The Owner to Lead Brain: "there are like Reddit groups of super big crypto whales and they all just kind of coordinate when to buy, sell" (t23u); "they just all decide to buy this, trade this, sell this at this time. That's ... market manipulation" (t24u). He also described tiny coins whose creators announce "we're going to pull the rug at this point" (t23u).

## Plain-English summary
Organized pump groups are real and well measured, mostly on Telegram and Discord (the 2021 Reddit "crowd pumps" on DOGE and XRP were a separate case). Insiders buy first, in one dataset mostly within the hour before the call. The crowd buys the spike and late buyers lose. A year later, pumped coins were on average about 30% lower relative to comparable coins. On DEXs in 2026, many "pumps" are honeypot tokens you can buy but not sell, and token creators profited in 99.3% of the about 2,629 honeypot ("Bait-and-Trap") operations (2,611 of 2,629), which are 71.5% of the 3,677 events. The only use for the Owner is a veto: avoid coins with group-call patterns. Joining or front-running them is likely unlawful and puts you on the losing side.

## Sources and evidence class
| Source | Date | Class | Key content |
|---|---|---|---|
| Xu & Livshits, "The Anatomy of a Cryptocurrency Pump-and-Dump Scheme", https://arxiv.org/abs/1811.10109 | 2018-11-25, v2 2019-08-17 | detection measured; profit simulated | "412 pump-and-dump activities organized in Telegram channels from June 17, 2018 to February 26, 2019". The "as high as 60%" return is a model backtest on a **9-coin test sample with assumed profit**, which "only applies to small retail investment", in 2018–19 conditions. Class (c). |
| La Morgia, Mei, Sassi, Stefa, "The Doge of Wall Street", https://arxiv.org/abs/2105.00733 | 2021-05-03, v2 2024-09-02 | measured | About 900 events over 3+ years; detection "in 25 seconds" at 94.5% F1. Covers the Reddit crowd pumps. Detection details in the pulse file. |
| Karbalaii, "Microstructure and Manipulation: Quantifying Pump-and-Dump Dynamics", https://arxiv.org/abs/2504.15790 | 2025-04-22 (preprint) | measured on **algorithm-flagged** events (not confirmed pumps); profits simulated | Poloniex, 1,021 tokens: "70% of pre-event volume transacts within one hour of the pump announcement". Insider profit lower bounds "median returns above 100%" under assumed exits (class c). "Pre-accumulation" vs "on-the-spot" archetypes. |
| Clough & Edwards, "Pump, Dump, and then What?", https://arxiv.org/abs/2309.06608 | 2023-09-12 | measured | 765 coins: "an average 30% relative drop in price a year after the pump event". |
| Ardia & Bluteau, https://arxiv.org/abs/2306.02148 | 2023-06-03 | measured | Twitter-reliant investors sell late and take "significant losses". |
| Cernera, La Morgia, Mei, Sassi, "Pump-and-Dump meets Honeypot Tokens", https://arxiv.org/abs/2610.10149 | 2026-10-07 | measured | 83 Telegram channels, 3,677 events on BSC and Ethereum; honeypots that let buyers in but block selling; "organizers gain in 99.3% of cases, extracting over $7 million". The 99.3% is of the 2,629 honeypot ("Bait-and-Trap") operations, not all events: Table 2 gives token creators ↑ 2,611 (99.3%), total $7,104,516; honeypots = 2,629 of 3,677 = 71.5%. Defense: sell simulation before buying. |
| Moura, Paoletti, Ferreira, Almeida, https://arxiv.org/abs/2609.01176 | 2026-09-01 | measured | 14,499 Telegram channels, 20M+ messages: "47 events consistent with potential pump-and-dump activity"; signals precede moves by seconds; P&D text "linguistically indistinguishable" from organic talk. |
| Mahrous & Di Pietro, "PumpSense", https://arxiv.org/abs/2605.09431 | 2026-05-10 | measured | 39 groups, 2,246 announcements; detection F1 0.79/0.83. |

## How the groups "buy" (measured pattern)
1. Organizers pre-accumulate, mostly in the last hour (Karbalaii, algorithm-flagged events), sometimes earlier.
2. The coin and exchange are announced at a set time; the crowd buys within seconds (Moura).
3. Insiders sell into the spike; late, Twitter-driven buyers lose (Ardia & Bluteau).
4. DEX variant: honeypot, buyers cannot sell (Cernera 2026).
5. Aftermath: about 30% relative underperformance after a year (Clough & Edwards).

## Allowed use
- **Manual avoid rule (Binance.US):** skip a coin that moved sharply with no catalyst found and with promotional chatter. Block-only.
- **DEX paper trades only:** a sell simulation (eth_call of a sell through the router) before any buy, mandatory. Passing is necessary, never a reason to buy.
- **Offline flag (no money):** Coinbase/Kraken minute bars. Flag (a) a ≥X× 1-minute volume spike, (b) a ≥Y% jump with no listing or news found, (c) a ≥Z% retrace within 30 minutes. Tune X/Y/Z on the first 70% only and test on the last 30%. Compare 30-day forward returns of flagged vs matched unflagged small caps, and report the false-flag rate on news-driven moves. Output is an "avoid for N days" list. Prereg, hash and log before code. Detection timing and rush-order thresholds come from the pulse file, not duplicated here.

## De-duplication with backup-pulse-rush-orders-coordinated-pumps.md
- Shared sources: Xu & Livshits, La Morgia, Clough & Edwards, Moura. The pulse file owns detection timing, rush-order thresholds and the "clockwork wash-bot" item. This file owns the veto/avoid framing, the honeypot defense and the legal note.
- Unique here: Karbalaii, Ardia & Bluteau, Cernera 2026, PumpSense.

## Risks
- **Legal:** joining or coordinating a pump to dump on others is likely unlawful market manipulation in many jurisdictions; counsel to confirm. Excluded regardless.
- **False flags:** real news pumps such as listings look similar, so "no catalyst found" is required.
- **Bait:** "VIP" tiers get earlier access; the public call is the VIPs' exit.
- **Transfer:** most data are 2018–2023 CEX small caps and Telegram; detection on the Owner's venue is untested.
- **Unknowns:** false-flag rate on Coinbase/Kraken: unknown.

## Hype flags
"Join our whale group" and "VIP signal" posts are the business model these papers describe. Any profit claim from following pump calls is class (c) at best.
