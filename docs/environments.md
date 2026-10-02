# Development environments

Use the same checkout, instructions, and mise tasks everywhere. Determine what
this session can actually do before choosing a workflow.

| Available capability | How to work |
| --- | --- |
| Checkout and shell | Read `AGENTS.md`, inspect config, run setup and applicable checks |
| GitHub connector but no shell | Read repository instructions and relevant source through the connector; prepare reviewable changes or a handoff; report checks as unrun |
| Neither checkout nor repository access | Request the relevant source or connect the repository; do not invent repository facts |
| Shell without GitHub authentication | Implement and validate locally; keep remote operations pending with a precise handoff |

## Local Codex

Review `mise.toml` and scripts, then `mise trust` and `mise run setup` from the
repository root. Global skills and credentials can help but are not prerequisites
for understanding this repository. Authenticate using the machine's existing
approved mechanism; never rewrite credential helpers as a setup workaround.

## Codex Cloud

Connect the generated repository and select its environment. Configure setup
to run from the repository root:

```sh
mise run setup
```

Provision mise in the environment image first using its official installation
method, and review/trust the project config there. Do not rely on interactive
shell activation: tasks resolve their pinned tools. Setup requires network access
to tool distributions and, after adding a stack, dependency registries.

For cached environments, use the same setup task as maintenance until the project
has a distinct maintenance need. A JS project should use frozen installation in
this idempotent setup task; its clean CI installation is a separate prerequisite.
Keep credentials in environment settings, never in files. Do not assume setup
secrets or shell exports survive into the agent phase. Verify network access and
GitHub capability separately. Setup and maintenance must not publish, deploy,
modify issues or GitHub settings, or change machine-wide policy. Keep tool versions
and task definitions project-local.

This template supplies the setup command; it does not create a Cloud environment
or prove that a specific account/image has been configured.

## ChatGPT starting prompt

Paste this with a connected repository or provide the files it requests:

> Work in OWNER/REPO. Read AGENTS.md and README.md first, then inspect the files
> relevant to my task. Detect whether you have a checkout, shell, network access,
> and GitHub authentication. Use repository mise tasks where execution is
> available. Follow docs/issues.md for meaningful work. Prepare reviewable changes
> within my authorized scope, and report validation you could and could not run.

ChatGPT connections differ in read/write and execution capabilities. `AGENTS.md`
is automatically discovered by supported Codex environments; a general ChatGPT
connection must be explicitly directed to read it.

References: [Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md),
[Cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environment),
and [mise installation](https://mise.jdx.dev/getting-started.html).
