---
paths:
  - "apps/worker/**"
  - "packages/jobs/**"
---

# Jobs and workers

Source: `docs/05-jobs-and-workers.md`. BullMQ on Redis. Workers run in `apps/worker`. Queue names, payload schemas and the enqueue client live in `packages/jobs`. Read `multi-tenancy.md` and `sending-and-deliverability.md` first.

## Queues

- One queue per kind of work: signal collection, enrichment, research, drafting, sending, inbox sync, reply classification, meeting briefs, CRM sync, digests. Never a general "tasks" queue.
- Each queue has its own concurrency, retry policy and rate limit, declared beside its name in `packages/jobs`.
- Sending and inbox sync run in their own worker process. A slow research job must never delay a reply.

## Payloads

- Every job has a zod schema in `packages/jobs`. The worker parses the payload before the handler runs. A payload that fails is sent to the dead-letter path, not retried.
- Every payload carries `orgId` and `idempotencyKey`.
- A payload holds record IDs only. Never a message body, a contact's details or a token. The handler loads what it needs through `tenantDb(orgId)`.

## Handlers are idempotent

- A handler can run twice and the result is the same: one send, one charge, one row.
- Check the idempotency key against the record's state before acting, and record completion in the same transaction as the write.
- Sending uses a state machine on the message record: `queued`, `sending`, `sent`, `failed`. A message in `sent` is never sent again, whatever the queue says.
- A handler calls the same service functions as the API. No business rules in the worker.

## Enqueueing

- **No router enqueues directly.** A change that needs background work writes an outbox row in its transaction. The relay turns outbox rows into jobs.
- A job may enqueue follow-up jobs through the enqueue client, with a derived idempotency key.
- The BullMQ job ID is built from the workspace and the idempotency key, so a duplicate enqueue is dropped.

## Failure

- Retries use exponential backoff with jitter and a cap. The count is per queue.
- A failure is typed: retry later, retry after a set time (rate limited by a vendor), or do not retry.
- After the last attempt a job goes to the dead-letter path with its error code. The record it belongs to shows a failed state with a plain reason and a way to try again. A person can see every dead job for their workspace.
- Never catch an error to mark a job done.

## Rate limits

- Sending is limited per mailbox: daily cap, warm-up cap, minimum gap between sends, send window. The limiter key includes the mailbox ID. See `sending-and-deliverability.md`.
- Vendor calls are limited per vendor account and per workspace.
- Model calls count against the workspace's budget before the call, not after.

## Progress

- A job longer than a few seconds writes its state and progress to the record it works on: waiting, running with a step name, done, failed with a reason.
- The app shows that state and polls while it is waiting or running. No screen that only a reload brings up to date.

## The scheduler

- One instance, holding a Redis lock. Two schedulers must not both fire.
- Repeatable work is a BullMQ job scheduler entry declared in `packages/jobs`, not a `setInterval`.
- A scheduled job fans out per workspace: one small job per workspace, never one job that walks every workspace.

## Shutdown

Workers stop taking jobs, finish the ones in flight within the grace period and release their locks. A job cut off mid-run must be safe to run again.

## Tests required

An idempotency test (run twice, one effect), a two-workspace test, a bad-payload test, and a failure test that shows the record's failed state. See `testing.md`.
