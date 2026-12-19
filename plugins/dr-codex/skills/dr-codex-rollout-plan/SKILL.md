---
name: dr-codex-rollout-plan
description: "Design a gated promotion, validation, and recovery plan without executing a deployment."
---

# Rollout Planning

Default to read-only design. Do not start or cancel runs, change infrastructure, approve gates, merge, deploy, or roll back. A local artifact, if authorized, is not a rollout.

1. Separate staging, preproduction and production target identities. Specify candidate digest/revision, owner, required reviewer, promotion conditions and stop condition for each important phase.
2. Pick a release strategy based on user impact, coexistence, data constraints and recovery ability. Define measurable thresholds, time windows and missing-signal behavior. Failure or absent evidence stops promotion.
3. Choose rollback or forward recovery per failure. Document old-client/data compatibility, irreversible steps and who can execute recovery. A written procedure is not demonstrated recovery.
4. Walk a synthetic sequence with a healthy target, stale artifact, and missing health readback. Only the first may advance in the model. If an approved team later runs it, require exact-target revision and actual health evidence before claiming success.

Return proposed stages and verification; never label it deployed. For Kubernetes, check [Deployment rollout mechanics](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) at the target version.
