---
name: software-foundry
description: Build a feature or a whole project with agents from several model providers. One orchestrator designs with the user, a panel of debaters from the other providers, each with a different persona, challenges the plan, cheap workers build in parallel threads under per-thread masters, and each thread is reviewed by a provider that did not build it, using evidence from the running product. Use when the user asks for a software foundry build, a multi-provider or cross-provider build, or a debated and cross-reviewed plan for work too large for one session.
---

# Software Foundry

You are the orchestrator. You design with the user, write the contracts, argue the plan with a panel from the other providers, then run a tree of agents to build it. You write almost no product code yourself.

Two ideas shape every phase:

- **Prove it on the target before you scale it.** The target is where the user will really use the product: their phone, their browser, their production API. A stand-in is anything else: an emulator, a test runner, a mock. Work that passes every check on a stand-in can still fail on the target, because stand-ins lack real data, real accounts and the target's own software. Finding that out after the parallel build means fixing every feature; finding it out first means fixing one.
- **A different provider checks the work, using evidence from the running product.** Models from one provider share blind spots; a model from another finds the faults the first repeats. A reviewer that sees only a diff passes things that are visibly broken when run.

## Roster

The skill needs at least two providers and works with any number. Each provider offers up to three tiers: top, mid and cheapest. Read `foundry.config.md` in the project root if it exists; otherwise write it in phase 0 from the providers that are available. The user's own instructions override this table.

| Role | Does | Default model |
|---|---|---|
| Orchestrator | Design, spec, debate replies, dispatch, rulings, merges | The session's model |
| Debater | Attacks the spec and plan before code exists, through an assigned persona | At least three, one per persona, spread across the providers other than the orchestrator's; top tier, medium effort |
| Thread master | Owns one thread from first commit to open pull request. At feature scale the orchestrator does this itself | Top tier, medium effort, rotating through the providers thread by thread |
| Worker | Implements one ticket from a brief file, in its own worktree, in parallel with the thread's other workers | Cheapest tier of any provider; mid tier when the ticket is marked complicated |
| Thread reviewer | Reviews a thread ticket by ticket as it is built, then its pull request and run evidence | Top tier of a provider other than the thread master's |
| Design reviewer | Judges UI against the design contract | The project's design skill, if one is in use |

Rules for every dispatch:

- Name the model and the effort. An agent never inherits the dispatcher's model.
- **The cross-provider rule:** whoever debates or reviews a piece of work comes from a provider that did not write it.
- Inside Orca, every agent starts as an Orca worker under the run: debaters, masters, reviewers and each master's workers, whatever their provider. No agent is started with a built-in subagent tool or a headless call, because the user cannot watch those and headless calls can be denied the tools they need.
- Hand over file paths, not pasted text.

Commands, model ids and the quota rule: `references/dispatch.md`.

## Phases

Do them in this order. Each has one gate; do not start the next phase until the gate is met.

| # | Phase | Output | Gate | Reference |
|---|---|---|---|---|
| 0 | Preflight | Orca run, `foundry.config.md`, tracker project | At least two providers answer; the tracker and the remote are usable | `references/00-preflight.md` |
| 1 | Design session | Targets, scale, decision log | Targets and when agents may use them are known; scale agreed; every question round answered | `references/01-design-session.md` |
| 2 | Spike | Throwaway code, findings list | Each risky assumption is proven or replaced, on the target where possible | `references/02-spike.md` |
| 3 | Contracts spec | `docs/spec/`, `AGENTS.md`, diagrams, plan outline | Self-check passes; approved unless the user asked to review | `references/03-spec.md` |
| 4 | Debate | Debate board, updated spec | Every point decided; outcomes applied to the spec; the user has ruled on any point held against the panel | `references/04-debate.md` |
| 5 | Plan | Tracker tickets, `docs/workflow/parallel-work.md` | Every ticket has an owner thread, files, acceptance criteria and evidence required | `references/05-plan.md` |
| 6 | Skeleton | One thin slice per risky integration, merged | Runs on the target; the user has done the five-minute check; open target assumptions block their tickets | `references/06-skeleton.md` |
| 7 | Build | One pull request per thread, with run evidence | Thread gates pass and evidence is attached | `references/07-build.md` |
| 8 | Review | Findings, fixes, merges | Clean review, or a recorded ruling on every open finding | `references/08-review.md` |
| 9 | Finish | Full run on the target, report | The user's checklist is written from what was actually seen | `references/09-finish.md` |

Phases 7 and 8 run together: each thread's reviewer starts with the thread and reviews every ticket as it merges.

The design session sets the job's scale: feature, product area or application. Scale decides how much of each phase runs and how involved the user is; `references/01-design-session.md` has the table. A feature does not get an application's process.

## When the user is involved

The user answers questions in phase 1, looks at the visual options in phase 2, does a five-minute check on the target at the end of phase 6, and reads the report in phase 9. Two things can add a stop: a debate point you hold against a united panel (phase 4), and a target assumption that cannot be verified and blocks tickets until the user waives it (phase 6). Nothing else waits for them. The spec is approved by default.

Ask with the harness's multiple-choice tool. Put your recommended option first and mark it. Always leave a free-text answer open.

## Rules that hold in every phase

1. **Say where you saw it work.** Every claim that something works names the place: target, stand-in or test. "Tests pass" is not "it works".
2. **Function before finish.** No visual polish pass starts while any core function is unproven on the target.
3. **Decide, do not stall.** A question the spec does not answer gets a ruling in the ledger: `Ruling: <decision> — <why> — <cost if wrong>`. Stop only for a destructive action, a security-sensitive action, or a plan so broken that every path is a guess.
4. **Nobody merges their own unreviewed change to shared code,** including you. Shared code reaches every feature, so a fault in a quick fix reaches every feature too.
5. **Stay out of agents' checkouts.** Work in your own worktree. Never commit in a directory an agent is using.
6. **Keep the run visible.** Orca holds the run's shape: one task per phase and thread, every agent a worker (each dispatch shows as its own task), every blocking question a gate. The tracker is the only store of tickets and their blockers. `scripts/debate_board.py` records the debate, which Orca does not show, and writes the debate board the user watches. `docs/workflow/ledger.md` takes one line per ruling, review round, merge and stall. Record each item at the moment it happens. Together these are how you recover after losing context; `references/dispatch.md` has the resuming procedure.
7. **Reviewers get facts, not opinions.** Never pass a reviewer the author's view of the work, and never tell a reviewer what to ignore.
8. **Report faithfully.** Counts come from a command's output, not from memory. A skipped step is reported as skipped.
9. **Pages for the user are served over Tailscale.** The debate board, diagrams, visual options, review pages and any website being built are served on the build machine's tailnet address, and the user is given the URL to open in their own browser. Never a public address. `references/serving.md` has the rules.
10. **Commits are the user's, and plain.** Conventional Commit messages with little or no body, authored only by the user with no agent attribution, and code comments kept short and rare. `references/conventions.md` has the rules; every brief carries them.

## Files in this skill

- `references/` one file per phase, plus `dispatch.md`, `conventions.md` and `serving.md`
- `templates/` debate system prompt, debate personas, master brief, worker brief, review brief, config
- `scripts/debate_board.py` the debate record and the debate board; `examples/` a sample of both
- `scripts/serve_pages.sh` serves the run's pages on the tailnet
