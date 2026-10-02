# Contributing

Start with [AGENTS.md](AGENTS.md). Review and trust `mise.toml`, then run
`mise run setup`. Use a focused branch. Hosted projects use a PR targeting `main`;
local-only projects deliver validated commits to local `main` within authority.

For meaningful work, describe the problem and acceptance criteria in a GitHub
issue or tracked local work item. See [the issue workflow](docs/issues.md).
Small corrections can go directly into a PR.

Run affected checks before submission. Use `mise run ci` for changes to setup,
tasks, or validation scripts, and `mise run security` for workflow/security changes.
For documentation-only edits, lint the changed Markdown files with
`mise exec -- rumdl check <files>`. Report blocked checks explicitly. Include the
issue link, resulting behavior, and validation in the PR description.

Do not commit secrets, local issue state, dependencies, build output, or machine
configuration. Commit lockfiles and reviewed dependency build policies. Publishing,
merging, releases, and deployments follow user authorization and effective rules.

After confirmed delivery, refresh `main` and remove the completed task branch only
when its work is delivered and it has no dirty or unique work or active worktree.
Verify delivery after squash merges rather than relying only on commit ancestry.
Preserve unfinished branches and report their status in the handoff.

Each generated project must choose its license and update its documentation,
security reporting route, and application checks during initialization.
