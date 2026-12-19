# Dr. Codex 2.1

A standalone Codex tool for scoped engineering consults. The bundle has
28 entries: one lead, 26 specialist methods, and one optional text persona.
Each skill links public references. No connectors or remote marketplace are
required for local installation.

## Install and use

From a local checkout, run:

```sh
codex plugin marketplace add .
codex plugin add dr-codex@dr-codex-local-v21
```

Start a fresh Codex session and invoke `$dr-codex`. For a text persona, use
`Dr. Codex persona: Architect` on its own line before the task. A persona
never confers permission, adds work, or blocks the requested result.

The four optional lifecycle hooks provide bounded local cues. Review their
exact definitions through the native Hooks interface before expecting them to
run. The bundle does not grant hook trust or schedule work. Manual invocation
works without them. See [the hook contract](plugins/dr-codex/hooks/README.md).

## Verify

Run `python3 -B -m unittest discover -s tests` for package structure, routing,
and lifecycle protocol checks. These checks and local installation do not
prove live model behavior or host support for every tool event.
