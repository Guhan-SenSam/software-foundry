# Software Foundry

An agent skill for building a feature or a whole project with agents from several model providers.

One orchestrator designs with the user and writes the contracts. A panel of debaters from the other providers, each with a different persona, challenges the plan before any code exists. Cheap workers then build in parallel under per-thread masters, and each thread is reviewed by a provider that did not build it, using evidence from the running product.

Two ideas shape it:

- **Prove it on the target before you scale it.** A thin slice of every risky integration runs where the product will really be used, before the parallel build starts.
- **A different provider checks the work.** Debate and review always come from a provider other than the author's.

## Requirements

- At least two model providers with agent CLIs. Model ids for Claude and Gemini are included; others are added as a row in `references/dispatch.md`.
- [Orca](https://github.com/stablyai/orca) for starting and watching agents. Outside Orca, record your launcher's commands in the project's `foundry.config.md`.
- An issue tracker the agents can write to, and a Git remote.
- Python 3 for the debate board script.
- Tailscale, so pages the run produces can be opened from your other devices. Without it the skill falls back to local files.

## Install

Clone this repository into your agent's skills directory, for example:

```bash
git clone https://github.com/Guhan-SenSam/software-foundry ~/.claude/skills/software-foundry
```

Then ask your agent for a software foundry build.

## Layout

```
SKILL.md        entry point: roster, phases, rules
references/     one file per phase, plus dispatch.md, conventions.md and serving.md
templates/      debate prompt and personas, master, worker and review briefs, project config
scripts/        debate_board.py: records the debate and renders the debate board
                serve_pages.sh: serves the run's pages on your tailnet
examples/       a sample debate record and board
```

## Phases

Preflight, design session, spike, contracts spec, debate, plan, skeleton, build, review, finish. The design session sets the job's scale (feature, product area or application), which decides how much of each phase runs.

## Status

Early. The skill was drafted from one full run and has not yet been run end to end in its current form.
