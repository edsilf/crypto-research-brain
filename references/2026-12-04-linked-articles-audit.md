---
date: 2026-12-04
written: 2026-12-04 ~4:35 PM MST (America/Denver, UTC-7)
researcher: Crypto Researcher (assigned by Lead Brain, CFO; the Owner-approved 4:22 PM MST)
scope: every X post / article the Owner linked about crypto trading bots and AI trading, 2026-11-22 -> 2026-12-04 (including before the brain existed)
sources_read: x namespace (posts, X Articles via article.plain_text, thread via conversation_id search, video frames via ffmpeg), Hyperliquid public info API and leaderboard JSON, Polymarket public Data API v2 + Gamma public-search, Hyperliquid fee docs, Hyperliquid and Polymarket terms (via WebSearch excerpts), Lead Brain's and Brain Architect's chat transcripts, existing brain notes
firecrawl_credits_used: 0
status: draft for Overseer 3 queue (not yet reviewed)
supporting_data: references/2026-12-04-linked-articles-audit-data/
---

# Audit of every trading-bot / AI-trading link the Owner sent

Cost context used throughout: team CEX costs are Kraken-primary at about 1.60% or more round trip; the 2x hurdle is at least 3.20% RT; "1.40%" is the legacy basis. DEX cost is max(measured, 2% per side); if unmeasured the verdict is BLOCKED. Hyperliquid base perp fees (docs fetched 2026-12-04 ~4:30 PM MST, https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees): taker 0.045%, maker 0.015% per side, so 0.09% RT taker-taker and 0.03% RT maker-maker. No source below states its own fee assumption unless noted.

Verdict words: REAL = what was claimed was checked and matches measured data; UNVERIFIED = nothing checkable was offered, or only part checks out; HYPE = checkable signs of inflation, simulation or inconsistency. "Not measured" means I did not or could not measure it.

## 1. Summary verdict table

| # | Item (author, date posted) | Verdict | One-line reason |
|---|---|---|---|
| 1 | Dan1ro0 Kalman, Polymarket BTC 5-min (2026-11-22) | REAL account, headline gross of fees; strategy UNVERIFIED | Polymarket wallet found; "+$475,961" equals gross trade P&L ($475,159 at the post date), but Polymarket's own net economic P&L was $317,649 then, fees paid $349,722, and about 59% of the current net comes from rebates |
| 2 | x_insider4 "$120 -> $2,945, both ways on Hyperliquid" (2026-11-25) | HYPE / UNVERIFIED | no wallet or tx hash; blurred withdrawal screenshot; companion video shows mismatched numbers; unnamed paid "lab" |
| 3 | RetroChainer GrokTrading NVDA desk (2026-11-26; article 2026-09-01) | UNVERIFIED (P&L claims) | NVDA stock desk, not crypto; 30-day figures are screen visualizations; no wallet; process ideas only |
| 4 | RohOnChain AI trading desk rules (2026-11-26, post deleted) | N/A, no result claimed (process reference) | rules (70/30, t>3, 100+ trades, coded risk limits) are checkable text; no P&L offered; the "leaked prompt" framing is hype |
| 5 | 51bodila 20-resource reading list (2026-11-28) | REAL (list), HYPE (framing) | the repos/papers exist (opened 2026-12-03); "Gemini 4 Neon #1 trading model" is unsupported; no trading result claimed |
| 6 | 0x_exit six-agent desk prompt (2026-11-29) | N/A, no result claimed (workflow only) | separation-of-duties prompt; no P&L, no backtest; quoted article is unrelated |
| 7 | mikoggez Night Desk Solana sniper (2026-11-29; article 2026-11-28) | HYPE | self-labelled "illustrative build, numbers are simulated"; three inconsistent figure sets; no token address or hash |
| 8 | 8no0x8 Pulse Desk, "+$82,738 -> +$161,798 in 4 hours" (2026-12-03) | HYPE | dashboard dated "NOV 30" on a Dec 3 post; no wallet or hash; template-style replies |
| 9 | 0xGull "4 insider wallets", "$100 -> $5,327.84 day one" (2026-12-04) | Wallets REAL (measured); bot result UNVERIFIED/HYPE | 4 Hyperliquid wallets exist, are profitable and match the post's size claims; the poster's own bot has no wallet, and his rule contradicts his own earlier article |
| 10 | 0xGull article "How to Connect Grok Bot to All Your Trading Platforms" (2026-11-09) | UNVERIFIED | "$100 -> $12,418.63 in 7 days" needs about +55% average per trade at 8% size (my arithmetic); no wallet; pump.fun |
| 11 | 8no0x8 "174 trades an hour on Hyperliquid" (2026-12-04) | HYPE | dashboard clock "Nov 30"; "174.5 TRADES/HR" is a gauge, footer is 51W/6L = 57 trades; on-screen win rate 64.4% vs 89.5%; wallet truncated, not found; "share the address?" unanswered |
| 12 | 8no0x8 article "Every AI trading tutorial on X is selling you the same fantasy" (2026-10-14), quoted by #11 | REAL (essay) | no performance claims; says an AI agent cannot sit in the trading path; contradicts the post that quotes it |
| 13 | GitHub tools from #10: tradememory-protocol, Vibe-Trading (the Owner approved review 2026-12-04) | REAL software, no performance audited | see raw/research/2026-12-04-github-tools-review.md; tradememory's own README says n=14 trades is too small to conclude anything |
| 14 | tsukiema_ second-brain post (2026-11-22), plusxbt second-brain post (2026-11-24) | OUT OF SCOPE | knowledge-base posts, no trading claim; not audited |

