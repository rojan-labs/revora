#!/usr/bin/env python3
"""Self-test for the hooks. Run after changing one:

    python3 .claude/hooks/test-hooks.py

Each case feeds a sample tool call to a hook and checks the exit code
(2 means blocked or reported). Kept as a file so the samples never appear in a
shell command, where the Bash guard would match them. Samples that look like
secrets are assembled from parts so this file passes the write guard.
"""
import json
import os
import subprocess
import sys
import tempfile
import uuid

HOOKS = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HOOKS))
BLOCK, ALLOW = 2, 0

BASH_CASES = [
    ("pnpm install", ALLOW),
    ("pnpm add zod@4 fastify", ALLOW),
    ("pnpm --filter @revora/app add -D vitest", ALLOW),
    ("pnpm add @tanstack/react-query @trpc/client", ALLOW),
    ("pnpm add zod 2>&1 | tail -3", ALLOW),
    ("pnpm --filter @revora/api add @revora/shared@workspace:*", ALLOW),
    ("pnpm --filter @revora/worker add bullmq ioredis", ALLOW),
    ("pnpm add zod 2>&1 && pnpm add axios 2>&1", BLOCK),
    ("pnpm -w add -D turbo prettier", ALLOW),
    ("pnpm -w add -D left-pad", BLOCK),
    ("echo 'run pnpm dev, then add an illustration'", ALLOW),
    ("pnpm add axios", BLOCK),
    ("pnpm --filter @revora/app add -D vitest moment", BLOCK),
    ("npm i lodash", BLOCK),
    ("pnpm exec prisma db push", ALLOW),
    ("prisma db push --accept-data-loss", BLOCK),
    ("prisma migrate dev", BLOCK),
    ("docker compose up -d mongo redis", ALLOW),
    ("docker compose down -v", BLOCK),
    ("redis-cli -h localhost FLUSHALL", BLOCK),
    ("redis-cli ping", ALLOW),
    ("git push --force origin feature", BLOCK),
    ("git push origin main", BLOCK),
    ("git push -u origin feature/inbox", ALLOW),
    ("cat apps/api/.env", BLOCK),
    ("cat .env.example", ALLOW),
    ("pnpm turbo run build", ALLOW),
    ("ls -la", ALLOW),
]

URL_WITH_PASSWORD = "mongodb://" + "admin" + ":" + "sample-password" + "@db:27017/x"
URL_WITHOUT_PASSWORD = "mongodb://localhost:27017/x"
REDIS_WITH_PASSWORD = "redis://" + "default" + ":" + "sample-password" + "@cache:6379"
GOOGLE_SECRET = "GOC" + "SPX-" + "a1B2c3D4e5F6g7H8i9J0kLmN"
SLACK_TOKEN = "xo" + "xb-" + "123456789012-abcdefghijkl"

WRITE_CASES = [
    ({"file_path": f"{PROJECT}/apps/api/.env", "content": "X=1"}, BLOCK),
    ({"file_path": f"{PROJECT}/.env.example", "content": "DATABASE_URL="}, ALLOW),
    ({"file_path": f"{PROJECT}/a.ts", "content": f"const u = '{URL_WITH_PASSWORD}'"}, BLOCK),
    ({"file_path": f"{PROJECT}/a.ts", "content": f"const u = '{URL_WITHOUT_PASSWORD}'"}, ALLOW),
    ({"file_path": f"{PROJECT}/a.ts", "content": f"const u = '{REDIS_WITH_PASSWORD}'"}, BLOCK),
    ({"file_path": f"{PROJECT}/a.ts", "content": "const u = 'redis://localhost:6379'"}, ALLOW),
    ({"file_path": f"{PROJECT}/a.ts", "new_string": f"secret: '{GOOGLE_SECRET}'"}, BLOCK),
    ({"file_path": f"{PROJECT}/a.ts", "edits": [{"new_string": f"token: '{SLACK_TOKEN}'"}]}, BLOCK),
    ({"file_path": f"{PROJECT}/apps/api/test/fixtures/leads.csv", "content": "name,email"}, BLOCK),
    ({"file_path": f"{PROJECT}/apps/api/test/fixtures/synthetic/leads.csv", "content": "name,email"}, ALLOW),
    ({"file_path": f"{PROJECT}/docs/notes.md", "content": "plain text"}, ALLOW),
]


def run(hook: str, tool_input: dict, session_id: str = "") -> int:
    payload = {"tool_input": tool_input}
    if session_id:
        payload["session_id"] = session_id
    result = subprocess.run(
        [sys.executable, os.path.join(HOOKS, hook)],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env={**os.environ, "CLAUDE_PROJECT_DIR": PROJECT},
        check=False,
    )
    return result.returncode


CLEAN = 0
REPORTED = 2
SMALL_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M4 12h16"/></svg>'
EM_DASH = chr(0x2014)

