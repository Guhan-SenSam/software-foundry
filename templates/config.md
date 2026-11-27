# foundry.config.md

Project settings for the software-foundry skill. The orchestrator writes this in preflight; edit it freely.

## Providers

One row per provider available to this project. At least two.

| Provider | Agent name | Top | Mid | Cheapest |
|---|---|---|---|---|
| | | | | |

Cap: no agent above <model, effort>. Never dispatch on <excluded models>.

## Roles

| Role | Provider | Tier |
|---|---|---|
| Orchestrator | | session |
| Debater | <any other than the orchestrator's> | top |
| Thread masters | <rotation order> | top |
| Workers | <providers to spread across> | cheapest; mid when marked |
| Reviewers | <a provider other than the thread master's> | top |

## Launcher

Command to start a visible worker, to message it again, and how it reports back.

## Scale

Feature, product area or application, as agreed with the user in the design session.

## Tracker

Tool, team, project name and id.

## Targets and stand-ins

One block per target.

- Target:
- Agents may use it: <when, for what>
- Never on the target:
- Stand-in: <or "none" when the target itself can be tested directly>
- What the stand-in does not reproduce:

## Evidence

- Sizes and configurations every feature is captured at:
- Capture command:
- Lock wrapper for shared resources:
- Workers that may be working at once on this machine (W):
- Capture jobs at once (number of stand-ins):
- Shared build cache: <setting and location>

## Commits

- Git author: <user.name and user.email, as configured>
- Attribution settings turned off, per provider:

## Page serving

- Pages URL (tailnet): <http://machine.tailnet.ts.net:8765/>
- Product dev server command and URL, if the product is a website:
- HTTPS through `tailscale serve`: <enabled | not enabled | not needed>

## Design skill

Name, or none.

## User rules for this project

<Anything the user has said that every agent must follow.>
