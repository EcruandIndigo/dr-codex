---
name: dr-codex-parallel-consult
description: "Plan and reconcile bounded independent evidence lanes when parallel review is authorized."
---

# Independent Consult

One lead owns scope, authority and synthesis. Parallel work is optional. Do not create agents, separate chats, worktrees, or external communication unless allowed and actually supported.

1. List separable questions. Compare latency and evidence quality with a sequential pass; shared writable state, a dependency, or small scope weighs against parallelism.
2. Give each reviewer a neutral packet: exact candidate, question, protected state, read-only artifacts, evidence format and stop condition. Keep unrelated data out. Do not carry the builder's conclusion into a review that requires independence.
3. Admit only useful evidence lanes that fit observed current capacity. Capacity rejection is a timing signal, not a reason to broaden scope. Fall back to a bounded sequential pass when allowed; label unavailable independence if it was required.
4. Reconcile by criterion and candidate. Merge duplicates, retain disagreement, spot-check decisive evidence. Stop when the requested coverage is met or its blocking gap is clear.

Tiny fixture: two reviewers disagree because one examined the base. Reject the stale verdict; recheck current evidence. For optional workspace isolation, see [Git worktrees](https://git-scm.com/docs/git-worktree).
