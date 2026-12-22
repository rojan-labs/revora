# .claude

How AI agents are set up to work on Revora. This folder is strict on purpose: the product sends mail in customers' names and holds their mailbox tokens and contacts, and MongoDB will not stop one workspace's query from reading another workspace's rows.

| Folder | What it holds | When it applies |
|---|---|---|
| `rules/` | Binding project rules | Loaded automatically. Rules with a `paths` header load when matching files are touched |
| `skills/` | Step-by-step workflows | When invoked with `/name`, or when the task matches the description |
| `commands/` | Short slash commands that start a skill with the right agent | When typed |
| `agents/` | Engineers and reviewers | When a skill, a command or the main agent delegates to them |
| `hooks/` | Scripts the harness runs around tool calls | Always. They cannot be talked out of a decision |
| `allowed-deps.json` | The only packages the repository may depend on | Read by the install guard and by `pnpm check` |
| `settings.json` | Permissions and hook wiring | Always |

## Rules

| Rule | Covers |
|---|---|
| `product-scope.md` | The never-build list, release tags, Release 6 is polish only |
| `multi-tenancy.md` | How workspace isolation works here and what must never be done |
| `security.md` | The request pipeline, procedure types, sessions, OAuth tokens, webhooks, secrets, rate limits |
| `personal-data.md` | Classification, logging, test data, retention, deletion, permanent suppression |
| `backend.md` | tRPC modules, services, the outbox, Prisma on MongoDB, logging, vendors |
| `jobs.md` | Queues, payloads, idempotency, retries, rate limits, progress, the scheduler |
| `sending-and-deliverability.md` | The send service and its checks, bounces, warm-up, LinkedIn as a manual task |
| `ai-guardrails.md` | The model gateway, citations, untrusted input, evaluations, budgets |
| `frontend.md` | Libraries, data loading, states, icons and illustrations, performance budget |
| `website.md` | The Next.js marketing site: structure, honesty, SEO, budget |
| `design.md` | Run design-eng before any UI edit, the never list, logging founder corrections, what done means |
| `dependencies.md` | The allowlist, how a package gets approved, the Prisma 6.x pin |
| `code-standards.md` | TypeScript, naming, functions, errors, comments, money and time |
| `testing.md` | Tests required for each kind of change |
| `claims-and-wording.md` | Promises and words we never ship |

## Hooks

| Script | Event | Does |
|---|---|---|
| `session-context.py` | Session start | Prints the current phase and recent learning-log titles |
| `guard-bash.py` | Before a shell command | Blocks force pushes, pushes to main, skipping git hooks, env file reads, destructive database commands, data-losing schema pushes, removing the local database volume, production deploys, and installing any package not on the allowlist |
| `guard-write.py` | Before a file write | Blocks env files, secrets and database URLs with passwords in content, and real contact or mailbox data in fixtures |
| `design-reminder.py` | Before a file write to a UI path | Blocks the first UI edit of a session until the `design-eng` skill has been read |
| `check-edit.py` | After a file write in `apps/` or `packages/` | Reports breaches of the code, boundary, wording and SVG rules in the file just edited |
| `test-hooks.py` | Run by hand | Self-test for the guards and the edit check |

Each hook command checks that its script exists and exits cleanly if it does not. This matters: a missing script makes Python exit with code 2, which the harness reads as "block", and that locks every write and shell tool in the session.

After changing a hook, run:

```
python3 .claude/hooks/test-hooks.py
```

Add a case to it for every pattern you add.

## Agents

| Agent | Role |
|---|---|
| `backend-engineer` | Builds tRPC procedures, services, models and vendor adapters, with their tests |
| `frontend-engineer` | Builds screens and components, with every state and within the bundle budget. Runs design-eng first, every time |
| `worker-engineer` | Builds queues, job handlers, the outbox relay and the scheduler |
| `test-engineer` | Writes and reviews tests. Reports bugs as failing tests |
| `security-reviewer` | Workspace isolation, authorisation, data handling, OAuth tokens, webhooks, jobs, secrets |
| `design-reviewer` | A screen against the design system, the design-eng checklist and the founder's learning log, with screenshots |
| `deliverability-reviewer` | Anything that sends, schedules a send or changes a limit |
| `ai-evaluator` | Designs and reviews evaluations for AI purposes |
| `sales-lead` | A sceptical head of sales reviewing a feature, price or pitch |

Engineers write. Reviewers only read. An engineer never reviews its own work.

## Skills

| Skill | Use it to |
|---|---|
| `build-feature` | Take a feature from the docs to reviewed code, end to end |
| `design-eng` | Design, restyle or review any interface. Loads the founder's global design-eng skill and learning log |
| `frontend-screen` | Build or change a screen |
| `add-icon` | Add a custom icon SVG |
| `add-illustration` | Add an illustration for an empty or error state |
| `trpc-procedure` | Add or change an API procedure |
| `background-job` | Add or change a queue, a job handler or a schedule |
| `db-schema-change` | Change the Prisma schema |
| `ai-feature` | Add or change anything that calls a model |
| `write-tests` | Write or extend tests |
| `scope-check` | Decide whether a request is in scope |
| `threat-model` | Work through what can go wrong before touching data, auth, mailboxes or jobs |
| `log-learning` | Record a correction in the learning log |
| `marketing-copy` | Write public copy that follows the claims rules |
| `release-check` | Go through the list before shipping |

## Commands

| Command | Does |
|---|---|
| `/check` | Runs every check and reports plainly |
| `/new-procedure <what>` | `trpc-procedure` skill with the backend engineer, then a security review |
| `/new-screen <what>` | `design-eng` and `frontend-screen` skills with the frontend engineer, then a design review |
| `/new-job <what>` | `background-job` skill with the worker engineer |
| `/write-tests <what>` | `write-tests` skill with the test engineer |
| `/review-change` | Runs the relevant reviewers over the current change |
| `/design-review` | Runs the design reviewer over the current change |

## design-eng on a new machine

The `design-eng` project skill needs the founder's global skill at `~/.claude/skills/design-eng`. It is not vendored in this repository because one bundled library's licence forbids redistribution. Copy that folder from the founder's machine, privately, before doing interface work.

Without it, the project skill falls back to `docs/07-design-system.md` and says so. Work done on the fallback is labelled as such in the report, and a `design-reviewer` pass on a machine with the global skill is needed before the work counts as done.

## Changing this folder

Rules and hooks are part of the security posture. Change them on purpose, with a reason, as their own change. Never weaken a hook, a lint rule, a test or a budget to get a task through. If one is wrong, fix it and add a case to the self-test.
