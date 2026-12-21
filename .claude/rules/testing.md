---
paths:
  - "apps/**"
  - "packages/**"
---

# Testing

Vitest for unit and integration tests. Playwright for browser walks. A feature is not done until its tests exist and pass. Run them. Never claim they pass from reading the code.

## Kinds

- **Unit.** Runs without a network, a database, Redis or a browser. A service is tested by calling its function with a fake `db`, a fake clock and vendor fakes from `packages/integrations`.
- **Integration.** Files end in `.int.test.ts`. They run against a real MongoDB and Redis from `pnpm db:up`, in a database whose name ends in `_test`. Each test creates its own workspaces, so leftovers cannot change a result.
- **Evaluation.** A scored set of cases for an AI purpose, run against a fake by default and the real model on request.
- **Browser walk.** A Playwright script through one area of the running stack, with synthetic data.

## Required by change type

| Change | Tests required |
|---|---|
| Service rule | A unit test for each branch, each refusal, each boundary value |
| New router or procedure | Two workspaces: A cannot read, list, change or delete B's record, and gets `NOT_FOUND`. No session gives `UNAUTHORIZED`. A role without the permission gives `FORBIDDEN`. Bad input is rejected without echoing the value. A mutation writes its audit event. The response has only the output schema's fields |
| New permission | A row in the permissions test for a role that may and a role that may not |
| New model | The schema-rules test passes unchanged: `orgId`, indexes starting with `orgId`, classification comments |
| Job handler | Idempotency: run twice, one effect. Two workspaces. A bad payload is rejected before the handler. A failure leaves the record in a failed state with a reason |
| Anything that sends | Send-service safety tests: refused without approval, with an unverified address, without an unsubscribe path, over the cap, outside the window, on a paused mailbox, and for a suppressed address. A retry of a sent message sends nothing. A reply stops the sequence |
| State machine | Every allowed transition, at least one rejected transition |
| Money | Table-driven cases: rounding, currency, zero, refund |
| Dates and windows | Time zone boundaries, the day the cap resets, daylight-saving change |
| Webhook | A bad signature is refused. An old timestamp is refused. A repeated event ID does nothing |
| Vendor adapter | The fake and the real adapter pass the same contract test |
| Component | Loading, empty (with illustration), error, no access and success states. The main action. Keyboard use |
| AI purpose | An evaluation set with ordinary, refusal and injection cases. An output with an uncited claim is rejected |
| Finished area | A Playwright walk on the running stack, at 390 and 1440, in light and dark |
| Bug fix | A test that fails before the fix |

## Rules

- Synthetic data only, obviously so: `nobody@synthetic.invalid`, `Synthetic Person 001`, `synthetic-co.invalid`. Never a real person, company thread or mailbox.
- No test talks to a real mailbox, a real vendor or the real model unless it is an evaluation run a founder asked for.
- A test asserts behaviour a person or a caller can observe, never an implementation detail.
- One reason to fail per test. Names read as sentences: `refuses to send to a suppressed address`.
- Table-driven with `it.each` when the cases differ only in data.
- No snapshot tests. No tests of framework or library behaviour.
- No `.skip`, no `.only`. No test is deleted or loosened to make a change pass. If a test is wrong, fix it and say why.
- Mock at the boundary: the tenant client, the clock, a vendor interface. Never the function under test.
- Tests of `packages/db` tenant scoping, of the procedure types and of the send service are security controls. Changing them is a reviewed change of its own.

## What the tests do not prove

Unit tests do not prove a screen works in a browser, or that a provider accepts our mail. Say so in the report when a change depends on it, and check it on the running stack.

## Reporting

State exactly what was run and the result. If something could not be run, say so. "Tests pass" means you ran them in this session.
