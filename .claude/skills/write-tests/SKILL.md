---
name: write-tests
description: Write or extend tests for Revora code: unit tests for services, two-workspace and permission tests for routers, idempotency tests for job handlers, send-safety tests, state tests for screens. Use after or before any change, and when asked to cover something.
---

# Write tests

Read `.claude/rules/testing.md` for which tests each kind of change must have.

## What to assert

Behaviour a person or a caller can see: the result, the stored row, the outbox event, the audit event, what the screen shows. Never the order of internal calls.

## Patterns

| Code | Test |
|---|---|
| Service | Given state, call, assert result and rows. Table tests for rules with many cases |
| Router | Happy path, two workspaces, each refused role, bad input |
| Job handler | Twice with one key acts once. Vendor fails then succeeds. Over a limit stops |
| Send service | Each refusal: suppressed, unverified, over cap, outside window, no unsubscribe |
| AI purpose | The evaluation set, on the fake in CI |
| Screen | Each state from the screen's table, the main action, the keyboard path |
| Hook | A case in `.claude/hooks/test-hooks.py` |

## Rules

- Fixtures are synthetic. No real names, addresses, domains or message bodies.
- Vendors are fakes from `packages/integrations`. No network in unit tests.
- No `.skip`, no `.only`, no sleeping. Use fake timers.
- A bug is reported as a failing test first.
- A test that needs the implementation's private parts is testing the wrong thing.

## Check

`pnpm check`. Say which tests were added and which behaviour each one protects.
