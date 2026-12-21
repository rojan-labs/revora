# Code standards

TypeScript everywhere, strict. These apply to `apps/` and `packages/`.

## Types

- `strict` is on, with `noUncheckedIndexedAccess` and `exactOptionalPropertyTypes`. Do not turn a flag off.
- **No `any`.** Not `: any`, not `as any`, not `<any>`. Use the real type, or `unknown` and narrow it.
- No `@ts-ignore`, no `@ts-nocheck`, no `eslint-disable`. Fix the type or go through the allowed module.
- No non-null `!` on a value that came from outside. Check it.
- Types for API input and output are inferred from the zod schemas in `@revora/shared`. Do not write the same shape twice.
- IDs of different records are different types where it is cheap to make them so.

## Naming

- Names say what the thing is. `approvedMessage`, not `msg` or `data`. A reader should not need the surrounding code.
- Functions are verbs: `scoreLead`, `scheduleNextStep`. Booleans read as a question: `isSuppressed`, `hasReplied`.
- Files are lower case with hyphens. One main export per file, named like the file.
- Use the terms in `docs/glossary.md`. A lead is not a prospect is not a contact. Pick the word the glossary gives.

## Functions

- Small, one job. If you need "and" to describe it, split it.
- Early returns over nesting. Handle the refusals first, then the main path.
- Arguments are objects when there are more than two, or when two have the same type.
- Dependencies are passed in: the tenant `db`, the clock, the logger, a vendor interface. A function that reaches for a global cannot be tested or reused by the worker.
- No work at module top level.

## No magic values

- A number or string with meaning gets a name: `DAILY_SEND_CAP_DEFAULT`, not `40`.
- A fixed set of values is a `const` object with a derived union type, or a zod enum in `@revora/shared`. Statuses, roles, reply classes and queue names are never bare strings.
- A limit a workspace or a plan can change is data, not a constant.

## Errors

- Expected failures are typed. In services, return a discriminated result (`{ ok: true, value }` or `{ ok: false, error }`) or throw a typed error the router maps. At the API boundary, throw a tRPC error with a code from `@revora/shared`.
- A thrown error carries context: what was being done, to which record ID, and why it failed. Never personal data.
- Never catch an error to hide it. Catch only what you can handle, and let the rest rise.
- No empty `catch`. No `catch` that only logs and carries on as if it worked.

## Comments

- Comments explain why: a business rule, a vendor quirk, a decision that looks wrong and is not. Never what the next line does.
- A workaround names what it works around and when it can go.
- Exported functions in `packages/` have a short JSDoc with `@param` and `@returns` when the name and types do not already say it.
- No commented-out code. No TODO without a name and a reason.

## Domain rules

- **Money is integer minor units** with a currency code. Never a float. Format only at the edge, with `Intl`.
- **Times are UTC in storage.** Show them in the workspace time zone, or the recipient's for send windows. Use `Intl` and `Temporal` where available. No date library.
- Random tokens and IDs come from `node:crypto`, never `Math.random()`.
- No `console`. The API and worker use the logger. The apps log nothing.
- Email addresses are compared lower-cased and trimmed, through one helper.

## Tests and structure

- Tests sit beside the code. See `testing.md`.
- Import through a package's or a module's `index.ts`. No deep imports into another module.
- Import with `@/` inside an app. No `../../`.
- Prefer the simplest thing that satisfies the docs. No interface with one implementation unless it is a vendor boundary. No option nobody asked for.
