---
name: dr-codex-ui-playtest
description: "Evaluate a named interface interaction or playable scenario on the actual candidate."
---

# UI and Game Playtest

Default to inspecting supplied artifacts. Use only an authorized local or explicitly provided test surface. Never introduce accounts, telemetry, network traffic, or live data to simulate a result.

1. Pin the build, fixture, device/browser, viewport and input mode. Specify the user goal and two observable checkpoints, including one realistic error or recovery if that affects the scope.
2. Exercise the actual rendered route when available. For a UI, check affordance, feedback and outcome; for a game, include controls, progression/state and recoverability. A screenshot cannot prove navigation, animation or timing.
3. Inspect rendered evidence at one representative viewport first; add keyboard/touch or other sizes when requested or when the issue depends on them. Use an actual screenshot/recording only if available and authorized, and do not export sensitive fixtures.
4. Synthetic smoke: check one successful start→action→feedback path and rerun with a blocked/disabled input. Record expected vs actual with exact reproduction steps. Stop after requested coverage or a concrete blocker.

Return input/action, observed state, redacted evidence locator, and any device/view not actually tested. [Playwright assertions](https://playwright.dev/docs/test-assertions) explain useful state-based verification; an existing compatible host tool is enough.
