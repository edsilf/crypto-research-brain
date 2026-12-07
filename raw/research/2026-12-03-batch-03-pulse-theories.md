---
date: 2026-12-03
topic: Batch 03 — order-flow "pulse" theories (inter-trade gaps, Hawkes intensity, unique-wallet counts, reference demo 8no0x8)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
status: revised-after-overseer-review
tools: Firecrawl (paper search/read, web search), WebSearch, x namespace (post, note_tweet, article, thread via conversation_id), arXiv API for abstracts, direct arXiv/Overseer-3 PDFs for body fills, local video frames. No trades, transfers or posts were made. Tests were not run.
---

# Index

| # | Idea | One-line takeaway | Evidence strength | File |
|---|---|---|---|---|
| 1 | Gaps between buys: ragged = human, clockwork = wash/bot, lengthening = fading | Wash trading is real and large, but validated detectors use trade size, netting and account structure. Clockwork gaps may be a skip-only flag (never a pass). Ragged gaps do not mean safe. "Lengthening = fading" is untested and rejected as a rule until the locked test in the specs file is run and passes. | **weak** (timing-specific); wash-trading prevalence itself is strong | `2026-12-03-pulse-inter-trade-gaps.md` |
| 2 | Trade-arrival intensity / Hawkes processes | Self-excitation in trade arrivals is well documented (mostly equities/FX/futures, some BTC). Branching-ratio estimates are fragile and **contested** (Filimonov & Sornette dispute Hardiman & Bouchaud n≈1). Allowed only as a research diagnostic / burst skip-flag, not as entry, exit or sizing. The only crypto profit claim found is a backtest on a Bitfinex USDT-USD book. | **moderate** as description / **weak** as predictive alpha | `2026-12-03-pulse-hawkes-intensity.md` |
| 3 | Unique-wallet / unique-buyer counts on new tokens | Counts are cheap to inflate and often coordinated (MELT: 36.5% of supply in coordinated accounts on average). Best controlled study (Gafarov, one 88.3-hour window; 154,045 of 200,443 launches have a complete creation record) found early-signal followers lost money in all 32 configurations. Never a buy signal. Cluster-adjusted concentration may be a skip filter; that flag is **moderate and unvalidated**. | **weak** as a bullish signal / **strong** that counts are cheap to fake / skip-flag **moderate, unvalidated** (Overseer 3) | `2026-12-03-pulse-unique-wallets.md` |
| 4 | Reference demo: 8no0x8 "Pulse Desk" (+$82,738 → +$161,798 in four hours) | Screen-recording profits, no code/hashes/wallets, dashboard dated NOV 30 vs a Dec 3 post claiming "today's run"; headline compares mid-day P/L to the day total (184 trades already on tape by ~19:10; 218 at 23:00). VELVET ($14.6M, 6 wallets) is visible in the video. WIF position ~$92K. Sizing prompt keyed to a 500 (wallet-count) threshold. Contradicts author's own Oct 14 guide. Unverified. All three overseers: REJECT. | **hype** | `2026-12-03-pulse-8no0x8-demo-review.md` |

Pre-registered Backtester specs (not run): `2026-12-03-pulse-backtest-specs.md`.

## Overseer verdicts (all three)

Overall: Overseer 1 **SHRINK (veto-only)**; Overseer 2 **SHRINK** (research and manipulation-screen use only; no pulse theory advances toward trading); Overseer 3 **SHRINK**. Consensus: 1a clockwork, 2 Hawkes and 3 unique wallets are flags/filters only; 1b ragged=safe, 1c fading and 4 the demo are REJECT.

Numbering: this table uses Overseer 3's split (1a clockwork, 1b ragged, 1c fading). Overseer 1 used coarser rows (O1-1a = the combined "ragged = human, clockwork = wash" claim; O1-1b = fading). Overseer 2 used 1a = ragged-as-buy, 1b = clockwork, 1c = fading, and split Hawkes and wallets further.

