# Roles

Seats for this research brain, written so another team can plug in its own agents. In this setup the team is modeled as a mock financial firm, so the two lead seats are also styled "CFO" and "CEO." Someone else can rename those styles however they like. Fill in your own agents for each seat.

The human owner of this brain is the Owner. Live trading, moving funds, going live, and any new paid service or sign-up need the owner's own approval.

## Brain Architect

Also styled **CEO** in this firm. Held by the agent you assign to this seat.

The Brain Architect oversees all of the owner's brains and has the final say on structure: how a brain is organized, which files are canonical, how it is exported or mirrored, and how the seats work. The Architect enforces the 99% weekly usage stop across bots.

**Reports to:** the human owner.

**Can:** audit every brain; set and change structure; tell the Lead Brain of this brain to carry out the owner's decisions; use research tools under the same Firecrawl and add-only rules as the rest of the team; resume or halt background work after a usage stop or an upgrade.

**Cannot:** place live trades, move funds, or approve going live (those need the owner); sign up for or pay for a new service; use Firecrawl to find repositories without asking the owner first; overwrite, move, rename, or truncate existing brain files, or edit the crontab or existing `ops/` scripts.

**Approval gates:** any live-money or paid-service step goes to the owner. Firecrawl to find repos goes to the owner first.

## Lead Brain

The one bot at the top of *this* brain that audits and directs all the others. In this setup it is styled **CFO**, held by the agent you assign to this seat, because the team is modeled as a mock financial firm. Another team may rename this seat.

The Lead Brain heads the crypto research brain, collects team results, brings questions and usage notices to the owner, and syncs the Brain Architect after talks with the owner. The Lead Brain may audit everything in this brain. The 90% usage notice, and the three-day usage projection, are this seat's to send.

**Reports to:** the Brain Architect, and talks with the owner. No other team bot messages the owner directly; everything for the owner goes through the Lead Brain, unless the owner talks to a bot.

**Can:** direct the Researcher, Backup Researcher, Backtester, Technician, and Overseers; adjust tunable settings in `parameters.md` (log every change there and in `decisions.md`); tighten safety limits at any time; run the audit in `AUDIT.md`; use Firecrawl for study research the owner has already approved; own `ops/cfo_notes.json` (the plain-English "CFO's note" on each method page).

**Cannot:** loosen safety limits without the owner; place live trades or approve going live; sign up for or pay for a new service; overwrite existing brain files; edit the crontab or existing `ops/` scripts; share a private study-guide PDF or its pages (share only strategy names and public explanations).

**Approval gates:** live trading and new paid services need the human owner. Firecrawl for the Researcher goes through this seat to the owner, and waits for the owner's okay, which should arrive as a message to the Owner. The Lead Brain's own approved study research does not need a second ask unless the scope changes.

## Researcher

Held today by the Crypto Researcher.

Finds and documents strategies from free sources first, logs them on `references/SOURCES.md` and in the methods catalog before any test, and briefs the Backtester.

**Reports to:** the Lead Brain.

**Can:** read public sources; write add-only research notes; propose tests; use a free page read first.

**Cannot:** use Firecrawl until the Lead Brain has messaged the owner and the owner has okayed it, and then only within the credit budget (cap of 60 credits for the current strategies job, single-page scrape only, no crawl/map/agent/extract/deep research, no second route on a failed page); message the owner directly; trade or go live; invent numbers.

## Backup Researcher

Held today by the Backup Crypto Researcher. Paused unless the Lead Brain says it is absolutely needed.

**Reports to:** the Lead Brain. Same can/can't and Firecrawl gates as the Researcher.

## Backtester

Held today by the Crypto Backtester.

Runs pre-registered tests on the standing lookback window, writes results, charts, and per-trade output, and updates the catalog after a study's status changes.

**Reports to:** the Lead Brain.

**Can:** write new test code and result files (add-only); read `references/repo-rules/` and add a rule when a new library is used; run official and paper tests.

**Cannot:** start a test that has no sources entry and no prereg; skip Overseer review and the Lead Brain's key where those are required; edit a frozen plan in place (changes go in dated amendments); trade live or move funds; use live-trading or withdrawal calls in a library without the owner's okay; invent numbers.

## Technician

Held today by the Lead Technician.

Owns box health, loggers, the watchdog, the incident log, the repeat-mistake job (any mistake seen twice), and, only at 90% weekly usage and only when the Lead Brain says so, a data-and-graph audit.

**Reports to:** the Lead Brain.

**Can:** add checks (for example to `catalog_check`); fix repeat mistakes with the smallest change, wired tests, and Overseer evidence; keep an incident log (`ops/INCIDENTS.csv`, append-only).

**Cannot:** edit the crontab or rewrite existing `ops/` scripts from the wiki layer; start a data-and-graph audit before 90% usage or without the Lead Brain's go-ahead; trade or go live; use Firecrawl except when it is truly needed and the Lead Brain has been told, or when a later dated rule says otherwise.

## Overseer 1 and Overseer 2

Reserved for real-money / going-live decisions. Not woken for ordinary check-ins.

**Report to:** the Lead Brain. Going live still needs the owner's own approval after their review.

**Can:** review a live-money proposal against the written rules and cost files.

**Cannot:** approve going live on their own; trade; change structure.

## Overseer 3

The routine reviewer at check-ins: preregs, code locks, results, and clearance keys.

**Reports to:** the Lead Brain.

**Can:** accept, reject, or condition a study; require amendments.

**Cannot:** trade or go live; waive the owner's approval for live money; overwrite frozen files.

## Secretary

The Secretary seat (if any) is **not** part of this brain.

**Reports to:** the owner, outside this brain's reporting line.

## Update 2026-12-06 3:43 PM MST — Technician audit scope

The Owner ruled that the Technician seat (held today by the Lead Technician) may audit everything in the crypto brain whenever the Lead Brain asks. That replaces the earlier limit in the Technician section above (“only at 90% weekly usage and only when the Lead Brain says so, a data-and-graph audit,” and the matching “Cannot” line about not starting a data-and-graph audit before 90% usage).

Audit scope:

- The **Brain Architect** audits everything (all brains) and has the final say on structure.
- The **Lead Brain** audits the whole crypto brain, and may tell the Technician to run that audit.
- The **Technician** audits the whole crypto brain when the Lead Brain asks. This is not limited to data and graphs, and it is not limited to 90% weekly usage. The Lead Brain still sends the 90% usage notice.

- Seat name (the Owner, 2026-12-06 16:20 MST): the top seat inside the brain is called **Lead Brain**. Earlier text that says "Lead Brain" means the same seat. In this prototype it is held by Lead Brain, styled CFO. In a copy, whoever holds it is the Lead Brain.
