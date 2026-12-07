#!/usr/bin/env bash
cd "$(dirname "$0")"
for d in 2026-12-02 2026-12-01 2026-11-30 2026-11-29 2026-11-26 2026-11-25 2026-11-24 2026-11-23 2026-11-22 2026-11-21 2026-11-20; do ../.venv/bin/python fetch_kraken_trades.py XBTUSD $d $d; done
