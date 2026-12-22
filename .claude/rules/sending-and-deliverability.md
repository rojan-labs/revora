# Sending and deliverability

We send messages in other people's names, from their mailboxes. One bad week of sending can put a customer's domain on a blocklist, and that damage outlasts their subscription. This file is binding on anything that causes a message to leave.

## One path out

- The send service is the only code that hands a message to a mailbox provider. Nothing else calls the provider's send API: not a router, not a job handler, not a script, not a test helper pointed at a real mailbox.
- The checks below live inside the send service. A caller cannot skip them, reorder them or pass a flag to relax them. There is no "force" option.

## What the send service checks, every time, in this order

1. **Approval.** The message was approved by a named person, or the workspace's autonomy level allows this send and the audit log records that.
2. **Verified address.** The recipient's address has a verification result of "valid" that is recent enough. Unknown, risky or catch-all is not valid.
3. **Unsubscribe path.** The message carries a working unsubscribe link and the list-unsubscribe headers.
4. **Mailbox state.** Connected, not paused, domain checks passing: SPF, DKIM, DMARC, not on a blocklist we watch.
5. **Caps.** The mailbox's daily cap and its warm-up cap for today. The lower one wins.
6. **Window.** Inside the sequence's send window in the recipient's time zone, and the minimum gap since this mailbox's last send has passed.
7. **Suppression, last.** The recipient is not suppressed for this workspace or globally. This check runs immediately before the hand-off, after every other step, so nothing can slip in between.

A failed check does not throw the message away. It records the reason on the message and either reschedules (caps, window) or stops and shows a person why (address, mailbox, suppression).

## Bounces, complaints and replies

- A hard bounce suppresses the address and counts against the mailbox. A soft bounce retries with backoff, then counts.
- A complaint suppresses the address and pauses the sequence for that person at once.
- When a mailbox's bounce rate or complaint rate passes the threshold in `docs/08-security-and-compliance.md`, the mailbox pauses itself and tells the workspace. A person resumes it. Code never resumes it on its own.
- Any reply stops the sequence for that person before the next step is considered.

## Mailbox rotation and warm-up

- Rotation spreads a sequence across the workspace's connected mailboxes within each one's caps. It never raises a cap.
- A new mailbox starts at the warm-up cap and rises on the schedule in the docs. Warm-up limits are not a setting a workspace can raise.

## Tracking

Open and click tracking is off by default and is Release 5. It hurts delivery. Do not add a pixel or a link rewrite early.

## LinkedIn

- From Release 2 a LinkedIn step is a manual task. Revora drafts the note. The person opens LinkedIn and sends it themselves. We do not log in, click or send for them.
- Never automate a person's LinkedIn account without their explicit connection and a founder decision on the account risk. That is a never-build line. When it arrives in Release 5 it sits behind a provider interface with its own limits and its own threat model.

## Wording

Never promise delivery, inbox placement, replies or meetings, in the interface or in a draft. See `claims-and-wording.md`.

## Tests required

Each check has a test that proves the send is refused when it fails, and a test that a retry of a sent message sends nothing. See `testing.md`. Anything that sends is reviewed by the `deliverability-reviewer` agent.
