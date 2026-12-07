# GitHub tools review: tradememory-protocol and Vibe-Trading

Written: 2026-12-04 11:08:15 MST (box clock America/Denver). Author: Crypto Researcher, Lead Brain check-in block (GitHub tools review, approved by the Owner via Lead Brain). Paper / research only. No trading. No funds were moved. Nothing from either repo was installed or executed: no `pip`/`npm` install, no server start, no LLM call, no broker or wallet connection, no order, no telemetry opt-in. Method: shallow `git clone --depth 1` into `<brain-root>/tools-review/<repo>/`, then README / LICENSE / dependency files and a code skim plus targeted greps. Firecrawl was not used. GitHub metadata is from an unauthenticated `GET https://api.github.com/repos/{owner}/{repo}` at the time below.

Evidence class: **source inspection** of the cloned default-branch tips and the dated GitHub API responses. Repo performance figures, validation write-ups, and README examples are **claims** (not measured by us). Star counts are **as shown** by the GitHub API at fetch time, not independently audited. "not measured" is used wherever we did not count or run a check.

## Sources (dated)

| Source | Fetched / present | Identifier | Note |
|---|---|---|---|
| `git clone --depth 1 https://github.com/mnemox-ai/tradememory-protocol.git` | 2026-12-04 about 11:03 MST | default branch `master` tip `cb599bd3614560435670a7afaee44d1bb62ec507` | Commit date 2026-10-10 04:14:10 +08 (2026-10-09 14:14:10 MDT). Author zychenpeng. Subject: "fix: bound historical recall and replay outcomes by decision time". Path: `tools-review/tradememory-protocol/`. |
| `git clone --depth 1 https://github.com/HKUDS/Vibe-Trading.git` | 2026-12-04 about 11:04 MST | default branch `main` tip `6fe51e59b4df57d0df19e01338a8176c52f41741` | Commit date 2026-12-05 01:20:27 +08 (2026-12-04 10:20:27 MST). Author Haozhe Wu. Subject: "fix: preserve audit amounts, date alignment and memory identity". Path: `tools-review/Vibe-Trading/`. |
| GitHub API `GET /repos/mnemox-ai/tradememory-protocol` | 2026-12-04 11:04:11 MST (response `Date: Fri, 04 Dec 2026 18:04:11 GMT`) | HTTP 200 | `created_at` 2026-02-23T10:35:46Z (2026-02-23 03:35:46 MST); `updated_at` 2026-12-03T09:43:07Z (2026-12-03 02:43:07 MST); `pushed_at` 2026-12-01T09:26:27Z (2026-12-01 02:26:27 MST); `stargazers_count` 1458; `forks_count` 172; `open_issues_count` 13; `license` SPDX MIT; `visibility` public; not archived. `pushed_at` is later than the `master` tip commit date because other branches exist (observed via `git ls-remote --heads`: dependabot branches, `feat/learned-rules`, `copytrading-drift-demo`). `master` itself is still `cb599bd…`. |
| GitHub API `GET /repos/HKUDS/Vibe-Trading` | same fetch, 2026-12-04 11:04:11 MST | HTTP 200 | `created_at` 2026-04-01T09:52:20Z (2026-04-01 03:52:20 MDT); `updated_at` 2026-12-04T16:58:06Z (2026-12-04 09:58:06 MST); `pushed_at` 2026-12-04T17:31:49Z (2026-12-04 10:31:49 MST); `stargazers_count` 39614; `forks_count` 6441; `open_issues_count` 56; `license` SPDX MIT; `visibility` public; not archived. Homepage `https://vibetrading.wiki/`. |
| Files read in the TradeMemory clone | 2026-12-04 11:03–11:06 MST | tip `cb599bd…` | Including `README.md`, `LICENSE`, `TERMS.md` (last updated 2026-04-02 in-file), `SECURITY.md`, `LIMITATIONS.md` (header: last updated 2026-07-29, "Applies to: v0.5.2"), `pyproject.toml` (version 0.5.6), `requirements.txt`, `.env.example`, `src/tradememory/mcp_server.py`, `src/tradememory/audit/tsa.py`, `src/tradememory/data/binance.py`, `src/tradememory/reflection.py`, `src/tradememory/journal.py`, `src/tradememory/server.py`, `scripts/research/binance_sync.py`, plus greps over `src/`, `scripts/`, `hosted/`, tests. |
| Files read in the Vibe-Trading clone | 2026-12-04 11:04–11:06 MST | tip `6fe51e5…` | Including `README.md`, `LICENSE`, `NOTICE`, `SECURITY.md`, `pyproject.toml` (name `vibe-trading-ai`, version 0.1.20), `agent/requirements.txt`, `agent/.env.example`, `frontend/package.json`, `docker-compose.yml`, `agent/src/memory/persistent.py`, `agent/src/shadow_account/__init__.py`, `agent/src/tools/paper_trade/README.md`, `agent/src/tools/paper_trade/reconcile.py`, `agent/src/strategy_store/decay.py`, `agent/src/skills/trade-journal/SKILL.md`, `agent/src/trading/connectors/binance/sdk.py` and `profiles.py`, plus greps over `agent/`. |

