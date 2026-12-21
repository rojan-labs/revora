#!/usr/bin/env python3
"""PreToolUse hook for Write, Edit and MultiEdit.

The first time a session edits an interface file, this blocks the edit once and
tells the agent to run the design-eng project skill. The retry passes. It exists
so a "small" UI change can never skip the design rules.
Never blocks other files, and never fails: any error exits 0.
"""
import json
import os
import re
import sys
import tempfile

UI_ROOTS = ("apps/app/", "apps/admin/", "apps/website/", "packages/ui/")
UI_EXTENSIONS = (".tsx", ".css", ".svg", ".mdx")

MESSAGE = (
    "UI file. Before editing, run the design-eng project skill (.claude/skills/design-eng/SKILL.md): "
    "read ~/.claude/skills/design-eng/learning-log.md, docs/design-learning-log.md and docs/07-design-system.md. "
    "Then retry this edit.\n"
)


def main() -> int:
    payload = json.load(sys.stdin)
    session_id = payload.get("session_id")
    file_path = (payload.get("tool_input") or {}).get("file_path", "")
    if not session_id or not file_path:
        return 0

    project_dir = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
    relative = os.path.relpath(file_path, project_dir).replace(os.sep, "/")
    if not (relative.startswith(UI_ROOTS) and relative.endswith(UI_EXTENSIONS)):
        return 0

    safe_id = re.sub(r"[^A-Za-z0-9_-]", "_", str(session_id))
    marker = os.path.join(tempfile.gettempdir(), f"revora-design-eng-{safe_id}")
    if os.path.exists(marker):
        return 0

    with open(marker, "w", encoding="utf-8") as handle:
        handle.write(relative)
    sys.stderr.write(MESSAGE)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:  # a broken reminder must never lock the write tools
        sys.exit(0)
