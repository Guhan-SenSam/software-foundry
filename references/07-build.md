# Phase 7: Build

Goal: every thread delivers a pull request with passing gates and run evidence, with as many threads running at once as the limits table allows.

```
orchestrator
  └─ thread master (top model), own worktree and branch
       ├─ workers (cheapest or mid model), one per ticket, in parallel, each in its own worktree
       └─ reviewer (another provider's top model), open for the whole thread
```

## Starting a thread

- New worktree, branch `thread/<name>` from the main branch.
- Start the thread's reviewer at the same time, in its own worktree on the same branch, with the review brief (phase 8). It stays open until the thread merges.
- The dispatch is short: the thread's name, its branch, its folders, and the path to the master brief (`templates/master-brief.md`, filled in for the project). Use a script so every thread starts the same way.
- Dispatch against the thread's Orca task, with a display name of the form `master · <thread> · <model>`.

Start every thread in a batch at the same moment. Do not wait for one to finish before starting the next unless the limits table says so.

## What the master does

1. Reads its tickets, the spec sections they name, the debate outcomes and the merged exemplar code.
2. Expands each leaf entry into a worker brief (`templates/worker-brief.md`): where the ticket fits, what to read, the exemplar files to copy from, the files it may touch, acceptance criteria, commands to run, the report path, the status contract.
3. Runs the scaffold ticket first, alone, and merges it into the thread branch.
4. Dispatches every unblocked ticket at once, up to the worker limit: one worker per ticket, model named, each in a child worktree on its own branch `thread/<name>/<key>` cut from the thread branch. Spreads tickets across the providers' cheapest tiers. As workers finish, dispatches the tickets they unblock.
5. As each worker finishes: reads the report, runs the ticket's tests itself, looks at the run evidence. Sends back specific fixes or fixes a trivial thing itself. Then merges the ticket's branch into the thread branch, removes its worktree and tells the reviewer which commits landed. A merge conflict means two tickets shared a file: resolve it, and record it in the ledger as a planning fault.
6. When every ticket is merged, runs the thread gates on the thread branch. Tests that passed per ticket can fail together.
7. **Self-checks against the reviewer's checklist** (the three passes in `templates/review-brief.md`) and fixes what it finds. This removes most first-round findings and a full review cycle.
8. Rebases on the main branch, opens the pull request with the evidence linked, and reports.

Workers finish with exactly one of `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, `BLOCKED`. Workers do not dispatch agents and do not review their own work.

## Thread gates

A thread is not ready for review until all of these hold:

- build, tests and lint pass;
- run evidence exists for every feature, captured from the running product at every size and configuration the spec names, and the master has looked at each capture;
- the function checklist for each feature has a result per item, with where it was run;
- nothing outside the thread's folders changed;
- commits and comments follow `conventions.md`, and the authorship check passes.

## Shared code is frozen

Threads do not edit shared code. A thread that needs a change asks you. You then either rule that it works around the gap, or make the change through a small pull request that gets a cross-provider review like any other, and tell every running thread to rebase.

## Watchdog

A hung agent looks the same as a busy one. Whoever dispatched an agent watches it:

- If a worker has produced no output for 15 minutes, read its terminal (`orchestration worker-read`). Do not wait for it to report.
- Then act on what you see: a long build or test run is left alone and checked again in 15 minutes; a permission prompt or a question is answered; a provider limit error triggers the quota rule in `dispatch.md`; a loop or a stall with no cause is stopped and the ticket is dispatched again, with a line in the brief on what went wrong.
- Two stalls on the same ticket mean the ticket is at fault. Move it up a tier or split it.

Masters apply this to their workers and reviewer; you apply it to masters and debaters. Record each stall in the ledger with its cause and how long it cost.

## While threads run

- Answer questions from masters quickly; a waiting master is an idle thread.
- Watch for quota exhaustion (`dispatch.md`).
- Pass each reviewer's findings to its master as they arrive. Do not hold them for the end of the thread.
