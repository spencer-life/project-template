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

Private repositories under `spencer-life` can use the SHA-pinned workflow callers
from `spencer-life/github-workflows` when shared-workflow access permits it.
Public repositories cannot call that private catalog. Initialize them with
`--visibility public` to install the portable local CI and public Renovate config.
Private repositories belonging to another owner should use those same portable
variants if catalog access is unavailable; copy them intentionally and record
the choice in the project docs. Never change catalog visibility as a workaround.

The portable workflow derives from catalog commit
`d57e457e327c7bae7d36adda3ecaa27fe9e6cab2`. Shared callers use the same reviewed
commit. Review newer source before updating the pin. Actions are SHA-pinned,
checkout does not persist credentials, and checks use `pull_request`, not
`pull_request_target`. No release or deployment workflow is included.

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
