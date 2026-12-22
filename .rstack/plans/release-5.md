# Plan: Release 5, "More channels, more autonomy"

19 July to 20 August 2027. The rows that need a founder decision or earned trust: LinkedIn through a connected account, unattended sending, tracking, and meeting recording. 10 rows of `docs/02-product-map.md`, running total 81 of 81. After this release the map is the product. Starts when the Release 4 predicate passes and a founder says go.

These rows are last on purpose. Each one can hurt a customer's account, domain or reputation, and each is safer to build once real workspaces have shown how the earlier parts behave.

## Predicate

1. Every R5 row of the product map exists and works, or is listed under "Cut" with a founder's name and the reason.
2. Nothing on the product map is left untagged or unbuilt, except what is under "Cut". After this release the map is the product.
3. **End to end, with the agent in charge:** a synthetic workspace earns autonomy level 3, then runs the loop with no person touching it: a signal, a sent message within every guard rail, a reply classified, an auto-reply within the workspace's rules, a meeting recorded and summarised, and a follow-up drafted. A Playwright test does it. All earlier end-to-end tests still pass.
4. A workspace at autonomy level 3 cannot break any send-service rule, proven by tests that try. Level 3 is offered only to a workspace whose last 200 drafts were approved with few edits.
5. LinkedIn through a connected account exists only if a founder said yes in writing (open question 7). It sits behind a provider interface with caps, a kill switch per workspace, a threat model and plain risk wording to the customer. If the answer is no, the row is under "Cut" and the inbox row for LinkedIn messages goes with it.
6. Open and click tracking is off by default, and turning it on shows what it costs delivery.
7. The notetaker records only with the consent wording the legal review approved, and says so to the meeting's guests.
8. Every new AI purpose (`reply.auto`, `chat.workspace`, `meeting.summarise`, `proposal.draft`, `coaching.read`) has an evaluation set with refusal and injection cases and a recorded pass against the real model. Chat with the agent cannot read another workspace's data, proven by tests that try.
9. Every new router, job and screen meets the tests of Release 1.
10. `pnpm check`, `pnpm build`, `pnpm size` and the integration tests pass. CI is green on `main`.

## Decisions needed before the start

| Decision | Options | Default |
|---|---|---|
| LinkedIn through connected accounts | Build behind a provider interface with clear risk wording, or stay manual | Stay manual until a founder says yes in writing. The two LinkedIn rows are cut |
| Notetaker | A meeting bot vendor behind an interface, or upload a recording | Vendor behind an interface |
| The bar for autonomy level 3 | The last 200 drafts approved with few edits | That bar |
| What Release 4 users asked for most | Reorder the areas below to match | The order below |

## Areas, in build order

| # | Area | Dates | Rows | Verify |
|---|---|---|---|---|
| 1 | Carry-over from Release 4 | 19 Jul | | the Release 4 rows that moved |
| 2 | Meet: notetaker with transcript and summary, proposal and quote drafts | 19 to 30 Jul | Notetaker, Proposals | evaluations, consent wording |
| 3 | Insights: coaching from threads and transcripts | 26 to 30 Jul | Coaching | evaluations |
| 4 | Agents: full autonomy within guard rails, auto-reply within rules, chat with the agent over workspace data | 26 Jul to 6 Aug | Full autonomy, Auto-reply, Chat | predicate 4, injection evaluations, isolation tests |
| 5 | Reach: open and click tracking, off by default | 2 to 6 Aug | Tracking | the delivery-cost wording, deliverability review |
| 6 | LinkedIn through connected accounts, and LinkedIn messages in the inbox, if approved | 2 to 13 Aug | LinkedIn account, LinkedIn inbox | provider fake, caps, a kill switch per workspace |
| 7 | Website: comparison pages and a blog | 9 to 13 Aug | Comparison pages and blog | every claim cited and dated |
| 8 | Close-out: full walk, worker load test, docs, learning log | 16 to 20 Aug | | the predicate |

Two streams run at once, one per founder. Areas 2, 3 and 7 are one stream. Areas 4, 5 and 6 are the other.

## How each area runs

Same as Release 1. `deliverability-reviewer` for areas 4, 5 and 6. `security-reviewer` for areas 4 and 6. `ai-evaluator` for areas 2, 3 and 4. `sales-lead` for area 7.

## Rule for this release

Complete the map. A request that is not on the map goes to a founder, and the answer is usually "after Release 6".

## Cut

Filled in as it happens, with a founder's name, the date and the reason.
