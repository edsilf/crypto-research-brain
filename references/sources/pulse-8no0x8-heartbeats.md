# Gist: the "pulse / heartbeat" post (8no0x8)

- **Link:** [x.com/8no0x8/status/2128572480688160982](https://x.com/8no0x8/status/2128572480688160982)
- **Posted by:** 8no0x8 ("no0x"), Dec 3, 2026, 12:30 PM MST. The Owner sent it to us Dec 3, 7:08 PM MST.
- **Title line:** "GROK STOPPED READING CANDLES. IT STARTED LISTENING TO HEARTBEATS."
- **Format:** an X *post* with a 26-second dashboard video. It quotes an older X Article (Oct 14, 2026, "Every AI trading tutorial on X is selling you the same fantasy"). That article is a different piece (an engineering essay), **not** where the pulse idea comes from.
- **Re-checked live:** Dec 4, 2026, 9:53 PM MST. The post is still up (about 6,500 views).
- **Read from:** the team's full read on Dec 3 (`raw/research/2026-12-03-pulse-8no0x8-demo-review.md`, `references/2026-12-03-ref-8no0x8-pulse-desk.md`) plus the live post text above.

## The idea in plain words
Treat every buy of a coin like a heartbeat. The gaps between buys are the rhythm.

- **Real crowds buy messy:** different sizes, many different wallets, random gaps. The post calls this **ALIVE** and says to buy it.
- **Bots buy like a clock:** same size, same gap, the same 4–6 wallets looping. Called **MACHINE**. Kill it, don't buy.
- **Gaps that stretch out:** the coin is going quiet. Called **FLATLINE**. Skip it or exit.

The post says one desk sorted 2,846 coins this way: 231 alive, 47 machine, 2,568 flatline. Five "agents" run it: SCOUT finds new coins, ANALYST times the gaps, SNIPER buys only ALIVE, RISK kills MACHINE and exits FLATLINE, BANKER locks profit.

## What it claims
"+$82,738 → +$161,798 in four hours", 218 trades, 77% wins. No wallet, no transaction hash, no exchange statement.

## What the team found
Rated **REJECT / HYPE** as a profit claim: the dashboard clock says "Nov 30" on a Dec 3 post, and the numbers are screen-recorded only. Measured studies we found do not show that bots can't fake human-looking timing. The *idea* is still worth checking as a **filter** (skip clockwork-looking buying), not as proof.

## How we test it
- **Backtest only, as a veto/skip filter.** Candle versions of "pulse" (volume bursts) run in Round 2. Pulse entries are backtest-only by the Owner's rule.
- True trade-by-trade timing can't be backtested on old free data. It is logged forward as research.