| Claim | Overseer 1 | Overseer 2 | Overseer 3 |
|---|---|---|---|
| 0. Wash trading is real and large (background) | (not a separate row; prevalence treated as strong / measured in 1a) | **ACCEPT** (background fact) | (not a separate row; same background) |
| 1a. Clockwork gaps = wash/bot | **SHRINK**, veto-only (O1-1a: clockwork/identical-size may keep skipping a token; no automated CV threshold) | **SHRINK** (O2-1b: red-flag feature only; never a pass; absence of clockwork cannot clear a token) | **SHRINK** (advisory skip flag only; never a buy trigger) |
| 1b. Ragged gaps = human = safe / buy | **REJECT** of the "safe/buy" reading (stated inside O1-1a: ragged/"human" gaps give **no** positive credit and never offset another red flag) | **REJECT** (O2-1a, as buy signal) | **REJECT** |
| 1c. Lengthening gaps = fading → skip/exit | **REJECT** (O1-1b) | **REJECT** (untested; pre-registered test specified) | **REJECT** |
| 2. Hawkes intensity / branching ratio | **REJECT** for any entry, exit, sizing or regime use; offline descriptive work on majors may continue as research, not a paper-stage candidate | **ACCEPT** description as background (2a); **REJECT** n as a predictor (2b); **SHRINK** burst-regime flag, research-only (2c) | **SHRINK** (research diagnostic and burst-regime skip flag only) |
| 3. Unique-wallet / unique-buyer counts | **REJECT** growth as a buy signal (3a); **SHRINK** concentration / count-without-volume as veto-only flag (3b) | **REJECT** rising wallets as buy (3a); **SHRINK** cluster screen as negative filter only (3b); **SHRINK** Solidus 98.6% as context only (3c) | **SHRINK** (never a buy signal; allowed as a cluster-adjusted manipulation-risk screen; flag moderate and unvalidated) |
| 4. 8no0x8 "Pulse Desk" demo | **REJECT** | **REJECT** as evidence (4a, 4b); **ACCEPT** spec-replication as a research task only (4c) | **REJECT** |

Sources: `raw/reviews/overseer-1/2026-12-03-batch-03-pulse-theories-verdict.md`, `raw/reviews/overseer-2/2026-12-03-batch-03-pulse-theories-review.md`, `raw/reviews/overseer-3/2026-12-03-batch-03-pulse-theories-review.md`.

## Key sources (dates)
- Cong et al., Crypto Wash Trading — arXiv 2021-08-24; Management Science 69(11):6427–6454, Nov 2023 — sample: TokenInsight, 00:00:00 July 9, 2019–23:59:59 Nov 3, 2019, 29 exchanges, four majors, 448,475,535 txs — https://arxiv.org/abs/2108.10984
- Aloosh & Li, Direct Evidence of Bitcoin Wash Trading — SSRN 2022-12-18 version; Management Science 70(12):8875–8921, Dec 2024 — ground truth: leaked Mt. Gox internal records, June 2011–May 2013 (Overseer 3, DCU PDF; Overseer 2: 2011–2013) — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3362153
- Victor & Weintraud, DEX wash trading — arXiv 2021-02-13; accepted WWW ’21 — https://arxiv.org/abs/2102.07001
- Meme Coin Factories (pump.fun) — arXiv 2026-09-09 — https://arxiv.org/abs/2609.10246
- Gafarov (two papers in this batch, not three): Early-Buyer Groups / Fast-Wallet Teams — arXiv 2026-10-29 (single 88.3-hour window, 2026-09-26T19:00:23–2026-09-30T11:16:00 UTC; 200,443 launches, 154,045 with a complete creation record) — https://arxiv.org/abs/2610.39458 ; Serial Rug-Pull-Like Exits — arXiv 2026-10-30 — https://arxiv.org/abs/2610.41597
- Quarter-Hour Effect — arXiv 2026-07-10 — https://arxiv.org/abs/2607.09426
- Filimonov & Sornette, Hawkes calibration issues — arXiv 2013-08-30 (v3 2014-07-03) — disputes Hardiman & Bouchaud n≈1 — https://arxiv.org/abs/1308.6756
- Fabre & Muni Toke, Markov-modulated Hawkes manipulation detection — arXiv 2025-02-06 — body: **Coinbase SEI-USD**, Dec 1, 2023–Mar 31, 2024 (OOS Dec 8, 2023–Mar 31, 2024, 5:00–12:00 UTC) — https://arxiv.org/abs/2502.04027
- Cestari et al., Hawkes crypto forecasting — arXiv 2023-12-21 — body: **Bitfinex** USDT-USD LOB via CryptoTick, Apr 13–May 7, 2019, 25 days, 1,615,982 LOB records; “50 scenarios” = 50 samples of 2 minutes — https://arxiv.org/abs/2312.16190
- Reference post — 2026-12-03 19:30 UTC (12:30 PM MST) — https://x.com/8no0x8/status/2128572480688160982

## Peer-review status (checked 2026-12-03)