Remote tags observed (not fetched into the shallow clones): TradeMemory `v0.5.6` (`6087d9c6fda23da151e9b3e65a320a41a4a948c0`); Vibe-Trading includes `v0.1.20` (`7ee39fc034287a390dc6e5da4b6095f779660f2b`). Whether those tags point at the cloned tips was **not measured** (tags were not checked out).

---

## 1. tradememory-protocol (`mnemox-ai/tradememory-protocol`)

### What it is

A Python MCP / REST memory and audit layer for trading agents, version **0.5.6** in `pyproject.toml`. The README describes it as local-first: record fills and decisions, recall losing trades before the next order, and optionally sit as a "brake" in front of a broker MCP server. Default storage is SQLite. The README Security section says the memory server "Never places orders and never asks for broker keys."

Counted in `src/tradememory/mcp_server.py` at this tip: **20** `mcp.tool` handlers, matching the README's "20 MCP tools" claim. Names: `get_strategy_performance`, `get_trade_reflection`, `remember_trade`, `recall_memories`, `get_behavioral_analysis`, `get_agent_state`, `create_trading_plan`, `check_active_plans`, `evolution_fetch_market_data`, `evolution_discover_patterns`, `evolution_run_backtest`, `evolution_evolve_strategy`, `evolution_get_log`, `export_audit_trail`, `verify_audit_hash`, `verify_audit_chain`, `get_daily_root`, `validate_strategy`, `check_trade_legitimacy`, `compute_dqs`.

Related local pieces: `TradeJournal` (`src/tradememory/journal.py`) records decisions with reasoning and outcome; `recall_memories(order="losses_first")` is documented to put losing trades first; `scripts/daily_reflection.py` and `POST /reflect/run_weekly` generate daily / weekly / monthly summaries from stored trades; SHA-256 linked audit chain plus daily Merkle roots (`src/tradememory/audit/`).

Optional extras in `pyproject.toml`: `proxy` (Alpaca MCP brake; pulls `mnemox-control`), `mt5`, `replay` (instructor / openai / anthropic), `validate`, `postgres`.

`SECURITY.md` states the project is in **maintenance mode**: no new features, bug and security fixes still shipped. Only the latest PyPI release is said to receive security fixes.

### License / terms

- `LICENSE`: MIT, "Copyright (c) 2026 Sean (sean.sys)".
- `TERMS.md`, last updated 2026-04-02: not financial advice; no warranty; user assumes trading risk; "By default, all data is stored locally in SQLite on your machine. No data is sent to external servers unless you explicitly configure PostgreSQL, Supabase, or other remote storage." That TERMS sentence does not mention the RFC 3161 TSA default described in the README and in `audit/tsa.py` (see safety).
- README footer: "The optional `proxy` extra installs [Mnemox Control](https://github.com/mnemox-ai/mnemox-control), whose engine is AGPL-3.0-only (a commercial license is available); TradeMemory itself stays MIT." The AGPL text of `mnemox-control` was **not** cloned or read in this review.
- Core runtime dependencies (`pyproject.toml`): `fastmcp`, `fastapi`, `uvicorn`, `pydantic`, `python-dotenv`, `requests`, `click`, `numpy`. Dashboard (`dashboard/package.json`) is a Vite/React UI; no PostHog / Sentry / analytics package names were present in its `dependencies` or `devDependencies`.

