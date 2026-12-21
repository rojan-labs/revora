# Glossary

| Term | Meaning |
|---|---|
| Workspace | One customer's account. `Org` in code, `orgId` on every tenant row |
| ICP | Ideal customer profile. Who a workspace wants to sell to |
| Playbook | A workspace's voice, proof points and rules for the agent |
| Signal | Something that happened which suggests a company may buy now: a hiring post, a funding round, a job change |
| Signal source | A configured feed of signals |
| Lead | A person at a company that matches an ICP, with a score and the signals behind it |
| Fact | A sourced, dated statement about a company or person. The only thing a draft may cite |
| Enrichment | Finding a verified email and company details from providers |
| Waterfall | Trying providers in order and stopping at the first verified answer |
| Sequence | A plan of touches over time: emails, waits, manual tasks |
| Enrollment | One lead going through one sequence |
| Draft | A message written by the agent, waiting for a person |
| Approval | A person's decision on a draft: approve, edit, reject |
| Autonomy level | How much the agent may do without a person, from 0 to 3 |
| Mailbox | A customer's connected Google or Microsoft email account |
| Warm-up | Raising a new mailbox's sending volume slowly so providers trust it |
| Suppression | An address or domain that must never be contacted. Permanent |
| Thread | A conversation with a prospect |
| Classification | The kind of reply: interested, not now, wrong person, objection, out of office, unsubscribe |
| Brief | A one-page summary before a meeting |
| Deal | An opportunity being tracked to won or lost |
| Agent run | One piece of work the agent did, with its steps, evidence and cost |
| Purpose | One typed thing we ask a model to do, in `packages/ai` |
| Outbox | Rows written with a change that tell the worker what to do next |
| The run | Signal to lead to research to draft to approval to send to reply to meeting to deal |
