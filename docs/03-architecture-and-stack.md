# Architecture and stack

Decided 21 December 2026 by the founders. Changes to this file are their own change, with a reason.

## Stack

| Layer | Choice | Note |
|---|---|---|
| Monorepo | Turborepo on a pnpm 10 workspace, Node 24, TypeScript | Package scope `@revora/` |
| Website | Next.js App Router in `apps/website` | Marketing only. Shares `@revora/ui` tokens and illustrations, nothing else |
| App | Vite, React 19, TanStack Router and TanStack Query in `apps/app` | The founders said "TanStack Query". We pair it with TanStack Router on Vite, the same shape as admissions-os. TanStack Start is the alternative if server rendering is ever wanted |
| API | Node, Fastify 5, tRPC 11 in `apps/api` | tRPC for everything the app calls. Plain Fastify routes only for webhooks, OAuth callbacks, tracking and health |
| Client data | `@trpc/tanstack-react-query` | The older `@trpc/react-query` is deprecated |
| Database | MongoDB through Prisma 6.19 in `packages/db` | Prisma 7 has no MongoDB connector. Stay on 6.x until it does. MongoDB runs as a replica set, also locally, because Prisma transactions need one |
| Jobs | BullMQ on Redis, workers in `apps/worker` | Redis is new infrastructure. It also backs rate limits and locks |
| Validation | Zod, shared in `packages/shared` | One schema per input, used by the router and the form |
| UI | Tailwind CSS 4, Radix primitives with shadcn patterns, `motion`, `cmdk`, `sonner`, all inside `packages/ui` | Our code, tuned to `docs/07-design-system.md` |
| Icons and illustrations | Custom SVG files in `packages/ui`, lucide for generic shapes | |
| AI | Anthropic SDK, only inside `packages/ai` | Model IDs are configuration |
| Tests | Vitest for units and integration, Playwright for browser walks | |
| Logs | Pino with redaction | |

## Repository layout

```
apps/
  website/     Next.js marketing site
  app/         the product, Vite + TanStack Router + Query + tRPC client
  api/         Fastify + tRPC routers, webhooks, OAuth callbacks
  worker/      BullMQ workers and the scheduler
  admin/       our own portal for tenants, plans and support (Release 4; a minimal page inside the API ships in Release 2)
packages/
  db/          Prisma schema, the tenant-scoped client, seed
  shared/      zod schemas, permissions, error codes, constants
  jobs/        queue names, payload schemas, the enqueue client
  ai/          model gateway, prompts, evaluations
  integrations/ mailboxes, calendars, enrichment, LinkedIn, CRM, Slack, billing, each behind an interface with a fake
  ui/          tokens, components, shell, icons, illustrations, transitions
  config/      shared tsconfig, eslint and tailwind presets
docs/          product, architecture and design docs
.rstack/       bets, plans, lessons, decisions
.claude/       rules, skills, agents, hooks for AI agents
```

## Request path

1. The app calls a tRPC procedure through the typed client. No `fetch` in screens.
2. Fastify runs the pipeline: request id, rate limit, session cookie, CSRF check.
3. The procedure type decides access. `publicProcedure` for sign-in and invites. `authedProcedure` for a signed-in person. `orgProcedure` for anything that belongs to a workspace.
4. `orgProcedure` reads `orgId` from the session, checks membership and the permission named on the procedure, and puts a tenant-scoped `db` into the context.
5. The router validates input with a schema from `@revora/shared`, calls a service, returns a typed result.
6. A change that must cause background work writes an outbox row in the same transaction. A relay moves outbox rows to BullMQ.

## API modules

`apps/api/src/modules/<name>/` holds `<name>.router.ts`, `<name>.service.ts`, `<name>.test.ts`. Routers are thin. Services hold the rules and take the tenant `db` as an argument, so the worker can call the same service.

`apps/api/src/platform/` holds what every module uses: `http` (Fastify set-up, webhooks), `trpc` (context, procedure types, error mapping), `auth`, `logger`, `config`. Only `platform/config` reads `process.env`.

Modules for Releases 1 to 3, each added in the release that ships its first row: `auth`, `orgs`, `members`, `billing`, `icp`, `signals`, `companies`, `people`, `leads`, `lists`, `mailboxes`, `sequences`, `messages`, `approvals`, `inbox`, `meetings`, `deals`, `tasks`, `activities`, `agents`, `insights`, `imports`, `notifications`, `integrations`, `audit`.

## Tenant isolation

MongoDB will not stop one workspace reading another's rows. Our code is the only barrier.

- Every tenant model has `orgId` and an index that starts with it.
- Only `packages/db` imports `@prisma/client`. It exports `tenantDb(orgId)`, a client extension that adds `orgId` to every read and write and refuses a query without it.
- `orgId` comes from the session in the API and from the validated job payload in the worker. Never from request input.
- Every router has a two-workspace test: workspace B cannot read, change or list anything of workspace A.

## Jobs and workers

Detail in `docs/05-jobs-and-workers.md`. Short version: one BullMQ queue per kind of work, a zod payload per job in `packages/jobs`, every payload carries `orgId` and an idempotency key, every handler is safe to run twice, and sending has its own worker process so a slow research job never delays a reply.

## What runs where

| Process | Scales by | Holds |
|---|---|---|
| `website` | CDN | nothing |
| `app` | CDN, static build | nothing |
| `api` | instances behind a load balancer | sessions in MongoDB |
| `worker` (general) | queue depth | research, enrichment, signals, drafting, classification, briefs, digests |
| `worker` (send) | number of connected mailboxes | sending and inbox sync, with per-mailbox rate limits |
| `scheduler` | one instance with a lock | repeatable jobs |
| MongoDB | replica set | all product data |
| Redis | one instance, persistence on | queues, rate limits, locks |

Hosting is an open question in `docs/10-open-questions.md`. Local development uses Docker Compose for MongoDB and Redis.

## Rules that keep it simple

- One way to do each thing: one HTTP client (the tRPC client), one validator, one date approach (`Intl` and `Temporal` where available), one state tool (TanStack Query for server state, component state for the rest).
- A vendor is always behind an interface in `packages/integrations` with a fake for tests. No module calls a vendor SDK directly.
- No new package without a founder's approval. See `.claude/rules/dependencies.md`.
- Money is integer minor units. Times are UTC in storage and shown in the workspace time zone.
