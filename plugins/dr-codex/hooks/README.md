# Optional Codex lifecycle cues

The [official Codex Hooks contract](https://learn.chatgpt.com/docs/hooks)
defines discovery of `hooks/hooks.json`, `PLUGIN_ROOT`, `PLUGIN_DATA`, and
the four event payloads. Review and trust the exact bundled hooks through
Codex's Hooks interface before expecting them to run. Installation alone does
not grant trust. The scripts never change the hook settings.

| Event | What the hook does |
| --- | --- |
| SessionStart | Startup is silent. Resume offers a conditional checkpoint cue without inspecting project files or the transcript. |
| UserPromptSubmit | Honors a selected role or suggests one from a clear task cue. Tracks verification separately from role selection. |
| PostToolUse | After a patch in a requested verification turn, suggests an actual candidate readback. Also suggests a focused diagnosis after three distinct Bash events with structured nonzero exit codes. At most one post-tool cue per matching turn. |
| Stop | Removes matching turn state and returns empty JSON. Never blocks or continues a turn. |

The selector reads the first 240 characters. It recognizes the lead,
persona and verification mentions in short form (`$dr-codex`) or qualified
form (`$dr-codex:dr-codex`) when supplied literally. A persona directive
may precede the task. A direct request like “Verify the final candidate”
can therefore trigger a readback reminder after a patch even with a role
selected. Quoted examples and copyediting requests can stay neutral.
These cues are heuristics. The user's actual request controls the work.

Input and output follow the host JSON contract. No workspace or transcript
files are opened, no output replaces a tool result, and no reason or path from
a prompt or tool response is echoed. Shell output text is **not** parsed for
exit status. A host that does not expose a structured exit code will not emit
the repeated-failure cue. No source or deployed candidate identity is claimed
by a hook. Use the normal verification workflow to establish it.

The command hooks use Python 3.9+ and standard-library modules. On POSIX hosts
with host-provided writable plugin data, a private subdirectory contains one
bounded file with at most 32 recent opaque session/work-directory/turn records,
removed on matching Stop and discarded after six hours on a later eligible
state update. No raw paths, prompts, tool inputs, tool results, or secrets
are stored. The hook rejects symlinks at the data directory itself, its
managed subdirectory and its state file. It relies on the host for the
parent path. Unavailable, untrusted or locked state disables stored cues.

There is no background cleanup, networking, automatic schedule, idle
detection or project inventory. The host controls installation and trust.
Manual role requests work without hooks.
