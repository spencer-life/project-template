# Git workflow and ongoing maintenance

Use this flow for each task: issue or tracked work item, focused branch or stack,
coherent commits, relevant checks, confirmed delivery, then cleanup and tracker
completion. Carry unfinished work and blocked validation in the handoff.
Repository instructions apply even when personal skills are absent.
Choose the [available CLI, API, or MCP route](environments.md#choose-tools-by-capability)
for the current environment. Shell examples below describe operations, not a
requirement to launch a terminal when a supported connector can complete them.
Verify branch, base and current file SHA before connector writes; preserve
concurrent edits. Remote file edits still need the same validation and review.

## Standing delivery policy

For requested repository work, automatically track issues, commit coherent
validated progress, push useful checkpoints, and create/update PRs within scope.
Eligible low- and moderate-risk PRs should merge automatically after applicable
checks, reviews, and protections pass; no blanket KETA or per-PR approval gate.
High-risk PRs need independent review and specific user approval. After confirmed
delivery, clean up completed task branches.
For local-only projects, deliver to local `main` without adding a remote.
Scoped repository rules and explicit user directions take precedence.

Ask only for unresolved material decisions or high-risk merge authority:
significant live-service effects, destructive operations risking undelivered
work, irreversible changes, new release/deployment scope, or changes to
access or safeguards. Known authorized routine deployment effects need no
repeat approval. Credentials do not establish authority. Never bypass required
checks, reviews, protection, tool approvals, or credential boundaries.

Commit at coherent recovery points; batch pushes at meaningful progress, handoff,
and delivery points to avoid unnecessary CI. Publish issue/PR status and enough
branch, commit, validation, and next-step context for another environment to
resume. Ignored local state is not a remote handoff.

## Verified recovery checkpoints

For substantive long-running or cloud tasks, identify an authorized private
recovery destination before editing. A worker filesystem, local commit,
conversation attachment link, or claimed upload alone is not a verified backup.

- At each coherent milestone, before long runs or handoffs, and before stopping,
  commit reviewed task-owned changes to the existing task branch. For extended
  work, aim to checkpoint meaningful progress at least hourly; do not create
  empty commits or push every trivial edit. Check destination privacy, branch
  rules and CI/deployment triggers. Push to the authorized private task branch
  (never directly to protected main); use an approved private file store if the
  repo is public, local-only, or remote publication is outside scope.
  Keep the existing one-writer rule and never force-push to make a checkpoint.
- Record repository, base and head SHA, remote branch or private artifact
  reference, status/diff identity, checks and next step. Review staged changes
  and scan for secrets before transfer. Include essential task-owned untracked
  files, design assets, generated deliverables and unpublished work not captured
  by the commit in a separate authorized private archive when needed. Exclude
  credentials, tokens, environment files, private user data, databases, caches
  and rebuildable dependencies unless expressly authorized. Do not assume
  ignored files are disposable or bundle an entire home or repository history.
- Verify independently: query the remote branch and confirm the exact commit
  is readable from outside the worker. For archives, record byte size, SHA-256
  and expected file inventory; download/read from an independent accessible
  environment through the authorized destination, compare the digest, and
  inspect the contents. A sandbox path or upload receipt is not sufficient.
  If independent readback is unavailable, label the checkpoint unverified;
  preserve local state and report the missing action.
- On resume, compare the recovered revision, manifest and hashes before
  continuing. A fresh task does not inherit another task's uncommitted work.
  If a worker disconnects, preserve its original state and attempt
  non-destructive recovery. Do not reset, recreate or delete the original
  workspace, or substitute reconstruction for recovered files without approval.
- Keep recovery records and archives private and retain them until verified
  delivery and safe cleanup; never remove the only verified copy of undelivered
  work. A checkpoint is not a merge, deployment, review or validation pass.
  Existing approval and security boundaries remain.

For a short task, one verified delivery checkpoint is enough. If no authorized
independent destination exists, report that limitation before a long run and
continue only within the user's risk tolerance and instructions.

## Branches and stacked PRs

Before editing, identify the owning issue or PR, repository and checkout.
Use `git status --branch --untracked-files=all` and `git worktree list --porcelain`
to locate staged, unstaged and untracked work and see which branches are in use.
Leave unrelated changes and in-progress Git operations intact.

- **Resume** in the owning worktree. Compare its HEAD with the latest handoff
  and published branch. If they diverge or HEAD is detached, preserve any
  unpublished commits before switching. Keep one writer per branch.
- **Start independent work** from the verified current `main`. For hosted work,
  fetch from the confirmed remote and use its refreshed `origin/main` as
  `BASE`. For local-only work use local `main`. A failed fetch leaves freshness
  unknown. With a connector, branch from the verified GitHub SHA.
- **Choose an unused branch** such as `fix/login`. In a clean available checkout
  use `git switch --no-track -c "$BRANCH" "$BASE"`. If the checkout is busy or
  dirty, use `git worktree add --no-track -b "$BRANCH" "$TASK_PATH" "$BASE"`
  with an unused sibling path and work there. Never force a checkout or stash
  someone else's changes to make room.

Stage only the intended paths or hunks. Inspect the full `git diff --cached`
and run `git diff --cached --check` before committing. Preserve unrelated staged
work in its original checkout.

One focused change normally needs one branch and PR. Use a linear stack when
separately reviewable changes depend on each other; use separate branches/stacks
for independent work. Plan layers before implementation, foundation first.

Native stacks use the optional `github/gh-stack` GitHub CLI extension, tested with
`v0.1.1`. It is separate from a personal skill and from the base mise setup.
If missing, installing it is an environment setup decision:
`gh extension install github/gh-stack`. Check installed help before unfamiliar
commands; native stacked PRs are a preview and may be unavailable for a repository.
Use an ordinary PR or explicit handoff if unavailable; report the limitation.

```sh
gh stack init feature/foundation
# Implement, validate, and commit the foundation.
gh stack add feature/integration
# Implement, validate, and commit the next concern.
gh stack submit --auto --remote origin
gh stack view --json
```

`submit --auto` publishes branches and creates draft PRs; add `--open` when ready
for review within authority. Edit generated titles and bodies to describe each
layer and link its issue. Upper PRs target the branch below; other PRs target
`main`. Use explicit targets and noninteractive flags, never a bare interactive
stack command in an agent session. With multiple remotes, select the intended
remote explicitly; commands without a remote flag need repository-local
`remote.pushDefault` configured deliberately.

Edit the branch owning a concern, commit there, then rebase dependent layers with
`gh stack rebase --upstack --remote origin`. For offline/local-only stacks use
`gh stack rebase --upstack --no-trunk`, which does not refresh remote trunk.
`submit`, `push`, and `sync` write remote state; `sync` also rebases and pushes.
Inspect its resulting state: a message such as `Sync aborted` can accompany a
successful exit code. Local-only projects can use branch creation and local
rebase without publishing; see [local setup](local-projects.md).

If an environment has only a GitHub connector, track issues and PRs through it.
Use ordinary single PRs where suitable. For a native stack, use the extension in
an environment with terminal access or hand off its exact branch/PR state; do not
simulate missing CLI operations or assume a personal skill is installed.

## Delivery and cleanup

Before delivery, verify checks on the latest heads, resolved conversations, the
intended diff and base, applicable reviews/rules, and deployment consequences.
Follow required checks through completion, fix failures caused by this change,
and verify the actual merge. An auto-merge request or watcher handoff alone is
not completion. Use bounded monitoring; report concrete blockers rather than
retrying unchanged failures. If another task owns fixes/merge, observe its outcome
without starting a competing writer. For stacks check all
layers in the proposed merge. Native stack merges use
`gh stack merge <target> --yes --squash` within authorization; the target includes
all unmerged layers below it, and a stack number includes the entire stack.
Do not substitute an ordinary `gh pr merge` for a registered native stack.

After confirmed delivery:

1. Confirm the actual merged PRs or delivered local commits and acceptance
   criteria. Record validation and delivery in the issue/work item; close it only
   when the whole task is delivered.
2. Fetch and prune obsolete remote-tracking refs when online. Fast-forward
   local `main` only in a clean, available checkout. Do not reset a dirty
   checkout or overwrite divergent work.
   Before removing a task worktree, check for unpublished commits, untracked
   files and valuable ignored files. Remove only completed, clean, task-owned
   worktrees from outside them with `git worktree remove "$TASK_PATH"`.
3. Remove only completed task branches that have no undelivered changes, dirty
   work, active worktree, or remaining stack dependency. Squash merges require
   checking GitHub's merged state and the delivered diff; commit ancestry alone
   cannot prove delivery. Use `gh stack sync --prune --remote origin` only after
   reviewing its rebase, push, and deletion scope within authorization.
4. Keep unfinished branches/worktrees and report their purpose and next step.
   Age alone is not grounds for deletion. Do not bulk-delete branches or stash
   unrelated work to make cleanup succeed.

Local-only projects deliver validated branches to local `main`, then apply the
same cleanup checks. Preserve a recovery path before destructive Git operations.

## Keep repositories healthy

Use the [dependency freshness policy](dependency-freshness.md) for bootstrap and
maintenance: reproducibility, compatible updates, expiring holds, and prompt
security review.

Review open issues, PRs, active stacks, branches/worktrees, and dependency status
periodically and when returning to a project. Resolve obsolete work deliberately;
record blocked or deferred work rather than leaving its purpose unexplained.
At task completion, report anything still open and why.

For hosted projects, verify Renovate app access and a healthy Dependency Dashboard
or recent bot runs. Review its scheduled updates, vulnerability findings, tool
pins, manifests, and lockfiles. Renovate's blanket package-rule automerge
starts disabled until its criteria and safeguards are reviewed; individually
verified routine dependency PRs may still use native per-PR auto-merge. Use one
dependency update bot; do not duplicate Renovate with Dependabot version-update
PRs. The
GitHub CLI extension is installed separately, so review its version as part of
environment maintenance too.

For local projects, use `mise outdated` and the chosen stack's native audit/update
tools. Group compatible updates into focused changes, review migration notes,
update lockfiles with their package manager, and run affected checks before
committing. Tool versions are pinned for reproducibility, so upgrades are
intentional; a template cannot keep abandoned repositories updated by itself.
Delivery authority includes verified eligible routine PR merges; high-risk
merges require specific user approval. Unrelated branch sweeps, releases
and background automation need their own scope.

References: [native stack extension](https://github.com/github/gh-stack),
[GitHub stacked PRs](https://docs.github.com/en/pull-requests/get-started/about-stacked-prs),
[stacked PR behavior](https://docs.github.com/en/pull-requests/reference/stacked-pull-requests),
and [workflow triggers](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow).

## Risk-based merge policy

The PR owner/executor reviews the actual diff, target base, deployment effects,
current full head SHA and repository rules; it owns risk classification and the
eligible merge action. A PR's green CI status or a Muse PASS is evidence, **not**
automatic proof of safety, authorization or merge eligibility.

- **Low risk (auto-merge by default):** small scoped documentation, copy,
  visual polish, simple repairs or tests with no material behavior, security,
  public API, infrastructure, data or permission change. Security/governance
  documentation is *not* low risk merely because it is Markdown.
- **Moderate risk (auto-merge after appropriate verification):** bounded
  authorized features, refactors and routine compatible updates with relevant
  behavioral tests, regression checks and specialist or independent review
  where the impact warrants it. Known routine deployment effects within the
  already authorized scope are not a new approval requirement.
- **High risk (hold for independent review and specific user approval):**
  authentication, secrets, privileges, security controls, CI/branch protection
  or merge governance, infrastructure or production configuration, payments,
  substantial public API changes, destructive/data/schema migrations,
  irreversible changes, significant live-service exposure, or untrusted code.
  Unknown impact, unresolved critical findings, or unavailable required
  coverage blocks automatic merging until resolved or explicitly assessed.
  Do not classify by filename or labels alone.

KETA is **optional**, not a standing reviewer or approval intermediary.
Choose an independent reviewer based on the actual risk (such as a
security/architecture specialist); involve KETA when the user asks or its
separate judgment is useful. High-risk merges require a specific user
approval identifying the repository, PR, full head SHA and any stack layers.
If that head or consequential risk changes, reassess and renew approval.

For every eligible merge, verify the intended head/base and diff, source of
required checks, passed current-head core/security/specialist coverage, no
unresolved blocking findings or review conversations, applicable repository
protections, and rollout effects. A check that failed, is pending, was skipped
without valid inapplicability, or cannot be executed when required is a
blocker. Do not disable checks or circumvent required human reviews.

For routine PRs, queue GitHub's native **per-PR auto-merge** only when an
enforceable gate ensures that eligibility and risk review apply to the current
head and base at merge time. A push by someone with write access can leave
auto-merge enabled; passing checks alone cannot establish that a changed head
remains eligible. Disable a queued auto-merge before changing its head or base,
then reassess and requeue only after the new revision satisfies this policy.
If the gate cannot enforce current-revision eligibility, wait until all gates
pass and directly merge the verified head using a head-SHA match. Repository-level
`Allow auto-merge` merely permits per-PR selection; it does not turn on
automatic merging for every PR. Never set auto-merge on a draft, high-risk, conflicted or
unreviewed-for-risk PR. If the repository has no meaningful required checks,
or capability, identity or verification is unavailable, do not treat an
auto-merge request as a substitute: hold/report the blocker or complete
the required verification before any direct merge. Never change repository
rules, permissions or merge policy just to unblock a PR.

For native stacks, inspect each layer, its dependencies and aggregate risk;
respect the stack's specialized merge procedure, not an ordinary single-PR
merge. An auto-merge request alone is not delivery: confirm GitHub actually
merged and cleaned up, and report unresolved work.

For a concise disposition, use [PR disposition rubric](pr-disposition.md).
It covers merge, close, branch fixes and attributed takeovers; it does not
authorize unrelated work.

## Ordinary PR commands and current-head evidence

For an ordinary PR, confirm `PROJECT_REPO`, `origin`, the owning `BRANCH`,
issue, push and draft authority, and the tested commit. Use Git and gh to
refresh the verified target and inspect the committed changes.

```sh
git fetch origin
BASE=origin/main
git status --short --branch --untracked-files=all
git branch --show-current
git rev-parse HEAD
git diff --check "$BASE"...HEAD
git diff "$BASE"...HEAD
gh pr list --repo "$PROJECT_REPO" --head "$BRANCH" --json number,url,headRefOid
```

Check that every command succeeded, the current branch matches `BRANCH` and
HEAD matches the tested SHA. Reconcile unexpected changes before pushing.
Reuse an existing PR. Run the second command only after a successful lookup
found no matching PR and the draft body is ready.

```sh
git push -u origin "$BRANCH"
gh pr create --repo "$PROJECT_REPO" --base main --head "$BRANCH" --draft --title "$TITLE" --body-file "$BODY_FILE"
```

Inspect a partial push/create failure instead of repeating it blindly; update the
existing PR when present. Ordinary pushes do not authorize force pushes or history
rewrites. Verify actual remote head and required checks with these reads:

```sh
gh pr view "$PR" --repo "$PROJECT_REPO" --json headRefOid,baseRefName,isDraft,statusCheckRollup,reviewDecision
gh pr checks "$PR" --repo "$PROJECT_REPO" --watch
```

Match `headRefOid` to the tested SHA and `baseRefName` to `main`.
`checks` exits `0` only for passing selected checks; nonzero/pending/failed results
must be inspected, not bypassed. Review all required checks, unresolved conversations,
app sources and effective rules on the exact head. A successful check alone does not grant
merge authority. Apply the [risk-based merge policy](#risk-based-merge-policy):
verified routine PRs may auto-merge; high-risk PRs still require independent
review and specific user approval for the current head.
For connector-only operation, inspect its exposed PR/check schemas or use GitHub's
`GET /repos/{owner}/{repo}/pulls/{number}` and commit checks/status endpoints.
Do not invent a generic MCP tool name or claim required review from a status alone.
