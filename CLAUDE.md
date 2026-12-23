# Revora

An operating system for sales. A workspace says who it sells to. Revora finds companies with a reason to buy now, researches them, drafts the outreach, and a person approves it. Replies, meetings and deals live in the same place. We send messages in other people's names and hold their mailboxes and contacts. Treat every change as if a customer's prospect and a mailbox provider will both read it.

## Current phase: RELEASE 1, FOUNDATION IN PROGRESS

The founders said go on `.rstack/plans/release-1.md` on 23 December 2026. Foundation area 1 (the repository) is built. The other areas follow in the plan's order. Build only what the current plan and the matching rows of `docs/02-product-map.md` list. Work from a later release waits for the founders.

Six releases. Releases 1 to 3 ship 61 of the 81 rows of the product map, which is 75 percent of the OS. Releases 4 and 5 ship the other 20 rows and complete the map. Release 6 adds no features and polishes everything. Each release ends with a full end-to-end browser walk.

## Stack

Turborepo on pnpm. `apps/website`: Next.js. `apps/app`: Vite, React, TanStack Router and Query, tRPC client. `apps/api`: Node, Fastify, tRPC, Prisma 6 on MongoDB. `apps/worker`: BullMQ workers on Redis. `packages/db`, `shared`, `jobs`, `ai`, `integrations`, `ui`, `config`. TypeScript everywhere. Detail and reasons: `docs/03-architecture-and-stack.md`.

## Read before working

| If the task touches | Read first |
|---|---|
| Anything | `docs/00-vision-and-scope.md`, `docs/learning-log.md` |
| A feature | `docs/02-product-map.md`, `docs/01-personas-and-jobs.md` |
| Code structure, tRPC, modules | `docs/03-architecture-and-stack.md` |
| Data or schema | `docs/04-data-model.md` |
| Queues, workers, schedules | `docs/05-jobs-and-workers.md` |
| Anything that calls a model | `docs/06-ai-agents.md` |
| Any interface, icon, illustration or copy | `docs/07-design-system.md`, then the `design-eng` skill |
| Auth, mailboxes, sending, personal data | `docs/08-security-and-compliance.md` |
| What ships when | `docs/09-roadmap.md`, `.rstack/plans/` |
| Market facts | `docs/research/market.md` |

Rules in `.claude/rules/` load automatically and are binding. Terms are in `docs/glossary.md`.

## Non-negotiables

1. **Tenant isolation is absolute.** MongoDB has no row-level security. Every tenant model has `orgId`. Queries go through `tenantDb` from `@revora/db` and nothing else. `orgId` comes from the session or a validated job payload, never from request input.
2. **A person approves what leaves.** No message is sent, no reply is posted and no record is pushed to another system without a named person, unless the workspace has turned on an autonomy level that allows it and the audit log says so.
3. **No invented facts.** Every claim in a draft about a prospect traces to a stored source with a date. If there is no source, the sentence is not written.
4. **Sending is safe by construction.** Verified address, suppression check, unsubscribe path, per-mailbox limits and send windows are enforced in the send service, not in the caller.
5. **Secrets and tokens stay server side.** Mailbox and calendar tokens are encrypted at rest and never reach logs, the app, analytics or test fixtures. Fixtures are synthetic.
6. **Jobs are idempotent.** Every handler can run twice without sending twice, charging twice or writing twice.
7. **Every outbound action is audited** in the same transaction as the action.
8. **No guarantees in any text we ship.** We do not promise meetings, replies or revenue in the interface, in AI output or on the website.
9. **The UI goes through design-eng.** Every interface change, review and piece of UI feedback runs the `design-eng` skill. A hook reminds you. Do not skip it because the change looks small.

## How to work

- Start a feature with the `build-feature` skill. It runs the scope and risk checks in order.
- Use `design-eng` for any interface work, and run it the moment a founder comments on the UI. `frontend-screen` builds a screen, `add-icon` and `add-illustration` add SVG files.
- Use `trpc-procedure` for an API procedure, `background-job` for a queue or worker, `db-schema-change` for the schema, `ai-feature` for anything that calls a model, `write-tests` for tests.
- The `backend-engineer`, `frontend-engineer`, `worker-engineer` and `test-engineer` agents do the work. Reviewers only read: `security-reviewer`, `design-reviewer`, `deliverability-reviewer`, `sales-lead` (a sceptical buyer).
- No new package without a founder's approval. See `.claude/rules/dependencies.md`.
- When a belief changes, run `log-learning` in the same session.
- Prefer the simplest design that satisfies the docs. No speculative abstractions.
- Report honestly: what was done, what was verified and how, what was not.

## Writing style for docs and copy

Plain English. Short sentences. Say what the thing does. No hype, no filler, no "seamless", "robust", "leverage", "unlock", "supercharge". No em dashes or en dashes in interface copy.

## Git

No AI attribution in commits or pull requests. Do not commit or push unless asked. Never commit `.env*`, credentials, mailbox exports or real contact lists. Before any git or gh command, run it through `zsh -ic 'cd "<repo>" && <command>'` so the right account is active.

## Commands

These exist once the foundation plan has run. Node 24 and pnpm 10. Docker for MongoDB and Redis.

| Command | Does |
|---|---|
| `pnpm install` | Install. Only packages in `.claude/allowed-deps.json` |
| `pnpm db:up` | Start MongoDB (single-node replica set) and Redis in Docker |
| `pnpm db:generate` | Generate the Prisma client after a schema change |
| `pnpm db:push` | Sync the schema and indexes to the local database |
| `pnpm dev` | API, worker and app together through Turborepo |
| `pnpm dev:website` | The marketing site |
| `pnpm check` | Dependency allowlist, format, lint, type check, unit tests. Run before calling work done |
| `pnpm build` | Build everything |
| `pnpm size` | Check the app bundle against its budget |
| `python3 .claude/hooks/test-hooks.py` | Self-test of the guard hooks, after changing one |

Env files are created by the founders from `.env.example`. Agents never read or write them.
