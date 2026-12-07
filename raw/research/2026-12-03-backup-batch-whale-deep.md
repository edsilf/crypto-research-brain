---
date: 2026-12-03
topic: Backup batch, whale lineage deep dive (tracing dev and whale wallets by funding source; how whales buy). Index.
author: Backup Crypto Researcher
status: backup revision 2026-12-03 (after Overseers 1/2/3: SHRINK, veto and context layer only, no follow signal)
revision: 2026-12-03
overseer_verdict: SHRINK overall. Nothing is approved as a trading rule; nothing moves to paper. A hit may block or shrink; a clean result is "no information", never a pass. Unknown on a safety check = REJECT for trading.
binance_us_execution: only two items touch the Owner's venue. Exchange-flow (file 5) is a dashboard context line only. The pump avoid rule (file 6) is a manual block-only skip. Everything else (Solana, Hyperliquid, Polymarket) has no Binance.US path. Any future rule: backtest, 30 days paper, small size, the Owner's approval, manual buy with a stop, 0.5% risk, 1x exposure, 2% daily stop.
builds_on: 2026-12-03-batch-02-whale-lineage.md and its 8 whale-* files (not repeated)
reviews: raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md; overseer-2/2026-12-03-backup-batch-whale-deep-review.md; overseer-3/2026-12-03-backup-batch-whale-deep-review.md
method: Lead Brain transcript (dc2f6528…, all 889 positions), X API, Firecrawl, arXiv, Solana/Arbitrum public RPC, Hyperliquid info API, Coin Metrics community API. Nothing traded, moved, or posted.
---

# Change log (revision 2026-12-03)
- 22:20 MST amendment (kept, below): person names removed or marked UNVERIFIED, full wallet address shortened, the non-existent LIBRA full address removed, Marino "not supported (mixed)".
- All six files revised with change logs; per-file details there. Where reviewers differed, the stricter one was applied.
- Strength column rewritten to the overseer verdicts. CLEAN label dropped everywhere. ETH netflow is now weak/context. The false merge is placed at hop 3 (0x574baf), not 0xb317. Trace 3 is 3 of 6 (6 traced / 6 errors / 3 skipped).
- Hoang & Baur primary cited. DOJ paragraph removed from the fresh-wallet file (wallet level only). Xu & Livshits context restored. Karbalaii marked algorithm-flagged.
- Each file has a Binance.US execution line. De-duplicated against backup-pulse-rush-orders-coordinated-pumps.md and backup-pulse-whale-execution-footprints.md.
- New verification under prereg (sha256 2971f71f99cd6826511b4088ba56f1b8dc9b634305a61339981a1c4904cc8eeb, frozen 2026-12-03 22:28:53 MST; amendment 1 sha256 f8fd07c2c3c0b8c0c07190f08afd09aeaa4e59c7497aeac46d198ed37bfebf8e, 22:29:38 MST). Files: <workspace>/backup-whale-deep/prereg/ and reconcile_out.txt.
- "Soonest testable" reranked as offline-only research; handles of pseudonymous posters kept out of the summary lines.

# Backup batch: whale lineage, deeper

