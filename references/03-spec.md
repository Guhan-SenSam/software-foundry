# Phase 3: Contracts spec

Goal: a spec that the cheapest worker model can build from without guessing, written once.

## Write contracts in depth and leaves lightly

The debate will change the shared interfaces. Every feature specified in full before then has to be rewritten to match, so full detail goes only where many threads depend on it. Write in this order and stop where stated:

1. **Overview.** Scope, decision log, the list of every feature with an id and one line each.
2. **Architecture.** Modules, what may depend on what, where each kind of code lives.
3. **Shared contracts, in full.** Every interface, base class, shared component and data shape that more than one thread will use, as code to copy. Exact names, exact values.
4. **Design system, in full** (UI work). The rules as numbered laws a reviewer can cite, with measurements.
5. **Exemplars, in full.** Two or three features specified completely, chosen to cover the different kinds of feature. These become the skeleton in phase 6 and the pattern every worker copies.
6. **Leaf entries, one paragraph each.** What it shows or does, its data, its states, anything unusual. Thread masters expand these into briefs against the merged exemplars.
7. **Testing.** What evidence each kind of work must produce, and the gates a thread must pass. See "Evidence" below.

## Write for simple implementers

- Give the name, the value and the file. "A suitable timeout" is a decision left to the cheapest model.
- Show code for anything with a shape: signatures, a complete small example, the manifest or config entry.
- State the negative rules where a model will reach for the wrong default ("never X; use Y").
- Sketch layouts as ASCII at stated sizes, then do the arithmetic: widths, gaps and counts must add up. Layouts that were never summed are the most common fault a debater finds.

## Evidence

The testing section defines, for each kind of feature:

- the automated tests required;
- the run evidence required: what is captured from the running product, where (target or stand-in), and at which sizes or configurations. Always more than one size or configuration;
- the function checklist: each thing a user does with it, and the expected result. Results are recorded per ticket in `docs/evidence/<thread>/<key>-checklist.md`, one row per item: result, where it was run, and the capture that shows it.

## `AGENTS.md`

One file at the repository root, no provider-specific files. It holds what every agent needs every time: what the project is, what to read first, layout, commands, the always-on rules, and one paragraph each for worker, thread master and reviewer. Keep feature detail out of it. Include the commit, authorship and comment rules from `conventions.md` in full.

## Diagrams

Module dependencies, the main data flow and the main user flow, as a standalone HTML page under `docs/workflow/`, served to the user at its tailnet URL (`serving.md`).

If the product is a website or has a web front end, `AGENTS.md` also gives the one command that starts its dev server on the tailnet address, so the user and every agent reach the same URL.

## Plan outline

A local file `docs/workflow/plan-outline.md`: the threads you expect, what each owns, the order, the model per role. Titles only, no tickets yet. The debate needs it to argue cost and ordering; the tracker tickets are created after the debate so they are created once.

## Self-check before the debate

- Every name used in one file is defined in another, with the same spelling and signature.
- Every stated size has its arithmetic shown.
- Every `A` assumption has an owner (spike done, or skeleton).
- No section says "as appropriate", "etc." or "TBD".
