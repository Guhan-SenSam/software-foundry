# Worker brief: <ticket key> <title>

**Where this fits:** <one line>

## Read

- `AGENTS.md`, the always-on rules and the "worker" paragraph
- <spec file, sections>
- <debate outcomes that apply, by number>

## Copy the pattern from

- <exemplar source file>
- <its test>
- <its config or manifest entry>

## Where you work

Your own worktree, on branch `thread/<thread>/<key>`. Other workers are building other tickets of this thread at the same time in their own worktrees. Commit only to your branch. Do not merge, rebase or touch the thread branch; the thread master merges your work.

## You may create or edit only

- <file list>

## Build

<What to build, expanded from the leaf entry: names, values, states, layout at each size. Enough that nothing is left to choose.>

## Done when

- <acceptance criteria from the ticket, each checkable>

## Run

```bash
<test command>
<evidence capture command>
```

Open each capture and compare it with the spec before reporting. Say in your report that you did.

## Report

Write `.work/<thread>/<key>-report.md`: what you built, commit ids, test output summary, evidence paths, anything you were unsure of.

Reply with one status line: `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT` or `BLOCKED`, then commit ids, a one-line test summary and any concerns. Do not dispatch other agents. If the brief and the spec conflict, stop and report `NEEDS_CONTEXT`.
