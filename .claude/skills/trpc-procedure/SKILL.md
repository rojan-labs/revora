---
name: trpc-procedure
description: Add or change a tRPC procedure or router in apps/api, with its schema, service, permission, tests and audit. Use for anything the app calls. Webhooks and OAuth callbacks are plain Fastify routes and follow the same checks.
---

# Add a tRPC procedure

## 1. Decide the shape

- Query or mutation. A query never changes data.
- Procedure type: `publicProcedure` (sign-in, invite acceptance), `authedProcedure` (a signed-in person, no workspace), `orgProcedure` (everything else).
- The permission it needs, from the table in `@revora/shared`. Add a permission there if none fits, with its roles.

## 2. Schema

Input and output are zod schemas in `packages/shared/src/schemas/<module>.ts`, exported for the app's forms too. Never `orgId` in an input. IDs are checked for shape. Lists take a cursor and a limit with a maximum.

## 3. Service

`apps/api/src/modules/<module>/<module>.service.ts`. The function takes the tenant `db` and typed arguments and returns a typed result. No Fastify, no tRPC types, no `process.env` inside it, so the worker can call it.

- Side effects that leave the process go through an `OutboxEvent` in the same transaction.
- A change to anything regulated in `docs/08-security-and-compliance.md` writes an `AuditEvent` in the same transaction.
- Errors are thrown as our typed errors with a code from `@revora/shared`. The platform maps them to tRPC errors. Never leak a raw database or vendor error.

## 4. Router

`<module>.router.ts` is thin: procedure type, `.meta({ permission })`, `.input()`, `.output()`, one service call. Register it in the app router.

## 5. Tests, in `<module>.test.ts`

1. Happy path.
2. Two workspaces: B cannot read, list or change A's record, and gets not-found, not forbidden.
3. Permission: each role that must be refused is refused.
4. Input: the schema rejects what it should.
5. The outbox row and the audit row exist after the change.

## 6. Check

`pnpm check`. Call it from the app or a test client. For anything touching auth, tokens, sending or exports, ask for the `security-reviewer` agent.

## Never

Accept `orgId` from input. Import `@prisma/client` outside `packages/db`. Enqueue a job from a router. Return a whole document when the screen needs five fields. Add a REST route for something the app calls.
