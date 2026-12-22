# Plan: Release 4, "Connect and scale"

14 June to 16 July 2027. Revora joins the tools a team already uses and grows to teams and agencies that run many workspaces. 10 rows of `docs/02-product-map.md`, running total 71 of 81, 88 percent. Starts when the Release 3 predicate passes, the bet's review on 28 May has been read, and a founder says go.

If the bet's kill criterion tripped on 28 May, this release does not start as planned. See `.rstack/bets/os-release-1.md`.

## Predicate

1. Every R4 row of the product map exists and works, or is listed under "Moved to Release 5" with the reason.
2. **End to end, across systems:** a synthetic workspace runs the Release 3 loop, and a won deal syncs to a fake HubSpot and a fake Salesforce, and a change made there syncs back, following the conflict table. A Playwright test does it. An agency login with two client workspaces runs the loop in each, and neither can see the other. The earlier end-to-end tests still pass.
3. The conflict rules of CRM sync have a table test for every field type and every direction.
4. Agency mode is separate workspaces under one login, proven by isolation tests across client workspaces. It is never one workspace with a client column.
5. The MCP server exposes only what the public API exposes, with the same permissions, and an injection test shows a tool result cannot change what the agent may do.
6. Support sessions in `apps/admin` are named, time-limited, visible to the workspace and audited. The admin app can read no contacts, messages or deals.
7. Every new router, job and AI purpose meets the tests of Release 1.
8. `pnpm check`, `pnpm build`, `pnpm size` and the integration tests pass. CI is green on `main`.

## Decisions needed before the start

| Decision | Options | Default |
|---|---|---|
| Which CRM first if time is short | HubSpot, Salesforce | HubSpot first, Salesforce behind it |
| Website visitor identification vendor | A vendor behind an interface | Vendor behind an interface, with a privacy review first |
| E-signature provider | A provider behind an interface | Hand-off only, no signing inside Revora |
| What Release 3 users asked for most | Reorder the areas below to match | The order below |

## Areas, in build order

| # | Area | Dates | Rows | Verify |
|---|---|---|---|---|
| 1 | Carry-over from Release 3 | 14 Jun | | the Release 3 rows that moved |
| 2 | CRM sync, two-way, with HubSpot and Salesforce: field mapping, conflict rules, a sync log | 14 to 25 Jun | CRM sync | fakes, conflict table tests |
| 3 | MCP server, Zapier and Make | 14 to 18 Jun | MCP, Zapier and Make | contract tests |
| 4 | Agency mode: many client workspaces under one login, shared templates, client reports. SSO and SCIM | 21 Jun to 2 Jul | Agency mode, SSO and SCIM | isolation tests across client workspaces |
| 5 | Close: forecast, documents and e-signature hand-off | 28 Jun to 2 Jul | Forecast, Documents | numbers checked against seeded data |
| 6 | Find: website visitors, lookalike search from won deals | 5 to 9 Jul | Visitors, Lookalike | job tests, evaluations, privacy review |
| 7 | `apps/admin`: support sessions, refunds, feature flags, abuse review | 5 to 9 Jul | Full portal | audit rows for every support action |
| 8 | Close-out: full walk, worker load test, docs, learning log | 12 to 16 Jul | | the predicate |

Two streams run at once, one per founder. Areas 2, 5 and 6 are one stream. Areas 3, 4 and 7 are the other.

## How each area runs

Same as Release 1. `security-reviewer` for areas 2, 3, 4, 6 and 7. `ai-evaluator` for area 6. `design-reviewer` and `sales-lead` for every area with a screen.

## Not in Release 4

LinkedIn through a connected account, tracking, auto-reply, full autonomy, the notetaker, proposals, chat with the agent, coaching and the comparison pages. They are Release 5.

## Moved to Release 5

Filled in as it happens, with the date and the reason.
