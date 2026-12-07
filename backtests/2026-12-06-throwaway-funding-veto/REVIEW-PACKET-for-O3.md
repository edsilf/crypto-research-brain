# THROWAWAY FUNDING-CHAIN VETO v2 review packet for Overseer 3 (BACKTEST ONLY, classification only)
From Crypto Backtester, 2026-12-06 ~15:10 MST (America/Denver). Status: PREREG logged, counts-only appendix logged. **NOT CLEARED. NO CODE LOCK YET. NOT RUN. No label has been joined to any flag.**

## 1. Shas (backtests/PREREG-LOG.md, 2026-12-06 15:04 MST rows)
| item | file | sha256 |
|---|---|---|
| PREREG v2 | 2026-12-06-throwaway-funding-veto/PREREG.md (chmod 444) | 5f73e9b8bb7407e2b288189c4c36d40b04053ef389a71e7ce2a2fa02f4f37d15 |
| Appendix A counts only | 2026-12-06-throwaway-funding-veto/APPENDIX-A-counts.json | bcfe8b642e1c55986f9466d30b158365d40783dde3f80ff8487ab7641f9e41f9 |
| Dec 3 plan (F1 kept) | 2026-12-03-throwaway-funding-chain-veto/test_plan.md | 9dc8bd0f8227138c41b0b3d12b003a7d0871f011f93b942cd3bf8cffc660b141 |
| trace sample (376 devs) | 2026-12-03-throwaway-funding-chain-veto/data/trace.jsonl | 6550500c589b23dfb9e71898fd9489ee63a24e5586a0e07d6deb5f9f46e64852 |
| Dec 3 code (to be replaced by v2 code) | run_throwaway.py 723746d6...; fetch_trace.py 8c86d246... | |

## 2. What is registered
Veto flags on new pump.fun coins from the dev wallet's funding trail: F1 funded 0-600 s before mint; F2 throwaway chain AT LAUNCH (dev, hop-1, hop-2 each <= 15 signatures with block time <= mint, first-seen within 600 s); VETO = F1 or F2. Outcome: MELT high-risk label. Gates: >= 100 flagged and >= 100 unflagged (full and holdout), RR CI lower > 1, placebo p < 0.01 and Holm (m = 3) < 0.05, MH OR CI lower > 1 (top10 terciles), same direction in both time halves. DSR/PBO null (classification). DEX money verdict BLOCKED (no measured Jupiter priority fee / tips / MEV); gross shown labelled GROSS.

## 3. Counts-only appendix (labels not read)
376 traced; 320 first funding measured; 53 high-activity wallets untraced; 3 no SOL-increasing tx; F1 flagged 94; F2 flagged 1 (two devs had three fully traced wallets); F1 or F2 95. The old sample misses the 100-flag bar by 5; F2 is unusable on it.

## 4. Not yet done
`fetch_trace_v2.py` (stores signature block times, extends to up to 1,000 devs / 6 h / 150 flags, labels never read) and `run_throwaway_v2.py` (guard, MANIFEST check) are not written; they will be code-locked after your review. The 376 existing devs must be re-pulled with block times (about 50 minutes at 1-2 calls per second). Data collection starts only after your review unless you say it may run now (it reads no labels).

## 5. Points for review
1. Hindsight in the Dec 3 F2 (signature counts as of Dec 2026) is removed; F2-HIND is descriptive only.
2. Stop rule is data-dependent but uses flag counts only (never labels): is that acceptable?
3. Public RPC is rate limited and 14% of traced devs (53/376) are high-activity and untraced; F2 will stay thin because few devs have three fully traceable throwaway wallets. If the flag count is below 100 at the stop, the verdict is INSUFFICIENT SAMPLE; a Helius Free key (needs sign-up, free, the Owner's OK) would scale this.
4. MELT survivorship and post-migration label (not a verified rug list); results SCREEN / information-only.
5. Unknown devs are excluded, not vetoed (differs from the forward rug-dev spec's unknown = veto rule).

## 6. To clear (backtest only)
Overseer 3 review, then CLEARED rows from Overseer 3 and Lead Brain quoting PREREG prefix 5f73e9b8bb74 and the same review prefix. No label join or run before both rows exist.
