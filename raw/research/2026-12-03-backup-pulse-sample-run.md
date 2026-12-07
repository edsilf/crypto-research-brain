---
date: 2026-12-03
topic: Pulse deep-dive H — sample run: measuring "pulse" on public Coinbase/Kraken trades (code + data in backup-pulse-sample/)
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: H1 ACCEPT as a method demo (batching, event grouping, explain ≠ predict). H2 REJECT — no trading use of any sample number.
evidence_strength: measured but tiny and in-sample (illustration of method, not an edge test)
---

# Change log (revision 2026-12-03)
- 57% wording tightened: it is the share of prints that **share a timestamp with the previous print**. Added the share of prints sitting in a multi-print timestamp: **78.3% Coinbase BTC, 71.25% Kraken BTC** (O2 #1).
- Inflation stated both ways: **2.326x all prints** (40,000 / 17,200) and **2.55x for buys** (20,948 buy prints / 8,221 buy events; 2.548 exactly). 50.4% of Coinbase BTC taker events are a single print (O2, O3).
- Burst test disclosure: the threshold was the **full-sample mean + 3 sd, which is look-ahead**. BONK's threshold is 1.76 buys/10 s (mean 0.111) and WIF's 2.78, so almost any activity on a quiet book counts. The BONK/WIF burst t-stats are not evidence. BTC had 1 episode (O1 #3, O2, O3).
- TFI next-minute: BONK and WIF re-reported on **adjacent minutes only**. v1 paired non-adjacent minutes: 1,183 of BONK's and 341 of WIF's v1 pairs were not adjacent. Adjacent: BONK −0.184 (n = 1,307), WIF −0.027 (n = 1,600). BTC/ETH/Kraken had no gaps, so they are unchanged (O1 code audit).
- $20/$30 BTC drips re-labelled as aggregated $10 fills (O3).
- Kraken: 9 duplicate trade_ids noted; negligible effect (53.03% vs 53.07% same-timestamp share) (O3).
- `results.json` mtime is **2026-12-03 22:05:21 MST**. My last write in this folder was 21:56–21:58 MST. I did not write it at 22:05; it was most likely an Overseer rerun in place. O1 reports its rerun output is identical as parsed JSON. I have not modified it. Corrections live in `verify_overseer_numbers.py` / `verify_overseer_numbers.json` (written 22:22 MST).
- Framing: any trading use of these numbers is REJECTED. The scale-up plan moved to a frozen prereg (`backup-pulse-scaled/`).

# Plain-English summary
I pulled ~90k public trade prints (no keys, no trading) from Coinbase (BTC, ETH, WIF, BONK) and Kraken (BTC) on 2026-12-03 around 9:50 PM MST. I ran the pulse measurements the Pulse Desk describes, plus the literature's better versions. This is a **method demo** on Coinbase/Kraken proxies. The Owner buys on a spot venue (per owner), which this sample does not cover. Full tables and reproduce steps: `backup-pulse-sample/README.md`. Raw data: `backup-pulse-sample/data/`.

# Headline numbers (my run; method facts only)
- **Batching:** on Coinbase BTC, 57.0% of prints share a timestamp with the previous print (Kraken BTC 53.1%), and **78.3%** of prints sit in a multi-print timestamp (Kraken 71.25%). 40,000 BTC prints = 17,200 taker events (**2.326x**; max 162 prints in one order). Buy prints overstate buy orders **2.55x** (sells 2.12x). 50.4% of BTC events are single prints. O3's fresh pull later that night matched: BTC 57.3%, 2.342 prints/event; SOL 45.3%.
- **10-s rhythm labels:** BTC 152 of 165 windows "ragged", 0 "clockwork". WIF/BONK had zero taker buys in 81–93% of 10-s windows, so they can't be scored.
- **Same size, ragged timing:** 918 single-print 0.00019392-BTC (~$10) buys in 27.7 min, gap CV 2.28. The CV mostly reflects sub-second clumping: median gap 0.082 s, 596 of 917 gaps < 0.5 s. The ~$20/~$30 sizes are aggregates of the same fill. Size repetition flags what timing misses.
- **Bursts → next 60 s (look-ahead threshold; not evidence):** BTC 1 episode, ETH 10, Kraken 7, WIF 330 (+3.55 bps, naive t 2.14), BONK 662 (−0.65 bps, t −0.81). The threshold used full-sample mean + 3 sd. On BONK/WIF it means 2–3 buys in 10 s. Overlapping, pre-cost, last-trade prices.
- **Trade-flow imbalance:** same-minute corr +0.22 to +0.32 on all five. Next adjacent minute: BTC −0.165, ETH +0.046, Kraken −0.210, WIF −0.027, BONK −0.184. None is a usable positive. BONK's negative is consistent with bid-ask bounce on last-trade prices.

# Scaling up
Superseded by the frozen pre-registration `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md` (hash in `backup-pulse-sample/PREREG-HASH-LOG.md`), with feasibility in `backup-pulse-scaled/FEASIBILITY.md`.

# Risks
Short windows, one evening, no costs, last-trade price bounce, no wallet IDs on CEX, look-ahead burst threshold, wrong venue (not Binance.US).
