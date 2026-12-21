# Plan: Foundation

22 December 2026 to 15 January 2027. Nothing a customer sees, and everything Release 1 stands on. Not started. A founder says go.

## Predicate

1. `pnpm install && pnpm db:up && pnpm dev` brings up the API, the worker and the app on a clean machine.
2. A person can sign up, create a workspace, invite a second person, and sign out, in the browser.
3. A second workspace cannot read the first one's data, proven by a test that fails if the tenant client is bypassed.
4. A tRPC procedure, called from the app, writes a row and an outbox event in one transaction. The worker picks the job up, runs it twice in a test, and acts once.
5. `@revora/ui` has the tokens, the shell and the Release 1 component list from `docs/07-design-system.md`, each with every state, shown on a `/kitchen` route in light and dark.
6. The first 24 custom icons and 6 illustrations exist as SVG files and pass the SVG checks.
7. `pnpm check` and `pnpm build` pass locally and in CI. The hook self-test passes.
8. `apps/website` builds with a home page shell, the theme switch and no flash on load.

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

## Areas, in build order

| # | Area | Verify |
|---|---|---|
| 1 | Repo: Turborepo, pnpm workspace, `packages/config` (tsconfig, eslint, prettier), `.env.example`, Docker Compose for MongoDB replica set and Redis, CI workflow, `scripts/check-deps.mjs` against the allowlist | `pnpm check` on an empty workspace, CI green |
| 2 | `packages/shared`: error codes, roles and permissions table, zod helpers, ID prefixes | unit tests |
| 3 | `packages/db`: schema for User, Session, Org, Membership, Invite, AuditEvent, OutboxEvent; `tenantDb`; seed with two synthetic workspaces | the isolation test |
| 4 | `apps/api` platform: Fastify, config loader, Pino with redaction, tRPC context, the three procedure types, error mapping, rate limit, CSRF | pipeline tests, a redaction test |
| 5 | Auth and workspaces: sign-up, sign-in, sessions, reset, invites, roles | unit, two-workspace, browser |
| 6 | `packages/jobs` and `apps/worker`: queue registry, enqueue client, outbox relay, worker roles, scheduler with a lock, one sample job | idempotency test, relay crash test |
| 7 | `packages/ui`, part one: tokens, theme without flash, fonts, Button, inputs, Select, Combobox, Menu, Dialog, Sheet, Toast, Tooltip, Loader | `/kitchen`, both themes, keyboard |
| 8 | `packages/ui`, part two: AppFrame, Sidebar, CommandMenu, PageHeader, Table, List, SidePanel, states, icons, illustrations, transitions | `/kitchen`, 320 to 1440 |
| 9 | `apps/app` shell: router, tRPC client, query client, auth screens, empty Today, settings for workspace and members, appearance | browser walk |
| 10 | `packages/ai` and `packages/integrations` skeletons: the gateway with a fake model, interfaces and fakes for mailbox, calendar, enrichment, billing | unit |
| 11 | `apps/website` shell: layout, theme switch, home page structure with real copy placeholders marked as drafts | build, no flash |
| 12 | Close: README, docs brought in step, bundle budget script, a Playwright smoke test | the predicate |

## Order of design work

The design system is built before the first product screen. Areas 7 and 8 run the `design-eng` skill end to end, including the review pass and screenshots at four widths in both themes. A founder looks at `/kitchen` and signs off before Release 1 starts. Their comments go into `docs/design-learning-log.md` the moment they are made.

## Blocked or waiting on a founder

- Go to start.
- Open questions 4, 6 and 9 in `docs/10-open-questions.md`. Defaults are in place.
