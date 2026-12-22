# Plan: Release 2, "The conversation"

15 March to 30 April 2027. From a reply to a held meeting and a follow-up, plus the rest of the Find sources, billing, and the first outside workspaces. 22 rows of `docs/02-product-map.md`, running total 44 of 81, 54 percent. Starts when the Release 1 predicate passes and a founder says go.

## Predicate

1. Every R2 row of the product map exists and works in the browser, or is listed under "Moved to Release 3" with the reason.
2. **End to end:** the Release 1 run plus the reply half. A synthetic workspace goes from a signal to a sent message, a reply classified as interested, a suggested answer a person sends, a proposed time, a booked meeting, a brief, a held meeting, and a follow-up draft. A Playwright test does it. The Release 1 test still passes.
3. An outside workspace has signed up, connected a mailbox, paid with a real card and approved a first message. Billing is live.
4. A founder can suspend a workspace from our admin page, and the audit log shows who did it.
5. The legal review of the sending rules table is done, or a founder has written down why not (open question 8). This happens before the first outside workspace.
6. Every new router has the two-workspace and permission tests. Every new job has the idempotency test. Every AI purpose (`reply.classify`, `reply.suggest`, `meeting.brief`, `followup.draft`) has an evaluation set with refusal and injection cases and a recorded pass against the real model.
7. Every new screen has all its states and screenshots at 320, 390, 768 and 1440 in light and dark.
8. `pnpm check`, `pnpm build`, `pnpm size` and the integration tests pass. CI is green on `main`.

## Decisions

| Decision | Why | A founder can say instead |
|---|---|---|
| Outside workspaces by invite from the third week | Feedback before the scope is frozen. Needs the inbox and suspension in place first | Wait for the end of the release |
| LinkedIn steps are manual tasks | LinkedIn forbids automation, and Artisan was banned in January 2026 | Connected accounts, in Release 5 |
| Autonomy levels 0 to 2 selectable here | The default stays "approve each" | |
| Reply actions are always sent by a person | No auto-reply before Release 5 | |
| Billing provider behind an interface | Open question 5 | |
| A slipped row moves to Release 3 | The date holds | Move the date |

## Areas, in build order

| # | Area | Dates | Rows | Modules and jobs | Verify |
|---|---|---|---|---|---|
| 1 | Carry-over from Release 1 | 15 Mar | | | the Release 1 rows that moved |
| 2 | Converse: reply classification, suggested replies, booking link and time proposals, snooze, assign, notes. Sequence branches on reply | 15 to 26 Mar | Classification, Suggested replies, Booking, Snooze and notes | `inbox`; `reply.classify`, `reply.suggest` | evaluations, injection cases, browser |
| 3 | Our minimal admin: tenants, plans, usage, suspension. The legal review of the sending rules | 22 to 26 Mar | Minimal admin | `apps/api` scripts and one protected page | audit rows for every action |
| 4 | Agents: the run log, autonomy levels 0 to 2 per workspace and per sequence | 29 Mar to 2 Apr | Run log, Autonomy level | `agents` | every level change audited, the send service checks hold at every level |
| 5 | Meet: calendar connection, meeting record, brief, follow-up draft | 29 Mar to 9 Apr | Calendar, Meeting record, Brief, Follow-up | `meetings`; `calendar.sync`, `meeting.brief`, `followup.draft` | fakes, browser |
| 6 | Tasks and reminders. Manual-task steps in sequences. LinkedIn steps as manual tasks. A/B variants | 5 to 9 Apr | Tasks, LinkedIn manual, A/B | `tasks`, `sequences` | browser, A/B split test |
| 7 | Find: funding and news, job changes, technology change, public posts. Lists and saved views. CSV import and export | 12 to 23 Apr | four signals, Lists, CSV | `signals`, `lists`, `imports`; `signals.collect`, `import.csv` | job tests, row results, 10,000 rows |
| 8 | Notifications in app and by email. Billing: plans, trial, card, invoices, usage | 12 to 23 Apr | Notifications, Billing | `notifications`, `billing`; `notify.*`, `usage.rollup` | a real test payment, webhook signature tests |
| 9 | Close-out: full walk, worker load test, docs, learning log | 26 to 30 Apr | | | the predicate |

Outside workspaces can be invited from 29 March, once areas 2 and 3 pass.

## How each area runs

Same as Release 1. `security-reviewer` for areas 2, 3, 8. `deliverability-reviewer` for 2 and 6. `ai-evaluator` for 2 and 5. `design-reviewer` and `sales-lead` for every area with a screen.

## Screens added in Release 2

Inbox (classes, suggested reply, booking, snooze, assign, notes). Meetings (list, record, brief). Tasks. Lists. Settings (autonomy, notifications, billing, calendar). Our admin page.

## Not in Release 2

Deals, pipeline, insights, Slack, webhooks, the public API, the website content and every row tagged R3 onward.

## Moved to Release 3

Filled in as it happens, with the date and the reason.

## Blocked or waiting on a founder

- Open questions 5 and 8 in `docs/10-open-questions.md`.
- The first outside invitations.
