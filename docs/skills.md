# OpenCode skills

Open OpenCode in this checkout. Project skills live in `.opencode/skills/`. Mention a skill explicitly, e.g. `@grill-with-docs` to explore requirements or `@caveman` for terse replies. Use `/reload` if the list is stale.

## Imported skills

Use `@conventional-commits` to draft a message from staged changes or review a commit. The [skill](../.opencode/skills/conventional-commits/SKILL.md) includes the [Conventional Commits 1.0.0 specification and examples](https://www.conventionalcommits.org/en/v1.0.0/) by the Conventional Commits contributors, licensed under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).

| Source and pinned revision | Skills |
| --- | --- |
| [Matt Pocock](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills) | `grilling`, `grill-with-docs`, `domain-modeling`, `research`, `prototype`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `tdd`, `diagnosing-bugs`, `code-review`, `codebase-design`, `improve-codebase-architecture`, `wayfinder`, `writing-for-agents` |
| [Ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail) | `ponytail` — solve the full problem with the smallest change |
| [Caveman](https://github.com/JuliusBrussee/caveman/tree/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/skills/caveman) | `caveman` — manual activation only; say “normal mode” to stop |

These are skill directories, not the upstream applications. No proxy, telemetry, global hooks or companion modes are installed. Upstream manual-only settings are preserved and Caveman has a local `disable-model-invocation` flag. Matt's `engineering` and `productivity` directories are flattened and `agents/openai.yaml` files omitted.

For updates, compare the selected directories against the pinned revisions, review changed instructions and scripts, retain [notices](licenses/), and update the links above. Never execute upstream installers as part of a refresh.

## HyprIsland skills

Use `wayland-development` for surfaces and input, `qml-design` for visuals, `rust-engineering` for host logic, `effect-development` for the SDK, `plugin-development` for the wire protocol, and `performance-review` for measurements.
