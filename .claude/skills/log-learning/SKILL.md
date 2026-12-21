---
name: log-learning
description: Record a correction, a decision or a lesson in docs/learning-log.md, and UI feedback in docs/design-learning-log.md, the moment it happens. Use when a founder corrects something, settles an open question, or when a bug teaches something that applies beyond one file.
---

# Log a learning

## Where

| Kind | File |
|---|---|
| Product, architecture, process, a settled open question | `docs/learning-log.md` |
| Anything about how the interface looks, feels or reads | `docs/design-learning-log.md`, and the founder's global log at `~/.claude/skills/design-eng/learning-log.md` if it applies beyond Revora |
| A rule the engineering loop should hold | also a row in `.rstack/lessons.md` through `/automate-me` |

## Entry format, newest first

```
### YYYY-MM-DD: <short title>

What we believed: ...
What happened: "<the founder's words, or what broke>"
What we do now: ...
Enforced by: <rule file, hook check, test, or "rule only">
```

Design entries use the one-line format at the top of `docs/design-learning-log.md`.

## Then

1. Make it binding: a line in the matching file under `.claude/rules/`, or in `docs/07-design-system.md`.
2. If a machine can check it, add it to `.claude/hooks/check-edit.py` or the lint config, with a case in `test-hooks.py`.
3. Fix every existing place it applies, not only the one that was named.
4. Move a settled row out of `docs/10-open-questions.md`.
5. Say in one line what you logged.

No secrets, tokens, customer names or prospect data in a log.
