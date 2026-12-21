# Roadmap

Written 21 December 2026, before any code. Two founders, full time, building with AI agents. The dates are plans and will move. Each release has its own file in `.rstack/plans/` with the build order and what "done" means.

| Stage | Dates | What ships | Plan |
|---|---|---|---|
| Foundation | 22 Dec to 15 Jan | Monorepo, design system, auth, tenancy, jobs, CI, website shell | `foundation.md` |
| Release 1 | 18 Jan to 30 Apr | About 80 percent of the OS: every R1 row of the product map | `release-1.md` |
| Release 2 | 3 May to 30 Jul | The rest of the OS: every R2 row | `release-2.md` |
| Release 3 | 2 Aug to 28 Aug | Polish only | `release-3.md` |

## Release 1 in order

Riskiest first. The things that can sink the product are sending safely and the quality of research and drafts, so they come before the pipeline and the dashboards.

| Weeks | Area |
|---|---|
| 1 to 2 | Workspace: onboarding from a URL, ICP, playbook, settings, billing skeleton |
| 3 to 4 | Find: signal sources, companies, people, leads, enrichment, verification, scoring |
| 5 to 6 | Reach, part one: mailboxes, domain checks, the send service with every safety check |
| 7 to 8 | Reach, part two: research, drafting, sequences, the approval queue |
| 9 to 10 | Converse: inbox sync, classification, suggested replies, booking |
| 11 | Meet: calendar, briefs, follow-ups |
| 12 to 13 | Close: deals, pipeline, tasks, timeline, custom fields |
| 14 | Insights, notifications, Slack, webhooks, imports and exports |
| 15 | Website content, pricing, billing live, our admin page |
| 16 | Close-out: full browser walk, load test on the workers, docs |

## Honest notes

- Release 1 is large. Fifteen weeks for this scope assumes the foundation is solid and that each area is cut to its R1 rows without extras. If a week slips, the row moves to Release 2. The date does not move.
- From week 6 the founders use Revora to sell Revora. That is the first real test of every part and the source of the first customers.
- The first outside workspaces come in at week 10, once sending and the inbox work, on a private invite. Waiting for week 16 to show anyone would mean four months with no feedback.
- Release 3 exists so that polish is not squeezed out. No feature work is allowed in it, including "small" ones.

## What decides the dates

`docs/10-open-questions.md` lists what is not decided. The ones that can move a date are the enrichment and signal data providers, hosting, billing provider and the LinkedIn decision for Release 2.
