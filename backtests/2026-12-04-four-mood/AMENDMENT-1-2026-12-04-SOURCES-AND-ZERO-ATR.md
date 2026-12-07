# AMENDMENT 1 to the four-mood prereg: SOURCES.md citation + zero-ATR clarification

Written 2026-12-04 22:10 MST (America/Denver, box clock; the file mtime is authoritative) by the Crypto Backtester executor. Immutable once hashed: chmod 444 and a "four-mood SOURCES AMENDMENT" row in backtests/PREREG-LOG.md. Does not edit PREREG.md (sha c1f7654e5961f29364febac0d1cd60ee77c052e3082c92aea8da52b906b0692a, locked 21:41 MST) or any other locked file. No strategy code is changed; no real-data run.
Authority: Lead Brain's ruling at 22:09 MST that the SOURCES.md four-mood entry meets the Owner's rule (relayed; the executor has not seen the Owner's own message).

## 1. Why
The Owner's standing rule (relayed by Lead Brain, 2026-12-04 21:52 MST): before a prereg is locked, the idea needs a SOURCES.md entry (original link, who posted it, date, plain-words gist), cited by line or heading. PREREG.md was locked at 21:41 MST, 11 minutes before the rule arrived, and cites only decisions.md line 59. At 21:52 MST the executor found no references/SOURCES.md; Brain Architect's file appeared at 21:54 MST (sha 0c9a283c2c87aa3753aa7852b0544ab36afdadc7af1462d8ca26930e70b27901, unchanged as of this writing). Locked files are never edited, so the citation is added here.

## 2. Source citation
- references/SOURCES.md section 6, heading "## 6. Mood and regime (four-mood "quant prompt")", entry heading "### Four-mood regime switching: calm, ranging, nervous, free fall" (lines 148–154).
- Binding source line for this prereg, per Lead Brain 22:09 MST:
  Source: screenshot of a 'quant prompt' the Owner shared in Lead Brain chat, Dec 4, 2026; author and link unknown.
- Wording difference (SOURCES.md is not edited here; Brain Architect owns it). Line 151 of SOURCES.md reads, verbatim: `Source: a "quant prompt for Claude" image the Owner shared in chat (Dec 4, 2026; approved 6:35 PM MST). No link or author is on record. See Missing sources.` Differences from the binding line: "image" vs "screenshot"; "quant prompt for Claude" vs "quant prompt"; "in chat" vs "in Lead Brain chat"; SOURCES.md adds "approved 6:35 PM MST" and a pointer to Missing sources (line 186). Lead Brain ruled at 22:09 MST that the entry meets the Owner's rule.
- If the Owner later supplies the origin (link, author, or the original post), it will be added by a dated amendment. It is not added here.
- Gist (SOURCES.md lines 152–153, paraphrased only for the record): label each moment as one of four moods using only earlier data; calm follows the trend; ranging trades the range edges; nervous uses half size and wider stops; free fall opens no new trades; disagreement means do nothing; a switch needs 3 agreeing bars; a plain-code kill switch stops at a 15% drawdown, a 3% daily loss or 3 losses in a row. How we test it: a backtest on ten-year data, using only past price and volatility.
- Internal trail: decisions.md line 59 (2026-12-04 18:35 MST, the Owner t254u/t255u via Lead Brain).

## 3. Clarification found by the code (no rule change)
PREREG section 4 defines rho_i = A_i / A_{i-24} and BW_i = range / ATR_i. When ATR is exactly 0 (only SOL's first two hours, 2021-06-17 14:00–15:00 UTC, inside warm-up and before any eligible bar) the ratio is undefined; the code sets it to NaN, so the raw label is UNKNOWN (section 5 rule 1). No eligible bar of BTC, ETH or SOL is affected.

## 4. Unchanged
Everything else in PREREG.md, including the family, Holm m = 25, gates, costs, split, and the locked code (prereg/CODE-HASHES.sha256, sha a74c5e82aa6776e67ddb1b10f8c931f153175f75bca2f80930d6b2dda06b1e15, logged 22:08 MST). No new CODE LOCK is filed with this amendment.
