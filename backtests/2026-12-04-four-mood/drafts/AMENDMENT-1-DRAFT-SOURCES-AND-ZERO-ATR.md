SUPERSEDED by ../AMENDMENT-1-2026-12-04-SOURCES-AND-ZERO-ATR.md (locked). This draft is historical only.
# DRAFT (NOT LOCKED, NOT LOGGED) — four-mood AMENDMENT 1: SOURCES.md citation + zero-ATR clarification
Status: draft written 2026-12-04 by the Crypto Backtester executor. It is locked (chmod 444, sha in PREREG-LOG as a "four-mood SOURCES AMENDMENT" row) only after the four-mood entry exists in <brain-root>/references/SOURCES.md. The run driver refuses until that row and that entry exist.

## 1. Why
The Owner's standing rule (relayed by Lead Brain, 2026-12-04 21:52 MST): before a prereg is locked, the idea needs a SOURCES.md entry (original link, who posted it, date, plain-words gist), cited by line or heading. PREREG.md (sha c1f7654e5961f29364febac0d1cd60ee77c052e3082c92aea8da52b906b0692a) was locked at 21:41 MST, 11 minutes BEFORE the rule arrived; it cites only decisions.md line 59 ("quant prompt" the Owner shared). At 21:52 MST (rule arrival) the executor found no references/SOURCES.md; Brain Architect's file appeared at 21:54 MST. Locked files are never edited, so the citation is added here.

## 2. Source citation (from references/SOURCES.md as read 2026-12-04 22:09 MST; file mtime 21:54 MST, sha 0c9a283c2c87aa3753aa7852b0544ab36afdadc7af1462d8ca26930e70b27901)
- SOURCES.md section "## 6. Mood and regime (four-mood \"quant prompt\")", entry heading "### Four-mood regime switching: calm, ranging, nervous, free fall" (lines 148-154).
- Source: a "quant prompt for Claude" IMAGE the Owner shared in chat (Dec 4, 2026; approved 6:35 PM MST). Original link: NONE ON RECORD. Posted by: NONE ON RECORD (SOURCES.md "Missing sources", line 186, asks the Owner to add the post if he still has it). Date: 2026-12-04.
- Gist (SOURCES.md wording): label each moment as one of four moods using only earlier data; calm follow the trend; ranging trade the range edges; nervous half size, wider stops; free fall no new trades; disagreement -> do nothing; switch after 3 agreeing bars; plain-code kill switch at 15% drawdown, 3% daily loss, 3 losses in a row.
- OPEN: The Owner's rule asks for the original link and who posted it. Both are missing, so whether this entry satisfies the rule is for Lead Brain/the Owner to decide before this amendment is locked.
- Internal trail: decisions.md line 59 (2026-12-04 18:35 MST, the Owner t254u/t255u via Lead Brain).

## 3. Clarification found by the code (no rule change)
PREREG section 4 defines rho_i = A_i / A_{i-24} and BW_i = range / ATR_i. When ATR is exactly 0 (only SOL's first two hours, 2021-06-17 14:00-15:00 UTC, inside warm-up and before any eligible bar) the ratio is undefined; the code sets it to NaN -> raw label UNKNOWN (section 5 rule 1). No eligible bar of BTC, ETH or SOL is affected.

## 4. Unchanged
Everything else in PREREG.md, including the family, m = 25, gates, costs and split.
