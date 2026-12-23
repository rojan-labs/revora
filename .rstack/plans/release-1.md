# Plan: Release 1, "The first safe send"

22 December 2026 to 12 March 2027. Foundation and the first complete run, from a signal to an approved message that leaves from a real mailbox and a reply that is seen. 22 rows of `docs/02-product-map.md`, 27 percent of the OS. In progress: the founders said go on 23 December 2026. Area 1 is built.

The riskiest parts of the product come first: sending safely, and the quality of research and drafts. Everything else waits until those two hold.

## Predicate

1. `pnpm install && pnpm db:up && pnpm dev` brings up the API, the worker and the app on a clean machine.
2. A second workspace cannot read the first one's data, proven by a test that fails if the tenant client is bypassed.
3. A job runs twice in a test and acts once. The outbox relay survives a crash in a test.
4. Every R1 row of the product map exists and works in the browser, or is listed under "Moved to Release 2" with the reason.
5. **End to end:** one synthetic workspace, on the Docker stack with fakes, goes through the whole R1 run: onboarding from a URL, ICP, a hiring signal, a lead with a score and its reasons, research, a draft, approval, send, a reply, and the sequence stopping. A Playwright test does it.
6. The founders' own workspace has done the same run with a real mailbox and real prospects.
7. The send service refuses, in tests, a suppressed address, an unverified address, a message over a cap, a message outside the window and a message with no unsubscribe path. A retried send sends nothing.
8. Every router has the two-workspace test and the permission test. Every job handler has the idempotency test.
9. Every AI purpose in this release (`onboarding.readSite`, `signal.judge`, `research.lead`, `draft.message`) has an evaluation set with refusal and injection cases, and a recorded pass against the real model.
10. `@revora/ui` has the tokens, the shell and the component list from `docs/07-design-system.md`, each with every state, on `/kitchen` in light and dark, and a founder has signed it off.
11. Every screen has its loading, empty, error, no-access and not-found states, and screenshots at 320, 390, 768 and 1440 in light and dark.
12. `pnpm check`, `pnpm build`, `pnpm size` and the integration tests pass. CI is green on `main`. The hook self-test passes.

## Decisions

| Decision | Why | A founder can say instead |
|---|---|---|
| Turborepo on pnpm, Node 24 | Founders, 21 December 2026 | |
| App on Vite with TanStack Router and Query | Same shape as admissions-os, smallest client | TanStack Start |
| Fastify 5 with tRPC 11 | tRPC's Fastify adapter needs Fastify 5 | |
| Prisma 6.19 on a MongoDB replica set | Prisma 7 has no MongoDB connector | |
| BullMQ on Redis with an outbox | Queues, schedules, rate limits and locks from one dependency | A MongoDB-backed queue |
| Sessions in cookies, our own auth | No vendor in the sign-in path | An auth provider |
| Vendors behind interfaces with fakes | No keys yet | |
| Email through the customer's own Google or Microsoft mailbox | Best delivery, no shared sending pool to burn | A sending provider |
| Every workspace is fixed at "a person approves each message" | Trust is the product. The selectable levels arrive in R2 | |
| One signal source in R1: hiring posts | One source is enough to prove the run. The other signals are R2 | |
| A slipped row moves to Release 2 | The date holds | Move the date |

## Areas, in build order

### Foundation, 22 December to 15 January

| # | Area | Verify |
|---|---|---|
| 1 | Repo: Turborepo, pnpm workspace, `packages/config` (tsconfig, eslint, prettier), `.env.example`, Docker Compose for MongoDB replica set and Redis, CI workflow, `scripts/check-deps.mjs` against the allowlist | `pnpm check` on an empty workspace, CI green |
| 2 | `packages/shared`: error codes, roles and permissions table, zod helpers, ID prefixes | unit tests |
| 3 | `packages/db`: schema for User, Session, Org, Membership, Invite, AuditEvent, OutboxEvent; `tenantDb`; seed with two synthetic workspaces | the isolation test |
| 4 | `apps/api` platform: Fastify, config loader, Pino with redaction, tRPC context, the three procedure types, error mapping, rate limit, CSRF | pipeline tests, a redaction test |
| 5 | Auth and workspaces: sign-up, sign-in, sessions, reset, Google sign-in, invites, roles | unit, two-workspace, browser |
| 6 | `packages/jobs` and `apps/worker`: queue registry, enqueue client, outbox relay, worker roles, scheduler with a lock, one sample job | idempotency test, relay crash test |
| 7 | `packages/ui`, part one: tokens, theme without flash, fonts, Button, inputs, Select, Combobox, Menu, Dialog, Sheet, Toast, Tooltip, Loader | `/kitchen`, both themes, keyboard |
| 8 | `packages/ui`, part two: AppFrame, Sidebar, CommandMenu, PageHeader, Table, List, SidePanel, states, icons, illustrations, transitions | `/kitchen`, 320 to 1440 |
| 9 | `apps/app` shell: router, tRPC client, query client, auth screens, empty Today, settings for workspace and members | browser walk |
| 10 | `packages/ai` and `packages/integrations` skeletons: the gateway with a fake model, interfaces and fakes for mailbox, enrichment | unit |
| 11 | `apps/website` shell: layout, theme switch, home page structure with real copy placeholders marked as drafts | build, no flash |
| 12 | Foundation close: README, docs in step, bundle budget script, a Playwright smoke test, a founder signs off `/kitchen` | predicate 1 to 3, 10 |