| # | File | One-line takeaway | Verdict / strength |
|---|---|---|---|
| 1 | [bloodline sort audit](2026-12-03-backup-whale-bloodline-sort-audit.md) | Only the rug-linked-funder leg survives, as a veto (hit = skip, miss = nothing). The post's "buy" leg has no support: Marino et al. find no gain from prolific creators and only a thin top-10 signal on graduation, not profit. "Nothing found in 3 hops" is usually a trace that hit a service. Profits are self-labelled simulated. | SHRINK: veto moderate as phenomenon, lift unmeasured; buy leg REJECT; 3-wallet leg REJECT; profits REJECT |
| 2 | [worked lineage traces](2026-12-03-backup-whale-worked-lineage-traces.md) | Free traces show three failure modes. A no-KYC swap dead end after one hop. A false merge at hop 3 (0x574baf…, a likely UBTC system address, inference) shared by both tariff shorts. Hop chains in 3 of 6 traced creators in a biased 15-token sample (DESCRIPTIVE ONLY: the definition was written after seeing those traces). Service-address list published; it is incomplete, its label accuracy is unknown, and it is never a pass gate. | SHRINK: measured, tiny n; failure-mode evidence and candidate veto feature only |
| 3 | [fresh-wallet pre-event funding](2026-12-03-backup-whale-fresh-wallet-pre-event-funding.md) | Two after-the-fact cases share a shape: new wallet, test transfer, burst or probe-then-scale, fast exit. Selected on outcome; false-alarm rate unknown; CEX amount matching does not show control. Wallet level only. | REJECT for money; offline forward log only; anecdote/claimed |
| 4 | [how whales execute buys](2026-12-03-backup-whale-how-whales-execute-buys.md) | Count orders, not fills (51 orders → 10,694 fills, one wallet-day). Announced Hyperliquid TWAPs had less impact and little front-running. Co-entry is often a race to the CEX price. | SHRINK: context only; moderate as mechanism, none as signal |
| 5 | [exchange-flow accumulation tells](2026-12-03-backup-whale-exchange-flow-accumulation-tells.md) | ETH intraday netflow evidence is in-sample, R² ≤0.003, no costs. BTC evidence conflicts and runs partly backwards. Free daily data is "flash", restated and broken in 2026. A daily check shows no usable effect. | SHRINK: weak / context display only; BTC, accumulation streak, whale ratio REJECT |
| 6 | [coordinated pump groups](2026-12-03-backup-whale-coordinated-pump-groups.md) | Pump groups are real and well measured. Insiders pre-buy, late buyers lose, 2026 DEX pumps are often honeypots. Use only as an avoid rule and a DEX sell-simulation check. | Phenomenon ACCEPT (strong); veto SHRINK (moderate, untested on venue); joining REJECT (likely unlawful; counsel to confirm) |

## The Owner's links and ideas from the Lead Brain chat, and where each is covered
| Item (from transcript dc2f6528) | Whale-relevant? | Covered in |
|---|---|---|
| https://x.com/mikoggez/status/2127055985369928046 (2026-11-29, "bloodlines") and the Owner's note that it "traces back coins to the original sort of rich people that have a track record of ... rug pulling" | yes, core | files 1, 2 |
| Quoted article https://x.com/mikoggez/status/2126679738848592364 (2026-11-28) | yes | file 1 |
| https://x.com/x_insider4/status/2125646538311455146 (2026-11-25, "Whale Watch") | yes | file 4; copy evidence in batch 02 |
| The Owner t23u/t24u: whale groups "coordinate when to buy, sell"; devs announcing rugs | yes | files 6, 3 |
| The Owner t70u/t78u: "lineage of where the buys come from" | yes | files 2, 3, 4, 5 |
| https://x.com/8no0x8/status/2128572480688160982 (pulse) | adjacent | pulse batch; not repeated |
| https://x.com/0x_exit/status/2126984061474193716, RohOnChain desk rules (post now not found via X API), https://x.com/51bodila/status/2126760696079683802 | process | rules used in test designs |
| https://x.com/Dan1ro0/status/2124620166893891891, https://x.com/tsukiema_/status/2124535848179777954 | no | not covered |

## What's new compared with batch 02
- Evidence that the "buy on good dev history" leg is unsupported (Marino, mixed and thin).
- Real free-tool traces: swap dead end, bridge/system false merge, hop chains, and a published service-address list.
- Funding timing before informed-looking entries, at wallet level, with a false-attribution lesson.
- Execution microstructure: TWAP vs hidden splits, racing vs herding, fills vs orders.
- An on-venue BTC/ETH branch, now judged context-only with documented data problems.
- Organized pump groups as an avoid rule.