# (path inside a throwaway project, file content, expected exit code of check-edit.py)
EDIT_CASES = [
    ("apps/api/src/modules/leads/leads.service.ts", "export const pageSize = 25;\n", CLEAN),
    ("apps/api/src/modules/leads/leads.service.ts", "import { PrismaClient } from '@prisma/client';\n", REPORTED),
    ("packages/db/src/client.ts", "import { PrismaClient } from '@prisma/client';\nexport const prisma = new PrismaClient();\n", CLEAN),
    ("packages/db/src/tenant.ts", "const db = new PrismaClient();\n", REPORTED),
    ("apps/api/src/modules/leads/leads.service.ts", "const rows = await db.lead.findRaw({});\n", REPORTED),
    ("apps/api/src/modules/ai/draft.ts", "import Anthropic from '@anthropic-ai/sdk';\n", REPORTED),
    ("packages/ai/src/gateway.ts", "import Anthropic from '@anthropic-ai/sdk';\n", CLEAN),
    ("apps/api/src/modules/sequences/sequences.service.ts", "import { Queue } from 'bullmq';\n", REPORTED),
    ("packages/jobs/src/queues.ts", "import { Queue } from 'bullmq';\n", CLEAN),
    ("apps/worker/src/workers/send.ts", "import { Worker } from 'bullmq';\nimport Redis from 'ioredis';\n", CLEAN),
    ("apps/api/src/modules/mailboxes/mailboxes.service.ts", "import { google } from 'googleapis';\n", REPORTED),
    ("packages/integrations/src/mailbox/google.ts", "import { google } from 'googleapis';\n", CLEAN),
    ("apps/api/src/modules/leads/leads.router.ts", "app.get('/leads', handler);\n", REPORTED),
    ("apps/api/src/platform/http/webhooks.ts", "app.post('/webhooks/mail', handler);\n", CLEAN),
    ("apps/api/src/modules/leads/leads.router.ts", "const where = { orgId: input.orgId };\n", REPORTED),
    ("apps/api/src/modules/leads/leads.router.ts", "const Input = z.strictObject({ orgId: z.string() });\n", REPORTED),
    ("apps/api/src/modules/leads/leads.service.ts", "const port = process.env.PORT;\n", REPORTED),
    ("apps/api/src/platform/config/env.ts", "export const env = schema.parse(process.env);\n", CLEAN),
    ("apps/worker/src/platform/config/env.ts", "export const env = schema.parse(process.env);\n", CLEAN),
    ("apps/api/scripts/seed-dev.ts", "const env = loadEnv(process.env);\n", CLEAN),
    ("apps/api/src/scripts/helper.ts", "const port = process.env.PORT;\n", REPORTED),
    ("apps/website/src/config/env.ts", "const parsed = envSchema.parse(process.env);\n", CLEAN),
    ("apps/website/src/app/page.tsx", "const url = process.env.SITE_URL;\n", REPORTED),
    ("apps/api/src/modules/leads/leads.service.ts", "const value: any = input;\n", REPORTED),
    ("apps/api/src/modules/leads/leads.service.ts", "logger.info('done');\n", CLEAN),
    ("apps/worker/src/workers/send.ts", "console.log('sent');\n", REPORTED),
    ("apps/website/src/app/page.tsx", "export const title = 'Meetings ' + 'guaranteed';\n", REPORTED),
    ("apps/website/src/app/page.tsx", "export const title = '100% deliverability';\n", REPORTED),
    ("apps/api/src/modules/leads/leads.service.test.ts", "it.only('refuses', () => {});\n", CLEAN),
    ("apps/app/src/routes/leads.tsx", "const response = await fetch('/api/leads');\n", REPORTED),
    ("apps/app/src/lib/trpc.ts", "const response = await fetch(url, init);\n", CLEAN),
    ("apps/app/src/routes/leads.tsx", "import axios from 'axios';\n", REPORTED),
    ("apps/app/src/routes/leads.tsx", "localStorage.setItem('token', token);\n", REPORTED),
    ("packages/ui/src/preferences/store.ts", "window.localStorage.setItem(KEY, value);\n", CLEAN),
    ("apps/website/src/lib/theme.ts", "window.localStorage.setItem(THEME_STORAGE_KEY, theme);\n", CLEAN),
    ("apps/app/src/components/badge.tsx", "const tone = '#ff0000';\n", REPORTED),
    ("apps/app/src/components/badge.tsx", "export const tone = 'text-text-2';\n", CLEAN),
    ("apps/app/src/components/row.tsx", "return <div style={{ gap: 4 }} />;\n", REPORTED),
    ("apps/app/src/components/row.tsx", "return <svg viewBox='0 0 24 24' />;\n", REPORTED),
    ("packages/ui/src/brand/logo.tsx", "return <svg viewBox='0 0 24 24' />;\n", CLEAN),
    ("apps/app/src/components/filter.tsx", "return <select name='stage' />;\n", REPORTED),
    ("apps/app/src/components/filter.tsx", "return <input type=\"checkbox\" />;\n", REPORTED),
    ("apps/website/src/app/page.tsx", "const cls = 'bg-gradient-to-r from-a to-b';\n", REPORTED),
    ("apps/website/src/app/page.tsx", "const cls = 'bg-clip-text';\n", REPORTED),
    ("apps/app/src/components/agent.tsx", "import { Sparkles } from 'lucide-react';\n", REPORTED),
    ("apps/app/src/components/agent.tsx", "import { ChevronDown } from 'lucide-react';\n", CLEAN),
    ("apps/app/src/routes/inbox.tsx", f"const label = 'Replies {EM_DASH} today';\n", REPORTED),
    ("apps/app/src/routes/inbox.tsx", f"// replies {EM_DASH} newest first\nexport const order = 'desc';\n", CLEAN),
    ("apps/api/src/modules/inbox/inbox.service.ts", f"const note = 'a {EM_DASH} b';\n", CLEAN),
    ("apps/app/src/routes/inbox.tsx", "useEffect(() => { trpc.inbox.list.query(); }, []);\n", REPORTED),
    ("packages/ui/src/icons/signal.svg", SMALL_ICON, CLEAN),
    ("packages/ui/src/icons/signal.svg", SMALL_ICON.replace("currentColor", "black"), REPORTED),
    ("packages/ui/src/icons/signal.svg", SMALL_ICON.replace("<path", "<script/><path"), REPORTED),
    ("packages/ui/src/icons/signal.svg", SMALL_ICON.replace("</svg>", "<path d='" + "M1 1" * 300 + "'/></svg>"), REPORTED),
    ("packages/ui/src/illustrations/empty.svg", SMALL_ICON.replace("<svg ", '<svg width="24" '), REPORTED),
    ("apps/website/src/illustrations/hero.svg", SMALL_ICON.replace("</svg>", "<path d='" + "M1 1" * 300 + "'/></svg>"), CLEAN),
    ("docs/notes.md", "Never write 'guaranteed meetings'.\n", CLEAN),
]


