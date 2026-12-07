"""Append B&H, official-fee sensitivity, and V4 notes to results.md files. Rebuildable; idempotent markers."""
from __future__ import annotations
import json
from pathlib import Path
from datetime import datetime
ROOT = Path(__file__).resolve().parents[1]
BH = json.loads((ROOT / "benchmarks" / "bh_results.json").read_text())
FY = json.loads((ROOT / "five-year" / "results.json").read_text())
FA = json.loads((ROOT / "fee-aware" / "results.json").read_text())
LB = json.loads((ROOT / "results.json").read_text())
FEE = BH["cost"]["official_source"]
MARK_B, MARK_E = "<!-- BEGIN BH-FEE-V4 -->", "<!-- END BH-FEE-V4 -->"

def fmt(x, nd=2):
    if x is None: return "not measured"
    return f"{x:,.{nd}f}"

def md_cell(x, nd=2):
    if x is None: return "not measured"
    return f"{x:,.{nd}f}"

def bh_s(window, asset, row="pf"):
    s = BH["books"][window]["series"][asset][row]
    return None if s == "not measured" else s

def fy_cont(name, row, slice_="full_run"):
    return FY["strategies"][name]["rows"][row]["continuous_slices"][slice_]

def fy_fresh(name, row, key):
    return FY["strategies"][name]["rows"][row]["fresh_1000"][key]

def fa_head(name, row, key="headline_2026_rebased_1000"):
    return FA["variants"][name]["rows"][row][key]

def fa_full(name, row):
    return FA["variants"][name]["rows"][row]["continuous_from_dec1"]["full_run"]

def lb_head(strat, book, row="pf", key="headline_2026_rebased_1000"):
    return LB["strategies"][strat]["books"][book][row][key]

def lb_cont(strat, book, row="pf", key="full_run"):
    return LB["strategies"][strat]["books"][book][row]["continuous_from_dec1"][key]

def row4(label, s):
    if s is None: return f"| {label} | not measured | not measured | not measured | not measured |"
    return f"| {label} | {md_cell(s.get('net_usd'))} | {md_cell(s.get('equity_end'))} | {md_cell(s.get('max_dd_pct'))} | {md_cell(s.get('sharpe'), 4)} |"

HDR = "| line | net $ | end equity $ | max DD % | Sharpe |\n|---|---:|---:|---:|---:|"

def fee_line(label, pf, maker):
    # (b) taker both legs + spread = pf by construction
    if pf is None: return f"| {label} | not measured | not measured | not measured | (b) equals MAIN by construction |"
    a = maker["net_usd"] if maker else None
    return (f"| {label} | {md_cell(pf.get('net_usd'))} | "
            f"{'not measured' if a is None else md_cell(a)} | {md_cell(pf.get('net_usd'))} | "
            f"(b) equals MAIN by construction |")

def section_common_fee_preamble():
    src = FEE
    return [
        "## Official Kraken Pro fee note (sensitivity, not a pass/fail change)",
        "",
        f"Quoted from the official Kraken Pro fees page [{src['url']}]({src['url']}), fetched {src['fetched']} (local snapshot sha256 `{src['sha256']}`, file `lookback-2026/terms/kraken-pro-fees-2026-12-04-1225MST.html`). JSON-LD / page quote: {src['quote']}.",
        "",
        "The Owner’s actual fee tier is unknown and is not assumed. Pass/fail stays on the registered COST-RULE-2026-12-03-2326 row: max(2 × 0.80% taker + measured Kraken spread, 0.70% floor). The official base-tier taker (0.80%/side both legs) plus the same measured spread **equals that MAIN row by construction**. The official base-tier maker (0.40%/side both legs) plus the same spread is a **sensitivity only** (0.80% RT + spread; maker fills were not demonstrated, and stop exits would still be taker).",
        "",
        "| book | MAIN: 2326 / official taker both legs + spread, net $ | (a) official maker both legs + same spread, net $ | (b) official taker both legs + spread, net $ | note |",
        "|---|---:|---:|---:|---|",
    ]

