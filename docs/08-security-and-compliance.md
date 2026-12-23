# Security and compliance

Revora holds mailbox tokens, calendars and lists of other people's contacts, and sends email in customers' names. A leak or a spam run ends the company. This page is the working standard until a formal review replaces it.

## Access

- Sessions are httpOnly, secure, same-site cookies. No tokens in browser storage or URLs.
- Every tRPC procedure is one of `publicProcedure`, `authedProcedure` or `orgProcedure`. `orgProcedure` names the permission it needs.
- Roles: owner, admin, member, viewer. Permissions are a table in `packages/shared`, used by the API to decide and by the app only to hide what would be refused.
- `orgId` comes from the session. A procedure that accepts `orgId` as input fails review.
- Rate limits on sign-in, invites, sends and anything that costs money.

## Tenant isolation

See `.claude/rules/multi-tenancy.md`. The tenant client in `packages/db` is the only path to tenant data. Every router and every job handler has a two-workspace test.

## Secrets and tokens

- OAuth tokens for mailboxes, calendars and integrations are encrypted at rest with a key from the environment, decrypted only inside `packages/integrations`.
- Nothing secret reaches logs. Pino redacts by path, and a test proves it.
- Env files are made by the founders. Agents never read or write them. `.env.example` lists names only.

## Personal data

- Prospects are people who never agreed to be in our system. We store the least that the job needs, with the source of every field.
- A deletion or objection request removes the person from the workspace and adds a suppression entry that stays.
- Prospect data never appears in logs, analytics, URLs, page titles or test fixtures.
- Message bodies are stored with the workspace's data and are not readable by us without a recorded support session.

## Sending law and provider rules

Facts here need a source before they go into product copy. Tagged [M] where taken from secondary sources in December 2026.

| Rule | What we do |
|---|---|
| Google, Yahoo and Microsoft bulk sender rules [M] | SPF, DKIM and DMARC checked before a mailbox may send. One-click unsubscribe. Complaint rate watched, sending paused near 0.3 percent |
| CAN-SPAM (US) [M] | Real sender identity, a postal address in the footer setting, a working opt-out honoured at once |
| GDPR and ePrivacy (EU, UK) [M] | Workspace records its lawful basis. First message says where the data came from on request. Objection means suppression. Country rules for cold B2B email differ, so the workspace can exclude countries |
| CASL (Canada) [M] | Excluded by default until a workspace confirms its consent basis |
| LinkedIn user agreement | Automation of a member's account is forbidden. Manual LinkedIn tasks only, from Release 2. A connected account is Release 5 and needs a founder decision first |

A lawyer has not reviewed this table. That is an open question.

## Abuse

- New workspaces start with low caps that rise with good delivery.
- A workspace whose bounce or complaint rate crosses a line is paused automatically and reviewed by us.
- Content checks on outgoing messages for known scam patterns.

## Audit

`AuditEvent` records every send, approval, export, connection, role change, autonomy change and support session, with who, when and from where. Append only.

## Later

SOC 2 readiness, SSO and SCIM, data residency and a public trust page are Release 4 or after. SSO and SCIM are Release 4 rows.
