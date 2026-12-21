---
description: Review the current interface change against the design system, the design-eng checklist and the founder's learning log
argument-hint: [screen or path, optional]
---

Run the `design-reviewer` agent over the current change. If I named a screen or path, review that: $ARGUMENTS

Give it the list of changed files under `apps/app`, `apps/admin`, `apps/website` and `packages/ui`. It takes screenshots at 320, 390, 768 and 1440 in light and dark, walks the founder's learning log entry by entry, the never list in `docs/07-design-system.md` and the design-eng pre-ship checklist, and reports findings as `must fix`, `should fix` or `polish`.

Report its findings most severe first, with the screen, width and theme. Say which screenshots were taken and which were not. Fix nothing until I have seen the list. A review with no screenshots is a partial review. Say so.
