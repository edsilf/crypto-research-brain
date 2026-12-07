"""Amendment 4 sec 4: build data-snapshot-10y from raw/history10y. Verifies the source MANIFEST.sha256, removes SUSPENSIONS (>=24 consecutive placeholder 1h bars, >=2 consecutive placeholder 1d bars),
truncates at END_EXCL (bar close <= 1796367600 = 2026-12-04 07:00 UTC), writes MANIFEST-10y.tsv. Copies aux files. Reads prices only to copy them: no signal, no return."""
import hashlib, shutil, subprocess, sys
from pathlib import Path
import numpy as np, pandas as pd
SRC = Path("<brain-root>/raw/history10y"); BASE = Path(__file__).resolve().parent.parent; OUT = BASE / "data-snapshot-10y"
END_EXCL = 1796367600; BAR = {"1h": 3600, "1d": 86400}; MIN_RUN = {"1h": 24, "1d": 2}
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
iso = lambda t: pd.Timestamp(int(t), unit="s", tz="UTC").strftime("%Y-%m-%d %H:%M")
r = subprocess.run(["sha256sum", "-c", "MANIFEST.sha256"], cwd=SRC, capture_output=True, text=True)
bad = [l for l in r.stdout.splitlines() if not l.endswith(": OK")]
if r.returncode != 0 or bad: sys.exit(f"source manifest check FAILED: {bad[:5]} {r.stderr[:300]}")
print("source MANIFEST.sha256 verified:", len(r.stdout.splitlines()), "files OK")
if OUT.exists(): sys.exit("data-snapshot-10y already exists; refusing to overwrite")
rows = []; susp = []
for tf in ("1h", "1d"):
    (OUT / tf).mkdir(parents=True)
    for p in sorted((SRC / tf).glob("*.parquet")):
        d = pd.read_parquet(p).sort_values("ts").drop_duplicates("ts").reset_index(drop=True)
        m = d.placeholder.values.astype(bool); drop = np.zeros(len(d), bool); i = 0
        while i < len(d):
            if m[i]:
                j = i
                while j < len(d) and m[j]: j += 1
                if j - i >= MIN_RUN[tf]: drop[i:j] = True; susp.append(dict(coin=p.stem, tf=tf, from_utc=iso(d.ts[i]), to_utc=iso(d.ts[j - 1]), bars=j - i))
                i = j
            else: i += 1
        n_src = len(d); d = d[~drop]; n_after_susp = len(d)
        d = d[d.ts + BAR[tf] <= END_EXCL].reset_index(drop=True)
        q = OUT / tf / p.name; d.to_parquet(q, index=False)
        rows.append(dict(tf=tf, coin=p.stem, file=f"{tf}/{p.name}", sha256=sha(q), source_sha256=sha(p), rows=len(d), source_rows=n_src, suspension_bars_removed=int(drop.sum()),
                         truncated_after_end=n_after_susp - len(d), placeholder_bars_kept=int(d.placeholder.sum()), first_bar_utc=iso(d.ts.min()), last_bar_utc=iso(d.ts.max()),
                         gaps_in_series=int((np.diff(d.ts.values) != BAR[tf]).sum())))
aux = OUT / "aux"; aux.mkdir()
for f in ("coin-start-dates.csv", "DATA-SOURCES.md", "MANIFEST.sha256", "crosscheck.csv", "gaps.csv"): shutil.copy2(SRC / f, aux / f)
for f in ("<brain-root>/backtests/lookback-2026/lookback.py", "<brain-root>/backtests/lookback-2026/fetch_data.py", "<brain-root>/backtests/paper-fleet/data/kraken_touch_spread_2026-12-03.csv"): shutil.copy2(f, aux / Path(f).name)
pd.DataFrame(susp).to_csv(aux / "suspensions-removed.csv", index=False)
man = pd.DataFrame(rows); man.to_csv(OUT / "MANIFEST-10y.tsv", sep="\t", index=False)
am = pd.DataFrame([dict(file=f"aux/{q.name}", sha256=sha(q)) for q in sorted(aux.iterdir())]); am.to_csv(OUT / "AUX-MANIFEST-10y.tsv", sep="\t", index=False)
print(man.groupby("tf")[["rows", "suspension_bars_removed", "truncated_after_end", "placeholder_bars_kept", "gaps_in_series"]].sum())
print("suspension runs removed:", len(susp)); print(pd.DataFrame(susp).to_string())
# cross-check against the lookback ten-year engine view (same rule), truncated the same way
V = Path("<brain-root>/backtests/lookback-2026/ten-year/data"); diff = 0
for tf in ("1h", "1d"):
    for p in sorted((OUT / tf).glob("*.parquet")):
        a = pd.read_parquet(p); b = pd.read_parquet(V / tf / p.name); b = b[b.ts + BAR[tf] <= END_EXCL].reset_index(drop=True)
        if not (len(a) == len(b) and (a.ts.values == b.ts.values).all() and np.allclose(a[["o", "h", "l", "c", "v"]].values, b[["o", "h", "l", "c", "v"]].values, rtol=0, atol=0)): diff += 1; print("differs from lookback view:", tf, p.stem)
print("files differing from lookback ten-year engine view (after the same truncation):", diff)
