---
id: binanceus-narrowing-background-sources-amendment-20261204-0810
file: binanceus-narrowing-background-sources-amendment-20261204-0810.md
amends:
  - backtests/2026-12-03-b07-_batch/test_plan-COMMON.md (sha256 49aca66bb29d98b852217a8d7d1429d9a2c91ecb7380d25ab07fe70393bb7c7f), line 10
  - backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md (sha256 1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c), line 14
  - backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md (sha256 c740c51fc8c164f1e6f88ab9d080f61d702b31b3e3b8790c96d154cc355fdd19), section 4 draft wording
  Those frozen files are NOT edited; this dated amendment adds to them and, where it conflicts, this file and the later Lead Brain items govern.
written: 2026-12-04 08:10 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (Lead Brain 8 AM MST check-in follow-up, after the 08:07 hold lift and the 08:08 item-16 clarification)
authority cited: decisions/2026-12-04-lead-brain-written-approvals.md sha256 1e807d002a0e62d69f6272951ffe882b8f209a38dd0d3c506612567b4a27bddc (verified 2026-12-04 08:08 MST; Lead Brain prefix 1e807d00…), items 8–16 (especially 14–16)
no code was changed for this amendment; hashed and logged before any code change that depends on it. Never edit this file; later changes are new dated amendments.
---
# Dated amendment: narrow COMMON line 10 and Kraken line 14 to GLOBAL Binance only; background-source rule (items 14–16)

Deadline for this filing was 2026-12-04 17:00 MST. Item 13 hold is lifted by item 14. This is the Backtester-facing narrowing that the COMMON 2348 amendment left as a draft only. It uses the item 16 wording, not the earlier "never used for verdicts" phrasing.

Items 8–16 of the cited approvals file are incorporated by reference. In brief: PatternPlus coverage-only (8); W2 primary (9); GeckoTerminal dropped (10); Bitstamp/Gemini/OKX US descriptive exception, Crypto.com/Deribit/data.binance.vision still off-limits (11); 2026-12-09 no-entry day until official FOMC time is logged (12); item 13 hold superseded (13–14); background-source rule as amended by item 16 (15–16).

## 1. COMMON line 10 (`test_plan-COMMON.md`)
The frozen line, "NO Binance price data of any kind (… no Binance/Binance.US klines)", is not edited. From this amendment it is read as:

> NO global Binance price data (no api.binance.com, no data.binance.vision or its S3 mirror, no Binance futures). Binance.US keyless public quotes, depth and klines may be logged forward, labelled "Binance.US", as BACKGROUND / descriptive context. They may inform a verdict only through a pre-registered spec that states exactly how, with Overseer review before use. They are never used for pass/fail costs (costs stay Kraken-primary) and never for trades.

## 2. Kraken-primary amendment line 14
The frozen line, "No Binance data is used anywhere.", is not edited. From this amendment it is read as:

> No global Binance data is used anywhere (no api.binance.com, no data.binance.vision or its S3 mirror, no Binance futures). Binance.US keyless data is not a pass/fail cost or fill source for the paper fleet (Kraken public books are). It may be logged as labelled BACKGROUND / descriptive context. It may inform a verdict only through a pre-registered spec that states exactly how, with Overseer review before use. Never used for trades.

## 3. F1 wording (same narrowing, not a silent edit of F1)
The F1 line that reads as a ban on Binance.US depth10 as "no Binance price data" is not edited in its frozen file. From this amendment it is read as: F1 uses Kraken and Coinbase L2 only for its registered thresholds. Binance.US depth10 may be logged, labelled "Binance.US", as background / descriptive context (item 14). It may inform a verdict only through a pre-registered spec that states exactly how, with Overseer review before use (item 16). F1's data, thresholds and window are otherwise unchanged. Spec (f) stays as already amended (descriptive only) until such a reviewed spec exists.

## 4. General background-data rule (items 15–16)
Any other free, keyless public source may be logged as labelled BACKGROUND / descriptive context, after a logged terms check. Skip any source whose terms or robots bar automated collection. Respect rate limits. Deribit and global Binance (including data.binance.vision) stay off-limits.
Background sources (including Binance.US) MAY inform a verdict only through a pre-registered spec that states exactly how, with Overseer review before use. They are never used for pass/fail costs (costs stay Kraken-primary) and never for trades. Default remains descriptive context.

## 5. daily_pull.py (not edited)
`scripts/daily-pulls/daily_pull.py` still fetches Binance.US klines (`fetch_binanceus`, stored as `binanceus-klines.json`). This amendment does not change that script. Under items 14–16 that stored series may be kept as labelled Binance.US background / descriptive context. It is not a pass/fail cost input and is not used for trades. It may inform a verdict only through a later pre-registered, Overseer-reviewed spec.

## 6. Costs (unchanged)
CEX pass/fail remains the Kraken-primary rule (about 1.60% RT or more; 2x hurdle at least 3.20% RT). "1.40%" is the legacy basis and is not used here. DEX cost remains max(measured all-in, 2% per side); an unmeasured component is null and makes a money verdict BLOCKED.

## Standing rules restated
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit.
- Unknown on a safety check is a veto in any operative use.
- No result can retire, shrink or release an active veto.
- Nothing is self-approved; the Overseers decide.
