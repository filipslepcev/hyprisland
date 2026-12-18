# Contributing

Start with the smallest user-visible outcome. For significant changes, describe the problem, trade-offs and acceptance criteria before writing code.

## Local setup

Install Git, Python 3 and Gitleaks 8. From the repository root, enable the repository-local checks:

```sh
git config core.hooksPath .githooks
git config push.default nothing
```

Stage only reviewed files. Run `.githooks/pre-commit` to check the index for whitespace errors, oversized blobs and secrets. Before publishing, run `gitleaks git --redact --log-opts="--all" .` to check history.

Use `type(scope): summary` or `type: summary`, for example `docs: define activity lifecycle`. Explain how the change was verified in the pull request.

Keep downloads, local configuration and build outputs outside Git. The size check warns above 100 KiB per file and 10 MiB per snapshot and rejects files above 512 KiB or snapshots above 25 MiB.
