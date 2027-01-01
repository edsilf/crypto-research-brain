"""Fail-closed loader for Block A research. No option to change the cutoff."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
BASE = Path(__file__).resolve().parents[2]
CUTOFF = 1704067200  # 2024-01-01 00:00:00 UTC


class BlockABoundaryError(RuntimeError):
    pass


def validate_frame(df):
    import pandas as pd
    if "ts" not in df.columns:
        raise BlockABoundaryError("Missing ts column")
    if not pd.api.types.is_integer_dtype(df["ts"]):
        raise BlockABoundaryError("ts must be integer Unix seconds")
    if df["ts"].isna().any():
        raise BlockABoundaryError("Missing timestamp")
    if (df["ts"] >= CUTOFF).any() or (df["ts"] < 0).any():
        raise BlockABoundaryError("Data outside the permitted pre-2024 range")
    if not df["ts"].is_monotonic_increasing or df["ts"].duplicated().any():
        raise BlockABoundaryError("Timestamps must be unique and increasing")
    return df


def read_checked(path, expected_sha256):
    import io
    import pandas as pd
    import pyarrow as pa
    import pyarrow.parquet as pq

    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != expected_sha256:
        raise BlockABoundaryError("File checksum does not match the approved Block A copy")
    pf = pq.ParquetFile(io.BytesIO(data))
    schema = pf.schema_arrow
    if "ts" not in schema.names or not pa.types.is_integer(schema.field("ts").type):
        raise BlockABoundaryError("Missing integer ts column")
    idx = schema.names.index("ts")
    # Check metadata before decoding any price columns.
    for i in range(pf.metadata.num_row_groups):
        if pf.metadata.row_group(i).num_rows == 0:
            continue
        stats = pf.metadata.row_group(i).column(idx).statistics
        if stats is None or not stats.has_min_max:
            raise BlockABoundaryError("Missing timestamp statistics")
        if stats.max >= CUTOFF or stats.min < 0:
            raise BlockABoundaryError("File contains data outside the permitted pre-2024 range")
    return validate_frame(pf.read().to_pandas())


def load_block_a(coin, interval="1d", corrected=True):
    """Load one approved coin. interval is '1d' or '1h'."""
    if not isinstance(coin, str) or not re.fullmatch(r"[A-Z0-9]+", coin):
        raise BlockABoundaryError("Invalid coin")
    if interval not in ("1d", "1h"):
        raise BlockABoundaryError("Invalid interval")
    if not isinstance(corrected, bool):
        raise BlockABoundaryError("corrected must be a boolean")
    kind = "corrected" if corrected else "original"
    key = f"{kind}/{interval}/{coin}"
    index = json.loads((ROOT / "approved-files.json").read_text())
    if key not in index:
        raise BlockABoundaryError(f"No approved Block A file for {key}")
    entry = index[key]
    path = (BASE / entry["path"]).resolve()
    allowed = (BASE / "backtests/2026-12-27-corrected-prices-retest-earlier-block-a/views" / kind / "history10y" / interval).resolve()
    if path.parent != allowed:
        raise BlockABoundaryError("Path is outside the approved Block A directory")
    return read_checked(path, entry["sha256"])
