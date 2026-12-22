# Revora

track: both

## Product

north star: qualified meetings held per week across paying customers
game: productivity
stage: idea
best-fit customer: UNPROVEN. Founders and small sales teams, 1 to 20 people selling, at B2B software companies and service firms. From market research, no customer has confirmed it.
competitive alternatives: a stack of Apollo or Clay, Gojiberry at $99/mo, Instantly or Smartlead, a shared inbox, Calendly and HubSpot; Explee at about $0.03 per email; a lead-gen agency on a retainer; hiring a first SDR; referrals and doing nothing
value metric: UNPROVEN. Starting guess is the workspace per month plus usage, with meetings held as the number we report.
constraints: two founders, both full-time, both build and sell. Neither has run outbound for real, only tried the tools. Runway not yet stated. Stack fixed by the founders on 2026-12-21: Turborepo, Next.js, TanStack, Node, tRPC, Prisma, MongoDB, BullMQ. Six releases: 75 percent of the OS by the end of Release 3, the complete OS by Release 5, polish only in Release 6. LinkedIn bans automation in its user agreement and briefly banned Artisan in January 2026. Gmail and Microsoft reject bulk mail that fails their sender rules.
surfaces: none yet. Planned: app (apps/app), website (apps/website), API (apps/api), workers (apps/worker). See docs/03-architecture-and-stack.md.
analytics: none yet
payments: none yet. Provider is open question 5.
content skills: tweet-create, linkedin-create, reddit-content-pack, launch-content-pack, daily-content-pack
weekly review day: Monday
interview cadence: none. Founders dropped discovery on 2026-12-21. Talk to every invited workspace from 29 March 2027, the start of outside invitations in Release 2.

## Engineering

test command: pnpm check (exists after the foundation plan)
verify surface: pnpm db:up && pnpm dev, then the app in a browser on the Docker stack
ci: github actions, added in the foundation plan
deploy gate: no production deploy, no production schema push and no message to a real prospect without a founder
lessons review day: Friday
plan before build: yes. Any change over one file gets a /plan.

## Autonomy defaults
Reversible work proceeds. Always pause for: production deploys, data deletion, customer messages, payments, merges, force-push. Add your own gates below.
- Any outbound message sent on behalf of us or a customer
- Any spend, including domains, mailboxes, data credits, tool subscriptions
- Any login to a customer's email or LinkedIn account
- Any new package not on `.claude/allowed-deps.json`

## Model roles (optional)
code delegates: inherit
judgment and prose: inherit
reviewers: inherit, and a second family when available
cold readers (litmus, debate judge, artifact slop test): a different family than the author

## North star test, 2026-12-21
Passes six of seven. It expresses the value the customer buys, leads revenue, is something we can act on, is easy to explain, and is hard to inflate the way "leads found" or "emails sent" are.
Soft point: measurable. "Qualified" and "held" need a written definition the customer signs off on. Working definition: a calendar event that took place, with a person at a company matching the workspace's ICP, that the workspace marks qualified within 48 hours.
review_on: 2027-01-15
