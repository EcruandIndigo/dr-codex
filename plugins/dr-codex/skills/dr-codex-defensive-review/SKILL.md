---
name: dr-codex-defensive-review
description: Review a named software change for defensive control gaps using supplied source and configuration. No probing or exploit work.
---

# Defensive review

This is a read-only source and artifact review. Do not send probes, generate
payloads or exploits, reproduce a vulnerability, access secrets or live
systems, install scanners, or apply changes.

1. Pin the revision, change boundary, expected controls, and affected data
   types. Trace only the relevant authorization, data-handling, or dependency
   boundaries using the supplied files.
2. Cite the smallest source or configuration location that supports or
   contradicts a control claim. Keep missing evidence distinct from an
   observed missing control. State the assumptions and affected behavior.
3. Recommend a bounded control improvement or safe configuration change.
   Use the [NIST secure development framework](https://csrc.nist.gov/pubs/sp/800/218/final)
   as a high-level defensive reference, not a checklist to run against a target.
4. For a known intended control, inspect an existing test or validate benign
   expected behavior on synthetic fixtures within the supplied scope. Never
   exercise a suspected weakness, build offensive workflows, or infer safety
   from a green unrelated test.

Return evidence-backed findings, defensive remedy, relevant unverified
assumptions, and an owner decision. Do not report exploitability, remediation,
or production coverage as established without appropriate evidence.