Statuses below are from the paper itself, a journal citation, or the arXiv `journal_ref` / comments field as checked in this batch. "No journal_ref on the arXiv record checked" means we did not verify a published version; it is not a claim that the paper was rejected.

**Peer-reviewed or accepted (as recorded):**
- Cong et al. — Management Science 69(11):6427–6454, Nov 2023, DOI 10.1287/mnsc.2021.02709
- Aloosh & Li — Management Science 70(12):8875–8921, Dec 2024
- Victor & Weintraud — accepted The Web Conference 2021, doi 10.1145/3442381.3449824
- Inter-transaction time statistics — Chaos 32, 083142 (2022)
- La Morgia et al., "The Doge of Wall Street" — ACM TOIT 23(1) Article 11, Feb 2023
- Memecoin Phenomenon (Mancino et al.) — ISCC 2025
- Complexity-measure / Bitget study — Entropy 2026, 28(7), 804
- Neural Hawkes — Quantitative Finance 25(5), 2025
- Decomposing cryptocurrency high-frequency price dynamics — Chaos 33, 083146 (2023)
- Hardiman & Bouchaud — Phys. Rev. E 90, 062807 (2014)
- Intensity-burst detection (Rambaldi et al.) — Phys. Rev. E 97, 032318 (2018)
- Role of volume in order book dynamics (arXiv 1602.07663) — arXiv record lists Quantitative Finance DOI 10.1080/14697688.2016.1260759
- Meme Coin Factories (arXiv 2609.10246) — arXiv comment lists CCS ’26 (acceptance claimed on the arXiv record; not independently checked against the conference program)
- Demystifying Solana Bots (arXiv 2607.28424) — accepted ASE 2026, per arXiv comment
- Ethereum actor classification (arXiv 2607.27350) — accepted for presentation at the 23rd MDAI, per arXiv comment

**No journal_ref / acceptance note on the arXiv record checked (treat as preprint unless a journal is found later):**
Falk 2311.18717; Ng 2411.08720; Gafarov 2610.39458 and 2610.41597; Kamat 2607.02795 (numerical results withdrawn) and 2607.02823; MELT 2602.13480; Solana rug pulls 2603.24625; Catching the Rug 2608.20271 / Early Rug Pull 2611.13342; Quarter-Hour Effect 2607.09426; Fabre & Muni Toke 2502.04027; Cestari et al. 2312.16190; Mongardini & Mei 2507.01963; Filimonov & Sornette 1308.6756; Lallouache & Challet 1406.3967; Bacry, Mastromatteo, Muzy 1502.04592; Flash Boys 2.0 1904.05234; sandwich remeasurement 2405.17944; airdrop papers 2312.02752 and 2209.04603; compound marked Hawkes LOB 2611.20839.

Solidus Labs "Rug Pull Report" (May 2025) is a vendor report, not a peer-reviewed paper.

## Soonest tests (all read-only, no trading; **not run in this revision**)