The design system is built before the first product screen. Areas 7 and 8 run the `design-eng` skill end to end, including the review pass and screenshots at four widths in both themes. A founder's comments go into `docs/design-learning-log.md` the moment they are made. The first 24 custom icons and 6 illustrations are part of area 8 and pass the SVG checks.

### The first run, 18 January to 12 March

| # | Area | Dates | Rows | Modules and jobs | Verify |
|---|---|---|---|---|---|
| 13 | Workspace: onboarding from a URL, ICP profiles, playbook, Today with approvals and replies, audit viewer | 18 to 22 Jan | Onboarding, ICP, Playbooks, Today, Audit log | `icp`, `orgs`, `audit`; `onboarding.readSite` | unit, two-workspace, evaluation, browser |
| 14 | Find, part one: hiring signal source and events, companies, people, leads | 25 to 29 Jan | Signal: hiring, Company and person records | `signals`, `companies`, `people`, `leads`; `signals.collect`, `signals.match` | job tests, browser with 10,000 rows |
| 15 | Find, part two: enrichment waterfall, email verification, scoring with reasons | 1 to 5 Feb | Enrichment, Verification, Scoring | `enrich.*`, `email.verify`, `signal.judge` | provider fakes, evaluation |
| 16 | Reach, part one: mailbox connection, domain checks, warm-up state, caps | 8 to 12 Feb | Mailboxes, Domain checks, Warm-up | `mailboxes`; `mailbox.health`, `domain.check` | OAuth with fakes, token encryption test |
| 17 | Reach, part two: the send service, send windows, suppression, unsubscribe, bounces and complaints | 15 to 19 Feb | Send windows and caps, Suppression | `messages`; `send.message` | predicate 7 |
| 18 | Reach, part three: research and facts, drafting, sequences with email steps, waits and stop on reply | 22 to 26 Feb | Research, Drafting, Sequences | `sequences`; `research.lead`, `draft.message` | evaluations, no-invented-facts check |
| 19 | Reach, part four: the approval queue with a keyboard path. Inbox sync, read side, stop on reply | 1 to 5 Mar | Approval queue, One inbox | `approvals`, `inbox`; `inbox.sync` | browser, keyboard only, audit rows, sync idempotency |
| 20 | Close-out: the full walk with fakes, then with the founders' mailbox, load test on the workers, docs, learning log | 8 to 12 Mar | | | the predicate |

## How each area runs

1. `build-feature` for the area: scope check, a short spec in the reply, risk gate.
2. Schema with `db-schema-change`, procedures with `trpc-procedure`, jobs with `background-job`, AI with `ai-feature`.
3. Screens with `frontend-screen`, which runs `design-eng` first. New nouns get an icon. New empty states get an illustration.
4. Tests named in `.claude/rules/testing.md`.
5. Reviewers: `security-reviewer` for areas 3, 4, 5, 16, 17 and 19. `deliverability-reviewer` for 16 to 19. `ai-evaluator` for 13, 15 and 18. `design-reviewer` and `sales-lead` for every area with a screen.
6. A browser walk on the Docker stack, then merge.

## Screens in Release 1

Auth. Onboarding. Today (approvals and replies). Signals (feed). Leads (table, side panel, full record). Sequences (list, editor, enrollments). Approvals. Inbox (thread list, thread, read only). Settings (workspace, members, ICP, playbook, mailboxes, domains, suppression, sending rules, audit).

## Not in Release 1

Billing, notifications, the other four signals, lists, CSV, reply actions, meetings, tasks, deals, insights, the website content and every R2 row onward. They wait, even where the code looks almost there.

## Moved to Release 2

Filled in as it happens, with the date and the reason.

## Blocked or waiting on a founder

- Open questions 2, 3, 4, 6, 9 and 10 in `docs/10-open-questions.md`. Defaults are in place.
