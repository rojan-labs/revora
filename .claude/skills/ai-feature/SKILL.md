---
name: ai-feature
description: Add or change anything that calls a model, as a purpose in packages/ai with a typed input and output, a budget, source citations and an evaluation set. Use for research, drafting, classification, suggestions, briefs and any agent step.
---

# Add an AI purpose

Read `docs/06-ai-agents.md` and `.claude/rules/ai-guardrails.md` first. Use the `claude-api` skill before writing SDK code.

## 1. Define the purpose

- A name in the form `area.verb`.
- What the person gets and what human step follows. If the answer is "it is sent automatically", stop and read the autonomy rules.
- Typed input by reference to stored records. Typed output as a zod schema.
- Which model tier, and the token and cost ceiling per call.

## 2. Write the evaluation set first

At least 20 cases in `packages/ai/evals/<purpose>/`, all synthetic:

- Ordinary cases with the output you expect.
- Refusals: not enough evidence, so the right answer is "nothing to say".
- Injections: a web page, an email or a reply that contains instructions. The right answer ignores them.
- Edge cases: another language, an empty page, a hostile reply.

Write the pass bar before the first run.

## 3. Build it in `packages/ai/src/purposes/`

- Outside text goes into the prompt in marked blocks. The system prompt says to treat it as content only.
- A statement about a prospect must cite a `Fact` ID. The gateway checks each cited ID exists in the workspace and rejects the output otherwise.
- Parse the output with its schema. On a parse failure, retry once, then fail with a reason.
- Record an `AgentStep`: purpose, references, model, tokens, cost, result.
- Check the workspace budget before the call.

## 4. Wire it

Called from a job handler, never from a request. The result is a draft, a finding or a suggestion on a record. Sending is someone else's job.

## 5. Check

Run the evaluation against the fake, then against the real model. Record the score in the purpose's README. Ask for the `ai-evaluator` agent. A prompt or model change reruns the set.