### Fit for loss memory + weekly honesty check

**Loss memory: strong conceptual fit.** `remember_trade` / `TradeJournal` can store a closed paper trade plus reasoning. `recall_memories(order="losses_first")` is built to surface losses, including older symbol losses, before a new proposal. That matches "record of losing paper trades and why" more closely than Vibe's agent-note memory.

**Weekly honesty check: partial fit, not a claimed-vs-realized checker.** `/reflect/run_weekly` and `scripts/daily_reflection.py --weekly` build a weekly summary from stored trades (trade counts, net P&L, win rate, strategy breakdown, streaks). The rule-based template in `reflection.py` does not compare a prior *claim* with later realized results; it summarizes whatever was recorded. Optional LLM weekly text runs only if a provider key is set, and falls back to the rule-based summary. Strategy-decay research code exists (`ssrt/`, `RegimeDecayDetector` in research scripts); OWM `decay.py` is memory-strength decay, not strategy-performance decay. `validate_strategy` is documented in `TERMS.md` as descriptive statistics on user-provided data (DSR, walk-forward, etc.), not a future-profit verdict.

Useful as a schema and recall-policy reference even if we do not install it. Wiring it to our paper ledger would still need our own ingestion and our own claimed-vs-realized comparison, which this tree does not implement as a dedicated tool.

### Safety concerns

Phone-home / outbound (from README Security plus code):

- **RFC 3161 TSA is on by default** since v0.5.3. `src/tradememory/audit/tsa.py`: `DEFAULT_TSA_URL = "https://freetsa.org/tsr"`; `tsa_enabled_by_default()` is true unless `TRADEMEMORY_TSA` is `off` / `0` / `false` / `no`. The code comments call this "the single documented exception to the local-first no-outbound-calls posture." README says the payload is a 32-byte hash with no trade data; that payload claim was **not independently verified** (the client was not run). Failures are documented as non-blocking. This is a phone-home path if daily roots are built.
- `tradememory sync hyperliquid` POSTs to `https://api.hyperliquid.xyz/info` for public `userFillsByTime` (read fills by address; no key in the sync module header). Not an order endpoint in the skimmed functions, but it is outbound.
- `tradememory sync alpaca` uses read-only calls with keys from a local env file (`https://api.alpaca.markets` / `https://paper-api.alpaca.markets` appear in the tree).
- **Evolution tools use global Binance market data** at `https://api.binance.com` (`src/tradememory/data/binance.py`, public `/api/v3/klines`, no key). README Security states this explicitly. **Global Binance is banned for this team.** Do not call this adapter.
- `scripts/research/binance_sync.py` defaults to `BINANCE_BASE_URL=https://api.binance.com` and signs requests with `BINANCE_API_KEY` / `BINANCE_API_SECRET` to poll spot account trades. Same venue ban. Do not run.
- Evolution / replay: Anthropic if `ANTHROPIC_API_KEY` is set; replay defaults to DeepSeek (`https://api.deepseek.com` appears in the tree) or Anthropic, only with that key set. Optional `sentence-transformers` is documented to download a model from Hugging Face on first use.
- Discord webhooks (`DISCORD_WEBHOOK_URL`) in MT5 sync / reflection scripts post trade summaries if configured.
- REST server default bind is `127.0.0.1:8000` (`server.py`, overridable with `HOST`). Hosted compose (`docker-compose.hosted.yml`) publishes Caddy on ports 80/443 in front of the API.

Order paths:

