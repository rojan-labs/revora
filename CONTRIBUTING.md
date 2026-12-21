# Contributing

Thank you for looking. Revora is at the planning stage: the docs, release plans and agent setup exist and the application code does not yet. Small fixes to the docs and research are welcome. Before you start anything larger, open an issue so we can check it against the scope.

## Ground rules

- **No real personal data, anywhere.** Not in code, tests, fixtures, issues, screenshots or commit messages. Use invented names and addresses on `synthetic.invalid`.
- **Never build what is on the never-build list** in `docs/02-product-map.md`. That includes sending without the safety checks, automating someone's LinkedIn account, and inventing facts about a prospect.
- **No fact without a source.** Market and legal facts carry a source and a confidence tag. See `docs/research/market.md`.
- **No new dependency without approval.** Every package must be on `.claude/allowed-deps.json`. See `.claude/rules/dependencies.md`.
- **No promises in any text.** See `.claude/rules/claims-and-wording.md`.

## Working here

Node 24. Until the foundation plan lands the first code, the checks are:

```sh
node scripts/check-repo.mjs
python3 .claude/hooks/test-hooks.py
```

Both must pass before you open a pull request. After the foundation, `pnpm check` joins them.

## Pull requests

- Branch from `main`. One change per pull request.
- Fill in the template, including what data the change touches.
- `main` is protected: changes land by merge commit after the checks pass and every review thread is resolved. The rules are in `.github/rulesets/` and are applied with `scripts/apply-rulesets.sh`.

## Licence

The code is under the Functional Source License 1.1 with an Apache 2.0 future licence (`LICENSE.md`). By contributing you agree your contribution is released under the same terms.

## Conduct

Follow `CODE_OF_CONDUCT.md`. Report security problems privately, as described in `SECURITY.md`.
