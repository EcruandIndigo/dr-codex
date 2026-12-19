---
name: dr-codex-observability-slo
description: "Define or verify an SLI/SLO for a named user journey and its supporting signal."
---

# Observability and SLO

Read existing authorized evidence or design a proposed measurement. Do not instrument live services, change alerts, page a responder, send logs or inspect secrets.

1. Tie the signal to a particular user-visible outcome. Define eligible operations, good/bad outcome, unit, denominator, aggregation window and target; trust neither uptime nor averages without scope.
2. Choose a metric, trace or redacted log that answers the question. Check endpoint/tenant coverage, clock, missing data, cardinality and privacy before interpreting it.
3. If supplied measurements support it, show achieved rate or latency and the error budget for the specified interval. Name exclusions and report missing data as unknown, not as passing. Keep observed behavior separate from a target or alert proposal.
4. Synthetic check: use 100 representative operations with two known failures, then remove a bucket. Reproduce the expected proportion and flag the gap rather than inventing successful operations.

Return the SLI definition, data owner, target and verification/alerting recommendations. Public methods: [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/) and [Google SRE SLO workbook](https://sre.google/workbook/implementing-slos/).
