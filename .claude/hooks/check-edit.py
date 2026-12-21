#!/usr/bin/env python3
"""PostToolUse hook for Write, Edit and MultiEdit.

Reads the edited file and reports breaches of project rules back to the agent
(exit code 2 sends the message; the edit itself has already happened).
Checks apply to application code and SVG files, not to docs.

ESLint will enforce most of these too. This hook reports them at the moment of
the edit, and covers what a linter cannot see (wording, dashes in copy, SVG files).
"""
import json
import os
import re
import sys

CODE_ROOTS = ("apps/", "packages/")
CODE_EXTENSIONS = (".ts", ".tsx", ".js", ".jsx", ".mjs", ".mdx")
MAX_REPORTED = 20
MAX_ICON_BYTES = 1024
MAX_ILLUSTRATION_BYTES = 4096

ICON_ROOTS = ("packages/ui/src/icons/",)
ILLUSTRATION_ROOTS = ("packages/ui/src/illustrations/", "apps/website/src/illustrations/")
UI_ROOTS = ("apps/app/", "apps/admin/", "apps/website/", "packages/ui/")
APP_ROOTS = ("apps/app/", "apps/admin/", "packages/ui/")

# Text we never ship. See .claude/rules and CLAUDE.md non-negotiable 8.
FORBIDDEN_WORDING = [
    (r"\bguarantee[ds]?\b", "guarantee wording"),
    (r"\b100\s?%\s+(deliverability|inbox|delivery)\b", "a delivery promise nobody can keep"),
    (r"\b(double|triple|10x)\s+your\s+(pipeline|revenue|meetings|replies)\b", "an outcome promise"),
]

# Applies to all application code.
CODE_RULES = [
    (r"\bconsole\.(log|debug|info|warn|error)\(", "Use the application logger (API, worker) or remove the statement (app). No console."),
    (r"@ts-ignore|@ts-nocheck", "Do not silence the type checker. Fix the type."),
    (r":\s*any\b|\bas\s+any\b|<any>", "No `any`. Use a real type or `unknown` with narrowing."),
    (r"\bdangerouslySetInnerHTML\b", "Never render text as HTML."),
    (r"\bMath\.random\(\)", "Not for tokens or IDs. Use node:crypto."),
    (r"\bparseFloat\([^)]*(amount|price|fee|total|cost)", "Money is integer minor units. No floats."),
    (r"\.(skip|only)\(", "Do not skip or isolate tests."),
    (r"eslint-disable", "Do not disable a lint rule. Go through the allowed module instead."),
]

ENV_READERS = (
    "apps/api/src/platform/config",
    "apps/worker/src/platform/config",
    "apps/website/src/config/env.ts",
    "packages/db/src/client.ts",
)
APPEARANCE_STORAGE = ("packages/ui/src/preferences/store.ts", "apps/website/src/lib/theme.ts")
VENDOR_SDKS = r"googleapis|@googleapis/[^'\"]+|@microsoft/microsoft-graph-client|@slack/web-api|stripe"

# (pattern, path fragment or fragments where it is allowed, message)
BOUNDARY_RULES = [
    (r"\b(localStorage|sessionStorage)\b", APPEARANCE_STORAGE, "No tokens or personal data in browser storage. Appearance preferences go through packages/ui/src/preferences/store.ts."),
    (r"from\s+['\"]@prisma/client['\"]", "packages/db/", "Only packages/db may import the Prisma client. Use the tenant `db` your procedure or job receives."),
    (r"\bnew\s+PrismaClient\b", "packages/db/src/client.ts", "Only packages/db/src/client.ts creates database clients."),
    (r"\$runCommandRaw|\bfindRaw\b|\baggregateRaw\b|\$queryRaw", "packages/db/", "Raw database commands bypass tenant scoping."),
    (r"from\s+['\"]@anthropic-ai/sdk['\"]", "packages/ai/", "Only packages/ai may call the model provider."),
    (r"from\s+['\"](bullmq|ioredis)['\"]", ("packages/jobs/", "apps/worker/"), "Only packages/jobs and apps/worker touch BullMQ and Redis. Enqueue through @revora/jobs."),
    (r"from\s+['\"]pino['\"]", ("apps/api/src/platform/logger", "apps/worker/src/platform/logger"), "Only platform/logger configures logging."),
    (r"from\s+['\"](" + VENDOR_SDKS + r")['\"]", "packages/integrations/", "Vendor SDKs live behind an interface in packages/integrations."),
    (r"^(?!\s*(\*|//)).*\bprocess\.env\b", ENV_READERS, "Read configuration through platform/config."),
    (r"\b(app|fastify|server)\.(get|post|put|patch|delete|route)\(", "apps/api/src/platform/http", "Plain Fastify routes are declared in platform/http only. Everything else is a tRPC procedure."),
    (r"\borgId\s*:\s*(body|query|params|request|input)\b", "platform/", "The workspace comes from the session or the job payload, never from request input."),
]

