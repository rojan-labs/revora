# Multi-tenancy

One workspace must never see another's data. We hold mailboxes, contact lists and deal values. A single cross-workspace leak ends the business.

**MongoDB has no row-level security.** The database will return any workspace's rows to any query. Isolation is enforced in exactly one place in our code, `packages/db`, and proved by tests. Treat that package as the most sensitive code in the repository.

## How it works

1. A procedure is declared with `orgProcedure`. It resolves the session, checks membership and the named permission, and puts `db`, the tenant client, into the context.
2. The handler has no other way to reach data. `db` is `tenantDb(orgId)` from `@revora/db`.
3. Every call on that client has `orgId` added to its filter or its new row. A query without it, a raw command or an unknown operation is refused.
4. A job handler builds the same client from the `orgId` in its validated payload.

## Rules

1. **Every model has `orgId` or is on the global list in `packages/db`.** A schema test fails otherwise. Adding a model to the global list needs a founder's approval. It means "holds no workspace data".
2. **`orgId` comes from the session in the API and from a validated job payload in the worker.** Never from a body, query string, path, header or tRPC input. Do not add `orgId` to any input schema.
3. **Only `packages/db` imports `@prisma/client`.** Everything else uses the `db` it was given and passes it to services as an argument.
4. **No raw database commands** (`$runCommandRaw`, `findRaw`, `aggregateRaw`) on workspace data. If an aggregation cannot be expressed in Prisma, stop and ask. It needs a reviewed helper inside `packages/db` that takes `orgId` as a required argument.
5. **Every index and unique constraint on a tenant model starts with `orgId`.** An email address is unique within a workspace, not globally.
6. **Never `connect` a relation by an ID taken from input** without first loading that record through the tenant client. A lookup that returns nothing is "not found".
7. **A record in another workspace is "not found", not "forbidden".** A caller must not learn which IDs exist.
8. **Work outside a request sets the workspace explicitly.** Jobs and scripts build `tenantDb` from a validated `orgId`. Work with no workspace fails loudly. Never catch that error.
9. **Cache keys, rate-limit keys, lock keys and queue job IDs include the workspace.** In the app, the query cache is cleared on sign-out and on workspace switch.
10. **Never put two workspaces' data in one model call, export, search index, email or notification.**
11. **Suppression is per workspace** unless the person asked us, Revora, to stop all contact. That global list is the one cross-workspace read, and it lives behind a reviewed helper.
12. **Agency mode (R2) is separate workspaces under one login.** It is never one workspace with a client column.
13. **Our admin path is separate.** It may read account, billing and usage data across workspaces and no contacts, messages or deals.

## Never do this

- Edit the tenant client in `packages/db` as part of a feature. A change there is its own reviewed change, with new test cases written first.
- Weaken or skip a tenant-scope test or a schema-rules test.
- Build a query filter by spreading request input into `where`.

## Tests required

- **Every router:** two workspaces. A cannot read, list, update or delete B's record through any procedure, and gets `NOT_FOUND`.
- **Every job handler:** two workspaces. A job for A cannot read or write B's rows, and a payload with no `orgId` is rejected before the handler runs.
- **Every new model:** the schema-rules test passes without changes to the test.

## Review

Name in the report any change that adds a model, a procedure, a job, an export or an integration, or that touches `packages/db` or `apps/api/src/platform/`.
