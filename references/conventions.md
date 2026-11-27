# Commit and comment conventions

These apply to every agent that writes to the repository: you, masters and workers. Copy the two rule lists below into the project's `AGENTS.md` when you write it, so agents that never read this skill still follow them. Where the project already has its own conventions, those win.

## Commits

Use Conventional Commits:

```
<type>(<scope>): <summary>
```

- **Type:** `feat`, `fix`, `refactor`, `test`, `docs`, `build`, `ci`, `perf` or `chore`. Add `!` after the scope for a breaking change.
- **Scope:** the module or area touched, in lower case. Leave it out when the change is repository-wide.
- **Summary:** imperative, lower case, no full stop, 72 characters or fewer in total. It says what changed, not how the work went.
- **Body:** usually none. Add one only when the reason is not obvious from the diff, and then at most three short lines. No bullet lists of files, no restating the diff, no account of what was tried.
- **Footer:** the ticket reference on its own line, for example `Refs: ABC-123`. Nothing else.

Good:

```
feat(sync): retry failed uploads with backoff

Refs: ABC-123
```

```
fix(trips): stop elevation chart clipping below 400px

The chart assumed four stats per row.

Refs: ABC-131
```

Bad: `Updated files`, `feat: implement the sync module as described in the brief with tests and docs`, or any message with a paragraph per file.

One logical change per commit. Tests go in the same commit as the code they test.

## Authorship

Every commit is authored and committed by the user, and by nobody else.

- Commit with the repository's configured `user.name` and `user.email`. Never set or override them, and never pass `--author`.
- No agent or tool attribution anywhere: no `Co-Authored-By` trailer naming a model or tool, no "Generated with" line, no model name in the message. The same holds for pull request titles and descriptions.
- If the agent's tool adds attribution by default, turn it off for the run. In preflight, check each provider's CLI for such a setting and record what you set in `foundry.config.md`.

Check before every push:

```bash
git log origin/<main branch>..HEAD --format='%an <%ae> | %cn <%ce>%n%b' | sort -u
```

Every name and address must be the user's, and no body may carry an attribution line. Masters run this before opening a pull request; you run it before merging one. A commit that fails is rewritten on its own branch before it goes anywhere, never after it is merged.

## Code comments

Comment the way a careful engineer on the project would: rarely, and briefly.

- Write a comment only for what the code cannot say: a non-obvious reason, a constraint from outside, a trap for the next reader.
- One line where one line will do. Three lines is a long comment. A paragraph belongs in the spec or the commit body, not in the file.
- No comment that restates the code, narrates the change ("added this to fix"), names a ticket's history, or addresses the reader of the brief ("as requested").
- No banner blocks, no section dividers, no commented-out code.
- Public interfaces get the documentation comment the language's convention expects: one sentence on what it does, plus parameters only where their meaning is not plain from the name and type.
- Match the density of the surrounding file. If the project's files average one comment per screen, so does new code.

Reviewers treat violations as findings: Minor for an oversized or redundant comment or a malformed commit message; Important for agent attribution or a wrong author, since those must be fixed before merge.
