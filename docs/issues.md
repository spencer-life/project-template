# Issues as shared project state

GitHub Issues hold shared state. `gh-issue-sync` provides a local Markdown
workspace; it is optional when the environment only has GitHub connector access.
The template ignores `.issues/` and does not include a preconfigured owner/repo.

After cloning a generated repository, verify its origin and authenticate `gh`
using the environment's approved method. The issue tasks pin `gh-issue-sync`
`0.3.0` through mise without installing it during ordinary setup or CI:

```sh
mise run issues:init
mise run issues:pull
mise run issues:status
```

For meaningful work, search for an existing issue before drafting another. Include
the problem, acceptance criteria, scope, and validation. Link the issue in the PR.
Close it only after confirmed delivery; implementation on a local branch is not
delivery. Avoid creating trackers for trivial edits.

Review local changes with `mise run issues:plan` before publishing.
Scope pushes to the issue being worked on using the installed CLI's documented
options, for example `gh-issue-sync push --dry-run 42` and then the authorized
`gh-issue-sync push 42`. Remote issue creation, updates, comments, and closure follow the same
authorization as direct `gh` operations. `gh-issue-sync sync` **pushes before it
pulls**; do not use it as a read-only refresh. Pull can encounter conflicts; do
not force-overwrite local drafts to resolve them automatically.

Ignored drafts do not travel with a clone or Cloud task. Publish authorized
updates to GitHub, or include pending issue text and its status in the handoff.
When the CLI is unavailable, use GitHub's UI/API or keep an explicit local draft.

Keep secrets out of issues and comments. Use the reporting route in `SECURITY.md`
for sensitive vulnerabilities.
