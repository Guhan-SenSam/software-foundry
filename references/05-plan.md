# Phase 5: Plan

Goal: tickets in the tracker and one parallel-work file, both created once, after the debate.

## Tickets

The tracker is the source of truth for what to do; the spec is the source of truth for how.

Each ticket has:

- goal, in one sentence;
- spec references (file and section);
- the files it may create or edit;
- acceptance criteria that can be checked;
- evidence required (tests, run evidence, function checklist items). This field is never blank: a ticket with no run evidence says "none" and why;
- what it is blocked by: other tickets, and any open `A` assumption about the target that it depends on;
- worker tier: cheapest, or mid for tickets with real judgement in them (shared code, data mapping with edge cases, anything a debate point called risky).

Size: one worker, one sitting. Prefer one scaffold ticket and a few feature tickets per module over one ticket per feature. Many tiny tickets cost a dispatch, a report and a check each without making the work easier.

The tracker is the only ticket store. You may generate tickets from a data file with a script, pacing the calls to stay under the tracker's rate limit, but no agent reads that file afterwards and it is not kept in step. Set dependencies in the tracker, not only in prose: masters check them before every dispatch.

Orca tasks exist per phase and per thread only. Ticket-level progress shows in Orca through each worker's own dispatch, so there is no second copy of the tickets to maintain.

## Threads

A thread is a set of tickets one master can own, with no file shared with another thread.

- **Thread 0 is the skeleton** (phase 6): shared contracts plus the exemplars. Everything else is blocked by it.
- Size the remaining threads at roughly 6 to 10 tickets. Smaller threads over-pay for masters and reviews; pair small modules.
- Rotate the master's provider thread by thread, and give each thread a reviewer from a different provider, so every provider both builds and reviews.
- A mechanical pass over many files (a rename, a retrofit) is its own thread with a mid-tier master.
- Inside a thread, tickets run in parallel, each worker in its own worktree. Write tickets so that this works:
  - each ticket lists the files it owns, and no two tickets in a thread own the same file;
  - files that several tickets must add a line to (a registry, a manifest, a strings file, a route table) belong to the thread's scaffold ticket, which runs first and creates every entry the later tickets need;
  - a ticket that truly needs another's output is marked blocked by it. Keep these few: each one is a serial step.
- At feature scale there is one thread and no parallel-work file; the tracker's dependencies are the plan.

## `docs/workflow/parallel-work.md`

Per thread: tickets in order, branch, master model, reviewer model, the folders it owns, what it depends on, and its batch. Give each thread its reviewer from the start, since review runs alongside the build. Add a limits table with one cap, W: how many workers may be working at once across all threads, given machine memory, the build tool and each provider's quota. Give each thread in a batch a share of W so that the shares, plus workers still working from earlier batches, never exceed it; a thread that does not fit waits (`07-build.md`). State separately how many capture jobs may run at once, which is the number of stand-ins.

## Shared build cache

Every ticket gets a fresh worktree, and a fresh worktree compiles from nothing unless the build tool is told to share. Before the skeleton starts, turn on a cache that all worktrees on the machine read and write: the build tool's local build cache and its dependency cache, kept outside any worktree. Put the setting in the project so every worktree inherits it, and record it in `foundry.config.md`. Check it works: build in one worktree, then in a second, and confirm the second reuses the first's output.

## Shared resources

Anything threads share at run time (one emulator, one test database, one port) gets a lock wrapper script, and the rule to use it goes in `AGENTS.md`.
