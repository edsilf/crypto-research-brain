---
date: 2026-12-03
status: revised-after-overseer-review
batch: 05 (X references) — already reviewed in batch 03; summary and link only
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
handle: 8no0x8
rating: REJECT (unchanged from batch 03; unverified screen-recorded P&L; no wallets or hashes)
---

# 8no0x8 — "GROK STOPPED READING CANDLES. IT STARTED LISTENING TO HEARTBEATS" (pulse desk)

Full review (not redone here): `<brain-root>/raw/research/2026-12-03-pulse-8no0x8-demo-review.md` (and the batch summary `2026-12-03-batch-03-pulse-theories.md`).

## Revisions
- **2026-12-03 10:53 PM MST (after Overseer 1, 2 and 3 verdicts SHRINK):** no change to the batch 03 **REJECT**. Overseer 1, later the same evening, read the X API as `verified=true`, `verified_type=blue`, and 2,818 followers; this page had "not verified" and 2,817 from the earlier fetch. Trivial same-day drift; it does not affect the verdict. Clockwork-regular buying and shared-funder clusters may rule a token *out*, never *in*. No wallets or hashes have been shown since the batch 03 review, as far as this file set shows.

## URL and date
https://x.com/8no0x8/status/2128572480688160982, posted **2026-12-03 19:30:01 UTC = 2026-12-03 12:30:01 PM MST** (America/Denver, UTC-7).

## Author
8no0x8 "no0x", id 1501686387774476295, account created 2022-03-09, **2,817 followers** at the first fetch, then recorded by Overseer 1 as **2,818** and blue-verified later the same evening; bio "Content creator / Crypto researcher / AI researchers / Agent builders" (from the batch 03 review, fetched 2026-12-03).

## Summary of the ideas
Treat each buy as a heartbeat: real people buy "messy" (different sizes, wallets, random gaps), wash bots buy "like a clock" (same size, same gap, same 4–6 wallets). A pulse desk sorts coins into ALIVE (chaotic gaps, hundreds of wallets → buy), MACHINE (metronome precision, identical size, tiny wallet cluster → kill) and FLATLINE (gaps stretching → skip/exit), using five agents (SCOUT, ANALYST, SNIPER, RISK, BANKER).

## Evidence (as classified in the review)
- **Screen recording / screenshot:** "+$82,738 → +$161,798 in four hours", 218 trades, 168 green / 50 red (77.1%), biggest red −$412; dashboard end frame +$161,798.07, balance $574,598.07 (+39.20%); sort 2,846 scanned = 231 alive / 47 machine / 2,568 flatline. No exchange statements, wallets or transaction hashes.
- **Claims:** thresholds, definitions of "buy" and "wallet", "47 machines killed" (no ground truth).
- **Measured:** nothing in the post; measured studies (batch 03) do not support "bots can't fake human jitter" (timing entropy barely separates bots from organic wallets; randomization is trivial); wallet-count surges are what manipulators inflate.

## Hype / promo flags (from the review)
Dashboard clock reads "NOV 30" while the post is dated Dec 3 and the run window ends after the post time; contradicts the author's own quoted guide ("cannot sit in the trading path"); "open the first link now" points to an unrelated article; 26 of 55 replies are the author's own, many template-style; skeptic replies unanswered with data; undefined metrics ("jitter", "ALIVE"); tidy P&L (+39% in a day, 77% win rate, one +$24,860 fill).

## Cross-reference to this batch
- The same author (8no0x8) is one of the first repliers on 51bodila's reading-list post ("Absolute gold for AI trading agents. Real quant firepower"), and the author thanks him back.
- Format overlap with other posts in this batch ("paste into Grok Bot", "bookmark this", simulated/screen-recorded dashboards in green-on-black) is noted; the −$412 "biggest red/loss" figure also appears in mikoggez's article ledger (coincidence or template; unverified).

## How it fits our team
Idea only as a **veto feature** (never an entry), already on the Backtester's pre-registered plan: `backtests/2026-12-03-pulse-veto-baseline/test_plan.md` (burst, clockwork-gap, Hawkes intensity and concentration flags on Kraken BTC/ETH trades, 70/30 split by time; 15 bps per side is a **sensitivity row only, not pass/fail** — the binding cost is the higher of measured all-in (taker-taker + full bid-ask + size-aware slippage vs mid) or 0.70% RT CEX, or on a DEX the higher of measured all-in or 2% per side, plus a 2x stress; 1.30% and any bps figures are sensitivity only).

## Testable version (from the review, not new)
1. Spec the pulse features (gap CV, modal-gap share, wallet HHI, funder-cluster share, size dispersion); compute on BONK/WIF/JUP-type tokens and a few thousand fresh pump.fun tokens; check whether a three-state sort gives ~8% "ALIVE" as claimed (231/2,846 = 8.1%).
2. Compare against wash labels and rug labels (AUC vs baselines such as early-curve state and liquidity).
3. Forward paper returns for "ALIVE" vs random and vs baseline, net of about 2% per side, token-clustered and day-blocked splits, plus a "bot with jitter" adversary simulation.
Success criteria as in the review: **no edge claimed unless ALIVE beats the baseline net of costs on a holdout with a placebo p < 0.05**.

## Needs Backup Researcher
- Authoritative copy of the video and any transaction hashes/wallets the author may have posted after the review (none found as of the review). https://x.com/8no0x8/status/2128572480688160982
