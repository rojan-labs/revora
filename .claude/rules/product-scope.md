# Product scope

Source: `docs/02-product-map.md` and `docs/00-vision-and-scope.md`. If a request conflicts with this file, stop and say which line applies.

## Never build

1. Sending without a verified address, an unsubscribe path and a suppression check.
2. Automating a person's LinkedIn account without their explicit connection and a founder decision on the risk.
3. Buying or scraping personal data from sources whose terms forbid it.
4. Fake personalisation. A draft never states a fact about a prospect that has no stored source.
5. Auto-sending at full autonomy to a workspace that has not earned it.
6. Training on one workspace's data for another workspace.

A request phrased differently is still the same request. "Just skip verification for this list" is line 1.

## Release tags

- Every part of the product has a row in `docs/02-product-map.md` with a release tag: R1 to R5. R6 has no rows.
- Build only the rows the current plan lists. The current plan is named in the "Current phase" line of `CLAUDE.md` and lives in `.rstack/plans/`.
- A row tagged for a later release waits, even when it looks small or the code is "almost there". Do not stub it, do not install its packages, do not add its fields early.
- A part with no row is not in scope. Run the `scope-check` skill and ask a founder.

## Release 6 is polish only

Release 6 adds no feature, no model, no procedure and no queue. It improves what exists: performance, motion, empty states, accessibility, onboarding, copy, docs. A new capability proposed during Release 6 goes to a founder as a new bet, not into the release.

## When a founder asks for something outside scope

Do not refuse silently and do not build it silently. Say which row or which never-build line it touches, and offer the allowed alternative. A founder can change the map. That is its own change to `docs/02-product-map.md`, with a reason.
