"""PHI-DESIGNS data snapshot. Copies the hashed, logged round-2 ten-year snapshot (round2-2026-12/data-snapshot-10y, MANIFEST-10y.tsv sha 4fdab7a7...,
built from raw/history10y Coinbase Exchange public candles with the Amendment-5 suspension rule, truncated at END_EXCL 2026-12-04 07:00 UTC)
into ./data-snapshot/ and verifies every copied file against MANIFEST-10y.tsv. Also reports whether each raw/history10y source file still has the
source_sha256 recorded in MANIFEST-10y (the raw set extends daily, so a mismatch only means the raw file grew; the snapshot is frozen).
COPY + HASH ONLY: reads no price into any signal, return or statistic. Read-only on the round-2 folder."""
import hashlib, shutil, sys, json
from pathlib import Path
import pandas as pd
BASE = Path(__file__).resolve().parent.parent
SRC = BASE.parent / "round2-2026-12" / "data-snapshot-10y"; RAW = Path("<brain-root>/raw/history10y"); OUT = BASE / "data-snapshot"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
if any(OUT.glob("1h/*.parquet")): sys.exit("data-snapshot already populated; refusing to overwrite")
man = pd.read_csv(SRC / "MANIFEST-10y.tsv", sep="\t"); bad = []; raw_same = 0; raw_diff = []
for r in man.itertuples():
    (OUT / r.tf).mkdir(parents=True, exist_ok=True); dst = OUT / r.file
    shutil.copy2(SRC / r.file, dst)
    if sha(dst) != r.sha256: bad.append(r.file)
    rp = RAW / r.tf / f"{r.coin}.parquet"
    if rp.exists() and sha(rp) == r.source_sha256: raw_same += 1
    else: raw_diff.append(f"{r.tf}/{r.coin}")
for f in ("MANIFEST-10y.tsv", "AUX-MANIFEST-10y.tsv"): shutil.copy2(SRC / f, OUT / f)
(OUT / "aux").mkdir(exist_ok=True)
for p in (SRC / "aux").iterdir():
    if p.is_file(): shutil.copy2(p, OUT / "aux" / p.name)
summary = dict(files=len(man), copied_sha_mismatch=bad, manifest10y_sha=sha(OUT / "MANIFEST-10y.tsv"), aux_manifest_sha=sha(OUT / "AUX-MANIFEST-10y.tsv"),
               raw_source_unchanged=raw_same, raw_source_changed_since_snapshot=raw_diff,
               spread_csv_sha=sha(OUT / "aux" / "kraken_touch_spread_2026-12-03.csv"), coin_start_dates_sha=sha(OUT / "aux" / "coin-start-dates.csv"))
json.dump(summary, open(OUT / "SNAPSHOT-COPY-CHECK.json", "w"), indent=1)
print(json.dumps(summary, indent=1))
if bad: sys.exit("COPY VERIFY FAILED")
