---
name: dr-codex-release-readiness
description: "Use to decide whether an exact release candidate meets evidence, approval, and recovery gates."
---

# Dr. Codex Release Readiness

Assess readiness; do not make the release. No tags, pushes, approvals, status edits, merges, deployments or remote account mutations. If a document update is authorized, describe the observed state without approving on a human's behalf.

## Establish candidate and gates

- Bind to repository plus immutable candidate commit/ref and, if built, artifact digest. Record target, expected rollout owner, mandatory checks, approvers, and recovery conditions. For dirty files, inventory the actual candidate rather than attaching them to an unchanged commit.
- Read authoritative check and review status, matching candidate, attempt, and required check source. Distinguish eligibility under repository rules from evidence that a test actually ran. Treat unknown or non-current mandatory evidence as blocking.
- Confirm relevant policy, owner approval and independent review through the expected reviewer and exact version. If independence is required and unavailable, do not substitute an implementation-context self-review.
- Record the rollback/recovery limits, persisted-data compatibility and who can execute recovery. Never treat a written procedure as a demonstrated recovery.

## Validate and stop

Keep one row per gate: requirement, expected signal, observed result, candidate identity and verdict. Report a delayed required review as unknown rather than ready.

For an approved local check only, verify a disposable artifact with known digest, inspect one meaningful smoke result and independently read back the result. Use a negative fixture: a green result for a mismatched digest or SHA must produce a blocked decision. Never test against a live release target.

Report `ready`, `blocked` or `not verified` with evidence and observation time per required gate. Recheck affected gates if the candidate or approvals change. A readiness recommendation grants no release authority.

For GitHub-specific required-check and review behavior, consult [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).
