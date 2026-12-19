---
name: dr-codex-database-change
description: "Use to review a schema or data migration for compatibility, lock risk, reconciliation and rollback."
---

# Dr. Codex Database Change

Start in read-only review. Draft files or use disposable local data only if authorized. Do not run live DDL, backfills, schema changes or rollback on any shared or production system.

## Map compatibility before writing SQL

- Identify database engine and version, exact candidate/schema revisions, affected readers/writers, and measured or unknown table size and contention. Report which workload conditions the evidence reflects.
- Identify new and old app behavior through each phase, including re-runs, partial progress and concurrent writers. Evaluate engine-specific lock modes, validation scans, rewrites, and transaction restrictions; do not project one engine's behavior onto another.
- Give each phase a precondition, measurable reconciliation gate, owner and recovery decision. For destructive/irreversible contraction, require explicit owner approval and evidence that legacy behavior is retired; a review cannot grant that authority.
- Keep roll-forward or restore separate from a schema rollback and name potential loss, backup requirements and tested recovery bounds.

## Verify in a tiny fixture

Separate prepared SQL from SQL actually run. If rollback cannot recover writes made after cutover, identify what would need reconciliation and hold for the responsible owner.

Where local testing is approved, use a scratch database with synthetic rows exercising a normal case, a preexisting constraint violation and restart/idempotency. Compare counts plus invariants, verify both compatibility paths when needed, and check recovery from a partial step. A tiny test cannot establish production lock duration or downtime.

Record before/after schema identities and actual fixture results. If no disposable environment is available, leave the execution gate unverified.

Return exact revision/scope, checks actually run, reconciliation thresholds, untested failure modes and recommended hold points. For PostgreSQL, match [ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html) and [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html) to the target engine version before recommending a technique.
