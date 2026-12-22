# Roadmap

Written 21 December 2026 and restructured on 22 December 2026 into six releases, before any code. Two founders, full time, building with AI agents. The dates are plans and will move. Each release has its own file in `.rstack/plans/` with the build order and what "done" means. Foundation is the first part of Release 1.

| Release | Dates | Name | Rows | Running total | Plan |
|---|---|---|---|---|---|
| R1 | 22 Dec to 12 Mar | The first safe send. Foundation, then signal to approved send to a seen reply | 22 | 22 of 81, 27% | `release-1.md` |
| R2 | 15 Mar to 30 Apr | The conversation. Reply to meeting to follow-up, billing, first outside workspaces | 22 | 44 of 81, 54% | `release-2.md` |
| R3 | 3 May to 11 Jun | From meeting to deal. Pipeline, insights, platform, website. Public launch | 17 | **61 of 81, 75%** | `release-3.md` |
| R4 | 14 Jun to 16 Jul | Connect and scale. CRM sync, agency mode, SSO, MCP, the full admin portal | 10 | 71 of 81, 88% | `release-4.md` |
| R5 | 19 Jul to 20 Aug | More channels, more autonomy. LinkedIn, full autonomy, tracking, notetaker | 10 | 81 of 81, 100% | `release-5.md` |
| R6 | 23 Aug to 17 Sep | Polish only | 0 | 81 of 81 | `release-6.md` |

The 75 percent target is counted in rows of `docs/02-product-map.md`: 61 of 81 by the end of Release 3.

## Why this order

- **Release 1 is the riskiest part first.** Sending safely and the quality of research and drafts can sink the product, so they come before the pipeline and the dashboards.
- **Each release ends with a full end-to-end walk.** Release 1 ends at a reply seen. Release 2 ends at a follow-up after a held meeting. Release 3 ends at a won deal. The walk is a Playwright test and it stays in CI for every later release.
- **Release 3 ends at 75 percent and a public launch.** A small team can run its sales on it from signal to deal.
- **Release 4 and 5 hold the rows that cost the most or carry the most risk.** CRM sync, agency mode and SSO are large. Full autonomy, tracking and LinkedIn can hurt a customer's account or domain. They are last so real workspaces show how the earlier parts behave first.
- **Release 6 exists so that polish is not squeezed out.** No feature work is allowed in it, including "small" ones.

## Release 1 in order

| Dates | Area |
|---|---|
| 22 Dec to 15 Jan | Foundation: monorepo, design system, auth, tenancy, jobs, CI, website shell |
| 18 to 22 Jan | Workspace: onboarding from a URL, ICP, playbook, Today |
| 25 Jan to 5 Feb | Find: hiring signal, records, enrichment, verification, scoring |
| 8 to 19 Feb | Reach: mailboxes, domain checks, the send service with every safety check |
| 22 Feb to 5 Mar | Reach: research, drafting, sequences, the approval queue, inbox read side |
| 8 to 12 Mar | Close-out: full browser walk, load test on the workers, docs |

## Honest notes

- Counted in weeks of work the plan is longer than the old three-release plan. It ends on 17 September, not 28 August. Each release now has its own close-out walk, and five rows moved earlier so that 75 percent lands in Release 3. If the date must hold, the cut is in Releases 4 and 5, which are the rows nobody can use before the earlier ones work.
- If a week slips, the row moves to the next release. The date does not move.
- From the end of Release 1 the founders use Revora to sell Revora. That is the first real test of every part and the source of the first customers.
- The first outside workspaces come in from 29 March, in Release 2, on a private invite, once the inbox and our suspension page work. Billing is live at the end of Release 2.
- The bet in `.rstack/bets/os-release-1.md` is judged on 28 May 2027, four weeks after billing goes live and inside Release 3. If it trips the kill criterion, Release 4 does not start as planned.

## What decides the dates

`docs/10-open-questions.md` lists what is not decided. The ones that can move a date are the enrichment and signal data providers, hosting, the billing provider, the legal review before outside workspaces, and the LinkedIn decision for Release 5.
