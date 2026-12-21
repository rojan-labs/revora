# Jobs and workers

Everything slow, scheduled or talking to a vendor runs in `apps/worker`, never in a request.

## Shape

- BullMQ on Redis. One queue per kind of work.
- `packages/jobs` holds, for each job, its name, its zod payload and a typed `enqueue` function. Nothing else imports `bullmq`.
- Every payload has `orgId` and `idempotencyKey`. The handler builds its database client with `tenantDb(orgId)`.
- A router never enqueues directly. It writes an `OutboxEvent` in the same transaction as the change. The outbox relay, a small loop in the worker, moves rows to BullMQ and marks them sent. A crash between the two loses nothing and sends nothing twice.
- Handlers are safe to run twice. They check the idempotency key or the record's state before acting.
- Retries use exponential backoff with a cap per queue. A job that keeps failing lands in a failed set with the reason, visible in our admin page, and the record it belongs to shows the failure in plain words.
- A long job writes progress to its record so the screen can show it. Screens poll with `refetchInterval` while a job runs and stop when it ends.

## Queues

| Queue | Job | Triggered by | Notes |
|---|---|---|---|
| `signals` | `signals.collect` | Schedule per source | One run per source per window |
| `signals` | `signals.match` | New `SignalEvent` | Matches against ICP profiles, creates or updates leads |
| `enrich` | `enrich.company`, `enrich.person` | New lead | Waterfall across providers, stops at first verified answer |
| `enrich` | `email.verify` | New address | |
| `research` | `research.lead` | Lead enriched | Writes `Fact` rows with sources |
| `draft` | `draft.message` | Enrollment step due | Writes a `Draft`, never sends |
| `send` | `send.message` | Approval, or autonomy rule | Own worker process. Per-mailbox rate limit, caps, windows |
| `inbox` | `inbox.sync` | Schedule per mailbox, provider push | Own worker process |
| `inbox` | `reply.classify` | New inbound message | Stops the enrollment on any reply |
| `inbox` | `reply.suggest` | Classified as needing an answer | |
| `meetings` | `calendar.sync`, `meeting.brief`, `followup.draft` | Schedule, meeting booked, meeting ended | |
| `pipeline` | `deal.nudge` | Daily | Flags deals with no next step |
| `platform` | `webhook.deliver`, `notify.email`, `notify.slack`, `digest.daily` | Events | |
| `platform` | `import.csv`, `export.csv` | A person | Row-level results |
| `platform` | `usage.rollup`, `mailbox.health`, `domain.check` | Schedule | |
| `outbox` | relay loop | Always | |

## Processes

| Process | Queues | Why separate |
|---|---|---|
| `worker:general` | signals, enrich, research, draft, meetings, pipeline, platform | Bursty, can lag by minutes |
| `worker:send` | send, inbox | A reply or a send must never wait behind a research backlog |
| `scheduler` | registers repeatable jobs | One instance, holds a Redis lock |

All three are the same `apps/worker` code started with a different `WORKER_ROLE`.

## Limits

- Per mailbox: a daily cap, a per-minute rate, a send window in the recipient's time zone, lower caps while warming up. Enforced in the send handler with Redis counters.
- Per workspace: enrichment credits and model spend per billing period, from `UsageCounter`. A job over budget stops with a clear reason on the record.
- Per provider: a rate limiter per vendor key so one busy workspace cannot starve the rest.

## Tests every handler needs

1. Runs twice with the same key and acts once.
2. Workspace B's payload cannot touch workspace A's rows.
3. The vendor fails, the job retries, and the record shows the failure.
4. For `send.message`: a suppressed, unverified or over-cap message is refused.
