# Data model

A first cut for the Prisma schema in `packages/db/prisma/schema.prisma`. Field lists name what matters, not every column. The `db-schema-change` skill owns changes.

## Rules

- Every tenant model has `orgId` and every index on it starts with `orgId`.
- IDs are MongoDB ObjectIds as strings. Public references use a short prefixed ID such as `led_`, shown in mono.
- Times are UTC. Money is integer minor units with a currency code.
- Documents stay small. Anything that grows without limit is its own collection, never an array inside a document. Messages, activities, signal events and agent steps are collections.
- Soft delete with `deletedAt` for records a person can restore. Suppression entries are never deleted.
- Every field that came from outside carries a source and a date, in a `provenance` list on the record or a `Fact` row.

## Not tenant-scoped

| Model | Holds |
|---|---|
| `User` | A person: email, name, password hash or identity provider |
| `Session` | Cookie sessions |
| `Org` | A workspace: name, plan, time zone, settings |
| `Plan`, `Subscription`, `Invoice` | Billing |
| `GlobalCompany`, `GlobalPerson` | Our shared reference data from public sources, with no workspace data in it |

## Tenant-scoped

| Model | Holds | Notes |
|---|---|---|
| `Membership` | User in an org with a role | |
| `Invite` | Pending invites | |
| `IcpProfile` | Who to look for | |
| `Playbook` | Voice, proof points, rules for the agent | |
| `SignalSource` | A configured source and its schedule | |
| `SignalEvent` | One thing that happened at a company or to a person | Deduplicated on a hash of source, subject and day |
| `Company` | A workspace's view of a company | Links to `GlobalCompany` |
| `Person` | A workspace's view of a person | Email status: unknown, verified, risky, invalid |
| `Lead` | A person at a company with a score and the signals behind it | State: new, researching, ready, in sequence, replied, meeting, disqualified |
| `List` | Saved sets and views | |
| `Fact` | A sourced statement about a company or person | The only thing a draft may cite |
| `Mailbox` | A connected mailbox | Tokens encrypted. Health, caps, warm-up state |
| `SendingDomain` | DNS check results | |
| `Sequence`, `SequenceStep` | The plan of touches | |
| `Enrollment` | A lead in a sequence | Current step, next run time, stop reason |
| `Draft` | A message waiting for approval | Cited `Fact` IDs, model, cost |
| `Approval` | Who approved, edited or rejected, and when | |
| `Message` | A sent or received message | Thread ID, mailbox, direction, classification |
| `Thread` | A conversation | Assignee, snooze, state |
| `Suppression` | Addresses and domains never to contact | Permanent |
| `Meeting` | A booked or held meeting | Outcome, brief, notes |
| `Deal` | An opportunity | Stage, amount, next step, owner |
| `Stage` | Pipeline stages the workspace names | |
| `Task` | Something a person must do | Includes manual LinkedIn steps |
| `Activity` | The timeline | Written by the system, never by hand |
| `AgentRun`, `AgentStep` | What the agent did, on what evidence, at what cost | |
| `CustomField`, `CustomValue` | Fields a workspace adds | |
| `Notification` | In-app notices | |
| `Webhook`, `Integration` | Outgoing hooks and connected tools | Secrets encrypted |
| `AuditEvent` | Every outbound action and settings change | Append only |
| `OutboxEvent` | Work to hand to the queue | Written in the same transaction as the change |
| `UsageCounter` | Sends, enrichments and model spend per period | Drives limits and billing |
| `Import` | A CSV import with its row results | |

## The run, as states

```
SignalEvent -> Lead(new) -> Lead(researching) -> Lead(ready)
  -> Enrollment -> Draft -> Approval -> Message(sent)
  -> Message(received) -> Thread(classified) -> Meeting -> Deal -> won | lost
```

Each arrow is a job in `docs/05-jobs-and-workers.md`. Each state is something a screen shows.

## Indexes to start with

`Lead(orgId, state, score)`, `SignalEvent(orgId, companyId, occurredAt)`, `SignalEvent(orgId, dedupeHash)` unique, `Person(orgId, email)` unique where set, `Message(orgId, threadId, sentAt)`, `Enrollment(orgId, nextRunAt)`, `Draft(orgId, status, createdAt)`, `Suppression(orgId, value)` unique, `OutboxEvent(status, createdAt)`, `AuditEvent(orgId, createdAt)`.
