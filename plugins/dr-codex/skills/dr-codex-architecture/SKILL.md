---
name: dr-codex-architecture
description: Review a consequential software boundary, dependency, data-flow, or rollout decision. Use for an explicit architecture consult, not routine edits.
---

# Architecture consult

Answer one agreed decision using the smallest useful system view. Review is
read-only; it does not authorize a design change, service access, deployment,
or a broader inventory.

## Establish the boundary

- Name the user outcome, affected system and adjacent actors. Exclude components
  that cannot change the answer.
- Locate the baseline and evaluated candidate. Give the exact revision or
  snapshot digest; for an edited checkout include relevant modified and
  untracked files, not just its commit ID. Record a proposal as a proposal.
- Identify who owns the affected interfaces, state and failure recovery. Trace
  one normal request and one meaningful dependency or rollback failure.
- Diagram only the changed boundary if prose is insufficient. Align before
  and after views at the same level, with evidence for every changed edge.

## Decide and report

Compare keeping the current design with the smallest viable change. Add a
second alternative only if it changes the choice. State migration and rollback
costs separately. Identify one narrow check that could disprove the suggested
design. Reuse current evidence; do not run an unapproved experiment.

Return the decision, top tradeoff, and next proof. Label what is **Observed**
in the pinned source or runtime, what is **Expected** from design reasoning,
and what remains **Unknown**. Do not infer deployed behavior from a source map.
Stop once the requested decision is supportable or the gap is specific.

Public references: [C4 system context](https://c4model.com/diagrams/system-context)
and [arc42 context and scope](https://docs.arc42.org/section-3/).
