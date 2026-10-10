# Optional local tooling pilot

Status: prepared locally; hosted review and delivery pending explicit authority.

## Goal

Offer optional check-only hk/jactionlint feedback for new projects, preserve the
existing CI/security contract, and make four-way PR recommendations explicit.

## Acceptance

- Ordinary setup installs only the existing base tools and no hooks.
- Manual pilots use pinned tools and read-only checks.
- Generated local projects skip active workflow checks when there are no workflows.
- Existing CI, actionlint, zizmor, Gitleaks and approval rules remain intact.
- An attributed takeover or contributor fix has one writer and specific authority.

## Validation and handoff

See the local implementation report for the exact tree/commit, executed checks,
workflow comparison corpus and disposable generated project's initialization.
The WSL pilot does not establish Windows Git-client compatibility or hosted CI.
No remote issue, PR, push, merge or settings change is part of this task.
