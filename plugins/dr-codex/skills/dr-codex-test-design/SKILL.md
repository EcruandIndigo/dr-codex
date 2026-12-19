---
name: dr-codex-test-design
description: "Choose a focused regression, property, or diagnosis check for a stated behavior question."
---

# Test and Debugging Design

Review only unless local tests or changes are authorized. Do not exercise vulnerabilities, access real accounts or data, install tools, or relax acceptance criteria to pass.

1. Name actual-versus-expected behavior, exact candidate or base, and the lowest safe layer where the discrepancy is visible. Reduce the symptom to synthetic input and environment.
2. Choose a direct regression for a known behavior or a property check when many inputs share an invariant. Define a failing control and why it distinguishes the behavior; avoid tests that assert their own implementation.
3. For an authorized fix, independently confirm the expected failure before the change and narrow after result plus relevant neighboring behavior. An unrelated error is not red. Preserve tests and record seed/minimal counterexample when appropriate.
4. If the environment cannot exercise the behavior, name the gap and stop at a runnable proposed check. Do not invent a pass from unrelated coverage.

Tiny fixture: a model transforms ordered inputs. Reject one wrong-order variant, verify a valid result, then check a boundary. See [Hypothesis property testing](https://hypothesis.readthedocs.io/en/latest/).
