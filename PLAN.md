# Revora: the plan

Written 21 December 2026. Two founders, full time, building with AI agents. This page is the map. The detail lives in the files it points to.

## What we are building

An operating system for sales for small teams. One place that finds who is ready to buy, researches them, drafts the outreach, has a person approve it, handles replies, books meetings and tracks deals. `docs/00-vision-and-scope.md` has the reasoning, `docs/research/market.md` has the evidence.

## Six releases

| Release | Dates | What ships | Running total | Plan |
|---|---|---|---|---|
| 1 | 22 Dec to 12 Mar | Foundation, then signal to approved send to a seen reply | 27% | `.rstack/plans/release-1.md` |
| 2 | 15 Mar to 30 Apr | Reply to meeting to follow-up, billing, first outside workspaces | 54% | `.rstack/plans/release-2.md` |
| 3 | 3 May to 11 Jun | Pipeline, insights, platform, website. Public launch | **75%** | `.rstack/plans/release-3.md` |
| 4 | 14 Jun to 16 Jul | CRM sync, agency mode, SSO, MCP, the full admin portal | 88% | `.rstack/plans/release-4.md` |
| 5 | 19 Jul to 20 Aug | LinkedIn, full autonomy, tracking, notetaker | 100% | `.rstack/plans/release-5.md` |
| 6 | 23 Aug to 17 Sep | Polish only, no new features | | `.rstack/plans/release-6.md` |

The percentages count rows of the product map: 61 of 81 by the end of Release 3. `docs/02-product-map.md` tags every part of the product with its release. Each release ends with a full end-to-end browser walk.

## The stack

Turborepo on pnpm. Next.js website. Vite app with TanStack Router and Query and a tRPC client. Node API on Fastify with tRPC. Separate BullMQ workers on Redis. Prisma 6 on MongoDB. TypeScript throughout. `docs/03-architecture-and-stack.md`.

## The design bar

Linear and Notion. Our own icons and illustrations as SVG. Every interface change runs the `design-eng` skill, and a hook stops the first UI edit of a session until it has. `docs/07-design-system.md`.

## Where things are

| You want | Open |
|---|---|
| What the product is and is not | `docs/00-vision-and-scope.md` |
| Who it is for | `docs/01-personas-and-jobs.md` |
| Every feature and its release | `docs/02-product-map.md` |
| How the code is laid out | `docs/03-architecture-and-stack.md` |
| The data | `docs/04-data-model.md` |
| Queues and workers | `docs/05-jobs-and-workers.md` |
| How the agent works and its limits | `docs/06-ai-agents.md` |
| The look and feel | `docs/07-design-system.md` |
| Security and sending rules | `docs/08-security-and-compliance.md` |
| Dates | `docs/09-roadmap.md` |
| Decisions waiting for a founder | `docs/10-open-questions.md` |
| How AI agents work in this repo | `.claude/README.md` |
| The bet and its kill date | `.rstack/bets/os-release-1.md` |

## What is honest to say

Nobody outside has confirmed that people want this from us. The founders chose to build first. The bet file names 28 May 2027 as the day it is judged, with 10 paying workspaces as the bar and fewer than 3 as the stop sign. The plan pulls real use forward: we sell Revora with Revora from the end of Release 1 and invite outside workspaces from 29 March, in Release 2.

## To start

1. Answer what you can in `docs/10-open-questions.md`. Defaults exist for all of them.
2. Say "start the foundation". Work begins at area 1 of `.rstack/plans/release-1.md`.
