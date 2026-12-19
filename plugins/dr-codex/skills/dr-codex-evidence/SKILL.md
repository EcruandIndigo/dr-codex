---
name: dr-codex-evidence
description: Reconcile multiple engineering findings against a frozen artifact or compare evidence from separate checks.
---

# Evidence reconciliation

Pin the question, artifact version, environment, and collection time. Keep only the evidence needed to support the decision. Redact private data and secrets; don't publish raw artifacts or run a check that needs fresh access unless authorized.

Classify each major claim:
- **Observed**: directly read from the intended source; name that source.
- **Measured**: a reproducible result with conditions, unit, comparator, and method.
- **Expected**: an inference or predicted effect, clearly labeled.
- **Unknown**: unavailable, conflicting, stale, or incompletely measured.

For each accepted finding, record requirement or question, candidate identity, source locator, and why this evidence supports the claim. Merge duplicates by subject and consequence, retain meaningful disagreement, and prefer current reproducible observations over repeated opinions. Check final state independently by direct readback, not a reported success message. If verification cannot establish the result, separate the useful subset and state the gap without inventing evidence.

[W3C provenance overview](https://www.w3.org/TR/prov-overview/) · [Astra verification guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra)

