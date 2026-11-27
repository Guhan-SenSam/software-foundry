# Dispatch

How agents are started, addressed and replaced. The rules apply to every provider and every tool. The provider table and the launcher commands are the parts to extend.

## Providers and tiers

Each provider has up to three tiers. Where a provider has no mid tier, use its top tier.

| Provider | Agent name | Top | Mid | Cheapest |
|---|---|---|---|---|
| Claude | `claude` | `claude-opus-5-5`, medium effort | `claude-sonnet-5-5` | `claude-haiku-5-5` |
| Gemini | `antigravity` | `gemini-4-neon-medium` | none | `gemini-4-hydrogen-medium` |
| Grok | `grok` | `grok-4.7` | none | `grok-4.7-build-fast` |

To add a provider, add a row here or in the project's `foundry.config.md`: its name, the agent name the launcher uses, and a model id per tier. Nothing else in the skill names a provider. The config file overrides this table.

## Choosing a provider for a role

- **Debaters:** at least three, one per persona, spread across the providers other than your own; with one such provider, all three run on it (`04-debate.md`).
- **Reviewer:** any provider other than the one that built the thread. With more than one candidate, pick the one with the most quota left, and spread reviews so no provider only reviews or only builds.
- **Thread masters:** rotate through the providers thread by thread.
- **Workers:** any provider's cheapest tier. A master may use workers from its own provider or from others.

## Launchers

Inside Orca, Orca is the only launcher. Every agent in the run, at every level of the tree and on every provider, starts with `worker-start` under the run created in preflight. Do not use a built-in subagent tool or a headless call for run work; thread masters follow the same rule for their workers.

Create one Orca task per phase and per thread (`orchestration task-create --task-title ... --parent <phase task> --deps '[...]'`) so the run has the same shape in Orca as in the plan. Do not create a task per ticket: tickets live in the tracker, and each worker dispatch shows as its own task. Give each worker a display name of the form `<role> · <thread> · <model>`.

```bash
"$ORCA_CLI_COMMAND" orchestration worker-start --environment local \
  --spec-file <brief path> --task-title "<title>" \
  --worktree new-child --name <name> --base-branch <main or thread branch> \
  --agent <agent name> --model <model id> [--effort medium] --keep-open
```

- `new-child` for a thread master (base: the main branch), for each of its workers (base: the thread branch) and for the thread's reviewer. The reviewer's own branch is unused: it checks out, detached, each commit the master names.
- `--keep-open` on anyone who will be messaged again: debaters, masters, reviewers, and workers until their ticket merges.
- Continue a conversation with `orchestration send --to dispatch:<id> --subject <s> --body <text>`.
- The worker reports with `worker_done`; end your turn and Orca wakes you. A worker that wrote a file may be read from disk before its report arrives; the report then carries nothing new.
- Each `send` to an open worker creates a new dispatch id. Release a worker with its latest id (`orchestration worker-release --dispatch <latest id>`); an earlier id answers "ownership transferred" and closes nothing.

Questions for the user that block work become gates (`orchestration gate-create --task <id> --question ... --options '[...]'`) and are also put to the user in chat, since Orca shows gates only through a plugin such as Orchestra.

Outside Orca, a project records its launcher's equivalent commands in `foundry.config.md`. What matters is that the agent has a shell, runs in a named worktree, can be messaged again, and is visible to the user.

## Quota rule

A provider can run out mid-run, and every agent on it stops at once.

- When a worker dies or goes silent, read the provider's error for the reset time before anything else. Do not trust a small probe call: a probe can succeed while real work still fails.
- **Building moves.** Reassign the stalled master's remaining tickets to a master on a provider that still has quota. Log it, and send the thread's reviewer the new master's dispatch id.
- **Reviewing keeps the cross-provider rule.** If the planned reviewer's provider is out, use another provider that did not build the thread. If the only such provider is out, queue the review and keep other threads moving. Never let a thread be reviewed by the provider that built it.
- After any reassignment, check each affected thread still has a reviewer from a different provider, and update the parallel-work file.

## Resuming after an interruption

When you, or a replacement for you, pick a run up with no memory of it, read in this order:

1. `foundry.config.md`: providers, scale, targets, tracker.
2. The Orca run: `orchestration run-show`, `task-list` and `worker-list` give the phase, the threads and which workers are still open.
3. The tracker: which tickets are done, in progress or blocked. This is the only place blockers are stored.
4. `docs/workflow/ledger.md`: rulings, review rounds, merges, stalls, and the last gate met.
5. Git: `git worktree list` and the `thread/*` branches show what is merged into each thread. Each reviewer's worktree holds `.work/review/<thread>-findings.md`, and each master's holds `.work/<thread>/ledger.md` and the briefs.

Then, per thread: an open master or reviewer is messaged for its state and carries on. One that is gone is replaced with a new worker in the same worktree, given the same brief plus the ledger and findings paths. A ticket marked in progress with no open worker is dispatched again on its existing branch. Nothing already merged is redone.

A replaced master resumes the same way from its own ledger.

## Briefs are files

Every dispatch names a brief file. The dispatch text itself is a few lines: who you are, where the brief is, the safety rules worth repeating, and how to report.
