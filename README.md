**Disclaimer:** For informational and entertainment purposes only. Do your own research. Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

# Crypto research brain

A shareable, self-auditing crypto research "brain": a markdown wiki plus backtests, preregistrations, cost rules, reviews and ops scripts that a small team of AI agents can run. Unpack it, plug in your own agents, and reuse the structure (for example as the base for a stock-market brain).

It is research and paper trading only. Nothing here is financial advice, and no live trading is set up or implied. Going live, moving funds, or any new paid service needs the Owner's own approval. Results are descriptive findings from one pilot round, on the data and fee assumptions written in each page.

## Start here

1. `TEMPLATE-README.md` — what this is, the seats, how to plug in your own agents and your own name, and what was left out of this copy.
2. `HOME.md`, then `RULES.md`, `decisions.md`, `parameters.md`, `FINDINGS.md`, `METHODS-CATALOG.md`.
3. `ROLES.md` — seat descriptions you can assign to your own agents.
4. `AUDIT.md` — how the brain audits itself.
5. `LICENSE` — MIT, copyright 2026 Contributors.

## Seats

Owner, Brain Architect, Lead Brain, Researcher, Backup Researcher, Backtester, Lead Technician, and Overseers 1–3. Seat names are generic; rename them however you like. There is no trader seat until a strategy passes testing and the Owner agrees.

## What's in the folder

Wiki and indexes at the root. One page per method in `methods/`. Preregistrations, cost rules, code and result summaries in `backtests/`. Source notes, fee and venue studies and `repo-rules/` in `references/`. Also `findings/`, `strategies/`, `safety/`, `memory/`, `forward/`, `reviews/`, `raw/`, `ops/` and `scripts/`.

Raw market data, virtual environments, backups, logs and bulky dumps are not included. See `EXCLUDED.md`.

## License

MIT. See `LICENSE`.
