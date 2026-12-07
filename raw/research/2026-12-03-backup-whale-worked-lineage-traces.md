---
date: 2026-12-03
topic: Worked wallet-lineage traces with free public data. Hops shown with explorer links. What a 3-hop walk actually hits.
author: Backup Crypto Researcher
status: backup revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: SHRINK. Failure-mode evidence and a candidate veto feature for offline testing only. No gate, no buy trigger. A trace can add a veto flag; it can never remove one. "Unresolved" is never "clean".
binance_us_execution: none. These are Solana, Arbitrum and Hyperliquid traces. Nothing here can be executed on Binance.US; use is research and a DEX veto feature only if the Owner confirms DEX scope.
builds_on: batch 02 funding-source tracing (method, CEX dead-ends, service-address over-merge). This file contains real traces, which batch 02 did not.
evidence_strength: measured (hops pulled by me 2026-12-03 from public RPC/APIs, reproduced by Overseers 1-3); tiny n; attribution claims by third parties stay claims
method: Solana public RPC (api.mainnet-beta.solana.com, getSignaturesForAddress / getTransaction, "first SOL-increasing transaction among the oldest 15" heuristic, sender = largest SOL decrease in that tx); Arbitrum public RPC (arb1.arbitrum.io, USDC Transfer logs); Hyperliquid public info API (userNonFundingLedgerUpdates, userFillsByTime); Solscan page labels via Firecrawl. Scripts and raw JSON in <workspace>/backup-whale-deep/ (sol_trace.py, arb_logs.py, sample_trace2.py, trace_P5tb4.json, sample_trace.json, sample_trace2.log, hl_*.json, hl_574baf.json, fills_all_*.json).
times: UTC, with Mountain Time (MST) in brackets for key events
---

