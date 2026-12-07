#!/usr/bin/env python3
"""Cache official Kraken XBTUSD/ETHUSD/SOLUSD OHLC into ./data (no Binance)."""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SHARED_DIR = HERE.parent / "_shared"
OUT = SHARED_DIR / "kraken_ohlc"
sys.path.insert(0, str(SHARED_DIR))
import fetch_kraken_ohlc as fk
if __name__ == "__main__":
    sys.argv = [sys.argv[0], "--out", str(OUT)] + [a for a in sys.argv[1:] if a != "--out"]
    fk.main()
    dest = HERE / "data"
    dest.mkdir(exist_ok=True)
    for p in fk.PAIRS:
        for tf in fk.INTERVALS:
            src = OUT / f"{p}_{tf}.csv"
            shutil.copy2(src, dest / src.name)
    if (OUT / "fetch.log").exists():
        shutil.copy2(OUT / "fetch.log", dest / "fetch.log")
    print("copied to", dest)
