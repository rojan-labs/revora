---
name: background-job
description: Add or change a queue, job or worker handler in packages/jobs and apps/worker, with its payload schema, idempotency, retries, limits and tests. Use for anything slow, scheduled or talking to a vendor.
---

# Add a background job

Read `docs/05-jobs-and-workers.md` and `.claude/rules/jobs.md` first.

## 1. Define it in `packages/jobs`

- A name in the form `area.verb` on an existing queue. A new queue needs a reason in `docs/05-jobs-and-workers.md`.
- A zod payload with `orgId`, `idempotencyKey` and references by ID. Never whole records, never personal data, never tokens.
- A typed `enqueue` helper. Retry count, backoff and timeout are set here, per job.

## 2. Trigger it through the outbox

The service that causes the work writes an `OutboxEvent` in the same transaction as its change. Scheduled jobs are registered in the scheduler with a stable key so a restart does not duplicate them.

## 3. Write the handler in `apps/worker/src/handlers/<area>/`

1. Parse the payload with its schema.
2. Build `tenantDb(payload.orgId)`.
3. Check whether the work is already done, by the key or the record's state. If so, return.
4. Do the work by calling a service, an integration interface or an AI purpose. No vendor SDK here.
5. Write the result and any next outbox event in one transaction.
6. On failure, write a reason a person can read on the record, then throw so BullMQ retries.

Long work reports progress on the record so the screen can show it.

## 4. Limits

A job that sends, enriches or calls a model checks the per-mailbox, per-workspace and per-provider limits first. Over a limit is a clean stop with a reason, never a silent drop and never a retry storm.

## 5. Tests

1. Runs twice with the same key and acts once.
2. Workspace B's payload cannot touch workspace A's rows.
3. The vendor fake fails, the job retries, the record shows the failure.
4. Over a limit, it stops with the reason.
5. For anything that sends: every refusal in `.claude/rules/sending-and-deliverability.md`.

## 6. Check

`pnpm check`. Run it on the Docker stack and watch the record change in the app. Ask for the `deliverability-reviewer` agent if it sends.
