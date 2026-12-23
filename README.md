# Revora

An operating system for sales for small teams. It finds who is ready to buy, researches them, drafts the outreach, has a person approve it, and keeps replies, meetings and deals in one place.

Status: plans written, no code yet. Start with [PLAN.md](PLAN.md).

## Layout

```
docs/       product, architecture, design and research
.rstack/    the bet, release plans, lessons, decisions
.claude/    rules, skills, agents and hooks for AI agents
.agents/    the same skills, for tools that read .agents
apps/       website, app, api, worker (created by the foundation plan)
packages/   db, shared, jobs, ai, integrations, ui, config (same)
```

## Stack

Turborepo, pnpm, TypeScript. Next.js for the website. Vite, React, TanStack Router and Query for the app. Fastify and tRPC for the API. BullMQ workers on Redis. Prisma 6 on MongoDB.

## Working here with an AI agent

Read [CLAUDE.md](CLAUDE.md), then [.claude/README.md](.claude/README.md). The hooks in `.claude/hooks` block unsafe commands and remind the agent of the design rules. After changing a hook, run `python3 .claude/hooks/test-hooks.py`.

Interface work needs the design-eng skill installed at `~/.claude/skills/design-eng`. It is not copied into this repository.

## Releases

| Release | What it is |
|---|---|
| 1 | Foundation, then signal to approved send to a seen reply |
| 2 | Reply to meeting to follow-up, billing, first outside workspaces |
| 3 | Pipeline, insights, platform, website. 75 percent of the OS, public launch |
| 4 | CRM sync, agency mode, SSO, MCP, the full admin portal |
| 5 | LinkedIn, full autonomy, tracking, notetaker. The map is complete |
| 6 | Polish only |

The plans are in `.rstack/plans/` and the dates are in `docs/09-roadmap.md`.
