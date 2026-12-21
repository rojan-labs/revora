---
paths:
  - "apps/app/**"
  - "apps/admin/**"
  - "apps/website/**"
  - "packages/ui/**"
---

# Design rule

Short and binding. The bar is Linear and Notion. The decisions are in `docs/07-design-system.md`.

## Before any UI edit

Run the `design-eng` project skill. It loads the founder's global design-eng skill and its learning log, then the project's own. Do this before the first edit to a component, a screen, a style, an icon, an illustration or interface copy. A hook blocks the first UI edit of a session until the skill has been read.

Run it again the moment a founder comments on the interface.

## When a founder corrects the UI

In the same turn, before replying:

1. Add the correction to `docs/design-learning-log.md`, quoting their words.
2. Add or sharpen the entry in the global design-eng learning log at `~/.claude/skills/design-eng/learning-log.md`.
3. Fix every place it applies, in every app, not only the screen that was named.

The same comment twice means a step was skipped.

## Never

- Purple or blue gradients, gradient text, glowing blobs, glass on cards, neon on black.
- Rows of identical cards with an icon in a tinted circle. Bento grids as a template. Boxed stat strips.
- Decorative numbering such as "01 / Features". Em dashes or en dashes in interface copy.
- Hard black 1px rules, square 4px controls, flat boxed panels. Stacks of full-width separators.
- A generic spinner or grey skeleton blocks. Loading is our mark at the size of what it stands for.
- Fake logos, fake testimonials, fake numbers, device mockups.
- Title Case headings. "Get started" and "Learn more" as button labels.
- A raw colour, an inline style object, an emoji as an icon, pasted SVG markup, a sparkles icon for AI.
- A second font family. A script font anywhere but a short hand-drawn annotation.

## Done means

- Screenshots of every changed screen at 320, 390, 768 and 1440 wide, in light and dark, with the longest real content and with none.
- Keyboard only through the main action.
- The design-eng pre-ship checklist walked item by item, and the learning log walked entry by entry.
- The report says what was looked at and what was not.

A UI change with no screenshots is not done. Say so plainly if the app could not be run.
