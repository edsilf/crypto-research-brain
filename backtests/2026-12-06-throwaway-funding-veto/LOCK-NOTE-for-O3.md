# LOCK note for Overseer 3: throwaway-funding-veto v2 runner (2026-12-06, written before the CODE LOCK row)
Label on every result: CLASSIFICATION SCREEN, DEX MELT SAMPLE, DESCRIPTIVE ONLY (T1). VETO is a negative filter on new pump.fun coins. BACKTEST ONLY; nothing trades. No net money figure is printed (T8).
PREREG prefix 5f73e9b8bb74 (file sha256 5f73e9b8bb7407e2b288189c4c36d40b04053ef389a71e7ce2a2fa02f4f37d15). O3 review sha prefix b68f65ab74fa0d83. Run: `bash run.sh selftest|counts|run`; run.sh calls ops/pretrain_clean.py first.

## Locked files (mode 444; list in CODE-HASHES)
    b21829385e626c4793d0124821a1b94673b527279d9563d3685b25526f01a500  code/fetch_trace_v2.py
    0bd34284f28faa92a361541a8aeff6069931d12bac051fac2522f3a529bb256d  code/fetch_trace_helius.py
    745ac4e32b9197f203331158b2b8c157d439c1a46f2b35ec05e8df23d5bdab40  code/run_throwaway_v2.py
    f5f314643b3e563f3294c9a095244a7ab091370d061e567284d7e5589ee10f77  code/guard.py
    c9e73245f0a1be88e564d202694e6e70c7c9e02cd48ab949d32ca76d6480455c  code/stats_plus.py
    b8e3fb501f9717c275fe602ac48245fd44aaca64b706bc78fc29ce74115ce7b1  code/stats_utils.py
    48600a6d3b77c8853169e2afae90514e8347660c5ca9c233d167b9490610ada5  run.sh
CODE-HASHES sha256 0b7cd894efc22f1dff4eecdfe004d4dde61d9ce4364ecb8d2aeea32b8d00fbc9.

## Pull (label-blind; all files hashed, chmod 444 and logged at 16:22 MST before any label opens; T5)
- Public RPC trace: data/trace_v2.jsonl sha256 (3dde3ea4a76b20b5fa4385e6f1aa118168ff473a0588259ec36d90c6c213be33); 565 devs; stopped on stop rule (c) flag count 150 at 16:02 MST (inside the 2.5 h cap addendum, sha prefix 144da048).
- Helius free-tier trace: data/trace_v2_helius.jsonl sha256 1ab6edcff04e17667f951d46076ccf24d1623f64668d25cdb55aed403d151730. Used ONLY for the too-active dev wallets (first hop high_activity_not_traced on the public pass). That was 85 devs in this extension pull (the "53" in the brief was the old 376-dev sample); all 85 were traced with Helius, label-blind; the wallet list is in EXTENSION-MANIFEST.json. Pages up to 60 x 1,000 signatures per wallet; a wallet beyond that stays incomplete = unknown. Calls: 4,970 in total; credit use assumed 1 per call (not checked on the Helius dashboard), far under the 1M/month free tier; zero 429s; under 10 requests/s. The key is read from the env file, never printed, logged or stored (a grep of the study folder for it finds nothing).
- EXTENSION-MANIFEST.json sha256 39488014be7a4a773775b34c432fc1c3826ca6151b796a4e5bf6cd0371f3dfb1. Authorization: Lead Brain data-release row (release 15:06 MST, logged 15:13 MST) and the Owner's Helius approval 15:07 MST.
- The F1 flags on the Helius-traced devs are real v2 signals, but the 150 stop in the manifest counts public-RPC-only flags; the real counts below include the Helius devs. Stop rule (c) was met on the public pull alone.

## REAL v2 counts (label-blind; COUNTS-v2.json sha256 6c0eb7856936dc0b33431d4fa8dbd2dd8ea6f7c3fd9fa111f0029bf502a9a4d9; T4)
565 devs traced; F1 known for 543, unknown 22; F1 flagged 147; F2-at-launch flagged 9; VETO (F1 or F2) 152; F2-HIND (descriptive only, Dec 3 hindsight rule) 1; devs traced with Helius 85. The "95" in the Dec 3 notes was the Dec 3 hindsight union and is NOT this count. count_flags.py sha256 210b7c7fbfb514e2515fc80ecd890116ced03472dfbe1b0cfbe67b023226a202 (logged 15:28 MST).

## Self-test (code/run_throwaway_v2.py selftest): 23 checks, 0 failures; selftest-output.txt sha256 1233e850365275bdcd4c51e6087842bb7e75d5aa0512040a6f3726c203317b09
flags() identical to fetch_trace_v2.py (ast); fetcher opens no label file; stop-rule counts from trace only; lookahead (40 added post-mint signatures do not change F1/F2; moving a signature after mint changes nothing; late funding is F1 False at any delay); F2 needs <= 15 signatures at mint; high-activity wallets never F2 and unknown; planted VETO edge found, random control not; unknown never counted clean; VETO+UNKNOWN row counts every unknown as flagged; small sample prints INSUFFICIENT SAMPLE; results.md T1 header and no banned word; manifest tamper refused; guard (lock then both keys allowed; no lock, keys before the lock, one key, live log -> refused); end-to-end on synthetic labels; second run refused.

## Conditions
| item | status |
|---|---|
| T1 label | header of results.md |
| T2 INSUFFICIENT SAMPLE | printed when flagged or unflagged < 100 in the measured sample or holdout |
| T3 unknown | own row, never clean; VETO+UNKNOWN sensitivity row |
| T4 real v2 counts, count_flags sha | above and in the log |
| T5 hash, chmod 444, log before labels | done 16:22 MST |
| T6 dev identity, lookahead test | stated in results.md and in code header; lookahead tests pass |
| T7 Holm m=3, base rate, flag share | printed per hypothesis |
| T8 no money figures | none |
| T9 code lock, SOURCES entries | this note; references/SOURCES.md has Solana public RPC and Helius lines (dated Dec 6) |
| Lead Brain extras | VETO+UNKNOWN row, Holm m=3, no net money, her 15:06 release row cited |
| The Owner's what-if rule | results.md has "What if I had started ($1,000 on Dec 6 2025, Dec 6 2021, Dec 6 2016 ...)" = NOT APPLICABLE: a veto classification builds no strategy or equity curve |

## Stated, not hidden
Sample is the Dec 2024-Feb 2025 MELT devs (pump.fun survivors that migrated). The very-active-wallet exclusion rests on activity as of the pull date (hindsight). The 5-year data rule is not met (about 3 months of launches). PBO is null with reason (flag statistics). Status in the catalog is "queued". No label file has been opened and no run done. Both clearance keys must be filed after the CODE LOCK row.
