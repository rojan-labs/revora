# Dependencies

Every package is code we ship, attack surface we own and weight a browser must download. The default answer to "should we add a package" is no.

## The allowlist

`.claude/allowed-deps.json` lists every package the repository may use, with the reason. Two things enforce it:

- `guard-bash.py` blocks `pnpm add`, `npm install` and similar for any package not on the list.
- The dependency check in `pnpm check` fails if a `package.json` contains anything not on the list, a development-only package used at run time, or a version range.

Packages in our own scope, `@revora/`, are not external and are not listed.

## Before asking for a package

1. Can the platform do it? `fetch`, `Intl`, `URL`, `crypto`, `structuredClone`, `AbortController`, CSS, `node:` modules.
2. Can an installed package do it? TanStack covers routing, server state, tables, forms and long lists. Zod covers validation. tRPC covers the API contract. BullMQ covers queues, schedules and rate limits. `@revora/ui` covers components.
3. Can it be written in under about 50 lines with tests? Then write it.

If the answer to all three is no, stop and ask a founder. Say what it is for, its size, its maintenance state, its licence, and what it pulls in. Only after approval: add it to the allowlist with the reason, then install.

## Never

- Add a package to the allowlist and install it in the same step without approval.
- Install with a range. Versions are exact (`save-exact=true`).
- Add a package that phones home, runs an install script, or bundles a native binary without need. Install scripts are blocked unless listed in `pnpm-workspace.yaml`.
- Add a second way to do something that already has one: a second HTTP client, date library, state manager, component kit, icon set, queue, validator, test runner.
- Call a vendor SDK outside `packages/integrations`, or the model SDK outside `packages/ai`.

## Pins

- **Prisma stays on 6.x.** Prisma 7 has no MongoDB connector. Do not upgrade `prisma` or `@prisma/client` past 6 until the docs say MongoDB is supported and a founder approves. The pin is recorded in the allowlist.
- Other pins are recorded in the allowlist with their reason. Read it before upgrading anything.

## Pre-approved, install when first needed

`@tanstack/react-table`, `@tanstack/react-form`, `@tanstack/react-virtual`, and the TanStack devtools (development only). Do not install them before a screen uses them.

## Upgrades

One package per change, with the changelog read and `pnpm check` plus `pnpm build && pnpm size` run. Never upgrade as a side effect of a feature.
