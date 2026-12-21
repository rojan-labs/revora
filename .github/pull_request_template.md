## What and why

<!-- What this changes and the reason. Link the plan area, the product map row or the issue. -->

## Data, access and sending

<!-- Required by docs/08-security-and-compliance.md. Write "None" where it applies. -->

- Data touched (models or fields):
- Classification of new or changed fields:
- Authorisation change (permissions, roles, procedures):
- Anything that sends, or changes a cap, a window or a suppression rule:
- Audit events added or changed:

## How it was checked

<!-- Commands run and what they showed. Say what was not checked. -->

- [ ] `node scripts/check-repo.mjs` and `python3 .claude/hooks/test-hooks.py` pass (and `pnpm check` once code exists)
- [ ] Two-workspace test added for any new procedure, job or model
- [ ] Idempotency test added for any new job handler
- [ ] Interface changes went through the `design-eng` skill, with screenshots at 320, 390, 768 and 1440 in light and dark
- [ ] No real personal data in code, tests, fixtures, screenshots or this description
- [ ] No promise of meetings, replies, revenue or delivery in any text
- [ ] No AI attribution in commits or this description
