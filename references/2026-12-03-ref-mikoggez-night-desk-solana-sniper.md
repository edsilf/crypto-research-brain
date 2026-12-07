---
date: 2026-12-03
status: revised-after-overseer-review
batch: 05 (X references)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
handle: mikoggez
rating: REJECT (results and risk numbers). Offline Guard-12 veto design only; 35% / −15% are void.
---

# mikoggez — "Grok reads bloodlines": the Night Desk Solana sniper (12 rug checks, dev graveyard, market modes)

## Revisions
- **2026-12-03 10:53 PM MST (after Overseer 1, 2 and 3 verdicts SHRINK, plus the Backup Researcher's image and reply recoveries):** (a) **35% of equity per trade, a −15% daily kill, a −5% stop used as the sizing rule, and "CLEAN → buy" are not adopted.** They are far looser than our limits (0.5% risk, 2% daily stop, stop with every buy, 1x exposure). The table below compares them. (b) The only allowed use of this page is **offline Guard-12 / graveyard / "unknown = kill" / modes-only-tighten as a veto**, never as a buy signal, and not as a live or paper entry path. Solana memecoin sniping is not a Binance.US spot path. (c) **Backup Researcher, images and embeds** ([2026-12-03-backup-x-article-images-and-embeds.md](2026-12-03-backup-x-article-images-and-embeds.md)): the $300 → $41,286.40 / 118 fills / 81–37 set was posted **2026-11-25** (embed 2125639428379230476, labelled "illustrative build, numbers are simulated"), three days before the article and four days before the 2026-11-29 post that says $500 → $32,418.70 (also labelled simulated). The article also embeds an immortalhowwl post (2126288856253075521) claiming $100 → $11,205.60 in 20.5 hours on Hyperliquid **with no simulation label**; that claim is unverified (no wallet or hash in the text the Backup Researcher read; the clip's clock jumps across hours inside a ~29 s video). (d) **Backup Researcher, replies** ([2026-12-03-backup-replies-0x_exit-mikoggez-promo-scan.md](2026-12-03-backup-replies-0x_exit-mikoggez-promo-scan.md)): 144 replies read in full. The author did not post a token address or transaction hash and did not answer Roland10kdotcom's request for them. No promo from the author in the replies; repliers posted referral links and token shills.

## URL and date
- https://x.com/mikoggez/status/2127055985369928046, posted **2026-11-29 15:04:00 UTC = 2026-11-29 8:04:00 AM MST** (America/Denver, UTC-7). Full text from `note_tweet.text` (1,945 chars); 20 s video sampled (final-frame dashboard read in full).
- Linked X Article (quoted post 2126679738848592364): "My Grok Bot Locked Me Out of Trading. Then It Made $300 → $41,286 (Full Free Setup)", posted **2026-11-28 14:08:56 UTC = 7:08:56 AM MST**, ~10,300 chars of text plus 20 code blocks, read in full (192,928 impressions, 192 likes, 19 replies, 378 bookmarks).
- Metrics, post at fetch: 186,246 impressions, 1,074 likes, 90 reposts, 127 replies, 2,072 bookmarks, 4 quotes. Newest 25 replies read.

## Author
mikoggez "Mikoz", id 2114030110831468544, **account created 2026-10-24** (about five weeks before the post), **1,052 followers**, 179 posts, blue-verified flag, bio "AI + defi = print".

