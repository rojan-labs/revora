# Product map

Every part of Revora, tagged with the release that ships it. R1 is about 80 percent of the OS. R2 completes it. R3 adds nothing new and polishes everything.

A row not on this page is not in scope. Ask a founder before building it.

## How the OS fits together

A workspace tells Revora who it sells to. Revora watches for companies showing a reason to buy now, finds the right person, researches them, drafts a message, and puts it in front of a human to approve. Replies land in one inbox. A yes becomes a meeting, a meeting becomes a deal, and the deal is tracked to won or lost. An agent does the legwork at each step and a person stays in charge of anything that leaves the building.

The places in the sidebar, in order: Today, Signals, Leads, Sequences, Approvals, Inbox, Meetings, Pipeline, Insights, Settings.

## A. Workspace and foundation

| Part | Release | What it does |
|---|---|---|
| Sign-up, sign-in, sessions, password reset, Google sign-in | R1 | |
| Workspaces, members, invites, roles (owner, admin, member, viewer) | R1 | |
| Onboarding from a website URL | R1 | Reads the workspace's site, drafts the ICP, the offer and three sample messages for the person to correct |
| Today | R1 | What needs a person now: approvals waiting, replies to answer, meetings today, tasks due |
| Command menu and keyboard shortcuts | R1 | |
| Notifications in app and by email | R1 | |
| Appearance: theme, density, accent | R1 | |
| Billing: plans, trial, card, invoices, usage | R1 | |
| Audit log | R1 | Every send, approval, export and settings change, with who and when |
| SSO, SCIM | R2 | |
| Agency mode: one login, many client workspaces, shared templates | R2 | |
| Installable app on phones | R2 | |

## B. Find: signals and leads

| Part | Release | What it does |
|---|---|---|
| ICP profiles | R1 | Who to look for: industry, size, place, roles, stack, exclusions, and words that describe a good fit |
| Signal: hiring posts | R1 | A company posts a job that implies a need |
| Signal: funding and company news | R1 | |
| Signal: job changes | R1 | A past buyer or a matching role starts somewhere new |
| Signal: technology change | R1 | A company adds or drops a tool |
| Signal: public posts and engagement | R1 | A person posts or engages on a topic the workspace tracks, from sources that allow it |
| Signal: website visitors | R2 | Company-level identification of who visited the workspace's site |
| Signal: custom | R2 | A rule the workspace writes over any source, plus signals pushed by webhook |
| Company and person records | R1 | Deduplicated, with sources and dates on every field |
| Enrichment waterfall | R1 | Tries providers in order for email and company facts, stops at the first verified answer |
| Email verification | R1 | No unverified address is ever sent to |
| Scoring | R1 | Fit and timing, each with the reasons shown |
| Lists and saved views | R1 | |
| CSV import and export | R1 | |
| Lookalike search from won deals | R2 | |

## C. Reach: outreach

| Part | Release | What it does |
|---|---|---|
| Connected mailboxes (Google, Microsoft) | R1 | |
| Sending domain checks: SPF, DKIM, DMARC, blocklists | R1 | |
| Warm-up status and sending limits per mailbox | R1 | |
| Sequences: email steps, waits, manual tasks, branches on reply | R1 | |
| Research per lead | R1 | A short brief with sources, written by the agent |
| Message drafting from the brief and the workspace's proof | R1 | |
| Approval queue | R1 | Nothing sends without a person, by default. Approve, edit, reject, with a keyboard path |
| Send windows, time zones, daily caps, mailbox rotation | R1 | |
| Suppression list, unsubscribe link, bounce and complaint handling | R1 | |
| LinkedIn steps as manual tasks | R1 | Revora drafts the note, the person sends it themselves |
| A/B variants | R1 | |
| LinkedIn through a connected account | R2 | Behind a provider interface. A founder decision on the account risk comes first |
| Calls and voicemail tasks with scripts | R2 | |
| Open and click tracking | R2 | Off by default because it hurts delivery |

## D. Converse: inbox

| Part | Release | What it does |
|---|---|---|
| One inbox across all connected mailboxes | R1 | |
| Reply classification | R1 | Interested, not now, not the right person, objection, out of office, unsubscribe |
| Suggested replies | R1 | Drafted from the thread and the workspace's proof, sent only by a person |
| Booking link and time proposals | R1 | |
| Snooze, assign, internal notes | R1 | |
| Auto-reply within rules the workspace sets | R2 | |
| LinkedIn messages in the same inbox | R2 | |

## E. Meet

| Part | Release | What it does |
|---|---|---|
| Calendar connection (Google, Microsoft) | R1 | |
| Meeting record with outcome: held, no-show, qualified | R1 | |
| Pre-meeting brief | R1 | One page on the person, the company, the thread so far |
| Follow-up draft after the meeting | R1 | From notes the person types |
| Notetaker with transcript and summary | R2 | |
| Proposal and quote drafts from past work | R2 | |

## F. Close: pipeline

| Part | Release | What it does |
|---|---|---|
| Deals on a board and in a table, with stages the workspace names | R1 | |
| Companies, people, activity timeline | R1 | The timeline fills itself from signals, messages and meetings |
| Tasks and reminders | R1 | |
| Custom fields | R1 | |
| Next-step nudges | R1 | A deal with no next step is flagged |
| Two-way sync with HubSpot and Salesforce | R2 | |
| Forecast | R2 | |
| Documents and e-signature hand-off | R2 | |

## G. Agents

| Part | Release | What it does |
|---|---|---|
| The agent run log | R1 | What it did, on what evidence, what it cost |
| Autonomy level per workspace and per sequence | R1 | Draft only, approve each, approve in batches |
| Playbooks | R1 | The workspace's voice, proof points, do and don't lists |
| Full autonomy within guard rails | R2 | Only after a workspace has approved enough messages unchanged |
| Chat with the agent over workspace data | R2 | |

## H. Insights

| Part | Release | What it does |
|---|---|---|
| Funnel: signals to leads to sent to replies to meetings to deals | R1 | |
| Which signals and messages led to meetings | R1 | |
| Mailbox health | R1 | |
| Team activity | R2 | |
| Coaching from threads and transcripts | R2 | |

## I. Platform

| Part | Release | What it does |
|---|---|---|
| Slack notifications | R1 | |
| Outgoing webhooks | R1 | |
| Public API and API keys | R2 | |
| MCP server so other agents can use Revora | R2 | |
| Zapier and Make | R2 | |

## J. Our own admin portal

| Part | Release | What it does |
|---|---|---|
| Tenants, plans, usage, suspension | R1, minimal, inside `apps/api` scripts and one protected page | |
| Full portal in `apps/admin`: support sessions, refunds, feature flags, abuse review | R2 | |

## K. Website

| Part | Release | What it does |
|---|---|---|
| Home, product, pricing, security, about, legal, changelog | R1 | |
| Comparison pages and a blog | R2 | |

## Release 3

No new rows. Performance, motion, empty states, accessibility, onboarding, copy, docs and help. The list is in `.rstack/plans/release-3.md`.

## Never build

- Sending without a verified address, an unsubscribe path and a suppression check.
- Automating a person's LinkedIn account without their explicit connection and a founder decision on the risk.
- Buying or scraping personal data from sources whose terms forbid it.
- Fake personalisation: inventing a fact about a prospect. Every claim in a draft traces to a stored source.
- Auto-sending at full autonomy to a workspace that has not earned it.
- Training on one workspace's data for another workspace.
