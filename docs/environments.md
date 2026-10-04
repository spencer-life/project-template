# Development environments

Use the same checkout, instructions, and mise tasks everywhere. For a new hosted
repository, follow the [new project recipe](new-project.md). Determine what this
session can actually do before choosing a workflow.

| Available capability | How to work |
| --- | --- |
| Checkout and shell | Inspect repository instructions and relevant files; run available mise tasks |
| GitHub access but no shell | Prepare reviewable changes or a handoff; report checks as unrun |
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
