#!/usr/bin/env python3
"""Generic 2-minute box watchdog (v1.1 template).

Checks MemAvailable (never raw MemFree, avoiding false alarms from Linux cache reclaim)
and verifies configured background targets in targets.tsv.

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
"""
import argparse
import os
import subprocess
from pathlib import Path


def read_mem_available_mb(meminfo_path: Path = Path("/proc/meminfo")) -> float:
    """Parse MemAvailable in MiB from /proc/meminfo."""
    text = meminfo_path.read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.startswith("MemAvailable:"):
            parts = line.split()
            return int(parts[1]) / 1024.0
    raise RuntimeError("MemAvailable not found in meminfo")


def check_targets(targets_tsv: Path, dry_run: bool = False) -> list[str]:
    if not targets_tsv.exists():
        return []
    results = []
    for raw in targets_tsv.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        name, match, start_cmd = line.split("\t", 2)
        up = subprocess.run(["pgrep", "-f", match], capture_output=True).returncode == 0
        if up:
            results.append(f"{name}:up")
        elif dry_run:
            results.append(f"{name}:down(dry-run)")
        else:
            subprocess.Popen(
                start_cmd,
                shell=True,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                close_fds=True,
                start_new_session=True,
            )
            results.append(f"{name}:restarted")
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description="Generic box watchdog")
    ap.add_argument("--targets", default="./ops/reliability/targets.tsv")
    ap.add_argument("--min-mem-mb", type=float, default=1024.0)
    ap.add_argument("--meminfo", default="/proc/meminfo")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    avail_mb = read_mem_available_mb(Path(args.meminfo))
    mem_status = "OK" if avail_mb >= args.min_mem_mb else "LOW_MEMORY"
    target_results = check_targets(Path(args.targets), dry_run=args.dry_run)
    print(f"MemAvailable={avail_mb:.1f}MB ({mem_status}) targets={target_results}")
    return 0 if mem_status == "OK" else 2


if __name__ == "__main__":
    raise SystemExit(main())