- Default memory server: no `place_order` / `create_order` in `src/` except the **proxy** classifying Alpaca MCP tools such as `replace_order_by_id` as unsupported / evaluated. The `proxy` extra is designed to *forward allowed orders* to Alpaca's MCP server. README claims a real Alpaca paper account was used on 2026-10-01 (one allowed one-share bracket order reached the broker). That is a **README claim**, not measured by us. The proxy must not be installed or run without a specific approval. README says broker keys are passed only to the broker process and are not stored by TradeMemory; not verified at runtime.
- MT5 scripts (`scripts/mt5_sync.py`, `scripts/trade_adapter.py`, etc.) read `MT5_LOGIN` / `MT5_PASSWORD` / `MT5_SERVER`. These are broker-terminal credentials.

Telemetry: greps for PostHog, Sentry, Mixpanel, Google Analytics, and similar in this clone did not show an analytics SDK. Docs (`.skills/tradememory/SKILL.md`, an older design note) assert "no telemetry." LIMITATIONS.md lists "OTEL traces + Prometheus metrics" as a 60–90 day roadmap item, not as a shipped exporter. Absence of a string is not a runtime proof.

Install risks: `pip install tradememory-protocol` was **not** run. Installing would pull the core PyPI dependencies above (network install). Installing `[proxy]` would also pull AGPL-licensed `mnemox-control` and enable an order-forwarding path. Installing `[replay]` pulls OpenAI / Anthropic clients.

### Claims (not measured by us)

Label all of the following as **claims** in the repo, not results we produced:

- README "illustrative numbers" block (example: 20 trades, 60% / 20% win rates, −$1,500 / −$1,700, hold times 1.5h / 9.0h). The README itself calls these illustrative.
- README: empirical validation "ongoing (n=14 trades, target n>=100… confidence intervals are too wide to conclude anything — see validation/final_verdict.md)".
- `LIMITATIONS.md`: L2 CUSUM "73.5% win rate vs baseline, d=0.76, p≈0, bootstrap CI [+3180, +4560]"; mSPRT "22,500 Monte Carlo runs, 81.4% power…"; Phase 5 "INVALID" / "skipped 97% of trades" / "0/100 DSR PASS". Header still says it applies to v0.5.2 (2026-07-29) while this tip is v0.5.6; some broker-coverage sentences in that file ("MetaTrader 5 only") are stale relative to the current README (Hyperliquid / Alpaca sync, Alpaca proxy).
- `validation/final_verdict.md` (dated 2026-03-19 in-file): e.g. Strategy E on ETHUSDT "Sharpe 8.48", "P100 vs 100 random", analyze_trader "14 NG_Gold trades", "PF 4.07, 64.3% WR". Their own text says n=14 is statistically meaningless for that report.
- README brake walkthrough (Alpaca paper, 2026-10-01): three refusals and one allowed order. Claim.

Test-file count we did measure in this clone: 92 files named `test_*.py`; 409 functions matching `^def test_` / `^async def test_`. The README / LIMITATIONS phrases "1,374+ unit and property-based tests" and "1,400+ tests" were **not** independently replicated as a total (collection was not run).

### Recommendation

**Use-parts; do not install or run without Lead Brain's OK.**

Borrow the loss-first recall idea, the trade-record / journal fields, the weekly summary *shape*, and the "default process places no orders" split. Do not adopt the repo as a running service in this block.

Would need Lead Brain's OK (and, where relevant, a terms check) before:

- any `pip install` / Docker run;
- running with TSA left on (phones home to freetsa.org) — or a written exception to run with `TRADEMEMORY_TSA=off`;
- setting any LLM key (Anthropic, DeepSeek, OpenAI);
- the `proxy` extra or any path that can forward an order, including paper Alpaca;
- MT5 or other broker credentials;
- **any use of `api.binance.com` or the Binance sync script** (global Binance, banned);
- installing the AGPL `mnemox-control` extra.

---

## 2. Vibe-Trading (`HKUDS/Vibe-Trading`)

