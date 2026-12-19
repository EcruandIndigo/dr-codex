---
name: dr-codex-performance
description: Assess a named performance symptom with comparable measurements and a bounded local check. Not general tuning or live load testing.
---

# Performance assessment

Read-only by default. Do not edit, deploy, add instrumentation, or generate live
traffic. Use provided measurements or existing benign local verification on
disposable fixtures; do not install profiling tools.

1. State the user journey or operation, observable metric, workload, target and
   correctness constraints. If no target is known, report a baseline only.
2. Pin revision, fixture, device or environment, cache state, sample size, and
   measurement method. Compare like with like. Record the raw metric and
   spread; do not treat a single score as a result. For browser work, see
   [Lighthouse score variability](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring/).
3. Choose one diagnostic that could distinguish the leading explanations.
   For resource pressure, prioritize the likely limiting resource using the
   [USE method](https://www.brendangregg.com/usemethod.html). For a user action,
   prefer a timing tied to that action over system-wide averages.
4. If supplied candidate and baseline artifacts are both safe to measure,
   run the same check on each and confirm the expected output has not changed.
   Report slower, neutral, or inconclusive results rather than a false win.

Stop at a reproducible observation, a bounded recommendation, or a named missing
input. Return metric, conditions, evidence location, confidence limits, and the
smallest next step. Distinguish a proposed explanation from a measured cause.
