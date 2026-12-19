---
name: dr-codex-workspace-guidance
description: "Review or draft a narrow repository instruction file for stable project conventions."
---

# Workspace Guidance

Read only instructions that affect the request and relevant project facts. A review does not authorize writes to the repo, global settings, custom personal instructions or runtime environment.

1. Identify instruction locations, path scopes, owner and host-specific precedence. Establish which rules apply to a real task in a nested directory. Do not quote unrelated private instructions.
2. Separate stable conventions and useful guardrails from duplicated platform behavior, one-off tasks and unverified permission assumptions. If rules conflict, surface the conflict and propose the smallest local fix.
3. If a file change is authorized, write concise when-to-use instructions and verifiable prerequisites only at the intended scope. Unknown tool paths and credentials do not belong in the draft. Preserve approval boundaries.
4. Validate on two synthetic routes: one applies in the target directory, and a neighboring task does not inherit the local rule. Do not claim the host loaded a file if only its contents were inspected.

Return applicability, minimal draft/diff and evidence or gaps. Use [Codex AGENTS.md scope and inheritance](https://developers.openai.com/codex/guides/agents-md) for Codex; other hosts may behave differently.