## Plain-English summary
**Idea (post):** judge a new Solana memecoin by the money behind it. "Every memecoin dev got their SOL from somewhere. That wallet got it from somewhere too. Follow it 3 hops back and you find the family." The desk sorts tokens into CLEAN (funder has a history of tokens that held; buy), UNKNOWN (wait for 3 smart wallets to go in first), ROTTEN (funder linked to past rugs; kill).
**Machine (article):** eight "helpers", one job each, talking only through a queue in `desk.sqlite`:
SCOUT (flags new pools: 5-min volume 3× the 1-hour average or fast liquidity adds; queue max 90) · **GUARD** (12 checks: mint and freeze revoked; LP locked 30+ days; simulated sell works; sell tax < 5%; top-10 holders < 25%; dev < 5%; no bundled launch buys; dev wallet older than 14 days; dev funding source not linked to the graveyard; no copycat ticker; pool older than 90 s; liquidity above a minimum; "unknown = KILL", timeout = fail) · SNIPER (only helper that can send orders; max slippage 1.5%, cancel after 3 s, stop placed in the same second as the fill) · WHALE (tracks the 50 best wallets by 30-day realized PnL; 3 in the same token within 10 minutes = cluster) · TRIP (exit on dev moves, LP −2%, mint change, −10% in 60 s on dying volume; blind for 5 s = exit) · BANKER (sell a third at +25%, +60%, +120%; stop to entry after tier 1) · PULSE (hype score, max 10% of any score) · BOSS (Telegram, veto, no exchange keys).
- **5D score:** `score = 0.25 gap + 0.25 liquidity + 0.20 speed + 0.20 whale + 0.10 pulse`; fire only at ≥ 0.75 and only after GUARD PASS. (I checked its two worked examples: $CHIBI .92/.88/.97/.95/.70 → 0.904 ≈ "0.90"; $LOUD .40/.15/.60/.10/.98 → 0.3755 ≈ "0.38". Arithmetic is correct. The author says "every threshold and weight here is mine".)
- **Hard limits in `risk.py`:** 35% of equity per trade, max 3 open, stop −5%, daily loss −15% = kill switch, 3 losses in a row = 30 min pause, no code that moves money out of the burner wallet.
- **Market modes:** ARMED (normal), CAREFUL (SOL −3% in 1 h: max 15% per trade), STAND DOWN (SOL −5% in 1 h: nothing opens, stops tighten to −3%); "a mode can only make the desk stricter".
- **Graveyard + lessons:** every rug/kill stores dev wallet, funder, holders; every loss writes one lesson with one check, tested on the loss it came from; lessons can only block.
- **Setup rules:** paper first (3 clean nights), 20 break tests, go-live phrase "go live, max $X", a "human lock" so manual orders 22:00–08:00 pass through GUARD.

Lead Brain's prior take check: **12 rug checks ✓ (article lists exactly 12), dev graveyard ✓, market modes ✓, results simulated ✓** (see below). The post says "3 hops back", but the article's GUARD check is "dev funding source not linked to the graveyard", i.e. the funder, not a 3-hop trace.

## Evidence classification
| Item | Class | Exactly what is shown |
|---|---|---|
| Post: "$500 → $32,418.70 overnight", "traced 2,204 wallets", "152 trades. 108 green, 44 red (illustrative build, numbers are simulated)", checkpoints 23:00 $500 / 01:07 $1,327 / 03:15 $3,262 / 05:22 $14,088 / 07:26 $32,418.70, "Best trade +$1,879. Worst -$493", "That happened 41 times" | **Simulated** (self-declared) | The post says "(illustrative build, numbers are simulated)". The article repeats "(illustrative build, numbers are simulated)". A grok reply in the thread (2026-11-30 14:17 UTC, in Chinese) says: not real, the post itself says the numbers are simulated; Grok can help analyze wallet funding sources but does not scan the chain and trade by itself 24 hours a day. |
| Video (20 s) | **Screenshot/animation** | Dashboard "GROK / #night-desk": TOKENS **1,486**, FILLED **152**, GRAVE KILLS **41**, W/L **108 / 44**, PNL **+$31,919**; banner "night closed · $500 → $32,418.70 · 152 trades"; "WALLET HUNT · 2,205 wallets · 1% links"; kill-reasons panel (funder in graveyard 41, top10 holders > 25% 33, LP lock < 30 days 24, bundled launch buys 14, mint authority live 10); terminal line `~/grok $ run night.md --graveyard --no-withdraw`. No wallet, token address or transaction hash. Stylized (swarm-engine animation, "MATCH FOUND" banners); consistent with a designed visualization. |
| Article: "$300 at 23:00. $41,286.40 at 07:30", "1,486 tokens scanned. 104 killed. 118 filled. 81 green, 37 red"; 01:30 $6,352 (31 rugs killed), 04:30 $14,325; ledger lines ($CHIBI +$2,904.15, $survive −$412.00, $AMBER +$5,212.00); "average hold that night: about 7 minutes" | **Simulated** (self-declared) | Same disclaimer. |
| 12-check list, 5D formula, hard limits, kill switch | **Design (not a result)** | Fully specified and internally consistent. |
| "Funder linked to 3 rugs ... dev wallet 9 days old ... 6 wallets hold 41% ... killed in 9 seconds ... went to zero before sunrise" (post), "03:20:41. LP pulled. -94% in one candle" (article, different night) | **Anecdote** | No token name, address or hash. |