API_ONLY_RULES = [
    (r"\borgId\s*:\s*z\.", "Do not accept `orgId` in an input schema. It comes from the session."),
]

# Every interface: app, admin, website, design system.
UI_RULES = [
    (r"style=\{\{", "No inline style objects. Use Tailwind classes and design tokens."),
    (r"(#[0-9a-fA-F]{6}\b|\brgb\(|\bhsl\()", "No raw colours. Use the design tokens in packages/ui/src/styles."),
    (r"<select[\s>]|<input[^>]*type=['\"](date|checkbox|radio)['\"]", "No native select, date input, checkbox or radio. Use the control from @revora/ui."),
    (r"\bbg-(gradient|linear|radial|conic)-|\bbg-clip-text\b", "No gradients or gradient text. See docs/07-design-system.md."),
    (r"\bSparkles?\b.*from\s+['\"]lucide-react['\"]", "No sparkles icon for AI. The agent has its own mark."),
    (r"from\s+['\"](axios|moment|lodash|date-fns|dayjs|@mui/[^'\"]+|antd|styled-components|@emotion/[^'\"]+|redux|zustand|jotai|swr)['\"]", "This package is not allowed. See .claude/rules/dependencies.md."),
]

# The product apps and the design system only.
APP_RULES = [
    (r"\buseEffect\([^)]*\bfetch|\buseEffect\(\s*\(\)\s*=>\s*\{\s*(trpc|client)\.", "Never load data in an effect. Use a TanStack Query through the tRPC client."),
]

SVG_IN_COMPONENT = (r"<svg[\s>]", "Do not paste SVG markup into a component. Put the file in packages/ui/src/icons or an illustrations folder.")
SVG_MARKUP_ALLOWED = ("packages/ui/src/brand/",)
FETCH_RULE = (r"\bfetch\(", "Call the API through the tRPC client in src/lib/trpc.ts.")
FETCH_ALLOWED = ("apps/app/src/lib/trpc.ts", "apps/admin/src/lib/trpc.ts")
DASH_RULE = (r"[\u2014\u2013]", "No em or en dashes in interface copy. Use a comma, a colon or a full stop.")
COLOUR_ALLOWED = ("packages/ui/src/styles/",)


def is_test_file(relative: str) -> bool:
    return bool(re.search(r"\.(test|spec)\.[tj]sx?$|/__tests__/|/test/|/evals/|(^|/)e2e/", relative))


def is_comment(line: str) -> bool:
    return line.lstrip().startswith(("//", "*", "/*", "{/*"))


