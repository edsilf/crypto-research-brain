# Overseer 3 — Hyperliquid Signal 3 ruling review (2026-12-06)

Reviewer: Crypto Overseer 3. Written 2026-12-06, America/Denver (box clock). Independent risk review of Lead Brain's Hyperliquid (HL) terms ruling and whether Signal 3 (Hyperliquid top-trader tilt) may be un-paused for forward-paper logging.

**Verdict: REJECT.** Signal 3 stays PAUSED. It may not be un-paused on this record. FORWARD-PAPER LOGGING ONLY (already the prereg's mode; this review does not authorize even that for Signal 3). NOT EXECUTABLE ON HL. No paper trading, no live trading, no real money, no trade input.

An overseer can only tighten. This does not loosen any locked gate, threshold, Holm family, or the Signal 2 BLOCKED result.

## 1. Files read and hashes

All three specified prefixes match. The frozen prereg prefix also matches its PREREG-LOG row of 2026-12-04 21:51 MST.

| file | expected prefix | measured sha256 | match |
|---|---|---|---|
| `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2153.md` (Lead Brain PASS WITH CONDITIONS ruling, 2026-12-04 21:53 MST) | `3b0121b7` | `3b0121b7c7d29de468188d2492e92dad76ccd2d1418296eb0f067a9ebfd46674` | yes |
| `references/2026-12-04-hyperliquid-info-api-terms-check.md` | `c7b64c35` | `c7b64c353b519ef965047e8be44e61ee22374b2c85ebc42191ead6d90c2a441b` | yes |
| `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2233.md` (Signal 2 BLOCKED) | `ac2ad11c` | `ac2ad11c5186c5c8f78e6215e153c50a14594b9afc1cdac26b27aa1de8f41482` | yes |
| `backtests/preregs/whale-forward-paper-prereg-20261204.md` (the frozen prereg those files amend) | `0d8265f4` (from the 21:51 MST log row and both later files) | `0d8265f4a09b8a48c02701f26fb43c583c8e3e27d02a418b4c46aec8da67af14` | yes |
| `scripts/whales/frozen/signal2_wallets_20261204.json` | `44be2012` (cited in the 22:33 file and the 22:34 MST log row) | `44be2012133f50f8134c161fb08ad84df92db84542c03f041f16f4938697a393` | yes |
| `scripts/whales/frozen/signal2_selection_table_20261204.csv` | `58fe3b4c` (cited in the 22:33 file) | `58fe3b4c7833145ef6cb4a09aa6ebb7621c60ebc0b091d8e16596adf43f1afd4` | yes |

Also read: `reviews/OVERSEER3-QUEUE.md` (whale item filed 2026-12-04 22:33 MST, still marked queued); `backtests/PREREG-LOG.md` rows on this set (21:51, 21:55, and 22:34 MST on 2026-12-04; no later row un-pauses Signal 3); `scripts/whales/whale_snapshot.py` (sha256 `f90c32c77f55c5f12b314cf226e894371da2e5cf30272615cf09f508b68b0344`, matches the 22:34 MST log row); `scripts/whales/whale_config_frozen.json` (sha256 `e50763c332ea923137f3af79f2522c79568f5b1f093d727771376daaf2f7f4ab`, matches the frozen prereg); `forward/whales/whale_snapshots.csv`, `forward/whales/whale_snapshot_20261206T151913Z.json`, and `forward/whales/MISSED.md`; the eight HL terms-check snapshot bodies listed in the terms file (all eight sha256 values match that file); `decisions.md` entry of 2026-12-04 21:33 MST; `RULES.md` validation bar; `references/SOURCES.md` whale/0xGull entry.

**Missing file (REJECT for that item):** the live leaderboard used for Signal 2 pool ranking, sha256 `66793c2bab212ddfc70dc14aa88f3ee2b27f9abf9f728c4baeb77b0a6279754a`, fetched 2026-12-05 04:55:19 UTC (2026-12-04 21:55:19 MST). The sha is recorded in the 22:33 file, in `signal2_wallets_20261204.json`, and in `scripts/whales/logs/select_signal2_20261204b.log` (38,661,947 bytes). The selector writes that JSON under `--work-dir` (default `/tmp/wf/s2work`). That directory is gone. The file is not under `<brain-root>/`. The hash cannot be re-verified from a retained object.

## 2. Check 1 — HL use read-only? Executable on HL?

Lead Brain's ruling of 2026-12-04 21:53 MST, as filed in the 21:53 file: "PASS WITH CONDITIONS. §1.6 covers the Interface, and we never use it. We only make read-only GETs to the public info API: no account, no wallet connection, no orders, and no data redistribution beyond our private brain." The same file notes that documented info calls are HTTP POSTs to `https://api.hyperliquid.xyz/info` and the leaderboard is a GET of `https://stats-data.hyperliquid.xyz/Mainnet/leaderboard`, and reads "read-only GETs" as read-only public HTTP, including those POSTs.

The frozen prereg and the logger, while Signal 3 is paused, match that intended path: keyless public reads only. `whale_snapshot.py` still has `PAUSED = {'s2', 's3'}` and does not make an HL request while both remain paused (`if 's2' not in skip or 's3' not in skip:  # never true while PAUSED: no Hyperliquid request is made`). The 2026-12-06 08:19:13 MST real snapshot logs Signal 3 as PAUSED for BTC and ETH, tilt "not measured", cohort `[]`. 2026-12-05 was MISSED (no backfill).

The Owner is in the Owner's jurisdiction and buys manually on Binance.US. The terms check states: "Hyperliquid is not US-tradable for this desk and nothing here trades it." `references/SOURCES.md` states: "Hyperliquid is research only because it restricts US users." The frozen prereg does not itself label Signal 3 **NOT EXECUTABLE ON HL**. That label is required and is applied by this review. Signal 3 is a tilt of Hyperliquid BTC/ETH *perp* position notional (`clearinghouseState`, "perp Open Long" is the Signal 2 fill language; Signal 3 uses signed perp position value). That output is not executable on HL for this desk. Mapping it to Binance.US spot BTC/ETH is not authorized as a trade input: the prereg already says, under the background-source rule (decisions items 14–16), "nothing here is a cost source or a trade input," and "Anything credited is still paper and still needs Overseer 3 and Lead Brain rows before it can influence any trade rule." This review does not grant that later step.

## 3. Check 2 — Forward-paper logging only, and the required path

The frozen prereg status line is: "FORWARD-ONLY PAPER TRACKING. No backtest of any whale signal exists or is allowed (wallet and exchange labels are applied with hindsight). No trades, no orders, no funds." The Owner's 2026-12-04 21:33 MST decision is the same: whale/wallet ideas go "FORWARD-ONLY on paper" because "a backtest would cheat with hindsight labels." Logged daily, no trading, scored after a fixed paper period (first real snapshot on or after 2026-12-05, last snapshot 2027-03-04, scoring on or after 2027-03-12).

The standing desk path in `RULES.md` is: a method works only if it clears the full team bar, then "30 days of paper trading." Nothing goes live without a backtest, then 30 days paper, then small size, then the Owner's own approval. This study is a forward logger *without* a backtest, and the prereg forbids one. It therefore cannot produce a pass, a CANDIDATE, paper-trading, or live use. Even if Signal 3 were later allowed to log, the output would remain descriptive / research-only and could not graduate from this file set.

This check alone would cap the idea at research logging. It is not enough to un-pause it, given checks 3 and 5.

## 4. Check 3 — Lookahead and survivorship in the wallet ranking

Signal 3's frozen definition: "Cohort at each snapshot = top 25 leaderboard rows by all-time PnL with account value >= $1M and all-time volume >= $10M." The cohort is re-selected from the *live* leaderboard at every snapshot. Ranking by all-time PnL is selection on past performance. That is the hypothesis, not by itself lookahead, *if and only if* the leaderboard, the cohort, and the positions are frozen and hashed at t0, and returns are measured only after t0 (horizons +24h, +72h, +7d from the snapshot, P0 = Kraken public-ticker last trade logged at t0).

That freeze-and-hash step is **not** in `whale_snapshot.py`. The daily logger hashes the config file and the script into the snapshot JSON; it does not hash or retain the leaderboard payload before Signal 3 is counted.

The Signal 2 episode shows the same gap in practice. Pool ranking used the live leaderboard as of 2026-12-05 04:55:19 UTC, after the tightened fills/candles cutoff of 2026-12-05 00:00:00 UTC. That gap is disclosed in the 21:53 file: "no free historical leaderboard snapshot exists at 2026-12-05 00:00 UTC (not measured). Pool membership still uses the live leaderboard at selection time, which includes post-00:00 UTC account value, all-time PnL and volume. Fills and candles do not." The 22:33 file repeats it. The hashed object itself is missing from the brain (section 1). Missing = REJECT for the freeze/hash item.

Disclosed threshold peek, not used to loosen anything: the frozen prereg says the +/-0.30 tilt "was set a priori; one dry-run snapshot (BTC tilt -0.99, ETH -0.76) was seen before it was fixed."

## 5. Check 4 — Sample size, gates, costs, controls, risk limits

Quoted from the frozen prereg, unchanged in the later files: one Holm family of m = 24 (4 signals x 2 coins x 3 horizons, alpha = 0.05); "m stays 24 even while S2 and S3 are paused (an unrun test counts as p = 1), so un-pausing never loosens the family." Minimum n = "30 onset events per signal-coin" or the label is "INSUFFICIENT (unproven)." Credited only if n >= 30 AND Holm-adjusted p < 0.05 AND mean directional excess >= 3.20% (2x hurdle on "the Kraken-primary round-trip cost of about 1.60% or more"). Test: one-sided permutation, 9,999 shuffles, seed 20261204, event labels redrawn among snapshots with a complete horizon. "No outcome statistic ... is computed or shown before 2027-03-12."

Standing desk bar (`RULES.md`): 100+ trades, t > 3, Holm / DSR / PBO, walk-forward, 30 days of paper trading. n below 100 is insufficient sample and cannot pass. The prereg's n = 30 gate is below that bar; this review does not accept n = 30 as a pass threshold and does not add a t > 3 test that the prereg lacks. The permutation redraw is a random-time control, not a random-wallet control. Cost context is Kraken-primary only; the prereg does not state a Binance.US fee and slippage figure, which is the venue the Owner uses. No stop, and no reward-to-risk rule, is defined for Signal 3, because this is not a trading system. If it were ever traded, the desk limits would bind and are not satisfied by this file set: 0.5% risk per trade, 1x max exposure, reward-to-risk at least 1.5, 2% daily loss stop, max 5 open positions, a stop placed with every buy.

These gate gaps would be enough to keep any later credited row from becoming a trade rule. They are secondary to the safety unknown.

## 6. Check 5 — Terms check: sources real and dated? Automated read-only polling and personal use allowed?

Sources in the terms file are real, dated, and the saved bodies hash-match:

- Terms of Use, https://app.hyperliquid.xyz/terms, "Last updated on June 15, 2026"; fetched 2026-12-04; raw `7db4be14...`, rendered `f85ad2b9...`.
- API docs, rate-limits, and info-endpoint pages on hyperliquid.gitbook.io, all HTTP 200, fetched 2026-12-04, hashes `9eb9bed8...`, `3a7013ee...`, `9128c5e6...`.
- robots: app.hyperliquid.xyz 200 (`95f06b47...`); api.hyperliquid.xyz 404 empty (`e3b0c442...`); stats-data.hyperliquid.xyz 403 AccessDenied (`a824bc77...`).

Quoted reading: the Terms bind use of the website Interface; §1.6 bars Restricted Persons, including persons who reside in the United States, from "accessing or using the Interface"; the string "api" appears 0 times in the rendered Terms; API docs call it a "public API" with a 1200 weight/minute/IP limit and contain no restricted-persons language. The terms file's own verdict is "PASS WITH CONDITIONS (not an unconditional PASS)" and states: "That is an absence of a prohibition, not a written permission, and Hyperliquid did not state anything either way about US-located API readers." The leaderboard host "and the leaderboard file are NOT documented in the API docs"; "undocumented host, unreadable robots (403), so permission there rests on the same silence plus the fact that the website itself loads it." The website is the Interface that US persons may not use. The file discloses the ambiguity: "if §1.6 is read as covering any access to Hyperliquid services by a US person, including public API reads, the verdict becomes FLAG and signals 2 and 3 stay off. I cannot settle that from the text."

Automated polling: the API docs publish a per-IP rate limit, which is consistent with automated info reads if the other conditions hold. §3.1.8 (automated or high-frequency abuses) is written about the Interface. The leaderboard is a further, undocumented step with robots 403. Personal use as filed is "internal archive only, no republication."

Unknown on a safety check = REJECT. The terms file cannot settle whether a US-located person may automatically poll the public info API, and it cannot show written permission for the undocumented leaderboard that Signal 3 requires every snapshot (top 25 by all-time PnL). Lead Brain's PASS WITH CONDITIONS is on the file; this review does not convert that into permission to un-pause Signal 3. Daily polling through 2027-03-04 is a larger ongoing use than the already-finished, BLOCKED Signal 2 selection.

## 7. Check 6 — Signal 2 is BLOCKED; no reuse and no loosening

The 22:33 file: pool of 60 wallets from 1,265 eligible live-leaderboard rows; "Qualifying wallets: 0. No wallet had 30 or more BTC/ETH buy events in the 180-day window (the highest was 23)." Status **BLOCKED** (fewer than 5 wallets qualified). Frozen list sha `44be2012...` has `"status": "BLOCKED"`, `"n_qualified": 0`, `"wallets": []`. Signal 2 "is not enabled." `whale_config_frozen.json` still has `"wallet_file": null` and was not edited (chmod 444). Code still has `PAUSED = {'s2', 's3'}` with reason "BLOCKED — fewer than 5 wallets qualified on the frozen selection."

Signal 3's definition does not use the Signal 2 wallet list; it uses a live top-25 all-time PnL cohort. Nothing in the files un-pauses Signal 3, reuses Signal 2 wallets, lowers n, or cuts Holm m. This review forbids any of those. Closest Signal 2 wallet (descriptive only, not a list): `0xfce053a5e461683454bf37ad66d20344c0e3f4c0`, 23 events — may not be imported into Signal 3.

`OVERSEER3-QUEUE.md` asked for an objection window before un-pausing Signal 3 and said: "Do not treat this filing as approval to un-pause (3), to trade, or to write the first real log." The first real log (S1 and S4 only) already ran 2026-12-06 08:19:13 MST under Lead Brain's prior approval. This review is the objection: Signal 3 stays PAUSED.

## 8. Binding result

- **REJECT.** Do not un-pause Signal 3. Do not write a later file that enables it on this terms check and this logger.
- Signal 2 stays BLOCKED. Signal 3 may not reuse Signal 2 wallets or any near-miss address, and may not loosen a locked rule (including Holm m = 24 and the numeric thresholds in the frozen prereg and `whale_config_frozen.json`).
- Label: FORWARD-PAPER LOGGING ONLY, NOT EXECUTABLE ON HL, research only, never a trade input. This study has no backtest and cannot start the desk path to paper-trading or live use.
- If a later filing is made, it would still have to settle the US-person API/leaderboard safety question in writing (unknown remains REJECT), retain and hash the leaderboard *before* any Signal 3 state is counted, and meet the standing bar (100+ events, t > 3, venue costs for the desk, including Binance.US if used as context, a stated control, and the risk limits if trading is ever proposed). That is not approval to file or to un-pause.
