---
name: scope-check
description: Decide whether a requested feature or change is in scope for the current release of Revora. Use when a request is not on the product map, carries a later release tag, or might be on the never-build list.
---

# Scope check

1. Read the "Current phase" line in `CLAUDE.md` and the current plan in `.rstack/plans/`.
2. Find the request in `docs/02-product-map.md`.

| Finding | Answer |
|---|---|
| On the map with the current release tag | In scope. Go on |
| On the map with a later tag | Not now. Say which release. A founder can pull it forward, and something of equal size moves back |
| Not on the map | Ask a founder. Say what job it does, for whom, and what it would displace |
| On the never-build list | No. Say which line and offer the allowed alternative |
| Current phase is Release 3 and it changes behaviour | No. Release 3 is polish only |

3. Reply in three lines: the finding, the reason, the next step.

A founder's yes is recorded in `docs/learning-log.md` and the map is updated in the same change.
