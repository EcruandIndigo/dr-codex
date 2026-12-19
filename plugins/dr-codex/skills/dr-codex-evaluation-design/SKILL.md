---
name: dr-codex-evaluation-design
description: "Design a fair model or system comparison without claiming scores or running unapproved benchmarks."
---

# Reproducible Evaluation Design

A review is read-only. Benchmark runs, model calls, dataset collection, uploads and dependency installation require separate permission. Use synthetic or approved redacted examples.

1. Define task, system boundary, success conditions, unacceptable failures and uncertainty. Choose representative inputs and protected held-out cases; development examples are not a test set.
2. Freeze baseline/candidate, input IDs, model/tool versions, budgets and criteria. Prefer direct measurements when available. Choose the smallest useful control, and keep disagreement or unavailable verdicts visible.
3. If execution is authorized, use the same cases, budgets and conditions. Record case-level outcomes and incomplete samples. Never expose hidden labels, widen access or claim a better score with changed criteria.
4. Tiny planning control: two versions differ on one case. A removed failure or missing sample must appear in the report, not silently shrink the denominator.

Return a reproducible design or actual bounded results with evidence limits. See [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/) for choosing metrics and cases.