## Internal inconsistencies (same author, same period)
| Field | Post (2026-11-29) | Video (end frame) | Article (2026-11-28) |
|---|---|---|---|
| Start → end | $500 → $32,418.70 | $500 → $32,418.70 | $300 → $41,286.40 |
| Trades / fills | 152 | 152 | 118 |
| Green / red | 108 / 44 | 108 / 44 | 81 / 37 |
| Tokens scanned | (2,204 wallets traced) | 1,486 (2,205 wallets) | 1,486 |
| Best / worst | +$1,879 / −$493 | n/a | +$5,212 (a ledger line) / −$412 (a ledger line) |
| Anecdote | $2.1M mcap, dev 9 days old, funded by wallet behind 3 rugs, 6 wallets = 41% | n/a | $1.8M mcap, dev 9 days old, 3 graveyard tokens, 6 wallets = 41% (stated as "a different night") |
So the post/video agree with each other, the article disagrees with both, and the shared anecdote is retold with different figures. Also, the article's "−$412" is the same loss figure shown as the largest red trade in the 8no0x8 pulse demo (batch 03); this may be coincidence or a copied template (unverified).

Plausibility arithmetic (mine): compounding $500 to $32,418.70 in 152 trades needs about ln(64.8)/152 ≈ 2.7% average equity growth per trade; with a hard cap of 35% of equity per trade, that is at least ≈ 7.8% **net** average return per full-size position, per trade, after 1.5% slippage limits and memecoin costs. The author's own "honest part" says "memecoins gap through stops. a bad day can be worse than −15%". Treat the headline as an illustration, which is how the author labels it.

