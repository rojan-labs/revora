---
name: build-feature
description: Take a feature from the product map to reviewed, tested code. Use for any new feature or meaningful change to behaviour in Revora. Runs scope and risk checks in a fixed order before and after writing code.
---

# Build a feature

Follow the steps in order. Do not skip a gate because the feature looks small.

## 0. Phase check

Read the "Current phase" line in `CLAUDE.md` and the current plan in `.rstack/plans/`. If the founders have not said go on that plan, stop and offer to refine the spec instead.

## 1. Locate the feature

Find its row in `docs/02-product-map.md` and note the release tag. Read the persona in `docs/01-personas-and-jobs.md` and `docs/learning-log.md` for anything related. If the row is not there, or its tag is a later release, run `scope-check` and ask a founder.

## 2. Scope gate

Check the request against `.claude/rules/product-scope.md`. If any part is on the never-build list, stop, say which line, and propose what is allowed. In Release 3, anything that adds behaviour is refused.

## 3. Write a short spec in the reply, not a file

- Who uses it and the job it does.
- The behaviour, with each state: loading, empty, error, running, done.
- Data touched and whether it is personal.
- Permissions: which roles.
- What leaves the building, and who approves it.
- Jobs it starts and what makes each idempotent.
- Audit events.
- What it deliberately does not do.

## 4. Risk gate

- Touches auth, tokens, mailboxes, sending, webhooks, exports or a new vendor: run `threat-model`.
- Calls a model: run `ai-feature`.
- Changes the schema: use `db-schema-change`.
- Sends anything: read `.claude/rules/sending-and-deliverability.md` again.

## 5. Plan

List the files to add or change, by app and package. Confirm the plan respects the boundaries in `docs/03-architecture-and-stack.md`. Prefer extending what exists.

## 6. Tests first where it matters

Write the two-workspace, permission, idempotency and send-safety tests named in `.claude/rules/testing.md` before the implementation. Watch them fail.

## 7. Implement

Smallest change that satisfies the spec. `trpc-procedure` for each procedure with the `backend-engineer` agent. `background-job` for each job with the `worker-engineer` agent. `frontend-screen` for each screen with the `frontend-engineer` agent, which runs `design-eng` first. Fix anything the edit hook reports at once.

## 8. Verify

`pnpm check`, then `pnpm build && pnpm size` if the app changed. Exercise the feature in the browser on the Docker stack. Say exactly what was run and what happened.

## 9. Review

In parallel, each with the spec and the changed files:

- `security-reviewer` if step 4 applied.
- `deliverability-reviewer` if anything sends.
- `ai-evaluator` if a model is called.
- `design-reviewer` and `sales-lead` if a person will see it.

Fix every must-fix. Rerun the reviewer that raised it.

## 10. Close

Update the docs the change made stale. Run `log-learning` if a belief changed. Report what was built, what was verified and how, what reviewers found and what was done, what remains open.
