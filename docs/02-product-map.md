# Product map

Every part of Revora, tagged with the release that ships it. There are six releases. R1 to R3 ship 61 of the 81 rows, which is 75 percent of the OS. R4 and R5 ship the other 20 rows and complete the map. R6 adds nothing new and polishes everything.

A row not on this page is not in scope. Ask a founder before building it.

## The six releases

| Release | Name | Rows | Running total | What a person can do at the end |
|---|---|---|---|---|
| R1 | The first safe send | 22 | 22 of 81 (27%) | Sign up, describe who they sell to, get leads with a reason, approve a researched draft, send it from their own mailbox, and see the reply |
| R2 | The conversation | 22 | 44 of 81 (54%) | Answer replies with a suggested draft, book a meeting, get a brief, send a follow-up, and pay |
| R3 | From meeting to deal | 17 | 61 of 81 (75%) | Run the whole loop, from signal to a won deal, and read what worked. The public launch |
| R4 | Connect and scale | 10 | 71 of 81 (88%) | Sync with a CRM, run client workspaces, plug in other tools, sign in with SSO |
| R5 | More channels, more autonomy | 10 | 81 of 81 (100%) | Reach people on LinkedIn through a connected account, let the agent send within guard rails, record and coach meetings |
| R6 | Polish | 0 | 81 of 81 | The same product, faster and finished |

Each release ends with a full browser walk of everything built so far, from the first step to the last. A release is not done until that walk passes.

## How the OS fits together

A workspace tells Revora who it sells to. Revora watches for companies showing a reason to buy now, finds the right person, researches them, drafts a message, and puts it in front of a human to approve. Replies land in one inbox. A yes becomes a meeting, a meeting becomes a deal, and the deal is tracked to won or lost. An agent does the legwork at each step and a person stays in charge of anything that leaves the building.

The places in the sidebar, in order: Today, Signals, Leads, Sequences, Approvals, Inbox, Meetings, Pipeline, Insights, Settings. A place appears in the sidebar in the release that ships its first row.

## A. Workspace and foundation

| Part | Release | What it does |
|---|---|---|
| Sign-up, sign-in, sessions, password reset, Google sign-in | R1 | |
| Workspaces, members, invites, roles (owner, admin, member, viewer) | R1 | |
| Onboarding from a website URL | R1 | Reads the workspace's site, drafts the ICP, the offer and three sample messages for the person to correct |
| Today | R1 | What needs a person now: approvals waiting, replies to answer, meetings today, tasks due. R1 shows approvals and replies. Meetings and tasks appear when their rows ship |
| Audit log | R1 | Every send, approval, export and settings change, with who and when |
| Notifications in app and by email | R2 | |
| Billing: plans, trial, card, invoices, usage | R2 | |
| Command menu and keyboard shortcuts | R3 | The component is built in R1. This row wires every action into it |
| Appearance: theme, density, accent | R3 | Light and dark work from R1. This row adds density and accent |
| Installable app on phones | R3 | |
| SSO, SCIM | R4 | |
| Agency mode: one login, many client workspaces, shared templates | R4 | |

## B. Find: signals and leads

| Part | Release | What it does |
|---|---|---|
| ICP profiles | R1 | Who to look for: industry, size, place, roles, stack, exclusions, and words that describe a good fit |
| Signal: hiring posts | R1 | A company posts a job that implies a need |
| Company and person records | R1 | Deduplicated, with sources and dates on every field |
| Enrichment waterfall | R1 | Tries providers in order for email and company facts, stops at the first verified answer |
| Email verification | R1 | No unverified address is ever sent to |
| Scoring | R1 | Fit and timing, each with the reasons shown |
| Signal: funding and company news | R2 | |
| Signal: job changes | R2 | A past buyer or a matching role starts somewhere new |
| Signal: technology change | R2 | A company adds or drops a tool |
| Signal: public posts and engagement | R2 | A person posts or engages on a topic the workspace tracks, from sources that allow it |
| Lists and saved views | R2 | |
| CSV import and export | R2 | |
| Signal: custom | R3 | A rule the workspace writes over any source, plus signals pushed by webhook |
| Signal: website visitors | R4 | Company-level identification of who visited the workspace's site |
| Lookalike search from won deals | R4 | |

## C. Reach: outreach

