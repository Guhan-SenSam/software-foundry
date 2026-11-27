# Phase 4: Debate

Goal: other providers find the faults in the spec and plan outline while they are still cheap to fix. It is the cheapest phase per fault found: a few read-only agents for a handful of turns, against faults that would otherwise surface in every thread.

## The panel

The panel always has at least three debaters, one per persona, drawn from every provider except your own. Each is a separate visible worker on its provider's top tier at medium effort, kept open for the whole debate so later turns do not start cold. Debaters are read-only.

Every debater reads the whole spec and plan outline. What differs between them is the persona.

## Personas

`templates/debate-personas.md` defines three: the Minimalist, the Breaker and the Advocate. Each looks for a different kind of fault, and their interests pull against each other: the Minimalist wants less, the Breaker wants more proof, the Advocate wants more care for the person using the product. That tension is deliberate. It keeps debaters from raising the same points twice, and it means a weak point from one is challenged by another before you spend a reply on it.

Assign personas when you dispatch, one per debater:

| Other providers | Panel |
|---|---|
| 1 | Three debaters on that provider, one persona each |
| 2 | Three debaters, one persona each: two on one provider, one on the other |
| 3 | Three debaters, one per provider, one persona each |
| 4 or more | One debater per provider; the first three take one persona each, and each further debater repeats a persona |

Debaters on the same provider are separate workers with separate briefs. They do not share a session, and each sees the others' points only through the shared file in turn 2.

Each debater gets `templates/debate-system.md` with its persona's section pasted in.

## Turns

At most ten turns. All debaters work in parallel within a turn. The debate ends as soon as no point is open, so most debates finish well short of the cap.

1. **Raise.** Each debater raises up to five points (three at feature scale) through its persona, most important first, each with evidence and a concrete proposal.
2. **Cross-examine.** You reply to every point: ACCEPT, PARTIAL or HOLD, with the exact change you will make. Write all points and your replies to one file, `docs/workflow/debate/round-1.md`, and send every debater its path. Each debater then:
   - answers your reply on its own points: ACCEPT, PARTIAL or DISPUTE;
   - gives one line on each point raised by another debater: SUPPORT or OPPOSE, with the reason from its own persona;
   - may raise faults in what you proposed.
3. **Continue.** While any point is open, repeat: you reply to the open points only, in the next file (`round-2.md`, `round-3.md`, ...), and each debater answers as in turn 2. Closed points are not reopened. Stop when nothing is open.
4. **Settle, turn 10.** If the cap is reached, each debater gives its final stance on every point still open and the debate ends.

Rules:

- User decisions (`D`) are closed. Your own decisions (`O`) and everything else are open.
- Do not defend a choice because you made it; defend it only with a reason nobody on the panel has answered.
- **Your last reply introduces no new design.** Anything you propose in your last reply is never checked by the panel, and replacement designs written mid-debate have faults as often as the originals. The debate is not over while a proposal of yours is unanswered; only at the cap, send that single item back for a one-line check.
- A debater silent for 15 minutes is read and acted on, as in the watchdog rule in `07-build.md`.
- **A turn must move something.** If a turn ends with every open point in the same position as the turn before, stop and decide the open points as held. Repeating positions costs a full panel turn and changes nothing.

## How a point is decided

Consensus is reached per point, between you and the panel:

- **Accepted:** you accept it, or you accept it in part and the debater who raised it agrees.
- **Dropped:** another debater opposes it and the one who raised it withdraws. Record it as held, with the opposing reason. This costs you nothing, which is the point of the personas.
- **Held:** you still hold when the debate ends. Your position stands.
- **Held against the panel:** you hold and every debater still disputes. Your position stands, and the point is listed for the user at the end of the phase with both sides in two lines each. Three personas with opposed interests agreeing against you is the strongest signal the debate produces.

## Record for the user

Before the first turn, start the debate board: `scripts/debate_board.py init --project ... --run <id>`, then open `docs/workflow/debate-board.html` in an Orca browser tab (`orca tab create --url file://<path>`) and tell the user it is there. The page reloads itself.

Record the debate as it happens, so the board shows each point as a tree of every participant's stance:

- `point <persona> <id>` for each point raised, with its kind, claim and proposal, and `--by "<provider> · <model>"`. A point raised against one of your replies takes `--parent <id>` and shows as a branch of that point.
- `reply <persona> <id>` for each answer: yours, the raising debater's, and each other debater's support or opposition. Give the stance (accept, partial, hold, dispute) and one or two sentences in the speaker's own terms. Record another debater's SUPPORT as accept and OPPOSE as dispute, and start the text with the word.
- `outcome <persona> <id>` when the point closes: the verdict (accepted, partial, held) and the exact change made.

Keep every text short enough to read at a glance. The full transcripts stay in the debaters' terminals.

## Reconcile

Debaters can agree to changes that contradict each other. Before touching the spec:

1. List every accepted change side by side.
2. Resolve each contradiction and each change that touches the same contract twice.
3. Write `docs/workflow/debate-outcomes.md`: one numbered, binding list.
4. Apply the list to the spec and the plan outline, then rerun the phase 3 self-check.

The outcomes file stays binding for the whole run. Briefs cite it.
