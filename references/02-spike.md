# Phase 2: Spike

Goal: turn the risky assumptions (`A1..An`) into facts before anyone designs on top of them.

## What to spike

Anything where being wrong changes the architecture or the look:

- Versions: does the chosen toolchain build at all, together?
- Platform limits: what the host really allows (fonts, colours, background work, memory, permissions).
- Integrations: each outside system the product depends on, once, end to end.
- Rendering: the main visual technique, on the target or the nearest stand-in.

## How

- Dispatch one agent per independent question, top model at medium effort. Throwaway code goes in `reference/spike/`, marked read-only in `AGENTS.md`.
- Each spike reports: the question, what was run and where (target or stand-in), the result, and the code that proved it.
- Ask the user for a short window on the target if a question is about the target's own behaviour. Ask once, with all such questions batched.
- If a stand-in cannot be made to work in 20 minutes, drop it and pick another. A stand-in is a means; do not spend the spike debugging it. You hold that clock: end the attempt at 20 minutes in the same session.

## Visual round (UI work only)

After the technical spikes, produce three to six concrete options built with the constraints the spike found, at real size, as a page under `docs/workflow/` that the user opens at its tailnet URL (`serving.md`). The user picks one, or asks once for a revision or a combination. A revised option is built the same way as the originals, at real size and under the spike's constraints, before it can be chosen; there is one revise round. Record the choice as a `D` decision and the chosen option as the design contract.

Use the design skill recorded in the config for this round. If none is installed, suggest the user install `impeccable`, and carry on without one if they decline.

## Output

Update the decision log: each `A` becomes a fact with a pointer to the spike code, or is replaced by a new decision. An assumption about how the target behaves is closed only by a run on the target; a stand-in result leaves it open. Anything still unverified stays an `A`, is assigned to the skeleton, and names the integration it concerns so that phase 5 can block the tickets that depend on it.
