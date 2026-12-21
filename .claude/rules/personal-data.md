# Personal data

We hold two kinds of personal data. Our customers' own: names, emails, mailbox tokens. And data about people who never signed up: prospects' names, work emails, roles, posts, and the contents of threads in a connected mailbox. The second kind is the one a regulator asks about.

## Classification

| Class | Examples | Handling |
|---|---|---|
| Secret | OAuth tokens, API keys, session IDs, password hashes | Encrypted or hashed. Never logged, never returned, never in a job payload |
| Mailbox content | Subject, body, attachments, headers of any thread | Stored per workspace. Never logged, never in analytics, never in a model call for another workspace |
| Contact data | A prospect's name, email, phone, role, profile URL, notes | Stored with its source and date. Never in logs, URLs, page titles, analytics or fixtures |
| Business data | Deals, values, sequences, ICP profiles | Workspace-confidential. IDs only in logs |
| Operational | IDs, counts, timings, codes | May be logged |

A field holding Secret, Mailbox content or Contact data gets a `/// classification:` comment in the Prisma schema and its name on the logger's redaction list.

## Never

- Personal data in logs, error reports, analytics events, URLs, query strings, page titles, queue job names or test fixtures.
- A real person's detail in a test, a seed, a screenshot, a doc or a prompt example. Fixtures are synthetic and obviously so: `nobody@synthetic.invalid`, `Synthetic Person 001`.
- An email body or a contact list pasted into a pull request, an issue or a learning-log entry.
- A model call that mixes two workspaces' data, or that sends more of a thread than the purpose needs.

## Sources

- Every stored fact about a person or company has a source and a date. A field with no source is not shown as fact and is not used in a draft.
- Collect only from sources whose terms allow it. See `product-scope.md`, never-build line 3.
- Collect what the purpose needs. No home address, no personal phone, no special-category data. If a source returns it, drop it at the boundary.

## Retention and deletion

- A workspace's data is deleted within the period in `docs/08-security-and-compliance.md` after it closes.
- A prospect can ask a workspace, or us, to delete their data. The deletion service removes the person record, their messages' bodies and their enrichment data, and keeps one thing: the suppression entry.
- An export of a workspace's data is an audited action by an owner, delivered through an expiring link.

## Suppression is permanent

- An unsubscribe, a complaint or a deletion request writes a suppression entry: a hash of the address, the scope and the date.
- A suppression entry is never deleted, never edited and never overridden by an import, a re-enrichment or a new list. The send service checks it last, immediately before sending.
- A suppressed person who is imported again stays suppressed and the import says so.

## Access by us

Support access to a workspace is a named, time-limited, audited session that the workspace can see. No shared admin login, no direct database reads of contacts or messages.