## Hype / promo flags
- Account is ~5 weeks old with 1,052 followers; the post reached 186k impressions (and the video "wallet hunt" visual is more produced than the claims are documented).
- "GROK DOESN'T READ CHARTS ANYMORE. IT READS F*CKING BLOODLINES", "The rotten ones always look the best", "Save this before tonight". Calls to action: "follow mikoggez, I post the ledger every morning", "bookmark this".
- The article states "no paid signals. no VIP group. no course"; I found **no referral link, paid group or token** in the post or article. (I did not open the author's other posts.)
- Both the post and article carry "illustrative build, numbers are simulated", but the post's top line "$500 → $32,418.70 overnight. It never looked at a single candle to decide" and "Every buy came from a clean bloodline" read as a live result to a casual reader; most of the 127 replies are praise or "is this real?" questions.
- Reply data (newest 25 of 127): skeptics ("Fake", "Do people really believe this shit", "This is total bullshit I use grok bot and it doesn't have this capability"), one clear request for evidence that was unanswered in my sample (Roland10kdotcom, 2026-11-30 11:04 UTC: "Could you share one token address + dev wallet + entry / exit tx hashes from that night?"), spam links, and one begging reply.
- The article also ends with "not financial advice, I'm not a licensed advisor. DYOR".

## Limits versus our team rules (not adopted)
| Rule | mikoggez article | Our standing limit | Verdict |
|---|---|---|---|
| Risk per trade | 35% of equity (a −5% stop then risks 1.75% of equity) | 0.5% of equity if the stop hits | **Void** (much looser) |
| Max exposure | 3 open × 35% = 105% | 1x equity | **Void** |
| Daily loss kill | −15% | 2% | **Void** |
| Max open | 3 | 5 | Stricter on count, but each seat is oversized |
| Paper / promotion | "paper, 3 nights minimum" | 30 days of paper, then small size, then the Owner's approval | **Void** (shorter) |
| Buy rule | "CLEAN → buy" if checks pass | Unknown or failed safety check = block; no item here is a buy signal | **Void** as an entry |
| Reward:risk | Not enforced / not stated as a floor in the article's risk numbers | R:R ≥ 1.5 is binding; a proposal under 1.5 is rejected | **Void** (not enforced); team value binds |
| Stop with every buy | A −5% stop is listed, and size is 35% of equity | A stop is mandatory with every buy; size is 0.5% of equity if that stop hits | **Team values bind.** The listed stop does not replace the 0.5% equity-risk rule |


## How it fits our team
- **Brain / Researcher:** the idea (funding-source lineage, graveyard) matches our batch 02 finding; the new content is the **conjunction of 12 hard checks with "unknown = kill"**, the **market-mode brake keyed to SOL**, and **lessons that can only block**. Keep as a design reference for **offline, veto-only** use. This is the only allowed use of the page.
- **Overseers:** can use the two sets of numbers above as a worked example of how to treat a self-declared simulation (inconsistent across three artifacts, so no evidential weight).
- **Backtester:** an existing pre-registered test already covers check 9 (funder/dev linked to graveyard) on MELT data (`backtests/2026-12-03-rug-deployer-graveyard/test_plan.md`). The new piece to test is the **12-check conjunction and the 5D score**.
- Our own constraint: we do not trade, do not deploy burner wallets, and the Solana memecoin universe has no Coinbase/Kraken execution path; this is research only.

## Testable version for the Backtester (paper only)
**Question.** Does the Guard-12 conjunction, used strictly as a veto on a "buy every new launch at migration" baseline, reduce the rate of rugs and improve net outcome versus (a) no filter, (b) a single check, (c) a random veto with the same pass rate?
- **Data.** MELT dataset already on the box (41,470 labelled migrated pump.fun tokens; fields: label (rug-like = "high"), min_ratio, bundle map with first-signature signer, dev wallet) as used in the graveyard test. **Checks measurable from MELT:** bundled launch buys (bundle map), dev wallet = repeat deployer, funder proxy in graveyard (one hop), top-holder concentration if present in the bonding-curve transactions (to be confirmed by the Backtester). **Not measurable in MELT (state "not measured"):** LP lock days, sell-tax, mint/freeze authority state, dev wallet age beyond what transactions show, copycat ticker.
- **Rule (frozen before any run).** PASS only if every available check passes; unmeasurable checks are skipped and **reported**. Thresholds exactly as in the article (top-10 < 25%, dev < 5%, no bundles, funder not in graveyard). The 5D score is not tested as a buy signal; as a secondary analysis, compare its published weights with equal weights and with a single feature on token-level AUC for the "high-risk" label.
- **Split and leakage rules.** Chronological: first 70% of migration dates choose nothing (thresholds are the author's; only report); last 30% = holdout, run once. Graveyard for token j = tokens whose label was known ≥ 24 h before j's migration (as in the existing test).
- **Fees (binding).** Pass/fail cost = the higher of measured all-in (taker-taker + full bid-ask + size-aware slippage vs mid) or 0.70% round-trip CEX; on a DEX, the higher of measured all-in or 2% per side; plus a 2x stress. 1.30% and any bps figures (including 10 bps per side and 0.15% per switch) are sensitivity rows only, never pass/fail. This test is on a memecoin/DEX universe, so the DEX branch is the relevant pass/fail floor.
- **Statistics.** Precision, recall, false-positive rate and lift = P(high | flagged) / P(high | not flagged) with 95% CI; net mean return of passed tokens vs all tokens; random-veto placebo (2,000 draws with the same pass rate); matched early-curve-state baseline as the overseers required in batch 02.
- **Success criteria.** Holdout lift (rug rate of failed ÷ passed) > 1 with lower 95% bound > 1; passed-set net mean return > unfiltered mean by more than the random-veto 95th percentile; and the conjunction beats the best single check. If MELT cannot measure ≥ 5 of the 12 checks, say "partially tested" and do not claim the 12-check result. The real-time "kill in 9 seconds" claim is **not testable** from MELT (the decision there is at migration).
- **Output.** Table; save under `brains/crypto/backtests/<date>-guard12-veto/`.

## Needs Backup Researcher
**Closed** for the remaining replies (144 read; no token address or hash from the author) and for the embedded "whole thread" of the night (Backup Researcher identifies it as https://x.com/mikoggez/status/2125639428379230476, the 2026-11-25 $300 → $41,286 post, labelled simulated). See the backup files linked in Revisions.
