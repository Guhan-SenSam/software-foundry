# Phase 8: Review

Goal: the provider that did not build the thread judges it, using the code and the evidence from the running product, while it is being built.

## Rolling review

The reviewer starts when the thread starts and stays open until it merges. It has its own worktree and is read-only apart from its findings files.

- **Per ticket.** Each time something lands on the thread branch, the master sends the reviewer the commit range, the new tip and the paths of the briefs involved. The reviewer checks out exactly that tip, detached (`git checkout --detach <sha>`), reviews the range against the brief's acceptance criteria and the spec, and appends findings to `.work/review/<thread>-findings.md` in its worktree. It never pulls and never checks out the thread branch itself, which the master's worktree holds.
- **Findings go straight to the master.** The reviewer sends Critical and Important findings to the master with `orchestration send --to dispatch:<master id>`, and the master replies the same way when one is fixed. Both briefs carry the other's dispatch id. If a master is replaced, tell the reviewer the new id.
- **Final pass.** When the pull request opens, the reviewer checks out its head and does one pass over what per-ticket review cannot see: how the tickets fit together, the thread gates, and the whole of `docs/evidence/<thread>/` at that commit, not a list of files someone chose. It also confirms each earlier finding is fixed. This pass produces the verdict.

Reviewing as the thread builds removes the wait for a cold reviewer at the end, and a fault in the first ticket is found before the other tickets copy it.

## Reviewer brief

`templates/review-brief.md`. The same three passes apply to each ticket and to the final pass:

1. **Spec compliance.** Each acceptance criterion met by code the reviewer can point to. Work stayed in its files.
2. **Quality.** Correctness, lifecycle and concurrency, always-on rule violations, weak or missing tests, needless code, and the commit and comment conventions.
3. **Run evidence.** Does each capture match the spec and the design laws at every size? Does each function checklist row have a real result? "Cannot verify" where evidence is missing, and missing evidence for a core function is itself an Important finding.

Findings are graded Critical, Important or Minor, each with location, what is wrong, why it matters and the smallest fix. The reviewer may run tests to confirm a claim. It never receives the master's opinion of the work.

For UI threads, also run the design skill's reviewer against the design contract, on the same captures.

## Verdicts

Two only:

- **APPROVE:** no Critical or Important finding is open. Minor findings may remain; they are listed as parked.
- **REQUEST CHANGES:** at least one Critical or Important finding is open.

## Fix loop

- Critical and Important go back to the thread master. Minor findings are logged and parked.
- The same reviewer checks each fix, scoped to the fix.
- At most two fix rounds per finding, and two after the final pass. After that you rule on each remaining finding and record it. "Fix the user-visible defect anyway" is a valid ruling; "accept and note" is another.
- The findings file holds the state of the loop: each finding's grade, round count and whether it is open. It is git-ignored but on disk, so a resumed session reads it from the reviewer's worktree.

Add a ledger line after each round with the reviewer, the verdict and the counts by grade.

## Merge

Merge when the verdict is APPROVE or every open finding has a ruling. Then:

1. Copy the reviewer's findings file to `docs/workflow/reviews/<thread>.md` on the main branch, in your own commit. The fix loop has ended, so the copy is final; the report in phase 9 takes round counts and parked Minors from it.
2. Log the merge.
3. Release the reviewer and the master, using each one's latest dispatch id.
4. Tell running threads to merge the main branch in if shared code changed, and recheck waiting threads.

## Your own changes

A change you make to shared code goes through the same review, however small. A small review costs minutes; a fault in shared code costs every thread that builds on it.
