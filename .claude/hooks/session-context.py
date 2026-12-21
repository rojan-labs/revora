#!/usr/bin/env python3
"""SessionStart hook.

Prints the current phase and the most recent learning-log and design
learning-log entries, so each session starts with the same context.
Output on stdout is added to the session context. Always exits 0.
"""
import os
import re

PROJECT_DIR = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
RECENT = 5


def read(path: str) -> str:
    try:
        with open(os.path.join(PROJECT_DIR, path), encoding="utf-8") as handle:
            return handle.read()
    except OSError:
        return ""


def current_phase() -> str:
    match = re.search(r"^## Current phase:\s*(.+)$", read("CLAUDE.md"), flags=re.MULTILINE)
    return match.group(1).strip() if match else "unknown"


def recent_learnings() -> list:
    titles = re.findall(r"^### (\d{4}-\d{2}-\d{2}: .+)$", read("docs/learning-log.md"), flags=re.MULTILINE)
    return titles[-RECENT:]


def recent_design_entries() -> list:
    entries = re.findall(r"^- (20\d{2}-\d{2}-\d{2}.*)$", read("docs/design-learning-log.md"), flags=re.MULTILINE)
    return [entry[:160] for entry in entries[-RECENT:]]


def main() -> None:
    lines = [f"Revora. Phase: {current_phase()}."]
    learnings = recent_learnings()
    if learnings:
        lines.append("Recent learning-log entries (read docs/learning-log.md before related work):")
        lines.extend(f"  - {title}" for title in learnings)
    design = recent_design_entries()
    if design:
        lines.append("Recent design corrections (docs/design-learning-log.md):")
        lines.extend(f"  - {entry}" for entry in design)
    lines.append("UI work runs through the design-eng skill.")
    print("\n".join(lines))


if __name__ == "__main__":
    try:
        main()
    except Exception:  # a broken context hook must never block a session
        pass