def five_year_section():
    lines = [
        "## Buy-and-hold benchmarks (lump-sum; $1,000; Kraken taker MAIN)",
        "",
        "One buy at the OPEN of the first Coinbase 1h bar at or after the window start; one sell at the CLOSE of the last 1h bar that closes at or before window end. Basket is equal-weight BTC/ETH/SOL (1/3 each at the buy; no rebalancing). Same daily Sharpe method as the strategies (mean daily simple equity return / sample SD × √365, rf 0).",
        "",
        "SOL listing date is 2021-06-17. The five-year hourly file's first bar is 2021-11-14 17:00 MST (2021-11-15 00:00 UTC). The first bar actually used for the five-year window is 2022-01-01 00:00 MST for BTC (open 46,982.82), ETH (open 3,710.33) and SOL (open 172.42).",
        "",
        "### Five-year continuous (2022-01-01 00:00 MST to 2026-12-04 00:00 MST), pf taker MAIN, start $1,000",
        "", HDR,
    ]
    for name, lab in (("S1_combined", "S1 combined (continuous)"), ("S2_J1K1_stop2ATR", "S2 J1K1 + 2×ATR14 stop (continuous)"), ("V5_S2_biweekly", "V5 S2 biweekly (continuous)")):
        lines.append(row4(lab, fy_cont(name, "pf")))
    for a in ("BTC", "ETH", "SOL", "basket"):
        lines.append(row4(f"B&H {a}", bh_s("five_year", a)))
    lines += ["", "### 2026-only fresh $1,000 (2026-01-01 to 2026-12-04 00:00 MST), pf taker MAIN", "", HDR]
    for name, lab in (("S1_combined", "S1 combined (fresh 2026)"), ("S2_J1K1_stop2ATR", "S2 (fresh 2026)"), ("V5_S2_biweekly", "V5 (fresh 2026)")):
        lines.append(row4(lab, fy_fresh(name, "pf", "fresh_y2026")))
    for a in ("BTC", "ETH", "SOL", "basket"):
        lines.append(row4(f"B&H {a}", bh_s("y2026", a)))
    lines += ["", "### Per-year fresh $1,000, pf taker MAIN (net $)", "",
              "| line | 2022 | 2023 | 2024 | 2025 | 2026 |",
              "|---|---:|---:|---:|---:|---:|"]
    def yr_row(lab, getter):
        cells = [md_cell(getter(y)["net_usd"]) for y in ("2022", "2023", "2024", "2025", "2026")]
        return f"| {lab} | " + " | ".join(cells) + " |"
    for name, lab in (("S1_combined", "S1 combined"), ("S2_J1K1_stop2ATR", "S2"), ("V5_S2_biweekly", "V5")):
        lines.append(yr_row(lab, lambda y, n=name: fy_fresh(n, "pf", "fresh_y" + y)))
    for a in ("BTC", "ETH", "SOL", "basket"):
        lines.append(yr_row(f"B&H {a}", lambda y, a=a: bh_s("y" + y, a)))
    lines += ["", "### 70/30 fresh $1,000, pf taker MAIN", "", HDR]
    for name, lab in (("S1_combined", "S1"), ("S2_J1K1_stop2ATR", "S2"), ("V5_S2_biweekly", "V5")):
        lines.append(row4(lab + " block A (less-contaminated)", fy_fresh(name, "pf", "block_A_first70")))
        lines.append(row4(lab + " block B (CONTAMINATED holdout)", fy_fresh(name, "pf", "block_B_last30")))
    # B&H A/B may not be in bh_results (computed later in DCA run). Omit if absent.
    lines += ["", "Block B is contaminated for S1, S2 and the fee-aware variants (those rules were chosen after seeing 2025-12 to 2026-12). B&H has no selection step."]
    lines += ["", *section_common_fee_preamble()]
    def fee_rows_fy():
        out = []
        for name, lab in (("S1_combined", "S1 combined, five-year continuous"),
                          ("S2_J1K1_stop2ATR", "S2, five-year continuous"),
                          ("V5_S2_biweekly", "V5, five-year continuous")):
            out.append(fee_line(lab, fy_cont(name, "pf"), fy_cont(name, "maker")))
        for a in ("BTC", "ETH", "SOL", "basket"):
            out.append(fee_line(f"B&H {a}, five-year", bh_s("five_year", a, "pf"), bh_s("five_year", a, "maker")))
        return out
    lines += fee_rows_fy()
    lines += [
        "",
        "## V4 fee-cap investigation (five-year)",
        "",
        "V4 (S1 with a 0.1% of equity fee cap) ends at almost the same equity in every fresh $1,000 year of the five-year run: pf end equity 159.22 (2022), 158.99 (2023), 159.48 (2024), 159.37 (2025), 159.95 (2026); nets about −$841. The continuous five-year book also ends at 159.22 (net −840.78, 1,867 trades).",
        "",
        "This is the mechanical intersection of the 0.1% fee cap and the $10 minimum notional, not a code bug. Notional is capped at 0.001 × equity / round-trip, so the cap meets the $10 floor when equity ≈ 10 × RT / 0.001. With RT near 1.63%, that floor is about $163; the observed minimum equity_after in the continuous pf trade file is 159.217. The last trade of the continuous book is APT, 2022-11-27 17:00 MST, stop exit, equity 159.22; after that the book cannot open a new position. Each fresh year bleeds independently to the same floor. No code change was made and no amendment was filed (the rule is doing what the plan described).",
        "",
        "On the fee-aware (Dec 2025 onward) 2026-rebased book, V4 pf also ends at 159.95 (net −840.05), the same floor.",
    ]
    return "\n".join(lines)

