#!/usr/bin/env python3
"""Look up crypto research methods from methods-catalog.csv.

Usage:
  python3 ops/methods_lookup.py winter
  python3 ops/methods_lookup.py M-0082
  python3 ops/methods_lookup.py --status queued
  python3 ops/methods_lookup.py --status running pulse
  python3 ops/methods_lookup.py --id M-0001
  python3 ops/methods_lookup.py --id M-0043 --results   # also prints the "Results at a glance" block

Every match ends with the path of its method file (methods/<ID>-<slug>.md), which holds
the results at a glance and the dated Research trail of every related file.

Search is case-insensitive and matches ID, name, aliases, category,
description, source, status, outcome, and file paths. Multiple keywords
are AND-ed. --status and --id can be combined with keywords.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

FIELDS = [
    "id", "name", "aliases", "category", "description", "source_idea",
    "suggested_by", "date_locked", "date_run", "status", "outcome",
    "power_label", "prereg_path", "results_path", "charts_path",
    "method_file", "trail_count",
]

# Default catalog lives beside the brain root (parent of ops/).
BRAIN_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CSV = BRAIN_ROOT / "methods-catalog.csv"

LABELS = {
    "id": "ID",
    "name": "Name",
    "aliases": "Aliases",
    "category": "Category",
    "description": "Description",
    "source_idea": "Source idea",
    "suggested_by": "Suggested by",
    "date_locked": "Date locked",
    "date_run": "Date run",
    "status": "Status",
    "outcome": "Outcome",
    "power_label": "Power label",
    "prereg_path": "PREREG / plan",
    "results_path": "Results",
    "charts_path": "Charts",
    "method_file": "Method file (results + research trail)",
    "trail_count": "Files in research trail",
}


def load_rows(path: Path) -> list[dict]:
    if not path.is_file():
        sys.exit(f"methods_lookup: catalog not found: {path}")
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def haystack(row: dict) -> str:
    return " ".join(str(row.get(k, "") or "") for k in FIELDS).lower()


def matches(row: dict, keywords: list[str], status: str | None, id_: str | None) -> bool:
    if id_:
        if row.get("id", "").strip().lower() != id_.strip().lower():
            return False
    if status:
        if row.get("status", "").strip().lower() != status.strip().lower():
            return False
    if keywords:
        h = haystack(row)
        for kw in keywords:
            if kw.lower() not in h:
                return False
    return True


def format_entry(row: dict) -> str:
    lines = [f"{row.get('id', '')}  {row.get('name', '')}  [{row.get('status', '')}]"]
    for key in FIELDS:
        if key == "id":
            continue
        val = (row.get(key) or "").strip()
        if not val:
            continue
        if key == "method_file":
            val = str(BRAIN_ROOT / val)
        lines.append(f"  {LABELS.get(key, key)}: {val}")
    return "\n".join(lines)


def results_block(row: dict) -> str:
    """The 'Results at a glance' section (up to the Research trail) of the method file."""
    mf = BRAIN_ROOT / (row.get("method_file") or "")
    if not mf.is_file():
        return "  (method file not found)"
    txt = mf.read_text(errors="replace")
    a = txt.find("## Results at a glance")
    b = txt.find("## Research trail")
    return txt[a:b if b > a else None].rstrip() if a >= 0 else "  (no results block)"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Search the crypto methods catalog by keyword, ID, or status."
    )
    p.add_argument("keywords", nargs="*", help="AND-ed search terms (name, alias, ID, outcome, paths, …)")
    p.add_argument("--status", help="Exact status: tested, running, queued, 'forward paper', 'descriptive only'")
    p.add_argument("--id", dest="entry_id", help="Exact catalog ID, e.g. M-0001")
    p.add_argument("--csv", dest="csv_path", default=str(DEFAULT_CSV), help="Path to methods-catalog.csv")
    p.add_argument("--ids-only", action="store_true", help="Print only matching IDs")
    p.add_argument("--results", action="store_true", help="Also print each match's 'Results at a glance' block from its method file")
    args = p.parse_args(argv)

    if not args.keywords and not args.status and not args.entry_id:
        p.print_help()
        return 2

    rows = load_rows(Path(args.csv_path))
    hits = [r for r in rows if matches(r, args.keywords, args.status, args.entry_id)]

    if not hits:
        print("No matching methods.")
        return 1

    if args.ids_only:
        for r in hits:
            print(r.get("id", ""))
        return 0

    print(f"{len(hits)} match{'es' if len(hits) != 1 else ''} (of {len(rows)} methods)\n")
    out = []
    for r in hits:
        e = format_entry(r)
        if args.results:
            e += "\n\n" + results_block(r)
        out.append(e)
    print("\n\n".join(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
