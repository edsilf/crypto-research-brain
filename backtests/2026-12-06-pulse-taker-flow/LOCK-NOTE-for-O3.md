# LOCK note for Overseer 3: pulse-taker-flow v2 runner (written 2026-12-06, before the CODE LOCK row; this version supersedes the 15:27 MST lock, whose hashes went stale when taker_flow.py gained the what-if section; no train or holdout ran in between)
Label on every result: 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY. RISK-RULE-NON-COMPLIANT SCREEN (no stop, no sizing, no R:R). BACKTEST ONLY; nothing trades, shorts or opens futures.
PREREG prefix b4bfa571ab3b (file sha256 b4bfa571ab3b5640b450b3d3014c275eb646deb3567e885c2eb2e902e2b1dfbd). O3 review sha prefix b68f65ab74fa0d83. Run: `bash run.sh selftest|train|holdout`; run.sh calls ops/pretrain_clean.py first.

## What is locked (code/ + run.sh; mode 444; list in CODE-HASHES)
    f5f314643b3e563f3294c9a095244a7ab091370d061e567284d7e5589ee10f77  code/guard.py
    027676c33b85f6c0372ab2be31c37ac045d2de9233d2193775c046671a9ebbc8  code/taker_flow.py
    33741a47703cb81f7450b9626d0d73767a7977dcb939cf2526fbb78b0fe7d1d9  code/taker_cost.py
    c9e73245f0a1be88e564d202694e6e70c7c9e02cd48ab949d32ca76d6480455c  code/stats_plus.py
    b922fe9fe2f99187192516675866624329003c689e15ab3b6ef0c34e8e31a7f0  code/veto_defs.py
    3dc7cbdc231fa4e03ccbcdb250f3970fd5425e874ff700244ce067a05f4daf34  code/fading_defs.py
    ab17cd7114e05c23e8ed62ffb03e003ec7fc87d926c31865e41e140e312d8e57  code/pulse_engine.py
    b8e3fb501f9717c275fe602ac48245fd44aaca64b706bc78fc29ce74115ce7b1  code/stats_utils.py
    4ae63c60831e8419e072e5695aa1f0d2fff713182bcaee9120b345418b1a96dc  code/results_base.py
    9b5c82d6424a21684326040979a7ce9a0d5568761fa3593588f68f6d65e2987b  code/SOURCE-HASHES
    e5a6a9bdb0f6fb4fa60e5b2881decdf5151bc798a01ecea5d76f726243d85f54  run.sh
Source definitions copied verbatim from the Dec 3 runners (hash-checked against the PREREG list): code/SOURCE-HASHES holds run_veto.py a3764b3f... and run_fading.py d24a77dd...; code/pulse_engine.py is the Dec 3 engine ab17cd71...; only headers (paths, cost lines) differ in veto_defs.py and fading_defs.py.

## Self-test (code/taker_flow.py selftest): 40 checks, 0 failures; output in selftest-output.txt, sha256 edcb70f7a6b1749c4a89f490b5f3a8e567739060b3740407139c624152a0a215
Guard (two keys, both AFTER the CODE LOCK row, review prefix >= 16 hex, lock row must quote the CODE-HASHES sha); lookahead (deleting all data after t changes none of 7 features at decisions <= t); manifest tamper (intact accepted, changed file refused; the live 28 files verify); no glob of the data folder; manifest loader equals the Dec 3 engine loader on ETH; Kraken cost rows (BTC 1.657% RT / 3.314% at 2x; ETH 1.626%); Holm padded to m; shuffled-timing control (random flags p not tiny, flags on bad outcomes p ~ 0); cluster t (UTC day) noise vs shift; end-to-end train then ONE holdout on synthetic flow with a planted burst edge (S1: ANY_BURST and HAWKES_INTENSITY meet every gate), a planted fade edge (S3: Welch t < -2, cluster t < -3, G3 and G4 met) and a random control (no hypothesis meets every gate); second holdout refused; results.md carries the P1 label and no banned word; live log refuses train today.

## Standing rule (the Owner, Dec 6 2026): "what if I had started" table
results.md carries the section "What if I had started ($1,000 on Dec 6 2025, Dec 6 2021 and Dec 6 2016 ...)". For this veto/flag study it reads NOT APPLICABLE with the reason: no strategy, no position and no equity curve, so there is no account value to set beside buy-and-hold; the data span is days, not years. The self-test asserts the section is present.

## Conditions
| item | status |
|---|---|
| P1 label, gate wording (SCREEN GATE MET / NOT MET (information only), INSUFFICIENT SAMPLE) | done in results.md and results.json |
| P2 holdout span, per-hypothesis n, Leg A 60-minute ceiling (about 94) | printed in results.md |
| P3 cluster t (UTC day, BTC and ETH pooled) beside Welch t, cluster count and a by-day table; gate needs both < -3; BTC and ETH not independent | done |
| P4 DSR at N_log and at N_log + own configs (S1 96, S3 30), summed, both printed; gate uses the summed value; Holm m=12 and m=4 | done (N_log = max(371, highest N on the log)) |
| P5 shuffle control for DEX Legs B and C | dated note NOTE-20261206-P5-dex-legs-shuffle-control.md (logged before this row); Legs B/C are not run by this runner and print control NOT MEASURED, BLOCKED |
| P6 Leg C cohort date typo (2026 should be 2025), MELT REUSED label | dated note NOTE-20261206-P6-legC-cohort-date.md (logged before this row) |
| P7 RISK-RULE-NON-COMPLIANT label on G6 and net long figures | done |
| P8 reads only the 28 files in MANIFEST.tsv, sha-checked; disclosures (mtime 2026-12-04 23:14-23:16 MST, Dec 3 RETROACTIVE note, crash-test disclosure) | done |
| P9 guard, lookahead, shuffle/Holm/DSR, manifest tamper tests; CODE LOCK | this note and the log row |
| P10 SOURCES.md entries (Kraken Trades, MELT) | added to references/SOURCES.md (also Solana RPC and Helius) |

## Not in this lock (stated, not hidden)
S2 majors clockwork/Hawkes and S3 Legs B and C (MELT) still use the unedited Dec 3 runners (run_majors.py 45477a65..., run_fading.py runB, run_legC.py ebf3c87c...) and are NOT wrapped by this runner: no result for them is written into this folder, Holm slots stay reserved at p = 1, and a later dated file plus a new lock is needed before they run. PBO: not applicable to flag statistics (null with reason). Net money figures: Kraken pass/fail and 2x cost columns only; G6 uses the no-stop reference long and is labelled non-compliant.
No train or holdout has been run. No data statistic was read. Both clearance keys must be filed after the CODE LOCK row.
