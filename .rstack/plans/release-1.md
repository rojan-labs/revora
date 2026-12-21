# Plan: Release 1, "The whole run, with a person in charge"

18 January to 30 April 2027. About 80 percent of the OS. Scope is every R1 row in `docs/02-product-map.md`. Starts after the foundation predicate passes and a founder says go.

## Predicate

1. Every R1 row of the product map exists and works in the browser, or is listed under "Moved to Release 2" with the reason.
2. One synthetic workspace goes through the whole run on the Docker stack with fakes: signal, lead, research, draft, approval, send, reply, classification, meeting, deal won. A Playwright test does it.
3. The founders' own workspace has done the same run with real mailboxes and real prospects.
4. The send service refuses, in tests, a suppressed address, an unverified address, a message over a cap, a message outside the window and a message with no unsubscribe path.
5. Every router has the two-workspace test and the permission test. Every job handler has the idempotency test.
6. Every AI purpose has an evaluation set with refusal and injection cases, and a recorded pass against the real model.
7. Every screen has its loading, empty, error, no-access and not-found states with an illustration, and screenshots at 320, 390, 768 and 1440 in light and dark.
8. `pnpm check`, `pnpm build`, `pnpm size` and the integration tests pass. CI is green on `main`.

## Decisions

| Decision | Why | A founder can say instead |
|---|---|---|
| Email through the customer's own Google or Microsoft mailbox | Best delivery, no shared sending pool to burn | A sending provider |
| LinkedIn steps are manual tasks | LinkedIn forbids automation, and Artisan was banned in January 2026 | Connected accounts, in Release 2 |
| Approval on by default, autonomy up to level 2 | Trust is the product | |
| Open and click tracking left out | It hurts delivery | Release 2, off by default |
| Outside workspaces from week 10 by invite | Feedback before the scope is frozen | Wait for week 16 |
| A slipped row moves to Release 2 | The date holds | Move the date |

## Areas, in build order

Riskiest first.

| # | Area | Weeks | Modules and jobs | Verify |
|---|---|---|---|---|
| 1 | Workspace: onboarding from a URL, ICP profiles, playbook, Today, notifications, billing skeleton, audit viewer | 1 to 2 | `icp`, `orgs`, `notifications`, `billing`, `audit`; `onboarding.readSite` | unit, two-workspace, evaluation, browser |
| 2 | Find: signal sources and events, companies, people, leads, lists, saved views | 3 | `signals`, `companies`, `people`, `leads`, `lists`; `signals.collect`, `signals.match` | job tests, browser with 10,000 rows |
| 3 | Find: enrichment waterfall, email verification, scoring with reasons, CSV import and export | 4 | `imports`; `enrich.*`, `email.verify`, `import.csv` | provider fakes, row results |
| 4 | Reach: mailbox connection, domain checks, warm-up state, caps | 5 | `mailboxes`; `mailbox.health`, `domain.check` | OAuth with fakes, token encryption test |
| 5 | Reach: the send service, suppression, unsubscribe, bounces and complaints | 6 | `messages`; `send.message` | predicate 4 |
| 6 | Reach: research and facts, drafting, sequences with branches and manual tasks, A/B | 7 | `sequences`; `research.lead`, `draft.message` | evaluations, no-invented-facts check |
| 7 | Reach: the approval queue with a keyboard path, autonomy levels 0 to 2, agent run log | 8 | `approvals`, `agents` | browser, keyboard only, audit rows |
| 8 | Converse: inbox sync, threads, classification, suggested replies, snooze, assign, notes | 9 to 10 | `inbox`; `inbox.sync`, `reply.classify`, `reply.suggest` | sync idempotency, evaluations |
| 9 | Meet: calendar connection, booking link, meeting record, brief, follow-up | 11 | `meetings`; `calendar.sync`, `meeting.brief`, `followup.draft` | fakes, browser |
| 10 | Close: deals board and table, stages, tasks, timeline, custom fields, next-step nudges | 12 to 13 | `deals`, `tasks`, `activities`; `deal.nudge` | drag and keyboard, 5,000 deals |
| 11 | Insights: funnel, what led to meetings, mailbox health | 14 | `insights`; `usage.rollup` | numbers checked against seeded data |
| 12 | Platform: Slack, outgoing webhooks, daily digest | 14 | `integrations`; `webhook.deliver`, `notify.*`, `digest.daily` | signature tests |
| 13 | Website content, pricing, billing live, our admin page | 15 | `apps/website`, `billing` | build, browser, a real test payment |
| 14 | Close-out: full walk, worker load test, docs, learning log | 16 | | the predicate |

## How each area runs

1. `build-feature` for the area: scope check, a short spec in the reply, risk gate.
2. Schema with `db-schema-change`, procedures with `trpc-procedure`, jobs with `background-job`, AI with `ai-feature`.
3. Screens with `frontend-screen`, which runs `design-eng` first. New nouns get an icon. New empty states get an illustration.
4. Tests named in `.claude/rules/testing.md`.
5. Reviewers: `security-reviewer` for areas 4, 5, 8 and 13, `deliverability-reviewer` for 4 to 7, `ai-evaluator` for 1, 6, 8 and 9, `design-reviewer` and `sales-lead` for every area with a screen.
6. A browser walk on the Docker stack, then merge.

## Screens in Release 1

Today. Signals (feed, source settings). Leads (table, side panel, full record). Companies. People. Lists. Sequences (list, editor, enrollments). Approvals. Inbox (thread list, thread, composer). Meetings (list, record, brief). Pipeline (board, table, deal record). Tasks. Insights (funnel, signals, mailboxes). Settings (workspace, members, ICP, playbook, mailboxes, domains, suppression, sending rules, autonomy, integrations, billing, appearance, audit). Onboarding. Auth. Our admin page.

## Moved to Release 2

Filled in as it happens, with the date and the reason.

## Blocked or waiting on a founder

- Open questions 2, 3, 5, 8 and 10 in `docs/10-open-questions.md`.