def fee_aware_section():
    lines = [
        "## Buy-and-hold benchmarks (same window as this file; $1,000; pf taker MAIN)",
        "",
        "Compared with the fee-aware variants' 2026-rebased $1,000 book and with the Dec 2025–onward lump-sum B&H book. Continuous variant paths from 2025-12-01 are a different start and are not side-by-side with a Jan-1 B&H in the 2026 table.",
        "",
        "### Headline 2026, fresh $1,000 at 2026-01-01, pf taker MAIN",
        "", HDR,
    ]
    lines.append(row4("S1 combined (lookback, 2026 rebased)", lb_head("S1_trend_momentum", "combined")))
    lines.append(row4("S2 J1K1 + stop (lookback, 2026 rebased)", lb_head("S2_xs_momentum_J1K1", "long_stop2atr")))
    lines.append(row4("V5 S2 biweekly (2026 rebased)", fa_head("V5_S2_biweekly", "pf")))
    for a in ("BTC", "ETH", "SOL", "basket"):
        lines.append(row4(f"B&H {a} (2026 window)", bh_s("y2026", a)))
    lines += ["", "### Dec 2025 onward lump-sum B&H (2025-12-01 to 2026-12-04 00:00 MST)", "", HDR]
    for a in ("BTC", "ETH", "SOL", "basket"):
        lines.append(row4(f"B&H {a}", bh_s("dec2025_onward", a)))
    # V5 full-run continuous from Dec 1
    lines.append(row4("V5 continuous from 2025-12-01 (not a lump-sum)", fa_full("V5_S2_biweekly", "pf")))
    lines.append(row4("S1 combined continuous from 2025-12-01 (lookback)", lb_cont("S1_trend_momentum", "combined")))
    lines.append(row4("S2 continuous from 2025-12-01 (lookback)", lb_cont("S2_xs_momentum_J1K1", "long_stop2atr")))
    lines += ["", *section_common_fee_preamble()]
    lines.append(fee_line("V5, 2026 rebased $1,000", fa_head("V5_S2_biweekly", "pf"), fa_head("V5_S2_biweekly", "maker")))
    lines.append(fee_line("V5, continuous from 2025-12-01", fa_full("V5_S2_biweekly", "pf"), fa_full("V5_S2_biweekly", "maker")))
    # S1/S2 maker not measured on the lookback books
    lines.append(fee_line("S1 combined, 2026 rebased (lookback book has no maker row)", lb_head("S1_trend_momentum", "combined"), None))
    lines.append(fee_line("S2, 2026 rebased (lookback book has no maker row)", lb_head("S2_xs_momentum_J1K1", "long_stop2atr"), None))
    for a in ("BTC", "ETH", "SOL", "basket"):
        lines.append(fee_line(f"B&H {a}, 2026 window", bh_s("y2026", a, "pf"), bh_s("y2026", a, "maker")))
        lines.append(fee_line(f"B&H {a}, Dec 2025 onward", bh_s("dec2025_onward", a, "pf"), bh_s("dec2025_onward", a, "maker")))
    lines += ["", "S1 and S2 maker-both-legs nets on the Dec 2025 lookback books: not measured (those runs stored pf / pf2x / gross only). Five-year and fee-aware V-series have maker rows.",
              "",
              "## V4 fee-cap (this window)",
              "",
              "V4 2026-rebased pf ends at 159.95 (net −840.05), the same sizing-floor intersection described in the five-year V4 note. Not a code bug; no fix."]
    return "\n".join(lines)

