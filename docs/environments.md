# Development environments

Use the same checkout, instructions, and mise tasks everywhere. For a new hosted
repository, follow the [new project recipe](new-project.md). Determine what this
session can actually do before choosing a workflow.

| Available capability | How to work |
| --- | --- |
| Checkout and shell | Inspect repository instructions and relevant files; run available mise tasks |
| GitHub access but no shell | Prepare reviewable changes or a handoff; report checks as unavailable |
| No checkout or repository access | Ask for the relevant source or a repository connection; do not invent repository facts |
| Shell without GitHub authentication | Implement and validate locally; leave remote operations pending with a precise handoff |

## Local Codex

Review `mise.toml` and project scripts. Trust this checkout once with `mise trust`;
run `mise run setup` on first use, after changing pinned tools or dependency
setup, or when required tools are unavailable. Global skills and credentials can
help but are not prerequisites for understanding this repository. Authenticate
using the machine's existing approved mechanism; never rewrite credential helpers
as a setup workaround.

## Codex Cloud

Connect the generated repository and select its environment. After reviewing and
trusting its config once with `mise trust`, use the tested install script from the
repository root:

```sh
mise run setup
```

Install mise in the environment image using its [official installation
method](https://mise.jdx.dev/getting-started.html). The setup task installs pinned
repository tools and any project dependencies it explicitly owns. Setup needs
network access to tool distributions and, when configured, dependency registries.

Publish after testing setup; new tasks use that prepared filesystem. Background
repository refresh preserves caches without rerunning installation or startup.
When the reusable setup changes, edit the environment, test it, and republish.
Start a new task to use the update; existing tasks retain their own state.

Keep credentials in environment settings, never files. Do not assume setup secrets
or shell exports survive into tasks. Verify network access and GitHub capability
separately. Repository setup must not push Git changes, release, deploy, modify
issues or GitHub settings, or change machine-wide policy. Keep tool versions and
task definitions project-local.

This template supplies repository setup tasks; it does not create or configure a
Cloud environment for a particular account.

## ChatGPT starting prompt

Paste this with a connected repository or provide the files it requests:

> Work in OWNER/REPO. Inspect README.md and files relevant to my task. Detect
> whether you have a checkout, shell, network access,
> and GitHub authentication. Use repository mise tasks where execution is
> available. Follow docs/skills.md to select relevant available skills when they
> apply. Follow docs/issues.md for meaningful work. Prepare reviewable changes
> within my authorized scope, and report validation you could and could not run.

Repository connections differ in read/write and execution capabilities. Check the
available tools before choosing an execution path.

References: [Cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments)
and [mise installation](https://mise.jdx.dev/getting-started.html).

## Executor-owned validation

The coding executor runs applicable checks in its own environment, including
local Codex and Codex Cloud, using repository mise tasks. Inspect the changed
area and current task definitions to select core, security and specialist
coverage; `mise run ci` alone does not imply `mise run security` or browser,
asset, database or integration coverage. Preserve project-specific gates.

Use Muse as fallback only when the executor cannot execute or lacks required
coverage. Do not duplicate a check when trusted evidence covers the exact full
commit SHA, required check contract, inputs and environment. Record the evidence
source and covered tasks; rerun after relevant changes or when evidence is stale,
incomplete or untrusted. For uncommitted work, record the base SHA and diff/tree
identity; that result cannot establish a later committed PR head's status.

Report each check as **passed**, **failed**, **skipped**, **unavailable**, or
**intentionally inapplicable**, with its command, revision, coverage, reason and
remaining blocker. Skipped or unavailable coverage is never a full PASS.
An intentionally inapplicable check needs a documented scope reason.
Local CI PASS is neither security clearance nor merge eligibility: required
GitHub checks, reviews, protection, unresolved findings and other safeguards
remain independent gates. Preserve manual-only and intentionally retired Actions;
propose workflow or settings changes separately rather than disabling gates.

## Recommended Muse fallback handoff

The user reports updating Muse on October 9, 2026 to target exact full-tree
revisions including assets, full SHAs, explicit missing coverage, safe caching, one
updated comment, five-minute polling and no merging. Runtime behavior remains
unverified. The updated spec reports PASS/FAIL/INCOMPLETE and a head recheck
before execution. Muse reports Git is installed and can reach GitHub, but its
connector credentials do not authenticate Git: private checkout is blocked by
missing Git authentication. Its proposed repository-scoped read-only token has
not been approved; credential creation or installation is outside this rollout.
Binary-complete private checkout and Evan image coverage remain INCOMPLETE.
Any future fetch credential must be stored securely and isolated from PR code
and dependency installation scripts. The original supplied
spec covered eight repositories and excluded
the template; verify current scope rather than assuming this refresh added it.
Polling or a prior report is not proof that a particular head was checked.
The following contract remains the reference for verifying the updated runner.

- Use an isolated exact-SHA Git checkout, including binary assets, fixtures,
  submodules and LFS objects where required. API-reconstructed text files and
  dependency manifests overlaid on a warm `main` checkout cannot prove coverage.
- Record repository, PR, full head SHA, base/diff, check contract and version,
  commands, tool/lockfile versions, environment, timestamps, logs and coverage.
  Accept existing trusted evidence only for that exact revision and contract;
  execute missing checks through mise.
- Report every required check with the statuses above. Missing asset tests or
  other unavailable coverage blocks a full PASS; report partial results clearly.
- Cache only dependency downloads/stores keyed by OS, architecture, tool versions
  and lock/config hashes. Install frozen dependencies in the isolated checkout;
  never reuse a warm working tree or overlay manifests onto stale dependencies.
- Isolate untrusted PR execution from host credentials, production secrets and
  other repositories. Checkout credentials must not persist; keep any narrowly
  scoped reporting credential outside the test process and artifacts.
- Update one PR comment with current-head evidence and blockers; supersede stale
  results instead of appending repeated comments. Muse never merges, enables
  automerge, deploys, changes settings or weakens required checks. KETA owns the
  review and request for specific user merge approval.

Muse's aggregate **PASS / FAIL / INCOMPLETE** status must retain the per-check
outcomes above. PASS requires trusted passed evidence for every applicable
required check. FAIL means an executed check failed. INCOMPLETE means required
coverage is missing, skipped or unavailable, even if executed checks passed;
it is distinct from failed execution and never means merge ready. Any failed
checks and missing coverage must both remain visible. Recheck the full head SHA
before running and invalidate evidence if the head or check contract changes.
