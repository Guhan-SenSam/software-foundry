# Phase 6: Skeleton

Goal: one thin, working slice through every risky part of the product, on the target, seen by the user, before parallel work starts.

Shared code that is built, tested and reviewed can still be wrong in ways only the target shows: an action that opens nothing, a permission that reads as missing, an integration that stays silent. Every feature built on it inherits the fault. The skeleton exists to find those faults while there is one feature to fix.

## What goes in

- The shared contracts from the spec.
- The exemplars: one complete feature per kind.
- One working example of each risky integration, even if rough: every outside system, every permission flow, every action that leaves the product, every background update path.
- The evidence tooling: the capture script, the function checklist runner, the lock wrapper.

## How

Thread 0, run like any other thread (phase 7), with the top model as master and mid-tier workers, since everything later copies this code.

Its gate is stricter than later threads:

1. Automated tests pass.
2. Run evidence at every size and configuration the spec names.
3. The function checklist passes **on the target**, run by an agent in the window the user allowed, or by the user.
4. Cross-provider review (phase 8), including the evidence.
5. **The user's five-minute check.** Give the user a short list: what to open, what to tap, what they should see. For a website, what to open is a tailnet URL (`serving.md`). Ask what is wrong. Fix what they find before the fan-out.

A fix made after the check goes through cross-provider review like any change to shared code. Then rerun, on the target, the function checklist items the fix touches. Tell the user what changed and where to look; do not ask for a second check unless they want one. Build threads are released only after that rerun passes.

If the target is not available, say so plainly and name each item that is therefore unproven. Those items stay open `A` assumptions, and every ticket that depends on one stays blocked in the tracker: a stand-in result copied into every feature is the failure this phase exists to prevent. Do not present stand-in results as proof.

The user may waive an assumption, since the target is theirs and may stay out of reach. A waiver is per assumption, names the tickets it unblocks, is recorded as a `D` decision, and is listed in the final report as never verified on the target. Put it to the user as a gate; do not assume it.

## After the skeleton merges

- Close the remaining `A` assumptions in the decision log, or change the spec where one was wrong.
- Update the master and worker brief templates to point at the merged exemplar code as the pattern to copy.
- Then release the build threads whose tickets are not blocked by an open assumption.