| Part | Release | What it does |
|---|---|---|
| Connected mailboxes (Google, Microsoft) | R1 | |
| Sending domain checks: SPF, DKIM, DMARC, blocklists | R1 | |
| Warm-up status and sending limits per mailbox | R1 | |
| Sequences | R1 | R1 ships email steps, waits and stop on reply. Manual-task steps and branches on reply arrive in R2 with the rows they depend on |
| Research per lead | R1 | A short brief with sources, written by the agent |
| Message drafting from the brief and the workspace's proof | R1 | |
| Approval queue | R1 | Nothing sends without a person, by default. Approve, edit, reject, with a keyboard path |
| Send windows, time zones, daily caps, mailbox rotation | R1 | |
| Suppression list, unsubscribe link, bounce and complaint handling | R1 | |
| LinkedIn steps as manual tasks | R2 | Revora drafts the note, the person sends it themselves |
| A/B variants | R2 | |
| Calls and voicemail tasks with scripts | R3 | |
| LinkedIn through a connected account | R5 | Behind a provider interface. A founder decision on the account risk comes first |
| Open and click tracking | R5 | Off by default because it hurts delivery |

## D. Converse: inbox

| Part | Release | What it does |
|---|---|---|
| One inbox across all connected mailboxes | R1 | R1 reads and syncs threads and stops a sequence on any reply. Reply actions arrive in R2 |
| Reply classification | R2 | Interested, not now, not the right person, objection, out of office, unsubscribe |
| Suggested replies | R2 | Drafted from the thread and the workspace's proof, sent only by a person |
| Booking link and time proposals | R2 | |
| Snooze, assign, internal notes | R2 | |
| Auto-reply within rules the workspace sets | R5 | |
| LinkedIn messages in the same inbox | R5 | |

## E. Meet

| Part | Release | What it does |
|---|---|---|
| Calendar connection (Google, Microsoft) | R2 | |
| Meeting record with outcome: held, no-show, qualified | R2 | |
| Pre-meeting brief | R2 | One page on the person, the company, the thread so far |
| Follow-up draft after the meeting | R2 | From notes the person types |
| Notetaker with transcript and summary | R5 | |
| Proposal and quote drafts from past work | R5 | |

## F. Close: pipeline

| Part | Release | What it does |
|---|---|---|
| Tasks and reminders | R2 | Needed first by manual sequence steps |
| Deals on a board and in a table, with stages the workspace names | R3 | |
| Companies, people, activity timeline | R3 | The timeline fills itself from signals, messages and meetings |
| Custom fields | R3 | |
| Next-step nudges | R3 | A deal with no next step is flagged |
| Two-way sync with HubSpot and Salesforce | R4 | |
| Forecast | R4 | |
| Documents and e-signature hand-off | R4 | |

## G. Agents

| Part | Release | What it does |
|---|---|---|
| Playbooks | R1 | The workspace's voice, proof points, do and don't lists |
| The agent run log | R2 | What it did, on what evidence, what it cost |
| Autonomy level per workspace and per sequence | R2 | Draft only, approve each, approve in batches. In R1 every workspace is fixed at approve each |
| Full autonomy within guard rails | R5 | Only after a workspace has approved enough messages unchanged |
| Chat with the agent over workspace data | R5 | |

## H. Insights

| Part | Release | What it does |
|---|---|---|
| Funnel: signals to leads to sent to replies to meetings to deals | R3 | |
| Which signals and messages led to meetings | R3 | |
| Mailbox health | R3 | |
| Team activity | R3 | |
| Coaching from threads and transcripts | R5 | |

## I. Platform

| Part | Release | What it does |
|---|---|---|
| Slack notifications | R3 | |
| Outgoing webhooks | R3 | |
| Public API and API keys | R3 | |
| MCP server so other agents can use Revora | R4 | |
| Zapier and Make | R4 | |

## J. Our own admin portal

| Part | Release | What it does |
|---|---|---|
| Tenants, plans, usage, suspension | R2, minimal, inside `apps/api` scripts and one protected page | Needed before the first outside workspace |
| Full portal in `apps/admin`: support sessions, refunds, feature flags, abuse review | R4 | |

## K. Website

| Part | Release | What it does |
|---|---|---|
| Home, product, pricing, security, about, legal, changelog | R3 | The website shell, theme switch and home page structure are built in R1 as part of the foundation. This row ships the real content |
| Comparison pages and a blog | R5 | |

## Release 6

No new rows. Performance, motion, empty states, accessibility, onboarding, copy, docs and help. The list is in `.rstack/plans/release-6.md`.

## Never build

- Sending without a verified address, an unsubscribe path and a suppression check.
- Automating a person's LinkedIn account without their explicit connection and a founder decision on the risk.
- Buying or scraping personal data from sources whose terms forbid it.
- Fake personalisation: inventing a fact about a prospect. Every claim in a draft traces to a stored source.
- Auto-sending at full autonomy to a workspace that has not earned it.
- Training on one workspace's data for another workspace.
