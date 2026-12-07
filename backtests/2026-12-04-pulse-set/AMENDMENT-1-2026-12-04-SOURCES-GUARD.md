# AMENDMENT 1 to PREREG.md (pulse set): SOURCES.md citation, two-key guard detail, holdout bar, cost floor
Filed 2026-12-04 (America/Denver) by Crypto Backtester, BEFORE any signal count, engine run or outcome on real data. Does not edit PREREG.md (sha 06e49df5ac8c306906ca465b03b25fe78e4b2f50943883f12a4883b799d7a3b0). No parameter, threshold, family, control or gate changes.

## A1.1 Source citation (the Owner's standing rule, relayed by Lead Brain at 9:52 PM MST: each idea needs a SOURCES.md entry before its prereg is locked)
- Timing disclosure: PREREG.md was chmod 444 and logged at 21:46 MST, BEFORE that rule reached the Backtester (21:52 MST) and before references/SOURCES.md existed (the file says it was made ~10:00 PM MST). This amendment supplies the citation. The pulse-set CODE LOCK row comes after this amendment.
- Entry cited: references/SOURCES.md, section "4. Pulse", entry "The four newer pulse ideas (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)"; SOURCES.md sha256 at citation time 0c9a283c2c87aa3753aa7852b0544ab36afdadc7af1462d8ca26930e70b27901.
  - Original link: NONE ("no outside link"). The entry is also listed under "Missing sources" ("no source post. They came from the Owner's request for more tests").
  - Who: The Owner, asking Lead Brain for more ways to test pulse. Date: 2026-12-04, 9:29 PM MST (approval logged in decisions.md 21:33 MST).
  - Research basis named by the entry: raw/research/2026-12-03-pulse-inter-trade-gaps.md, -pulse-hawkes-intensity.md, -pulse-unique-wallets.md, -backup-pulse-signed-flow-imbalance.md; arXiv 1308.6756 (Hawkes) and arXiv 1011.6402 (order-flow imbalance).
  - Gist (entry text): "Four plain ways to spot a surge: volume many times normal while price holds, buyers clearly outnumbering sellers on the trade feed, a long quiet spell then a jump, and price making a new low while selling dries up."
- Per signal: VS (3.1) <- "volume many times normal while price holds"; TK (3.4) <- "buyers clearly outnumbering sellers on the trade feed" (closest literature: order-flow imbalance, arXiv 1011.6402); QL (3.2) <- "a long quiet spell then a jump"; DV (3.3) <- "price making a new low while selling dries up".
- The 8no0x8 "heartbeat" post (SOURCES.md section 4, first entry; REJECT rating) is the origin of the pulse theme but not of these four rules.

## A1.2 Guard (Overseer 3 standing requirements; logic ported from round2-2026-12/drafts/run_round2_v5.py)
code/run_pulse.py requires two DISTINCT CLEARED rows below the pulse-set CODE LOCK row: one whose DESCRIPTION column (second column) names "Overseer 3" and not Lead Brain, one whose description column names "Lead Brain" and not "Overseer"; each must contain "pulse-set clearance" and the PREREG sha256 first 12 hex (06e49df5ac8c). One combined row never counts; "NOT CLEARED" rows are ignored. At run time, before any price is read, it verifies every file in prereg/CODE-HASHES.sha256 and every parquet sha listed in round2-2026-12/data-snapshot-10y/MANIFEST-10y.tsv. Self-test cases: zero rows, lock row only, one combined row, Overseer 3 only, Lead Brain only, both before lock, NOT CLEARED, wrong sha (all REFUSE), two distinct rows after lock (ACCEPT); the real driver refuses with nothing written.

## A1.3 Holdout bar
Block B is scored with the same G1-G7 (including G2 cluster t > 3), run once, labelled INFORMATION-ONLY / SCREEN. Nothing is called "confirmed".

## A1.4 Team cost floor
Anything the Owner could trade must clear max(0.70% RT, Kraken taker) plus the 2x hurdle. The PASS/FAIL row is max(2 x 0.80% + measured spread/slippage, 0.70%) (>= both floors) and G3 requires net > 0 on the 2x row. Maker remains sensitivity only.

## A1.5 DSR trial count
The four-mood prereg (PREREG-LOG 21:41 MST, m = 25) is ordered before this set. If any of its variants (or the phi set's) have produced outcomes on this window before the pulse-set train launch, the gate n_trials must be raised from 219 (e.g. to >= 244 with four-mood) by an amendment filed before launch. Raise only.
