---
name: dr-codex-dependency-upgrade
description: "Use to evaluate or apply a scoped dependency update against its lockfile and compatibility tests."
---

# Dr. Codex Dependency Upgrade

Review before changing package state. Local edits and dependency resolution must fit the user's authorization. Do not change remote registries, credentials, project-wide package settings, or production state.

## Select one upgrade

- Identify the direct dependency, present locked version, proposed exact version, runtime and package manager. Note why the upgrade is needed and whether the dependency is direct or only transitive.
- Read the upstream release and migration notes for the exact versions. Compare runtime support, exports or API changes, peer requirements and license changes. Treat ranges as selection rules, not evidence that a particular version is installed.
- Pick the smallest candidate that meets the objective. Isolate unrelated upgrades; list exceptions only if the resolver or compatibility requirement demands them.

## Make an authorized local change

- Use the project’s chosen package manager and pinned toolchain. Inspect the manifest and lockfile diff for the intended version plus expected transitive changes, provenance and peer-resolution drift.
- Do not run new dependency lifecycle scripts by default. Use an isolation mode supported by the ecosystem, explicit network/package permission and no ambient credentials. If the project needs an install-time script or new source, identify that need and its scope rather than assuming permission.
- Record an exact revert path for both manifest and lockfile. Preserve package integrity checks and existing acceptance tests.

## Verify

Use a disposable fixture with a small call exercising the changed API, known input/output, and an incompatible control when useful. On the exact candidate, check the resolved dependency graph, run focused regression tests and, when authorized and available, reproduce the clean locked install. State when runtime parity or the install was not verified.

Use the [npm lockfile documentation](https://docs.npmjs.com/cli/configuring-npm/package-lock-json) and [npm clean-install reference](https://docs.npmjs.com/cli/commands/npm-ci/) only for npm projects; verify equivalent behavior in the project's own package-manager documentation.