### What it is

A large Python agent / CLI / web app (`vibe-trading-ai` v0.1.20 in `pyproject.toml`) for natural-language market research, factor/backtest workflows, paper portfolios, journals, and optional live broker trading. README: "Vibe-Trading turns finance questions into research reports, runnable backtests and paper portfolios. You can also authorize a supported broker to execute live trades within a mandate you set and can halt." Disclaimer: "This broker-trading capability is experimental and not verified by us against a real broker account — use it at your own risk." That disclaimer is a **claim about their own verification status**, recorded here as written.

Closest subsystems to our backlog, from source (not run):

- `agent/src/tools/paper_trade/`: local paper ledger (README: "No broker order is sent"). `paper_trade_reconcile` independently checks fees, cash, positions, T+1 and NAV arithmetic on a step result, without market or broker access (module docstring).
- `agent/src/skills/trade-journal/` + `analyze_trade_journal`: parse a broker export (CSV/Excel; formats named include Tonghuashun, Eastmoney, Futu, generic) into a profile and four behavior diagnostics.
- `agent/src/shadow_account/`: extract a rule profile from a journal and compare actual trades with a rule-based replay; can generate Python signal-engine code (`codegen.py`).
- `agent/src/strategy_store/decay.py` + `sdm_decay_scan_tool.py`: pure-logic factor/strategy health from IC ratio, IR, IC-positive ratio, Sharpe (thresholds in code; not evaluated by us on our data).
- `agent/src/memory/`: file-based **cross-session agent notes** (`user`, `feedback`, `project`, `reference`), off by default (`VT_MEMORY=off` in `agent/.env.example`). This is not a losing-trade ledger.
- `agent/tests/test_preset_honesty.py` is a CI gate that swarm presets must not name tools/skills they do not ship. It is not a trading honesty check.

README "Broker support at a glance" table lists **20** named brokers. Live column "Yes" in that table: alpaca, binance, etoro, futu, mt5, okx, robinhood, tiger. Read and/or sim columns include others (dhan, ibkr, kis, longbridge, mstock, openalgo, scalable, shoonya, toss, trading212, upbit, zerodha). Those capabilities are **as declared in the README table**, not runtime-tested by us.

`place_order` / `cancel_order` functions are present under `agent/src/trading/connectors/` for many of those venues, plus `agent/src/trading/service.py` and live-order guards (`agent/src/live/order_guard.py`, `execute_live_order` in `sdk_order_gate.py`).

### License / terms

- `LICENSE`: MIT, "Copyright (c) 2026 Vibe-Trading Contributors".
- `NOTICE`: HKUDS copyright; bundled Microsoft Qlib feature definitions (Apache 2.0); formula reimplementations (Alpha 101, GTJA 191, academic factors) described as math-only, not prose from the papers; bundled Inter / JetBrains Mono fonts under OFL 1.1.
- No `TERMS.md` (or similarly named terms file) was found at the repo root. `SECURITY.md` and `CODE_OF_CONDUCT.md` are present.
- `SECURITY.md`: backtest runs may execute generated Python strategy code locally; the backtest subprocess is "still network-capable so loaders can fetch public or user-authorized market data." Treat generated strategies as local code to review before running.
- Default Python dependencies in `pyproject.toml` include, among others: `langchain-core`, `langchain-openai`, `httpx`, `ccxt`, `yfinance`, `akshare`, `tushare`, `openai`-stack HTTP clients, `fastapi`, `fastmcp`, `ddgs`, `weasyprint`, `reportlab`, and `opentelemetry-api>=1.45.2`. Optional extras include `ibkr`, `longbridge`, `mt5`, `zerodha`, `upbit`. `frontend/package.json` (v0.1.20) has no PostHog, Sentry, or other analytics SDK in `dependencies` / `devDependencies` (React, Vite, echarts, i18next, etc.).
- `opentelemetry-api` is a direct dependency. A grep of `import opentelemetry` / `from opentelemetry` under `agent/**/*.py` at this tip returned no matches. That is not a runtime proof that nothing exports traces after install.