def check_code(relative: str, lines: list) -> list:
    problems = []
    in_ui = relative.startswith(UI_ROOTS)
    in_app = relative.startswith(APP_ROOTS)
    in_api = relative.startswith("apps/api/")
    is_script = relative.startswith("scripts/") or "/scripts/" in relative and "/src/" not in relative
    is_markup = relative.endswith((".tsx", ".jsx", ".mdx"))

    def report(number: int, message: str) -> None:
        problems.append(f"{relative}:{number}: {message}")

    for number, line in enumerate(lines, start=1):
        for pattern, message in CODE_RULES:
            if re.search(pattern, line):
                report(number, message)
        for pattern, allowed, message in BOUNDARY_RULES:
            allowed_in = (allowed,) if isinstance(allowed, str) else allowed
            if "process\\.env" in pattern and is_script:
                continue
            if not any(fragment in relative for fragment in allowed_in) and re.search(pattern, line):
                report(number, message)
        if in_api:
            for pattern, message in API_ONLY_RULES:
                if re.search(pattern, line):
                    report(number, message)
        if in_ui:
            for pattern, message in UI_RULES:
                if "rgb" in pattern and relative.startswith(COLOUR_ALLOWED):
                    continue
                if re.search(pattern, line):
                    report(number, message)
            if is_markup and not relative.startswith(SVG_MARKUP_ALLOWED) and re.search(SVG_IN_COMPONENT[0], line):
                report(number, SVG_IN_COMPONENT[1])
            if not is_comment(line) and re.search(DASH_RULE[0], line):
                report(number, DASH_RULE[1])
        if in_app:
            for pattern, message in APP_RULES:
                if re.search(pattern, line):
                    report(number, message)
            if relative not in FETCH_ALLOWED and not relative.startswith("packages/ui/") and re.search(FETCH_RULE[0], line):
                report(number, FETCH_RULE[1])
    return problems


def check_wording(relative: str, lines: list) -> list:
    problems = []
    for number, line in enumerate(lines, start=1):
        for pattern, label in FORBIDDEN_WORDING:
            if re.search(pattern, line, flags=re.IGNORECASE):
                problems.append(f"{relative}:{number}: Forbidden wording ({label}).")
    return problems


def check_svg(relative: str, text: str) -> list:
    """Icons and illustrations are inlined into the page, so they are checked like code."""
    problems = []
    is_icon = relative.startswith(ICON_ROOTS)
    limit = MAX_ICON_BYTES if is_icon else MAX_ILLUSTRATION_BYTES
    size = len(text.encode("utf-8"))
    if size > limit:
        problems.append(f"{relative}: {size} bytes; the limit is {limit}. Simplify the paths.")
    if re.search(r"<script|\son\w+\s*=|javascript:|<foreignObject|xlink:href\s*=\s*['\"]http|<image\b", text, flags=re.IGNORECASE):
        problems.append(f"{relative}: scripts, event handlers, external references and embedded images are not allowed in SVG files.")
    if re.search(r"<svg[^>]*\s(width|height)=", text):
        problems.append(f"{relative}: remove fixed width and height from <svg>; size it with classes.")
    if "viewBox" not in text:
        problems.append(f"{relative}: <svg> needs a viewBox.")
    if is_icon and "currentColor" not in text:
        problems.append(f"{relative}: icons use currentColor so they take the text colour.")
    if re.search(r"<text\b", text):
        problems.append(f"{relative}: no text inside SVG files; it cannot be translated.")
    return problems


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0

    file_path = (payload.get("tool_input") or {}).get("file_path", "")
    if not file_path or not os.path.isfile(file_path):
        return 0

    project_dir = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
    relative = os.path.relpath(file_path, project_dir).replace(os.sep, "/")
    if "/node_modules/" in relative or "/dist/" in relative or "/.next/" in relative or relative.endswith(".gen.ts"):
        return 0

    is_code = relative.startswith(CODE_ROOTS) and relative.endswith(CODE_EXTENSIONS)
    is_svg = relative.endswith(".svg") and relative.startswith(ICON_ROOTS + ILLUSTRATION_ROOTS)
    if not (is_code or is_svg):
        return 0

    try:
        with open(file_path, encoding="utf-8") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError):
        return 0
    lines = text.splitlines()

    problems = []
    if is_svg:
        problems += check_svg(relative, text)
    elif is_test_file(relative):
        # Tests may name banned things in order to prove they are refused.
        return 0
    else:
        problems += check_wording(relative, lines)
        problems += check_code(relative, lines)

    if not problems:
        return 0

    sys.stderr.write(
        "Project rule check (.claude/hooks/check-edit.py) found issues in the file you just edited:\n"
        + "\n".join(f"  - {problem}" for problem in problems[:MAX_REPORTED])
        + "\nFix these before continuing. See .claude/rules/.\n"
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
