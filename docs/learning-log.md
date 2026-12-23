# Learning log

Corrections, decisions and lessons, newest first. Read before related work. Add an entry with the `log-learning` skill the moment something is learned. UI feedback goes in `docs/design-learning-log.md`.

### 2026-12-21: The guard hook reads prose inside shell commands

What we believed: writing a doc through a shell heredoc is the same as writing it with the file tool.
What happened: `guard-bash.py` blocked a command that wrote this file, because the text named a blocked database command.
What we do now: write docs and code with the file tools. Shell is for running things.
Enforced by: `.claude/hooks/guard-bash.py`, by design.

### 2026-12-21: The stack and the three releases

What we believed: nothing was decided.
What happened: "we will use turborepo, website will be nextjs, then app will be in tanstack query, backend will be in node, there will be separated jobs, workers ... prisma orm, mongodb, typescript, use trpc as well ... 3 releases ... first release we will implement 80% of os, second release we will complete entire OS, and third release will be about polishing only"
What we do now: `docs/03-architecture-and-stack.md` and `docs/09-roadmap.md`. The app is Vite with TanStack Router and Query, the same shape as admissions-os, until a founder says otherwise.
Enforced by: `.claude/rules/`, `.claude/allowed-deps.json`, the plans in `.rstack/plans/`.

### 2026-12-21: Build the full OS, no discovery round

What we believed: start with 12 interviews and a hand-sold pilot before any code (`.rstack/attic/paid-pilot-desk.md`).
What happened: "dont give any for interview, research and pave the plan"
What we do now: build in six releases, with 75 percent of the product map shipped by the end of Release 3 (restructured 2026-12-22 from three releases). The bet in `.rstack/bets/os-release-1.md` records that this has no customer evidence yet and names the date it is judged. The founders use Revora to sell Revora from the end of Release 1, and outside workspaces come in from 29 March, in Release 2.
Enforced by: rule only.

### 2026-12-21: Prisma stays on 6.x

What we believed: use the newest Prisma.
What happened: Prisma 7 has no MongoDB connector. Prisma's own docs recommend 6.19 for MongoDB. Learned earlier on admissions-os.
What we do now: pin `prisma` and `@prisma/client` to 6.x. MongoDB runs as a replica set, also locally, because transactions need one. Schema changes are pushed, since Prisma's migration files do not exist for MongoDB.
Enforced by: `.claude/allowed-deps.json`, `.claude/hooks/guard-bash.py`.
