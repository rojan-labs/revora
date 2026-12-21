---
name: db-schema-change
description: Change the Prisma schema in packages/db for MongoDB, with indexes, tenant scoping, backfill and tests. Use for any new model, field, index or relation.
---

# Change the schema

Prisma on MongoDB has no migration files. `prisma db push` syncs the schema and indexes. Data changes are scripts we write and review. Prisma stays on 6.x because 7 has no MongoDB connector.

## 1. Design

- Read `docs/04-data-model.md`. Does an existing model already hold this?
- A tenant model has `orgId` and every index on it starts with `orgId`.
- Nothing that grows without limit lives in an array inside a document. Make it a collection.
- Anything from outside carries its source and date.
- Money is integer minor units with a currency. Times are UTC.
- Tokens and secrets are stored encrypted, in a field whose name ends in `Enc`.

## 2. Change `packages/db/prisma/schema.prisma`

Add the model to the tenant list in `packages/db/src/tenant.ts` so `tenantDb` scopes it. A tenant model missing from that list fails a test.

## 3. Existing data

A new required field needs a default or a backfill script in `packages/db/scripts/`, safe to run twice, run in batches, with a dry-run flag. Never `--accept-data-loss`. Never drop a field in the same change that stops writing it.

## 4. Apply

`pnpm db:generate && pnpm db:push` locally. Production pushes are done by a founder.

## 5. Tests

- The isolation test covers the new model.
- A query that uses each new index, checked with `explain` in an integration test for anything on a hot path.

## 6. Docs

Update `docs/04-data-model.md` in the same change.