# Change log (revision 2026-12-03, 22:3x jurisdiction)
- Trace 3 counts corrected to the saved JSON and log: **6 traced, 6 errors, 3 skipped (of 15); 3 of 6** traced creators hit hop chains (was "7 traced, 5 failed, 3 of 7"). Overseers 1 and 3. (Overseer 2 read the log as 7/5; the log has 6 `KeyError('result')` lines and 6 traced records, so I keep 6/6/3.)
- Errors: the script logged only `KeyError('result')` (the RPC returned an error body, not a result). Overseer 3's rerun identified these as HTTP 429 rate limits from the Solana public RPC. Errors were dropped, not retried; that is now a stated limit and a fix in the test design.
- Sample-bias note expanded: DexScreener paid/filed profiles, about a 2-hour window, plus rate-limit survivorship (the traced 6 lean to low-activity mints).
- "Exactly 5 or 15 signatures" now applies to hops 2-3 only; creators had 21, 929 and 152. Signature counts are run-time counts (they grow after launch; Overseer 3 saw 95 vs 16 on 93tu's creator).
- "Throwaway chain" now has a frozen launch-time definition (timestamps only, no run-time signature counts), and the result under it is reported (3 of 6 hop chains; 2 of 6 also funded within 60 min before create).
- Published the service/bridge/system address list. The script itself used no list, only a ≥5,000-signature stop; that is now stated.
- "Automated hop service" is labelled inference; added the observed fan-out (each upstream hop sent identical amounts to 4 wallets in one tx) as its basis. Added fee-payer/relayer risk for the creator definition.
- Trace 2: the false merge is at **hop 3 (0x574baf…)**, the address shared by both short wallets; 0xb317 is the BTC-short wallet, not the merge point. Fixed the summary, which said "hop 4". Its identity as a UBTC distribution/system address remains my inference (no official label found by me or the Overseers). Counts re-pulled 2026-12-03 22:30 MST: 2,000 entries, all spot transfers, 1,698 outgoing and 302 incoming.
- 0xb317 fills: 0 in my saved files and 0 on a live re-pull (2026-12-03 22:30 MST). Its fills are **claimed (third-party), not reproduced**.
- LIBRA full creator address removed (done 22:20 MST, kept). No person-level names.
- 2026-12-03 23:30 MST (cross-check raw/research/2026-12-04-crosscheck-backup-deep-dives.md, W4.1): added the Hyperliquid `last_time + 1 ms` paging caveat to Data limits; fill counts unchanged.

# Worked traces

## Plain-English summary
I ran three traces with free tools.
- **Trace 1:** a vendor-flagged sniper wallet's backward trail ended after one hop at a no-KYC swap service (FixedFloat). The vendor's published link (a claim) came from following where the profits went, not where the funding came from.
- **Trace 2:** the Hyperliquid tariff shorts traced back cleanly for three hops. Hop 3 (0x574baf…) looked like one owner behind both short wallets. The data are consistent with it being a UBTC bridge/distribution system address that has sent to many accounts (my inference). That is the false merge batch 02 warned about, now seen in real data.
- **Trace 3:** a small, biased live sample of 15 tokens created on Dec 3–4, 2026 (jurisdiction evening). 6 creators could be traced. Of those 6, 3 were funded through chains of short-lived wallets funded 1–3 seconds apart, so a 3-hop walk never reached an origin. 2 hit high-activity wallets. Tracing "3 hops back to the family", as in the mikoggez post, mostly fails on these launches.

## Trace 1: MELANIA sniper P5tb4 (Solana), backward walk
Context (claim, vendor): Bubblemaps says sniper P5tb4 "made over $2.4M in profit" on the $MELANIA launch (launched Jan 19, 2025) and "sent all of its profits to 0xcEA" via Circle CCTP, and that 0xcEA later funded the $LIBRA creator wallet (Bubblemaps blog post dated 2026-11-20; URL withheld pending legal review because its slug asserts a team link; original Feb 2025 thread https://threadreaderapp.com/thread/1891289507338580028.html). Vendor claim; not re-traced; no team or person identity is asserted here.

| Hop | Address | What I measured | Link |
|---|---|---|---|
| 0 | P5tb4T6SBVQaM3BAoGfpVudLtTdecqjsh4KV9ESAhKg | 3,793 signatures total (full history read). First funding: 24.040819 SOL at 2025-01-16 15:43:31 UTC [08:43 MST], 3 days before the MELANIA launch | https://solscan.io/tx/62UJzSGfxBqnPzuTStvk7f3kXdxrHV6uVkiWwLATxpguTbvmghFf6EKzsRTUqGBTSNcrzgQYrQ3wo5o6hQAer9xQ |
| 1 | 5ndLnEYqSFiA5yUFHo6LVZ1eWc6Rhh11K5CfJNkoHEPs | Solscan labels it "FixedFloat Exchange" (page title, read 2026-12-03). 1,000 signatures in about 11 h, balance 6,849.35 SOL at my read (Overseer 1 saw 6,846.40 later; live drift). **Stop: service address.** | https://solscan.io/account/5ndLnEYqSFiA5yUFHo6LVZ1eWc6Rhh11K5CfJNkoHEPs |

Lessons:
- The backward walk dead-ends at a swap service in one hop. Bubblemaps' "Route 2" also passes through FixedFloat.
- The link investigators used came from the forward side (profit outflows through CCTP). A graveyard design could store outflow destinations of rug and sniper profits, not just funders (research design only; it raises attribution risk, so keep it wallet-level).
- The LIBRA creator address is not used here (the full form I had does not exist on-chain; removed).

## Trace 2: Hyperliquid BTC/ETH shorts before the Oct 10, 2025 tariff post (Arbitrum and Hyperliquid)
| Hop | Address | What I measured | Link |
|---|---|---|---|
| 0a | 0xb317d2bc2d3d2df5fa441b5bae0ab9d8b07283ae (BTC-short wallet; not the merge point) | Only one Hyperliquid ledger entry before 2025-10-10 00:00 UTC: deposit 80,000,000 USDC at 2025-10-09 16:39:54 UTC [10:39 MST]. Arbitrum deposit tx sends USDC to the Hyperliquid bridge 0x2df1c51e09aecf9cacb7bc98cb1742757f163df7. **Fills: claimed, not reproduced** (0 returned in my pull and on a live re-pull 2026-12-03 22:30 MST) | https://arbiscan.io/tx/0x78694e6e248c92c445f4a2320806e6c24319cb1281acf8bfd1c85ad3dc2fda93 |
| 0b | 0x2ea18c23f72a4b6172c55b411823cdc5335923f4 (ETH-short wallet) | 86 ledger entries before Oct 10 (first 2025-08-20), so **not fresh**. Deposit 30,000,000 USDC at 2025-10-10 03:18:59 UTC | https://arbiscan.io/tx/0x656dc99e82f10399edf95b1cd6a925ae956370e49893785bf40b1ba83fc3986b |
| 1 | 0x4f9a37bc2a4a2861682c0e9be1f9417df03cc27c | Sent 80,000,000 USDC to 0xb317 (block 387769482, 2025-10-09 16:34:32 UTC) and 30,000,000 USDC to 0x2ea18c (block 387921700, 2025-10-10 03:08:18 UTC) | https://arbiscan.io/tx/0x23beb48a21951f637be8310340363d3c58fc01088f3bb648188c1b192fd6a807 · https://arbiscan.io/tx/0x59e7108b7b26df592d81a8f922b059985e136bf438d9a24bd18f6b2ff22d65fc |
| 2 | 0x757f88e931ef4d57c23b306c5a6792fc0d16edb2 | Funded 0x4f9a37 with a **100 USDC test transfer** (2025-10-08 02:27:23 UTC), then 153,688,704 USDC (02:29:57 UTC) and 210,183,741.76 USDC (05:58:10 UTC). The two big transfers total 363,872,445.76 USDC, matching Specter's "$363.8M". Its Arbitrum USDC came from the Hyperliquid bridge in 9,999,999 USDC withdrawals from 2025-10-08. On Hyperliquid it received 2,999.999981137 UBTC at 2025-10-07 17:06:31 UTC, after a 0.0019766142 UBTC test transfer at 16:39:58 UTC | https://arbiscan.io/tx/0xca4882ad72968f9a9f6ba6a04b032c09cff509470dc225a5426a83691c413d64 · https://arbiscan.io/tx/0x2fa1de676c564d145d1bf62dee9cbd6387871d1a565e99ac44c633d4703d8ad7 · https://app.hyperliquid.xyz/explorer/address/0x757f88e931ef4d57c23b306c5a6792fc0d16edb2 |
| **3 (false merge)** | 0x574bafce69d9411f662a433896e74e4f153096fa | Sent the UBTC to 0x757f88 **and** sent 19.9999804265 UBTC to the ETH-short wallet 0x2ea18c on 2025-08-20, so it looks like a common parent of both shorts. **But** its first ledger entries are 6,500 USDC and "21000000.0" UBTC in from 0xf036a5261406a394bd63eb4df49c464634a66155 (2025-02-01). The free API returns its first 2,000 entries: all spot transfers, 1,698 outgoing, 302 incoming (re-pulled 2026-12-03 22:30 MST, saved hl_574baf.json). **Inference (mine, not labelled by Hyperliquid):** a UBTC bridge/distribution system address that credits anyone who deposits BTC. **Stop: service address. Not a common owner.** | https://app.hyperliquid.xyz/explorer/address/0x574bafce69d9411f662a433896e74e4f153096fa |

Fill behaviour of the ETH short (see the execution file): 10,694 opening fills from 51 orders, 03:49:47–20:01:26 UTC on 2025-10-10 [21:49 MST Oct 9 to 14:01 MST Oct 10]. Reproduced by Overseers 1 and 3.

Lessons:
- **Fresh wallet plus a test transfer plus a same-day large deposit** is visible within minutes on public data (after the fact).
- **Hop 3 is the trap.** A naive common-funder rule would merge both shorts, and every other UBTC user, into one "family". The service list below must include bridge and system addresses, not just CEXs.
- Specter's further link to an older BTC wallet was made "by timing analysis" across this bridge (claim; https://threadreaderapp.com/thread/1977012871386325172, 2025-10-11). ZachXBT called person-level links "unconfirmed theories". No person-level link is kept here.

## Trace 3: small live sample (Solana, DexScreener "latest token profiles", pulled 2026-12-04 04:56 UTC [Dec 3, 21:56 MST])
**Sample and its biases**
- The first 15 Solana tokens on https://api.dexscreener.com/token-profiles/latest/v1. All were pump.fun mints (pump.fun's own API returned 404). These tokens bought or filed a DexScreener profile, so they are a selected, likely promoted group, not all launches. Creation window about 2 h (02:13–04:23 UTC Dec 4 [19:13–21:23 MST Dec 3]).
- **Coverage (matches sample_trace.json and sample_trace2.log): 6 traced, 6 errors, 3 skipped.** Errors: `KeyError('result')`, meaning the RPC returned an error body; Overseer 3's rerun identified them as HTTP 429 rate limits. They were dropped, not retried. Skips: mint history >40,000 signatures, so the create tx was not reached.
- Survivorship: busy mints need many pages and fall out through skips and 429s, so the traced 6 lean to low-activity mints (Overseer 3's inference, which I accept). No outcome labels (rug, graduation, survival).
- n = 6 supports a description, not a prevalence estimate.

**Method limits**
- Creator = first account key (fee payer) of the mint's oldest transaction. **Relayer risk:** if a relayer pays the create fee, the "creator" is the relayer. In every traced funding transaction the fee payer equalled the sender, but that does not test the create tx.
- Funding = first SOL-increasing transaction among each wallet's oldest 15 signatures; sender = largest SOL decrease. Token-only or relayer-paid funding fools this.
- Stop rule: ≥5,000 signatures (run-time count). Signature counts grow after launch, so they describe the run date (2026-12-03/04), not launch time.

| Token (mint) | Created (UTC) | Creator funded | Walk result |
|---|---|---|---|
| DYkxVvuPadcxeWBsyZBYYzNZSV5H9KuGGiqKtHN9pump | 2026-12-04 03:44:25 | 26 min before create | Creator H21QeMhyf8q7mtoNTpmpDBqiPLnXKTawbPB619RfF2KT (21 sigs) ← Hgh9SeVMAiwF9jEvQB6JPp8svVZsxBFG6TkdSNoxjiUP (5 sigs) ← ZRx6pNUAueirYd9THqfydh35KCVw1n5LeCLZu1hTCgi (5 sigs) ← EcMbGjiYKpmtJ7Q7VAaaQMLBjbnCGrxtoYzaYxJHeErX (not walked; 3-hop limit). First-funds landed 03:18:23 → :25 → :26. Hop chain. |
| PL6Cj8sGLB7TpRvofg4gJi5ZSfL3En4RKxppz4kpump | 2026-12-04 04:21:00 | about 9 h 14 m before | Creator EK1cX3cPExvYTNkUommoZyZLaJ4zFJ7HiQJpkH2YrN4e (929 sigs) ← DeRgebXrjGD23QWXZcnWigSamFFAuyCPnkevjtLmYSYM (15 sigs) ← E6C3wEffG6ZgP75mMcVn31jzt1JqqUhKp88mbnaW8ict (15 sigs) ← EvZt8no526vyEryLPJjwUNE5PR5hJeo4k8v7ZXZke9Cs (not walked). Funded 3 s apart. Hop chain. |
| 3t34C9mgw7gyQQ92J2YJzzvQZpYNb7eDGrXSqAvQpump | 2026-12-04 02:13:37 | 12 min before | Creator GtV7PWxMzCw5xdQGh8SJCeufT9HPoeTDaV5wEQQ4TTGf (152 sigs) ← CTxX3YAi2yB4rNwyoSeYv3ykJeCRjN7jWCHaY2vtyQpb (5 sigs) ← 4vZAviGUrxQ81fWbNdQKxb2FmcV4aTx3v4jTPjQkDz4x (5 sigs) ← 5bb2EfQ3QXy4kYACfvLXipfMzss3Hgthgi2z2QThNe3n (not walked). Funded 1 s apart. Hop chain. |
| 93tuDyJDQEtd8Hxr7BkxeHHA8JBoht7M6mgGVj5dpump | 2026-12-04 03:11:53 | about 4 min before (58.7097 SOL) | Creator A1wpUnCQuBb5R5gZnJncNYL7Av1xKMzmSA8GxXBKhUPA (16 sigs at my run; 95 at Overseer 3's rerun) ← 2bF3WioLkVZVzwDiEF8sTp83uW17F736hyRmaBARu2kx (91 sigs, 55.0574 SOL on 12-03) ← 7j4hNEN7n5DrY8tfr4AKTE4VGjW36vpNNNtTMnFPTxuf (123 sigs, 38.8817 SOL on 11-29). Moderate-activity chain over days. The only one a graveyard could plausibly match. |
| 9rCwx3igkmPk1WaZenitthbKKy6YisvUeYsFktxBpump | 2026-12-04 04:23:35 | 35 s before (4.9875 SOL) | Creator 2dZJw9BBy9icLQ1A94SEMB6UgBHzRgB7fTQUHGiXpRhb (14 sigs) ← 2UPzAimP45QrxJbp5GvxtGYSgdQ1yxYemL6oZrTgMt4s (≥5,000 sigs; no Solscan label). Stop: high activity. |
| Ab7qr3b7pTrwYGpfYFQTp149Y5wTButKCmJxNxjtpump | 2026-12-04 03:38:47 | n/a | Creator EgJoaEBSZA3wjgpPq8am9YjkxJPLa2LpXwxaQyUzB2XY itself has ≥5,000 sigs (no Solscan label). No hop traced. |
| 6 error mints (3zud…, CC5k…, 4CZu…, EhWZ…, AFiK…, 8Uuf…) and 3 skipped mints (Fa9A…, 43nN…, D1Dr…) | | | Full mint addresses in sample_trace.json. Not traced. |

**Frozen launch-time definition (written 2026-12-03 after seeing these 6; descriptive only, not a test)**
Uses only blockTimes at or before the create tx, so later activity cannot change it.
- **Hop chain:** the creator's funder and that funder's funder (≥2 upstream hops) were each first funded ≤10 s before the next wallet down the chain received its first funding.
- **Pre-launch hop chain:** a hop chain where the creator's first funding is also ≤60 min before the create tx.
- Result on the 6 traced (DESCRIPTIVE ONLY: the definition was written after seeing these traces, so it is not a test): hop chain 3 of 6 (DYkx, PL6C, 3t34). Pre-launch hop chain 2 of 6 (DYkx, 3t34); PL6C's chain ran about 9 h 14 m before create.
- Basis for calling it a hop service (**inference**): in each of the 3 chains, every upstream hop's funding tx sent identical amounts to 4 wallets at once (for example ZRx6… received 69,545,926 lamports in a tx that sent that amount to 4 destinations). That is a fan-out disperser pattern. It does not identify an operator, and a hop service may serve many unrelated users.

Hop-level links: https://solscan.io/account/<address> for any address above. First-funding tx signatures are in <workspace>/backup-whale-deep/sample_trace.json.

## Service / bridge / system address list (published per Overseer 3)
The trace scripts used **no address list**. Their only stop was a run-time ≥5,000-signature count. The addresses below were treated as service or stop addresses by hand in this file. Any lineage tool must stop at these and print "unresolved", never "clean".

| Address | Chain | Type | Basis |
|---|---|---|---|
| 5ndLnEYqSFiA5yUFHo6LVZ1eWc6Rhh11K5CfJNkoHEPs | Solana | no-KYC swap (FixedFloat) | Solscan public name, read 2026-12-03 |
| 0x2df1c51e09aecf9cacb7bc98cb1742757f163df7 | Arbitrum | Hyperliquid bridge | Destination of HL deposits in Trace 2; widely documented bridge contract |
| 0x574bafce69d9411f662a433896e74e4f153096fa | HyperCore | UBTC distribution/system (inference) | 21,000,000 UBTC in; 1,698 of first 2,000 entries outgoing; no official label |
| 0xf036a5261406a394bd63eb4df49c464634a66155 | HyperCore | UBTC source/system (inference, unknown role) | Sent 21,000,000 UBTC and 6,500 USDC to 0x574baf on 2025-02-01 |
| 2UPzAimP45QrxJbp5GvxtGYSgdQ1yxYemL6oZrTgMt4s | Solana | high-activity, unlabelled | ≥5,000 sigs at run time |
| EgJoaEBSZA3wjgpPq8am9YjkxJPLa2LpXwxaQyUzB2XY | Solana | high-volume launcher, unlabelled | ≥5,000 sigs at run time |
| EcMbGjiY…, EvZt8no5…, 5bb2EfQ3… (full forms in sample_trace.json) | Solana | suspected hop-service dispersers (inference) | Fan-out funding pattern above; not walked |
| 11111111111111111111111111111111 | Solana | System Program | Program, never an owner |

Missing on purpose: CEX hot-wallet lists (use a maintained public label set and date it). **The list is incomplete and its label accuracy is unknown (0x574baf has no official label; 1,698 out / 302 in of its first 2,000 entries). It can only stop a walk or add a veto flag; it can never be used as a pass gate.**

## Test design (free, offline, no money)
1. Draw ~2,000 creators from all pump.fun creates over a week (not from DexScreener profiles), via Helius Free RPC. **Retry RPC errors with backoff by token, never drop them**, and report final error and skip counts.
2. Apply the frozen launch-time definitions above. Log hop-stop reason: listed service, high-activity, hop chain, or origin reached.
3. Join to outcome labels frozen before the test (24 h survival, graduation, rug/reserve-collapse per batch 02 datasets). Time split (last 30% held out), shuffled-label placebo, and report the **false-veto rate** (hop-chain launches that did not rug). Until then the feature is an observation, not a veto.
4. Forward graveyard (research only): for each rug, record where proceeds went (CCTP, bridge, CEX deposit). Measure how often a later deployer is funded from a stored outflow address. Wallet-level only.
5. Prereg, hash and log before code (team rule).

## Risks
- **False clustering:** Trace 2 hop 3 is a live example. Hop services (Trace 3) may serve many unrelated users, so "same hop service" is not "same owner".
- **Bait wallets:** a deployer can fund from a wallet with no history to pass graveyard checks, or from a known wallet on purpose.
- **Exit liquidity:** launches funded seconds before create are where snipers and insiders are already positioned.
- **Privacy/legal:** wallet-level only. No person-level links. Third-party attributions are quoted as claims.
- **Unknowns (safety inputs):** false-positive rate of a hop-chain veto: unknown. Accuracy of the service list: unknown. Under team rules, unknown on a safety check means it cannot gate anything.
- **Data limits:** Solana public RPC 429s (6 of 15 sample tokens); Hyperliquid's free fills endpoint keeps only recent fills. **Paging caveat (method):** paging Hyperliquid `userFillsByTime` by restarting at `last_time + 1 ms` silently drops fills that share that millisecond. The cross-check got 10,276 vs the true 10,694 Open Short fills (3.9% short). Restart each page at the last fill's own timestamp and dedupe by `tid`. My saved pull (<workspace>/backup-whale-deep/fills_all_0x2ea18c….json) has 18,927 unique tids and 10,694 Open Short fills from 51 oids, matching correct paging. I have no reusable script that pages this endpoint.

- 2026-12-03 22:51 MST: labelled "3 of 6" descriptive only (Overseer 2 re-review). An official label for 0x574baf is still unknown.
- 2026-12-03 22:52 MST: service list marked incomplete, accuracy unknown, never a pass gate; Trace 1 identity wording neutralized and the Bubblemaps slug URL withheld pending legal review. "3 of 6" remains DESCRIPTIVE ONLY (definition written after seeing the traces).
