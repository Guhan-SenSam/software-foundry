# Phase 4: Debate

Goal: other providers find the faults in the spec and plan outline while they are still cheap to fix. It is the cheapest phase per fault found: a few read-only agents for a handful of turns, against faults that would otherwise surface in every thread.

## The panel

The panel always has at least three debaters, one per persona, drawn from every provider except your own. Each is a separate visible worker on its provider's top tier at medium effort, kept open for the whole debate so later turns do not start cold. Debaters are read-only apart from one output file per turn.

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

Each debater gets `templates/debate-system.md` with its persona's section pasted in and the full list of closed decisions. Go through the conversation with the user before you write that list: a user decision you forget to list will be argued against, and a turn is spent finding that out.

## Turns

At most ten turns. All debaters work in parallel within a turn. Each writes its turn to a file, `docs/workflow/debate/turn<N>-<persona>.md`, and reports the path.

1. **Raise.** Each debater raises up to five points (three at feature scale) through its persona, most important first, each with evidence and a concrete proposal.
2. **Cross-examine.** You reply to every point: ACCEPT, PARTIAL or HOLD, with the exact change you will make. Write all points and your replies to one file, `docs/workflow/debate/round-1.md`, and send every debater its path. Each debater then:
   - answers your reply on its own points: ACCEPT, PARTIAL or DISPUTE;
   - gives one line on each point raised by another debater: SUPPORT or OPPOSE, with the reason from its own persona;
   - may raise faults in what you proposed.
3. **Narrow.** You reply again in `round-2.md`, closing every point where the debater who raised it has accepted and listing only the points still open. Debaters answer on those, one line each, and may name a real fault in a closed outcome.
4. **Close.** From here on there are no further rounds on closed outcomes. For each fault a debater names in one, you accept the fix or hold, record it, and move on. Points still open get further turns, up to the cap, only while a turn changes someone's position.

Rules:

- User decisions (`D`) are closed. Your own decisions (`O`) and everything else are open.
- Do not defend a choice because you made it; defend it only with a reason nobody on the panel has answered. When a debater shows your reason was wrong, say so, even if you still hold for another reason.
- **Why the debate must be closed by you.** A persona told to assume the plan is wrong will find something in every reply, each smaller than the last. "Nothing is open" may therefore never arrive. After turn 3, a new fault in a closed outcome gets a decision from you, not another panel turn.
- **A turn must move something.** If a turn ends with every open point in the same position as the turn before, stop and decide the open points as held.
- **Say what was never checked.** Any change you make in your final replies has not been seen by the panel. List those changes for the user at the end of the phase.

## How a point is decided

Consensus is reached per point, between you and the panel:

- **Accepted:** you accept it, or you accept it in part and the debater who raised it agrees.
- **Withdrawn:** another debater opposes it and the one who raised it withdraws. This costs you nothing, which is the point of the personas.
- **Held:** you still hold when the debate ends. Your position stands.
- **Held against the panel:** you hold and every debater's last stance on the point is a dispute. Your position still stands, but three personas with opposed interests agreeing against you is the strongest signal the debate produces, so it goes to the user (below). The board marks these by itself.

## The user's gate

If any point ends held against the panel, stop before reconciling and put each one to the user as a gate: the point, your position and the panel's, two lines each, with your position as the recommended option. This is the only time the debate waits for the user.

If the user overrides your hold, the replacement goes to the whole panel for one line each, the lines are shown to the user, and the user confirms or withdraws the override. The result is recorded as a user decision.

## Record for the user

Before the first turn, start the debate board: `scripts/debate_board.py init --project ... --run <id>`, then open `docs/workflow/debate-board.html` in an Orca browser tab (`orca tab create --url file://<path>`) and tell the user it is there. The page reloads itself.

The board has a picker of every point, grouped by persona, and draws the selected point as a flow: the claim, your reply, each other persona's answer, and the outcome.

Record once per turn, with one command: write the turn as JSON and run `scripts/debate_board.py apply <file>`. The file holds any of three lists:

```json
{
  "points":   [{"id": "B1", "persona": "Breaker", "by": "Grok · grok-4.7", "kind": "risk",
                "claim": "...", "proposal": "...", "parent": ""}],
  "replies":  [{"id": "B1", "by": "Orchestrator", "role": "orchestrator", "stance": "partial", "text": "..."},
               {"id": "B1", "by": "Gemini · neon", "persona": "Minimalist", "role": "debater",
                "stance": "accept", "text": "SUPPORT: ..."}],
  "outcomes": [{"id": "B1", "verdict": "accepted", "change": "..."}]
}
```

- Point ids are unique across the whole debate; prefix them with the persona's initial.
- A point raised against one of your replies names the original in `parent` and is linked from it.
- Stances are accept, partial, hold or dispute. Record another debater's SUPPORT as accept and OPPOSE as dispute, and start the text with the word.
- Verdicts are accepted, partial, held or withdrawn.
- Keep every text to one or two sentences in the speaker's own terms. The full turns stay in the turn files.

The `point`, `reply` and `outcome` commands change a single entry and are for corrections.

## Reconcile

Debaters can agree to changes that contradict each other. Before touching the spec:

1. Write `docs/workflow/debate-outcomes.md`: every accepted change, numbered, each naming the file and section it changes.
2. Resolve each contradiction and each change that touches the same section twice.
3. Apply the list to the spec and the plan outline.
4. Reread each changed section against its outcome and confirm it now says the new thing and nothing of the old. Then rerun the phase 3 self-check.

After this the spec and the plan outline are the only binding text. The outcomes file is a record for the user; no brief cites it and no agent needs to read it.
