---
name: dr-codex-observability-slo
description: Define or verify an SLI/SLO for a user journey from its supporting signal.
---

# Observability and SLO

Use authorized evidence or propose a measurement. Never instrument live
services, change alerts, page anyone, send logs or inspect secrets.

1. Identify owner, user outcome, eligible unit, exclusions, good event,
   denominator, window and target. Count retries according to that unit.
2. Choose a metric, trace or redacted log. Check scope, clock, gaps,
   cardinality and privacy before interpreting it.
3. Report the observed rate or latency and error budget when supported.
   For a known positive event count, bound the success rate by counting
   unknown outcomes first as failures and then as successes. Show both
   budget extremes. Decide only if both imply the same verdict. Keep
   missing outcomes unknown and name the evidence that could resolve them.
4. Check a missing bucket. If even the denominator is unknown, avoid
   claiming a complete rate. Separate proposed alerts from actual results.

[OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/) · [Google SRE SLO workbook](https://sre.google/workbook/implementing-slos/)
