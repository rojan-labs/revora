---
description: Build a background job with its payload schema, idempotency and tests
argument-hint: <what the job does and what triggers it>
---

Build this background job: $ARGUMENTS

Use the `background-job` skill and follow it step by step. Answer the retry question in writing before any code: what happens if it runs twice, is cut off halfway, or runs in two workers at once. Delegate the implementation to the `worker-engineer` agent. If the job sends, schedules a send or touches a mailbox, have `deliverability-reviewer` review it. Have `security-reviewer` review any new queue or payload. Finish with `/check`.
