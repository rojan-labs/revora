---
description: Review the current change against the project's security, tenancy, sending, design and product rules
---

Review the work done in this session (or the uncommitted changes, if this is a git repository).

Run these reviewers in parallel and give each the list of changed files:

- `security-reviewer`: if the change touches data access, auth, mailboxes, jobs, exports, integrations, `packages/db` or `apps/api/src/platform/`.
- `deliverability-reviewer`: if the change can cause a message to leave, schedules a send or changes a limit.
- `design-reviewer`: if the change touches `apps/app`, `apps/admin`, `apps/website` or `packages/ui`.
- `ai-evaluator`: if the change adds or alters an AI purpose or a prompt.
- `sales-lead`: if a customer will see the result or pay for it.

Then report one list of findings, most severe first, with file and line. Say which reviewers ran and which did not, and why. Fix nothing until I have seen the list, unless a finding is critical.
