# Working in this repository

Use repository mise tasks and preserve unrelated edits. Carry authorized work
through relevant validation; report results and limitations.

- Keep secrets and real secret references out of commits, logs, and chat.
- Hosted work uses PRs targeting `main`. Follow user authorization and Git policy;
  credentials alone grant no publication, merge, release, or deployment authority.
- Run affected checks. Use `mise run ci` for setup, task, or validation changes;
  use `mise run security` for workflow or security changes.

Read supporting guidance when the task needs it, before the relevant operation:

| Task | Guidance |
| --- | --- |
| Setup, unfamiliar environment, or missing tools/access | [Environments](docs/environments.md) |
| Meaningful features or fixes, multi-step work, or issue editing | [Issue workflow](docs/issues.md) |
| JS/TS dependencies, substantive implementation, or stack selection | [Stacks: aube and Intent](docs/stacks.md) |
| Credentials or secret-dependent commands | [Secrets: Proton Pass](docs/secrets.md) |
| Project initialization, GitHub settings, or CI access | [Repository setup](docs/repository-setup.md) |
| Creating a local-only project | [Local setup](docs/local-projects.md) |
| Updating this reusable foundation | [Template maintenance](docs/template-maintenance.md) |
| Preparing a PR | [Contributing](CONTRIBUTING.md) |
