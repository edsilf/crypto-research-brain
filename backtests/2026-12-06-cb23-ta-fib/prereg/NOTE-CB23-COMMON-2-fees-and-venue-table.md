# NOTE 2 to the CB-23 results specs: before-fee and after-fee results, and a five-venue cost table

Written 2026-12-06 16:30 MST (America/Denver) by Crypto Backtester, before any run. Applies to the results spec (section 9) of PREREG-CB23-COMMON (sha256 d9710fe8afda4bffa450c1b40437d28eb8dce4901bc9271fa9b9d55d9d304df6) and through it to every rule file: PREREG-TL df5f67866b5c, PREREG-CH 9d2ddd5c7615, PREREG-WT 8fbf342be921, PREREG-DOW 81e41bdef7a9, PREREG-VR fc01231742e3, PREREG-FIB af5d85676aab. Source: The Owner's rule relayed by the dispatching agent at 16:25 MST ("show before-fee and after-fee results, plus a venue table ranking the five cheapest venues; published fee schedules with tier and date; the same trade log for each venue; venues the Owner can use from the Owner's jurisdiction first"). It adds report rows only. No rule, grid, gate, cost rule, window or split changes; pass/fail stays the Kraken-primary row.

## A. Before-fee and after-fee
Every results table that shows a net figure (per coin, pooled, Block A, Block B, per regime, the what-if table) also shows the same figure before fees (cost 0, same fills). Order of columns: before fees, after fees (Kraken-primary pass/fail), after fees at 2x.

## B. Venue table (descriptive; never pass/fail)
- Same per-trade log as the primary (same fills and exits), re-costed per venue: per side = the venue's published taker fee at the entry tier (all CB-23 fills are market or stop fills; FIB limit entries also get a maker-entry column), plus the team's measured top-of-book touch for that venue where one exists (references/2026-12-03-venue-alternatives.md, sha256 at this note given in the PREREG-LOG row); otherwise fee only, labelled LOWER BOUND.
- Candidate venues and their published schedules as already filed by the team (tier and fetch date):
  | venue | tier | maker / taker | page and fetch date | jurisdiction status (team file) |
  |---|---|---|---|---|
  | Kraken Pro | Tier 1 ($0-2.5K 30-day) | 0.40% / 0.80% | kraken.com/pro/fees, 2026-12-04 23:28 MST | OFFICIAL |
  | OKX US | Regular | 0.20% / 0.35% (BTC, ETH, SOL) | venue-alternatives file, 2026-12-03 | official by exclusion |
  | Gemini (ActiveTrader) | entry | 0.60% / 1.20% | venue-alternatives file, 2026-12-03 | OFFICIAL |
  | Coinbase Advanced | Intro ($0-10K) | 0.50% / 0.90% | coinbase.com/advanced-vip, 2026-12-04 23:28 MST | not officially confirmed (venue status per owner) |
  | Bitstamp (by Robinhood) | under $10K 30-day | 0.30% / 0.40% | venue-alternatives file, 2026-12-03 23:43 MST | UNVERIFIED |
  Binance.US Advanced (0% / 0.02%, binance.us/fees, 2026-12-04 23:30 MST) is shown only as a footnote row: team rule (the Owner, Dec 5, 2026) makes Binance data-only, never a trading venue.
- At run time each schedule page is re-read (free fetch, no Firecrawl); the tier and the fetch date and time (MST) are written in the table; a changed fee is used and the change is stated. A page that cannot be read keeps the filed figure, labelled "filed figure, not re-read".
- Ranking: venues with OFFICIAL or official-by-exclusion jurisdiction status first, then the others; inside each group, by after-fee pooled result on the trade log (higher first, i.e. cheapest first). The table shows the top five with: venue, tier, fees, fetch date, jurisdiction status, round-trip cost, pooled net per trade, total return, $1,000 end value (10-year what-if start), and the gate-free difference from the Kraken-primary row.
- Labels: "venue table, descriptive; Kraken-primary remains pass/fail".
