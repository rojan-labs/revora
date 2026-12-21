# Security rules

Source: `docs/08-security-and-compliance.md`. These apply to every line of application code.

## The request pipeline

Fastify runs, in order: request ID, rate limit, session cookie, CSRF check, then tRPC. Plain Fastify routes exist only for webhooks, OAuth callbacks, unsubscribe links, tracking and health. They are declared in `apps/api/src/platform/http` and nowhere else.

## Procedure types

Every tRPC procedure is one of three. There is no fourth.

| Type | Who | Use for |
|---|---|---|
| `publicProcedure` | Anyone | Sign-in, sign-up, password reset, accepting an invite. Never workspace data |
| `authedProcedure` | A signed-in person | Their own profile, their list of workspaces, switching workspace |
| `orgProcedure` | A member of the workspace in the session | Everything that belongs to a workspace |

- `orgProcedure` names its permission: `orgProcedure.meta({ permission: 'sequence.send' })`. A procedure with no permission fails at start-up. Deny by default.
- Permissions live in `packages/shared`. A new action adds a row there and a test case in the same change.
- The check that counts is on the server. Hiding a button is not access control.
- Record-level checks happen in the service. An ID from the client is a claim. Load the record through the tenant client before acting.
- A mutation writes its audit event in the same transaction.

## Input and output

- All external input is hostile: tRPC input, headers, webhook payloads, CSV files, inbound email, scraped pages, model output.
- Inputs use `z.strictObject` from `@revora/shared`, so unknown keys are rejected.
- Outputs have a schema that lists what the client may see. Never return a database row directly.
- No query built from strings. No raw database commands.
- Never render user, prospect or model text as HTML. Inbound email is sanitised and shown in a sandboxed frame without scripts or remote loads.
- Never fetch a URL supplied by a user from the API process. Research and scraping run in the worker through an allowlisted fetcher that refuses private addresses.
- Redirects go only to same-origin paths or a provider on the OAuth allowlist.
- Errors reach the client as a code, a safe message and the request ID. Never a stack trace, a query or an internal name.

## Sessions

- The session is an HttpOnly, Secure, SameSite=Lax cookie. No tokens in URLs, JavaScript or browser storage.
- CSRF: mutations need the custom header the tRPC client sets, and the origin is checked.
- Revoke sessions on password change, role change and removal from a workspace.
- Rate limit and lock out on sign-in, password reset and invite acceptance.
- No custom cryptography or password scheme. No development shortcut that trusts a header.

## OAuth tokens for mailboxes and calendars

These let us send mail as a customer. They are the most valuable secret we hold.

- Encrypted at rest with a key from the environment, per-record nonce, in `packages/integrations`. Decrypted only in the worker process that sends or syncs, at the moment of use.
- Never returned by a procedure, never logged, never put in a job payload. A job carries the mailbox ID.
- Ask for the narrowest scopes that do the job. Adding a scope is a founder decision.
- On disconnect, revoke at the provider and delete our copy.

## Secrets and configuration

- Configuration is read once, in `platform/config`. `process.env` is used nowhere else.
- Nothing secret reaches `apps/app` or `apps/website`. A value there is public by definition.
- Tokens we issue (invites, reset links, unsubscribe links, API keys) are random from `node:crypto`, stored hashed, and expire where that makes sense.
- Env files are never written or read by agents. Add the name to `.env.example`.

## Webhooks

- Verify the signature before parsing. Check the timestamp tolerance. Store the event ID and ignore repeats.
- Respond fast. Write an outbox row and do the work in a job.
- An unsigned provider is not a webhook. Poll it instead.

## Rate limits

- Per IP on public procedures, per person on authed ones, per workspace on anything that costs money: model calls, enrichment, sends.
- Limits live in Redis with keys that include the workspace.

## Browser

- Content Security Policy without inline scripts. `frame-ancestors 'none'`.
- No third-party scripts in the app. Adding a host to the policy needs a reason in the same change.

## When unsure

Run the `threat-model` skill and ask the `security-reviewer` agent. Choosing the safer option and noting the trade-off is always acceptable. Shipping a guess is not.
