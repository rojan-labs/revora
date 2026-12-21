---
paths:
  - "apps/api/**"
  - "packages/db/**"
  - "packages/shared/**"
  - "packages/integrations/**"
---

# Backend rules

Stack: Node 24, Fastify 5, tRPC 11, Prisma 6 on MongoDB, Pino, Zod. Read `multi-tenancy.md` and `security.md` first. They outrank this file.

## Structure

```
apps/api/src/platform/   http, trpc, auth, logger, config
apps/api/src/modules/    one folder per business area
packages/db/             Prisma schema, tenantDb, seed
packages/shared/         zod schemas, permissions, error codes, constants
packages/integrations/   one folder per vendor kind, each with an interface and a fake
```

- `platform/` knows nothing about business areas. `modules/` build on `platform/`.
- A module is imported only through its `index.ts`. No reaching into another module's files.
- Only `platform/config` reads `process.env`. Only `packages/db` imports `@prisma/client`. Only `platform/logger` imports `pino`. Only `packages/ai` imports the model SDK.

## A module

- `<name>.router.ts`: procedures only. Declare the type and permission, validate, call the service, return. No business rules.
- `<name>.service.ts`: the rules. Functions take the tenant `db` and the actor as arguments. No Fastify or tRPC types. The worker calls the same functions.
- `<name>.test.ts`: beside the code.
- Schemas for input and output come from `@revora/shared`, so the form in the app uses the same one.

## Errors

- Expected failures throw a `TRPCError` built by the helpers in `platform/trpc`, with an error code from `@revora/shared`. The client switches on the code, never on the message.
- Not found, or found in another workspace: `NOT_FOUND`.
- Never catch an error to return a success. Never swallow a tenant-scope error.

## Lists

- Cursor pagination only: `where` on indexed fields starting with `orgId`, a stable `orderBy`, `take: limit + 1` to detect the next page. Never `skip` on a large collection. Never load "all" of anything.
- `select` only the fields the output schema returns.
- No query inside a loop. Load related records in one query with `in`.

## Side effects go through the outbox

- A change that must cause background work writes an outbox row in the same transaction as the change. A relay moves outbox rows to BullMQ.
- A router never enqueues a job directly and never calls a vendor or a model inside a request. See `jobs.md`.
- A mutation writes its audit event in the same transaction.

## Prisma on MongoDB

- Prisma is pinned to 6.x. Prisma 7 has no MongoDB connector. Do not upgrade it.
- MongoDB runs as a replica set, also locally. Prisma transactions need one.
- There is no `prisma migrate` on MongoDB. Change `schema.prisma` with the `db-schema-change` skill, then `pnpm db:push`. Never with a flag that drops data.
- Every index starts with `orgId`. Add an index with the query that needs it, in the same change.
- No unbounded arrays inside a document. Messages of a thread, steps run for a lead, activities of a deal are their own collections with a reference. An embedded array is for a small fixed set, such as the stages of a pipeline.
- To match an optional field that is not set, filter on `OR: [{ field: { isSet: false } }, { field: null }]`. `{ field: null }` alone misses a field that was never written.
- More than one write: one transaction, kept short. No vendor call or model call inside it.

## Logging

- Use the request logger, or a logger passed in. Never `console`.
- Log IDs and codes. Never names, emails, subjects, message bodies, tokens or request bodies. The redaction list in `platform/logger` is a backstop, not permission.
- `error` for a bug or outage that needs a person. `warn` for something recovered. `info` for one line per request and per job.

## Vendors

- Every vendor sits behind an interface in `packages/integrations` with a fake for tests: mailboxes, calendars, enrichment, verification, LinkedIn, CRM, Slack, billing.
- A module depends on the interface. No module imports a vendor SDK.
- A vendor call has a timeout, a retry policy and a typed failure. It never runs inside a request.
- A new vendor arrives with its own threat model and a founder's approval.

## Performance

- No synchronous work in a handler. No large JSON built in memory.
- Nothing blocks start-up or shutdown. Connections open lazily. Shutdown finishes requests in flight.

## Money and time

Money is integer minor units with a currency code. Times are UTC in storage and shown in the workspace time zone.
