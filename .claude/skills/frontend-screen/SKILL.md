---
name: frontend-screen
description: Build or change a screen in apps/app or apps/admin with its data, every state, tests and a bundle check. Use for any new screen, side panel, dialog or meaningful change to one. Runs the design-eng skill first.
---

# Build a screen

## 1. Design first

Run the `design-eng` skill. Do not write a line of the screen before its steps 1 and 2 are done.

## 2. Name the job

One sentence: who is on this screen and what they are there to do. Find the row in `docs/02-product-map.md` and the persona in `docs/01-personas-and-jobs.md`. If you cannot name the job, ask.

## 3. Fill in the states before any code

| State | What the person sees | Illustration or mark |
|---|---|---|
| Loading | | `LoadingState` at the size of the content |
| Empty | what would be here and the one way to add it | |
| One item | | |
| Many (10,000) | virtual rows | |
| Longest content | truncation or wrap, never overflow | |
| Error | plain words and a retry | |
| No access | | |
| Not found | | |
| A background job is running | what it is doing, in plain words | the agent mark |
| Done | a toast in the past tense | |

## 4. Data

- Queries and mutations through the tRPC client with `@trpc/tanstack-react-query`. No `fetch`. No data loading in an effect. No server data copied into state.
- The route `loader` calls `queryClient.ensureQueryData` so data starts loading on hover.
- A mutation invalidates the smallest set of keys. Optimistic updates for approve, reject, move, assign and snooze, with a rollback.
- Lists use the cursor. Never "all".

## 5. Build

- Components from `@revora/ui`. A missing one is added there.
- A list opens a record in the side panel first. Enter or a second click opens the full page.
- Every action has a keyboard path and is in the command menu.
- Pick, do not type: a person, a stage, a mailbox, a date come from a `Select`, `Combobox` or `DatePicker`.
- Anything that sends, deletes or connects asks first and names what will happen.

## 6. Tests

Each state in the table, the main action, the keyboard path. Drive custom controls through the helpers in `@revora/ui/test`.

## 7. Check

`pnpm check`, then `pnpm build && pnpm size`. Then `design-eng` step 5, the review pass, in a browser.

## Report

What was built, the states and their illustrations, bundle sizes before and after, what you ran, what you looked at by hand and what you could not.