def lookback_section():
    # same 2026 / dec tables, slightly shorter
    lines = [
        "## Buy-and-hold benchmarks (same windows; $1,000; pf taker MAIN)",
        "",
        "### Headline 2026, fresh $1,000 at 2026-01-01",
        "", HDR,
        row4("S1 combined (2026 rebased)", lb_head("S1_trend_momentum", "combined")),
        row4("S2 J1K1 + stop (2026 rebased)", lb_head("S2_xs_momentum_J1K1", "long_stop2atr")),
        row4("V5 S2 biweekly (fee-aware 2026 rebased)", fa_head("V5_S2_biweekly", "pf")),
    ]
    for a in ("BTC", "ETH", "SOL", "basket"):
        lines.append(row4(f"B&H {a}", bh_s("y2026", a)))
    lines += ["", "### Dec 2025 slice (continuous book, start $1,000 on 2025-12-01) vs Dec 2025-onward B&H", "", HDR]
    lines.append(row4("S1 combined, Dec 2025 slice of continuous book", lb_cont("S1_trend_momentum", "combined", key="dec2025")))
    lines.append(row4("S2, Dec 2025 slice of continuous book", lb_cont("S2_xs_momentum_J1K1", "long_stop2atr", key="dec2025")))
    for a in ("BTC", "ETH", "SOL", "basket"):
        lines.append(row4(f"B&H {a} (Dec 2025 onward, through 2026-12-04)", bh_s("dec2025_onward", a)))
    lines += ["", "The Dec 2025 strategy lines are one month of a book that continues into 2026; the B&H Dec 2025-onward lines are a lump-sum held through the whole remaining window. They are not the same holding period.",
              "", *section_common_fee_preamble()]
    lines.append(fee_line("S1 combined, 2026 rebased (no maker row in this book)", lb_head("S1_trend_momentum", "combined"), None))
    lines.append(fee_line("S2, 2026 rebased (no maker row in this book)", lb_head("S2_xs_momentum_J1K1", "long_stop2atr"), None))
    lines.append(fee_line("V5, 2026 rebased", fa_head("V5_S2_biweekly", "pf"), fa_head("V5_S2_biweekly", "maker")))
    for a in ("BTC", "ETH", "SOL", "basket"):
        lines.append(fee_line(f"B&H {a}, 2026", bh_s("y2026", a, "pf"), bh_s("y2026", a, "maker")))
    lines += ["", "See five-year/results.md for the V4 floor investigation (real, not a bug)."]
    return "\n".join(lines)

def upsert(path: Path, body: str):
    text = path.read_text()
    block = f"{MARK_B}\n{body}\n{MARK_E}\n"
    if MARK_B in text and MARK_E in text:
        pre, rest = text.split(MARK_B, 1)
        _, post = rest.split(MARK_E, 1)
        text = pre + block + post.lstrip("\n")
    else:
        # insert before ## Charts if present, else append
        if "\n## Charts\n" in text:
            a, b = text.split("\n## Charts\n", 1)
            text = a + "\n" + block + "\n## Charts\n" + b
        else:
            text = text.rstrip() + "\n\n" + block
    path.write_text(text)
    print("updated", path)

def main():
    upsert(ROOT / "five-year" / "results.md", five_year_section())
    upsert(ROOT / "fee-aware" / "results.md", fee_aware_section())
    upsert(ROOT / "results.md", lookback_section())

if __name__ == "__main__":
    main()