def run_edit_check(relative: str, content: str) -> int:
    with tempfile.TemporaryDirectory() as project:
        file_path = os.path.join(project, relative)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as handle:
            handle.write(content)
        result = subprocess.run(
            [sys.executable, os.path.join(HOOKS, "check-edit.py")],
            input=json.dumps({"tool_input": {"file_path": file_path}}),
            capture_output=True,
            text=True,
            env={**os.environ, "CLAUDE_PROJECT_DIR": project},
            check=False,
        )
    return result.returncode


def reminder_cases() -> list:
    """(description, expected, actual) for design-reminder.py. Uses a throwaway session id."""
    session = "selftest-" + uuid.uuid4().hex
    marker = os.path.join(tempfile.gettempdir(), f"revora-design-eng-{session}")
    ui_file = {"file_path": f"{PROJECT}/apps/app/src/routes/inbox.tsx"}
    try:
        results = [
            ("non-UI file passes", ALLOW, run("design-reminder.py", {"file_path": f"{PROJECT}/apps/api/src/server.ts"}, session)),
            ("docs pass", ALLOW, run("design-reminder.py", {"file_path": f"{PROJECT}/docs/07-design-system.md"}, session)),
            ("UI file without a session id passes", ALLOW, run("design-reminder.py", ui_file)),
            ("first UI edit blocks", BLOCK, run("design-reminder.py", ui_file, session)),
            ("retry passes", ALLOW, run("design-reminder.py", ui_file, session)),
            ("another UI file in the same session passes", ALLOW, run("design-reminder.py", {"file_path": f"{PROJECT}/packages/ui/src/icons/signal.svg"}, session)),
            ("a new session blocks again", BLOCK, run("design-reminder.py", {"file_path": f"{PROJECT}/apps/website/src/app/page.tsx"}, session + "-b")),
        ]
    finally:
        for path in (marker, marker + "-b"):
            if os.path.exists(path):
                os.remove(path)
    return results


def main() -> int:
    failures = 0
    for relative, content, expected in EDIT_CASES:
        actual = run_edit_check(relative, content)
        if actual != expected:
            failures += 1
            print(f"FAIL check-edit: expected {expected}, got {actual}: {relative}: {content.strip()[:70]}")
    for command, expected in BASH_CASES:
        actual = run("guard-bash.py", {"command": command})
        if actual != expected:
            failures += 1
            print(f"FAIL guard-bash: expected {expected}, got {actual}: {command}")
    for tool_input, expected in WRITE_CASES:
        actual = run("guard-write.py", tool_input)
        if actual != expected:
            failures += 1
            print(f"FAIL guard-write: expected {expected}, got {actual}: {tool_input['file_path']}")
    reminders = reminder_cases()
    for description, expected, actual in reminders:
        if actual != expected:
            failures += 1
            print(f"FAIL design-reminder: expected {expected}, got {actual}: {description}")
    total = len(BASH_CASES) + len(WRITE_CASES) + len(EDIT_CASES) + len(reminders)
    print(f"{total - failures}/{total} hook cases passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
