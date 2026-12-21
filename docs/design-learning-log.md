# Design learning log

What the founders have said about Revora's interface. Read at the start of every UI task, together with the founder's global log at `~/.claude/skills/design-eng/learning-log.md`, which this file adds to and never replaces.

Format, one line per lesson, newest first:
`- YYYY-MM-DD · <rule>. Why: <the founder's words or what broke>. Where it is enforced: <doc, hook check, test, or "rule only">.`

Log at the moment of the comment, before changing code. The same lesson again sharpens its entry and never adds a second one.

## Entries

- 2026-12-21 · The interface must look complete and modern, with detail in every control and state, never bare or default. Why: "i dont like primitive type of UI designs and thigns like that", "the UI should look complete modern using nice things here and there". Where it is enforced: `docs/07-design-system.md`, the `design-eng` skill review pass.
- 2026-12-21 · Icons and illustrations are our own, drawn as custom SVG files in one house style. Why: "custom illustrations, icons and things like that as a custom svg". Where it is enforced: `add-icon` and `add-illustration` skills, SVG checks in `.claude/hooks/check-edit.py`.
- 2026-12-21 · The references are Notion, Linear and products at that level. Why: "UI should be inspired from NOTION, Linear and top companies". Where it is enforced: `docs/07-design-system.md`.
- 2026-12-21 · Every UI change uses the libraries, components and patterns from the design-eng skill, and the skill runs on every UI task without exception. Why: "use the libraries, components, predefined things, patterns ... from /design-eng", "keep this on prper project level skill so that it never misses". Where it is enforced: `.claude/skills/design-eng`, `.claude/hooks/design-reminder.py`, `.claude/rules/design.md`.
