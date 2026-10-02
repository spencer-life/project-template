# Contributing

Start with [AGENTS.md](AGENTS.md). Review and trust `mise.toml`, then run
`mise run setup`. Use a focused branch and a PR targeting `main`.

For meaningful work, describe the problem and acceptance criteria in a GitHub
issue. See [the issue workflow](docs/issues.md) for local Markdown editing.
Small corrections can go directly into a PR.

Run relevant checks while editing. Before submission, run `mise run ci`; workflow
changes also need `mise run security`. Report blocked checks explicitly. Include
the issue link, resulting behavior, and validation in the PR description.

Do not commit secrets, local issue state, dependencies, build output, or machine
configuration. Commit lockfiles and reviewed dependency build policies. Publishing,
merging, releases, and deployments follow user authorization and effective rules.

Each generated project must choose its license and update its documentation,
security reporting route, and application checks during initialization.
