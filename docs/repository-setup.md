# Configure each generated repository

Files are copied by GitHub templates; settings and installed-app access are not.
Confirm the new canonical `OWNER/REPO` and visibility before applying settings.
Local initialization defaults to a preview and writes only reviewed template
files with `--apply`. It refuses changed template files rather than overwriting
work. Run it immediately after cloning, before customizing those files.
For repositories without a remote, follow [local setup](local-projects.md).
Initialization is mechanical; follow [project adaptation](project-adaptation.md)
to tailor generated-project guidance and affected checks before setup is complete.

## Visibility and CI

The template uses a local, change-aware CI workflow for all repository owners and
visibilities. Private repositories under `spencer-life` can use the Renovate
preset from `spencer-life/github-workflows` when catalog access permits it.
Public repositories cannot access that private catalog. Initialize them with
`--visibility public` to install the portable local CI and public Renovate config.
Private repositories belonging to another owner should use the public Renovate
variant if catalog access is unavailable; copy it intentionally and record
the choice in the project docs. Never change catalog visibility as a workaround.

Both CI variants originate from reviewed catalog commit
`d57e457e327c7bae7d36adda3ecaa27fe9e6cab2`, with change routing owned by this
template. Their mise-action pin is reviewed `v5.1.1`, commit
`2d8d4cafcbd33be2ea37d2b6f5ad595363d1f1ca` (Node 24 action runtime).
Review newer source before updating pins. Actions are SHA-pinned,
checkout does not persist credentials, and checks use `pull_request`, not
`pull_request_target`. No release or deployment workflow is included.

### Select checks by changed files

`scripts/ci_scope.py` classifies the full PR diff, including deleted and renamed
paths. Root Markdown files and Markdown under `docs/` qualify for docs-only
validation. Other paths run full CI. Manual runs, missing diff context, and empty
diffs run all checks.

| Change | Checks and runner allocation |
| --- | --- |
| Documentation only | `core / ci`: Markdown lint, template integrity, and committed-secret scan on one runner |
| Code/configuration or unknown paths | `core / ci`: full `mise run ci` and committed-secret scan on one runner |
| Workflow/security inputs | Core checks plus `security / security`: actionlint and zizmor on a second runner |

The secret scan always runs in core. The workflow-audit job reports skipped when
irrelevant and allocates no runner; core failures still block merging. Keep both
required check names. GitHub [accepts conditionally skipped jobs](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks#handling-skipped-but-required-checks).
When adapting the project, update scope classification for new validation inputs;
keep unknown paths conservative. CI uses `security:workflows` to avoid repeating
the secret scan; local `mise run security` retains the complete audit.

## Settings

Apply these defaults using GitHub settings or approved `gh`/API operations.
Capture the current relevant settings before changes, apply one logical mutation,
and read them back. Store rollback snapshots outside committed files, such as
ignored `.repo-state/`.

- Default branch `main`; Issues enabled; wiki disabled unless the project needs it.
- Squash merge enabled; merge commits and rebase merge disabled; delete merged
  branches enabled; auto-merge disabled initially.
- Actions default token permissions read-only; workflows cannot approve PRs.
- Protect `main` after a real PR has passed: require its observed core and security
  check names from the expected GitHub Actions source, require resolved review
  conversations, and block force pushes/deletion. Apply to admins when supported.
- Require human approvals only when there is an available reviewer; do not create
  a solo-project rule that makes delivery impossible. Avoid bypass actors.

Observe exact successful check names and app source on a real PR before making
them required. Reusable workflow jobs can have composed check names. A manually
dispatched workflow is useful validation but is not proof of PR behavior. Feature
availability varies with account/plan and visibility; report unsupported controls
instead of claiming they are enabled. If enabling a merge queue later, add and
verify `merge_group` support first.

CI deliberately runs for PRs targeting any branch so upper stack layers receive
checks too. Avoid branch/path filters on required workflows. If using native
stacked PRs, verify both a bottom and an upper layer; see [the Git workflow](git-workflow.md).

## Dependencies and security

Verify that the Renovate app is installed and can access this specific repository.
The private config inherits the workflow catalog preset; its final package rule
disables all inherited automerge choices. The public config uses public presets
and never references the private catalog. Review bot PRs until project safeguards
and deliberate automerge authority are established. A config file alone does not
prove the bot can run. Do not also enable Dependabot version-update PRs for the
same dependencies.

Enable available dependency vulnerability alerts. Add CodeQL or dependency review
when supported by the stack and plan. Choose a license per project. Replace
`SECURITY.md` with the actual reporting route and supported versions; public
projects can enable and verify private vulnerability reporting first.

For credential-dependent CI, follow [Proton Pass integration](secrets.md). Add a
separate scoped token through GitHub secrets only when an actual consumer exists.

## Finish initialization

Update the project README and stack checks, create or reuse the setup issue,
initialize issue-sync from the new remote if useful, and configure the environment.
Check that Issues and the intended GitHub tools are available. Open a small real
PR, observe successful checks, configure protection, and verify the final settings.
Only designate the foundation repository itself as a template; generated product
repositories normally remain ordinary repositories.

References: [GitHub templates](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template),
[workflow reuse access](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations),
[secure Actions](https://docs.github.com/en/actions/reference/security/secure-use),
and [required checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks).

## Local evidence and hosted safeguards

Executor-owned validation and Muse fallback follow the environment guidance.
Local evidence does not replace a required GitHub check or its expected app
source. Preserve existing check names, workflows and protection; proposing a
status-publishing bridge or reduced hosted execution is a separate phase requiring
review of exact-SHA attestation, trust boundaries and failure behavior.
Do not disable required workflows based on local PASS or an arbitrary PR comment.

Inspect the effective Renovate configuration as well as app access: the shared
catalog preset enables some automerge rules, while the template overrides them
off. Flag inherited/effective automerge discrepancies for user review; do not
change bot configuration or settings as part of a guidance refresh. Bot authority
must be reconciled with the KETA approval policy before relying on it.