Not linked by the Owner but found in the brain (context only): immortalhowwl "$100 -> $11,205.60 in 20.5 h on Hyperliquid" (embedded in #7; unverified, no wallet; its dashboard uses the same "GROK BOT // HYPERLIQUID DESK / HAWKES ORDER FLOW" template family as #11); 8no0x8 memecoin system "+$6,531.40 in 9 days" (2026-12-01, not studied); Reddit r/algotrading "Algo only based on Orderbook Imbalance" (backup note `2026-12-03-backup-reddit-algotrading-1pgsphr.md`); github.com/rgg81/crypto-trade-claude-code (Lead Brain's own find, 2026-11-25).

## 2. What the audit found that matters for scalping

1. Only one source has a checkable on-chain record behind a headline: #1 (Polymarket) and #9's four wallets (Hyperliquid). Everything else is screenshots, screen-recorded dashboards or self-labelled simulations.
2. The Polymarket account's headline is real gross, not net: fees paid were 73.6% of gross trade P&L at the post date (349,722 / 475,159); rebates then made up most of the net.
3. #11 is the only item with a "trades per hour" claim, and its own footer (51W/6L) gives 57 trades, not 174 an hour. The Backtester's prereg already notes that 174 trades/hour x 3.7 min implies about 10.7 positions open at any moment.
4. The article #11 quotes (#12) says low-latency work belongs to plain code, that tight quotes "often lose money to fees and adverse selection", and that Grok Bot "never holds keys that can trade or withdraw". The post quoting it says the opposite ("Grok turned my Hyperliquid wallet into a 174-trades-an-hour machine").
5. Real wallets that do trade often (0x0242 in #9) pay far less than the 0.045% base taker fee in the sample measured (see section 4.9). Why is not measured.

## 3. Per-item sections (1-8, 10, 12-14)

### 3.1 Dan1ro0 Kalman / Polymarket BTC 5-minute (the Owner sent 2026-11-25 10:24 PM MST; posted 2026-11-22 21:44:55 UTC = 2:44 PM MST)
- URL: https://x.com/Dan1ro0/status/2124620166893891891 ; quoted post https://x.com/Dan1ro0/status/2112255845903778017 (2026-10-19, t.co link only, not read here). Re-read 2026-12-04: 7,790 impressions, 73 likes, 15 reposts at fetch.
- Claim: "$3,748 a day on Polymarket, +$475,961 PnL in 127 days with just a 50% win rate"; setup repeated "roughly 12 times an active hour" on BTC 5-minute "Up or Down" markets; "about $911 in volume per market". Account named in the post: "dangerously-skip-permissions". Best trades listed: $1,628 -> $4,024; $1,547 -> $3,729; $943 -> $2,956. Promotion: "join.horizon.trade/Quant" (a paid strategy-building platform, per Lead Brain's 2026-11-25 read; the link text is a referral-style funnel).
- Evidence checked (free, keyless): Polymarket Gamma public-search finds profile "dangerously-skip-permissions" (pseudonym Lone-Easel-Election, bio "Foolio trust me bro"), proxy wallet 0xc53375ff94e96100f2b30a4b5775db35218d69a9. Data API v2 (`/v2/user-stats`, `/v2/user-pnl`, `/v2/user-volume`, `/v2/value`), pulled 2026-12-04 ~4:30 PM MST:
  - Joined 2026-07-16; first daily P&L point 2026-07-18; the post date is exactly 127 days after it (claim's window checks).
  - At 2026-11-22 (post date): trade_pnl (gross) $475,159.29; fees paid -$349,721.55; realized_pnl $125,382.31; maker rebate $22,592.50; taker rebate $168,573.98; economic_pnl (Polymarket's net) $317,648.55; volume $15.43M (USDC); trade_count 1,420,054.
  - Now (2026-12-04): economic_pnl $350,627.46; trade_pnl $524,560.06; fees -$380,847.05; rebates $24,378.53 maker + $181,491.57 taker = $205,870.10; realized_pnl $143,692.88; account value $1,470.19; "trades" 38,876 (that is 11.6 per hour averaged over all 140 days x 24 h, consistent with the "12 an hour" claim); 10 of 140 daily economic-P&L increments are negative.
  - So "$475,961" matches gross trade P&L (within 0.2%) at the post date, not net. Net economic P&L at that date was 66.9% of the headline (about two-thirds); net of fees and before rebates (realized) was 26.4%.
  - 50% win rate: not measured (would need the full closed-position list).
  - Whether the Kalman rule produces these trades: not measured (the account's entries are not published).
- Concrete rule: yes, partial (section 5, R1).
- Venue / US: Polymarket international. polymarket.com/tos (effective 2026-08-11) prohibits trading by persons located in or residing in the United States; Polymarket's help centre (2026-06-25) says polymarket.com is not accessible to US residents and US residents must use the separate Polymarket US app (QCX LLC, CFTC-regulated, launched May 2026; accounts not connected). Whether BTC 5-minute markets exist on Polymarket US: not measured.
- Hype/pump flags: referral funnel to a paid platform; headline is gross of 73.6% fee drag; most of the net is rebates; "AI agents powered by Grok Bot" is marketing language; Kalman attribution unproven.
- Verdict: REAL account, gross headline; strategy UNVERIFIED.

### 3.2 x_insider4 "$120 -> $2,945 in one day, traded both ways on Hyperliquid" (the Owner sent 2026-11-26 6:18 AM MST; posted 2026-11-25 17:43:21 UTC = 10:43 AM MST)
- URL: https://x.com/x_insider4/status/2125646538311455146 ; quotes article https://x.com/x_insider4/status/2121606236390965643 (2026-11-14). Full review: references/2026-12-03-ref-x_insider4-four-validation-gates.md.
- Claim (re-read 2026-12-04): "$120 -> $2,945 IN ONE DAY", "88 wins. 36 losses. 124 trades in 20 hours", long in the morning, flipped short in the afternoon, "22 agents feed one Claude", one long +$199 closed by trail stop. Venue Hyperliquid. Win rate 88/124 = 71.0% (arithmetic). Fees, hold time: not stated.
- Evidence: video/screenshot only. Prior review: companion post shows $2,149.50 vs $2,158 in text, 30 trades vs 31, funding +$48.15 vs +$48.20; the only withdrawal proof (+22,701.5 USDT) is a mobile screenshot with date, sender and tx hash blurred; no wallet address anywhere. Later "ALL-TIME PNL ON THIS WALLET" figures (+$121,275 / +$125,113) are claims without an address. No on-chain wallet to check: not measured.
- Concrete rule: none. The article's four-gate permutation stack is a validation method (credited to Masters 2020 and neurotrader888), not an entry rule; "Asia-open momentum" is named, no parameters.
- Venue / US: Hyperliquid, restricted for US persons (section 6).
- Hype flags: all-caps headline; "THIS SHOULD BE F**KING ILLEGAL" on the companion post; extrapolating one night; replies include discord signal spam; the paid "lab" is never named.
- Verdict: HYPE / UNVERIFIED (P&L). Process content stays ACCEPT as a checklist (team numbers prevail).

### 3.3 RetroChainer GrokTrading (the Owner sent 2026-11-26 9:48 AM MST; posted 2026-11-26 13:55:59 UTC = 6:55 AM MST)
- URL: https://x.com/RetroChainer/status/2125951704130609617 ; quotes article https://x.com/RetroChainer/status/2094697904971579463 (2026-09-01). Full review: references/2026-12-03-ref-retrochainer-groktrading-trading-floor.md.
- Claim: "NVDA fell 34% in 30 days. this desk lost 1.3%"; four GitHub repos (greykite, goose, robot framework, cassandra); "SELL 25 times out of 31"; "18 calls right, 8 wrong, and 32.9 points ahead of just holding nvda"; "in cash 90% of the hours". Venue: an NVDA stock desk, not crypto. "(visualization)" is in the post text.
- Evidence: screen visualization only. September 6-15 headline P&L posts by the same author (for example "$50,000 ... by 7 AM the wall says $69,680") were opened by the prior review and classed as claims with no wallet or hash; several carry a fomo.family referral link.
- Concrete rule: none numeric (the process is a bull/bear vote chain). Not crypto.
- Venue / US: equities; not measured.
- Verdict: UNVERIFIED (P&L); SHRINK to process only per Overseers.

### 3.4 RohOnChain AI trading desk (the Owner sent 2026-11-26 9:57 AM MST; post 2026-11-26 16:01:23 UTC = 9:01 AM MST, later deleted by the author)
- URL: https://x.com/RohOnChain/status/2125983264603320331 (deleted; recovered from Wayback by the Backup Researcher); same-morning article https://x.com/RohOnChain/status/2125962364436791775 (2026-11-26 14:38:20 UTC). Full review: references/2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md.
- Claim: a setup prompt; no P&L. Rules in the article code: tune on the first 70%, last 30% untouched; fees + slippage on every fill (default 10 bps/side); no edge without t > 3.0 and 100+ trades; 0.5% risk per trade, max 5 open positions, stop for the day after a 2% loss; 30 days paper then 10% size.
- Evidence: n/a (method text, no results). Hype: "SOMEONE LEAKED THE PROMPT", "Save it before they delete it".
- Concrete rule: validation and risk rules only; no entries or exits. Venue: Binance in the article (global Binance is banned for the team); US availability of the author's choices: not applicable.
- Verdict: N/A (no result claimed); process rules already adopted.

### 3.5 51bodila 20-resource reading list (the Owner sent 2026-11-28 3:03 PM MST; posted 2026-11-28 19:30:37 UTC = 12:30 PM MST)
- URL: https://x.com/51bodila/status/2126760696079683802 (quotes https://x.com/0xCodila/status/2125623560689369440). Review: references/2026-12-03-ref-51bodila-quant-reading-list-20.md.
- Claim: 10 repos + 10 papers "will finally teach your LLM & AI agents how to trade & research FOREVER"; "Gemini 4 Neon #1 trading model". No P&L, win rate, hold or fees. 
- Evidence: the 20 items were opened by the prior review (GitHub API, publisher PDFs, 2026-12-03); the "#1 trading model" claim is unsupported. The quoted article is a general agent-tooling course with a newsletter ad, not a trading system.
- Concrete rule: none; resources only (pysystemtrade trend and vol sizing, AQR time-series momentum, DSR, PBO, volatility targeting, Kelly).
- Verdict: REAL list; HYPE framing.

### 3.6 0x_exit six-agent desk prompt (the Owner sent 2026-11-29 9:20 AM MST; posted 2026-11-29 10:18:12 UTC = 3:18 AM MST)
- URL: https://x.com/0x_exit/status/2126984061474193716 ; quotes https://x.com/Hrundel75/status/2114632753954099609 (an unrelated article, 2026-10-26). Review: references/2026-12-03-ref-0x_exit-six-agent-desk-prompt.md.
- Claim: "Before, this meant a quant team... Now it's Ctrl+V." Six roles (scout, analyst, skeptic, risk, executor, logger); "No evidence / stale / conflicting data means no trade". No trading result shown.
- Concrete rule: workflow only. Venue: none named.
- Verdict: N/A (no result claimed). Pattern kept; numeric placeholders must use team limits.

### 3.7 mikoggez Night Desk Solana sniper (the Owner sent 2026-11-29 8:37 AM MST; post 2026-11-29 15:04:00 UTC = 8:04 AM MST; article 2026-11-28 14:08:56 UTC)
- URL: https://x.com/mikoggez/status/2127055985369928046 ; article quoted post https://x.com/mikoggez/status/2126679738848592364 ("My Grok Bot Locked Me Out of Trading. Then It Made $300 -> $41,286"). Review: references/2026-12-03-ref-mikoggez-night-desk-solana-sniper.md; replies scan: references/2026-12-03-backup-replies-0x_exit-mikoggez-promo-scan.md.
- Claim: post "$500 -> $32,418.70 overnight", "152 trades. 108 green, 44 red (illustrative build, numbers are simulated)"; article "$300 -> $41,286.40", "1,486 tokens scanned, 118 filled, 81 green, 37 red", "average hold that night: about 7 minutes". Venue: Solana memecoins. Fees: not stated.
- Evidence: self-declared simulated; three figure sets disagree (152 vs 118 trades; $500 vs $300 start). No token address or transaction hash; a replier's request for one went unanswered across 144 replies read.
- Concrete rule: a 12-check rug filter ("Guard-12") with a dev graveyard; sizing 35% of equity per trade and -15% daily kill are void against team limits. Veto use only.
- Venue / US: Solana DEX; US availability not measured. DEX cost rule: max(measured, 2% per side); unmeasured means BLOCKED.
- Verdict: HYPE.

### 3.8 8no0x8 Pulse Desk (the Owner sent 2026-12-03 7:08 PM MST; posted 2026-12-03 19:30:01 UTC = 12:30 PM MST)
- URL: https://x.com/8no0x8/status/2128572480688160982 . Reviews: references/2026-12-03-ref-8no0x8-pulse-desk.md and raw/research/2026-12-03-pulse-8no0x8-demo-review.md (not redone).
- Claim: "+$82,738 -> +$161,798 in four hours", 218 trades, 168 green / 50 red (77.1%), biggest red -$412; 2,846 coins scanned = 231 ALIVE / 47 MACHINE / 2,568 FLATLINE. Fees, hold time: not stated.
- Evidence: screen recording only; dashboard clock "UTC - NOV 30" on a Dec 3 post; P&L back-computes to a start-of-day balance of about $412,800; no wallet, exchange statement or hash; 26 of 55 replies by the author.
- Concrete rule: ALIVE (chaotic gaps, hundreds of wallets) -> buy; MACHINE (metronome gaps, identical size, tiny wallet cluster) -> kill; FLATLINE (gaps stretching) -> skip/exit. No thresholds given. Needs per-trade timing and wallet ids; CEX prints carry no wallet id.
- Venue / US: not stated (token launches).
- Verdict: HYPE (all three Overseers rejected as evidence).

### 3.10 0xGull article "How to Connect Grok Bot to All Your Trading Platforms" (quoted by #9; the Owner sent #9 2026-12-04 10:48 AM MST; article posted 2026-11-09 02:05:10 UTC = 2026-11-08 7:05 PM MST)
- URL: https://x.com/0xGull/status/2119612227397272009 (324,216 impressions, 571 bookmarks at fetch). Full text saved in the data folder.
- Claim: "$100 -> $12,418.63 in 7 days. 112 trades. 71% win rate." Day lines: day 1 11 trades (7 green), day 2 14 (10), day 3 16 (11), day 5 18 (13), day 7 19 (15); win rate 38% -> 71% after adding a loss memory ("611 losses from 47 other bots"). Venue: Solana pump.fun via GMGN data; fees: not stated. Hold: not stated (take-half at +40% on day 6; trail).
- Evidence: none checkable: "one separate wallet" is never named; the 47 bots' logs are anonymous ("BOT #07"). Arithmetic (mine): 124.19x over 112 trades at exactly 8% of balance each needs (1+0.08r)^112 = 124.19, so r = about +55% average per trade on the position, while the stop is -6%. The text says the desk went back to $0 and profit was withdrawn on day 7.
- Concrete rule: yes, numeric (R6, section 5). Notable: this article says "never average down" and RISK blocked an average-down at -20%; the Dec 4 post (#9) has a "double down at 0.65 x P1" rule.
- Venue / US: pump.fun / GMGN / Solana; US availability not measured. DEX cost rule applies.
- Hype flags: 124x in a week; ends with "save this", "follow for the next one"; the article's own closing section says every threshold is "tuned on my bank".
- Verdict: UNVERIFIED.

### 3.12 8no0x8 article "Every AI trading tutorial on X is selling you the same fantasy." (quoted by #11; posted 2026-10-14 13:47:19 UTC = 7:47 AM MST)
- URL: https://x.com/8no0x8/status/2110366846566183383 (13,258 impressions at fetch). Full text and both code blocks saved in the data folder.
- Claims: none about its own P&L. It says true HFT is microseconds with co-location; an AI agent that "thinks in seconds is not in that race"; Grok Bot "cannot sit in the trading path"; "Grok Bot never holds keys that can trade or withdraw"; with tight quotes a market-making simulation "trades a lot — and often loses money to fees and adverse selection"; "Ignoring fees at thin margins" is listed as a mistake; paper/testnet for weeks first.
- Concrete rule: an architecture (hot path = plain code; Grok Bot only as cold-path operator) and two code blocks: a ccxt order-book stream and `microprice = (bid_px*ask_sz + ask_px*bid_sz)/(bid_sz+ask_sz)`; quoting "slightly below / above fair value" with inventory skew, a KILL file, a sticky daily loss limit, stale-data rejection. No numeric spread, skew or limit values. Venue example: Binance (global; banned for the team); the essay says to pick a venue with a testnet and reasonable maker fees.
- Verdict: REAL (an engineering essay; no performance claims). It directly contradicts #11's framing.

### 3.13 GitHub tools named in #10 (the Owner approved the review at 10:51 AM MST on 2026-12-04)
- https://github.com/mnemox-ai/tradememory-protocol and https://github.com/HKUDS/Vibe-Trading. Review: raw/research/2026-12-04-github-tools-review.md. tradememory-protocol README states n=14 trades and says confidence intervals are too wide to conclude anything. Not installed (Lead Brain ruling R8). Verdict: REAL software; no performance evidence to audit.

### 3.14 Out of scope
tsukiema_ https://x.com/tsukiema_/status/2124535848179777954 (2026-11-22 16:09:52 UTC) and plusxbt https://x.com/plusxbt/status/2125255350374768919 (2026-11-24 15:48:55 UTC) are "second brain" posts; the Owner said the first was "just another article about creating a super brain" and to continue with the crypto brain. YouTube links in Brain Architect's chat (2026-11-27 to 2026-11-29) were not about trading and were not audited.

## 4. The two items the Owner flagged today, in full

### 4.9 0xGull "4 insider wallets" (#9) — the Owner sent 2026-12-04 10:48 AM MST; posted 2026-12-04 14:26:49 UTC = 7:26 AM MST
- URL: https://x.com/0xGull/status/2128858565850857487 (2,624 impressions, 42 likes at fetch); 30 s video attached; quotes #10.
- Claim: 4 "insider wallets that trade only AI and tech stocks" made "+$26,568,415.75 in 30 days"; "MY RESULT ON DAY ONE: $100 -> $5,327.84"; "96 trades - 81 wins - 15 losses - 84.4% win rate" (81 + 15 = 96, and 81/96 = 84.4%, arithmetic consistent); main wallet 0x6910...: "826 orders. 2 markets. 0 sells", "$23,071,978 in positions, +$4,027,871 open, +$5,987,951.55 all time" in Unitree and Anthropic; "3 of the 4 are long Anthropic right now. $51.5 million together". System: "IPO filter, sliced entry, double down, funding budget" (R5, section 5).
- Wallets named: 0x6910c590d8503a1f3ef5ea9b64a5d7c7f3b5feda, 0x024294c53a69c1e6b39810b3fac87385752fffa1, 0xcf5343ba750a6e30afbb1dadda08bc78f8c8ee11, 0xda3768e9299e1fd81708ec030dac5ea37125f7b5.
- What I measured (Hyperliquid public info API `https://api.hyperliquid.xyz/info`, no key; checked 2026-12-04 ~4:27 PM MST = 23:27 UTC; raw in data folder). The same four addresses return empty on Polymarket Data API v2 (value 0, no positions), so the venue is Hyperliquid, specifically the HIP-3 builder dex "xyz" (stock/IPO perps such as xyz:UNITREE and xyz:ANT; ANT is presumed to be the post's Anthropic market, the ticker mapping was not verified):

| wallet | xyz account value | main (non-xyz) | key positions now | perp all-time P&L | perp 30-day P&L (pnlHistory delta) | all-time volume |
|---|---|---|---|---|---|---|
| 0x6910... | $11.80M | none (spot USDC $11.80M) | xyz:UNITREE long 89,507 ($9.68M, unrealized +$1.68M); xyz:ANT long 114,186 ($14.34M, +$3.30M) | +$6,955,372 | +$5,446,315 | $19.04M |
| 0x0242... | $14.50M | spot USDC $29.84M | 32 xyz positions: NVDA short ($19.5M), AAPL long ($11.5M), ANT long 245,123 ($30.78M, +$7.52M) and others | +$28,349,078 | +$13,522,750 | $3.71B |
| 0xcf53... | $0.82M xyz + $3.99M main | spot USDC $12.85M | main: ETH short ($9.63M), NEAR short ($1.84M), BTC, HYPE shorts; xyz: META, GOOGL, MU, LITE shorts | +$8,723,773 | +$6,933,787 | $236.7M |
| 0xda37... | $19.37M xyz + $1,982 main | spot USDC ~0 | 40 xyz positions: NVDA short ($5.74M), INTC short, AAPL; ANT long 53,935 ($6.77M, +$0.95M) | +$5,579,624 | +$3,333,999 | $1.77B |

  - Sum of the four 30-day perp P&L deltas: +$29,236,851 now, against the post's "+$26,568,415.75 in 30 days" (about 10% higher; the window moved and open P&L changed). Matches in size.
  - ANT (Anthropic) long notional across the three wallets that hold it: $14.34M + $30.78M + $6.77M = $51.89M, against "$51.5 million together". Matches. (0xcf53 holds none; the post says 3 of 4.)
  - Main wallet 0x6910: all 2,263 fills (paged with userFillsByTime from time 0; complete) span 2026-08-20 01:31 UTC to 2026-11-19 19:57 UTC. Every fill is "Open Long" (2,263 of 2,263; closed P&L $0.00; the "0 sells" claim holds). xyz:UNITREE 1,612 fills 2026-08-20 -> 2026-09-14 at prices $110.00 down to $68.10 (low = 0.619 of the first price); xyz:ANT 651 fills in 18 minutes on 2026-11-19 all at $96.652. 2,233 fills maker, 30 taker. Total notional $19.04M, fees $549.95 (0.0029% of notional). Unique order ids: 5 (the "826 orders" figure is not reproduced; 2,263 fills came from 5 order ids). Net: a buy-only accumulate-and-hold wallet, no round trips, nothing like a scalp.
  - Last-2,000-fill samples for the other wallets (fills, not trades): 0x0242 — 2,000 fills in 2.77 hours on 2026-12-04 (721 fills/h), 0% maker, dirs Close Long 893 / Open Short 775 / Close Short 200 / Open Long 132, mostly xyz:SKHX and xyz:SKHY; closed P&L +$32,125 on $4.93M notional; fees $310.56 = 0.0063% of notional. 0xda37 — 2,000 fills in 32 hours (62/h), 92.7% maker, closed P&L +$1.12M on $23.7M notional, fees $799 (0.0034%). 0xcf53 — 2,000 fills over 29 days (2.9/h), 84.8% maker, closed P&L -$293,423 on $5.06M notional in that sample, fees $627 (0.0124%). Why these effective fees are far below the 0.045% / 0.015% base is not measured (xyz is a HIP-3 dex; Hyperliquid's docs say growth-mode HIP-3 perps carry about 5-10x lower all-in taker fees, but whether xyz markets are in growth mode was not checked).
- What is NOT verified: that the wallets are "insiders" (anonymous; only profits are measured); that Grok Bot built a system from them; the poster's own "$100 -> $5,327.84", "96 trades", "84.4%" (no wallet, no hash; 53x in one day); "826 orders".
- Rule contradiction: the "double down if P <= 0.65 x P1" rule contradicts the same author's 2026-11-09 article ("never: average down"). The measured 0x6910 UNITREE buying did continue down to 0.619 of the first price, which is the only evidence offered for that pattern.
- Venue / US: Hyperliquid terms of use (last updated 2026-06-15; https://app.hyperliquid.xyz/terms, text read through search excerpt on 2026-12-04) §1.6(a): the Interface "is not available to 'Restricted Persons'", including "persons or entities who reside in, are located in, are incorporated in, or have a registered office in the United States of America or Ontario, Canada"; §3.1.5 prohibits using VPNs to conceal location. I did not load the live page with a browser.
- Verdict: wallets REAL (measured, with matching size claims); the poster's own bot result UNVERIFIED (treat as HYPE until an address is shown). Not a scalping source: the main wallet is accumulate-and-hold.

### 4.11 8no0x8 "174 trades an hour on Hyperliquid" (#11) — the Owner sent 2026-12-04 4:19 PM MST; posted 2026-12-04 19:30:00 UTC = 12:30 PM MST
- URL: https://x.com/8no0x8/status/2128934866381152750 (1,282 impressions, 30 likes, 17 replies at fetch 4:25 PM MST). Author: 8no0x8 "no0x", 2,855 followers, account created 2022-03-09, not verified in the API at this fetch (bio "Content creator / Crypto researcher / AI researchers / Agent builders"). 18.4 s video (read by sampling nine frames and three full-resolution crops; copies in the data folder). Quotes #12.
- Claim (post text): "Grok turned my Hyperliquid wallet into a 174-trades-an-hour machine that just printed +$6,621 while I did nothing but read the logs. 51 wins. 6 losses. Average hold: 3.7 minutes. Long and short on the same flow. I don't pick entries. The bot does." Fees: not stated.
- What the video shows ("GROK BOT // HYPERLIQUID DESK", "Hawkes order-flow + Kelly sizing, long != short"; wallet "0x9a4e...71bd" truncated; clock 02:09:20 -> 15:14:16 "EET", "Nov 30 - logs UTC"; "HL PERPS"):
  - All-time P&L +$73,646.00 (first frame) -> +$80,267.00 (last): +$6,621 exactly, matching the post. "TODAY $2,500 -> $9,121.00, 3.6x" in the last frame (+$6,621 on $2,500 = +265% in one dashboard day).
  - "TRADES/HR" gauge: 148.6 (first) -> 174.5 (last); "WIN RATE" 61.0% -> 64.4%; "AVG tau" 4.9 m -> 3.7 m; footer "51W / 6L" at the last frame. So the post's "174 trades an hour" is the gauge value, and "51 wins, 6 losses" is the footer.
  - Internal checks (my arithmetic): 51 + 6 = 57 trades, not 174 an hour (for 13 clock hours at 174.5/h the count would be about 2,270); 51/57 = 89.5% vs the 64.4% win rate on the same screen; a shown TP of +$1,248.37 on HYPE-PERP (entry 62.42, TP 62.89 = +0.75%) would need about $166,000 of notional, while the allocator panel shows margins of $145-$162 per position and "free capital $870" and inventory "gross $19,124, eff lev 6.83x" on a $2,500 starting balance. Dashboard date "Nov 30" vs post date Dec 4.
- On-chain check: the address is truncated in every frame, so it cannot be queried directly. I searched the Hyperliquid public leaderboard JSON (https://stats-data.hyperliquid.xyz/Mainnet/leaderboard, 47,226 accounts, downloaded 2026-12-04 ~4:26 PM MST) for an address starting 0x9a4e and ending 71bd: none found (0 starting with 0x9a4e). That is not conclusive (the leaderboard may omit accounts). In the thread (25 replies read through 2026-12-04 21:30 UTC), a1ntel asked "Share the address?" at 20:56 UTC after the author wrote "it's all on-chain. No LARP, just live results"; no address was posted in the replies I read. Verified measurement of the claimed wallet: none (not measured).
- Replies: 12 of 25 are by the author, mostly one-line agreements ("Thanks bro", "Exactly, full automation unlocked"). The same account's 2026-12-03 post (#8) uses the same opener and also quotes the same 2026-10-14 article.
- Concrete rule: Hawkes-intensity order-flow imbalance with Kelly sizing; numbers shown on screen only partially (R2, section 5).
- Venue / US: Hyperliquid perps; restricted for US persons (see 4.9 and section 6).
- Hype flags: "this is an actual f*cking gold" is the same opener as the 2026-12-03 post; dashboard date mismatch; mismatched win rate; one 3.6x day on $2,500; unverifiable wallet; the quoted essay argues against the post's framing.
- Verdict: HYPE.

## 5. Frozen candidate rules for low-fee scalping prereg

Format per rule: ID, source, entry, exit, hold, filters, venue, fee assumption stated by the source, what is missing. Parameters the source does not give are marked NOT SPECIFIED; I have not filled them in. The prereg (backtests/2026-12-04-lowfee-scalping/PREREG.md, chmod 444, section 11) reserves slots R1..R10 and allows additions only by a dated amendment written before the first real-data outcome exists, with exact signal/exit definitions, the source, K variant-exits per coin, and new m = 90 + 3K. The Backtester decides which candidates enter and fixes the unspecified values before any outcome. A candidate here is a frozen description of the source's rule, not a prereg.

**R1 — Kalman z-score reversal (Dan1ro0 / Horizon)**
- Source: https://x.com/Dan1ro0/status/2124620166893891891 (2026-11-22). Evidence class: real account with gross-of-fees headline (3.1); rule attribution unverified.
- Entry (quoted): Estimate_t = Estimate_{t-1} + K_t x (BTC_t - Estimate_{t-1}); Z = (BTC - Estimate) / sigma. Z above +2 and turning lower -> Down setup; Z below -2 and turning higher -> Up setup. The bot "looks for a return toward the estimate before entering".
- Exit: the source's market resolves at 5 minutes (Polymarket BTC 5-minute Up/Down binary). On a perp or spot instrument the equivalent exit is not given.
- Hold: 5 minutes (source venue's contract length).
- Filters: none stated; "roughly 12 times an active hour".
- Venue: Polymarket international (US persons prohibited; section 6). Test proxy would be Coinbase spot 1-minute bars, a different payoff from a binary contract at a market price.
- Fee assumption stated by source: none. Measured on the real account: fees paid $349,721.55 vs gross trade P&L $475,159.29 at the post date.
- Missing: K_t (gain or process/measurement noise), sigma definition and window, "turning" definition, which of the 5-minute market's prices is paid, odds required to enter, position size. Closest existing family member: b1 MR-20 (rolling-mean z, not Kalman).

**R2 — Hawkes order-flow imbalance with Kelly sizing (8no0x8 Hyperliquid Desk, 2026-12-04)**
- Source: https://x.com/8no0x8/status/2128934866381152750 video frames. Evidence class: HYPE (screen dashboard, 4.11); the formulas below are as displayed.
- Entry (as displayed): intensity lambda(t) = mu + sum over past events (alpha x exp(-beta x (t - t_i))); s(t) = tanh(kappa x (lambda_up - lambda_down) / (lambda_up + lambda_down)); shown parameters mu 0.451/s and 0.449/s, excitation (alpha) 0.614 and 0.598, beta 1.34/s and 1.37/s (ring panel: K=96 kernels, beta=1.35), "kernels voting 79/96". Ticker entries: "OPEN LONG BNB 10x", "SKIP AVAX lambda-imb < 0.1", "SKIP DOGE lambda-imb < 0.1". Direction long if p_UP high (shown values 0.54-0.70), short mirrored.
- Exit (as displayed, examples only): fills labelled TP, "lambda decay -> exit", "edge < eps", "trail locked"; one chart shows entry 62.42, TP 62.89 (+0.75%), SL 62.17 (-0.40%) on HYPE-PERP.
- Hold: dashboard average tau 3.7 min (final frame), 4.9 min (first); a signal line reads "hold tau = 2.3m".
- Sizing (as displayed): Kelly f*_s = (p_s x b_s - q_s) / b_s; rank_s = f*_s x sqrt(S_s) / tau_s; leverage "10x" on one entry; capital in use 60%.
- Filters: skip if lambda-imbalance < 0.1; ranked entries (top ZEC/LTC/UNI/NEAR/XRP shown).
- Venue: Hyperliquid perps (US persons restricted). Needs trade-by-trade (tick) data; not reproducible on 1-minute candles. Candle-level analogues already in the prereg family: c1 PULSE-FOLLOW, c2 PULSE-FADE.
- Fee assumption stated by source: none.
- Missing: kappa, event definition (which trades count as up/down events), thresholds for p_UP and entry, the exact TP/SL rule (the only numbers are from one on-screen trade), universe, how "edge < eps" is defined, funding. Cannot be admitted at 1-minute resolution without inventing these.

**R2-X — bracket-exit shape from one on-screen trade (optional exit variant)**
- Source: same video, last frame (HYPE-PERP): stop at -0.40% and target at +0.75% of entry, ratio about 1.88. One example, not a stated rule.
- Hold cap: NOT SPECIFIED by source (dashboard averages 3.7-4.9 min).
- If the Backtester uses it, it must be recorded as "one on-screen example", and the cap chosen before outcomes.

**R3 — Pulse ALIVE / MACHINE / FLATLINE (8no0x8, 2026-12-03)**
- Source: https://x.com/8no0x8/status/2128572480688160982. Evidence class: HYPE.
- Entry: buy only ALIVE (chaotic gaps, hundreds of wallets). Exit: exit on FLATLINE (gaps stretching). Kill: MACHINE (metronome precision, identical size, 4-6 wallets).
- Hold: not stated. Filters: wallet count, gap regularity, size dispersion. Venue: new token launches (not stated). Fee assumption stated: none.
- Missing: every threshold. Already covered by the pulse preregs in backtests/ (round 2 and 2026-12-03-pulse-*); needs wallet ids, which CEX data lacks. Not added to the scalping family.

**R4 — Microprice market-making quotes (article quoted by #11)**
- Source: https://x.com/8no0x8/status/2110366846566183383 (2026-10-14). Evidence class: essay, no results.
- Entry: fair value = microprice = (bid_px x ask_sz + ask_px x bid_sz) / (bid_sz + ask_sz); continuously quote a bid slightly below and an ask slightly above fair value; inventory skew shifts both quotes away from current inventory.
- Exit: both sides fill (spread capture); risk manager halts on KILL file, sticky daily loss limit, stale data, inventory and rate caps.
- Hold: not stated. Venue: a 24/7 crypto exchange with testnet; the code sample uses Binance (global, banned for the team). Fee assumption stated: none beyond "reasonable maker fees"; the essay warns tight quotes "often lose money to fees and adverse selection".
- Missing: quote offset, skew coefficient, loss limits. Needs level-2 book history and queue position; not testable on 1-minute candles. Excluded from the candle-based family.

**R5 — "Skynet" IPO accumulation (0xGull, 2026-12-04)**
- Source: https://x.com/0xGull/status/2128858565850857487. Evidence: the four wallets are real (4.9); the poster's system result is unverified.
- Entry (verbatim): "IPO filter: buy only if sector in {robotics, AI} and days since listing <= 2"; "Sliced entry: q_k = Q / N, N = 100-500 orders"; "Double down: add Q again if P_t <= 0.65 x P_1"; "Average entry: P-bar = (Q1 P1 + Q2 P2) / (Q1 + Q2)"; "Funding budget: sum of funding <= 0.2 x Q x (P_target - P-bar)".
- Exit: none stated ("refuses to sell it cheap"). Hold: open-ended (the measured main wallet held from 2026-08-20; no closing fills).
- Venue: Hyperliquid xyz HIP-3 perps (US persons restricted). Fee assumption stated: none.
- Missing: P_target, Q, exit rule, how "days since listing" is measured. Not a scalping rule and not testable on Coinbase candles (no listing-day perps there). Excluded.

**R6 — pump.fun desk gate (0xGull article, 2026-11-09)**
- Source: https://x.com/0xGull/status/2119612227397272009. Evidence class: unverified.
- Entry (verbatim): FILTER kill on any of: "dev funded by a known rugger, 20%+ bundled in block 0, snipers 25%+, top 10 hold 40%+, +140% in the first hour". MEMORY gate: match score 80+ skip; 60-79 watch, recheck in 10 minutes, second watch = skip; under 60 = clear.
- Exit: stop -6% set before entry; trail after +12%; half off at +40% (day 6 description); never average down; no re-entry within 30 minutes of a stop.
- Hold: not stated (trades per day 11-19). Size: 8% of current balance.
- Venue: Solana pump.fun with GMGN data (live wallet in source). Fee assumption stated: none. Team DEX cost rule: max(measured, 2% per side); unmeasured means BLOCKED.
- Missing: match-score function, the 611-record memory (anonymous bots), wallet address. Not testable with the free CEX data in the scalping prereg. Excluded; the filter checks overlap the existing veto work (launch-bundle screen, rug-deployer graveyard).

**Not rules (no entry/exit given):** #2 x_insider4 ("Asia-open momentum" named only); #3 RetroChainer; #4 RohOnChain (validation and risk limits, already adopted); #5 51bodila; #6 0x_exit; #7 mikoggez (veto filter only).

**Net for the Backtester:** of all linked items, one rule (R1) can be mapped onto 1-minute bars with the missing values fixed by the Backtester; R2 and R3 need tick and wallet data the prereg does not have; R4-R6 are outside the 1-minute-candle design. Exits R2-X is an optional one-example variant. Whether any of this is worth a slot is the Backtester's and Overseer 3's call.

## 6. Venues and US availability (verified from sources, 2026-12-04)
| Venue | US status | Source |
|---|---|---|
| Hyperliquid (perps, spot, HIP-3 "xyz") | Restricted: US residents, persons located in the US and US-incorporated entities are "Restricted Persons"; VPN use prohibited | app.hyperliquid.xyz/terms §1.6(a), §3.1.5, last updated 2026-06-15 |
| Polymarket international (polymarket.com) | Trading prohibited for US persons; US residents use the separate Polymarket US app (QCX LLC, CFTC-regulated, accounts not connected) | polymarket.com/tos (effective 2026-08-11); help.polymarket.com website-vs-app article (2026-06-25); polymarket.com/transparency |
| Solana pump.fun / GMGN / Axiom | not measured | n/a |
| Binance (global) | banned for the team; code samples in #12 and #4 use it | team rules |
| Coinbase, Kraken | US venues used by the team | team rules |

## 7. Wallet checks, what was and was not measured
- Checked and measured: 0x6910c590d8503a1f3ef5ea9b64a5d7c7f3b5feda, 0x024294c53a69c1e6b39810b3fac87385752fffa1, 0xcf5343ba750a6e30afbb1dadda08bc78f8c8ee11, 0xda3768e9299e1fd81708ec030dac5ea37125f7b5 (Hyperliquid, section 4.9); Polymarket proxy wallet 0xc53375ff94e96100f2b30a4b5775db35218d69a9 (section 3.1).
- Not checkable: 8no0x8 wallet "0x9a4e...71bd" (truncated; 0 matches on the leaderboard JSON); every other item has no address, tx hash or audited record (#2, #3, #7, #8, #10).
- Public-data terms: Hyperliquid `info` API and leaderboard JSON, and the Polymarket Data API v2 ("No API key or authentication is required") are public, keyless, documented endpoints used here only for read-only verification of claims, as labelled background; they were not used for any pass/fail cost or trade (decisions items 14-16).

## 8. What I could not find or load
- The Owner's chat with this Researcher (my own earlier sessions) returned no transcript to search; links were taken from Lead Brain's and Brain Architect's chats, the brain, and the parent's summary. There may be links the Owner sent elsewhere that I did not see.
- Dan1ro0's quoted post (2112255845903778017) is a t.co-only article link; not read.
- Win rate and entry logic of the Polymarket account: not measured. Hyperliquid address behind #11: not found. Hyperliquid terms page itself: read through search excerpts, not loaded as a live page.
- RohOnChain's post is deleted (recovered copy only). Reddit.com is not readable directly (prior backup note).
- Firecrawl credits used: 0.

## 9. Queue / next steps (for Lead Brain to relay)
- Send R1 (and optionally R2-X) to the Backtester as reserved-slot candidates before any real-data outcome exists; fix K_t, sigma, "turning" and hold cap by amendment first.
- File this note in reviews/OVERSEER3-QUEUE.md for Overseer 3's batch review (not done by this job; no messages sent).
