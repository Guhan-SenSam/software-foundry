# Phase 1: Design session

Goal: the size of the job is settled, and every decision that only the user can make is made and recorded, before the spec is written.

## Before asking anything

Research first. Read the repository, the platform's current documentation and any reference product the user named. A question you could have answered by reading wastes a round.

## Set the scale

From the request and the research, judge how large the job is. Weigh:

- how much code it implies, and how many modules or services;
- the intended architecture, and whether it exists already or must be designed;
- how many targets and clients it must run on;
- the framework, chosen or still open;
- who will use it and how many of them;
- how reliable the service must be, and what a failure costs.

Then place it in one of three scales:

| Scale | What it is | Typical signs |
|---|---|---|
| **Feature** | An addition or change inside a product that already runs | Existing architecture and contracts; one or two modules touched; one thread of work |
| **Product area** | A new subsystem, or a small product | A few new contracts; two to four threads; one or two targets |
| **Application** | A full product built from little or nothing | Architecture to design; many modules; five or more threads; several targets or strict reliability needs |

State the scale and your reasons to the user in the first question round, with your choice as the recommended option. The user's answer is final. Record it in `foundry.config.md` and as decision `D1`.

Scale does not change how carefully the work is done. It changes two things: how involved the user is, and how much process the job carries.

### How scale changes the user's part

- **Feature:** you make most decisions yourself, sometimes all of them, and record them as `O` decisions. Ask only what you cannot default.
- **Product area:** ask about scope, the main flows and anything costly to reverse.
- **Application:** put more to the user, and tell them at the start that this is how the session will run and why. On a large job the questions are also how the user comes to understand what is being built, and how you come to understand what they want.

### How scale changes the process

| Phase | Feature | Product area | Application |
|---|---|---|---|
| 1 Design session | 2 to 3 rounds | 4 to 5 rounds | 6 to 8 rounds or more |
| 2 Spike | Only if an assumption is unverified | Yes | Yes |
| 3 Spec | One file: the contract changes and the feature in full | Contracts, one exemplar, leaf entries | Full: contracts, two or three exemplars, leaf entries |
| 4 Debate | Three debaters, up to 3 points each | Three debaters, up to 5 points each | Full panel, up to 5 points each |
| 5 Plan | Tickets only, in one thread; no parallel-work file | Tickets and a parallel-work file | Tickets and a parallel-work file |
| 6 Skeleton | The first ticket, proven on the target before the rest start. The existing product is the skeleton | Yes | Yes |
| 7 Build | One thread, with you as its master | Two to four threads, each with a master | Five or more threads, in batches, each with a master |
| 8 Review | Rolling review of the one thread | Per thread | Per thread |
| 9 Finish | Function run of the feature and of what it touches | Full | Full |

The round counts are guides, not limits: go above them when the job needs it. If the job turns out larger than the scale you set, say so, raise the scale and tell the user what that adds.

## The first round: targets

Open the first round with the targets, together with the scale:

- What are the targets (devices, browsers, environments)? There may be more than one.
- When may agents use each one, and what must they never do on it?
- What is the closest stand-in for each, and what does it not reproduce (real data, vendor software, real accounts)?

Some targets need no stand-in. A browser on this machine is the target itself and can be tested directly; record the stand-in as "none". Write the answers into `foundry.config.md`. The gaps between each stand-in and its target become the function checklist in phase 6.

## Question rounds

- Use the multiple-choice tool. Up to four questions per round, grouped by topic.
- First option is your recommendation, marked as such, with one line on why. A free-text answer is always available.
- What becomes a question and what you decide yourself follows the scale, as above. At every scale, ask only where the answer changes what gets built, and list what you defaulted in the decision log as orchestrator decisions.
- Cover, in this order: the targets and the scale; scope and what is out; architecture and module layout; stack and versions; data sources and permissions; the main flows; testing and what counts as proof.
- Stop when a round would contain only questions you can default.

## UI questions wait for the spike

Do not ask the user to choose a typeface, a rendering technique or a layout system until phase 2 has shown it works on the target. A choice the platform cannot deliver has to be taken back to the user and made again.

Ask about taste now (references they like, what they dislike). Ask them to choose between concrete visual options in phase 2.

## Output

`docs/spec/00-overview.md` opens with the decision log:

- `D1..Dn` the user's decisions, starting with the scale. Closed: the debate may not reopen them.
- `O1..On` your own decisions. Open to the debate.
- `A1..An` assumptions you have not verified. Each must be closed by the spike or by the skeleton, and names which.
