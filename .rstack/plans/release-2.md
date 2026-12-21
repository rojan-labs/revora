# Plan: Release 2, "The complete OS"

3 May to 30 July 2027. The remaining 20 percent: every R2 row in `docs/02-product-map.md`, plus anything Release 1 moved here. Starts when the Release 1 predicate passes and a founder says go.

## Predicate

1. Every R2 row of the product map exists and works, or is listed under "Cut" with a founder's name and the reason.
2. Nothing on the product map is left untagged or unbuilt. After this release the map is the product.
3. Every new router, job and AI purpose meets the same tests as Release 1.
4. The public API has reference docs generated from the schemas and a test that fails when they drift.
5. A workspace at autonomy level 3 cannot break any send-service rule, proven by tests that try.
6. All checks pass and CI is green on `main`.

## Decisions needed before the start

| Decision | Options | Default |
|---|---|---|
| LinkedIn through connected accounts | Build behind a provider interface with clear risk wording to the customer, or stay manual | Stay manual until a founder says yes in writing |
| Notetaker | A meeting bot vendor behind an interface, or upload a recording | Vendor behind an interface |
| What Release 1 users asked for most | Reorder the areas below to match | The order below |

## Areas, in build order

| # | Area | Weeks | Verify |
|---|---|---|---|
| 1 | Carry-over from Release 1 | 1 | the Release 1 predicate rows that moved |
| 2 | CRM sync, two-way, with HubSpot and Salesforce: field mapping, conflict rules, a sync log | 2 to 3 | fakes, conflict table tests |
| 3 | Public API, API keys, the MCP server, Zapier and Make | 4 | contract tests, docs drift test |
| 4 | Signals: website visitors, custom rules, signals by webhook, lookalikes from won deals | 5 | job tests, evaluations |
| 5 | LinkedIn through connected accounts and LinkedIn in the inbox, if approved | 6 | provider fake, caps, a kill switch per workspace |
| 6 | Autonomy level 3, auto-reply within rules, chat with the agent over workspace data | 7 | predicate 5, injection evaluations |
| 7 | Notetaker, transcripts, summaries, coaching, proposal and quote drafts | 8 to 9 | evaluations, consent wording |
| 8 | Forecast, team activity, documents and e-signature hand-off | 10 | numbers checked against seeded data |
| 9 | Agency mode: many client workspaces, shared templates, client reports | 11 | isolation tests across client workspaces |
| 10 | `apps/admin`: support sessions, refunds, feature flags, abuse review | 12 | audit rows for every support action |
| 11 | SSO, SCIM, installable app, open and click tracking (off by default), calls and voicemail tasks | 12 to 13 | provider fakes |
| 12 | Website: comparison pages, blog. Close-out | 13 | the predicate |

## Rule for this release

Complete the map. A request that is not on the map goes to a founder, and the answer is usually "after Release 3".
