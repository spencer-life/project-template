# Contributing

Start with [AGENTS.md](AGENTS.md). Review and trust `mise.toml`, then run
`mise run setup`. Follow [the Git workflow](docs/git-workflow.md) for focused
branches, stacked PRs, delivery, and cleanup. Local projects deliver to local
`main`; hosted projects deliver through PRs within authority.

Use or reuse a GitHub issue or tracked local work item. Describe the problem and
acceptance criteria; small related corrections can use the current issue.
See [the issue workflow](docs/issues.md).

Run affected checks before submission. Use `mise run ci` for changes to setup,
tasks, or validation scripts, and `mise run security` for workflow/security changes.
For documentation-only edits, lint the changed Markdown files with
`mise exec -- rumdl check <files>`. Report blocked checks explicitly. Include the
issue link, resulting behavior, and validation in the PR description.

Do not commit secrets, local issue state, dependencies, build output, or machine
configuration. Commit lockfiles and reviewed dependency build policies. Publishing,
merging, releases, and deployments follow user authorization and effective rules.

Each generated project must choose its license and update its documentation,
security reporting route, and application checks during initialization.
