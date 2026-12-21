---
name: release-check
description: Go through the list before shipping a release or an area of Revora to real workspaces. Use at the end of each plan in .rstack/plans and before any production deploy a founder is about to do.
---

# Release check

Work down the list. Report each line as pass, fail or not checked, with evidence. Never report a pass you did not see in this session.

## Scope

- Every row of the plan's predicate, one by one.
- Nothing shipped that is not on the product map for this release.

## Code

- `pnpm check`, `pnpm build`, `pnpm size`, integration tests, the Playwright walk. CI green on `main`.
- `python3 .claude/hooks/test-hooks.py` passes.
- No skipped tests, no disabled lint rules, no raised budgets.

## Data and access

- Every new router has the two-workspace and permission tests.
- Every new job handler has the idempotency test.
- Schema pushed with no data loss. Backfills run with a dry run first.
- No personal data in logs: run the redaction test and read ten minutes of local logs.

## Sending

- The send-safety tests pass.
- Caps, windows and warm-up limits are set for new workspaces.
- The kill switch works: pause one workspace, pause all sending.
- A real message from the founders' workspace arrives, with a working unsubscribe.

## AI

- Every purpose's evaluation meets its bar on the real model. Scores recorded.
- Workspace budgets enforced.

## Interface

- The `design-eng` review pass on every changed screen, with screenshots at 320, 390, 768 and 1440 in light and dark.
- Both design learning logs walked.
- Keyboard only through the main flows.

## Operations

- `.env.example` lists every new name.
- A rollback path is written down.
- Docs, roadmap and learning log updated.

## Report

One line: go, go with known issues, or no-go. Then the table. Then what a founder must do by hand.