### Fit for loss memory + weekly honesty check

**Loss memory: weak / not the primary design.** Persistent memory is optional agent notes with quality scoring and auto-decay, not a structured book of losing paper trades and why they lost. The trade-journal skill analyzes an imported fill history for profile and biases; it does not replace a first-party loss ledger. Shadow Account is "extract a user's profitable pattern" (`shadow_account/__init__.py` docstring), which is a different goal than a loss memory.

**Weekly honesty check / decay: partial, in pieces.** Useful ideas, if copied rather than run as the full agent:

- `paper_trade_reconcile` for arithmetic honesty of a paper step (fees, cash, NAV).
- Shadow Account for actual-vs-rule replay (not claimed-vs-realized of *our* paper forecasts, but a close cousin).
- Strategy-store `DecayEvaluator` for IC/Sharpe decay detection (thresholds are theirs; not calibrated or measured by us).
- README "Run records": inspect data source, model, and metrics and "check a reported figure."

The product is a full research-and-trading agent. Standing it up to get those pieces would also stand up LLM calls, data-source fallbacks, and live order code paths.

### Safety concerns

Phone-home / outbound (code and `.env.example`, not run):

- A working research session is built around an LLM provider. `agent/.env.example` documents many providers (OpenRouter as the commented recommended block, plus OpenAI, Anthropic, DeepSeek, Gemini, Groq, and others). Any of those is a remote LLM call once a key is set. Local options (Ollama, Claude CLI, Copilot) are also documented.
- Crypto market data: comments in `.env.example` say "Crypto: OKX public API (free, no config needed)" and "Crypto fallback exchange (default: binance). Change if OKX is blocked: `# CCXT_EXCHANGE=binance`." Hosts observed in Python sources include `https://www.okx.com`, `https://api.binance.com`, `https://fapi.binance.com`, plus many equity/data hosts (Yahoo, SEC, Eastmoney, Sina, Stooq, Finnhub, FMP, Alpaca data, etc.). **Global Binance is banned.** OKX here is `www.okx.com` with a live `place_order` path; it was not terms-checked in this review and should not be used as a data or order venue until that is done.
- Binance connector (`agent/src/trading/connectors/binance/sdk.py`): `LIVE_HOST = "https://api.binance.com"`; `USDM_LIVE_HOST = "https://fapi.binance.com"`. Profiles text says it "Places and cancels orders on a Binance spot live account (api.binance.com)". That is global Binance, including live orders.
- Optional notification channels in the tree: Slack, Telegram, Discord, DingTalk, email (scheduled briefs).
- Optional **TAP Mode** (off by default): route Alpaca orders through `https://proxy.tap.human.tech` / `https://tap.human.tech` so the agent process holds no Alpaca key and a human approves orders. Enabling it would send order intent to a third-party proxy.
- Generated backtest / shadow codegen can run local Python with network available (`SECURITY.md`).
- `docker-compose.yml` frontend service runs `npm install && npm run dev`. That was not executed.

Order paths: many `place_order` implementations and a live-order guard. README and `.env.example` describe mandates, a kill switch, and TAP approval, but the **direct broker SDK is the default** when TAP is unset. This is not a memory-only tool.

Wallet / keys: `.env.example` and connector code expect broker API keys and secrets (Alpaca, Binance, eToro, Longbridge, Tiger `private_key_path` in tests, and others). No seed-phrase wallet import was confirmed as a required path in the skim; private-key *file path* handling appears for at least one broker (Tiger). Credentials were not present in the example file as live secrets (placeholders only). We did not search for accidentally committed secrets beyond that skim.

Telemetry greps (PostHog, Sentry, Mixpanel, Google Analytics, etc.) in code/config, excluding lockfiles, wiki, and changelog, did not show those product SDKs. Hits were mostly the word "plausible", cost "telemetry" types in the frontend swarm UI, and the unused-looking `opentelemetry-api` pin.

