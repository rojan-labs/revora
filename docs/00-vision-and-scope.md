# Vision and scope

## What Revora is

An operating system for sales, for small teams that sell to other businesses and have no room for a stack of ten tools and a person to run them.

Today such a team rents a lead database, a signal tool, a sequencer, a warm-up service, an inbox, a scheduler, a notetaker and a CRM, and copies rows between them. Each tool is good at its one step. Nobody owns the gaps, so a reply sits unanswered for two days and a signal arrives after the moment has passed.

Revora does the whole run in one place. It watches for reasons to buy, finds the person, researches, drafts, asks a human to approve, handles the reply, books the meeting and tracks the deal. An agent does the legwork. A person decides what leaves.

## Who it is for

First: founders and small sales teams, 1 to 20 people selling, at B2B software companies and service firms. They can try it without talking to us.

Later: agencies that run outbound for clients, through agency mode in Release 4.

Not for: enterprises with a sales operations team and a Salesforce administrator. They will ask for things that pull the product away from small teams.

## Why now, and why us

The research is in `docs/research/market.md`. In short:

- Gojiberry reports about $5M in yearly recurring revenue from about 4,000 customers at $99 a month, 14 months after starting. Small teams pay for warm leads without a sales call.
- The first agents that promised to replace a sales rep lost most of their customers. They sent a lot and booked little, and nobody could see why.
- The companies building a new CRM have raised $20M to $53M each and are aimed at replacing Salesforce for bigger teams.

Nobody has built the full run for the small team with a human in charge of what is sent. That is the gap Revora goes for.

The founders' decision on 21 December 2026 was to build the full OS without a discovery round first. That is a bet without customer evidence, and `.rstack/bets/os-release-1.md` says so and names the date it gets judged.

## Principles

1. **The run is the product.** Each part hands its result to the next without the person copying anything.
2. **A person approves what leaves.** Trust is earned one approved message at a time, and autonomy is something a workspace turns up.
3. **Show the evidence.** Every lead says why it is here. Every draft says what it is based on. Every agent step is in a log.
4. **Fewer, better messages.** We optimise for meetings held, never for messages sent.
5. **Calm software.** Fast, keyboard first, nothing decorative, nothing that shouts.

## Six releases

| Release | What it is | Target |
|---|---|---|
| Release 1 | Foundation, then signal to approved send to a seen reply. 22 rows | 12 March 2027 |
| Release 2 | Reply to meeting to follow-up, billing, first outside workspaces. 22 rows | 30 April 2027 |
| Release 3 | Pipeline, insights, platform, website, public launch. 17 rows. 75 percent of the OS is shipped | 11 June 2027 |
| Release 4 | CRM sync, agency mode, SSO, MCP, the full admin portal. 10 rows | 16 July 2027 |
| Release 5 | LinkedIn, full autonomy, tracking, notetaker. 10 rows. The map is complete | 20 August 2027 |
| Release 6 | Polish only. No new features | 17 September 2027 |

The dates are plans, written before any code exists. `docs/09-roadmap.md` holds the detail.

## Never build

The list is at the foot of `docs/02-product-map.md` and repeated in `.claude/rules/product-scope.md`. The short form: no sending without the safety checks, no automating someone's LinkedIn account without their connection and a founder decision, no data from sources that forbid it, no invented facts about a prospect, no unearned full autonomy, no training across workspaces.
