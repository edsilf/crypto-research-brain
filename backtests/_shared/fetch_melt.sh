#!/usr/bin/env bash
# Fetch the public MELT dataset (git-disl/MELT, CC BY-NC 4.0, non-commercial research use).
# Run from backtests/ : bash _shared/fetch_melt.sh   (idempotent; ~4.3 GB download, ~15 GB unzipped)
set -e
B=$(cd "$(dirname "$0")/.." && pwd)
G=$B/2026-12-03-rug-deployer-graveyard/data; N=$B/2026-12-03-launch-bundle-screen/data
mkdir -p $G $N
R=https://raw.githubusercontent.com/git-disl/MELT/master/data
for f in label/label.csv memecoin/memecoin_list.jsonl memecoin/metadata.jsonl feat/sol_hourly.txt; do [ -f $G/$(basename $f) ] || curl -sfL -o $G/$(basename $f) $R/$f; done
D=https://drive.usercontent.google.com/download
[ -f $N/bundle.zip ] || curl -sfL -o $N/bundle.zip "$D?id=1TdSNm6afU39lW6nk7FnM24gQyOReJy1R&export=download&confirm=t"
[ -d $N/bundle ] || (cd $N && unzip -q -o bundle.zip 'bundle/*')
[ -f $G/pre_migration_tx.zip ] || curl -sfL -o $G/pre_migration_tx.zip "$D?id=1rqzkaVoc1FG8XRp-hBxECjiG_PxAn5Cp&export=download&confirm=t"
[ -d $G/pre_migration_tx ] || (cd $G && unzip -q -o pre_migration_tx.zip 'pre_migration_tx/*')
[ -f $B/_shared/token_table.parquet ] || $B/.venv/bin/python $B/_shared/melt_parse.py $G/pre_migration_tx $N/bundle $B/_shared/token_table.parquet 5