Install risks: the dependency surface is large (`ccxt`, LangChain, multiple market-data libraries, a Node frontend). `pip install` / `npm install` / `docker compose` were **not** run. Installing would download that tree from the network and would make live-order and LLM code importable even if we intended only to read paper-trade helpers.

### Claims (not measured by us)

- README feature counts such as "478 alphas", "31 preset teams", "20 broker connectors": the broker *table* in the README has 20 named rows (counted). Alpha and team counts were **not counted** in this review.
- Any backtest example in the README (e.g. "BTC-USDT 20/50 moving-average crossover for 2024", NIFTY 100 period 2016-01-01/2025-09-30) is an example prompt, not a result we measured. The README itself flags NIFTY 100 membership as current, not point-in-time (survivorship bias).
- Star count **39614** as shown by the GitHub API at 2026-12-04 11:04:11 MST, on a repo whose `created_at` is 2026-04-01. That count is reported as shown; organic vs inflated is **not measured**.
- Live-trading capability "not verified by us against a real broker account" (their disclaimer).

### Recommendation

**Don't use as a running stack. Use-parts only, as source to read.**

Do not install, serve, or connect brokers. The live `place_order` surface (including global Binance and OKX), default LLM-provider requirement, CCXT/Binance/OKX data fallbacks, generated-code execution, and optional TAP proxy are out of scope for a paper loss-memory / honesty-check helper.

Worth reading (copy ideas, not the runtime): `paper_trade_reconcile`, the paper-trade ledger/README contract, `strategy_store/decay.py` threshold *shape*, and the shadow/journal comparison design. Reimplement anything we want inside our own paper stack.

Would need Lead Brain's OK before:

- any install (`pip`, `npm`, Docker);
- any LLM provider key or local-CLI login;
- any broker key, TAP proxy, webhook, or live/sim trading profile;
- any call to `api.binance.com` / `fapi.binance.com` (banned global Binance) or to OKX / other venues without a logged terms check;
- running generated strategy code, even in their sandbox;
- turning `VT_MEMORY` on, if that were ever run (still not a substitute for our loss ledger).

---

## Comparison (for the Backtester's loss memory + weekly honesty check)

| Need | tradememory-protocol | Vibe-Trading |
|---|---|---|
| Record losing paper trades and why | Direct: `remember_trade` / `TradeJournal` + loss-first recall | Not direct: agent notes + journal import / shadow of profitable patterns |
| Weekly honesty: claimed vs realized | Weekly summary of *recorded* results; no dedicated claimed-vs-realized tool found | `paper_trade_reconcile` (arithmetic), shadow actual-vs-rule replay, factor/strategy decay scanner; still not a claim-log vs realization log |
| Can run without LLM or broker keys | Yes, for local memory/audit, if TSA is turned off and Binance evolution/sync is not used | Research agent is built around a provider; paper-trade modules exist in-tree but sitting behind the full app |
| Order / venue risk if installed | Optional Alpaca proxy can forward orders; global Binance data/sync present | Many live `place_order` paths, including global Binance and OKX; default direct SDK |
| Practical recommendation | Use-parts (schema / recall policy) | Don't use the stack; use-parts (reconcile / decay / shadow ideas) |

Neither repo, as inspected, is a drop-in for "log our paper losses and why" plus "once a week compare what we claimed with what the paper ledger realized, and flag decay." Both have pieces we can steal as design. Building those two jobs ourselves, against our Kraken-primary paper rules and without their Binance paths, remains the lower-risk route.

## What this review did not do

- Did not install dependencies or run tests, servers, CLIs, Docker, or frontend builds.
- Did not place or simulate orders, connect a wallet, or set API keys.
- Did not verify README performance, validation, or star-growth claims.
- Did not terms-check Hyperliquid, freetsa.org, Alpaca, OKX, TAP, OpenRouter, or other third-party hosts beyond recording that they appear in source. Global Binance remains banned regardless.
- Did not review non-default branches (`feat/learned-rules`, `copytrading-drift-demo`, dependabot).
