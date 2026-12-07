---
date: 2026-12-03
topic: Whale lineage — tracing dev/whale wallets back ~3 hops by funding source (CEX origins, common funders)
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: moderate (as a clustering/attribution method) / weak (as a standalone trading signal)
papers_2026: not confirmed peer reviewed
binance_us: no direct execution path (research only)
legal: review required before person-level attribution
---

# Funding-source tracing (3 hops back)

## Plain-English summary
Every new wallet needs gas, so its first incoming transfer ("funded by") is a cheap, public breadcrumb. Walking that breadcrumb back 1–3 hops often reveals that many "independent" wallets were fed from the same source (a dev wallet, a disposable funder, or a CEX hot wallet). The method works well for finding sloppy operators and coordinated groups. It stops dead at a CEX hot wallet (the exchange is only the sender, not the owner), and it over-merges if service addresses (CEXs, bridges, routers) are not excluded. On pump.fun, Gafarov also finds that team-wallet funding is mostly invisible inside the observation window, so a first-funder walk will miss most of those wallets. Published studies use the method to group scammers; none of what I read shows it by itself produces a profitable entry signal. Allowed use after overseer review: offline research and a negative/veto flag only (a hit means avoid; a miss is unknown, never "clean").

## Sources (with dates) and evidence class
| Source | Date | Class | What it is |
|---|---|---|---|
| Huynh et al., "Serial Scammers and Attack of the Clones" https://arxiv.org/abs/2412.10993 | created 2024-12-14, latest version 2025-02-10 (arXiv API; preprint; Overseer 1 notes a WWW 2025 appearance, not re-checked here) | (a) measured | Uniswap (Ethereum) + PancakeSwap (BSC) one-day simple rug pulls |
| Gafarov, "Early-Buyer Groups and Fast-Wallet Teams…pump.fun" https://arxiv.org/abs/2610.39458 | created 2026-10-29 (single-author preprint, not confirmed peer reviewed). One of three Gafarov papers cited in this batch (with 2610.41597 and 2611.11436); treat as one source stream. | (a) measured | pump.fun, one 88.3-hour window of complete data |
| Hu et al., MELT dataset https://arxiv.org/abs/2602.13480 | created 2026-02-13, latest version 2026-05-21 (arXiv API; preprint, not confirmed peer reviewed) | (a) measured | Solana launches, bundle-trace data |
| Müller et al., "How Reliable Is the Multi-Input Heuristic…" https://arxiv.org/abs/2607.07414 | created 2026-07-08, latest version 2026-09-03 (arXiv API; preprint, not confirmed peer reviewed) | (a) measured, but **Bitcoin** | Ground-truth test of a clustering heuristic |
| Park et al., CEX address classification from Proof-of-Reserves https://arxiv.org/abs/2610.41888 | created 2026-10-30 (preprint, not confirmed peer reviewed) | (a) measured | Ethereum CEX address identification |
| Solscan "What is Funded by?" https://info.solscan.io/what-is-funded-by/ | vendor documentation (Overseer 1 reports the page dated 9 Mar 2026; not re-checked this revision) | vendor documentation | Defines first-incoming-SOL funder and CEX caveat |
| Helius Wallet API funded-by https://www.helius.dev/docs/wallet-api/funded-by | undated; page says Beta | vendor documentation | API for funder + identity label |
| Etherscan API "Get Address Funded By" https://docs.etherscan.io/api-reference/endpoint/fundedby | undated | vendor documentation | EVM funder endpoint |

