# Create and initialize a hosted project

Use this recipe to create a repository from the default branch of
`spencer-life/project-template`. Confirm the owner, name, visibility, and
destination before creating anything. Default to owner `spencer-life` and
private visibility unless the user specifies otherwise. Do not guess a missing
name or replace an existing repository. Keep permanent local checkouts outside
`playground`; in Codex Cloud, use its provided workspace.

## Choose an available operation

Check available tools and schemas, not the product label. With shell and
authenticated GitHub CLI, use the sequence below. A GitHub connector can inspect
the template and default branch. It can create a repo only if an exposed
operation supports GitHub's template-generation endpoint and fields:
`POST /repos/spencer-life/project-template/generate` with `owner`, `name`,
`private`, and `include_all_branches: false`. Read-only `get_repo` or
`fetch_file` operations cannot create it. Otherwise use an authorized shell or
GitHub's **Use this template** browser flow. If neither is available, ask only
for missing access or hand off the
[template-generation page](https://github.com/spencer-life/project-template/generate).

A private-repository 404 can reflect missing access. Verify the account and app
grant before treating a target as absent. Keep working CLI credentials; request
only missing repository access, and do not create a token or change visibility.

## Create and initialize with the CLI

Set the confirmed owner, name, and absolute destination. The defaults are
`spencer-life` and private.

```sh
PROJECT_OWNER=spencer-life
PROJECT_NAME=my-project
PROJECT_REPO="$PROJECT_OWNER/$PROJECT_NAME"
PROJECT_DIR="$HOME/dev/github/$PROJECT_OWNER/$PROJECT_NAME"
```

In Codex Cloud, substitute its provided workspace path for `PROJECT_DIR`.

Run `gh repo view "$PROJECT_REPO"` before creation. If it exists, stop. If it
fails, verify authentication and access; a generic error or 404 does not prove
the name is free. After confirming absence, create and clone to the exact path:

```sh
gh repo create "$PROJECT_REPO" --private --template spencer-life/project-template
gh repo clone "$PROJECT_REPO" "$PROJECT_DIR"
cd "$PROJECT_DIR"
```

For a public target, use `--public` and later `--visibility public` in both
initializer commands. Do not add `--source`, a README, a license, or
`--include-all-branches`; avoid ambiguous clone paths. Inspect partial creation
instead of retrying blindly. Private repos outside `spencer-life` may need the
portable workflow variants; see [repository setup](repository-setup.md) without
changing visibility to get catalog access.

If the platform checkout has an internal origin and GitHub remote, leave both
untouched and use the fresh clone. Verify its origin and generated default
branch:

```sh
git remote get-url origin
gh repo view "$PROJECT_REPO" --json nameWithOwner,url,defaultBranchRef
```

Confirm the origin and identity match the target. Follow [repository
setup](repository-setup.md) to make `main` the default before PRs or branch
protection if needed. Create or reuse a setup issue using [the issue
workflow](issues.md). Check local and remote refs for
`chore/initialize-project`; resume it if present, otherwise run
`git switch -c chore/initialize-project`. Review `mise.toml` and the initializer,
then run `mise trust` and `mise run setup`.
Preview with the exact target name and visibility:

```sh
mise run project:init -- --name "$PROJECT_NAME" --visibility private
```

Review the allowlisted plan and apply it with the same values plus `--apply`:

```sh
mise run project:init -- --name "$PROJECT_NAME" --visibility private --apply
```

Routine plan review needs no second approval when setup is authorized. Do not
customize the application before initialization. Run `mise run ci` and
`mise run security`; stage only planned files and metadata. Follow the [Git
workflow](git-workflow.md) for PR, checks, review, and merge. Configure settings
from [repository setup](repository-setup.md) using check names observed on a
real PR; do not claim settings or app access based only on files.

With GitHub access but no shell, create only if an exposed operation supports
it. Track the setup issue and hand off initialization and checks to Codex
execution or Cloud; do not reimplement or claim unrun checks. Publish Cloud
separately using [environment setup](environments.md); personal skills and
credentials do not copy. Record the URL, visibility, init commit, checks,
settings, and app access. For local-only work, follow
[local setup](local-projects.md); it creates no remote.

References: [GitHub CLI](https://cli.github.com/manual/gh_repo_create),
[template-generation API](https://docs.github.com/en/rest/repos/repos#create-a-repository-using-a-template),
and [reviewing installed apps](https://docs.github.com/en/apps/using-github-apps/reviewing-and-modifying-installed-github-apps).
