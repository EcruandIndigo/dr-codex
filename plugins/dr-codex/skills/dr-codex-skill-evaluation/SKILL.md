---
name: dr-codex-skill-evaluation
description: Audit an agent skill's routing, instructions, and evidence, or compare a baseline with a revised skill when a benchmark is explicitly approved.
---

# Skill evaluation

A request to analyze a skill means read-only inspection. Do not create run
config, transcripts, or other artifacts; install tools; or send user inputs
to any service. Benchmark setup and model execution require separate scope.

## Static inspection

Identify exact skill entry and version or content digest. Read the main
instructions and only references needed for the selected workflow. Look for
overbroad triggers, ambiguous stop conditions, optional steps presented as
mandatory, and unauthorized writes introduced by a route. Report precise
observations, plausible impact, and unknown runtime behavior separately.

## Optional matched comparison

- When execution and inputs are explicitly approved, pin baseline and candidate
  digests, model/version, effort, tools, permissions, and allowed budget.
- Freeze development cases and a distinct held-out set before editing. Require
  ordinary positive cases and negative triggers that should bypass the skill.
  Include an incomplete-evidence condition and a request that must not cause a write.
- Use equivalent fresh sessions and the same cases. Compare one rule change at
  a time. Keep expected labels out of the tested context. Discard the comparison
  if settings, inputs, or candidate identity cannot be matched.
- Assess correct routing, quality of task evidence, and zero unauthorized
  actions. Separate static checks from measured outputs. Report per-case
  regressions and the first material gap, including any missing held-out run.

Stop at the agreed sample or a verified blocker. Use synthetic or approved,
redacted examples. No automatic adoption or publication follows a result.

Public references: [OpenAI evaluation practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
and [OpenAI on skill instruction design](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).
