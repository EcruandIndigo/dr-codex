---
name: dr-codex-final-review
description: Review an exact proposed release or final artifact independently when the user requests a separate sign-off.
---

# Independent final review

Default read-only. Freeze the exact candidate, base, protected requirements, permitted checks, and deliverable before seeking a verdict. For dirty trees, use a narrow manifest of changed and untracked files and their hashes; a commit alone omits unpublished changes. Read the diff and scope first.

## Independent review

If an independent verdict is required, use an authorized reviewer context with no inherited implementation history. Provide a neutral packet: candidate/base, frozen acceptance criteria, applicable project rules, permissions, known limitations, and raw evidence or reproducible checks. Exclude the builder's conclusions and desired verdict. Record the actual review identity and how it was started. Do not treat same-thread review or a narrator change as independence.

## Decision

Return PASS only after current candidate-bound checks and direct final readback meet the agreed gate. Return FAIL for a verified unmet requirement, INCONCLUSIVE for genuinely conflicting evidence, or BLOCKED when required independence, permission or evidence is unavailable. Reviewers do not fix, merge, deploy, or enlarge the scope. An artifact change invalidates its prior overall verdict; re-run affected checks and final integration on the updated candidate. Stop once the requested review decision is independently supported.

[Git status reference](https://git-scm.com/docs/git-status) · [Git revisions reference](https://git-scm.com/docs/gitrevisions)

