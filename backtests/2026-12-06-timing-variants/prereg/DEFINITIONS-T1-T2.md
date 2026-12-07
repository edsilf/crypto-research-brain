# Where the T-variant definitions come from (rewritten; the earlier first-two-rows rule is WITHDRAWN)
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN. Rebuilt from the Researcher's trimmed list, then consistency-pass edits (DSR log max quoted as 6465; NOT EXECUTABLE BY the Owner labels on short-side cells). BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading. Overseer 3 review and Lead Brain's key come only after a later CODE LOCK row.

## Source of record (replaces my earlier PROPOSED rule)
The Researcher's trimmed list: `references/2026-12-06-variants-o3-fixes-da2a346d.md` (sha256 fe0725f9b4079c77f4ad97374111c2e986d61c12cbd23f2e2210d85004845c59), review id da2a346daed7846e (Overseer 3's review of the variant catalogs). Section 6.4 and the `.covers` sidecar list the 30 ready cells: one default per idea, 26 timing cells (taken from the older timing file `references/2026-12-06-timing-variants-blocks1-3.md` sha256 23a94c6d505f0616… and from block 4) and 4 TA paper cells. Each timing cell is a parent's locked rule with the change printed in the cell text; the draft preregs copy that text verbatim and do not strip or re-split it.
Rules from RULES.md still apply: only buy/sell strategies, never DCA (the Owner, 4:13 PM); one plain-words comparison line per variant against its parent per $1,000 after fees (the Owner via Brain Architect, 4:15 PM).

## What changed from my first drafts
- Withdrawn: "T1 and T2 are the first two rows of the old timing table, 'Change from parent' only, 'Other differences' stripped" (42 variants, 21 parents).
- Withdrawn: the invented fallback T1/T2 (coarser cadence, one-bar delay). No fallback is used. Parents the list does not cover are flagged uncovered (ELIGIBLE-PARENTS.md, section C), not given a variant.
- New count: 26 timing cells on 26 parents (not 42 variants on 21), plus 4 TA cells that have no finished parent.

## Other definitions in the same file (used as written, nothing changed by me)
- DOW-CONF (section 4.1, M-0125): default swing detector stays daily closing-price fractal pivots, k = 5. The "3 ATR zigzag alternative" is replaced by a non-repainting, confirmed-pivot zigzag with a defined start state (UNSET until the first 3 x ATR14 retrace is confirmed; no Dow signal before then; a confirmed pivot is never moved by later bars). "Specification fix only. It is not a new cb23 cell."
- CH-PAR fade arm (4.2) STRUCK; CH-REG fit is point-in-time (4.3).
- WY-D (4.4, B7 Wyckoff spring): range = highest high and lowest low of the previous 20 bars excluding today; L is a confirmed pivot low (k = 6, known after bar i+6 closes) that is the lowest low of that window; "bottom of the range" = at that lowest low, tolerance 0 ATR by default; if that low sits inside the last 6 bars no spring is armed until it is confirmed or leaves the window; any non-zero tolerance is a pre-registered team default, not from a source.
- VR-SC (4.5, M-0136): the 20-day average volume used in "volume >= m x 20-day average" is the mean of bars t-20 through t-1 (signal bar excluded); placeholder bars (v = 0) stay dropped.
- Stop and exit cells for the TA paper cells (4.6): DMA-D, RSI-D, MACD-D, DON-W; stop 2 ATR14, take-profit 3 ATR14 where no source states one (team default, R:R 1.5), 0.5% risk at the stop. See `PREREG-TV-TAPAPER.md`.

## Researcher labels are kept exactly (Lead Brain, applied 2026-12-06 evening)
T-labels stay as the Researcher wrote them (for example M-0012-T4, M-0040-T2, M-0092-T7). They are not renumbered to T1. A renumbered ID would collide with a different, dropped row that already has that label.

## DATA-UNAVAILABLE cells (left out of Holm m)
M-0024-T1, M-0082-T1 and M-0085-T2 are marked DATA-UNAVAILABLE. They are listed, not run, and not counted in Holm m, so m = 23 if the other 23 timing cells remain. No fallback variant is invented for them or for any uncovered parent.

## Venue list
(Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US ("status per owner"); not confirmed OKX US, Bitstamp, Crypto.com Exchange. Kraken is pass/fail; Binance.US is never a gate.
