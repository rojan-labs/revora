# Agents

This repository's instructions for AI agents are in [CLAUDE.md](CLAUDE.md). Read it first. It is binding for every agent, whatever tool runs it.

- Rules: `.claude/rules/`. Each file is binding. Files with a `paths` header apply when you touch matching files.
- Skills: `.agents/skills/`, which is a link to `.claude/skills/`. Use the skill whose description matches the task.
- Sub-agents: `.claude/agents/`. Engineers write, reviewers only read.
- Hooks: `.claude/hooks/`. If your tool does not run them, follow what they check by hand: `guard-bash.py`, `guard-write.py`, `check-edit.py` and `design-reminder.py` say what is refused.

Any interface change starts with the `design-eng` skill. No exceptions for small changes.

No AI attribution in commits or pull requests. Do not commit or push unless asked.
