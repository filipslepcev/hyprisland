# HyprIsland

Read [the brief](docs/product.md) and [architecture notes](docs/architecture.md) before proposing features. This is a planning repository until implementation is requested.

## Working agreements

- Follow Ponytail's simplicity principle: use the smallest complete change, reuse existing capabilities and keep abstractions tied to concrete needs.
- Prefer event-driven updates. Keep blocking work off the UI thread.
- Test observable behaviour, including failure and recovery. Report what you verified.
- Never hardcode a user's paths, monitor names or credentials. Use synthetic examples in docs and tests.
- Don't modify the live desktop, install system services, publish issues or push without explicit permission.
- Use `conventional-commits` when drafting or reviewing commit messages. Choose a lowercase type accepted by `.githooks/commit-msg` and follow [CONTRIBUTING.md](CONTRIBUTING.md) for checks.

## Agent skills

Use the [project skills](docs/skills.md) when relevant. Caveman is explicit opt-in. Skill instructions never grant permission to publish, delegate or modify unrelated files.

- [Issue tracker](docs/agents/issue-tracker.md)
- [Domain documentation](docs/agents/domain.md)
