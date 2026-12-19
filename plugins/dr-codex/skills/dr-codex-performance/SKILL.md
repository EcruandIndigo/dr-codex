---
name: dr-codex-performance
description: Assess a specific performance symptom or compare measurements under equivalent conditions. Excludes live load testing.
---

# Performance assessment

Default to supplied evidence. Never edit, deploy, instrument, install tools
or send live traffic. Run checks only when authorized, on safe disposable
fixtures with existing tools.

1. Identify the operation, workload, metric, correctness criteria and any
   target. Without a threshold, report a baseline or matched relative change.
   Leave absolute acceptability open.
2. Match revision to result. Hold fixture, environment, cache state and
   method constant across builds. Report sample counts, units, values and
   spread. A single run is inconclusive. See [Lighthouse score variability](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring/).
3. Confirm equivalent output before calling a change faster. If outputs
   differ, show the timings, identify the failed check and specify the
   matched rerun needed. Otherwise report direction and size of the change.
4. Separate observation from cause. Choose one discriminating diagnostic.
   Prefer user-action timings for interactions and the [USE method](https://www.brendangregg.com/usemethod.html)
   for suspected resource pressure.

Stop with the supported result or specific gap, evidence location, confidence
limits and smallest useful next check.
