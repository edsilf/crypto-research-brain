#!/usr/bin/env python3
"""Atomic checkpoint-and-resume helper for long backtests and stress tests (v1.1 template).

Modeled on the OPTC g3 and Batch 4 checkpoint designs:
- Writes checkpoints atomically via temp file + os.replace() (never half-written JSON).
- Derives per-item random seeds deterministically from (master_seed, item_id), so a
  resumed run produces bit-exact identical results to an uninterrupted run.
- Skips already-completed items on restart and writes progress every N items or T seconds.

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
"""
import hashlib
import json
import os
import time
from pathlib import Path
from typing import Any, Callable


def item_seed(master_seed: int, item_id: str) -> int:
    """Deterministic 64-bit integer seed for one work item."""
    h = hashlib.sha256(f"{master_seed}:{item_id}".encode("utf-8")).digest()
    return int.from_bytes(h[:8], "big")


def atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".tmp.{os.getpid()}")
    tmp.write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def load_checkpoint(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"completed": {}, "meta": {}}
    return json.loads(path.read_text(encoding="utf-8"))


def run_with_checkpoint(
    items: list[str],
    worker: Callable[[str, int], Any],
    checkpoint_path: Path,
    master_seed: int = 20261231,
    save_every_n: int = 1,
    save_every_seconds: float = 600.0,
    stop_after_n: int | None = None,
) -> dict[str, Any]:
    """Run worker(item_id, seed) over items with atomic checkpointing and resume.

    stop_after_n is for testing simulated mid-run crashes.
    """
    state = load_checkpoint(checkpoint_path)
    completed: dict[str, Any] = state.setdefault("completed", {})
    last_save = time.monotonic()
    ran_this_call = 0

    for item_id in items:
        if item_id in completed:
            continue
        seed = item_seed(master_seed, item_id)
        completed[item_id] = worker(item_id, seed)
        ran_this_call += 1

        now = time.monotonic()
        if (ran_this_call % save_every_n == 0) or (now - last_save >= save_every_seconds):
            state["meta"] = {
                "master_seed": master_seed,
                "completed_count": len(completed),
                "total_items": len(items),
            }
            atomic_write_json(checkpoint_path, state)
            last_save = now

        if stop_after_n is not None and ran_this_call >= stop_after_n:
            break

    state["meta"] = {
        "master_seed": master_seed,
        "completed_count": len(completed),
        "total_items": len(items),
    }
    atomic_write_json(checkpoint_path, state)
    return completed
