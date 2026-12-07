# F6 source note (Backup Crypto Researcher, 2026-12-03)

- **Title:** Extreme Perpetual Futures Funding and Subsequent Bitcoin Returns: Intraday Evidence from Binance
- **Authors:** Hamza Memon (PhD scholar, Swarrnim Startup and Innovation University), Dr. Karishma Anklesaria-Dalal (GLS University), Dr. Rupam Rajivkumaar Mishra (Swarrnim University)
- **Venue/date:** Advanced International Journal of Multidisciplinary Research (AIJMR), Vol 4 Issue 4, July-August 2026; landing page says "Published On 2026-08-29"; DOI 10.62127/aijmr.2026.v04i04.1493
- **URL:** landing https://www.aijmr.com/research-paper.php?id=1493 ; PDF https://www.aijmr.com/papers/2026/4/1493.pdf (link found in the landing-page HTML)
- **How obtained:** `curl` with a browser user-agent: landing page 200, then the PDF link from its HTML, 200 `application/pdf`, 404,408 bytes, 14 pages. Text via `pdftotext -layout`. No paywall or block.
- **Files:** `2026-12-03-backup-F6-memon-aijmr-1493.pdf`, `.txt` (pdftotext), `.pages.txt` (same text with `=== PDF PAGE n ===` markers; printed page numbers equal PDF page numbers), `2026-12-03-backup-F6-aijmr-landing-page.html`

## Key figures (page = PDF/printed page)
- Data (p.5-6, Table 1 p.6): Binance USD-M BTCUSDT funding, first usable obs 2019-09-10 08:00 UTC to 2026-08-10 16:00 UTC; 7,580 raw obs; 7,555 aligned; 7,255 analysis obs after warm-up (180-day window and at least 300 prior obs); **867 extreme-negative, 5,739 middle, 649 extreme-positive events**. Spot = Binance BTCUSDT at 15-min bars. (p.5)
- Event rule (p.6, eq. 1): mid-rank percentile of the current rate among funding obs from the preceding 180 days only; extreme negative at or below 0.10, extreme positive at or above 0.90. Entry price is spot at the settlement timestamp (eq. 2, p.6).
- Extreme-negative mean returns (Table 2, p.8-9): 15m -0.014%, 1h +0.019%, 4h +0.054%, 8h +0.133%, **24h +0.506%** (median +0.219%, 55.13% positive; t p<0.001 (text: 0.000023), Wilcoxon p=0.000103, binomial p=0.002781; FDR-adjusted ~0.000226 / 0.001025 / 0.027814) (p.8). 8h Wilcoxon p=0.0359 does not survive FDR (p.8).
- Extreme-positive (p.8-9): 15m +0.040% (53.00% positive), 1h +0.043%, 4h -0.052%, 8h -0.002%, 24h +0.094% (49.77% positive, t p=0.4627).
- Neg vs pos at 24h (Table 3, p.10): 0.506% vs 0.094%, Welch p=0.0185 (FDR 0.0463), Mann-Whitney p=0.0309 (FDR 0.1545, not significant).
- HAC regression (Table 4, p.10): extreme-negative dummy at 24h = **+0.491 pp** (HAC p=0.00155, table 0.0015), positive dummy +0.079 (p=0.647), pre-settlement 4h return coefficient -0.060 (p=0.183).
- Non-overlap robustness (sec 3.6 p.7; Table 5 p.11): keep every third settlement, three phases. Extreme-negative 24h means: Phase 0 +0.516% (N=278, t p=0.0114), Phase 1 +0.406% (N=306, p=0.0379; Wilcoxon p=0.0901), Phase 2 +0.604% (N=283, p=0.0066). N sums to 867. Extreme-positive not significant in any phase. Between-tail Welch p = 0.418 / 0.170 / 0.044 (p.11).
- Costs: not modelled. p.12: "the study does not model transaction costs, entry timing, leverage, liquidations or execution slippage and therefore does not establish a profitable trading strategy."
- Limitations (p.13): single instrument and venue (Binance BTCUSDT), no open interest/liquidation/basis/order-flow controls, predictive association only.
