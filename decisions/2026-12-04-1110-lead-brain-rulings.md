# Lead Brain rulings — Dec 4, 2026 11:10 MST (append-only; new rulings go in new dated files)

R1. Host VM pauses in forward windows: paused intervals (from ops/INCIDENTS.csv) are excluded from scoring; no trades may be opened or scored on data inside a gap; a forward window is extended by the total paused time so it still has its full planned live duration. Backtester + Lead Technician file a dated, hashed GAP-RULE amendment implementing this.
R2. Stale quotes: rows flagged stale by the pulse-logger clock-jump guard or the Technician stale-quote scan are excluded from all costs and verdicts. Pulse-logger behaviour change gets a dated amendment (Lead Technician). In-CSV '#' disclosure lines move to sidecar .notes.md files so parsers don't break.
R3. Coin Metrics failed its terms check: disable the vintage puller too; existing raw/history Coin Metrics files are quarantined (not used in any cost or verdict).
R4. DefiLlama "commercial purposes" clause: this project is the Owner's personal, non-commercial research; DefiLlama may be used as background data with attribution, nothing redistributed or sold. Revisit if the project ever becomes commercial.
R5. Method (e): closed as coverage insufficient (PatternPlus 4/19 tokens).
R6. Rulings are kept in append-only dated files from now on; the 2026-12-04 approvals file is frozen at sha 1e807d00.
R7. Corrections noted: Binance.US hold was lifted at 08:07 (background use only); SOL short closed at its stop 68.3246, not target.
R8. tradememory-protocol / Vibe-Trading: neither is installed. The Backtester borrows tradememory's record schema and loss-first recall design for our own loss memory; Vibe-Trading's reconcile/decay code is reference only.
