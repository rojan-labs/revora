# Plan: Release 3, "From meeting to deal"

3 May to 11 June 2027. The pipeline, the insights, the platform pieces and the website content. This release finishes 75 percent of the OS: 17 rows of `docs/02-product-map.md`, running total 61 of 81. It ends with the public launch of everything built so far. Starts when the Release 2 predicate passes and a founder says go.

## Predicate

1. Every R3 row of the product map exists and works in the browser, or is listed under "Moved to Release 4" with the reason.
2. **End to end, the whole loop:** one synthetic workspace goes from a signal to a won deal. Signal, lead, research, draft, approval, send, reply, classification, suggested answer, booked meeting, brief, held meeting, follow-up, deal created, deal moved to won, and the funnel shows it. A Playwright test does it. The Release 1 and 2 tests still pass.
3. The founders' own workspace runs its sales on Revora. At least one outside workspace has sent approved messages for two weeks.
4. At least 61 of the 81 rows are shipped. The count is checked against the product map, not remembered.
5. Numbers in Insights are checked against seeded data and agree to the unit.
6. The public API has reference docs generated from the schemas and a test that fails when they drift. Outgoing webhooks and Slack messages have signature and replay tests.
7. The website has real content on every page, every claim passes `.claude/rules/claims-and-wording.md`, and the `sales-lead` agent has read it as a sceptical buyer.
8. Every new router, job and AI purpose meets the tests of Release 1. `deal.nextStep` has an evaluation set.
9. Every new screen has all its states and screenshots at 320, 390, 768 and 1440 in light and dark.
10. `pnpm check`, `pnpm build`, `pnpm size` and the integration tests pass. CI is green on `main`.

## Decisions

| Decision | Why | A founder can say instead |
|---|---|---|
| Public launch at the end of this release | 75 percent of the OS is a product a small team can use end to end | Keep it on invite until Release 4 |
| The bet is judged on 28 May, inside this release | Billing has been live since Release 2. See `.rstack/bets/os-release-1.md` | |
| Public API ships here, read and write on workspace data only | Webhooks and Slack already need the same schemas | |
| A slipped row moves to Release 4 | The date holds | Move the date |

## Areas, in build order

| # | Area | Dates | Rows | Modules and jobs | Verify |
|---|---|---|---|---|---|
| 1 | Carry-over from Release 2 | 3 May | | | the Release 2 rows that moved |
| 2 | Close: deals on a board and in a table, stages, companies, people, the activity timeline, custom fields, next-step nudges | 3 to 14 May | Deals, Companies and timeline, Custom fields, Nudges | `deals`, `activities`; `deal.nudge`, `deal.nextStep` | drag and keyboard, 5,000 deals, evaluations |
| 3 | Insights: funnel, what led to meetings, mailbox health, team activity | 17 to 21 May | Funnel, Which signals, Mailbox health, Team activity | `insights`; `usage.rollup` | numbers checked against seeded data |
| 4 | Platform: Slack notifications, outgoing webhooks, the public API and API keys, the daily digest | 17 to 28 May | Slack, Webhooks, Public API | `integrations`; `webhook.deliver`, `digest.daily` | signature tests, docs drift test |
| 5 | Find and reach extras: custom signals, calls and voicemail tasks with scripts | 24 to 28 May | Custom signal, Calls | `signals`, `tasks` | job tests, browser |
| 6 | App polish rows: command menu and shortcuts across every action, appearance density and accent, the installable app | 31 May to 4 Jun | Command menu, Appearance, Installable app | `apps/app` | keyboard walk, a phone |
| 7 | Website: home, product, pricing, security, about, legal, changelog | 31 May to 4 Jun | Website | `apps/website` | build, no flash, claims check |
| 8 | Close-out and launch: full walk, worker load test, docs, learning log, bet readout | 7 to 11 Jun | | | the predicate |

## How each area runs

Same as Release 1. `security-reviewer` for area 4. `ai-evaluator` for area 2. `sales-lead` for area 7 and for pricing. `design-reviewer` for every area with a screen.

## Screens added in Release 3

Pipeline (board, table, deal record). Companies and people (full records with the timeline). Insights (funnel, signals, mailboxes, team). Settings (custom fields, API keys, webhooks, Slack, appearance). The website pages.

## Not in Release 3

CRM sync, forecast, documents, the MCP server, Zapier and Make, agency mode, SSO and every row tagged R4 or R5.

## Moved to Release 4

Filled in as it happens, with the date and the reason.

## Blocked or waiting on a founder

- Pricing and plan limits for the website (open question 5).
- A founder reads the bet readout on 28 May.
