---
name: threat-model
description: Work through what can go wrong before touching auth, sessions, tenant data access, mailbox or calendar tokens, sending, webhooks, imports, exports, billing or a new vendor in Revora. Use at the risk gate of build-feature and before any change to packages/db tenant scoping or packages/integrations.
---

# Threat model

Write the answers in the reply, briefly. Fix the design before writing code.

## 1. What is being protected

Name the assets the change touches: sessions, OAuth tokens, prospect contact data, message bodies, the customer's sending reputation, money, another workspace's rows.

## 2. Who could misuse it

- A signed-in member of another workspace.
- A member with a lower role.
- Someone with a stolen session or invite link.
- A prospect replying with hostile content, including instructions aimed at the model.
- A web page we read during research.
- A vendor sending a forged or replayed webhook.
- A customer using us to spam.
- Us, by mistake: a bad deploy, a job that loops.

## 3. Walk each one

For each actor: what could they read, change, send or spend through this change? What stops them, and where is that enforced? "The app hides the button" is not an answer.

## 4. Checks that must hold

- `orgId` from the session or a validated job payload only.
- A permission named on the procedure.
- Input validated by schema, sizes capped.
- Webhooks verified by signature and safe to replay.
- Tokens encrypted at rest, decrypted only in `packages/integrations`, absent from logs.
- Sends go through the send service.
- Rate limits on anything that costs money or reputation.
- An audit event for the action.
- A kill switch for anything that sends or spends.

## 5. Tests

Each stop named in step 3 gets a test that tries to get past it.

Then ask for the `security-reviewer` agent, with these notes.
