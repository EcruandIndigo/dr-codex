# Dr. Codex

An OpenAI Codex plugin that routes engineering questions to one of 26 specialist methods. Ask the lead to choose a specialist or select one yourself.

| Ask Codex | Specialist | What to look for |
|---|---|---|
| Why did this CI job fail? | [CI triage](plugins/dr-codex/skills/dr-codex-ci-triage/SKILL.md) | The first failing step and a way to reproduce it |
| Where should the cache live? | [Architecture review](plugins/dr-codex/skills/dr-codex-architecture/SKILL.md) | Options, tradeoffs and assumptions |
| Did this patch fix the issue? | [Verification](plugins/dr-codex/skills/dr-codex-verification/SKILL.md) | Checks against the saved changes and remaining gaps |

## Install locally

[Download Dr. Codex v2.1.0](https://github.com/EcruandIndigo/dr-codex/releases/tag/v2.1.0). Extract the ZIP with hidden directories intact. Run these commands from the extracted folder or the root of a local checkout.

```sh
codex plugin marketplace add .
codex plugin add dr-codex@dr-codex-local-v21
```

Start a fresh Codex session. Use `$dr-codex` to choose a specialist for
your question, or select a specialist directly from the skill picker.
Each of the 28 entries includes a short description and an example prompt.

To choose a presentation for one turn, put the role on its own line.

```text
Dr. Codex persona: Architect
$dr-codex Verify the final candidate against the supplied acceptance checks.
```

The [seven roles](plugins/dr-codex/skills/dr-codex-persona/SKILL.md)
change wording only. In this example the task still goes to verification.
The role grants no permissions and never changes the requested scope.

The four optional lifecycle hooks provide bounded local cues. Review their
exact definitions through the native Hooks interface before expecting them to
run. The bundle does not grant hook trust or schedule work. Manual invocation
works without them. See [the hook contract](plugins/dr-codex/hooks/README.md).

## Verify

Run `python3 -B -m unittest discover -s tests` for package structure, routing,
and lifecycle protocol checks. These checks and local installation do not
prove live model behavior or host support for every tool event.

---

**Related tools** · [Gauntlet Loop](https://github.com/EcruandIndigo/gauntlet-loop) · [Banks Optimizer](https://github.com/EcruandIndigo/banks-optimizer) · [All six projects](https://github.com/EcruandIndigo#readme)