Locked pre-registered specs are in `2026-12-03-pulse-backtest-specs.md`, in this order:
1. Spec **(2)** — BTC/ETH public-trade baseline for clockwork share and Hawkes branching ratio n, with a clock-aware baseline.
2. Spec **(3)** — labelled fresh-token test: AUC of gap features vs netting/size features; token-clustered, day-blocked splits; minimum trade count; t > 3 and ~2%/side costs (Gafarov 2610.41597, pump.fun only).
3. Spec **(4)** — jittered-bot simulation measuring false flags on simulated human (Poisson / Hawkes) trading.
4. Spec **(5)** — raw vs cluster-adjusted unique buyers against an early-curve baseline.
5. Spec **(7)** — pre-registered "fading" definition (includes Overseer 2's version) is locked in that file **before** any fading test.

Cost rule (Overseer 1): the ~2% per side figure is from Gafarov 2610.41597 on **pump.fun**. It does not transfer to Binance.US, Coinbase or Kraken; those need measured fees and slippage at the order size under test. It may be used as a stress case on pump.fun data only.

Public CEX trade feeds have **no wallet or account ID**; wallet features need on-chain data.

Binance.US listing note (Overseer 1; re-checked `exchangeInfo` 2026-12-03): WIF trades as **WIFUSDT** (TRADING); WIFUSD and PUMPUSD returned `Invalid symbol`. Also TRADING: BONKUSD, BONKUSDT, TRUMPUSD, JUPUSD. Overseer 3 later listed PUMP as TRADING; this revision did not re-check symbols other than PUMPUSD.

## Verification notes / limits
- Papers read as full text or targeted body passages: Cong (arXiv PDF: sample period and transaction count); Cestari (body: Bitfinex USDT-USD, dates, 1,615,982 records, 50×2-min samples); Fabre & Muni Toke (body: Coinbase SEI-USD and windows); Meme Coin Factories; Mongardini & Mei (wash-detection and introduction passages); Gafarov 2610.39458 (abstract plus body table: 200,443 / 154,045 and the 88.3-hour UTC window); leakage-aware Ethereum actor paper (passages); Aloosh sample identity from Overseer 3's DCU PDF / Overseer 2.
- **Still abstract-only / not re-read in full** (numbers unverified beyond the abstract unless noted): Aloosh & Li method claims (except the Mt. Gox June 2011–May 2013 ground truth, filled as above); Falk et al.; "Demystifying Solana Bots" (586 repos, 200 addresses, >44M txs, $250M daily volume claim); also Victor & Weintraud figures, MELT, rug-pull papers, Hawkes finance survey papers, Quarter-Hour Effect (except where an overseer or this file marks a spot-check). "The Doge of Wall Street" (~900 events, 25 seconds, 94.5% F1): body confirmed by Overseer 3.
- Several 2026 papers are single-author or recent arXiv preprints; see the peer-review table. One (Kamat, arXiv 2607.02795) states all numerical results are withdrawn — not used. This batch cites **two** Gafarov papers (2610.39458, 2610.41597), not three.
- Solidus Labs: use **98.6%** (7M+ tokens with ≥5 trades, 97,000 remained above $1,000 liquidity). This measures **liquidity collapse**, not a proven rug or fraud rate. The same vendor page also says "approximately 98.7%" in its introduction (internal inconsistency). Pump.fun disputed the "fraud" framing.
- The Bitget / Entropy 2026 study is **not a gap-regularity test**; it measures autocorrelation and multifractal structure of return, volume and transaction-count series. Ethereum timing-entropy figures are **medians** (3.33 / 3.17 / 3.17); Cliff's δ≈−0.02 is MEV vs Sybil only.
- No measured study was found for: "lengthening gaps = fading momentum", Hawkes branching ratios on Solana memecoins, or unique-buyer growth predicting net returns.
- Every number in the idea files is quoted from a named source or marked "my arithmetic"; otherwise "not measured/not found".
- Working scratch (video frames, abstracts): <workspace>/pulse-research/ (not part of the brain). Overseer 3 working files: <workspace>/overseer3-batch3/.

## Changelog (revised-after-overseer-review, 2026-12-03, America/Denver)

### After Overseers 1 and 2
Applied after reading Overseer 2 (`raw/reviews/overseer-2/2026-12-03-batch-03-pulse-theories-review.md`) and Overseer 1 (`raw/reviews/overseer-1/2026-12-03-batch-03-pulse-theories-verdict.md`).
1. Dropped the unsupported Ng (arXiv 2411.08720) claim that "wash trading intensifies when real volume is low"; it is not in the cited abstract. Kept the abstract-supported contract-objective description.
2. Stated explicitly that this batch cites **two** Gafarov papers (2610.39458, 2610.41597), not three.
3. Added that only **154,045** of the 200,443 launches have a complete creation record (Gafarov body table; verified in retrieved passages).
4. Flagged that Gafarov's dataset is a **single 88.3-hour window** (2026-09-26T19:00:23 to 2026-09-30T11:16:00 UTC).
5. Solidus: standardized on **98.6%**, noted the vendor page also says ~98.7%, and that the figure measures liquidity collapse, not a rug rate.
6. Copied Overseer 2's pre-registered "lengthening gaps = fading" test into the inter-trade-gaps file, credited.
7. Noted that ~2%/side is a pump.fun figure and does not transfer to Binance.US/Coinbase/Kraken (Overseer 1).
8. Noted that public CEX trade feeds have no wallet/account ID, so wallet features need on-chain data (Overseer 1).
9. Binance.US: WIF trades as WIFUSDT; WIFUSD and PUMPUSD returned Invalid symbol (Overseer 1; re-checked 2026-12-03).
10. 8no0x8 review: headline compares mid-day P/L to the day total; 19:06/19:10 frames already show 184 trades (Overseer 1; confirmed on my frames).
11. Listed abstract-only numbers as unverified beyond abstracts (with the Mongardini exception below).
12. Status headers on the research files set to `revised-after-overseer-review`.

### After Overseer 3
Applied after reading Overseer 3 (`raw/reviews/overseer-3/2026-12-03-batch-03-pulse-theories-review.md`). Tests were not run.
13. Recorded all three overseers' per-idea verdicts in this index (table above). Overall remains SHRINK; 1a / 2 / 3 are flags or filters only; 1b, 1c and 4 are REJECT.
14. Demo review, checked against my frames: VELVET ($14.6M, 6 wallets, 4,000 ms, killed in 24 s) is visible at dashboard clock 21:16 — an earlier draft wrongly said this example was not in the video. Killed-machine wallet counts run 4–13. Trade counter is 184 at 19:10/19:11 and 218 at 23:00 (only 34 trades after ~19:10). WIF position log: "sniper in WIF · $92K · 0.3s fill". Sizing prompt at 22:26: "size up anything over 500" (Overseer 3 reads this as a wallet-count rule). "+212% in an hour" was still not found in the frames I viewed.
15. Bitget / Entropy 2026 study is not a gap-regularity test; earlier over-read corrected in the inter-trade-gaps file.
16. Ethereum timing-entropy figures labelled as **medians**; Cliff's δ≈−0.02 is MEV vs Sybil only, not organic vs bots.
17. Hardiman & Bouchaud n≈1 treated as **contested**; Filimonov & Sornette dispute it.
18. Filled previously not-captured fields from body text: Cong sample period (TokenInsight, 00:00:00 July 9, 2019–23:59:59 Nov 3, 2019, 448,475,535 txs); Cestari sample and period (Bitfinex USDT-USD, Apr 13–May 7, 2019, 25 days, 1,615,982 LOB records; 50×2-min samples); Fabre & Muni Toke exchange (Coinbase SEI-USD); Aloosh & Li ground truth (Mt. Gox, June 2011–May 2013). Peer-review status for cited papers is in the table above.
19. Unique-wallet skip-flag wording downgraded to **moderate and unvalidated** (Overseer 3); "counts are cheap to fake" stays strong; never a buy signal.
20. Wrote locked pre-registered Backtester specs in `2026-12-03-pulse-backtest-specs.md` (specs 2, 3, 4, 5, 7, in that order). Did not run them.

## Overseer responses
Agreed with Overseer 2 on points 1–5 and with Overseer 1 on the cost, wallet-ID, WIFUSDT, mid-day P/L, and abstract-only flags, except:

- **Mongardini & Mei:** Overseer 1 listed these figures as unverified beyond abstracts. I did retrieve body passages (Firecrawl) for the wash-detection breakdown (zero-risk / circular-volume / coordinated-network counts) and the introduction text that repeats 707 tokens, 82.8%, and the $3.27M + $6.04M loss split. Those stay marked as body-passage-supported, not abstract-only. I did not re-read the full PDF.
- **Ng intensifies-when-volume-is-low:** agreed; dropped. I do not have a sourced replacement, so I am not re-attributing it to another Mt. Gox paper.
- **"Three Gafarov papers":** the research files already cited two; the "three" wording was in a hand-off, not in the files. Corrected count is now stated in the files. I did not add a third paper.

Agreed with Overseer 3 on the SHRINK/REJECT split, the demo frame facts I could re-check (VELVET, 4–13 wallets, 184/218, ~$92K WIF, sizing prompt), the Bitget over-read, median entropy figures, the Filimonov–Hardiman dispute, the filled sample fields, and the unique-wallet flag downgrade, except:

- **Fabre & Muni Toke exchange:** Overseer 3 described the venue as an unnamed "top centralized exchange." The paper body names **Coinbase, SEI-USD** (dataset Dec 1, 2023–Mar 31, 2024). I filled that from the body rather than leaving it unnamed.
- **"+212% in an hour":** still not found in the frames I viewed (Overseer 3 also did not find it). I am not treating it as confirmed on-screen, only as text in the post.
- **Sizing rule:** I confirmed the 22:26 prompt "size up anything over 500." Overseer 3's reading that this is a wallet-count rule is consistent with the dashboard's wallet metric; the prompt line itself does not say the word "wallets."
- **PUMP on Binance.US:** Overseer 3 listed PUMP as TRADING. I re-checked **PUMPUSD**, which returned Invalid symbol, and did not re-check other PUMP pairs in this revision.

Nothing in this revision is a trading recommendation. Tests stay unread and unrun; the Backtester specs are paper-only.
