# Dr. Codex 2.1

A standalone Codex tool for scoped engineering consults. It includes
one lead, 26 specialist methods and one optional persona selector.
Each skill links public references. No connectors or remote marketplace are
required for local installation.

## Install and use

Run these commands from a local checkout.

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
