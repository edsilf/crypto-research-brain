# Triage — all research notes (Backtester), 2026-12-03

Written 2026-12-03 (box clock America/Denver). The research folder grew during the run; this covers every note present at write time (original batch notes 01-04 + subnotes, timing notes, backup notes). Ranking = how testable NOW with free public historical data under the binding cost rule (`COST-RULE-2026-12-03-2220.md`: CEX = max(fees + measured spread + slippage, 0.70% RT) and 2x; DEX = max(measured all-in, 2%/side) and 2x; DEX net not countable until measured). A copy is saved as `triage.md` in each test folder that references it.

## Testability ranking (1 = most testable now) and data each needs
| rank | idea (note) | status | data needed | available free now? |
|---|---|---|---|---|
| 1 | Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter-trade gaps, Hawkes, backup pulse-deep) | RUN `2026-12-03-pulse-veto-baseline` | Kraken public trades (side flag) | yes (Coinbase BTC too heavy: ~1.7M trades/day) |
| 2 | Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) | RUN `2026-12-03-pulse-lengthening-gaps-fading` (Leg A majors, Leg B + Leg C MELT) | Kraken trades; MELT pre-migration txs | yes |
| 3 | Majors clockwork share + clock-aware Hawkes n (spec 2) | RUN `2026-12-03-pulse-majors-clockwork-hawkes` | Kraken trades | yes |
| 4 | Jittered-bot simulation (spec 4) | RUN `2026-12-03-pulse-jittered-bot-sim` | none (simulation) | yes |
| 5 | Rug-deployer graveyard negative filter (batch-02 graveyard) | RUN `2026-12-03-rug-deployer-graveyard` | MELT label.csv + pre-migration txs + bundle.zip signer file | yes (one funder hop only) |
| 6 | Launch bundle / insider-cluster screen | RUN `2026-12-03-launch-bundle-screen` | MELT | yes |
| 7 | CLEAN-creator-history test (backup whale bloodline audit) | RUN `2026-12-03-clean-creator-history` | MELT | yes (migrated-only censoring) |
| 8 | Pump-pattern veto on exchange minute data (backup coordinated pump groups) | RUN `2026-12-03-pump-pattern-veto-coinbase` | Coinbase 1-min candles | yes (events scarce on 14 days) |
| 9 | Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) | RUN (bounded sample) `2026-12-03-throwaway-funding-chain-veto` | Solana RPC history per dev wallet | partly: public RPC ~1-2 calls/s; Helius Free key needed for ~2,000 devs |
| 10 | Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) | RUN as MELT substitute `2026-12-03-pulse-fresh-token-auc-unique-buyers`; return legs not measured | fresh pump.fun swap-level cohort incl. non-migrated tokens + post-migration prices; measured DEX costs | detection leg partly; return legs NO |
| 11 | Funding-source tracing (3-hop) as a filter (batch-02 funding-source-tracing, mixer/bridge hops) | NOT RUN beyond hop 1 | Solana RPC/Helius history, CEX labels, bridge/mixer labels | hop 1 only (MELT); hops 2-3 need keys |
| 12 | Backup pulse extras: burst-of-market-buys entry blocker, same-size buy-stream detector, signed-flow imbalance/VPIN, liquidation bursts | NOT RUN (optional) | Kraken/Coinbase trades (+ liquidation feed for D) | trades yes; liquidation feed needs derivative venue public feed |
| 13 | Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes) | NOT RUN here (handled separately by another agent per instruction) | candles, event calendars | mostly yes |
| 14 | Exchange-netflow overlay on BTC/ETH (backup exchange-flow tells) | NOT RUN here (handled elsewhere per instruction) | Coin Metrics community daily flows + closes | yes |
| 15 | Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints | NOT RUN | forward-logged on-chain/venue fills; Hyperliquid fills only recent | no (free history short; needs forward log) |
| 16 | Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison | NOT RUN; smart-money shadow test is paper-only and was optional → skipped; hype and tools notes are not testable claims | labeled wallet feeds (Nansen/Arkham paid), forward shadow log | no |
| 17 | Phi / golden ratio family (Fibonacci retracements, time cycles, Elliott, D. Winter, round numbers, batch-04) | SKIPPED per CFO instruction (batch-04 phi); separate folders by other agents exist | candles | yes, but out of scope for this run |
| 18 | Pulse unique-wallet counts on CEX | NOT TESTABLE on CEX (no wallet IDs in public trade feeds); memecoin version is the spec-5 MELT substitute | wallet-level swaps | no on CEX |
| 19 | 8no0x8 "Pulse Desk" demo / account pattern (claims review) | NOT A TESTABLE RULE (profit claims, no data) | n/a | n/a |

## Per-note one-liners
- batch-03 pulse theories + 4 subnotes: tests 1-4 above; unique wallets → rank 10/18; 8no0x8 → rank 19.
- batch-02 whale lineage + subnotes: graveyard (5), bundle (6), funding-source (11, hop 1 only), mixer/bridge (not testable free), smart-money copy (16), labeled-wallet bait (16, not a rule), tools comparison (not a claim), X hype posts (not a claim).
- backup whale-deep: throwaway chain (9), CLEAN leg (7), pump groups (8), exchange-flow (14, elsewhere), fresh wallet (15), execution (15), traces (9).
- backup pulse-deep: (12) plus data fix applied everywhere (collapse same-timestamp-and-side records before any gap statistic).
- batch-01 timings + 6 timing notes + timing specs: rank 13, other agent.
- batch-04 phi + 6 phi notes + 4 phi-winter backups: rank 17, skipped.

## Top next tests (after this run)
1. Throwaway-chain veto at scale with a Helius Free key (target ~2,000 devs; current sample is bounded by public RPC throughput).
2. Fresh pump.fun cohort with swap-level data incl. non-migrated tokens + measured Jupiter/Raydium costs (priority fees, tips, MEV) to unlock the net/return legs of specs 3, 5, 7 and all DEX filter return impacts.
3. Backup-note pulse veto extras on Kraken (burst-of-market-buys blocker, same-size buy stream) using the already-cached 14-day BTC/ETH flow.