## Offline research that could run next (no money, prereg first)
1. **Exchange-flow vintages:** start storing daily Coin Metrics pulls (needs a scheduled job, not created) and test on Coinbase/Kraken prices with costs (file 5). This is the only Binance.US-relevant test.
2. **Hop-chain veto feature:** about 2,000 creators drawn from all pump.fun creates, with RPC retries, frozen launch-time definition, rug labels, placebo and false-veto rate (file 2).
3. **Pump avoid flag** on Coinbase/Kraken minute bars, X/Y/Z tuned on 70% only, with "no catalyst" (file 6).
4. **Creator-history test** with rug/collapse outcomes (file 1).
5. **Fresh-wallet false-alarm log**, forward-logged, wallet level (file 3).
Never: joining pump groups, following suspected insiders, copying the mikoggez desk, TWAP-follow.

## Number disputes with Overseers (detail in files and <workspace>/backup-whale-deep/PROGRESS.md)
- Trace 3: Overseer 2 says the log shows 7 traced / 5 errors. The log and JSON both show 6 traced / 6 errors / 3 skipped (6 `KeyError` lines). Overseers 1 and 3 are right.
- ETH daily sanity check: my prereg run reproduces Overseer 1 exactly. Overseer 3's "same day" is the next-day return under Coin Metrics' close-of-day convention (checked against Coinbase candles).
- Supply-consistency levels: mine differ from Overseer 3's (e.g. ETH Oct–Dec 2026 supply change +155,842 vs +95,424), likely from the endpoint convention. Same conclusion.
- 0x574baf: Overseer 1 describes "2,000 outgoing" in the first 2,000 entries. My re-pull shows 2,000 spot transfers, 1,698 outgoing and 302 incoming.
- 0xb317 fills: Overseer 3 says my saved fills cannot be re-pulled. My saved fills files were empty from the start, so the fills were never obtained; they are claimed only.

## Sources I couldn't reach, and how I tried
- RohOnChain post 2125983264603320331: X API "Could not find post" (2026-12-03).
- Arbitrum Blockscout API: HTTP 403; used Arbitrum public RPC.
- Hyperliquid fills for 0xb317 (Oct 2025): 0 then and 0 on re-pull (retention).
- pump.fun frontend API: HTTP 404; used DexScreener profiles (biased).
- Solana public RPC: 429s on 6 of 15 sample tokens (not retried).
- Hoang & Baur full text: abstract read; the data window is from the thesis via Overseer 2.
- Coin Metrics hourly flows: not free.

## Caveats for overseers
- Single-author 2026 preprints (Bai; Gafarov) are not replications.
- Person-level attribution: none. Wallet-level only; legal review not done.
- Trace heuristics are simple; relayers and hop services fool them.

## Amendment 2026-12-03 22:20 MST (backup)
Person-level names (a wallet-to-case match and two analyst-named individuals; identifiers withheld) were removed or marked UNVERIFIED; the non-existent full LIBRA address was removed; Marino is now "not supported / mixed", not "contradicted".

- 2026-12-03 22:51 MST (Overseer 2 re-review): stale "fixes pending" line removed. Trace 3 "3 of 6" is DESCRIPTIVE ONLY, because the hop-chain definition was written after seeing those traces. Still unknown: the Chi et al. flow provider and out-of-sample table, and an official label for 0x574baf.
- 2026-12-03 22:52 MST (re-review leftovers): removed the two personal identifiers from the 22:20 amendment; Trace 3 "3 of 6" marked DESCRIPTIVE ONLY in the table; service list = never a pass gate; 0x574baf has no official label (1,698 out / 302 in); Chi et al. OOS table and flow provider still not located; netflow cost floor now ≥0.70% CEX round trip (2x hurdle 1.40%); ethflow amendment 1 was written after Part A/B ran; fresh-wallet Case B neutralized. Earlier index hashes: bf437ba525ccfc43abe11ecfa8875a2bb38de98c06abc74a7bc9a97df7a82db7 (22:45 MST), b85bb18fb4634387b38e0eceace68642e23bd4b0eb77d643e9c09559883272d1 (after your 22:51 MST edit); current hash in <workspace>/backup-whale-deep/PROGRESS.md.
