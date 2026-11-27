# Phase 7: Build

Goal: every thread delivers a pull request with passing gates and run evidence, with as many threads running at once as the limits table allows.

```
orchestrator
  └─ thread master (top model), own worktree and branch
       ├─ workers (cheapest or mid model), one per ticket, in parallel, each in its own worktree
       └─ reviewer (another provider's top model), open for the whole thread
```

At feature scale there is one thread and you are its master: follow "What the master does" yourself, in your own worktree, with workers and a reviewer as below. At larger scales every thread, the skeleton included, has its own master, so that your session stays small enough to last the whole run.

## Starting a thread

- Before starting a thread, check the tracker: a thread whose scaffold ticket is blocked does not start.
- New worktree, branch `thread/<name>` from the main branch.
- Start the thread's reviewer at the same time, in its own worktree, with the review brief (phase 8). It stays open until the thread merges.
- The dispatch is short: the thread's name, its branch, its folders, its worker share, its reviewer's dispatch id, and the path to the master brief (`templates/master-brief.md`, filled in for the project). Use a script so every thread starts the same way.
- Dispatch against the thread's Orca task, with a display name of the form `master · <thread> · <model>`.

### Worker shares

The limits table gives one cap, W: how many workers may be working at once across the whole run. Each thread gets a share of it, stated in its dispatch.

- The shares of the threads you start, plus the workers already working, never add up to more than W. The start script counts working workers (`orchestration worker-list`) before it starts anything.
- A thread that would take the total past W waits. Recheck waiting threads every time a thread finishes or a master reports.
- Only working workers count. A worker that has reported and is waiting to be merged does not.
- Slots on a shared stand-in are counted separately: no more capture jobs at once than there are stand-ins.

## What the master does

1. Reads its tickets in the tracker, the spec sections they name and the merged exemplar code.
2. Expands each leaf entry into a worker brief (`templates/worker-brief.md`): where the ticket fits, what to read, the exemplar files to copy from, the files it may touch, the ticket's acceptance criteria copied in full, commands to run, the report path, the status contract. The brief is the only copy of the criteria that workers and the reviewer need; neither has to reach the tracker.
3. Runs the scaffold ticket first, alone, and merges it into the thread branch.
4. Dispatches every unblocked ticket at once, up to its worker share: one worker per ticket, model named, kept open, each in a child worktree on its own branch `thread/<name>/<key>` cut from the thread branch. Checks the tracker before each dispatch: a ticket with an open blocker, including an open target assumption, is not dispatched. Spreads tickets across the providers' cheapest tiers. As workers finish, dispatches the tickets they unblock.
5. As each worker finishes: reads the report, runs the ticket's tests itself, looks at the run evidence. If something is wrong, sends the specific fix back to the same worker, which is still open. When the ticket is right, merges its branch into the thread branch, removes its worktree and releases the worker. A trivial fix of the master's own is made on the thread branch after that merge. A merge conflict means two tickets shared a file: resolve it, and record it in the ledger as a planning fault.
6. After every commit that lands on the thread branch, a merged ticket or a fix of its own, sends the reviewer the commit range, the new tip and the absolute paths of the briefs involved.
7. Fixes Critical and Important findings as the reviewer sends them.
8. When every ticket is merged, runs the thread gates on the thread branch. Tests that passed per ticket can fail together.
9. Brings the main branch in with a merge commit, opens the pull request with the evidence linked, tells the reviewer, and reports.

Never rebase a thread branch while a worker or the reviewer is open on it. A rebase replaces the commits the reviewer has already checked and strands every worker branch cut from the old ones.

Workers finish with exactly one of `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, `BLOCKED`. Workers do not dispatch agents and do not review their own work.

## Thread gates

A thread is not ready for its final review pass until all of these hold:

- build, tests and lint pass;
- run evidence exists for every ticket that requires it, captured from the running product at every size and configuration the spec names, committed under `docs/evidence/<thread>/`, and the master has looked at each capture;
- each such ticket has `docs/evidence/<thread>/<key>-checklist.md`: one row per function checklist item with the result, where it was run and the capture that shows it;
- nothing outside the thread's folders changed;
- commits and comments follow `conventions.md`, and the authorship check passes.

## Shared code is frozen

Threads do not edit shared code. A thread that needs a change asks you. You then either rule that it works around the gap, or make the change through a small pull request that gets a cross-provider review like any other, and tell every running thread to merge the main branch in.

## Watchdog

A hung agent looks the same as a busy one. Whoever dispatched an agent watches it, by role:

- **Workers and masters.** No output for 15 minutes: read the terminal (`orchestration worker-read`), then act on what you see. A long build or test run, or a wait on a shared lock, is left alone and checked again in 15 minutes. A permission prompt or a question is answered. A provider limit error triggers the quota rule in `dispatch.md`. A loop or a stall with no cause is stopped and the ticket is dispatched again, with a line in the brief on what went wrong. Two stalls on the same ticket mean the ticket is at fault: move it up a tier or split it.
- **Reviewers** are quiet between tickets by design. Check one only when it has not answered a commit range within 30 minutes.
- **Debaters** write once, at the end of a turn. A debater is stalled when its turn file is still missing 15 minutes after the others are in, or 45 minutes after the turn was sent if none are in. Message it in the same session; do not replace it.
- **Spikes** follow their own limit: you end a stand-in attempt at 20 minutes (`02-spike.md`), in the same session.

Masters apply this to their workers and reviewer; you apply it to masters, debaters and spikes. Record each stall in the ledger with its cause and how long it cost.

## While threads run

- Answer questions from masters quickly; a waiting master is an idle thread.
- Watch for quota exhaustion (`dispatch.md`).
- Recheck waiting threads whenever a thread finishes or a master reports.
