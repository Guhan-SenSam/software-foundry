# Phase 8: Review

Goal: the provider that did not build the thread judges it, using the code and the evidence from the running product, while it is being built.

## Rolling review

The reviewer starts when the thread starts and stays open until it merges. It works in its own worktree on the thread branch and is read-only apart from its findings file.

- **Per ticket.** Each time the master merges a ticket and names the commits, the reviewer pulls, reviews that ticket against its acceptance criteria and the spec, and appends findings to `.work/review/<thread>-findings.md`. Critical and Important findings go to the master at once, who fixes them while other tickets are still in progress.
- **Final pass.** When the pull request opens, the reviewer does one pass over what per-ticket review cannot see: how the tickets fit together, the thread gates, and the full run evidence. It also confirms each earlier finding is fixed. This pass produces the verdict.

Reviewing as the thread builds removes the wait for a cold reviewer at the end, and a fault in the first ticket is found before the other tickets copy it.

## Review package

For the final pass, build it with a script in the reviewer's worktree, at the pull request head:

- the diff against the main branch, binary files excluded, and a commit and file summary;
- the tickets with their acceptance criteria;
- the spec sections and debate outcomes that apply;
- **the run evidence**: captures at each size and configuration, and the function checklist results;
- the merged exemplar, for comparison.

The package never includes the master's own summary of how the work went.

## Reviewer brief

`templates/review-brief.md`. The same three passes apply to each ticket and to the final pass:

1. **Spec compliance.** Each acceptance criterion met by code the reviewer can point to. Thread stayed in its folders.
2. **Quality.** Correctness, lifecycle and concurrency, always-on rule violations, weak or missing tests, needless code.
3. **Run evidence.** Does each capture match the spec and the design laws at every size? Does each function checklist item have a real result? "Cannot verify" where evidence is missing, and missing evidence for a core function is itself an Important finding.

Findings are graded Critical, Important or Minor, each with location, what is wrong, why it matters and the smallest fix. The reviewer is read-only apart from its one output file and may run tests to confirm a claim.

For UI threads, also run the design skill's reviewer against the design contract, on the same captures.

After each round, add a ledger line with the reviewer, the verdict and the counts by grade.

## Fix loop

- Critical and Important go back to the thread master. Minor findings are logged and parked.
- The same reviewer checks each fix, scoped to the fix.
- At most two fix rounds per finding, and two after the final pass. After that you rule on each remaining finding and record it. "Fix the user-visible defect anyway" is a valid ruling; "accept and note" is another.

## Merge

Merge when the review is clean or every open finding has a ruling. Log the merge. Tell running threads if shared code changed.

## Your own changes

A change you make to shared code goes through the same review, however small. A small review costs minutes; a fault in shared code costs every thread that builds on it.
