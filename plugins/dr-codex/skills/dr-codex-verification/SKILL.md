---
name: dr-codex-verification
description: Verify an exact software or document candidate against an agreed acceptance check. Use for explicit proof of completion, not automatic release or remediation.
---

# Candidate verification

Scope the check to the requested claim. Review is read-only by default:
do not run anything with unapproved side effects, write a report to a
repository, change checks, or release the candidate.

1. Define the result to observe and the smallest check that could disprove it.
   Keep the user's criteria fixed. List any separate human approval requirement.
2. Identify candidate, base, environment, and scope. Use a verified commit for
   a clean relevant tree. For relevant dirty or untracked content, record a
   digest of the affected artifact or a manifest of exact paths and digests.
   Never substitute a matching name for candidate identity.
3. Read current evidence for that candidate. If the user authorized checks,
   run the narrowest safe check through the actual interface; examine concrete
   output and the result status. For persisted state, reload or read back from
   the authoritative source. Success of the action call is not the readback.
4. Include a negative or regression check when it can detect a false pass.
   After changes, verify the affected checks on the new candidate; do not carry
   a previous pass forward. A required independent review needs an authorized,
   fresh context. A same-context pass cannot replace it.
5. Report each blocking criterion as observed pass, observed fail, or unknown,
   linking the exact evidence and specifying what it proves. An untested
   expectation, absent approval, or stale result is not a pass. Stop when
   covered or specifically blocked; report partial evidence as partial.

Public references: [Git revision verification](https://git-scm.com/docs/git-rev-parse)
and [Git working-tree status](https://git-scm.com/docs/git-status).
