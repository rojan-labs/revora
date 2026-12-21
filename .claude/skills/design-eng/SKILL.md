---
name: design-eng
description: The one entry point for every interface change, review and piece of UI feedback in Revora (apps/app, apps/admin, apps/website, packages/ui), including icons, illustrations, motion and copy. Loads the founder's global design-eng skill, its learning log and this project's design system, then routes to the right sub-skill. Use before the first UI edit of any task, when reviewing a screen, and the moment a founder comments on how something looks or feels.
---

# Design eng, for Revora

The founders' bar is Linear and Notion. Their words: "I don't like primitive type of UI designs", "the UI should look complete modern", "custom illustrations, icons and things like that as a custom SVG". This skill exists so that bar is never missed. A hook blocks the first UI edit of a session until you have been here.

## 1. Load, in this order, every time

1. `~/.claude/skills/design-eng/learning-log.md`. The founder's preferences across all projects. Its entries override everything below.
2. `docs/design-learning-log.md`. What the founders have said about Revora's UI.
3. `docs/07-design-system.md`. Direction, tokens, shell, components, icons, illustrations, the never list.
4. `~/.claude/skills/design-eng/SKILL.md` and `~/.claude/skills/design-eng/references/premium-ui.md`. The routing table and the house rulebook.
5. `.claude/rules/frontend.md` or `.claude/rules/website.md`, whichever the file falls under.

If `~/.claude/skills/design-eng` is missing on this machine, say so in your reply, carry on with items 2, 3 and 5, and do not pretend the full pass ran. The global skill is not copied into this repository because one library it bundles forbids redistribution.

## 2. Say the direction before writing code

In your reply, before the first edit: the screen's one job, who does it, the density (dense tool, comfortable, marketing), and which existing screen it should feel like. Revora's standing answers are "calm, exact, quick", Linear for structure, Notion for warmth, one cobalt accent, Geist.

## 3. Route to the sub-skill the task needs

Paths are relative to `~/.claude/skills/design-eng/vendor/`. Read the sub-skill in full before using it.

| Task in Revora | Read |
|---|---|
| Any motion: timing, easing, several elements moving together | `emilkowalski/emil-design-eng/SKILL.md`, then `animate/` or `choreograph/` |
| A dialog, sheet, menu, side panel, page change, number change, skeleton reveal, streaming draft | `transitions-dev/transitions-dev/SKILL.md` |
| The agent working: thinking state, a row being worked, a draft arriving | `libraries-dev/SKILL.md` and the matching reference. Once per screen at most |
| Making a generated draft look like it is being written | `transitions-dev/transitions-ui-generation/` |
| Website product demos and animated product scenes | `stageshow/SKILL.md` |
| Layout, spacing, type and polish on a new screen | `taste-skill/taste-skill/SKILL.md` |
| Interface copy: labels, errors, empty states | `jakubkrehel/better-writing/`, `taste-skill/taste-copywriting/SKILL.md` |
| Icons, radius, shadows | `jakubkrehel/better-ui/`, then the `add-icon` skill |
| Colour and contrast | `jakubkrehel/better-colors/` |
| Reviewing a screen or flow | `jakubkrehel/better-interface/SKILL.md` |
| Reviewing a diff or pull request | `jakubkrehel/interface-review/` |
| Every state of a component with a switcher | `jakubkrehel/state-machine/` |
| Worst-case data: long names, 0 rows, 10,000 rows | `jakubkrehel/break/SKILL.md`, `emilkowalski/break-ui/` |
| Every width from phone to desktop | `jakubkrehel/viewport-audit/` |
| Two or three different takes to choose from | `jakubkrehel/variant/SKILL.md`, `emilkowalski/prototype/` |
| Finding missing or janky motion across the app | `transitions-dev/motion-scan/`, `emilkowalski/improve-animations/` |
| Gestures: drag on the pipeline board, swipe in the inbox on a phone | `emilkowalski/gestures/` |
| Layout shift when data arrives | `emilkowalski/fix-layout-shift/` |

## 4. Build

- Components come from `@revora/ui`. A missing one is added there with every state, never one-off in a screen.
- Tokens only. No raw colour, no inline style, no new CSS file per component.
- The product's nouns get icons from our own set. A missing one goes through `add-icon`. Every empty, error, no-access and not-found state gets an illustration through `add-illustration`.
- Real states with real worst-case content: none, one, the longest name, 10,000 rows, failed, slow, no permission.

## 5. Review, as a separate step

1. Screenshots of every changed screen at 320, 390, 768 and 1440 wide, in light and dark. Critique them yourself, fix, and repeat until you would score it 10 out of 10.
2. The pre-ship checklist at the end of `premium-ui.md`, item by item.
3. Every entry of both learning logs against the result.
4. Keyboard only through the main action. Reduced motion on.
5. The `design-reviewer` agent for anything a customer will see.

Say in the report what you looked at and what you could not.

## 6. When a founder comments on the UI

Before changing any code, in the same turn:

1. Add an entry to `docs/design-learning-log.md`, with their words quoted.
2. If it applies beyond Revora, add or sharpen the entry in `~/.claude/skills/design-eng/learning-log.md` in that file's format.
3. Turn it into a rule in `docs/07-design-system.md`. If it can be checked by a machine, add it to `.claude/hooks/check-edit.py` with a case in `test-hooks.py`.
4. Fix every place it applies, in every app, and say in one line what you logged.

The same comment twice means step 1 to 3 were skipped.

## Never

The full list is in `docs/07-design-system.md`. The ones that slip through most: gradients and glows, rows of identical cards, bento as a template, decorative numbering, em or en dashes in copy, hard black rules and square 4px controls, stacks of separators, a generic spinner, a sparkles icon for the agent, emoji as icons, pasted SVG markup, native form controls, fake logos or numbers, device mockups.
