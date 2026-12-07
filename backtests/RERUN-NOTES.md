# Rerun notes (Backtester folders of 2026-12-03)
Each test folder has `run.sh` (one command; fetches missing data, reruns, rewrites results.md/results.json, appends LEDGER.md). Shared: `_shared/` (MELT parser, stats, cost model). Refresh costs first: `.venv/bin/python _shared/measure_costs.py 20` (live Kraken/Coinbase books → `_shared/cost_model.json`).
- pulse-veto-baseline: `START=2026-11-19 END=2026-12-02 bash run.sh`
- pulse-lengthening-gaps-fading: `bash run.sh` (Leg A Kraken, Leg B MELT pre-migration, Leg C locked spec-7 MELT)
- pulse-majors-clockwork-hawkes: `bash run.sh`
- pulse-jittered-bot-sim: `bash run.sh`
- pulse-fresh-token-auc-unique-buyers: `bash run.sh`
- rug-deployer-graveyard, launch-bundle-screen, clean-creator-history: `bash run.sh`
- throwaway-funding-chain-veto: `bash run.sh [target_devs] [time_cap_s]` (Solana public RPC, resumable)
- pump-pattern-veto-coinbase: `bash run.sh`
Pre-registration: every plan/amendment is hashed in `PREREG-LOG.md`; plan files are read-only.