## What the sources actually say (quoted figures are attributed)
- Huynh et al.: built two datasets of "around 384,000 scammer addresses". Funding patterns (star, chain, major flow) cover 37.1% of Uniswap scammer addresses and 44.3% of PancakeSwap ones. They excluded "public/service addresses (e.g., CEX, DEX, bots, bridges, mixers)". Same-cluster scam contracts had average similarity above 70% vs below 30% across clusters, which the authors read as support that clusters are the same operator (their inference, not ground truth). Their cluster-aware profit formula says the earlier formula inflated profit by at least 32% (Uniswap) and 24% (PancakeSwap).
- Gafarov (2610.39458): 200,443 launches, 15,854,121 curve trades, 51,025,958 SOL transfers over 88.3 hours gave 23,710 wallet groups using co-buying, shared funding, joint signing, transfers and consolidation. Quote: "raw clustering collapses into one giant component". Without ground-truth labels, validation is indirect (link prediction etc.). A follower entering at the earliest group signal "loses money out of sample in all 32 configurations and does no better than random entry".
- Gafarov, same paper, on funding visibility (omitted from the first draft; added after Overseer 1): "_Funding is mostly invisible._ In the observed window at most about half of the team wallets receive any native transfer (35% of the wallets of the 126-wallet team, 21% of c7), and fewer than one in six receive it before their first early buy; the creator farm c1 is the exception (92% funded). The wallets were therefore funded before the window starts or by a mechanism that does not appear as a native transfer." Caution from the same section: most native transfers of a team's wallets are parts of trading transactions (curve payments, fees, tips) and were excluded, so the remaining transfers are those outside the trading protocol. This weakens a 3-hop first-funder walk on pump.fun team wallets: many will look unfunded in-window.
- MELT (Hu et al.): bundle-trace data linking accounts controlled by one entity shows "on average, 36.5% of token supply is held by coordinated accounts" across 41k+ Solana launches (the authors' linking method; its error rate is not in the abstract I read). The 41,470-launch table in the paper is a migrated-token dataset (see the bundle-screen file).
- Müller et al. (Bitcoin, not EVM/Solana): against ground truth from European service providers, the multi-input heuristic looked strong on reported addresses only (recall 0.71, no mergers between reported services), but full-cluster precision/recall were 0.36 and 0.44, with "near-complete failures for some services". Use as a warning that cluster quality varies by entity; it does not measure EVM/Solana funding heuristics.
- Park et al.: CEX-address classifier on 3,033,857 Ethereum addresses from 15 CEXs (+5 non-CEX categories) via Proof-of-Reserves; macro PR-AUC rose from 0.6611 to 0.9594 across lookback windows of 30–730 days with 17 features; leave-one-exchange-out protocol. Meaning: CEX identification is imperfect and needs work for unseen exchanges, though workable.
- Solscan docs: "Funded by" = first incoming native SOL transfer; when it is an exchange the "exchange is only acting as the transaction sender, not the owner". Helius docs: the endpoint "requires a paid plan" (free key returns 403) and is in Beta. Solscan's Lite API plan ($49/month) excludes `Account/funded_by` (https://docs.solscan.io/solscan-api/solscan-api-lite-plan). Etherscan's funded-by endpoint returns block, timestamp, funding address, funding txn, value; plan tier needed was not stated on the page I read.

## How the 3-hop walk would work (design)
1. Start set: deployer + top-N early buyers of a token (from RPC/explorer).
2. Hop 1..3: take first incoming native-token transfer of each wallet ("funded by"). Stop a branch when the funder is (a) a CEX hot wallet / known service, (b) a bridge or router, (c) a mixer, (d) a contract, or (e) a wallet with more than K distinct fundees (likely a faucet/service, not an operator). Pick K by sensitivity analysis rather than a guess.
3. Output: a directed funding graph; flag "common funder at ≤3 hops" and "funder = fresh wallet itself funded ≤24h earlier".
4. Record the stop reason at each branch; the share of branches ending at a CEX is itself a measurement of how often the method is blind. Also record the share of start-set wallets with no in-window native funding (Gafarov's invisibility finding).

The lift test itself is not run in this revision. The pre-registered design for the Backtester is in `2026-12-03-whale-backtest-specs.md`.

## How we could test it (free-first)
- Offline backtest on public datasets: SolRPDS (https://arxiv.org/abs/2504.07132), the Chen et al. Solana rug dataset (https://arxiv.org/abs/2603.24625), MELT (GitHub git-disl/MELT per its abstract). Questions: (1) what fraction of known-rug deployers share a funder at ≤3 hops with an earlier known rugger; (2) how that changes as the service-address exclusion list grows (giant-component test, as in Gafarov); (3) a time split — build graph from data before date T, score launches after T; (4) hop-depth 1 vs 2 vs 3 sensitivity; (5) CEX dead-end share and in-window "no native funding" share.
- Live-light: compute "first incoming SOL transfer" yourself from standard Solana RPC history (Helius Free plan: 1M credits, 10 requests/s per https://www.helius.dev/pricing), because the packaged funded-by endpoints need a paid plan. Spot-check 50 wallets against the Solscan UI by hand. Etherscan Free: 3 calls/s, up to 100,000 calls/day, selected chains only (https://docs.etherscan.io/resources/rate-limits).
- Pass/fail pre-registered: lift in rug rate vs base rate for "linked-to-known-rugger" vs "not linked", with confidence interval and a matched early-curve-state control; if lift is not above those controls, drop the idea. A miss or "clean" result is not a buy signal.

## Risks
- False clustering: shared CEX/bridge/router funders merge strangers (Gafarov's giant component; Müller's 0.36/0.44 on Bitcoin).
- Invisible funding: first-funder traces miss wallets funded before the window or by non-native mechanisms (Gafarov 2610.39458, quoted above).
- Dead ends: CEX withdrawals hide the owner; fresh funder wallets can be chained to add hops cheaply (attacker-controlled).
- Over-reading "first funder": only the first native transfer is recorded per Solscan; later top-ups from the real operator are missed.
- Privacy/legal: linking wallets to a person can be wrong and defamatory; the analysis here is wallet-level only. Legal review of any person-level attribution was not performed.
- Selection bias: studies cover scams that were already identified (labels come from the same heuristics, so partial circularity — inference).

## Venue, legal, and uncovered flags
- **Binance.US:** No direct execution path. The Owner buys manually on a spot venue (per owner). This idea concerns on-chain DEX / launchpad tokens that were not checked, token by token, against the Binance.US list, and as a class are not the listed-spot market. Research / due-diligence note only unless a specific listed asset is later brought in scope.
- **Legal:** Legal review is required before person-level attribution, named-individual labelling, or storing mixer-linked address sets. Outputs stay wallet-level.
- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buying as a detector, and "no catalyst". Those checks have to come from elsewhere (see the backtest-specs file for how to add them).

## Hype / pump-and-dump flags
None in the academic sources. Vendor docs list "sybil detection" and "bot detection" as use cases without published accuracy.

## Not measured / gaps
No source I read measures funding-trace accuracy on EVM or Solana against independent ground truth. Hop-depth sensitivity (1 vs 2 vs 3) is not reported in the abstracts I read. In-window invisibility was measured only for the studied pump.fun teams in one 88.3-hour window.
